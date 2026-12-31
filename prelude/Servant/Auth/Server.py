#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x65a3f8af

# Compiled with Coconut version 3.4.0-post_dev117
# This file was compiled from ../../../prelude-source/Servant/Auth/Server.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Servant.Auth.Server (the servant-auth-server package): checking who a request
is from, for an Auth in a Servant API.

    @deriving(Ord)
    data User(name: str, email: str)

    protected = "name" / Get([JSON], str) | "email" / Get([JSON], str)
    login = "login" / ReqBody([JSON], Login) / Post([JSON], WithHeaders(
        [Header("Set-Cookie", SetCookie), Header("Set-Cookie", SetCookie)], NoContent
    ))
    api = Auth([JWT, Cookie], User) / protected | login

    case def serveProtected:
        type(result: AuthResult[User]) -> T.Any
        case(Authenticated(user)) = (() => return_(user.name), () => return_(user.email))
        case(_) = throwAll(protected, err401)

    @do
    async def serveLogin(login: Login) -> Handler[Headers[NoContent]]:
        user = ...  # whoever that is, or a throwError(err401)
        accept = await liftIO(acceptLogin(cookieSettings, jwtSettings, user))
        return maybe(throwError(err401), accept => return_(accept(NoContent())), accept)

    key = await generateKey  # or readKey(path), so that tokens still work after a restart
    jwtSettings = defaultJWTSettings(key)
    context = [defaultCookieSettings, jwtSettings]
    serveWithContext(api, context, (serveProtected, serveLogin))

The context always has to have the JWTSettings and CookieSettings, and a
BasicAuthCfg if one of the ways is BasicAuth. Whenever somebody is
Authenticated, the response has new cookies for them, so that they stay logged
in for as long as they keep coming back.

Anyone can read what's in a token, though they can't change it. It holds the
user as JSON, in its "dat" claim, unless their type has a __toJWT__() method and
a static __fromJWT__(claims) of its own, to and from a Web.JWT.JWTClaimsSet.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev117', '39', True)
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
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _coconut_except_star, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_iterable_types, _coconut_match_take, _coconut_match_rest, _coconut_match_iterators, _coconut_pattern_iterators, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_fields_eq, _coconut_fields_hash, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias, _coconut_star_import, _coconut_header_vars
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



import os as _os  #40 (line in Coconut source)
import types as _types  #41 (line in Coconut source)
if TYPE_CHECKING:  #42 (line in Coconut source)
    import typing as T  #42 (line in Coconut source)
else:  #42 (line in Coconut source)
    try:  #42 (line in Coconut source)
        T = _coconut.typing  #42 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #42 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #42 (line in Coconut source)

from prelude.base.classes import Monadic  #44 (line in Coconut source)
from prelude.base.classes import asActionOf  #44 (line in Coconut source)
from prelude.base.do_notation import do  #45 (line in Coconut source)
from prelude.base.instances import defines  #46 (line in Coconut source)
from prelude.base.instances import instance  #46 (line in Coconut source)
from prelude.base.instances import method  #46 (line in Coconut source)
from prelude.base.instances import noInstance  #46 (line in Coconut source)
from prelude.base.io import IO  #47 (line in Coconut source)
from prelude.base.io import asIO  #47 (line in Coconut source)
from prelude.base.types import Either  #48 (line in Coconut source)
from prelude.base.types import Just  #48 (line in Coconut source)
from prelude.base.types import Left  #48 (line in Coconut source)
from prelude.base.types import Maybe  #48 (line in Coconut source)
from prelude.base.types import Right  #48 (line in Coconut source)
from prelude.base.types import Unit  #48 (line in Coconut source)
from prelude.base.types import either  #48 (line in Coconut source)
from prelude.base.types import maybe  #48 (line in Coconut source)
from prelude.base.types import nothing  #48 (line in Coconut source)
from prelude.Control.Monad.Except import throwError  #59 (line in Coconut source)
from prelude.Crypto.Random import getRandomBytes  #60 (line in Coconut source)
from prelude.Data.Aeson import parseJSON  #61 (line in Coconut source)
from prelude.Data.Aeson import toJSON  #61 (line in Coconut source)
from prelude.Data.ByteArray import constEq  #62 (line in Coconut source)
import prelude.Data.ByteString as _B  #63 (line in Coconut source)
from prelude.Data.ByteString.Base64 import encode as encodeBase64  #64 (line in Coconut source)
from prelude.Data.CaseInsensitive import mk  #65 (line in Coconut source)
from prelude.Data.List import lookup  #66 (line in Coconut source)
from prelude.Data.Time.Calendar import ModifiedJulianDay  #67 (line in Coconut source)
from prelude.Data.Time.Clock import DiffTime  #68 (line in Coconut source)
from prelude.Data.Time.Clock import UTCTime  #68 (line in Coconut source)
from prelude.Data.Time.Clock import secondsToDiffTime  #68 (line in Coconut source)
from prelude.Data.Time.Clock.POSIX import getPOSIXTime  #69 (line in Coconut source)
from prelude.Data.Time.Clock.POSIX import utcTimeToPOSIXSeconds  #69 (line in Coconut source)
from prelude.Network.HTTP.Types.Header import Header  #70 (line in Coconut source)
from prelude.Network.HTTP.Types.Header import hAuthorization  #70 (line in Coconut source)
from prelude.Network.HTTP.Types.Header import hCookie  #70 (line in Coconut source)
from prelude.Network.HTTP.Types.Header import hSetCookie  #70 (line in Coconut source)
from prelude.Network.HTTP.Types.Method import methodGet  #71 (line in Coconut source)
from prelude.Network.Wai import Request  #72 (line in Coconut source)
import prelude.Servant.API.Internal as _A  #73 (line in Coconut source)
from prelude.Servant.API.Internal import Api  #74 (line in Coconut source)
from prelude.Servant.API.Internal import BasicAuthData  #74 (line in Coconut source)
from prelude.Servant.API.ResponseHeaders import Headers  #75 (line in Coconut source)
from prelude.Servant.API.ResponseHeaders import addHeader  #75 (line in Coconut source)
from prelude.Servant.Auth import Auth  #76 (line in Coconut source)
from prelude.Servant.Auth import AuthResult  #76 (line in Coconut source)
from prelude.Servant.Auth import Authenticated  #76 (line in Coconut source)
from prelude.Servant.Auth import BadPassword  #76 (line in Coconut source)
from prelude.Servant.Auth import BasicAuth  #76 (line in Coconut source)
from prelude.Servant.Auth import Cookie  #76 (line in Coconut source)
from prelude.Servant.Auth import Indefinite  #76 (line in Coconut source)
from prelude.Servant.Auth import JWT  #76 (line in Coconut source)
from prelude.Servant.Auth import NoSuchUser  #76 (line in Coconut source)
from prelude.Servant.Internal import ServerError  #87 (line in Coconut source)
from prelude.Servant.Server import err401  #88 (line in Coconut source)
from prelude.Servant.Server.Internal import AddingHeaders  #89 (line in Coconut source)
from prelude.Servant.Server.Internal import AuthStage  #89 (line in Coconut source)
from prelude.Servant.Server.Internal import Check  #89 (line in Coconut source)
from prelude.Servant.Server.Internal import Context  #89 (line in Coconut source)
from prelude.Servant.Server.Internal import Matched  #89 (line in Coconut source)
from prelude.Servant.Server.Internal import decodeBAHdr  #89 (line in Coconut source)
from prelude.Servant.Server.Internal import getContextEntry  #89 (line in Coconut source)
from prelude.Servant.Server.Internal import responseServerError  #89 (line in Coconut source)
from prelude.typevars import TypeForm  #99 (line in Coconut source)
from prelude.Web.Cookie import Cookies  #100 (line in Coconut source)
from prelude.Web.Cookie import SameSiteOption  #100 (line in Coconut source)
from prelude.Web.Cookie import SetCookie  #100 (line in Coconut source)
from prelude.Web.Cookie import defaultSetCookie  #100 (line in Coconut source)
from prelude.Web.Cookie import parseCookies  #100 (line in Coconut source)
from prelude.Web.Cookie import renderSetCookieBS  #100 (line in Coconut source)
from prelude.Web.Cookie import sameSiteLax  #100 (line in Coconut source)
import prelude.Web.JWT as _JWT  #109 (line in Coconut source)


# Settings:


class JWTSettings(_coconut.NamedTuple("JWTSettings", [("signingKey", '_JWT.EncodeSigner'), ("validationKeys", 'IO[_coconut.typing.Sequence[_JWT.VerifySigner]]'), ("audienceMatches", '_coconut.typing.Callable[[_JWT.StringOrURI], bool]')])):  #115 (line in Coconut source)
    """
    data JWTSettings = JWTSettings
        { signingKey :: JWK, jwtAlg :: Maybe Alg
        , validationKeys :: IO JWKSet, audienceMatches :: StringOrURI -> IsMatch }
    -- audienceMatches says whether a token that names who it's for is for us.
    --  A key only goes with one algorithm here, so there's no jwtAlg.
    """  #126 (line in Coconut source)


    __slots__ = ()  #115 (line in Coconut source)
    _coconut_is_data = True  #115 (line in Coconut source)
    __match_args__ = ('signingKey', 'validationKeys', 'audienceMatches')  #115 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #115 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #115 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #115 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #115 (line in Coconut source)
    def __eq__(self, other):  #115 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #115 (line in Coconut source)
    def __hash__(self):  #115 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #115 (line in Coconut source)
    if not TYPE_CHECKING:  #115 (line in Coconut source)
        signingKey: _JWT.EncodeSigner  #115 (line in Coconut source)
        validationKeys: IO[_coconut.typing.Sequence[_JWT.VerifySigner]]  #115 (line in Coconut source)
        audienceMatches: _coconut.typing.Callable[[_JWT.StringOrURI], bool]  #115 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #115 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #115 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #115 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #115 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #115 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (signingKey, validationKeys, audienceMatches,) = _coconut.data_field_getters(3)  #115 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #115 (line in Coconut source)
    def __new__(cls,  #115 (line in Coconut source)
        signingKey: _JWT.EncodeSigner,  #116 (line in Coconut source)
        validationKeys: IO[_coconut.typing.Sequence[_JWT.VerifySigner]],  #117 (line in Coconut source)
        audienceMatches: _coconut.typing.Callable[[_JWT.StringOrURI], bool]=const(True)):  #118 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (signingKey, validationKeys, audienceMatches))  #115 (line in Coconut source)
    if not TYPE_CHECKING:  #115 (line in Coconut source)
        _coconut_data_defaults = {2: __new__.__defaults__[0]}  #115 (line in Coconut source)
        _field_defaults = {"audienceMatches": __new__.__defaults__[0]}  #115 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('signingKey', 'validationKeys', 'audienceMatches'))  #115 (line in Coconut source)

def defaultJWTSettings(key: _JWT.EncodeSigner) -> JWTSettings:  #129 (line in Coconut source)
    """
    defaultJWTSettings :: JWK -> JWTSettings
    -- which use one key both to make tokens and to check them
    """  #133 (line in Coconut source)
    return JWTSettings(key, IO.__pure__([_JWT.toVerify(key),]))  #134 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(defaultJWTSettings)  #129 (line in Coconut source)


