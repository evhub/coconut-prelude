#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x77731e0b

# Compiled with Coconut version 3.4.0-post_dev141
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



if TYPE_CHECKING:  #17 (line in Coconut source)
    import typing as T  #17 (line in Coconut source)
else:  #17 (line in Coconut source)
    try:  #17 (line in Coconut source)
        T = _coconut.typing  #17 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #17 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #17 (line in Coconut source)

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
from prelude.Network.HTTP.Types.Status import Status  #37 (line in Coconut source)
from prelude.Network.HTTP.Types.URI import decodePath  #38 (line in Coconut source)
from prelude.Network.HTTP.Types.URI import decodePathSegments  #38 (line in Coconut source)
from prelude.Network.HTTP.Types.URI import encodePathSegments  #38 (line in Coconut source)
from prelude.Network.HTTP.Types.URI import renderQuery  #38 (line in Coconut source)
from prelude.Network.Wai import Application  #44 (line in Coconut source)
from prelude.Network.Wai import KnownLength  #44 (line in Coconut source)
from prelude.Network.Wai import Request  #44 (line in Coconut source)
from prelude.Network.Wai import Response  #44 (line in Coconut source)
from prelude.Network.Wai import ResponseReceived  #44 (line in Coconut source)
from prelude.Network.Wai import defaultRequest  #44 (line in Coconut source)
from prelude.Network.Wai import responseToStream  #44 (line in Coconut source)
from prelude.Network.Wai import setRequestBodyChunks  #44 (line in Coconut source)
from prelude.Web.Cookie import SetCookie  #54 (line in Coconut source)
from prelude.Web.Cookie import parseSetCookie  #54 (line in Coconut source)
from prelude.Web.Cookie import renderCookiesBS  #54 (line in Coconut source)


#: type ClientCookies = Map ByteString SetCookie
if TYPE_CHECKING:  #58 (line in Coconut source)
    ClientCookies = _coconut.TypeAliasType("ClientCookies", 'T.Mapping[bytes, SetCookie]')  # type: _coconut.typing.TypeAlias  #58 (line in Coconut source)
else:  #58 (line in Coconut source)
    ClientCookies = _coconut_type_alias('ClientCookies', 'T.Mapping[bytes, SetCookie]', _coconut.globals())  #58 (line in Coconut source)



class _Env(_coconut.NamedTuple("_Env", [("app", 'Application'), ("cookies", 'IORef[ClientCookies]')])):  #61 (line in Coconut source)
    __slots__ = ()  #61 (line in Coconut source)
    _coconut_is_data = True  #61 (line in Coconut source)
    __match_args__ = ('app', 'cookies')  #61 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #61 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #61 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #61 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #61 (line in Coconut source)
    def __eq__(self, other):  #61 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #61 (line in Coconut source)
    def __hash__(self):  #61 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #61 (line in Coconut source)
    if not TYPE_CHECKING:  #61 (line in Coconut source)
        app: Application  #61 (line in Coconut source)
        cookies: IORef[ClientCookies]  #61 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #61 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #61 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #61 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #61 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #61 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (app, cookies,) = _coconut.data_field_getters(2)  #61 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #61 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('app', 'cookies'))  #61 (line in Coconut source)


#: type Session = ReaderT Application (StateT ClientState IO)
#: -- a ReaderT in Python too, but not over a StateT
_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #66 (line in Coconut source)
if TYPE_CHECKING:  #66 (line in Coconut source)
    Session = _coconut.TypeAliasType("Session", 'ReaderT[_Env, IO, _coconut_typevar_A_0]', type_params=(_coconut_typevar_A_0,))  # type: _coconut.typing.TypeAlias  #66 (line in Coconut source)
else:  #66 (line in Coconut source)
    Session = _coconut_type_alias('Session', 'ReaderT[_Env, IO, _coconut_typevar_A_0]', _coconut.globals(), None, None, (_coconut_typevar_A_0,))  #66 (line in Coconut source)



@_coconut_tco  #69 (line in Coconut source)
def runSession(session: Session[T.Any], app: Application) -> IO[T.Any]:  #69 (line in Coconut source)
    """
    runSession :: Session a -> Application -> IO a
    """  #72 (line in Coconut source)
    return _coconut_tail_call_of((bind))(newIORef(frozendict()), (lambda cookies: runReaderT(session, _Env(app, cookies))))  #73 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runSession)  #69 (line in Coconut source)


