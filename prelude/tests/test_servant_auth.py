#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x609fcdab

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../prelude-source/tests/test_servant_auth.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Servant.Auth: servant-auth-server's own tests, and what goes with them."""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev142', '39', True)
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



import os  #3 (line in Coconut source)
import stat  #4 (line in Coconut source)
if TYPE_CHECKING:  #5 (line in Coconut source)
    import typing as T  #5 (line in Coconut source)
else:  #5 (line in Coconut source)
    try:  #5 (line in Coconut source)
        T = _coconut.typing  #5 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #5 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #5 (line in Coconut source)
from types import SimpleNamespace  #6 (line in Coconut source)

import pytest  #8 (line in Coconut source)

from prelude import IO  #10 (line in Coconut source)
from prelude import Just  #10 (line in Coconut source)
from prelude import Left  #10 (line in Coconut source)
from prelude import Maybe  #10 (line in Coconut source)
from prelude import Right  #10 (line in Coconut source)
from prelude import maybe  #10 (line in Coconut source)
from prelude import nothing  #10 (line in Coconut source)
from prelude import return_  #10 (line in Coconut source)
from prelude import unIO  #10 (line in Coconut source)
from prelude.base.classes import mappend  #11 (line in Coconut source)
from prelude.base.do_notation import do  #12 (line in Coconut source)
from prelude.Control.Monad.IO.Class import liftIO  #13 (line in Coconut source)
from prelude.Control.Monad.Reader import ask  #14 (line in Coconut source)
from prelude.Control.Monad.Reader import local  #14 (line in Coconut source)
from prelude.Data.Aeson import String  #15 (line in Coconut source)
from prelude.Data.Aeson import encode  #15 (line in Coconut source)
from prelude.Data.Aeson import toJSON  #15 (line in Coconut source)
from prelude.Data.CaseInsensitive import mk  #16 (line in Coconut source)
from prelude.Data.List import lookup  #17 (line in Coconut source)
from prelude.Data.Time.Clock import UTCTime  #18 (line in Coconut source)
from prelude.Data.Time.Clock import secondsToNominalDiffTime  #18 (line in Coconut source)
from prelude.Data.Time.Clock.POSIX import posixSecondsToUTCTime  #19 (line in Coconut source)
from prelude.Network.HTTP.Client import defaultManagerSettings  #20 (line in Coconut source)
from prelude.Network.HTTP.Client import newManager  #20 (line in Coconut source)
from prelude.Network.HTTP.Types.Method import GET  #21 (line in Coconut source)
from prelude.Network.HTTP.Types.Status import status200  #22 (line in Coconut source)
from prelude.Network.Wai import Application  #23 (line in Coconut source)
from prelude.Network.Wai import Request  #23 (line in Coconut source)
from prelude.Network.Wai import defaultRequest  #23 (line in Coconut source)
from prelude.Network.Wai import responseLBS  #23 (line in Coconut source)
from prelude.Network.Wai.Handler.Warp import testWithApplication as withApplication  #24 (line in Coconut source)
from prelude.Network.Wai.Test import SRequest  #25 (line in Coconut source)
from prelude.Network.Wai.Test import SResponse  #25 (line in Coconut source)
from prelude.Network.Wai.Test import runSession  #25 (line in Coconut source)
from prelude.Network.Wai.Test import setPath  #25 (line in Coconut source)
from prelude.Network.Wai.Test import srequest  #25 (line in Coconut source)
from prelude.Servant import Capture  #26 (line in Coconut source)
from prelude.Servant import Get  #26 (line in Coconut source)
from prelude.Servant import Handler  #26 (line in Coconut source)
from prelude.Servant import Header  #26 (line in Coconut source)
from prelude.Servant import JSON  #26 (line in Coconut source)
from prelude.Servant import NamedRoutes  #26 (line in Coconut source)
from prelude.Servant import NoContent  #26 (line in Coconut source)
from prelude.Servant import NoFraming  #26 (line in Coconut source)
from prelude.Servant import OctetStream  #26 (line in Coconut source)
from prelude.Servant import Post  #26 (line in Coconut source)
from prelude.Servant import Raw  #26 (line in Coconut source)
from prelude.Servant import ReqBody  #26 (line in Coconut source)
from prelude.Servant import StreamGet  #26 (line in Coconut source)
from prelude.Servant import UVerb  #26 (line in Coconut source)
from prelude.Servant import WithHeaders  #26 (line in Coconut source)
from prelude.Servant import WithStatus  #26 (line in Coconut source)
from prelude.Servant import addHeader  #26 (line in Coconut source)
from prelude.Servant import err401  #26 (line in Coconut source)
from prelude.Servant import err403  #26 (line in Coconut source)
from prelude.Servant import serveWithContext  #26 (line in Coconut source)
from prelude.Servant import throwError  #26 (line in Coconut source)
from prelude.Servant.API.Internal import BasicAuthData  #49 (line in Coconut source)
from prelude.Servant.Auth import Bearer  #50 (line in Coconut source)
from prelude.Servant.Auth import Token  #50 (line in Coconut source)
from prelude.Servant.Auth.Server import Auth  #51 (line in Coconut source)
from prelude.Servant.Auth.Server import AuthCheck  #51 (line in Coconut source)
from prelude.Servant.Auth.Server import AuthResult  #51 (line in Coconut source)
from prelude.Servant.Auth.Server import Authenticated  #51 (line in Coconut source)
from prelude.Servant.Auth.Server import BadPassword  #51 (line in Coconut source)
from prelude.Servant.Auth.Server import BasicAuth  #51 (line in Coconut source)
from prelude.Servant.Auth.Server import BasicAuthCfg  #51 (line in Coconut source)
from prelude.Servant.Auth.Server import Cookie  #51 (line in Coconut source)
from prelude.Servant.Auth.Server import CookieSettings  #51 (line in Coconut source)
from prelude.Servant.Auth.Server import Indefinite  #51 (line in Coconut source)
from prelude.Servant.Auth.Server import JWT  #51 (line in Coconut source)
from prelude.Servant.Auth.Server import JWTSettings  #51 (line in Coconut source)
from prelude.Servant.Auth.Server import NoSuchUser  #51 (line in Coconut source)
from prelude.Servant.Auth.Server import XsrfCookieSettings  #51 (line in Coconut source)
from prelude.Servant.Auth.Server import acceptLogin  #51 (line in Coconut source)
from prelude.Servant.Auth.Server import clearSession  #51 (line in Coconut source)
from prelude.Servant.Auth.Server import defaultJWTSettings  #51 (line in Coconut source)
from prelude.Servant.Auth.Server import defaultCookieSettings  #51 (line in Coconut source)
from prelude.Servant.Auth.Server import fromSecret  #51 (line in Coconut source)
from prelude.Servant.Auth.Server import generateKey  #51 (line in Coconut source)
from prelude.Servant.Auth.Server import generateSecret  #51 (line in Coconut source)
from prelude.Servant.Auth.Server import makeJWT  #51 (line in Coconut source)
from prelude.Servant.Auth.Server import makeSessionCookieBS  #51 (line in Coconut source)
from prelude.Servant.Auth.Server import readKey  #51 (line in Coconut source)
from prelude.Servant.Auth.Server import throwAll  #51 (line in Coconut source)
from prelude.Servant.Auth.Server import verifyJWT  #51 (line in Coconut source)
from prelude.Servant.Auth.Server import writeKey  #51 (line in Coconut source)
from prelude.Servant.Auth.Server import wwwAuthenticatedErr  #51 (line in Coconut source)
from prelude.Servant.Client import BaseUrl  #81 (line in Coconut source)
from prelude.Servant.Client import Http  #81 (line in Coconut source)
from prelude.Servant.Client import client  #81 (line in Coconut source)
from prelude.Servant.Client import mkClientEnv  #81 (line in Coconut source)
from prelude.Servant.Client import runClientM  #81 (line in Coconut source)
from prelude.Servant.Docs import docs  #82 (line in Coconut source)
from prelude.Servant.Docs import markdown  #82 (line in Coconut source)
from prelude.Servant.Docs import singleSample  #82 (line in Coconut source)
from prelude.Servant.Links import allLinks  #83 (line in Coconut source)
from prelude.Servant.OpenApi import toOpenApi  #84 (line in Coconut source)
from prelude.tests.helpers import raised  #85 (line in Coconut source)
from prelude.Web.Cookie import SetCookie  #86 (line in Coconut source)
from prelude.Web.Cookie import parseSetCookie  #86 (line in Coconut source)
import prelude.Web.JWT as Token_  #87 (line in Coconut source)