class XsrfCookieSettings(_coconut.NamedTuple("XsrfCookieSettings", [("xsrfCookieName", 'bytes'), ("xsrfCookiePath", 'Maybe[bytes]'), ("xsrfHeaderName", 'bytes'), ("xsrfExcludeGet", 'bool')])):  #137 (line in Coconut source)
    """
    data XsrfCookieSettings = XsrfCookieSettings
        { xsrfCookieName :: ByteString, xsrfCookiePath :: Maybe ByteString
        , xsrfHeaderName :: ByteString, xsrfExcludeGet :: Bool }
    -- a page has to send the cookie's value back in the header, though not for
    --  a GET with xsrfExcludeGet
    """  #149 (line in Coconut source)
    __slots__ = ()  #137 (line in Coconut source)
    _coconut_is_data = True  #137 (line in Coconut source)
    __match_args__ = ('xsrfCookieName', 'xsrfCookiePath', 'xsrfHeaderName', 'xsrfExcludeGet')  #137 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #137 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #137 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #137 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #137 (line in Coconut source)
    def __eq__(self, other):  #137 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #137 (line in Coconut source)
    def __hash__(self):  #137 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #137 (line in Coconut source)
    if not TYPE_CHECKING:  #137 (line in Coconut source)
        xsrfCookieName: bytes  #137 (line in Coconut source)
        xsrfCookiePath: Maybe[bytes]  #137 (line in Coconut source)
        xsrfHeaderName: bytes  #137 (line in Coconut source)
        xsrfExcludeGet: bool  #137 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #137 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #137 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #137 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #137 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #137 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (xsrfCookieName, xsrfCookiePath, xsrfHeaderName, xsrfExcludeGet,) = _coconut.data_field_getters(4)  #137 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #137 (line in Coconut source)
    def __new__(cls,  #137 (line in Coconut source)
        xsrfCookieName: bytes=b"XSRF-TOKEN",  #138 (line in Coconut source)
        xsrfCookiePath: Maybe[bytes]=Just(b"/"),  #139 (line in Coconut source)
        xsrfHeaderName: bytes=b"X-XSRF-TOKEN",  #140 (line in Coconut source)
        xsrfExcludeGet: bool=False):  #141 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (xsrfCookieName, xsrfCookiePath, xsrfHeaderName, xsrfExcludeGet))  #137 (line in Coconut source)
    if not TYPE_CHECKING:  #137 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2], 3: __new__.__defaults__[3]}  #137 (line in Coconut source)
        _field_defaults = {"xsrfCookieName": __new__.__defaults__[0], "xsrfCookiePath": __new__.__defaults__[1], "xsrfHeaderName": __new__.__defaults__[2], "xsrfExcludeGet": __new__.__defaults__[3]}  #137 (line in Coconut source)
    __record_syntax__ = True  #150 (line in Coconut source)


    #: defaultXsrfCookieSettings :: XsrfCookieSettings
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('xsrfCookieName', 'xsrfCookiePath', 'xsrfHeaderName', 'xsrfExcludeGet'))  #150 (line in Coconut source)

defaultXsrfCookieSettings: XsrfCookieSettings = XsrfCookieSettings()  #154 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #154 (line in Coconut source)


class CookieSettings(_coconut.NamedTuple("CookieSettings", [("cookieIsSecure", 'bool'), ("cookieMaxAge", 'Maybe[DiffTime]'), ("cookieExpires", 'Maybe[UTCTime]'), ("cookiePath", 'Maybe[bytes]'), ("cookieDomain", 'Maybe[bytes]'), ("cookieSameSite", 'SameSiteOption'), ("sessionCookieName", 'bytes'), ("cookieXsrfSetting", 'Maybe[XsrfCookieSettings]')])):  #157 (line in Coconut source)
    """
    data CookieSettings = CookieSettings
        { cookieIsSecure :: IsSecure, cookieMaxAge :: Maybe DiffTime
        , cookieExpires :: Maybe UTCTime, cookiePath :: Maybe ByteString
        , cookieDomain :: Maybe ByteString, cookieSameSite :: SameSite
        , sessionCookieName :: ByteString, cookieXsrfSetting :: Maybe XsrfCookieSettings }
    -- by default, a browser only sends the cookies over HTTPS. The SameSite is
    --  one of Web.Cookie's.
    """  #175 (line in Coconut source)
    __slots__ = ()  #157 (line in Coconut source)
    _coconut_is_data = True  #157 (line in Coconut source)
    __match_args__ = ('cookieIsSecure', 'cookieMaxAge', 'cookieExpires', 'cookiePath', 'cookieDomain', 'cookieSameSite', 'sessionCookieName', 'cookieXsrfSetting')  #157 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #157 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #157 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #157 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #157 (line in Coconut source)
    def __eq__(self, other):  #157 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #157 (line in Coconut source)
    def __hash__(self):  #157 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #157 (line in Coconut source)
    if not TYPE_CHECKING:  #157 (line in Coconut source)
        cookieIsSecure: bool  #157 (line in Coconut source)
        cookieMaxAge: Maybe[DiffTime]  #157 (line in Coconut source)
        cookieExpires: Maybe[UTCTime]  #157 (line in Coconut source)
        cookiePath: Maybe[bytes]  #157 (line in Coconut source)
        cookieDomain: Maybe[bytes]  #157 (line in Coconut source)
        cookieSameSite: SameSiteOption  #157 (line in Coconut source)
        sessionCookieName: bytes  #157 (line in Coconut source)
        cookieXsrfSetting: Maybe[XsrfCookieSettings]  #157 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #157 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #157 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #157 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #157 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #157 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (cookieIsSecure, cookieMaxAge, cookieExpires, cookiePath, cookieDomain, cookieSameSite, sessionCookieName, cookieXsrfSetting,) = _coconut.data_field_getters(8)  #157 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #157 (line in Coconut source)
    def __new__(cls,  #157 (line in Coconut source)
        cookieIsSecure: bool=True,  #158 (line in Coconut source)
        cookieMaxAge: Maybe[DiffTime]=nothing,  #159 (line in Coconut source)
        cookieExpires: Maybe[UTCTime]=nothing,  #160 (line in Coconut source)
        cookiePath: Maybe[bytes]=Just(b"/"),  #161 (line in Coconut source)
        cookieDomain: Maybe[bytes]=nothing,  #162 (line in Coconut source)
        cookieSameSite: SameSiteOption=sameSiteLax,  #163 (line in Coconut source)
        sessionCookieName: bytes=b"JWT-Cookie",  #164 (line in Coconut source)
        cookieXsrfSetting: Maybe[XsrfCookieSettings]=Just(defaultXsrfCookieSettings)):  #165 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (cookieIsSecure, cookieMaxAge, cookieExpires, cookiePath, cookieDomain, cookieSameSite, sessionCookieName, cookieXsrfSetting))  #157 (line in Coconut source)
    if not TYPE_CHECKING:  #157 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2], 3: __new__.__defaults__[3], 4: __new__.__defaults__[4], 5: __new__.__defaults__[5], 6: __new__.__defaults__[6], 7: __new__.__defaults__[7]}  #157 (line in Coconut source)
        _field_defaults = {"cookieIsSecure": __new__.__defaults__[0], "cookieMaxAge": __new__.__defaults__[1], "cookieExpires": __new__.__defaults__[2], "cookiePath": __new__.__defaults__[3], "cookieDomain": __new__.__defaults__[4], "cookieSameSite": __new__.__defaults__[5], "sessionCookieName": __new__.__defaults__[6], "cookieXsrfSetting": __new__.__defaults__[7]}  #157 (line in Coconut source)
    __record_syntax__ = True  #176 (line in Coconut source)


    #: defaultCookieSettings :: CookieSettings
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('cookieIsSecure', 'cookieMaxAge', 'cookieExpires', 'cookiePath', 'cookieDomain', 'cookieSameSite', 'sessionCookieName', 'cookieXsrfSetting'))  #176 (line in Coconut source)

