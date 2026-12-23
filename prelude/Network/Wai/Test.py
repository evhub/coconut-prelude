#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xa09a5922

# Compiled with Coconut version 3.4.0-post_dev36
# This file was compiled from ../../../prelude-source/Network/Wai/Test.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Network.Wai.Test (from the wai-extra package): trying an application out,
without a server.

    @do
    async def session() -> Session[Unit]:
        res = await request(setPath(defaultRequest, "/hello?name=Ann"))
        await assertStatus(200, res)
        return assertBodyContains(b"Ann", res)

    runSession(session(), app) |> unIO

Cookies that the application sets are kept for the rest of the session. See
Test.Hspec.Wai for doing this with Hspec.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev36', '39', True)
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



if TYPE_CHECKING:  #17 (line in Coconut source)
    import typing as T  #17 (line in Coconut source)
else:  #17 (line in Coconut source)
    try:  #17 (line in Coconut source)
        T = _coconut.typing  #17 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #17 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #17 (line in Coconut source)

from prelude.base.classes import bind  #19 (line in Coconut source)
from prelude.base.classes import liftIO  #19 (line in Coconut source)
from prelude.base.do_notation import do  #20 (line in Coconut source)
from prelude.base.io import IO  #21 (line in Coconut source)
from prelude.base.io import unIO  #21 (line in Coconut source)
from prelude.base.types import Just  #22 (line in Coconut source)
from prelude.base.types import Nothing  #22 (line in Coconut source)
from prelude.base.types import Unit  #22 (line in Coconut source)
from prelude.base.types import maybe  #22 (line in Coconut source)
from prelude.Control.Monad.Trans.Reader import ReaderT  #23 (line in Coconut source)
from prelude.Control.Monad.Trans.Reader import asks  #23 (line in Coconut source)
from prelude.Control.Monad.Trans.Reader import runReaderT  #23 (line in Coconut source)
from prelude.Data.ByteString.Builder import toLazyByteString  #24 (line in Coconut source)
from prelude.Data.CaseInsensitive import mk  #25 (line in Coconut source)
from prelude.Data.IORef import IORef  #26 (line in Coconut source)
from prelude.Data.IORef import modifyIORef  #26 (line in Coconut source)
from prelude.Data.IORef import newIORef  #26 (line in Coconut source)
from prelude.Data.IORef import readIORef  #26 (line in Coconut source)
from prelude.Data.IORef import writeIORef  #26 (line in Coconut source)
from prelude.Data.List import lookup  #27 (line in Coconut source)
from prelude.Data.Time.Clock import getCurrentTime  #28 (line in Coconut source)
import prelude.Test.HUnit as _HUnit  #29 (line in Coconut source)
from prelude.Network.HTTP.Types.Header import ResponseHeaders  #30 (line in Coconut source)
from prelude.Network.HTTP.Types.Header import _header_name  #30 (line in Coconut source)
from prelude.Network.HTTP.Types.Header import _to_bytes  #30 (line in Coconut source)
from prelude.Network.HTTP.Types.Header import hContentType  #30 (line in Coconut source)
from prelude.Network.HTTP.Types.Header import hCookie  #30 (line in Coconut source)
from prelude.Network.HTTP.Types.Status import Status  #31 (line in Coconut source)
from prelude.Network.HTTP.Types.URI import decodePath  #32 (line in Coconut source)
from prelude.Network.HTTP.Types.URI import decodePathSegments  #32 (line in Coconut source)
from prelude.Network.HTTP.Types.URI import encodePathSegments  #32 (line in Coconut source)
from prelude.Network.HTTP.Types.URI import renderQuery  #32 (line in Coconut source)
from prelude.Network.Wai import Application  # NOQA (re-exported)  #33 (line in Coconut source)
from prelude.Network.Wai import KnownLength  # NOQA (re-exported)  #33 (line in Coconut source)
from prelude.Network.Wai import Request  # NOQA (re-exported)  #33 (line in Coconut source)
from prelude.Network.Wai import Response  # NOQA (re-exported)  #33 (line in Coconut source)
from prelude.Network.Wai import ResponseReceived  # NOQA (re-exported)  #33 (line in Coconut source)
from prelude.Network.Wai import defaultRequest  # NOQA (re-exported)  #33 (line in Coconut source)
from prelude.Network.Wai import responseToStream  # NOQA (re-exported)  #33 (line in Coconut source)
from prelude.Network.Wai import setRequestBodyChunks  # NOQA (re-exported)  #33 (line in Coconut source)
from prelude.Web.Cookie import SetCookie  #43 (line in Coconut source)
from prelude.Web.Cookie import parseSetCookie  #43 (line in Coconut source)
from prelude.Web.Cookie import renderCookiesBS  #43 (line in Coconut source)