def made(x: T.Any) -> T.Any:  #90 (line in Coconut source)
    """What's in a Just or a Right."""  #91 (line in Coconut source)
    return x.x  #92 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(made)  #90 (line in Coconut source)


class User(_coconut.NamedTuple("User", [("name", 'str'), ("ident_", 'str')])):  #95 (line in Coconut source)
    __slots__ = ()  #95 (line in Coconut source)
    _coconut_is_data = True  #95 (line in Coconut source)
    __match_args__ = ('name', 'ident_')  #95 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #95 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #95 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #95 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #95 (line in Coconut source)
    def __eq__(self, other):  #95 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #95 (line in Coconut source)
    def __hash__(self):  #95 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #95 (line in Coconut source)
    if not TYPE_CHECKING:  #95 (line in Coconut source)
        name: str  #95 (line in Coconut source)
        ident_: str  #95 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #95 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #95 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #95 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #95 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #95 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name, ident_,) = _coconut.data_field_getters(2)  #95 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #95 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name', 'ident_'))  #95 (line in Coconut source)


ali = User("ali", "ali@the-thieves-den.com")  #98 (line in Coconut source)
key = unIO(generateKey)  #99 (line in Coconut source)
past = posixSecondsToUTCTime(secondsToNominalDiffTime(0))  #100 (line in Coconut source)
future = posixSecondsToUTCTime(secondsToNominalDiffTime(3155760000))  #101 (line in Coconut source)
jwtCfg = defaultJWTSettings(key)._replace(audienceMatches=lambda who: str(who) != "boo")  #102 (line in Coconut source)
xsrf = XsrfCookieSettings(  #103 (line in Coconut source)
    xsrfCookieName=b"TheyDinedOnMince", xsrfHeaderName=b"AndSlicesOfQuince")  #104 (line in Coconut source)
cookieCfg = CookieSettings(  #106 (line in Coconut source)
    cookieExpires=Just(future),  #107 (line in Coconut source)
    cookieIsSecure=False,  #108 (line in Coconut source)
    sessionCookieName=b"RuncibleSpoon",  #109 (line in Coconut source)
    cookieXsrfSetting=Just(xsrf))  #110 (line in Coconut source)
noXsrf = cookieCfg._replace(cookieXsrfSetting=nothing)  #112 (line in Coconut source)


@_coconut_tco  #115 (line in Coconut source)
def _who(given: BasicAuthData) -> IO[AuthResult[User]]:  #115 (line in Coconut source)
    return _coconut_tail_call_of(IO.__pure__)(  #116 (line in Coconut source)
        Authenticated(ali)  #117 (line in Coconut source)
        if given == BasicAuthData(b"ali", b"Open sesame")  #118 (line in Coconut source)
        else NoSuchUser() if given.basicAuthUsername == b"nobody" else Indefinite())  #119 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_who)  #115 (line in Coconut source)


class Dummy(SimpleNamespace):  #123 (line in Coconut source)
    """A record of routes, and one of what handles them."""  #124 (line in Coconut source)


_twoCookies = [Header("Set-Cookie", SetCookie), Header("Set-Cookie", SetCookie)]  #127 (line in Coconut source)

protected = (  #129 (line in Coconut source)
    Get([JSON,], int)  #130 (line in Coconut source)
    | ReqBody([JSON,], int) / Post([JSON,], int)  #131 (line in Coconut source)
    | "named" / NamedRoutes(Dummy(dummyInt="dummy" / Get([JSON,], int)))  #132 (line in Coconut source)
    | "header" / Get([JSON,], WithHeaders([Header("Blah", int),], int))  #133 (line in Coconut source)
    | "stream" / StreamGet(NoFraming(), OctetStream, bytes)  #134 (line in Coconut source)
    | "raw" / Raw())  #135 (line in Coconut source)


@_coconut_tco  #139 (line in Coconut source)
def _raw(_req: Request, respond: T.Any) -> IO[T.Any]:  #139 (line in Coconut source)
    return _coconut_tail_call_of(respond)(responseLBS(status200, [(mk(b"hi"), b"there"),], b"how are you?"))  #140 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_raw)  #139 (line in Coconut source)