@_coconut_tco  #76 (line in Coconut source)
def withSession(app: Application, session: Session[T.Any]) -> IO[T.Any]:  #76 (line in Coconut source)
    """
    withSession :: Application -> Session a -> IO a
    """  #79 (line in Coconut source)
    return _coconut_tail_call_of(runSession)(session, app)  #80 (line in Coconut source)


# Cookies:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withSession)  #76 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #86 (line in Coconut source)

@_coconut_tco  #87 (line in Coconut source)
def _with_cookies(func: _coconut.typing.Callable[[IORef[ClientCookies]], IO[_coconut_typevar_A_1]]) -> Session[_coconut_typevar_A_1]:  #86 (line in Coconut source)
    def _coconut_lambda_0(env: _Env):  #87 (line in Coconut source)
        return env.cookies  #87 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_0, None, lambda: {"_Env": lambda: _Env})  #87 (line in Coconut source)



    return _coconut_tail_call_of((bind))(asks(_coconut_lambda_0), (lambda cookies: liftIO(func(cookies))))  #87 (line in Coconut source)


#: getClientCookies :: Session ClientCookies
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_cookies)  #86 (line in Coconut source)


getClientCookies: Session[ClientCookies] = _with_cookies(readIORef)  #91 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #91 (line in Coconut source)


@_coconut_tco  #94 (line in Coconut source)
def modifyClientCookies(func: _coconut.typing.Callable[[ClientCookies], ClientCookies]) -> Session[Unit]:  #94 (line in Coconut source)
    """
    modifyClientCookies :: (ClientCookies -> ClientCookies) -> Session ()
    """  #97 (line in Coconut source)
    return _coconut_tail_call_of(_with_cookies)(_coconut_complex_partial(modifyIORef, {1: func}, 2, ()))  #98 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(modifyClientCookies)  #94 (line in Coconut source)


@_coconut_tco  #101 (line in Coconut source)
def setClientCookie(cookie: SetCookie) -> Session[Unit]:  #101 (line in Coconut source)
    """
    setClientCookie :: SetCookie -> Session ()
    """  #104 (line in Coconut source)
    return _coconut_tail_call_of(modifyClientCookies)(lambda cookies: frozendict({**cookies, cookie.setCookieName: cookie}))  #105 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setClientCookie)  #101 (line in Coconut source)


@_coconut_tco  #108 (line in Coconut source)
def deleteClientCookie(name: bytes) -> Session[Unit]:  #108 (line in Coconut source)
    """
    deleteClientCookie :: ByteString -> Session ()
    """  #111 (line in Coconut source)
    return _coconut_tail_call_of(modifyClientCookies)(  #112 (line in Coconut source)
        lambda cookies: frozendict(  #113 (line in Coconut source)
            {other: cookie for other, cookie in cookies.items() if other != name}))  #114 (line in Coconut source)


# Requests:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(deleteClientCookie)  #108 (line in Coconut source)


class SRequest(_coconut.NamedTuple("SRequest", [("simpleRequest", 'Request'), ("simpleRequestBody", 'bytes')])):  #122 (line in Coconut source)
    """
    data SRequest = SRequest {simpleRequest :: Request, simpleRequestBody :: ByteString}
    """  #125 (line in Coconut source)


    __slots__ = ()  #122 (line in Coconut source)
    _coconut_is_data = True  #122 (line in Coconut source)
    __match_args__ = ('simpleRequest', 'simpleRequestBody')  #122 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #122 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #122 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #122 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #122 (line in Coconut source)
    def __eq__(self, other):  #122 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #122 (line in Coconut source)
    def __hash__(self):  #122 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #122 (line in Coconut source)
    if not TYPE_CHECKING:  #122 (line in Coconut source)
        simpleRequest: Request  #122 (line in Coconut source)
        simpleRequestBody: bytes  #122 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #122 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #122 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #122 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #122 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #122 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (simpleRequest, simpleRequestBody,) = _coconut.data_field_getters(2)  #122 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #122 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('simpleRequest', 'simpleRequestBody'))  #122 (line in Coconut source)