#: type ClientCookies = Map ByteString SetCookie
if TYPE_CHECKING:  #47 (line in Coconut source)
    ClientCookies = _coconut.TypeAliasType("ClientCookies", 'T.Mapping[bytes, SetCookie]')  # type: _coconut.typing.TypeAlias  #47 (line in Coconut source)
else:  #47 (line in Coconut source)
    ClientCookies = _coconut_type_alias('ClientCookies', 'T.Mapping[bytes, SetCookie]', _coconut.globals())  #47 (line in Coconut source)



class _Env(_coconut.typing.NamedTuple("_Env", [("app", 'Application'), ("cookies", 'IORef[ClientCookies]')])):  #50 (line in Coconut source)
    __slots__ = ()  #50 (line in Coconut source)
    _coconut_is_data = True  #50 (line in Coconut source)
    __match_args__ = ('app', 'cookies')  #50 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #50 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #50 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #50 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #50 (line in Coconut source)
    def __eq__(self, other):  #50 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #50 (line in Coconut source)
    def __hash__(self):  #50 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #50 (line in Coconut source)
    if not TYPE_CHECKING:  #50 (line in Coconut source)
        app: Application  #50 (line in Coconut source)
        cookies: IORef[ClientCookies]  #50 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #50 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #50 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #50 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #50 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #50 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (app, cookies,) = _coconut.data_field_getters(2)  #50 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #50 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('app', 'cookies'))  #50 (line in Coconut source)


#: type Session = ReaderT Application (StateT ClientState IO)
#: -- a ReaderT in Python too, but not over a StateT
_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #55 (line in Coconut source)
if TYPE_CHECKING:  #55 (line in Coconut source)
    Session = _coconut.TypeAliasType("Session", 'ReaderT[_Env, IO, _coconut_typevar_A_0]', type_params=(_coconut_typevar_A_0,))  # type: _coconut.typing.TypeAlias  #55 (line in Coconut source)
else:  #55 (line in Coconut source)
    Session = _coconut_type_alias('Session', 'ReaderT[_Env, IO, _coconut_typevar_A_0]', _coconut.globals(), None, None, (_coconut_typevar_A_0,))  #55 (line in Coconut source)



@_coconut_tco  #58 (line in Coconut source)
def runSession(session: Session[T.Any], app: Application) -> IO[T.Any]:  #58 (line in Coconut source)
    """
    runSession :: Session a -> Application -> IO a
    """  #61 (line in Coconut source)
    return _coconut_tail_call_of((bind))(newIORef(frozendict()), (lambda cookies: runReaderT(session, _Env(app, cookies))))  #62 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runSession)  #58 (line in Coconut source)


@_coconut_tco  #65 (line in Coconut source)
def withSession(app: Application, session: Session[T.Any]) -> IO[T.Any]:  #65 (line in Coconut source)
    """
    withSession :: Application -> Session a -> IO a
    """  #68 (line in Coconut source)
    return _coconut_tail_call_of(runSession)(session, app)  #69 (line in Coconut source)


# Cookies:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withSession)  #65 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #75 (line in Coconut source)

@_coconut_tco  #75 (line in Coconut source)
def _with_cookies(func: _coconut.typing.Callable[[IORef[ClientCookies]], IO[_coconut_typevar_A_1]]) -> Session[_coconut_typevar_A_1]:  #75 (line in Coconut source)
    def _coconut_lambda_0(env: _Env):  #76 (line in Coconut source)
        return env.cookies  #76 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_0, None, lambda: {"_Env": lambda: _Env})  #76 (line in Coconut source)



    return _coconut_tail_call_of((bind))(asks(_coconut_lambda_0), (lambda cookies: liftIO(func(cookies))))  #76 (line in Coconut source)