if TYPE_CHECKING:  #143 (line in Coconut source)
    @_coconut_tco  #143 (line in Coconut source)
    def _protected(result: AuthResult[User]) -> T.Any:  #143 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, Authenticated, 'Authenticated', 1)  # type: _coconut_matched_fields  #145 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Indefinite, 'Indefinite', 0)  # type: _coconut_matched_fields  #153 (line in Coconut source)
        if _coconut.isinstance(result, Authenticated):  #145 (line in Coconut source)
            user = _coconut.data_fields_tuple(_coconut.fields_of(Authenticated)(result))[0]  #145 (line in Coconut source)
            return (lambda: return_(len(user.name)),  #146 (line in Coconut source)
                lambda n: return_(n),  #147 (line in Coconut source)
                Dummy(dummyInt=lambda: return_(len(user.name))),  #148 (line in Coconut source)
                lambda: return_(addHeader(1797, 17)),  #149 (line in Coconut source)
                lambda: return_([b"byte", b"string"]),  #150 (line in Coconut source)
                _raw)  #151 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(Indefinite, _coconut.typing.cast(Indefinite, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #153 (line in Coconut source)
        if _coconut.is_instance(result, _coconut_case_instance_0):  #153 (line in Coconut source)
            return throwAll(protected, err401)  #153 (line in Coconut source)
        return throwAll(protected, err403)  #154 (line in Coconut source)