defaultCookieSettings: CookieSettings = CookieSettings()  #180 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #180 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #183 (line in Coconut source)
if TYPE_CHECKING:  #183 (line in Coconut source)
    class _coconut_data_fields_BasicAuthCfg(_coconut.typing.Tuple['_coconut.typing.Callable[[BasicAuthData], IO[AuthResult[_coconut_typevar_A_0]]]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #183 (line in Coconut source)
        __match_args__ = ('fromBasicAuthData',)  #183 (line in Coconut source)
        def __new__(cls, fromBasicAuthData: '_coconut.typing.Callable[[BasicAuthData], IO[AuthResult[_coconut_typevar_A_0]]]'):  #183 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #183 (line in Coconut source)
        @_coconut.property  #183 (line in Coconut source)
        def fromBasicAuthData(self) -> '_coconut.typing.Callable[[BasicAuthData], IO[AuthResult[_coconut_typevar_A_0]]]':  #183 (line in Coconut source)
            raise _coconut.NotImplementedError()  #183 (line in Coconut source)
else:  #183 (line in Coconut source)
    class _coconut_data_fields_BasicAuthCfg(_coconut.NamedTuple("BasicAuthCfg", [("fromBasicAuthData", '_coconut.typing.Callable[[BasicAuthData], IO[AuthResult[_coconut_typevar_A_0]]]')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #183 (line in Coconut source)
        __slots__ = ()  #183 (line in Coconut source)
class BasicAuthCfg(_coconut_data_fields_BasicAuthCfg[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #183 (line in Coconut source)
    """
    type family BasicAuthCfg
    class FromBasicAuthData a where fromBasicAuthData :: BasicAuthData -> BasicAuthCfg -> IO (AuthResult a)
    -- for the context, to go with BasicAuth: who has this name and password
    """  #188 (line in Coconut source)


    # Checks:


    __slots__ = ()  #183 (line in Coconut source)
    _coconut_is_data = True  #183 (line in Coconut source)
    __match_args__ = ('fromBasicAuthData',)  #183 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #183 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #183 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #183 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #183 (line in Coconut source)
    def __eq__(self, other):  #183 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #183 (line in Coconut source)
    def __hash__(self):  #183 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #183 (line in Coconut source)
    if not TYPE_CHECKING:  #183 (line in Coconut source)
        fromBasicAuthData: _coconut.typing.Callable[[BasicAuthData], IO[AuthResult[_coconut_typevar_A_0]]]  #183 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #183 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #183 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #183 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #183 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #183 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (fromBasicAuthData,) = _coconut.data_field_getters(1)  #183 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #183 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('fromBasicAuthData',))  #183 (line in Coconut source)

_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #194 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #204 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #207 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #210 (line in Coconut source)
_coconut_typevar_B_3 = _coconut.typing.TypeVar("_coconut_typevar_B_3", infer_variance=True)  #216 (line in Coconut source)
_coconut_typevar_B_4 = _coconut.typing.TypeVar("_coconut_typevar_B_4", infer_variance=True)  #226 (line in Coconut source)
_coconut_typevar_B_5 = _coconut.typing.TypeVar("_coconut_typevar_B_5", infer_variance=True)  #235 (line in Coconut source)
if TYPE_CHECKING:  #194 (line in Coconut source)
    class _coconut_data_fields_AuthCheck(_coconut.typing.Tuple['_coconut.typing.Callable[[Request], IO[AuthResult[_coconut_typevar_A_1]]]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_1]):  #194 (line in Coconut source)
        __match_args__ = ('runAuthCheck',)  #194 (line in Coconut source)
        def __new__(cls, runAuthCheck: '_coconut.typing.Callable[[Request], IO[AuthResult[_coconut_typevar_A_1]]]'):  #194 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #194 (line in Coconut source)
        @_coconut.property  #194 (line in Coconut source)
        def runAuthCheck(self) -> '_coconut.typing.Callable[[Request], IO[AuthResult[_coconut_typevar_A_1]]]':  #194 (line in Coconut source)
            raise _coconut.NotImplementedError()  #194 (line in Coconut source)
else:  #194 (line in Coconut source)
    class _coconut_data_fields_AuthCheck(_coconut.NamedTuple("AuthCheck", [("runAuthCheck", '_coconut.typing.Callable[[Request], IO[AuthResult[_coconut_typevar_A_1]]]')]), _coconut.typing.Generic[_coconut_typevar_A_1]):  #194 (line in Coconut source)
        __slots__ = ()  #194 (line in Coconut source)
class AuthCheck(_coconut_data_fields_AuthCheck[_coconut_typevar_A_1], Monadic[_coconut_typevar_A_1], _coconut.typing.Generic[_coconut_typevar_A_1]):  #194 (line in Coconut source)
    """
    newtype AuthCheck val = AuthCheck {runAuthCheck :: Request -> IO (AuthResult val)}
    -- a way to find out who a request is from. As a Monoid (and an
    --  Alternative), it tries one way after another while they're Indefinite;
    --  as a Monad, it can ask for the Request, and stops unless it's
    --  Authenticated.
    """  #201 (line in Coconut source)

    __slots__ = ()  #194 (line in Coconut source)
    _coconut_is_data = True  #194 (line in Coconut source)
    __match_args__ = ('runAuthCheck',)  #194 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #194 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #194 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #194 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #194 (line in Coconut source)
    def __eq__(self, other):  #194 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #194 (line in Coconut source)
    def __hash__(self):  #194 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #194 (line in Coconut source)
    if not TYPE_CHECKING:  #194 (line in Coconut source)
        runAuthCheck: _coconut.typing.Callable[[Request], IO[AuthResult[_coconut_typevar_A_1]]]  #194 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #194 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #194 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #194 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #194 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (runAuthCheck,) = _coconut.data_field_getters(1)  #194 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #194 (line in Coconut source)

    @staticmethod  #203 (line in Coconut source)
    def __pure__(x: _coconut_typevar_B_0) -> AuthCheck[_coconut_typevar_B_0]:  #204 (line in Coconut source)
        return AuthCheck(lambda _: IO.__pure__(Authenticated(x)))  #205 (line in Coconut source)


    def __fmap__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_1], _coconut_typevar_B_1]) -> AuthCheck[_coconut_typevar_B_1]:  #207 (line in Coconut source)
        return AuthCheck(lambda req: self.runAuthCheck(req).__fmap__(_coconut.operator.methodcaller("__fmap__", func)))  #208 (line in Coconut source)


    def __bind__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_1], AuthCheck[_coconut_typevar_B_2]]) -> AuthCheck[_coconut_typevar_B_2]:  #210 (line in Coconut source)
        return AuthCheck(lambda req: self.runAuthCheck(req).__bind__(_coconut_partial(_go_on, func, req)))  #211 (line in Coconut source)


    @staticmethod  #213 (line in Coconut source)
    @_coconut_tco  #214 (line in Coconut source)
    def __fail__(_msg: str) -> AuthCheck[T.Any]:  #214 (line in Coconut source)
        return _coconut_tail_call_of(AuthCheck.__empty__)()  #214 (line in Coconut source)


    def __mappend__(self, other: AuthCheck[_coconut_typevar_B_3]) -> AuthCheck[_coconut.typing.Union[_coconut_typevar_A_1, _coconut_typevar_B_3]]:  #216 (line in Coconut source)
        return AuthCheck(lambda req: self.runAuthCheck(req).__bind__(  #217 (line in Coconut source)
            lambda result: other.runAuthCheck(  #218 (line in Coconut source)
                req  #219 (line in Coconut source)
            ) if (isinstance)(result, Indefinite) else IO.__pure__(result)))  #220 (line in Coconut source)


    @staticmethod  #223 (line in Coconut source)
    def __mempty__() -> AuthCheck[T.Any]:  #224 (line in Coconut source)
        return AuthCheck(lambda _: IO.__pure__(Indefinite()))  #224 (line in Coconut source)


    @_coconut_tco  #226 (line in Coconut source)
    def __alt__(  #226 (line in Coconut source)
        self, other: AuthCheck[_coconut_typevar_B_4]) -> AuthCheck[_coconut.typing.Union[_coconut_typevar_A_1, _coconut_typevar_B_4]]:  #229 (line in Coconut source)
        return _coconut_tail_call_of(self.__mappend__)(other)  #229 (line in Coconut source)


    @staticmethod  #231 (line in Coconut source)
    @_coconut_tco  #232 (line in Coconut source)
    def __empty__() -> AuthCheck[T.Any]:  #232 (line in Coconut source)
        return _coconut_tail_call_of(AuthCheck.__mempty__)()  #232 (line in Coconut source)


    @staticmethod  #234 (line in Coconut source)
    def __liftIO__(io: IO[_coconut_typevar_B_5]) -> AuthCheck[_coconut_typevar_B_5]:  #235 (line in Coconut source)
        return AuthCheck(lambda _: asIO(io).__fmap__(Authenticated))  #236 (line in Coconut source)


    @staticmethod  #238 (line in Coconut source)
    def __reader__(func: _coconut.typing.Callable[[Request], T.Any]) -> AuthCheck[T.Any]:  #239 (line in Coconut source)
        return AuthCheck(lambda req: IO.__pure__(Authenticated(func(req))))  #240 (line in Coconut source)


    def __local__(self, func: _coconut.typing.Callable[[Request], Request]) -> AuthCheck[_coconut_typevar_A_1]:  #242 (line in Coconut source)
        return AuthCheck(_coconut_base_compose(func, (self.runAuthCheck, 0, False)))  #243 (line in Coconut source)


    def __repr__(self) -> str:  #245 (line in Coconut source)
        return "<AuthCheck>"  #245 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('runAuthCheck',))  #245 (line in Coconut source)

if TYPE_CHECKING:  #248 (line in Coconut source)
    @_coconut_tco  #248 (line in Coconut source)
    def _go_on(func: T.Any, req: Request, result: AuthResult[T.Any]) -> IO[AuthResult[T.Any]]:  #248 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, Authenticated, 'Authenticated', 1)  # type: _coconut_matched_fields  #250 (line in Coconut source)
        if _coconut.isinstance(result, Authenticated):  #250 (line in Coconut source)
            user = _coconut.data_fields_tuple(_coconut.fields_of(Authenticated)(result))[0]  #250 (line in Coconut source)
            next_check = (asActionOf)(func(user), AuthCheck.__empty__())  #251 (line in Coconut source)
            return next_check.runAuthCheck(req)  #252 (line in Coconut source)
        failed = result  #253 (line in Coconut source)
        return IO.__pure__(failed)  #253 (line in Coconut source)


else:  #248 (line in Coconut source)
    @_coconut_tco  #248 (line in Coconut source)
    @_coconut_match_params('3 func, req, result', {"func": 'T.Any', "req": 'Request', "result": 'AuthResult[T.Any]', "return": 'IO[AuthResult[T.Any]]'})  #248 (line in Coconut source)
    def _go_on(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #248 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #248 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #248 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #248 (line in Coconut source)
        if not _coconut_match_check_0:  #250 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("func" not in _coconut_match_kwargs) and ("req" not in _coconut_match_kwargs):  #250 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_args[0]  #250 (line in Coconut source)
                _coconut_match_set_name_req = _coconut_match_args[1]  #250 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[2]  #250 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, Authenticated):  #250 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_fields(_coconut_match_temp_0, Authenticated, 'Authenticated', 1)  # type: _coconut_matched_fields  #250 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #250 (line in Coconut source)
                        _coconut_match_set_name_user = _coconut_match_temp_1[0]  #250 (line in Coconut source)
                        if not _coconut_match_kwargs:  #250 (line in Coconut source)
                            _coconut_match_check_0 = True  #250 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_1 is None:  #250 (line in Coconut source)
                        _coconut_match_check_0 = None  #250 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_0, Authenticated, 'Authenticated', 1, ())  #250 (line in Coconut source)
            if _coconut_match_check_0:  #250 (line in Coconut source)
                func = _coconut_match_set_name_func  #250 (line in Coconut source)
                req = _coconut_match_set_name_req  #250 (line in Coconut source)
                user = _coconut_match_set_name_user  #250 (line in Coconut source)

                next_check = (asActionOf)(func(user), AuthCheck.__empty__())  #251 (line in Coconut source)
                return _coconut_tail_call_of(next_check.runAuthCheck)(req)  #252 (line in Coconut source)

        if not _coconut_match_check_0:  #253 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("failed" in _coconut_match_kwargs)):  #253 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("failed")  #253 (line in Coconut source)
                _coconut_match_set_name_failed = _coconut_match_temp_2  #253 (line in Coconut source)
                if not _coconut_match_kwargs:  #253 (line in Coconut source)
                    _coconut_match_check_0 = True  #253 (line in Coconut source)
            if _coconut_match_check_0:  #253 (line in Coconut source)
                failed = _coconut_match_set_name_failed  #253 (line in Coconut source)

                return _coconut_tail_call_of(IO.__pure__)(failed)  #253 (line in Coconut source)



        if not _coconut_match_check_0:  #248 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _go_on', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #248 (line in Coconut source)




_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #256 (line in Coconut source)

def _from_token(  #256 (line in Coconut source)
    tp: TypeForm[_coconut_typevar_A_2],  #257 (line in Coconut source)
    cfg: JWTSettings,  #258 (line in Coconut source)
    find: _coconut.typing.Callable[[Request], Maybe[bytes]]  #259 (line in Coconut source)
    ) -> AuthCheck[_coconut_typevar_A_2]:  #260 (line in Coconut source)
    """Whoever is in the token that's found in a request, if there is one and it's good."""  #261 (line in Coconut source)
    return AuthCheck(lambda req: maybe(  #262 (line in Coconut source)
        IO.__pure__(Indefinite()),  #263 (line in Coconut source)
        lambda token: verifyJWT(tp, cfg, token).__fmap__(_coconut_partial(maybe, Indefinite(), Authenticated)),  #264 (line in Coconut source)
        find(req)))  #265 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_from_token)  #256 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #269 (line in Coconut source)

@_coconut_tco  #272 (line in Coconut source)
def jwtAuthCheck(tp: TypeForm[_coconut_typevar_A_3], cfg: JWTSettings) -> AuthCheck[_coconut_typevar_A_3]:  #269 (line in Coconut source)
    """
    jwtAuthCheck :: FromJWT usr => JWTSettings -> AuthCheck usr
    """  #272 (line in Coconut source)
    return _coconut_tail_call_of(_from_token)(tp, cfg, _bearer_token)  #273 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(jwtAuthCheck)  #269 (line in Coconut source)


@_coconut_tco  #276 (line in Coconut source)
def _bearer_token(req: Request) -> Maybe[bytes]:  #276 (line in Coconut source)
    return _coconut_tail_call_of(lookup(hAuthorization, req.requestHeaders).__bind__)(  #277 (line in Coconut source)
        lambda value: Just(value[7:]) if value.startswith(b"Bearer ") else nothing)  #278 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_bearer_token)  #276 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #282 (line in Coconut source)

@_coconut_tco  #289 (line in Coconut source)
def cookieAuthCheck(  #282 (line in Coconut source)
    tp: TypeForm[_coconut_typevar_A_4],  #283 (line in Coconut source)
    ccfg: CookieSettings,  #284 (line in Coconut source)
    cfg: JWTSettings  #285 (line in Coconut source)
    ) -> AuthCheck[_coconut_typevar_A_4]:  #286 (line in Coconut source)
    """
    cookieAuthCheck :: FromJWT usr => CookieSettings -> JWTSettings -> AuthCheck usr
    """  #289 (line in Coconut source)
    return _coconut_tail_call_of(_from_token)(tp, cfg, _coconut_partial(_session_token, ccfg))  #290 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cookieAuthCheck)  #282 (line in Coconut source)


@_coconut_tco  #293 (line in Coconut source)
def _session_token(ccfg: CookieSettings, req: Request) -> Maybe[bytes]:  #293 (line in Coconut source)
    _coconut_where_cookies_0 = parseCookies(maybe(b"", ident, lookup(hCookie, req.requestHeaders)))  #295 (line in Coconut source)
    _coconut_where_allowed_0 = maybe(True, _coconut_complex_partial(_is_from_us, {1: req, 2: _coconut_where_cookies_0}, 3, ()), ccfg.cookieXsrfSetting)  #296 (line in Coconut source)


    if _coconut_where_allowed_0:  #294 (line in Coconut source)
        return _coconut_tail_call_of(lookup)(ccfg.sessionCookieName, _coconut_where_cookies_0)  #294 (line in Coconut source)
    return nothing  #294 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_session_token)  #293 (line in Coconut source)


@_coconut_tco  #299 (line in Coconut source)
def _is_from_us(xsrf: XsrfCookieSettings, req: Request, cookies: Cookies) -> bool:  #299 (line in Coconut source)
    """Whether what sent a request can read its cookies, which other sites can't."""  #300 (line in Coconut source)
    cookie = lookup(xsrf.xsrfCookieName, cookies)  #301 (line in Coconut source)
    header = lookup(mk(xsrf.xsrfHeaderName), req.requestHeaders)  #302 (line in Coconut source)
    if TYPE_CHECKING:  #303 (line in Coconut source)
        return (xsrf.xsrfExcludeGet and req.requestMethod == methodGet  #304 (line in Coconut source)
            or (isinstance)(cookie, Just) and (isinstance)(header, Just) and constEq(  #305 (line in Coconut source)
                cookie.x, header.x))  #306 (line in Coconut source)
    else:  #304 (line in Coconut source)
        if xsrf.xsrfExcludeGet:  #304 (line in Coconut source)
            _coconut_tail_operand_0 = req.requestMethod == methodGet  #304 (line in Coconut source)
            if _coconut_tail_operand_0:  #304 (line in Coconut source)
                return _coconut_tail_operand_0  #304 (line in Coconut source)
        _coconut_tail_operand_0 = (isinstance)(cookie, Just)  #305 (line in Coconut source)
        if not _coconut_tail_operand_0:  #305 (line in Coconut source)
            return _coconut_tail_operand_0  #305 (line in Coconut source)
        _coconut_tail_operand_0 = (isinstance)(header, Just)  #305 (line in Coconut source)
        if not _coconut_tail_operand_0:  #305 (line in Coconut source)
            return _coconut_tail_operand_0  #305 (line in Coconut source)
        return _coconut_tail_call_of(constEq)(  #305 (line in Coconut source)
                cookie.x, header.x)  #306 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_from_us)  #299 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #311 (line in Coconut source)

def basicAuthCheck(cfg: BasicAuthCfg[_coconut_typevar_A_5]) -> AuthCheck[_coconut_typevar_A_5]:  #311 (line in Coconut source)
    """
    basicAuthCheck :: FromBasicAuthData usr => BasicAuthCfg -> AuthCheck usr
    """  #314 (line in Coconut source)
    return AuthCheck(lambda req: maybe(  #315 (line in Coconut source)
        IO.__pure__(Indefinite()), cfg.fromBasicAuthData, decodeBAHdr(req)))  #316 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(basicAuthCheck)  #311 (line in Coconut source)


if TYPE_CHECKING:  #320 (line in Coconut source)
    @_coconut_tco  #320 (line in Coconut source)
    def runAuth(way: T.Any, userType: T.Any, context: Context) -> AuthCheck[T.Any]:  #320 (line in Coconut source)
        """
    runAuth :: IsAuth a v => proxy a -> proxy v -> Unapp (AuthArgs a) (AuthCheck v)
    -- what a way in an Auth does. For one of your own, define a static
    --  __runAuth__(userType, context) method that makes an AuthCheck.
    """  #320 (line in Coconut source)

        _coconut_case_way_0 = way  #327 (line in Coconut source)
        _coconut_case_tp_0 = userType  #327 (line in Coconut source)
        if (defines)(_coconut_case_way_0, "__runAuth__"):  #330 (line in Coconut source)
            return method(_coconut_case_way_0, "__runAuth__")(_coconut_case_tp_0, context)  #331 (line in Coconut source)
        _coconut_case_way_1 = _coconut_sentinel  #332 (line in Coconut source)
        _coconut_case_tp_1 = userType  #332 (line in Coconut source)
        if _coconut_case_way_1 is JWT:  #332 (line in Coconut source)
            return jwtAuthCheck(_coconut_case_tp_1, _jwt_settings(context))  #332 (line in Coconut source)
        _coconut_case_way_2 = _coconut_sentinel  #333 (line in Coconut source)
        _coconut_case_tp_2 = userType  #333 (line in Coconut source)
        if _coconut_case_way_2 is Cookie:  #333 (line in Coconut source)
            return cookieAuthCheck(  #333 (line in Coconut source)
                _coconut_case_tp_2, _cookie_settings(context), _jwt_settings(context))  #334 (line in Coconut source)
        _coconut_case_way_3 = _coconut_sentinel  #336 (line in Coconut source)
        if _coconut_case_way_3 is BasicAuth:  #336 (line in Coconut source)
            return basicAuthCheck(  #336 (line in Coconut source)
                getContextEntry(context, _coconut_complex_partial(isinstance, {1: BasicAuthCfg}, 2, ()), "a BasicAuthCfg"))  #337 (line in Coconut source)
        _coconut_case_way_4 = _coconut_sentinel  #339 (line in Coconut source)
        return noInstance("IsAuth", _coconut_case_way_4)  #339 (line in Coconut source)


else:  #320 (line in Coconut source)
    @_coconut_tco  #320 (line in Coconut source)
    @_coconut_match_params('2 way, userType, context', {"way": 'T.Any', "userType": 'T.Any', "context": 'Context', "return": 'AuthCheck[T.Any]'})  #320 (line in Coconut source)
    def runAuth(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #320 (line in Coconut source)
        """
    runAuth :: IsAuth a v => proxy a -> proxy v -> Unapp (AuthArgs a) (AuthCheck v)
    -- what a way in an Auth does. For one of your own, define a static
    --  __runAuth__(userType, context) method that makes an AuthCheck.
    """  #320 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #320 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #320 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #320 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #320 (line in Coconut source)
        if not _coconut_match_check_1:  #327 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #327 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("way" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("tp" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("context" in _coconut_match_kwargs)):  #327 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("way")  #327 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("tp")  #327 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("context")  #327 (line in Coconut source)
                _coconut_match_set_name_way = _coconut_match_temp_3  #327 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_4  #327 (line in Coconut source)
                _coconut_match_set_name_context = _coconut_match_temp_5  #327 (line in Coconut source)
                if not _coconut_match_kwargs:  #327 (line in Coconut source)
                    _coconut_match_check_1 = True  #327 (line in Coconut source)
            if _coconut_match_check_1:  #327 (line in Coconut source)
                way = _coconut_match_set_name_way  #327 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #327 (line in Coconut source)
                context = _coconut_match_set_name_context  #327 (line in Coconut source)
                if (defines)(way, "__runAuth__"):  #330 (line in Coconut source)

                    return _coconut_tail_call_of(method(way, "__runAuth__"))(tp, context)  #331 (line in Coconut source)
                else:  #330 (line in Coconut source)
                    _coconut_match_check_1 = False  #327 (line in Coconut source)

        if not _coconut_match_check_1:  #332 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #332 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("way" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("tp" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("context" in _coconut_match_kwargs)):  #332 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("way")  #332 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("tp")  #332 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("context")  #332 (line in Coconut source)
                _coconut_match_set_name_way = _coconut_match_temp_6  #332 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_7  #332 (line in Coconut source)
                _coconut_match_set_name_context = _coconut_match_temp_8  #332 (line in Coconut source)
                if not _coconut_match_kwargs:  #332 (line in Coconut source)
                    _coconut_match_check_1 = True  #332 (line in Coconut source)
            if _coconut_match_check_1:  #332 (line in Coconut source)
                way = _coconut_match_set_name_way  #332 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #332 (line in Coconut source)
                context = _coconut_match_set_name_context  #332 (line in Coconut source)
                if way is JWT:  #332 (line in Coconut source)

                    return _coconut_tail_call_of(jwtAuthCheck)(tp, _jwt_settings(context))  #332 (line in Coconut source)
                else:  #332 (line in Coconut source)
                    _coconut_match_check_1 = False  #332 (line in Coconut source)

        if not _coconut_match_check_1:  #333 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #333 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("way" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("tp" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("context" in _coconut_match_kwargs)):  #333 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("way")  #333 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("tp")  #333 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("context")  #333 (line in Coconut source)
                _coconut_match_set_name_way = _coconut_match_temp_9  #333 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_10  #333 (line in Coconut source)
                _coconut_match_set_name_context = _coconut_match_temp_11  #333 (line in Coconut source)
                if not _coconut_match_kwargs:  #333 (line in Coconut source)
                    _coconut_match_check_1 = True  #333 (line in Coconut source)
            if _coconut_match_check_1:  #333 (line in Coconut source)
                way = _coconut_match_set_name_way  #333 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #333 (line in Coconut source)
                context = _coconut_match_set_name_context  #333 (line in Coconut source)
                if way is Cookie:  #333 (line in Coconut source)

                    return _coconut_tail_call_of(cookieAuthCheck)(  #333 (line in Coconut source)
                        tp, _cookie_settings(context), _jwt_settings(context))  #334 (line in Coconut source)
                else:  #333 (line in Coconut source)
                    _coconut_match_check_1 = False  #333 (line in Coconut source)

        if not _coconut_match_check_1:  #336 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #336 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("way" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("context" in _coconut_match_kwargs)):  #336 (line in Coconut source)
                _coconut_match_set_name_way = _coconut_match_args[0]  #336 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("context")  #336 (line in Coconut source)
                _coconut_match_set_name_context = _coconut_match_temp_12  #336 (line in Coconut source)
                if not _coconut_match_kwargs:  #336 (line in Coconut source)
                    _coconut_match_check_1 = True  #336 (line in Coconut source)
            if _coconut_match_check_1:  #336 (line in Coconut source)
                way = _coconut_match_set_name_way  #336 (line in Coconut source)
                context = _coconut_match_set_name_context  #336 (line in Coconut source)
                if way is BasicAuth:  #336 (line in Coconut source)

                    return _coconut_tail_call_of(basicAuthCheck)(  #336 (line in Coconut source)
                        getContextEntry(context, _coconut_complex_partial(isinstance, {1: BasicAuthCfg}, 2, ()), "a BasicAuthCfg"))  #337 (line in Coconut source)
                else:  #336 (line in Coconut source)
                    _coconut_match_check_1 = False  #336 (line in Coconut source)

        if not _coconut_match_check_1:  #339 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #339 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("way" not in _coconut_match_kwargs):  #339 (line in Coconut source)
                _coconut_match_set_name_way = _coconut_match_args[0]  #339 (line in Coconut source)
                if not _coconut_match_kwargs:  #339 (line in Coconut source)
                    _coconut_match_check_1 = True  #339 (line in Coconut source)
            if _coconut_match_check_1:  #339 (line in Coconut source)
                way = _coconut_match_set_name_way  #339 (line in Coconut source)

                return _coconut_tail_call_of(noInstance)("IsAuth", way)  #339 (line in Coconut source)



        if _coconut_match_check_1 is False:  #320 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def runAuth', _coconut_match_args, _coconut_match_kwargs)  #320 (line in Coconut source)




def runAuths(auth: Auth[T.Any], context: Context) -> AuthCheck[T.Any]:  #342 (line in Coconut source)
    """
    runAuths :: AreAuths as ctxs v => proxy as -> Context ctxs -> AuthCheck v
    -- all of the ways in an Auth
    """  #346 (line in Coconut source)
    return reduce(  #347 (line in Coconut source)
        lambda check, way: check.__mappend__(runAuth(way, auth.userType, context)),  #348 (line in Coconut source)
        auth.auths,  #349 (line in Coconut source)
        AuthCheck.__mempty__())  #350 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runAuths)  #342 (line in Coconut source)


@_coconut_tco  #354 (line in Coconut source)
def _jwt_settings(context: Context) -> JWTSettings:  #354 (line in Coconut source)
    return _coconut_tail_call_of(getContextEntry)(context, _coconut_complex_partial(isinstance, {1: JWTSettings}, 2, ()), "JWTSettings")  #355 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_jwt_settings)  #354 (line in Coconut source)


@_coconut_tco  #358 (line in Coconut source)
def _cookie_settings(context: Context) -> CookieSettings:  #358 (line in Coconut source)
    return _coconut_tail_call_of(getContextEntry)(context, _coconut_complex_partial(isinstance, {1: CookieSettings}, 2, ()), "CookieSettings")  #359 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_cookie_settings)  #358 (line in Coconut source)


@instance(Auth)  #362 (line in Coconut source)
class _HasServerAuth():  #363 (line in Coconut source)
    def __checks__(self: T.Any, context: Context) -> T.List[Check]:  #364 (line in Coconut source)
        check = runAuths(self, context)  #365 (line in Coconut source)
        cookies = _coconut_partial(_new_cookies, _cookie_settings(context), _jwt_settings(context))  #366 (line in Coconut source)
        return [Check(AuthStage, lambda asked: check.runAuthCheck(asked.request).__bind__(  #368 (line in Coconut source)
                lambda result: cookies(result).__fmap__(_coconut_base_compose(_coconut_partial(AddingHeaders, result), (Matched, 0, False))))),]  #369 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #367 (line in Coconut source)

if TYPE_CHECKING:  #374 (line in Coconut source)
    @_coconut_tco  #374 (line in Coconut source)
    def _new_cookies(ccfg: CookieSettings, cfg: JWTSettings, result: AuthResult[T.Any]) -> IO[_coconut.typing.Sequence[Header]]:  #374 (line in Coconut source)
        """The headers that keep a user logged in."""  #374 (line in Coconut source)

        _coconut_case_fields_1 = _coconut_match_fields(None, Authenticated, 'Authenticated', 1)  # type: _coconut_matched_fields  #381 (line in Coconut source)
        if _coconut.isinstance(result, Authenticated):  #381 (line in Coconut source)
            user = _coconut.data_fields_tuple(_coconut.fields_of(Authenticated)(result))[0]  #381 (line in Coconut source)
            return makeXsrfCookie(ccfg).__bind__(  #381 (line in Coconut source)
                lambda xsrf: makeSessionCookie(ccfg, cfg, user).__fmap__(  #382 (line in Coconut source)
                    lambda session: [  #383 (line in Coconut source)
                        (hSetCookie, renderSetCookieBS(cookie))  #384 (line in Coconut source)
                        for cookie in (xsrf, *maybe([], lambda x: [x,], session))]))  #385 (line in Coconut source)
        return IO.__pure__([])  #389 (line in Coconut source)


# Tokens:


else:  #374 (line in Coconut source)
    @_coconut_tco  #374 (line in Coconut source)
    @_coconut_match_params('3 ccfg, cfg, result', {"ccfg": 'CookieSettings', "cfg": 'JWTSettings', "result": 'AuthResult[T.Any]', "return": 'IO[_coconut.typing.Sequence[Header]]'})  #374 (line in Coconut source)
    def _new_cookies(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #374 (line in Coconut source)
        """The headers that keep a user logged in."""  #374 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #374 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #374 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #374 (line in Coconut source)
        if not _coconut_match_check_2:  #381 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("ccfg" not in _coconut_match_kwargs) and ("cfg" not in _coconut_match_kwargs):  #381 (line in Coconut source)
                _coconut_match_set_name_ccfg = _coconut_match_args[0]  #381 (line in Coconut source)
                _coconut_match_set_name_cfg = _coconut_match_args[1]  #381 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[2]  #381 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_13, Authenticated):  #381 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_fields(_coconut_match_temp_13, Authenticated, 'Authenticated', 1)  # type: _coconut_matched_fields  #381 (line in Coconut source)
                    if _coconut_match_temp_14 is not None:  #381 (line in Coconut source)
                        _coconut_match_set_name_user = _coconut_match_temp_14[0]  #381 (line in Coconut source)
                        if not _coconut_match_kwargs:  #381 (line in Coconut source)
                            _coconut_match_check_2 = True  #381 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_14 is None:  #381 (line in Coconut source)
                        _coconut_match_check_2 = None  #381 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_13, Authenticated, 'Authenticated', 1, ())  #381 (line in Coconut source)
            if _coconut_match_check_2:  #381 (line in Coconut source)
                ccfg = _coconut_match_set_name_ccfg  #381 (line in Coconut source)
                cfg = _coconut_match_set_name_cfg  #381 (line in Coconut source)
                user = _coconut_match_set_name_user  #381 (line in Coconut source)

                return _coconut_tail_call_of(makeXsrfCookie(ccfg).__bind__)(  #381 (line in Coconut source)
                    lambda xsrf: makeSessionCookie(ccfg, cfg, user).__fmap__(  #382 (line in Coconut source)
                        lambda session: [  #383 (line in Coconut source)
                            (hSetCookie, renderSetCookieBS(cookie))  #384 (line in Coconut source)
                            for cookie in (xsrf, *maybe([], lambda x: [x,], session))]))  #385 (line in Coconut source)

        if not _coconut_match_check_2:  #389 (line in Coconut source)
            if _coconut_match_args_len == 3:  #389 (line in Coconut source)
                if not _coconut_match_kwargs:  #389 (line in Coconut source)
                    _coconut_match_check_2 = True  #389 (line in Coconut source)
            if _coconut_match_check_2:  #389 (line in Coconut source)

                return _coconut_tail_call_of(IO.__pure__)([])  #389 (line in Coconut source)






        if not _coconut_match_check_2:  #374 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _new_cookies', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_2 is None and _coconut_match_left_out_1)  #374 (line in Coconut source)




@_coconut_tco  #395 (line in Coconut source)
def encodeJWT(x: T.Any) -> _JWT.JWTClaimsSet:  #395 (line in Coconut source)
    """
    encodeJWT :: ToJWT a => a -> ClaimsSet
    """  #398 (line in Coconut source)
    if (defines)(x, "__toJWT__"):  #399 (line in Coconut source)
        return _coconut_tail_call_of(method(x, "__toJWT__"))()  #399 (line in Coconut source)
    return _coconut_tail_call_of(_JWT.JWTClaimsSet)(  #399 (line in Coconut source)
        unregisteredClaims=_JWT.ClaimsMap(frozendict({"dat": toJSON(x)})))  #400 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(encodeJWT)  #395 (line in Coconut source)


if TYPE_CHECKING:  #404 (line in Coconut source)
    _coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #404 (line in Coconut source)
    @_coconut_tco  #404 (line in Coconut source)
    def decodeJWT(tp: TypeForm[_coconut_typevar_A_6], claims: _JWT.JWTClaimsSet) -> Either[str, _coconut_typevar_A_6]:  #404 (line in Coconut source)
        """
    decodeJWT :: FromJWT a => ClaimsSet -> Either Text a
    """  #404 (line in Coconut source)

        if (defines)(tp, "__fromJWT__"):  #409 (line in Coconut source)
            return method(tp, "__fromJWT__")(claims)  #409 (line in Coconut source)
        _coconut_case_tp_3 = _coconut_sentinel  #410 (line in Coconut source)
        rest = claims.unregisteredClaims.unClaimsMap  #411 (line in Coconut source)
        return (  #412 (line in Coconut source)
            parseJSON(_coconut_case_tp_3, rest["dat"]) if "dat" in rest else Left("Missing 'dat' claim"))  #413 (line in Coconut source)


else:  #404 (line in Coconut source)
    @_coconut_tco  #404 (line in Coconut source)
    @_coconut_match_params('0 tp, claims', {"claims": '_JWT.JWTClaimsSet'})  #404 (line in Coconut source)
    def decodeJWT(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #404 (line in Coconut source)
        """
    decodeJWT :: FromJWT a => ClaimsSet -> Either Text a
    """  #404 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #404 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #404 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #404 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #404 (line in Coconut source)
        if not _coconut_match_check_3:  #409 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #409 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("tp" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("claims" in _coconut_match_kwargs)):  #409 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tp")  #409 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("claims")  #409 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_15  #409 (line in Coconut source)
                _coconut_match_set_name_claims = _coconut_match_temp_16  #409 (line in Coconut source)
                if not _coconut_match_kwargs:  #409 (line in Coconut source)
                    _coconut_match_check_3 = True  #409 (line in Coconut source)
            if _coconut_match_check_3:  #409 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #409 (line in Coconut source)
                claims = _coconut_match_set_name_claims  #409 (line in Coconut source)
                if (defines)(tp, "__fromJWT__"):  #409 (line in Coconut source)

                    return _coconut_tail_call_of(method(tp, "__fromJWT__"))(claims)  #409 (line in Coconut source)
                else:  #409 (line in Coconut source)
                    _coconut_match_check_3 = False  #409 (line in Coconut source)

        if not _coconut_match_check_3:  #410 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #410 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("tp" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("claims" in _coconut_match_kwargs)):  #410 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tp")  #410 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("claims")  #410 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_17  #410 (line in Coconut source)
                _coconut_match_set_name_claims = _coconut_match_temp_18  #410 (line in Coconut source)
                if not _coconut_match_kwargs:  #410 (line in Coconut source)
                    _coconut_match_check_3 = True  #410 (line in Coconut source)
            if _coconut_match_check_3:  #410 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #410 (line in Coconut source)
                claims = _coconut_match_set_name_claims  #410 (line in Coconut source)

                rest = claims.unregisteredClaims.unClaimsMap  #411 (line in Coconut source)
                if "dat" in rest:  #413 (line in Coconut source)
                    return _coconut_tail_call_of(parseJSON)(tp, rest["dat"])  #413 (line in Coconut source)
                return _coconut_tail_call_of(Left)("Missing 'dat' claim")  #413 (line in Coconut source)



        if _coconut_match_check_3 is False:  #404 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def decodeJWT[A]', _coconut_match_args, _coconut_match_kwargs)  #404 (line in Coconut source)




if TYPE_CHECKING:  #417 (line in Coconut source)
    def _too_small(key: _JWT.EncodeSigner) -> bool:  #417 (line in Coconut source)
        """Whether a key is easier to guess than what's made with it (which JSON Web Algorithms says not to use)."""  #417 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #417 (line in Coconut source)
            if _coconut.isinstance(key, _coconut.unhandled_data_type(_JWT.EncodeHMACSecret, 1)[0] or _JWT.EncodeHMACSecret) or _coconut.isinstance(key, _coconut.unhandled_data_type(_JWT.EncodeRSAPrivateKey, 1)[0] or _JWT.EncodeRSAPrivateKey):  #417 (line in Coconut source)
                pass  #417 (line in Coconut source)
            else:  #417 (line in Coconut source)
                _coconut.match_must_be_total(key)  #417 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, _JWT.EncodeHMACSecret, '_JWT.EncodeHMACSecret', 1)  # type: _coconut_matched_fields  #420 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, _JWT.EncodeRSAPrivateKey, '_JWT.EncodeRSAPrivateKey', 1)  # type: _coconut_matched_fields  #421 (line in Coconut source)
        if _coconut.isinstance(key, _JWT.EncodeHMACSecret):  #420 (line in Coconut source)
            secret = _coconut.data_fields_tuple(_coconut.fields_of(_JWT.EncodeHMACSecret)(key))[0]  #420 (line in Coconut source)
            return len(secret) < 32  #420 (line in Coconut source)
        if _coconut.isinstance(key, _JWT.EncodeRSAPrivateKey):  #421 (line in Coconut source)
            _coconut_case_key_0 = _coconut.data_fields_tuple(_coconut.fields_of(_JWT.EncodeRSAPrivateKey)(key))[0]  #421 (line in Coconut source)
            return _coconut_case_key_0.private_pub.public_size < 256  #421 (line in Coconut source)


        raise _coconut.NotImplementedError  #417 (line in Coconut source)
else:  #417 (line in Coconut source)
    @_coconut_match_params('1 key', {"key": '_JWT.EncodeSigner', "return": 'bool'})  #417 (line in Coconut source)
    def _too_small(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #417 (line in Coconut source)
        """Whether a key is easier to guess than what's made with it (which JSON Web Algorithms says not to use)."""  #417 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #417 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #417 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #417 (line in Coconut source)
        if not _coconut_match_check_4:  #420 (line in Coconut source)
            if _coconut_match_args_len == 1:  #420 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[0]  #420 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_19, _JWT.EncodeHMACSecret):  #420 (line in Coconut source)
                    _coconut_match_temp_20 = _coconut_match_fields(_coconut_match_temp_19, _JWT.EncodeHMACSecret, '_JWT.EncodeHMACSecret', 1)  # type: _coconut_matched_fields  #420 (line in Coconut source)
                    if _coconut_match_temp_20 is not None:  #420 (line in Coconut source)
                        _coconut_match_set_name_secret = _coconut_match_temp_20[0]  #420 (line in Coconut source)
                        if not _coconut_match_kwargs:  #420 (line in Coconut source)
                            _coconut_match_check_4 = True  #420 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_20 is None:  #420 (line in Coconut source)
                        _coconut_match_check_4 = None  #420 (line in Coconut source)
                        _coconut_match_left_out_2 = (_coconut_match_temp_19, _JWT.EncodeHMACSecret, '_JWT.EncodeHMACSecret', 1, ())  #420 (line in Coconut source)
            if _coconut_match_check_4:  #420 (line in Coconut source)
                secret = _coconut_match_set_name_secret  #420 (line in Coconut source)

                return len(secret) < 32  #420 (line in Coconut source)

        if not _coconut_match_check_4:  #421 (line in Coconut source)
            if _coconut_match_args_len == 1:  #421 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[0]  #421 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_21, _JWT.EncodeRSAPrivateKey):  #421 (line in Coconut source)
                    _coconut_match_temp_22 = _coconut_match_fields(_coconut_match_temp_21, _JWT.EncodeRSAPrivateKey, '_JWT.EncodeRSAPrivateKey', 1)  # type: _coconut_matched_fields  #421 (line in Coconut source)
                    if _coconut_match_temp_22 is not None:  #421 (line in Coconut source)
                        _coconut_match_set_name_key = _coconut_match_temp_22[0]  #421 (line in Coconut source)
                        if not _coconut_match_kwargs:  #421 (line in Coconut source)
                            _coconut_match_check_4 = True  #421 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_22 is None:  #421 (line in Coconut source)
                        _coconut_match_check_4 = None  #421 (line in Coconut source)
                        _coconut_match_left_out_2 = (_coconut_match_temp_21, _JWT.EncodeRSAPrivateKey, '_JWT.EncodeRSAPrivateKey', 1, ())  #421 (line in Coconut source)
            if _coconut_match_check_4:  #421 (line in Coconut source)
                key = _coconut_match_set_name_key  #421 (line in Coconut source)

                return key.private_pub.public_size < 256  #421 (line in Coconut source)



        if not _coconut_match_check_4:  #417 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _too_small', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_4 is None and _coconut_match_left_out_2)  #417 (line in Coconut source)




@_coconut_tco  #424 (line in Coconut source)
def makeJWT(  #424 (line in Coconut source)
    x: T.Any,  #425 (line in Coconut source)
    cfg: JWTSettings,  #426 (line in Coconut source)
    expires: Maybe[UTCTime]=nothing  #427 (line in Coconut source)
    ) -> IO[Either[str, bytes]]:  #428 (line in Coconut source)
    """
    makeJWT :: ToJWT a => a -> JWTSettings -> Maybe UTCTime -> IO (Either Error ByteString)
    -- a token for a user, that's good until some time. It's a Left if the key
    --  is too small: under 32 bytes, or 2048 bits for RSA.
    """  #433 (line in Coconut source)
    claims = encodeJWT(x)  #434 (line in Coconut source)
    expiring = maybe(  #435 (line in Coconut source)
        claims,  #436 (line in Coconut source)
        lambda t: claims._replace(exp=_JWT.numericDate(utcTimeToPOSIXSeconds(t))),  #437 (line in Coconut source)
        expires)  #438 (line in Coconut source)
    return _coconut_tail_call_of(IO.__pure__)(  #440 (line in Coconut source)
        Left("KeySizeTooSmall") if _too_small(cfg.signingKey) else Right(  #441 (line in Coconut source)
            _JWT.encodeSigned(cfg.signingKey, _JWT.JOSEHeader(), expiring).encode()))  #442 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(makeJWT)  #424 (line in Coconut source)


def _is_current(cfg: JWTSettings, now: T.Any, claims: _JWT.JWTClaimsSet) -> bool:  #447 (line in Coconut source)
    """Whether a token is for us, and for now."""  #448 (line in Coconut source)
    @_coconut_tco  #449 (line in Coconut source)
    def _coconut_lambda_0(when: Maybe[_JWT.NumericDate], default: bool) -> bool:  #449 (line in Coconut source)
        return _coconut_tail_call_of(maybe)(  #449 (line in Coconut source)
            default, lambda date: _JWT.secondsSinceEpoch(date) > now, when)  #450 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_0, None, lambda: {"Maybe": lambda: Maybe, "_JWT": lambda: _JWT, "bool": lambda: bool})  #449 (line in Coconut source)



    after = _coconut_lambda_0  #449 (line in Coconut source)
    auds = _JWT.auds(claims)  #452 (line in Coconut source)
    return (  #453 (line in Coconut source)
        after(claims.exp, True)  #454 (line in Coconut source)
        and not after(claims.nbf, False)  #455 (line in Coconut source)
        and not after(claims.iat, False)  #456 (line in Coconut source)
        and (claims.aud == nothing or any(map(cfg.audienceMatches, auds))))  #457 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_current)  #447 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #462 (line in Coconut source)

@do  #461 (line in Coconut source)
async def verifyJWT(tp: TypeForm[_coconut_typevar_A_7], cfg: JWTSettings, token: bytes) -> IO[Maybe[_coconut_typevar_A_7]]:  #462 (line in Coconut source)
    """
    verifyJWT :: FromJWT a => JWTSettings -> ByteString -> IO (Maybe a)
    -- who a token is for, if it was signed with one of the keys, and it's
    --  neither too late nor too early for it, and it's for us
    """  #467 (line in Coconut source)
    keys = await cfg.validationKeys  #468 (line in Coconut source)
    now = await getPOSIXTime  #469 (line in Coconut source)
    text = token.decode("latin-1")  #470 (line in Coconut source)
    good = [  #471 (line in Coconut source)
        jwt.x.claims  #472 (line in Coconut source)
        for jwt in map(_coconut_complex_partial(_JWT.decodeAndVerifySignature, {1: text}, 2, ()), keys)  #473 (line in Coconut source)
        if (isinstance)(jwt, Just) and _is_current(cfg, now, jwt.x.claims)]  #474 (line in Coconut source)
    return IO.__pure__(  #476 (line in Coconut source)
        either(const(nothing), Just, decodeJWT(tp, good[0])) if good else nothing)  #477 (line in Coconut source)


# Cookies:



if not TYPE_CHECKING: _coconut_lazy_annotate_def(verifyJWT)  #461 (line in Coconut source)


@_coconut_tco  #484 (line in Coconut source)
def _cookie(ccfg: CookieSettings, name: bytes, value: bytes) -> SetCookie:  #484 (line in Coconut source)
    return _coconut_tail_call_of(defaultSetCookie._replace)(  #485 (line in Coconut source)
        setCookieName=name,  #486 (line in Coconut source)
        setCookieValue=value,  #487 (line in Coconut source)
        setCookieMaxAge=ccfg.cookieMaxAge,  #488 (line in Coconut source)
        setCookieExpires=ccfg.cookieExpires,  #489 (line in Coconut source)
        setCookiePath=ccfg.cookiePath,  #490 (line in Coconut source)
        setCookieDomain=ccfg.cookieDomain,  #491 (line in Coconut source)
        setCookieSecure=ccfg.cookieIsSecure,  #492 (line in Coconut source)
        setCookieSameSite=Just(ccfg.cookieSameSite))  #493 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_cookie)  #484 (line in Coconut source)


@_coconut_tco  #497 (line in Coconut source)
def _session_cookie(ccfg: CookieSettings, value: bytes) -> SetCookie:  #497 (line in Coconut source)
    return _coconut_tail_call_of(_cookie(ccfg, ccfg.sessionCookieName, value)._replace)(setCookieHttpOnly=True)  #498 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_session_cookie)  #497 (line in Coconut source)


@_coconut_tco  #501 (line in Coconut source)
def _xsrf_cookie(ccfg: CookieSettings, value: bytes) -> SetCookie:  #501 (line in Coconut source)
    return _coconut_tail_call_of(maybe)(  #502 (line in Coconut source)
        _cookie(ccfg, b"NO-XSRF-TOKEN", b""),  #503 (line in Coconut source)
        lambda xsrf: _cookie(ccfg, xsrf.xsrfCookieName, value)._replace(  #504 (line in Coconut source)
            setCookiePath=xsrf.xsrfCookiePath),  #505 (line in Coconut source)
        ccfg.cookieXsrfSetting)  #507 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_xsrf_cookie)  #501 (line in Coconut source)


@_coconut_tco  #511 (line in Coconut source)
def makeXsrfCookie(ccfg: CookieSettings) -> IO[SetCookie]:  #511 (line in Coconut source)
    """
    makeXsrfCookie :: CookieSettings -> IO SetCookie
    -- with a random value, that a page has to send back in a header
    """  #515 (line in Coconut source)
    return _coconut_tail_call_of(getRandomBytes(32).__fmap__)(_coconut_base_compose(encodeBase64, (_coconut_partial(_xsrf_cookie, ccfg), 0, False)))  #516 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(makeXsrfCookie)  #511 (line in Coconut source)


@_coconut_tco  #519 (line in Coconut source)
def makeSessionCookie(  #519 (line in Coconut source)
    ccfg: CookieSettings,  #520 (line in Coconut source)
    cfg: JWTSettings,  #521 (line in Coconut source)
    x: T.Any  #522 (line in Coconut source)
    ) -> IO[Maybe[SetCookie]]:  #523 (line in Coconut source)
    """
    makeSessionCookie :: ToJWT v => CookieSettings -> JWTSettings -> v -> IO (Maybe SetCookie)
    -- with a token for a user, if one can be made
    """  #527 (line in Coconut source)
    return _coconut_tail_call_of(makeJWT(x, cfg, ccfg.cookieExpires).__fmap__)(_coconut_partial(  #528 (line in Coconut source)
        either, const(nothing), _coconut_base_compose(_coconut_partial(_session_cookie, ccfg), (Just, 0, False))))  #529 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(makeSessionCookie)  #519 (line in Coconut source)


@_coconut_tco  #533 (line in Coconut source)
def makeSessionCookieBS(  #533 (line in Coconut source)
    ccfg: CookieSettings,  #534 (line in Coconut source)
    cfg: JWTSettings,  #535 (line in Coconut source)
    x: T.Any  #536 (line in Coconut source)
    ) -> IO[Maybe[bytes]]:  #537 (line in Coconut source)
    """
    makeSessionCookieBS :: ToJWT v => CookieSettings -> JWTSettings -> v -> IO (Maybe ByteString)
    """  #540 (line in Coconut source)
    return _coconut_tail_call_of(makeSessionCookie(ccfg, cfg, x).__fmap__)(_coconut.operator.methodcaller("__fmap__", renderSetCookieBS))  #541 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(makeSessionCookieBS)  #533 (line in Coconut source)


@do  #544 (line in Coconut source)
async def acceptLogin(  #545 (line in Coconut source)
    ccfg: CookieSettings,  #546 (line in Coconut source)
    cfg: JWTSettings,  #547 (line in Coconut source)
    x: T.Any  #548 (line in Coconut source)
    ) -> IO[Maybe[_coconut.typing.Callable[[T.Any], Headers[T.Any]]]]:  #549 (line in Coconut source)
    """
    acceptLogin :: ToJWT session => CookieSettings -> JWTSettings -> session -> IO (Maybe (response -> withTwoCookies))
    -- what adds the cookies for a user to a response, which has to have two
    --  Set-Cookie headers in the API
    """  #554 (line in Coconut source)
    session = await makeSessionCookie(ccfg, cfg, x)  #555 (line in Coconut source)
    xsrf = await makeXsrfCookie(ccfg)  #556 (line in Coconut source)
    return IO.__pure__(session.__fmap__(_coconut_complex_partial(_with_cookies, {1: xsrf}, 2, ())))  #557 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(acceptLogin)  #544 (line in Coconut source)


def _with_cookies(session: SetCookie, xsrf: SetCookie) -> _coconut.typing.Callable[[T.Any], Headers[T.Any]]:  #560 (line in Coconut source)
    return lambda response: addHeader(session, addHeader(xsrf, response))  #561 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_cookies)  #560 (line in Coconut source)


_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #564 (line in Coconut source)

@_coconut_tco  #569 (line in Coconut source)
def clearSession(ccfg: CookieSettings, response: _coconut_typevar_A_8) -> Headers[_coconut_typevar_A_8]:  #564 (line in Coconut source)
    """
    clearSession :: CookieSettings -> response -> withTwoCookies
    -- a response that makes a browser forget both cookies. (A token is still
    --  good until it expires, if somebody has kept it.)
    """  #569 (line in Coconut source)
    _coconut_where_past_0 = ccfg._replace(  #573 (line in Coconut source)
        cookieExpires=Just(UTCTime(ModifiedJulianDay(50000), secondsToDiffTime(0))),  #574 (line in Coconut source)
        cookieMaxAge=Just(secondsToDiffTime(0)))  #575 (line in Coconut source)


    # Keys:


    return _coconut_tail_call_of(_with_cookies(_session_cookie(_coconut_where_past_0, b"value"), _xsrf_cookie(_coconut_where_past_0, b"value")))(  #570 (line in Coconut source)
        response)  #571 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(clearSession)  #564 (line in Coconut source)


@_coconut_tco  #582 (line in Coconut source)
def fromSecret(secret: bytes) -> _JWT.EncodeSigner:  #582 (line in Coconut source)
    """
    fromSecret :: ByteString -> JWK
    -- which should be as good as generateSecret's
    """  #586 (line in Coconut source)
    return _coconut_tail_call_of(_JWT.EncodeHMACSecret)(secret)  #587 (line in Coconut source)


#: generateSecret :: MonadRandom m => m ByteString
if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromSecret)  #582 (line in Coconut source)


generateSecret: IO[bytes] = getRandomBytes(256)  #591 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #591 (line in Coconut source)


#: generateKey :: IO JWK
#: -- a new one each time, so that nobody is logged in anymore when a program
#: --  that uses one is started again
generateKey: IO[_JWT.EncodeSigner] = getRandomBytes(256).__fmap__(fromSecret)  #597 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #597 (line in Coconut source)


@_coconut_tco  #600 (line in Coconut source)
def writeKey(path: str) -> IO[Unit]:  #600 (line in Coconut source)
    """
    writeKey :: FilePath -> IO ()
    -- writes a new secret to a file, which only its owner can read
    """  #604 (line in Coconut source)
    return _coconut_tail_call_of(generateSecret.__bind__)(lambda secret: IO(lambda: _write_private(path, secret)))  #605 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(writeKey)  #600 (line in Coconut source)


def _write_private(path: str, secret: bytes) -> Unit:  #608 (line in Coconut source)
    with open(path, "wb", opener=lambda file, flags: _os.open(file, flags, 0o600)) as f:  #609 (line in Coconut source)
        f.write(secret)  #610 (line in Coconut source)
    return ()  #611 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_write_private)  #608 (line in Coconut source)


@_coconut_tco  #614 (line in Coconut source)
def readKey(path: str) -> IO[_JWT.EncodeSigner]:  #614 (line in Coconut source)
    """
    readKey :: FilePath -> IO JWK
    -- from a file that writeKey wrote
    """  #618 (line in Coconut source)
    return _coconut_tail_call_of(_B.readFile(path).__fmap__)(fromSecret)  #619 (line in Coconut source)


# Refusing:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(readKey)  #614 (line in Coconut source)


@_coconut_tco  #625 (line in Coconut source)
def wwwAuthenticatedErr(realm: str) -> ServerError:  #625 (line in Coconut source)
    """
    wwwAuthenticatedErr :: ByteString -> ServerError
    -- an err401 that makes a browser ask for a name and password
    """  #629 (line in Coconut source)
    return _coconut_tail_call_of(err401._replace)(errHeaders=[("WWW-Authenticate", f'Basic realm="{realm}"'),])  #630 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(wwwAuthenticatedErr)  #625 (line in Coconut source)


if TYPE_CHECKING:  #633 (line in Coconut source)
    _coconut_typevar_S_0 = _coconut.typing.TypeVar("_coconut_typevar_S_0", infer_variance=True)  #633 (line in Coconut source)
    @_coconut_tco  #633 (line in Coconut source)
    def throwAll(api: Api[_coconut_typevar_S_0, T.Any], err: ServerError) -> _coconut_typevar_S_0:  #633 (line in Coconut source)
        """
    throwAll :: ThrowAll a => ServerError -> a
    -- a server for an API, that only ever gives this error. (Haskell knows
    --  what the API is from the server's type.)
    """  #633 (line in Coconut source)

        _coconut_case_fields_4 = _coconut_match_fields(None, _A.Several, '_A.Several', 1)  # type: _coconut_matched_fields  #640 (line in Coconut source)
        _coconut_case_fields_5 = _coconut_match_fields(None, _A.Under, '_A.Under', 2)  # type: _coconut_matched_fields  #646 (line in Coconut source)
        _coconut_case_fields_6 = _coconut_match_fields(None, _A.Under, '_A.Under', 2)  # type: _coconut_matched_fields  #650 (line in Coconut source)
        if _coconut.isinstance(api,  #641 (line in Coconut source)
            _A.Several):  #640 (line in Coconut source)
            apis = _coconut.data_fields_tuple(_coconut.fields_of(_A.Several)(  #640 (line in Coconut source)
                api))[0]  #641 (line in Coconut source)
            return T.cast(  #640 (line in Coconut source)
                T.Any, tuple((throwAll(api, err) for api in apis)))  #641 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(_A.NamedRoutes, _coconut.typing.cast(_A.NamedRoutes, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #643 (line in Coconut source)
        if _coconut.is_instance(api, _coconut_case_instance_0):  #643 (line in Coconut source)
            _coconut_case_api_0 = api  #643 (line in Coconut source)
            return T.cast(T.Any, _types.SimpleNamespace(**{  #643 (line in Coconut source)
                name: throwAll(inner, err) for name, inner in _coconut_case_api_0.named().items()}))  #644 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(_A.Endpoint, _coconut.typing.cast(_A.Endpoint, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #646 (line in Coconut source)
        if _coconut.isinstance(api, _A.Under) and _coconut.bool():  #647 (line in Coconut source)
            _coconut_case_item_0 = _coconut.data_fields_tuple(_coconut.fields_of(_A.Under)(api))[1]  #647 (line in Coconut source)
            assert _coconut.is_instance(_coconut_case_item_0, _coconut_case_instance_1)  #649 (line in Coconut source)
            return T.cast(T.Any, lambda *_args: throwError(err))  #649 (line in Coconut source)
        if _coconut.isinstance(api, _A.Under):  #650 (line in Coconut source)
            _coconut_case_api_1 = _coconut_sentinel  #650 (line in Coconut source)
            parts = _coconut.data_fields_tuple(_coconut.fields_of(_A.Under)(api))[0]  #650 (line in Coconut source)
            _coconut_case_inner_0 = throwAll(_coconut_case_api_1, err)  #651 (line in Coconut source)
            return T.cast(  #652 (line in Coconut source)
                T.Any, (lambda *_args: _coconut_case_inner_0) if _A.countArgs(parts, "serverArgs") else _coconut_case_inner_0)  #653 (line in Coconut source)
        _coconut_case_instance_2 = _coconut.instance_of(_A.Endpoint, _coconut.typing.cast(_A.Endpoint, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #655 (line in Coconut source)
        if _coconut.is_instance(api, _coconut_case_instance_2):  #655 (line in Coconut source)
            return T.cast(T.Any, lambda: throwError(err))  #655 (line in Coconut source)
        _coconut_case_instance_3 = _coconut.instance_of(_A.Raw, _coconut.typing.cast(_A.Raw, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #656 (line in Coconut source)
        if _coconut.is_instance(api, _coconut_case_instance_3):  #656 (line in Coconut source)
            return T.cast(T.Any, _coconut_partial(_refuse, err))  #656 (line in Coconut source)
        return noInstance("ThrowAll", api)  #657 (line in Coconut source)


else:  #633 (line in Coconut source)
    @_coconut_tco  #633 (line in Coconut source)
    @_coconut_match_params('0 api, err', {"err": 'ServerError'})  #633 (line in Coconut source)
    def throwAll(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #633 (line in Coconut source)
        """
    throwAll :: ThrowAll a => ServerError -> a
    -- a server for an API, that only ever gives this error. (Haskell knows
    --  what the API is from the server's type.)
    """  #633 (line in Coconut source)

        _coconut_match_check_5 = False  # type: _coconut.bool  #633 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #633 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #633 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #633 (line in Coconut source)
        if not _coconut_match_check_5:  #640 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #640 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("err" in _coconut_match_kwargs)):  #640 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[0]  #640 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("err")  #640 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_23, _A.Several):  #640 (line in Coconut source)
                    _coconut_match_temp_25 = _coconut_match_fields(_coconut_match_temp_23, _A.Several, '_A.Several', 1)  # type: _coconut_matched_fields  #640 (line in Coconut source)
                    _coconut_match_set_name_err = _coconut_match_temp_24  #640 (line in Coconut source)
                    if _coconut_match_temp_25 is not None:  #640 (line in Coconut source)
                        _coconut_match_set_name_apis = _coconut_match_temp_25[0]  #640 (line in Coconut source)
                        if not _coconut_match_kwargs:  #640 (line in Coconut source)
                            _coconut_match_check_5 = True  #640 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_25 is None:  #640 (line in Coconut source)
                        _coconut_match_check_5 = None  #640 (line in Coconut source)
                        _coconut_match_left_out_3 = (_coconut_match_temp_23, _A.Several, '_A.Several', 1, ())  #640 (line in Coconut source)
            if _coconut_match_check_5:  #640 (line in Coconut source)
                apis = _coconut_match_set_name_apis  #640 (line in Coconut source)
                err = _coconut_match_set_name_err  #640 (line in Coconut source)

                return T.cast(  #640 (line in Coconut source)
                    T.Any, tuple((throwAll(api, err) for api in apis)))  #641 (line in Coconut source)

        if not _coconut_match_check_5:  #643 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #643 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("api" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("err" in _coconut_match_kwargs)):  #643 (line in Coconut source)
                _coconut_match_temp_26 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("api")  #643 (line in Coconut source)
                _coconut_match_temp_27 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("err")  #643 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_26, _A.NamedRoutes):  #643 (line in Coconut source)
                    _coconut_match_set_name_api = _coconut_match_temp_26  #643 (line in Coconut source)
                    _coconut_match_set_name_err = _coconut_match_temp_27  #643 (line in Coconut source)
                    if not _coconut_match_kwargs:  #643 (line in Coconut source)
                        _coconut_match_check_5 = True  #643 (line in Coconut source)
            if _coconut_match_check_5:  #643 (line in Coconut source)
                api = _coconut_match_set_name_api  #643 (line in Coconut source)
                err = _coconut_match_set_name_err  #643 (line in Coconut source)

                return T.cast(T.Any, _types.SimpleNamespace(**{  #643 (line in Coconut source)
                    name: throwAll(inner, err) for name, inner in api.named().items()}))  #644 (line in Coconut source)

        if not _coconut_match_check_5:  #646 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #646 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("err" in _coconut_match_kwargs)):  #646 (line in Coconut source)
                _coconut_match_temp_28 = _coconut_match_args[0]  #646 (line in Coconut source)
                _coconut_match_temp_29 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("err")  #646 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_28, _A.Under):  #646 (line in Coconut source)
                    _coconut_match_temp_30 = _coconut_match_fields(_coconut_match_temp_28, _A.Under, '_A.Under', 2)  # type: _coconut_matched_fields  #646 (line in Coconut source)
                    _coconut_match_set_name_err = _coconut_match_temp_29  #646 (line in Coconut source)
                    if (_coconut_match_temp_30 is not None) and (  #646 (line in Coconut source)
                        (isinstance)(_coconut_match_temp_30[1], _A.Endpoint)):  #647 (line in Coconut source)
                        if not _coconut_match_kwargs:  #646 (line in Coconut source)
                            _coconut_match_check_5 = True  #646 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_30 is None:  #646 (line in Coconut source)
                        _coconut_match_check_5 = None  #646 (line in Coconut source)
                        _coconut_match_left_out_3 = (  #646 (line in Coconut source)
                            _coconut_match_temp_28, _A.Under, '_A.Under', 2, ())  #647 (line in Coconut source)
            if _coconut_match_check_5:  #646 (line in Coconut source)
                err = _coconut_match_set_name_err  #646 (line in Coconut source)

                return T.cast(T.Any, lambda *_args: throwError(err))  #649 (line in Coconut source)

        if not _coconut_match_check_5:  #650 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #650 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("err" in _coconut_match_kwargs)):  #650 (line in Coconut source)
                _coconut_match_temp_31 = _coconut_match_args[0]  #650 (line in Coconut source)
                _coconut_match_temp_32 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("err")  #650 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_31, _A.Under):  #650 (line in Coconut source)
                    _coconut_match_temp_33 = _coconut_match_fields(_coconut_match_temp_31, _A.Under, '_A.Under', 2)  # type: _coconut_matched_fields  #650 (line in Coconut source)
                    _coconut_match_set_name_err = _coconut_match_temp_32  #650 (line in Coconut source)
                    if _coconut_match_temp_33 is not None:  #650 (line in Coconut source)
                        _coconut_match_set_name_parts = _coconut_match_temp_33[0]  #650 (line in Coconut source)
                        _coconut_match_set_name_api = _coconut_match_temp_33[1]  #650 (line in Coconut source)
                        if not _coconut_match_kwargs:  #650 (line in Coconut source)
                            _coconut_match_check_5 = True  #650 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_33 is None:  #650 (line in Coconut source)
                        _coconut_match_check_5 = None  #650 (line in Coconut source)
                        _coconut_match_left_out_3 = (_coconut_match_temp_31, _A.Under, '_A.Under', 2, ())  #650 (line in Coconut source)
            if _coconut_match_check_5:  #650 (line in Coconut source)
                parts = _coconut_match_set_name_parts  #650 (line in Coconut source)
                api = _coconut_match_set_name_api  #650 (line in Coconut source)
                err = _coconut_match_set_name_err  #650 (line in Coconut source)

                inner = throwAll(api, err)  #651 (line in Coconut source)
                return T.cast(  #652 (line in Coconut source)
                    T.Any, (lambda *_args: inner) if _A.countArgs(parts, "serverArgs") else inner)  #653 (line in Coconut source)

        if not _coconut_match_check_5:  #655 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #655 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("err" in _coconut_match_kwargs)):  #655 (line in Coconut source)
                if (isinstance)(_coconut_match_args[0], _A.Endpoint):  #655 (line in Coconut source)
                    _coconut_match_temp_34 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("err")  #655 (line in Coconut source)
                    _coconut_match_set_name_err = _coconut_match_temp_34  #655 (line in Coconut source)
                    if not _coconut_match_kwargs:  #655 (line in Coconut source)
                        _coconut_match_check_5 = True  #655 (line in Coconut source)
            if _coconut_match_check_5:  #655 (line in Coconut source)
                err = _coconut_match_set_name_err  #655 (line in Coconut source)

                return T.cast(T.Any, lambda: throwError(err))  #655 (line in Coconut source)

        if not _coconut_match_check_5:  #656 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #656 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("err" in _coconut_match_kwargs)):  #656 (line in Coconut source)
                if (isinstance)(_coconut_match_args[0], _A.Raw):  #656 (line in Coconut source)
                    _coconut_match_temp_35 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("err")  #656 (line in Coconut source)
                    _coconut_match_set_name_err = _coconut_match_temp_35  #656 (line in Coconut source)
                    if not _coconut_match_kwargs:  #656 (line in Coconut source)
                        _coconut_match_check_5 = True  #656 (line in Coconut source)
            if _coconut_match_check_5:  #656 (line in Coconut source)
                err = _coconut_match_set_name_err  #656 (line in Coconut source)

                return T.cast(T.Any, _coconut_partial(_refuse, err))  #656 (line in Coconut source)

        if not _coconut_match_check_5:  #657 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #657 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("api" not in _coconut_match_kwargs):  #657 (line in Coconut source)
                _coconut_match_set_name_api = _coconut_match_args[0]  #657 (line in Coconut source)
                if not _coconut_match_kwargs:  #657 (line in Coconut source)
                    _coconut_match_check_5 = True  #657 (line in Coconut source)
            if _coconut_match_check_5:  #657 (line in Coconut source)
                api = _coconut_match_set_name_api  #657 (line in Coconut source)

                return _coconut_tail_call_of(noInstance)("ThrowAll", api)  #657 (line in Coconut source)



        if not _coconut_match_check_5:  #633 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def throwAll[S]', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_5 is None and _coconut_match_left_out_3)  #633 (line in Coconut source)




@_coconut_tco  #660 (line in Coconut source)
def _refuse(err: ServerError, _req: Request, respond: T.Any) -> IO[T.Any]:  #660 (line in Coconut source)
    return _coconut_tail_call_of(respond)(responseServerError(err))  #661 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_refuse)  #660 (line in Coconut source)


__all__ = [  #664 (line in Coconut source)
    "Auth",  #665 (line in Coconut source)
    "AuthResult",  #666 (line in Coconut source)
    "Authenticated",  #667 (line in Coconut source)
    "BadPassword",  #668 (line in Coconut source)
    "BasicAuth",  #669 (line in Coconut source)
    "Cookie",  #670 (line in Coconut source)
    "Indefinite",  #671 (line in Coconut source)
    "JWT",  #672 (line in Coconut source)
    "NoSuchUser",  #673 (line in Coconut source)
    "BasicAuthData",  #674 (line in Coconut source)
    "JWTSettings",  #675 (line in Coconut source)
    "defaultJWTSettings",  #676 (line in Coconut source)
    "XsrfCookieSettings",  #677 (line in Coconut source)
    "defaultXsrfCookieSettings",  #678 (line in Coconut source)
    "CookieSettings",  #679 (line in Coconut source)
    "defaultCookieSettings",  #680 (line in Coconut source)
    "BasicAuthCfg",  #681 (line in Coconut source)
    "AuthCheck",  #682 (line in Coconut source)
    "jwtAuthCheck",  #683 (line in Coconut source)
    "cookieAuthCheck",  #684 (line in Coconut source)
    "basicAuthCheck",  #685 (line in Coconut source)
    "runAuth",  #686 (line in Coconut source)
    "runAuths",  #687 (line in Coconut source)
    "encodeJWT",  #688 (line in Coconut source)
    "decodeJWT",  #689 (line in Coconut source)
    "makeJWT",  #690 (line in Coconut source)
    "verifyJWT",  #691 (line in Coconut source)
    "makeXsrfCookie",  #692 (line in Coconut source)
    "makeSessionCookie",  #693 (line in Coconut source)
    "makeSessionCookieBS",  #694 (line in Coconut source)
    "acceptLogin",  #695 (line in Coconut source)
    "clearSession",  #696 (line in Coconut source)
    "fromSecret",  #697 (line in Coconut source)
    "generateSecret",  #698 (line in Coconut source)
    "generateKey",  #699 (line in Coconut source)
    "writeKey",  #700 (line in Coconut source)
    "readKey",  #701 (line in Coconut source)
    "wwwAuthenticatedErr",  #702 (line in Coconut source)
    "throwAll"]  #703 (line in Coconut source)