class SResponse(_coconut.NamedTuple("SResponse", [("simpleStatus", 'Status'), ("simpleHeaders", 'ResponseHeaders'), ("simpleBody", 'bytes')])):  #128 (line in Coconut source)
    """
    data SResponse = SResponse {simpleStatus :: Status, simpleHeaders :: ResponseHeaders, simpleBody :: ByteString}
    """  #131 (line in Coconut source)
    __slots__ = ()  #128 (line in Coconut source)
    _coconut_is_data = True  #128 (line in Coconut source)
    __match_args__ = ('simpleStatus', 'simpleHeaders', 'simpleBody')  #128 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #128 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #128 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #128 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #128 (line in Coconut source)
    def __eq__(self, other):  #128 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #128 (line in Coconut source)
    def __hash__(self):  #128 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #128 (line in Coconut source)
    if not TYPE_CHECKING:  #128 (line in Coconut source)
        simpleStatus: Status  #128 (line in Coconut source)
        simpleHeaders: ResponseHeaders  #128 (line in Coconut source)
        simpleBody: bytes  #128 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #128 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #128 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #128 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #128 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #128 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (simpleStatus, simpleHeaders, simpleBody,) = _coconut.data_field_getters(3)  #128 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #128 (line in Coconut source)
    __record_syntax__ = True  #132 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('simpleStatus', 'simpleHeaders', 'simpleBody'))  #132 (line in Coconut source)

@_coconut_tco  #135 (line in Coconut source)
def _record_response(ref: IORef[T.Any], res: Response) -> IO[ResponseReceived]:  #135 (line in Coconut source)
    status, headers, with_body = responseToStream(res)  #136 (line in Coconut source)
    pieces: T.List[bytes] = []  #137 (line in Coconut source)
    write = lambda piece: IO(  #138 (line in Coconut source)
        lambda: ident((), side_effect=lambda _: pieces.append(_built(piece))))  #139 (line in Coconut source)
    return _coconut_tail_call_of((bind))(with_body(lambda body: body(write, IO.__pure__(()))), (lambda _: ((bind)(  #141 (line in Coconut source)
        writeIORef(ref, SResponse(status, headers, b"".join(pieces))),  #142 (line in Coconut source)
        (lambda _: IO.__pure__(ResponseReceived()))))))  #143 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_record_response)  #135 (line in Coconut source)


@_coconut_tco  #147 (line in Coconut source)
def _built(piece: T.Any) -> bytes:  #147 (line in Coconut source)
    if (_coconut.isinstance)(piece, bytes):  #148 (line in Coconut source)
        return piece  #148 (line in Coconut source)
    return _coconut_tail_call_of(toLazyByteString)(piece)  #148 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_built)  #147 (line in Coconut source)


@_coconut_tco  #152 (line in Coconut source)
def _answer_of(app: Application, req: Request) -> IO[SResponse]:  #152 (line in Coconut source)
    return _coconut_tail_call_of((bind))(newIORef(None),  #153 (line in Coconut source)
        (lambda ref: (bind)(app(req, _coconut_partial(_record_response, ref)), (lambda _: readIORef(ref)))))  #154 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_answer_of)  #152 (line in Coconut source)


@_coconut_tco  #158 (line in Coconut source)
def _cookies_for(req: Request, now: T.Any, cookies: ClientCookies) -> Request:  #158 (line in Coconut source)
    path = b"/" + "/".join(req.pathInfo).encode()  #159 (line in Coconut source)
    is_sent = lambda cookie: (  #160 (line in Coconut source)
        maybe(True, (_coconut_left_section(_coconut.operator.lt, now)), cookie.setCookieExpires)  #161 (line in Coconut source)
        and maybe(True, path.startswith, cookie.setCookiePath))  #162 (line in Coconut source)
    pairs = [  #164 (line in Coconut source)
        (cookie.setCookieName, cookie.setCookieValue)  #165 (line in Coconut source)
        for cookie in cookies.values()  #166 (line in Coconut source)
        if is_sent(cookie)]  #167 (line in Coconut source)
    if pairs:  #173 (line in Coconut source)
        return _coconut_tail_call_of(req._replace)(  #170 (line in Coconut source)
                requestHeaders=[(hCookie, renderCookiesBS(pairs)), *req.requestHeaders])  #171 (line in Coconut source)
    return req  #173 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_cookies_for)  #158 (line in Coconut source)