else:  #143 (line in Coconut source)
    @_coconut_tco  #143 (line in Coconut source)
    @_coconut_match_params('1 result', {"result": 'AuthResult[User]', "return": 'T.Any'})  #143 (line in Coconut source)
    def _protected(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #143 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #143 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #143 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #143 (line in Coconut source)
        if not _coconut_match_check_0:  #145 (line in Coconut source)
            if _coconut_match_args_len == 1:  #145 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #145 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, Authenticated if TYPE_CHECKING or _coconut_type(Authenticated) is _coconut_type else _coconut_checkable(Authenticated)):  #145 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_fields(_coconut_match_temp_0, Authenticated, 'Authenticated', 1)  # type: _coconut_matched_fields  #145 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #145 (line in Coconut source)
                        _coconut_match_set_name_user = _coconut_match_temp_1[0]  #145 (line in Coconut source)
                        if not _coconut_match_kwargs:  #145 (line in Coconut source)
                            _coconut_match_check_0 = True  #145 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_1 is None:  #145 (line in Coconut source)
                        _coconut_match_check_0 = None  #145 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_0, Authenticated, 'Authenticated', 1, ())  #145 (line in Coconut source)
            if _coconut_match_check_0:  #145 (line in Coconut source)
                user = _coconut_match_set_name_user  #145 (line in Coconut source)

                return (lambda: return_(len(user.name)),  #146 (line in Coconut source)
                    lambda n: return_(n),  #147 (line in Coconut source)
                    Dummy(dummyInt=lambda: return_(len(user.name))),  #148 (line in Coconut source)
                    lambda: return_(addHeader(1797, 17)),  #149 (line in Coconut source)
                    lambda: return_([b"byte", b"string"]),  #150 (line in Coconut source)
                    _raw)  #151 (line in Coconut source)

        if not _coconut_match_check_0:  #153 (line in Coconut source)
            if _coconut_match_args_len == 1:  #153 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0]  #153 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, Indefinite if TYPE_CHECKING or _coconut_type(Indefinite) is _coconut_type else _coconut_checkable(Indefinite)):  #153 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_2, Indefinite, 'Indefinite', 0)  # type: _coconut_matched_fields  #153 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #153 (line in Coconut source)
                        if not _coconut_match_kwargs:  #153 (line in Coconut source)
                            _coconut_match_check_0 = True  #153 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_3 is None:  #153 (line in Coconut source)
                        _coconut_match_check_0 = None  #153 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_2, Indefinite, 'Indefinite', 0, ())  #153 (line in Coconut source)
            if _coconut_match_check_0:  #153 (line in Coconut source)

                return _coconut_tail_call_of(throwAll)(protected, err401)  #153 (line in Coconut source)

        if not _coconut_match_check_0:  #154 (line in Coconut source)
            if _coconut_match_args_len == 1:  #154 (line in Coconut source)
                if not _coconut_match_kwargs:  #154 (line in Coconut source)
                    _coconut_match_check_0 = True  #154 (line in Coconut source)
            if _coconut_match_check_0:  #154 (line in Coconut source)

                return _coconut_tail_call_of(throwAll)(protected, err403)  #154 (line in Coconut source)



        if not _coconut_match_check_0:  #143 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _protected', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #143 (line in Coconut source)




if TYPE_CHECKING:  #157 (line in Coconut source)
    @_coconut_tco  #157 (line in Coconut source)
    def _uverb(result: AuthResult[User]) -> Handler[T.Any]:  #157 (line in Coconut source)

        _coconut_case_fields_2 = _coconut_match_fields(None, Authenticated, 'Authenticated', 1)  # type: _coconut_matched_fields  #159 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, Indefinite, 'Indefinite', 0)  # type: _coconut_matched_fields  #160 (line in Coconut source)
        if _coconut.isinstance(result, Authenticated):  #159 (line in Coconut source)
            return return_(WithStatus(200, 42))  #159 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(Indefinite, _coconut.typing.cast(Indefinite, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #160 (line in Coconut source)
        if _coconut.is_instance(result, _coconut_case_instance_1):  #160 (line in Coconut source)
            return return_(WithStatus(401, "Authentication required"))  #160 (line in Coconut source)
        return return_(WithStatus(403, "Forbidden"))  #161 (line in Coconut source)


else:  #157 (line in Coconut source)
    @_coconut_tco  #157 (line in Coconut source)
    @_coconut_match_params('1 result', {"result": 'AuthResult[User]', "return": 'Handler[T.Any]'})  #157 (line in Coconut source)
    def _uverb(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #157 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #157 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #157 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #157 (line in Coconut source)
        if not _coconut_match_check_1:  #159 (line in Coconut source)
            if _coconut_match_args_len == 1:  #159 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0]  #159 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_4, Authenticated if TYPE_CHECKING or _coconut_type(Authenticated) is _coconut_type else _coconut_checkable(Authenticated)):  #159 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_fields(_coconut_match_temp_4, Authenticated, 'Authenticated', 1)  # type: _coconut_matched_fields  #159 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #159 (line in Coconut source)
                        if not _coconut_match_kwargs:  #159 (line in Coconut source)
                            _coconut_match_check_1 = True  #159 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_5 is None:  #159 (line in Coconut source)
                        _coconut_match_check_1 = None  #159 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_4, Authenticated, 'Authenticated', 1, ())  #159 (line in Coconut source)
            if _coconut_match_check_1:  #159 (line in Coconut source)

                return _coconut_tail_call_of(return_)(WithStatus(200, 42))  #159 (line in Coconut source)

        if not _coconut_match_check_1:  #160 (line in Coconut source)
            if _coconut_match_args_len == 1:  #160 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0]  #160 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_6, Indefinite if TYPE_CHECKING or _coconut_type(Indefinite) is _coconut_type else _coconut_checkable(Indefinite)):  #160 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_fields(_coconut_match_temp_6, Indefinite, 'Indefinite', 0)  # type: _coconut_matched_fields  #160 (line in Coconut source)
                    if _coconut_match_temp_7 is not None:  #160 (line in Coconut source)
                        if not _coconut_match_kwargs:  #160 (line in Coconut source)
                            _coconut_match_check_1 = True  #160 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_7 is None:  #160 (line in Coconut source)
                        _coconut_match_check_1 = None  #160 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_6, Indefinite, 'Indefinite', 0, ())  #160 (line in Coconut source)
            if _coconut_match_check_1:  #160 (line in Coconut source)

                return _coconut_tail_call_of(return_)(WithStatus(401, "Authentication required"))  #160 (line in Coconut source)

        if not _coconut_match_check_1:  #161 (line in Coconut source)
            if _coconut_match_args_len == 1:  #161 (line in Coconut source)
                if not _coconut_match_kwargs:  #161 (line in Coconut source)
                    _coconut_match_check_1 = True  #161 (line in Coconut source)
            if _coconut_match_check_1:  #161 (line in Coconut source)

                return _coconut_tail_call_of(return_)(WithStatus(403, "Forbidden"))  #161 (line in Coconut source)



        if not _coconut_match_check_1:  #157 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _uverb', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_1 is None and _coconut_match_left_out_1)  #157 (line in Coconut source)




@_coconut_tco  #164 (line in Coconut source)
def application(ways: _coconut.typing.Sequence[T.Any], ccfg: CookieSettings=cookieCfg) -> Application:  #164 (line in Coconut source)
    _coconut_where_api_0 = T.cast(T.Any, (  #173 (line in Coconut source)
        Auth(ways, User) / protected  #174 (line in Coconut source)
        | "uverb" / Auth(ways, User) / UVerb(  #175 (line in Coconut source)
            GET(), [JSON,], {200: int, 401: str, 403: str})  #176 (line in Coconut source)
        | "login" / ReqBody([JSON,], User) / Post(  #178 (line in Coconut source)
            [JSON,], WithHeaders(_twoCookies, NoContent))  #179 (line in Coconut source)
        | "logout" / Get([JSON,], WithHeaders(_twoCookies, NoContent))))  #181 (line in Coconut source)


    return _coconut_tail_call_of(serveWithContext)(_coconut_where_api_0, [ccfg, jwtCfg, BasicAuthCfg(_who)], (  #165 (line in Coconut source)
        _protected,  #166 (line in Coconut source)
        _uverb,  #167 (line in Coconut source)
        lambda user: liftIO(acceptLogin(ccfg, jwtCfg, user)).__fmap__(  #168 (line in Coconut source)
            lambda accept: accept.x(NoContent())),  #169 (line in Coconut source)
        lambda: return_(clearSession(ccfg, NoContent()))))  #171 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(application)  #164 (line in Coconut source)


if TYPE_CHECKING:  #185 (line in Coconut source)
    Sent = _coconut.TypeAliasType("Sent", '_coconut.typing.Sequence[(_coconut.typing.Tuple[str, bytes])]')  # type: _coconut.typing.TypeAlias  #185 (line in Coconut source)
else:  #185 (line in Coconut source)
    Sent = _coconut_type_alias('Sent', '_coconut.typing.Sequence[(_coconut.typing.Tuple[str, bytes])]', _coconut.globals())  #185 (line in Coconut source)



@_coconut_tco  #188 (line in Coconut source)
def asked(  #188 (line in Coconut source)
    app: Application,  #189 (line in Coconut source)
    path: str="/",  #190 (line in Coconut source)
    headers: Sent=(),  #191 (line in Coconut source)
    body: T.Any=None  #192 (line in Coconut source)
    ) -> SResponse:  #193 (line in Coconut source)
    _coconut_where_request_0 = setPath(defaultRequest, path)._replace(  #199 (line in Coconut source)
        requestMethod=b"GET" if body is None else b"POST",  #200 (line in Coconut source)
        requestHeaders=[  #201 (line in Coconut source)
            *((mk(name.encode()), value) for name, value in headers),  #202 (line in Coconut source)
            (mk(b"content-type"), b"application/json")])  #203 (line in Coconut source)


    return _coconut_tail_call_of(unIO)(  #194 (line in Coconut source)
        runSession(  #195 (line in Coconut source)
            srequest(SRequest(_coconut_where_request_0, b"" if body is None else encode(body))), app))  #196 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(asked)  #188 (line in Coconut source)


def code(*args: T.Any) -> int:  #208 (line in Coconut source)
    return asked(*args).simpleStatus.statusCode  #208 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(code)  #208 (line in Coconut source)


def cookiesOf(res: SResponse) -> T.Dict[bytes, SetCookie]:  #211 (line in Coconut source)
    return {  #212 (line in Coconut source)
        cookie.setCookieName: cookie  #213 (line in Coconut source)
        for name, value in res.simpleHeaders if name == mk(b"set-cookie")  #214 (line in Coconut source)
        for cookie in [parseSetCookie(value),]}  #215 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cookiesOf)  #211 (line in Coconut source)


@_coconut_tco  #219 (line in Coconut source)
def signed(claims: Token_.JWTClaimsSet, signer: Token_.EncodeSigner=key) -> bytes:  #219 (line in Coconut source)
    return _coconut_tail_call_of(Token_.encodeSigned(signer, Token_.JOSEHeader(), claims).encode)()  #220 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(signed)  #219 (line in Coconut source)


@_coconut_tco  #223 (line in Coconut source)
def claiming(**more: T.Any) -> Token_.JWTClaimsSet:  #223 (line in Coconut source)
    return _coconut_tail_call_of(Token_.JWTClaimsSet)(  #224 (line in Coconut source)
        unregisteredClaims=Token_.ClaimsMap({"dat": toJSON(ali)}), **more)  #225 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(claiming)  #223 (line in Coconut source)


def bearer(token: bytes) -> Sent:  #229 (line in Coconut source)
    return [("Authorization", b"Bearer " + token),]  #229 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bearer)  #229 (line in Coconut source)


def cookie(token: bytes, *others: bytes) -> (_coconut.typing.Tuple[str, bytes]):  #232 (line in Coconut source)
    return ("Cookie", b"; ".join([*others, b"RuncibleSpoon=" + token]))  #233 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cookie)  #232 (line in Coconut source)


@_coconut_tco  #236 (line in Coconut source)
def token(expires: Maybe[UTCTime]=nothing) -> bytes:  #236 (line in Coconut source)
    return _coconut_tail_call_of(made)(  #236 (line in Coconut source)
        unIO(makeJWT(ali, jwtCfg, expires)))  #237 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(token)  #236 (line in Coconut source)


both = application([JWT, Cookie])  #241 (line in Coconut source)
onlyCookies = application([Cookie,])  #242 (line in Coconut source)


def test_auth() -> None:  #245 (line in Coconut source)
    assert code(both) == 401  #246 (line in Coconut source)
    assert asked(both, "/", bearer(token())).simpleBody == b"3"  #247 (line in Coconut source)
    assert asked(both, "/", [], 5).simpleStatus.statusCode == 401  #248 (line in Coconut source)
    assert asked(both, "/", bearer(token()), 5).simpleBody == b"5"  #249 (line in Coconut source)
    assert asked(both, "/named/dummy", bearer(token())).simpleBody == b"3"  #250 (line in Coconut source)
    assert asked(both, "/stream", bearer(token())).simpleBody == b"bytestring"  #251 (line in Coconut source)
    assert (  #252 (line in Coconut source)
        [code(both, path) for path in ("/named/dummy", "/stream", "/raw", "/header")]  #253 (line in Coconut source)
        == [401,] * 4)  #254 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_auth)  #245 (line in Coconut source)


def test_headers_are_kept() -> None:  #258 (line in Coconut source)
    header = asked(both, "/header", bearer(token()))  #259 (line in Coconut source)
    assert lookup(mk(b"blah"), header.simpleHeaders) == Just(b"1797")  #260 (line in Coconut source)
    raw = asked(both, "/raw", bearer(token()))  #261 (line in Coconut source)
    assert raw.simpleBody == b"how are you?", TYPE_CHECKING or _coconut_assert_msg('raw.simpleBody == b"how are you?"', 'raw.simpleBody', raw.simpleBody)  #262 (line in Coconut source)
    assert lookup(mk(b"hi"), raw.simpleHeaders) == Just(b"there")  #263 (line in Coconut source)
    names = {b"RuncibleSpoon", b"TheyDinedOnMince"}  #264 (line in Coconut source)
    assert [set(cookiesOf(res)) for res in (header, raw)] == [names, names]  #265 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_headers_are_kept)  #258 (line in Coconut source)


def test_new_cookies_work() -> None:  #268 (line in Coconut source)
    first = cookiesOf(asked(both, "/", [  #269 (line in Coconut source)
        cookie(token(), b"TheyDinedOnMince=blah"), ("AndSlicesOfQuince", b"blah")]))  #270 (line in Coconut source)
    session, secret = first[b"RuncibleSpoon"], first[b"TheyDinedOnMince"]  #272 (line in Coconut source)
    assert (session.setCookieHttpOnly, secret.setCookieHttpOnly) == (True, False)  #273 (line in Coconut source)
    assert secret.setCookieExpires == Just(future) and secret.setCookiePath == Just(b"/")  #274 (line in Coconut source)
    again = asked(both, "/", [  #275 (line in Coconut source)
        cookie(session.setCookieValue, b"TheyDinedOnMince=" + secret.setCookieValue),  #276 (line in Coconut source)
        ("AndSlicesOfQuince", secret.setCookieValue)])  #277 (line in Coconut source)
    assert again.simpleBody == b"3", TYPE_CHECKING or _coconut_assert_msg('again.simpleBody == b"3"', 'again.simpleBody', again.simpleBody)  #279 (line in Coconut source)
    assert cookiesOf(again)[b"TheyDinedOnMince"].setCookieValue != secret.setCookieValue  #280 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_new_cookies_work)  #268 (line in Coconut source)


def test_xsrf() -> None:  #283 (line in Coconut source)
    other = [cookie(token(), b"TheyDinedOnMince=blerg"), ("AndSlicesOfQuince", b"blah")]  #284 (line in Coconut source)
    assert code(onlyCookies, "/", other) == 401  #285 (line in Coconut source)
    # (even where a 401 is one of the results)
    refused = [asked(onlyCookies, path, [cookie(token()),]) for path in ("/", "/uverb")]  #287 (line in Coconut source)
    assert (  #288 (line in Coconut source)
        [(res.simpleStatus.statusCode, cookiesOf(res)) for res in refused]  #289 (line in Coconut source)
        == [(401, {}),] * 2)  #290 (line in Coconut source)
    assert code(onlyCookies, "/", bearer(token())) == 401  #292 (line in Coconut source)
    getting = application(  #293 (line in Coconut source)
        [Cookie,],  #294 (line in Coconut source)
        cookieCfg._replace(cookieXsrfSetting=Just(xsrf._replace(xsrfExcludeGet=True))))  #295 (line in Coconut source)
    assert asked(getting, "/", [cookie(token()),]).simpleBody == b"3"  #297 (line in Coconut source)
    assert code(getting, "/", [cookie(token()),], 5) == 401  #298 (line in Coconut source)
    unchecked = application([Cookie,], noXsrf)  #299 (line in Coconut source)
    assert asked(unchecked, "/", [cookie(token()),]).simpleBody == b"3"  #300 (line in Coconut source)
    assert asked(unchecked, "/", [cookie(token()),], 5).simpleBody == b"5"  #301 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_xsrf)  #283 (line in Coconut source)


def test_logging_in_and_out() -> None:  #304 (line in Coconut source)
    login = cookiesOf(asked(onlyCookies, "/login", [], ali))  #305 (line in Coconut source)
    assert set(login) == {b"RuncibleSpoon", b"TheyDinedOnMince"}  #306 (line in Coconut source)
    secret = login[b"TheyDinedOnMince"].setCookieValue  #307 (line in Coconut source)
    sent = [  #308 (line in Coconut source)
        cookie(login[b"RuncibleSpoon"].setCookieValue, b"TheyDinedOnMince=" + secret),  #309 (line in Coconut source)
        ("AndSlicesOfQuince", secret)]  #310 (line in Coconut source)
    assert asked(onlyCookies, "/", sent).simpleBody == b"3"  #312 (line in Coconut source)
    logout = cookiesOf(asked(onlyCookies, "/logout", sent))  #313 (line in Coconut source)
    assert set(logout) == set(login)  #314 (line in Coconut source)
    assert all((made(old.setCookieExpires) < future for old in logout.values()))  #315 (line in Coconut source)
    assert all((made(old.setCookieMaxAge) == 0 for old in logout.values()))  #316 (line in Coconut source)
    plain = application([Cookie,], noXsrf)  #317 (line in Coconut source)
    assert set(cookiesOf(asked(plain, "/login", [], ali))) == {  #318 (line in Coconut source)
        b"RuncibleSpoon",  #319 (line in Coconut source)
        b"NO-XSRF-TOKEN",}  #320 (line in Coconut source)
    assert {  #322 (line in Coconut source)
        name: c.setCookieValue for name, c in cookiesOf(asked(plain, "/logout")).items()  #323 (line in Coconut source)
        } == {b"RuncibleSpoon": b"value", b"NO-XSRF-TOKEN": b""}  #324 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_logging_in_and_out)  #304 (line in Coconut source)


_JWTS: T.List[(_coconut.typing.Tuple[str, bytes, int])] = [(  #327 (line in Coconut source)
        "for somebody else",  #329 (line in Coconut source)
        signed(claiming(aud=Just(Right([made(Token_.stringOrURI("boo")),])))), 401),  #330 (line in Coconut source)
    ("for nobody", signed(claiming(aud=Just(Right([])))), 401), (  #333 (line in Coconut source)
        "for us",  #335 (line in Coconut source)
        signed(claiming(aud=Just(Left(made(Token_.stringOrURI("anythingElse")))))),  #336 (line in Coconut source)
        200),  #337 (line in Coconut source)
    ("not yet", signed(claiming(nbf=Token_.numericDate(3155760000))), 401),  #339 (line in Coconut source)
    ("already", signed(claiming(nbf=Token_.numericDate(10))), 200),  #340 (line in Coconut source)
    ("made later", signed(claiming(iat=Token_.numericDate(3155760000))), 401),  #341 (line in Coconut source)
    ("expired", token(Just(past)), 401),  #342 (line in Coconut source)
    ("not expired", token(Just(future)), 200),  #343 (line in Coconut source)
    ("not signed", Token_.encodeUnsigned(claiming(), Token_.JOSEHeader()).encode(), 401),  #344 (line in Coconut source)
    ("another key", signed(claiming(), fromSecret(b"x" * 32)), 401),  #345 (line in Coconut source)
    ("without a user", signed(Token_.JWTClaimsSet()), 401),  #346 (line in Coconut source)
    ("not a user", signed(claiming()._replace(  #347 (line in Coconut source)
        unregisteredClaims=Token_.ClaimsMap({"dat": String("{{")})))  #348 (line in Coconut source)
    , 401),  #349 (line in Coconut source)
    ("nonsense", b"\xff.\x00.", 401),  #350 (line in Coconut source)
    ("empty", b"", 401)]  #351 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #327 (line in Coconut source)


@pytest.mark.parametrize(  #355 (line in Coconut source)
    "_what, sent, expected", _JWTS, ids=[what for what, _, _ in _JWTS])  #356 (line in Coconut source)
@_coconut_lazy_annotated  #358 (line in Coconut source)
def test_jwt(_what: str, sent: bytes, expected: int) -> None:  #358 (line in Coconut source)
    assert code(application([JWT,]), "/", bearer(sent)) == expected  #359 (line in Coconut source)



def test_basic() -> None:  #362 (line in Coconut source)
    app = application([BasicAuth,])  #363 (line in Coconut source)
    sent = lambda pair: [("Authorization", b"Basic " + pair),]  #364 (line in Coconut source)
    # ali:Open sesame, thief:Open sesame, ali:phatic, and nobody:x
    assert [code(app, "/", sent(pair)) for pair in (  #366 (line in Coconut source)
        b"YWxpOk9wZW4gc2VzYW1l",  #367 (line in Coconut source)
        b"dGhpZWY6T3BlbiBzZXNhbWU=",  #368 (line in Coconut source)
        b"YWxpOnBoYXRpYw==",  #369 (line in Coconut source)
        b"bm9ib2R5Ong="  #370 (line in Coconut source)
        )] == [200, 401, 401, 403]  #371 (line in Coconut source)
    assert code(app) == 401  #372 (line in Coconut source)
    assert wwwAuthenticatedErr("cave").errHeaders == [  #373 (line in Coconut source)
        ("WWW-Authenticate", 'Basic realm="cave"'),]  #374 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_basic)  #362 (line in Coconut source)


def test_ones_own_way() -> None:  #378 (line in Coconut source)
    class Header_():  #379 (line in Coconut source)
        @staticmethod  #380 (line in Coconut source)
        @_coconut_tco  #381 (line in Coconut source)
        def __runAuth__(tp: T.Any, _context: T.Any) -> AuthCheck[T.Any]:  #381 (line in Coconut source)
            return _coconut_tail_call_of(AuthCheck)(lambda req: IO.__pure__(maybe(  #382 (line in Coconut source)
                Indefinite(),  #383 (line in Coconut source)
                lambda name: Authenticated(tp(name.decode(), "")) if name else BadPassword(),  #384 (line in Coconut source)
                lookup(mk(b"who"), req.requestHeaders))))  #385 (line in Coconut source)


        if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), {"T": lambda: T, "AuthCheck": lambda: AuthCheck})  #382 (line in Coconut source)

    app = application([JWT, Header_])  #388 (line in Coconut source)
    assert [code(app, "/", [("Who", name),]) for name in (b"Ada", b"")] == [200, 403]  #389 (line in Coconut source)
    assert asked(app, "/", [("Who", b""), *bearer(token())]).simpleBody == b"3"  #390 (line in Coconut source)
    assert (_coconut.isinstance)(raised(lambda: application([int,])), TypeError)  #391 (line in Coconut source)
    assert (_coconut.isinstance)(raised(lambda: serveWithContext(  #392 (line in Coconut source)
        Auth([JWT,], User) / Get([JSON,], int), [], lambda _: throwError(err401))),  #393 (line in Coconut source)
        LookupError)  #394 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_ones_own_way)  #378 (line in Coconut source)