#: getClientCookies :: Session ClientCookies
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_cookies)  #75 (line in Coconut source)


getClientCookies: Session[ClientCookies] = _with_cookies(readIORef)  #80 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #80 (line in Coconut source)


@_coconut_tco  #83 (line in Coconut source)
def modifyClientCookies(func: _coconut.typing.Callable[[ClientCookies], ClientCookies]) -> Session[Unit]:  #83 (line in Coconut source)
    """
    modifyClientCookies :: (ClientCookies -> ClientCookies) -> Session ()
    """  #86 (line in Coconut source)
    return _coconut_tail_call_of(_with_cookies)(_coconut_complex_partial(modifyIORef, {1: func}, 2, ()))  #87 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(modifyClientCookies)  #83 (line in Coconut source)


@_coconut_tco  #90 (line in Coconut source)
def setClientCookie(cookie: SetCookie) -> Session[Unit]:  #90 (line in Coconut source)
    """
    setClientCookie :: SetCookie -> Session ()
    """  #93 (line in Coconut source)
    return _coconut_tail_call_of(modifyClientCookies)(lambda cookies: frozendict({**cookies, cookie.setCookieName: cookie}))  #94 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setClientCookie)  #90 (line in Coconut source)


@_coconut_tco  #97 (line in Coconut source)
def deleteClientCookie(name: bytes) -> Session[Unit]:  #97 (line in Coconut source)
    """
    deleteClientCookie :: ByteString -> Session ()
    """  #100 (line in Coconut source)
    return _coconut_tail_call_of(modifyClientCookies)(lambda cookies: frozendict({other: cookie for other, cookie in cookies.items() if other != name}))  #101 (line in Coconut source)


# Requests:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(deleteClientCookie)  #97 (line in Coconut source)


class SRequest(_coconut.typing.NamedTuple("SRequest", [("simpleRequest", 'Request'), ("simpleRequestBody", 'bytes')])):  #107 (line in Coconut source)
    """
    data SRequest = SRequest {simpleRequest :: Request, simpleRequestBody :: ByteString}
    """  #110 (line in Coconut source)


    __slots__ = ()  #107 (line in Coconut source)
    _coconut_is_data = True  #107 (line in Coconut source)
    __match_args__ = ('simpleRequest', 'simpleRequestBody')  #107 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #107 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #107 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #107 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #107 (line in Coconut source)
    def __eq__(self, other):  #107 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #107 (line in Coconut source)
    def __hash__(self):  #107 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #107 (line in Coconut source)
    if not TYPE_CHECKING:  #107 (line in Coconut source)
        simpleRequest: Request  #107 (line in Coconut source)
        simpleRequestBody: bytes  #107 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #107 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #107 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #107 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #107 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #107 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (simpleRequest, simpleRequestBody,) = _coconut.data_field_getters(2)  #107 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #107 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('simpleRequest', 'simpleRequestBody'))  #107 (line in Coconut source)

class SResponse(_coconut.typing.NamedTuple("SResponse", [("simpleStatus", 'Status'), ("simpleHeaders", 'ResponseHeaders'), ("simpleBody", 'bytes')])):  #113 (line in Coconut source)
    """
    data SResponse = SResponse {simpleStatus :: Status, simpleHeaders :: ResponseHeaders, simpleBody :: ByteString}
    """  #116 (line in Coconut source)
    __slots__ = ()  #113 (line in Coconut source)
    _coconut_is_data = True  #113 (line in Coconut source)
    __match_args__ = ('simpleStatus', 'simpleHeaders', 'simpleBody')  #113 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #113 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #113 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #113 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #113 (line in Coconut source)
    def __eq__(self, other):  #113 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #113 (line in Coconut source)
    def __hash__(self):  #113 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #113 (line in Coconut source)
    if not TYPE_CHECKING:  #113 (line in Coconut source)
        simpleStatus: Status  #113 (line in Coconut source)
        simpleHeaders: ResponseHeaders  #113 (line in Coconut source)
        simpleBody: bytes  #113 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #113 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #113 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #113 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #113 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #113 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (simpleStatus, simpleHeaders, simpleBody,) = _coconut.data_field_getters(3)  #113 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #113 (line in Coconut source)
    __record_syntax__ = True  #117 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('simpleStatus', 'simpleHeaders', 'simpleBody'))  #117 (line in Coconut source)