@do  #178 (line in Coconut source)
@_coconut_lazy_annotated  #179 (line in Coconut source)
async def request(req: Request) -> Session[SResponse]:  #179 (line in Coconut source)
    """
    request :: Request -> Session SResponse
    """  #182 (line in Coconut source)
    def _coconut_lambda_1(env: _Env):  #183 (line in Coconut source)
        return env.app  #183 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_1, None, lambda: {"_Env": lambda: _Env})  #183 (line in Coconut source)



    app = await asks(_coconut_lambda_1)  #183 (line in Coconut source)
    cookies = await getClientCookies  #184 (line in Coconut source)
    now = await liftIO(getCurrentTime)  #185 (line in Coconut source)
    response = await liftIO(_answer_of(app, _cookies_for(req, now, cookies)))  #186 (line in Coconut source)
    new = [  #187 (line in Coconut source)
        parseSetCookie(value)  #188 (line in Coconut source)
        for name, value in response.simpleHeaders  #189 (line in Coconut source)
        if name == _SET_COOKIE]  #190 (line in Coconut source)
    await modifyClientCookies(  #192 (line in Coconut source)
        lambda old: frozendict({**old, **{cookie.setCookieName: cookie for cookie in new}}))  #193 (line in Coconut source)
    return ReaderT.__pure__(response)  #195 (line in Coconut source)



_SET_COOKIE = mk(b"Set-Cookie")  #198 (line in Coconut source)


@_coconut_tco  #201 (line in Coconut source)
def srequest(req: SRequest) -> Session[SResponse]:  #201 (line in Coconut source)
    """
    srequest :: SRequest -> Session SResponse
    -- request, with a body
    """  #205 (line in Coconut source)
    return _coconut_tail_call_of((bind))(liftIO(newIORef(req.simpleRequestBody)), (lambda ref: (  #206 (line in Coconut source)
        request(  #207 (line in Coconut source)
            _with_length(  #208 (line in Coconut source)
                req, setRequestBodyChunks(IO(lambda: _take_all(ref)), req.simpleRequest))))))  #209 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(srequest)  #201 (line in Coconut source)


@_coconut_tco  #215 (line in Coconut source)
def _with_length(req: SRequest, sent: Request) -> Request:  #215 (line in Coconut source)
    """Saying how long the body is, as a server would, unless the request says already."""  #216 (line in Coconut source)
    if (sent.requestBodyLength == KnownLength(0)):  #218 (line in Coconut source)
        return _coconut_tail_call_of(sent._replace)(requestBodyLength=KnownLength(len(req.simpleRequestBody)))  #217 (line in Coconut source)
    return sent  #219 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_length)  #215 (line in Coconut source)


def _take_all(ref: IORef[bytes]) -> bytes:  #222 (line in Coconut source)
    return ident(unIO(readIORef(ref)), side_effect=lambda _: unIO(writeIORef(ref, b"")))  #223 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_take_all)  #222 (line in Coconut source)


@_coconut_tco  #226 (line in Coconut source)
def setPath(req: Request, path: _coconut.typing.Union[bytes, str]) -> Request:  #226 (line in Coconut source)
    """
    setPath :: Request -> ByteString -> Request
    -- the path, and the query that's after a question mark in it
    """  #230 (line in Coconut source)
    segments, query = decodePath(_to_bytes(path))  #231 (line in Coconut source)
    return _coconut_tail_call_of(req._replace)(  #232 (line in Coconut source)
        pathInfo=segments,  #233 (line in Coconut source)
        rawPathInfo=toLazyByteString(encodePathSegments(segments)) or b"/",  #234 (line in Coconut source)
        queryString=query,  #235 (line in Coconut source)
        rawQueryString=renderQuery(True, query))  #236 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setPath)  #226 (line in Coconut source)


@_coconut_tco  #240 (line in Coconut source)
def setRawPathInfo(req: Request, path: _coconut.typing.Union[bytes, str]) -> Request:  #240 (line in Coconut source)
    """
    setRawPathInfo :: Request -> ByteString -> Request
    """  #243 (line in Coconut source)
    return _coconut_tail_call_of(req._replace)(  #244 (line in Coconut source)
        rawPathInfo=_to_bytes(path), pathInfo=decodePathSegments(_to_bytes(path)))  #245 (line in Coconut source)


# Assertions:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setRawPathInfo)  #240 (line in Coconut source)


@_coconut_tco  #252 (line in Coconut source)
def _assert(ok: bool, message: _coconut.typing.Callable[[], str]) -> Session[Unit]:  #252 (line in Coconut source)
    return _coconut_tail_call_of(liftIO)(IO.__pure__(()) if ok else _HUnit.assertFailure(message()))  #253 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_assert)  #252 (line in Coconut source)