def test_result_and_check() -> None:  #397 (line in Coconut source)
    results: T.List[AuthResult[int]] = [  #398 (line in Coconut source)
        BadPassword(),  #399 (line in Coconut source)
        NoSuchUser(),  #400 (line in Coconut source)
        Authenticated(1),  #401 (line in Coconut source)
        Indefinite()]  #402 (line in Coconut source)
    assert [r.__mappend__(Authenticated(2)) for r in results] == [  #404 (line in Coconut source)
        *results[:3],  #405 (line in Coconut source)
        Authenticated(2)]  #406 (line in Coconut source)
    assert [r.__bind__(lambda n: Authenticated(n + 1)) for r in results] == [  #408 (line in Coconut source)
        BadPassword(), NoSuchUser(), Authenticated(2), Indefinite()]  #409 (line in Coconut source)
    assert sorted(reversed(results)) == results  #411 (line in Coconut source)

    @do  #413 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"AuthCheck": lambda: not TYPE_CHECKING and AuthCheck, "str": lambda: not TYPE_CHECKING and str})  #414 (line in Coconut source)
    async def path() -> AuthCheck[str]:  #414 (line in Coconut source)
        req = await local(((lambda _coconut_obj: _coconut_obj._replace(isSecure=True)) if TYPE_CHECKING else _coconut.operator.methodcaller("_replace", isSecure=True)), ask)  #415 (line in Coconut source)
        extra = await liftIO(IO.__pure__("!"))  #416 (line in Coconut source)
        return return_(f"{req.isSecure}{extra}")  #417 (line in Coconut source)


    @do  #419 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"AuthCheck": lambda: not TYPE_CHECKING and AuthCheck, "str": lambda: not TYPE_CHECKING and str})  #420 (line in Coconut source)
    async def never() -> AuthCheck[str]:  #420 (line in Coconut source)
        _coconut_match_to_0 = await return_(nothing)  #421 (line in Coconut source)
        _coconut_match_check_2 = False  #421 (line in Coconut source)
        if TYPE_CHECKING:  #421 (line in Coconut source)
            _coconut_match_set_name_x = _coconut.unmatched  #421 (line in Coconut source)
            x = _coconut.unmatched  #421 (line in Coconut source)
        if _coconut.isinstance(_coconut_match_to_0, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #421 (line in Coconut source)
            _coconut_match_temp_8 = _coconut_match_fields(_coconut_match_to_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #421 (line in Coconut source)
            if _coconut_match_temp_8 is not None:  #421 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_8[0]  #421 (line in Coconut source)
                _coconut_match_check_2 = True  #421 (line in Coconut source)
            elif not TYPE_CHECKING and _coconut_match_temp_8 is None:  #421 (line in Coconut source)
                _coconut_match_check_2 = None  #421 (line in Coconut source)
                _coconut_match_left_out_2 = (_coconut_match_to_0, Just, 'Just', 1, ())  #421 (line in Coconut source)
        if _coconut_match_check_2:  #421 (line in Coconut source)
            x = _coconut_match_set_name_x  #421 (line in Coconut source)
        if not _coconut_match_check_2:  #421 (line in Coconut source)
            raise _coconut_MatchError('Just(x) = await return_(nothing)', _coconut_match_to_0, (), not TYPE_CHECKING and _coconut_match_check_2 is None and _coconut_match_left_out_2)  #421 (line in Coconut source)

        return return_(x)  #422 (line in Coconut source)


    run = lambda check: unIO(check.runAuthCheck(defaultRequest))  #424 (line in Coconut source)
    assert run(path()) == Authenticated("True!")  #425 (line in Coconut source)
    assert run(never()) == Indefinite()  #426 (line in Coconut source)
    assert run(never().__alt__(path())) == Authenticated("True!")  #427 (line in Coconut source)
    assert (  #428 (line in Coconut source)
        run(mappend(path(), AuthCheck(lambda _: IO.__pure__(BadPassword()))))  #429 (line in Coconut source)
        == Authenticated("True!"))  #430 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_result_and_check)  #397 (line in Coconut source)


def test_keys(tmp_path: T.Any) -> None:  #434 (line in Coconut source)
    path = str(tmp_path / "key")  #435 (line in Coconut source)
    unIO(writeKey(path))  #436 (line in Coconut source)
    assert os.path.getsize(path) == 256  #437 (line in Coconut source)
    if os.name == "posix":  #438 (line in Coconut source)
        assert stat.S_IMODE(os.stat(path).st_mode) == 0o600  #439 (line in Coconut source)
    settings = defaultJWTSettings(unIO(readKey(path)))  #440 (line in Coconut source)
    sent = made(unIO(makeJWT(ali, settings, nothing)))  #441 (line in Coconut source)
    assert unIO(verifyJWT(User, settings, sent)) == Just(ali)  #442 (line in Coconut source)
    assert unIO(verifyJWT(User, jwtCfg, sent)) == nothing  #443 (line in Coconut source)
    # either of two keys, while one takes the place of the other
    turning = JWTSettings(  #445 (line in Coconut source)
        key, IO.__pure__([Token_.toVerify(key), Token_.toVerify(unIO(readKey(path)))]))  #446 (line in Coconut source)
    assert unIO(verifyJWT(User, turning, sent)) == Just(ali)  #448 (line in Coconut source)
    weak = defaultJWTSettings(fromSecret(b"short"))  #449 (line in Coconut source)
    assert unIO(makeJWT(ali, weak, nothing)) == Left("KeySizeTooSmall")  #450 (line in Coconut source)
    assert unIO(makeSessionCookieBS(cookieCfg, weak, ali)) == nothing  #451 (line in Coconut source)
    assert unIO(generateSecret) != unIO(generateSecret)  #452 (line in Coconut source)
    default = made(unIO(makeSessionCookieBS(defaultCookieSettings, jwtCfg, ali)))  #453 (line in Coconut source)
    assert default.startswith(b"JWT-Cookie=ey")  #454 (line in Coconut source)
    assert default.endswith(b"; Path=/; HttpOnly; Secure; SameSite=Lax")  #455 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_keys)  #434 (line in Coconut source)


def test_own_claims() -> None:  #458 (line in Coconut source)
    class Named(_coconut.NamedTuple("Named", [("name", 'str')])):  #459 (line in Coconut source)
        __slots__ = ()  #459 (line in Coconut source)
        _coconut_is_data = True  #459 (line in Coconut source)
        __match_args__ = ('name',)  #459 (line in Coconut source)
        def __add__(self, other): return _coconut.NotImplemented  #459 (line in Coconut source)
        def __mul__(self, other): return _coconut.NotImplemented  #459 (line in Coconut source)
        def __rmul__(self, other): return _coconut.NotImplemented  #459 (line in Coconut source)
        __ne__ = _coconut.object.__ne__  #459 (line in Coconut source)
        def __eq__(self, other):  #459 (line in Coconut source)
            return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #459 (line in Coconut source)
        def __hash__(self):  #459 (line in Coconut source)
            return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #459 (line in Coconut source)
        if not TYPE_CHECKING:  #459 (line in Coconut source)
            name: str  #459 (line in Coconut source)
            _make = _coconut.classmethod(_coconut.data_fields_make)  #459 (line in Coconut source)
            _replace = _coconut.data_fields_replace  #459 (line in Coconut source)
            _asdict = _coconut.data_fields_asdict  #459 (line in Coconut source)
            __repr__ = _coconut.data_fields_repr  #459 (line in Coconut source)
            __replace__ = _coconut.data_copy_replace  #459 (line in Coconut source)
            if _coconut.namedtuple_fields_use_overrides: (name,) = _coconut.data_field_getters(1)  #459 (line in Coconut source)
            __reduce__ = _coconut_data_reduce  #459 (line in Coconut source)

        @_coconut_tco  #460 (line in Coconut source)
        def __toJWT__(self) -> Token_.JWTClaimsSet:  #460 (line in Coconut source)
            return _coconut_tail_call_of(Token_.JWTClaimsSet)(sub=Token_.stringOrURI(self.name))  #461 (line in Coconut source)


        @staticmethod  #463 (line in Coconut source)
        @_coconut_tco  #464 (line in Coconut source)
        def __fromJWT__(claims: Token_.JWTClaimsSet) -> T.Any:  #464 (line in Coconut source)
            return _coconut_tail_call_of(maybe)(Left("who?"), lambda s: Right(Named(str(s))), claims.sub)  #465 (line in Coconut source)


        if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), {"Token_": lambda: Token_, "T": lambda: T, "str": lambda: str}, data_fields=('name',))  #465 (line in Coconut source)

    sent = made(unIO(makeJWT(Named("Ada"), jwtCfg, Just(future))))  #467 (line in Coconut source)
    assert made(Token_.decode(sent.decode())).claims.sub == Token_.stringOrURI("Ada")  #468 (line in Coconut source)
    assert unIO(verifyJWT(Named, jwtCfg, sent)) == Just(Named("Ada"))  #469 (line in Coconut source)
    assert unIO(verifyJWT(Named, jwtCfg, token())) == nothing  #470 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_own_claims)  #458 (line in Coconut source)