@_coconut_tco  #120 (line in Coconut source)
def _record_response(ref: IORef[T.Any], res: Response) -> IO[ResponseReceived]:  #120 (line in Coconut source)
    status, headers, with_body = responseToStream(res)  #121 (line in Coconut source)
    pieces: T.List[bytes] = []  #122 (line in Coconut source)
    write = lambda piece: IO(lambda: ident((), side_effect=lambda _: pieces.append(_built(piece))))  #123 (line in Coconut source)
    return _coconut_tail_call_of((bind))(with_body(lambda body: body(write, IO.__pure__(()))), (lambda _:  #124 (line in Coconut source)
        ((bind)(writeIORef(ref, SResponse(status, headers, b"".join(pieces))), (lambda _: IO.__pure__(ResponseReceived()))))))  #125 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_record_response)  #120 (line in Coconut source)


@_coconut_tco  #129 (line in Coconut source)
def _built(piece: T.Any) -> bytes:  #129 (line in Coconut source)
    if (isinstance)(piece, bytes):  #129 (line in Coconut source)
        return piece  #129 (line in Coconut source)
    return _coconut_tail_call_of(toLazyByteString)(piece)  #129 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_built)  #129 (line in Coconut source)


@_coconut_tco  #132 (line in Coconut source)
def _answer_of(app: Application, req: Request) -> IO[SResponse]:  #132 (line in Coconut source)
    return _coconut_tail_call_of((bind))(newIORef(None), (lambda ref: (bind)(app(req, _coconut_partial(_record_response, ref)), (lambda _: readIORef(ref)))))  #133 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_answer_of)  #132 (line in Coconut source)


@_coconut_tco  #136 (line in Coconut source)
def _cookies_for(req: Request, now: T.Any, cookies: ClientCookies) -> Request:  #136 (line in Coconut source)
    path = b"/" + "/".join(req.pathInfo).encode()  #137 (line in Coconut source)
    is_sent = lambda cookie: (  #138 (line in Coconut source)
        maybe(True, (_coconut_left_section(_coconut.operator.lt, now)), cookie.setCookieExpires) and maybe(True, path.startswith, cookie.setCookiePath))  #139 (line in Coconut source)
    pairs = [(cookie.setCookieName, cookie.setCookieValue) for cookie in cookies.values() if is_sent(cookie)]  #141 (line in Coconut source)
    if pairs:  #142 (line in Coconut source)
        return _coconut_tail_call_of(req._replace)(requestHeaders=[(hCookie, renderCookiesBS(pairs)), *req.requestHeaders])  #142 (line in Coconut source)
    return req  #142 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_cookies_for)  #136 (line in Coconut source)


@do  #145 (line in Coconut source)
async def request(req: Request) -> Session[SResponse]:  #146 (line in Coconut source)
    """
    request :: Request -> Session SResponse
    """  #149 (line in Coconut source)
    def _coconut_lambda_1(env: _Env):  #150 (line in Coconut source)
        return env.app  #150 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_1, None, lambda: {"_Env": lambda: _Env})  #150 (line in Coconut source)



    app = await asks(_coconut_lambda_1)  #150 (line in Coconut source)
    cookies = await getClientCookies  #151 (line in Coconut source)
    now = await liftIO(getCurrentTime)  #152 (line in Coconut source)
    response = await liftIO(_answer_of(app, _cookies_for(req, now, cookies)))  #153 (line in Coconut source)
    new = [parseSetCookie(value) for name, value in response.simpleHeaders if name == _SET_COOKIE]  #154 (line in Coconut source)
    await modifyClientCookies(lambda old: frozendict({**old, **{cookie.setCookieName: cookie for cookie in new}}))  #155 (line in Coconut source)
    return ReaderT.__pure__(response)  #156 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(request)  #145 (line in Coconut source)