@_coconut_tco  #256 (line in Coconut source)
def assertStatus(code: int, res: SResponse) -> Session[Unit]:  #256 (line in Coconut source)
    """
    assertStatus :: HasCallStack => Int -> SResponse -> Session ()
    """  #259 (line in Coconut source)
    _coconut_where_actual_0 = res.simpleStatus.statusCode  #263 (line in Coconut source)


    return _coconut_tail_call_of(_assert)(  #260 (line in Coconut source)
        code == _coconut_where_actual_0, lambda: f"Expected status code {code}, but received {_coconut_where_actual_0}")  #261 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(assertStatus)  #256 (line in Coconut source)


@_coconut_tco  #266 (line in Coconut source)
def assertContentType(content_type: _coconut.typing.Union[bytes, str], res: SResponse) -> Session[Unit]:  #266 (line in Coconut source)
    """
    assertContentType :: HasCallStack => ByteString -> SResponse -> Session ()
    -- (whatever's after a semicolon in either of them doesn't count)
    """  #270 (line in Coconut source)
    _coconut_case_match_to_0 = lookup(hContentType, res.simpleHeaders)  #271 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #272 (line in Coconut source)
    if TYPE_CHECKING:  #272 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #272 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #272 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #272 (line in Coconut source)
        if _coconut_match_temp_0 is not None:  #272 (line in Coconut source)
            _coconut_case_match_check_0 = True  #272 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #272 (line in Coconut source)
        return _coconut_tail_call_of(_assert)(False,  #272 (line in Coconut source)
            lambda: f"Expected content type {_to_bytes(content_type)}, but no content type provided")  #274 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #276 (line in Coconut source)
        if TYPE_CHECKING:  #276 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #276 (line in Coconut source)
            _coconut_match_set_name_actual = _coconut.unmatched  #276 (line in Coconut source)
            actual = _coconut.unmatched  #276 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #276 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_match_fields(_coconut_case_match_to_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #276 (line in Coconut source)
            if _coconut_match_temp_1 is not None:  #276 (line in Coconut source)
                _coconut_match_set_name_actual = _coconut_match_temp_1[0]  #276 (line in Coconut source)
                _coconut_case_match_check_0 = True  #276 (line in Coconut source)
        if _coconut_case_match_check_0:  #276 (line in Coconut source)
            actual = _coconut_match_set_name_actual  #276 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #276 (line in Coconut source)
            return _coconut_tail_call_of(_assert)(  #276 (line in Coconut source)
                _to_bytes(content_type).split(b";")[0] == actual.split(b";")[0],  #277 (line in Coconut source)
                lambda: f"Expected content type {_to_bytes(content_type)}, but received {actual}")  #278 (line in Coconut source)


    if _coconut_case_match_check_0 is False:  #271 (line in Coconut source)
        if TYPE_CHECKING:  #271 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #271 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Just, 1)[0] or Just):  #271 (line in Coconut source)
                _coconut.match_already_handled()  #271 (line in Coconut source)
            else:  #271 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_0)  #271 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #271 (line in Coconut source)

    raise _coconut_MatchError('match lookup(hContentType, res.simpleHeaders):', _coconut_case_match_to_0)  #271 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(assertContentType)  #266 (line in Coconut source)


@_coconut_tco  #282 (line in Coconut source)
def assertBody(body: bytes, res: SResponse) -> Session[Unit]:  #282 (line in Coconut source)
    """
    assertBody :: HasCallStack => ByteString -> SResponse -> Session ()
    """  #285 (line in Coconut source)
    return _coconut_tail_call_of(_assert)(  #286 (line in Coconut source)
        body == res.simpleBody,  #287 (line in Coconut source)
        lambda: f"Expected response body {body}, but received {res.simpleBody}")  #288 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(assertBody)  #282 (line in Coconut source)


@_coconut_tco  #292 (line in Coconut source)
def assertBodyContains(piece: bytes, res: SResponse) -> Session[Unit]:  #292 (line in Coconut source)
    """
    assertBodyContains :: HasCallStack => ByteString -> SResponse -> Session ()
    """  #295 (line in Coconut source)
    return _coconut_tail_call_of(_assert)(  #296 (line in Coconut source)
        piece in res.simpleBody,  #297 (line in Coconut source)
        lambda: f"Expected response body to contain {piece}, but received {res.simpleBody}")  #298 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(assertBodyContains)  #292 (line in Coconut source)