def test_client() -> None:  #473 (line in Coconut source)
    api = "n" / Auth([Cookie, JWT], User) / Capture("n", int) / Get([JSON,], int)  #474 (line in Coconut source)

    @_coconut_tco  #476 (line in Coconut source)
    def served(result: AuthResult[User], n: int) -> Handler[int]:  #476 (line in Coconut source)
        if result == Authenticated(ali):  #477 (line in Coconut source)
            return _coconut_tail_call_of(return_)(n + 1)  #477 (line in Coconut source)
        return _coconut_tail_call_of(throwError)(err401)  #477 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(served, None, lambda: {"AuthResult": lambda: AuthResult, "User": lambda: User, "int": lambda: int, "Handler": lambda: Handler})  #476 (line in Coconut source)


    asking = client(api)  #479 (line in Coconut source)
    manager = unIO(newManager(defaultManagerSettings))  #480 (line in Coconut source)
    run = lambda m: unIO(withApplication(  #481 (line in Coconut source)
        IO.__pure__(serveWithContext(api, [cookieCfg, jwtCfg], served)),  #482 (line in Coconut source)
        lambda port: runClientM(m, mkClientEnv(manager, BaseUrl(Http(), "127.0.0.1", port)))))  #483 (line in Coconut source)
    assert run(asking(Token(token()), 4)) == Right(5)  #485 (line in Coconut source)
    assert (  #486 (line in Coconut source)
        made(run(asking(Token(b"?"), 4))).response.responseStatusCode.statusCode == 401)  #487 (line in Coconut source)
    assert (  #489 (line in Coconut source)
        ((str)(allLinks("n" / Auth([Bearer,], User) / Get([JSON,], int)))).count("n") > 0)  #490 (line in Coconut source)
    wrong = client(Auth([Cookie,], User) / Get([JSON,], int))  #492 (line in Coconut source)
    assert (_coconut.isinstance)(raised(lambda: run(wrong(Token(b"")))), TypeError)  #493 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_client)  #473 (line in Coconut source)