_SET_COOKIE = mk(b"Set-Cookie")  #159 (line in Coconut source)


@_coconut_tco  #162 (line in Coconut source)
def srequest(req: SRequest) -> Session[SResponse]:  #162 (line in Coconut source)
    """
    srequest :: SRequest -> Session SResponse
    -- request, with a body
    """  #166 (line in Coconut source)
    return _coconut_tail_call_of((bind))(liftIO(newIORef(req.simpleRequestBody)), (lambda ref: (  #167 (line in Coconut source)
        request(_with_length(req, setRequestBodyChunks(IO(lambda: _take_all(ref)), req.simpleRequest))))))  #168 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(srequest)  #162 (line in Coconut source)


@_coconut_tco  #172 (line in Coconut source)
def _with_length(req: SRequest, sent: Request) -> Request:  #172 (line in Coconut source)
    """Saying how long the body is, as a server would, unless the request says already."""  #173 (line in Coconut source)
    if (sent.requestBodyLength == KnownLength(0)):  #175 (line in Coconut source)
        return _coconut_tail_call_of(sent._replace)(requestBodyLength=KnownLength(len(req.simpleRequestBody)))  #174 (line in Coconut source)
    return sent  #176 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_length)  #172 (line in Coconut source)


def _take_all(ref: IORef[bytes]) -> bytes:  #179 (line in Coconut source)
    return ident(unIO(readIORef(ref)), side_effect=lambda _: unIO(writeIORef(ref, b"")))  #180 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_take_all)  #179 (line in Coconut source)


@_coconut_tco  #183 (line in Coconut source)
def setPath(req: Request, path: _coconut.typing.Union[bytes, str]) -> Request:  #183 (line in Coconut source)
    """
    setPath :: Request -> ByteString -> Request
    -- the path, and the query that's after a question mark in it
    """  #187 (line in Coconut source)
    segments, query = decodePath(_to_bytes(path))  #188 (line in Coconut source)
    return _coconut_tail_call_of(req._replace)(  #189 (line in Coconut source)
        pathInfo=segments,  #190 (line in Coconut source)
        rawPathInfo=toLazyByteString(encodePathSegments(segments)) or b"/",  #191 (line in Coconut source)
        queryString=query,  #192 (line in Coconut source)
        rawQueryString=renderQuery(True, query))  #193 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setPath)  #183 (line in Coconut source)


@_coconut_tco  #197 (line in Coconut source)
def setRawPathInfo(req: Request, path: _coconut.typing.Union[bytes, str]) -> Request:  #197 (line in Coconut source)
    """
    setRawPathInfo :: Request -> ByteString -> Request
    """  #200 (line in Coconut source)
    return _coconut_tail_call_of(req._replace)(rawPathInfo=_to_bytes(path), pathInfo=decodePathSegments(_to_bytes(path)))  #201 (line in Coconut source)


# Assertions:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setRawPathInfo)  #197 (line in Coconut source)


@_coconut_tco  #207 (line in Coconut source)
def _assert(ok: bool, message: _coconut.typing.Callable[[], str]) -> Session[Unit]:  #207 (line in Coconut source)
    return _coconut_tail_call_of(liftIO)(IO.__pure__(()) if ok else _HUnit.assertFailure(message()))  #208 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_assert)  #207 (line in Coconut source)


@_coconut_tco  #211 (line in Coconut source)
def assertStatus(code: int, res: SResponse) -> Session[Unit]:  #211 (line in Coconut source)
    """
    assertStatus :: HasCallStack => Int -> SResponse -> Session ()
    """  #214 (line in Coconut source)
    _coconut_where_actual_0 = res.simpleStatus.statusCode  #216 (line in Coconut source)


    return _coconut_tail_call_of(_assert)(code == _coconut_where_actual_0, lambda: f"Expected status code {code}, but received {_coconut_where_actual_0}")  #215 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(assertStatus)  #211 (line in Coconut source)