@_coconut_tco  #302 (line in Coconut source)
def assertHeader(name: T.Any, value: bytes, res: SResponse) -> Session[Unit]:  #302 (line in Coconut source)
    """
    assertHeader :: HasCallStack => CI ByteString -> ByteString -> SResponse -> Session ()
    """  #305 (line in Coconut source)
    _coconut_case_match_to_1 = lookup(_header_name(name), res.simpleHeaders)  #306 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #307 (line in Coconut source)
    if TYPE_CHECKING:  #307 (line in Coconut source)
        _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #307 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_1, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #307 (line in Coconut source)
        _coconut_match_temp_2 = _coconut_match_fields(_coconut_case_match_to_1, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #307 (line in Coconut source)
        if _coconut_match_temp_2 is not None:  #307 (line in Coconut source)
            _coconut_case_match_check_1 = True  #307 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #307 (line in Coconut source)
        return _coconut_tail_call_of(_assert)(  #307 (line in Coconut source)
            False, lambda: f"Expected header {name} to be {value}, but it was not present")  #308 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #310 (line in Coconut source)
        if TYPE_CHECKING:  #310 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #310 (line in Coconut source)
            _coconut_match_set_name_actual = _coconut.unmatched  #310 (line in Coconut source)
            actual = _coconut.unmatched  #310 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #310 (line in Coconut source)
            _coconut_match_temp_3 = _coconut_match_fields(_coconut_case_match_to_1, Just, 'Just', 1)  # type: _coconut_matched_fields  #310 (line in Coconut source)
            if _coconut_match_temp_3 is not None:  #310 (line in Coconut source)
                _coconut_match_set_name_actual = _coconut_match_temp_3[0]  #310 (line in Coconut source)
                _coconut_case_match_check_1 = True  #310 (line in Coconut source)
        if _coconut_case_match_check_1:  #310 (line in Coconut source)
            actual = _coconut_match_set_name_actual  #310 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #310 (line in Coconut source)
            return _coconut_tail_call_of(_assert)(  #310 (line in Coconut source)
                actual == value,  #311 (line in Coconut source)
                lambda: f"Expected header {name} to be {value}, but received {actual}")  #312 (line in Coconut source)


    if _coconut_case_match_check_1 is False:  #306 (line in Coconut source)
        if TYPE_CHECKING:  #306 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #306 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Just, 1)[0] or Just):  #306 (line in Coconut source)
                _coconut.match_already_handled()  #306 (line in Coconut source)
            else:  #306 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_1)  #306 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_1)  #306 (line in Coconut source)

    raise _coconut_MatchError('match lookup(_header_name(name), res.simpleHeaders):', _coconut_case_match_to_1)  #306 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(assertHeader)  #302 (line in Coconut source)


@_coconut_tco  #316 (line in Coconut source)
def assertNoHeader(name: T.Any, res: SResponse) -> Session[Unit]:  #316 (line in Coconut source)
    """
    assertNoHeader :: HasCallStack => CI ByteString -> SResponse -> Session ()
    """  #319 (line in Coconut source)
    _coconut_case_match_to_2 = lookup(_header_name(name), res.simpleHeaders)  #320 (line in Coconut source)
    _coconut_case_match_check_2 = False  # type: _coconut.bool  #321 (line in Coconut source)
    if TYPE_CHECKING:  #321 (line in Coconut source)
        _coconut_case_match_to_2_orig = _coconut_case_match_to_2  #321 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_2, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #321 (line in Coconut source)
        _coconut_match_temp_4 = _coconut_match_fields(_coconut_case_match_to_2, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #321 (line in Coconut source)
        if _coconut_match_temp_4 is not None:  #321 (line in Coconut source)
            _coconut_case_match_check_2 = True  #321 (line in Coconut source)
    if _coconut_case_match_check_2 is True:  #321 (line in Coconut source)
        return _coconut_tail_call_of(_assert)(True, lambda: "")  #321 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #322 (line in Coconut source)
        if TYPE_CHECKING:  #322 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #322 (line in Coconut source)
            _coconut_match_set_name_actual = _coconut.unmatched  #322 (line in Coconut source)
            actual = _coconut.unmatched  #322 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #322 (line in Coconut source)
            _coconut_match_temp_5 = _coconut_match_fields(_coconut_case_match_to_2, Just, 'Just', 1)  # type: _coconut_matched_fields  #322 (line in Coconut source)
            if _coconut_match_temp_5 is not None:  #322 (line in Coconut source)
                _coconut_match_set_name_actual = _coconut_match_temp_5[0]  #322 (line in Coconut source)
                _coconut_case_match_check_2 = True  #322 (line in Coconut source)
        if _coconut_case_match_check_2:  #322 (line in Coconut source)
            actual = _coconut_match_set_name_actual  #322 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #322 (line in Coconut source)
            return _coconut_tail_call_of(_assert)(  #322 (line in Coconut source)
                False, lambda: f"Unexpected header {name} containing {actual}")  #323 (line in Coconut source)


    if _coconut_case_match_check_2 is False:  #320 (line in Coconut source)
        if TYPE_CHECKING:  #320 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #320 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_2, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing) or _coconut.isinstance(_coconut_case_match_to_2, _coconut.unhandled_data_type(Just, 1)[0] or Just):  #320 (line in Coconut source)
                _coconut.match_already_handled()  #320 (line in Coconut source)
            else:  #320 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_2)  #320 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_2)  #320 (line in Coconut source)

    raise _coconut_MatchError('match lookup(_header_name(name), res.simpleHeaders):', _coconut_case_match_to_2)  #320 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(assertNoHeader)  #316 (line in Coconut source)


@_coconut_tco  #327 (line in Coconut source)
def assertClientCookieExists(message: str, name: bytes) -> Session[Unit]:  #327 (line in Coconut source)
    """
    assertClientCookieExists :: HasCallStack => String -> ByteString -> Session ()
    """  #330 (line in Coconut source)
    return _coconut_tail_call_of((bind))(getClientCookies, (lambda cookies: _assert(name in cookies, lambda: message)))  #331 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(assertClientCookieExists)  #327 (line in Coconut source)


@_coconut_tco  #334 (line in Coconut source)
def assertNoClientCookieExists(message: str, name: bytes) -> Session[Unit]:  #334 (line in Coconut source)
    """
    assertNoClientCookieExists :: HasCallStack => String -> ByteString -> Session ()
    """  #337 (line in Coconut source)
    return _coconut_tail_call_of((bind))(getClientCookies, (lambda cookies: _assert(name not in cookies, lambda: message)))  #338 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(assertNoClientCookieExists)  #334 (line in Coconut source)


@_coconut_tco  #341 (line in Coconut source)
def assertClientCookieValue(message: str, name: bytes, value: bytes) -> Session[Unit]:  #341 (line in Coconut source)
    """
    assertClientCookieValue :: HasCallStack => String -> ByteString -> ByteString -> Session ()
    """  #344 (line in Coconut source)
    return _coconut_tail_call_of((bind))(getClientCookies, (lambda cookies: _assert(  #345 (line in Coconut source)
        name in cookies and cookies[name].setCookieValue == value, lambda: message)))  #346 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(assertClientCookieValue)  #341 (line in Coconut source)


__all__ = [  #350 (line in Coconut source)
    "runSession",  #351 (line in Coconut source)
    "withSession",  #352 (line in Coconut source)
    "getClientCookies",  #353 (line in Coconut source)
    "modifyClientCookies",  #354 (line in Coconut source)
    "setClientCookie",  #355 (line in Coconut source)
    "deleteClientCookie",  #356 (line in Coconut source)
    "SRequest",  #357 (line in Coconut source)
    "SResponse",  #358 (line in Coconut source)
    "srequest",  #359 (line in Coconut source)
    "setPath",  #360 (line in Coconut source)
    "setRawPathInfo",  #361 (line in Coconut source)
    "assertStatus",  #362 (line in Coconut source)
    "assertContentType",  #363 (line in Coconut source)
    "assertBody",  #364 (line in Coconut source)
    "assertBodyContains",  #365 (line in Coconut source)
    "assertHeader",  #366 (line in Coconut source)
    "assertNoHeader",  #367 (line in Coconut source)
    "assertClientCookieExists",  #368 (line in Coconut source)
    "assertNoClientCookieExists",  #369 (line in Coconut source)
    "assertClientCookieValue",  #370 (line in Coconut source)
    "ClientCookies",  #371 (line in Coconut source)
    "Session",  #372 (line in Coconut source)
    "defaultRequest",  #373 (line in Coconut source)
    "request"]  #374 (line in Coconut source)