class Count(_coconut.NamedTuple("Count", [("count", 'int')])):  #496 (line in Coconut source)
    __slots__ = ()  #496 (line in Coconut source)
    _coconut_is_data = True  #496 (line in Coconut source)
    __match_args__ = ('count',)  #496 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #496 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #496 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #496 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #496 (line in Coconut source)
    def __eq__(self, other):  #496 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #496 (line in Coconut source)
    def __hash__(self):  #496 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #496 (line in Coconut source)
    if not TYPE_CHECKING:  #496 (line in Coconut source)
        count: int  #496 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #496 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #496 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #496 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #496 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #496 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (count,) = _coconut.data_field_getters(1)  #496 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #496 (line in Coconut source)

    @staticmethod  #497 (line in Coconut source)
    @_coconut_tco  #498 (line in Coconut source)
    def __toSamples__() -> T.Any:  #498 (line in Coconut source)
        return _coconut_tail_call_of(singleSample)(Count(3))  #498 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('count',))  #498 (line in Coconut source)

def test_docs_and_open_api() -> None:  #501 (line in Coconut source)
    one, two = (  #502 (line in Coconut source)
        Auth(ways, User) / Get([JSON,], Count)  #503 (line in Coconut source)
        for ways in ([JWT,], [JWT, Cookie, BasicAuth]))  #504 (line in Coconut source)
    assert "This part of the API is protected by JSON Web Tokens ([JWTs]" in markdown(  #506 (line in Coconut source)
        docs(one))  #507 (line in Coconut source)
    text = markdown(docs(two))  #509 (line in Coconut source)
    assert "following authentication mechanisms:\n\n * JSON Web Tokens" in text, TYPE_CHECKING or _coconut_assert_msg('"following authentication mechanisms:\\n\\n * JSON Web Tokens" in text', 'text', text)  #510 (line in Coconut source)
    assert "One of the following:\n\n * A JWT Token signed with this server's key\n * Cookies" in text, TYPE_CHECKING or _coconut_assert_msg('"One of the following:\\n\\n * A JWT Token signed with this server\'s key\\n * Cookies" in text', 'text', text)  #511 (line in Coconut source)
    document = toOpenApi(two)  #515 (line in Coconut source)
    assert made(Just(document.paths["/"].get)).security == [  #516 (line in Coconut source)
        {"JwtSecurity": []},  #517 (line in Coconut source)
        {"BasicAuth": []}]  #518 (line in Coconut source)
    assert set(document.components.securitySchemes) == {"JwtSecurity", "BasicAuth"}  #520 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_docs_and_open_api)  #501 (line in Coconut source)