@_coconut_tco  #219 (line in Coconut source)
def assertContentType(content_type: _coconut.typing.Union[bytes, str], res: SResponse) -> Session[Unit]:  #219 (line in Coconut source)
    """
    assertContentType :: HasCallStack => ByteString -> SResponse -> Session ()
    -- (whatever's after a semicolon in either of them doesn't count)
    """  #223 (line in Coconut source)
    _coconut_case_match_to_0 = lookup(hContentType, res.simpleHeaders)  #224 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #225 (line in Coconut source)
    if TYPE_CHECKING:  #225 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #225 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Nothing):  #225 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #225 (line in Coconut source)
        if _coconut_match_temp_0 is not None:  #225 (line in Coconut source)
            _coconut_case_match_check_0 = True  #225 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #225 (line in Coconut source)
        return _coconut_tail_call_of(_assert)(False, lambda: f"Expected content type {_to_bytes(content_type)}, but no content type provided")  #225 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #226 (line in Coconut source)
        if TYPE_CHECKING:  #226 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #226 (line in Coconut source)
            _coconut_match_set_name_actual = _coconut_sentinel  #226 (line in Coconut source)
            actual = _coconut_sentinel  #226 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Just):  #226 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_match_fields(_coconut_case_match_to_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #226 (line in Coconut source)
            if _coconut_match_temp_1 is not None:  #226 (line in Coconut source)
                _coconut_match_set_name_actual = _coconut_match_temp_1[0]  #226 (line in Coconut source)
                _coconut_case_match_check_0 = True  #226 (line in Coconut source)
        if _coconut_case_match_check_0:  #226 (line in Coconut source)
            actual = _coconut_match_set_name_actual  #226 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #226 (line in Coconut source)
            return _coconut_tail_call_of(_assert)(  #226 (line in Coconut source)
                _to_bytes(content_type).split(b";")[0] == actual.split(b";")[0],  #227 (line in Coconut source)
                lambda: f"Expected content type {_to_bytes(content_type)}, but received {actual}")  #228 (line in Coconut source)


    if _coconut_case_match_check_0 is False:  #224 (line in Coconut source)
        if TYPE_CHECKING:  #224 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #224 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Just, 1)[0] or Just):  #224 (line in Coconut source)
                _coconut.match_already_handled()  #224 (line in Coconut source)
            else:  #224 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_0)  #224 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #224 (line in Coconut source)

    raise _coconut_MatchError('match lookup(hContentType, res.simpleHeaders):', _coconut_case_match_to_0)  #224 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(assertContentType)  #219 (line in Coconut source)


@_coconut_tco  #232 (line in Coconut source)
def assertBody(body: bytes, res: SResponse) -> Session[Unit]:  #232 (line in Coconut source)
    """
    assertBody :: HasCallStack => ByteString -> SResponse -> Session ()
    """  #235 (line in Coconut source)
    return _coconut_tail_call_of(_assert)(body == res.simpleBody, lambda: f"Expected response body {body}, but received {res.simpleBody}")  #236 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(assertBody)  #232 (line in Coconut source)


@_coconut_tco  #239 (line in Coconut source)
def assertBodyContains(piece: bytes, res: SResponse) -> Session[Unit]:  #239 (line in Coconut source)
    """
    assertBodyContains :: HasCallStack => ByteString -> SResponse -> Session ()
    """  #242 (line in Coconut source)
    return _coconut_tail_call_of(_assert)(piece in res.simpleBody, lambda: f"Expected response body to contain {piece}, but received {res.simpleBody}")  #243 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(assertBodyContains)  #239 (line in Coconut source)


@_coconut_tco  #246 (line in Coconut source)
def assertHeader(name: T.Any, value: bytes, res: SResponse) -> Session[Unit]:  #246 (line in Coconut source)
    """
    assertHeader :: HasCallStack => CI ByteString -> ByteString -> SResponse -> Session ()
    """  #249 (line in Coconut source)
    _coconut_case_match_to_1 = lookup(_header_name(name), res.simpleHeaders)  #250 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #251 (line in Coconut source)
    if TYPE_CHECKING:  #251 (line in Coconut source)
        _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #251 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_1, Nothing):  #251 (line in Coconut source)
        _coconut_match_temp_2 = _coconut_match_fields(_coconut_case_match_to_1, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #251 (line in Coconut source)
        if _coconut_match_temp_2 is not None:  #251 (line in Coconut source)
            _coconut_case_match_check_1 = True  #251 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #251 (line in Coconut source)
        return _coconut_tail_call_of(_assert)(False, lambda: f"Expected header {name} to be {value}, but it was not present")  #251 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #252 (line in Coconut source)
        if TYPE_CHECKING:  #252 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #252 (line in Coconut source)
            _coconut_match_set_name_actual = _coconut_sentinel  #252 (line in Coconut source)
            actual = _coconut_sentinel  #252 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, Just):  #252 (line in Coconut source)
            _coconut_match_temp_3 = _coconut_match_fields(_coconut_case_match_to_1, Just, 'Just', 1)  # type: _coconut_matched_fields  #252 (line in Coconut source)
            if _coconut_match_temp_3 is not None:  #252 (line in Coconut source)
                _coconut_match_set_name_actual = _coconut_match_temp_3[0]  #252 (line in Coconut source)
                _coconut_case_match_check_1 = True  #252 (line in Coconut source)
        if _coconut_case_match_check_1:  #252 (line in Coconut source)
            actual = _coconut_match_set_name_actual  #252 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #252 (line in Coconut source)
            return _coconut_tail_call_of(_assert)(actual == value, lambda: f"Expected header {name} to be {value}, but received {actual}")  #252 (line in Coconut source)


    if _coconut_case_match_check_1 is False:  #250 (line in Coconut source)
        if TYPE_CHECKING:  #250 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #250 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Just, 1)[0] or Just):  #250 (line in Coconut source)
                _coconut.match_already_handled()  #250 (line in Coconut source)
            else:  #250 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_1)  #250 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_1)  #250 (line in Coconut source)

    raise _coconut_MatchError('match lookup(_header_name(name), res.simpleHeaders):', _coconut_case_match_to_1)  #250 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(assertHeader)  #246 (line in Coconut source)


@_coconut_tco  #255 (line in Coconut source)
def assertNoHeader(name: T.Any, res: SResponse) -> Session[Unit]:  #255 (line in Coconut source)
    """
    assertNoHeader :: HasCallStack => CI ByteString -> SResponse -> Session ()
    """  #258 (line in Coconut source)
    _coconut_case_match_to_2 = lookup(_header_name(name), res.simpleHeaders)  #259 (line in Coconut source)
    _coconut_case_match_check_2 = False  # type: _coconut.bool  #260 (line in Coconut source)
    if TYPE_CHECKING:  #260 (line in Coconut source)
        _coconut_case_match_to_2_orig = _coconut_case_match_to_2  #260 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_2, Nothing):  #260 (line in Coconut source)
        _coconut_match_temp_4 = _coconut_match_fields(_coconut_case_match_to_2, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #260 (line in Coconut source)
        if _coconut_match_temp_4 is not None:  #260 (line in Coconut source)
            _coconut_case_match_check_2 = True  #260 (line in Coconut source)
    if _coconut_case_match_check_2 is True:  #260 (line in Coconut source)
        return _coconut_tail_call_of(_assert)(True, lambda: "")  #260 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #261 (line in Coconut source)
        if TYPE_CHECKING:  #261 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #261 (line in Coconut source)
            _coconut_match_set_name_actual = _coconut_sentinel  #261 (line in Coconut source)
            actual = _coconut_sentinel  #261 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, Just):  #261 (line in Coconut source)
            _coconut_match_temp_5 = _coconut_match_fields(_coconut_case_match_to_2, Just, 'Just', 1)  # type: _coconut_matched_fields  #261 (line in Coconut source)
            if _coconut_match_temp_5 is not None:  #261 (line in Coconut source)
                _coconut_match_set_name_actual = _coconut_match_temp_5[0]  #261 (line in Coconut source)
                _coconut_case_match_check_2 = True  #261 (line in Coconut source)
        if _coconut_case_match_check_2:  #261 (line in Coconut source)
            actual = _coconut_match_set_name_actual  #261 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #261 (line in Coconut source)
            return _coconut_tail_call_of(_assert)(False, lambda: f"Unexpected header {name} containing {actual}")  #261 (line in Coconut source)


    if _coconut_case_match_check_2 is False:  #259 (line in Coconut source)
        if TYPE_CHECKING:  #259 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #259 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_2, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing) or _coconut.isinstance(_coconut_case_match_to_2, _coconut.unhandled_data_type(Just, 1)[0] or Just):  #259 (line in Coconut source)
                _coconut.match_already_handled()  #259 (line in Coconut source)
            else:  #259 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_2)  #259 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_2)  #259 (line in Coconut source)

    raise _coconut_MatchError('match lookup(_header_name(name), res.simpleHeaders):', _coconut_case_match_to_2)  #259 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(assertNoHeader)  #255 (line in Coconut source)


@_coconut_tco  #264 (line in Coconut source)
def assertClientCookieExists(message: str, name: bytes) -> Session[Unit]:  #264 (line in Coconut source)
    """
    assertClientCookieExists :: HasCallStack => String -> ByteString -> Session ()
    """  #267 (line in Coconut source)
    return _coconut_tail_call_of((bind))(getClientCookies, (lambda cookies: _assert(name in cookies, lambda: message)))  #268 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(assertClientCookieExists)  #264 (line in Coconut source)


@_coconut_tco  #271 (line in Coconut source)
def assertNoClientCookieExists(message: str, name: bytes) -> Session[Unit]:  #271 (line in Coconut source)
    """
    assertNoClientCookieExists :: HasCallStack => String -> ByteString -> Session ()
    """  #274 (line in Coconut source)
    return _coconut_tail_call_of((bind))(getClientCookies, (lambda cookies: _assert(name not in cookies, lambda: message)))  #275 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(assertNoClientCookieExists)  #271 (line in Coconut source)


@_coconut_tco  #278 (line in Coconut source)
def assertClientCookieValue(message: str, name: bytes, value: bytes) -> Session[Unit]:  #278 (line in Coconut source)
    """
    assertClientCookieValue :: HasCallStack => String -> ByteString -> ByteString -> Session ()
    """  #281 (line in Coconut source)
    return _coconut_tail_call_of((bind))(getClientCookies, (lambda cookies: _assert(  #282 (line in Coconut source)
        name in cookies and cookies[name].setCookieValue == value, lambda: message)))  #283 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(assertClientCookieValue)  #278 (line in Coconut source)


__all__ = [  #287 (line in Coconut source)
    "runSession",  #288 (line in Coconut source)
    "withSession",  #289 (line in Coconut source)
    "getClientCookies",  #290 (line in Coconut source)
    "modifyClientCookies",  #291 (line in Coconut source)
    "setClientCookie",  #292 (line in Coconut source)
    "deleteClientCookie",  #293 (line in Coconut source)
    "SRequest",  #294 (line in Coconut source)
    "SResponse",  #295 (line in Coconut source)
    "srequest",  #296 (line in Coconut source)
    "setPath",  #297 (line in Coconut source)
    "setRawPathInfo",  #298 (line in Coconut source)
    "assertStatus",  #299 (line in Coconut source)
    "assertContentType",  #300 (line in Coconut source)
    "assertBody",  #301 (line in Coconut source)
    "assertBodyContains",  #302 (line in Coconut source)
    "assertHeader",  #303 (line in Coconut source)
    "assertNoHeader",  #304 (line in Coconut source)
    "assertClientCookieExists",  #305 (line in Coconut source)
    "assertNoClientCookieExists",  #306 (line in Coconut source)
    "assertClientCookieValue",  #307 (line in Coconut source)
    "ClientCookies",  #308 (line in Coconut source)
    "Session",  #309 (line in Coconut source)
    "defaultRequest"]  #310 (line in Coconut source)
