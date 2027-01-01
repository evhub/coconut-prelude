#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x4130906a

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../../prelude-source/Yesod/Auth/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Yesod.Auth (the yesod-auth package): a subsite that people log in on. Whoever
logs in gets an ID, which is kept in their session.

    @mkYesodData('''
    /       HomeR  GET
    /auth   AuthR  Auth getAuth
    ''')
    union AppRoute:
        data HomeR()
        data AuthR(route: AuthRoute)

    @mkYesodDispatch(AppRoute, globals())
    data App(pool: ConnectionPool) from YesodAuthPersist, YesodPersist, Yesod:
        __authId__ = type Key[User]

        def __dbPool__(self) -> ConnectionPool = self.pool
        def __authRoute__(self) -> Maybe[AppRoute] = Just(AuthR(LoginR()))
        def __loginDest__(self) -> AppRoute = HomeR()
        def __logoutDest__(self) -> AppRoute = HomeR()
        def __authPlugins__(self) -> AuthPlugin[] = [authEmail]

        def __authenticate__(self, creds: Creds) -> HandlerFor[App, AuthenticationResult] =
            runDB(getBy(UniqueUser(creds.credsIdent))).__fmap__(maybe$(
                UserError(InvalidLogin()), .entityKey ..> Authenticated
            ))

    @do
    async def getHomeR() -> HandlerFor[App, Html]:
        user = await requireAuth
        return defaultLayout(toWidget(toHtml(f"Hello, {user.entityVal.name}")))

The plugins here are in Yesod.Auth.Email, Yesod.Auth.Hardcoded, and, for while
a site is being worked on, Yesod.Auth.Dummy. What they say, such as InvalidLogin,
is from Yesod.Auth.Message.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev142', '39', True)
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

if not TYPE_CHECKING and _coconut_sys.version_info < (3, 11):
    BaseExceptionGroup, ExceptionGroup = _coconut.BaseExceptionGroup, _coconut.ExceptionGroup


if TYPE_CHECKING:  #38 (line in Coconut source)
    import typing as T  #38 (line in Coconut source)
else:  #38 (line in Coconut source)
    try:  #38 (line in Coconut source)
        T = _coconut.typing  #38 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #38 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #38 (line in Coconut source)

from prelude.base.classes import bind  #40 (line in Coconut source)
from prelude.base.classes import liftIO  #40 (line in Coconut source)
from prelude.base.classes import pure  #40 (line in Coconut source)
from prelude.base.do_notation import do  #41 (line in Coconut source)
from prelude.base.foldable import mapM_  #42 (line in Coconut source)
from prelude.base.instances import defines  #43 (line in Coconut source)
from prelude.base.instances import noInstance  #43 (line in Coconut source)
from prelude.base.types import Just  #44 (line in Coconut source)
from prelude.base.types import Maybe  #44 (line in Coconut source)
from prelude.base.types import Nothing  #44 (line in Coconut source)
from prelude.base.types import Unit  #44 (line in Coconut source)
from prelude.base.types import maybe  #44 (line in Coconut source)
from prelude.base.types import nothing  #44 (line in Coconut source)
from prelude.Control.Monad import when  #45 (line in Coconut source)
from prelude.Control.Monad.IO.Unlift import withRunInIO  #46 (line in Coconut source)
from prelude.Data.Aeson import Value  #47 (line in Coconut source)
from prelude.Data.Aeson import object as json_object  #47 (line in Coconut source)
from prelude.Database.Persist import Entity  #48 (line in Coconut source)
from prelude.Database.Persist import get  #48 (line in Coconut source)
from prelude.Network.HTTP.Client import Manager  #49 (line in Coconut source)
from prelude.Network.HTTP.Client import Request  #49 (line in Coconut source)
from prelude.Network.HTTP.Client import Response  #49 (line in Coconut source)
from prelude.Network.HTTP.Client import withResponse  #49 (line in Coconut source)
from prelude.Network.HTTP.Client.TLS import getGlobalManager  #50 (line in Coconut source)
from prelude.Network.HTTP.Types import Status  #51 (line in Coconut source)
from prelude.Network.HTTP.Types import status401  #51 (line in Coconut source)
from prelude.Network.HTTP.Types import status500  #51 (line in Coconut source)
from prelude.Yesod.Auth import Message as Msg  #52 (line in Coconut source)
from prelude.Yesod.Auth.Message import AuthMessage  #53 (line in Coconut source)
from prelude.Yesod.Auth.Routes import Auth  #54 (line in Coconut source)
from prelude.Yesod.Auth.Routes import AuthRoute  #54 (line in Coconut source)
from prelude.Yesod.Auth.Routes import CheckR  #54 (line in Coconut source)
from prelude.Yesod.Auth.Routes import LoginR  #54 (line in Coconut source)
from prelude.Yesod.Auth.Routes import LogoutR  #54 (line in Coconut source)
from prelude.Yesod.Auth.Routes import PluginR  #54 (line in Coconut source)
from prelude.Yesod.Core import Html  #62 (line in Coconut source)
from prelude.Yesod.Core import HandlerFor  #62 (line in Coconut source)
from prelude.Yesod.Core import SubHandlerFor  #62 (line in Coconut source)
from prelude.Yesod.Core import WidgetFor  #62 (line in Coconut source)
from prelude.Yesod.Core import defaultLayout  #62 (line in Coconut source)
from prelude.Yesod.Core import liftHandler  #62 (line in Coconut source)
from prelude.Yesod.Core import logError  #62 (line in Coconut source)
from prelude.Yesod.Core import mkYesodSubDispatch  #62 (line in Coconut source)
from prelude.Yesod.Core import shamlet  #62 (line in Coconut source)
from prelude.Yesod.Core import toWidget  #62 (line in Coconut source)
from prelude.Yesod.Core import TypedContent  #62 (line in Coconut source)
from prelude.Yesod.Core import whamlet  #62 (line in Coconut source)
from prelude.Yesod.Core.Content import typeHtml  #76 (line in Coconut source)
from prelude.Yesod.Core.Handler import addMessage  #77 (line in Coconut source)
from prelude.Yesod.Core.Handler import addMessageI  #77 (line in Coconut source)
from prelude.Yesod.Core.Handler import cached  #77 (line in Coconut source)
from prelude.Yesod.Core.Handler import deleteSession  #77 (line in Coconut source)
from prelude.Yesod.Core.Handler import getMessageRender  #77 (line in Coconut source)
from prelude.Yesod.Core.Handler import getRouteToParent  #77 (line in Coconut source)
from prelude.Yesod.Core.Handler import getYesod  #77 (line in Coconut source)
from prelude.Yesod.Core.Handler import languages  #77 (line in Coconut source)
from prelude.Yesod.Core.Handler import lookupSession  #77 (line in Coconut source)
from prelude.Yesod.Core.Handler import notAuthenticated  #77 (line in Coconut source)
from prelude.Yesod.Core.Handler import notFound  #77 (line in Coconut source)
from prelude.Yesod.Core.Handler import permissionDenied  #77 (line in Coconut source)
from prelude.Yesod.Core.Handler import provideRep  #77 (line in Coconut source)
from prelude.Yesod.Core.Handler import provideRepType  #77 (line in Coconut source)
from prelude.Yesod.Core.Handler import redirect  #77 (line in Coconut source)
from prelude.Yesod.Core.Handler import redirectToPost  #77 (line in Coconut source)
from prelude.Yesod.Core.Handler import redirectUltDest  #77 (line in Coconut source)
from prelude.Yesod.Core.Handler import selectRep  #77 (line in Coconut source)
from prelude.Yesod.Core.Handler import sendResponse  #77 (line in Coconut source)
from prelude.Yesod.Core.Handler import sendResponseStatus  #77 (line in Coconut source)
from prelude.Yesod.Core.Handler import setSession  #77 (line in Coconut source)
from prelude.Yesod.Core.Handler import setUltDestCurrent  #77 (line in Coconut source)
from prelude.Yesod.Core.Handler import setUltDestReferer  #77 (line in Coconut source)
from prelude.Yesod.Core.Handler import waiRequest  #77 (line in Coconut source)
from prelude.Yesod.Core.Json import acceptsJson  #103 (line in Coconut source)
from prelude.Yesod.Core.Widget import setTitle  #104 (line in Coconut source)
from prelude.Yesod.Core.Widget import setTitleI  #104 (line in Coconut source)
from prelude.Yesod.Persist.Core import runDB  #105 (line in Coconut source)
from prelude.Web.PathPieces import fromPathPiece  #106 (line in Coconut source)
from prelude.Web.PathPieces import toPathPiece  #106 (line in Coconut source)


#: type AuthHandler master a = forall m. MonadAuthHandler master m => m a
#: -- what the subsite's own handlers are. An action of the whole site's, a
#: --  HandlerFor, goes into one with liftHandler.
_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #112 (line in Coconut source)
if TYPE_CHECKING:  #112 (line in Coconut source)
    AuthHandler = _coconut.TypeAliasType("AuthHandler", 'SubHandlerFor[Auth, T.Any, _coconut_typevar_A_0]', type_params=(_coconut_typevar_A_0,))  # type: _coconut.typing.TypeAlias  #112 (line in Coconut source)
else:  #112 (line in Coconut source)
    AuthHandler = _coconut_type_alias('AuthHandler', 'SubHandlerFor[Auth, T.Any, _coconut_typevar_A_0]', _coconut.globals(), None, None, (_coconut_typevar_A_0,))  #112 (line in Coconut source)



#: -- what a site's or a plugin's handlers for the subsite can be, as most of
#: --  them have no need to know that they're in one
_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #117 (line in Coconut source)
if TYPE_CHECKING:  #117 (line in Coconut source)
    AnyAuthHandler = _coconut.TypeAliasType("AnyAuthHandler", '_coconut.typing.Union[HandlerFor[T.Any, _coconut_typevar_A_1], SubHandlerFor[Auth, T.Any, _coconut_typevar_A_1]]', type_params=(_coconut_typevar_A_1,))  # type: _coconut.typing.TypeAlias  #117 (line in Coconut source)
else:  #117 (line in Coconut source)
    AnyAuthHandler = _coconut_type_alias('AnyAuthHandler', '_coconut.typing.Union[HandlerFor[T.Any, _coconut_typevar_A_1], SubHandlerFor[Auth, T.Any, _coconut_typevar_A_1]]', _coconut.globals(), None, None, (_coconut_typevar_A_1,))  #117 (line in Coconut source)



_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #120 (line in Coconut source)

@_coconut_tco  #124 (line in Coconut source)
def inSubsite(handler: AnyAuthHandler[_coconut_typevar_A_2]) -> AuthHandler[_coconut_typevar_A_2]:  #120 (line in Coconut source)
    """
    Either kind of handler, as one of the subsite's. (Something that could be
    either, such as runDB(action), is the site's.)
    """  #124 (line in Coconut source)
    if (isinstance)(handler, SubHandlerFor):  #125 (line in Coconut source)
        return handler  #125 (line in Coconut source)
    return _coconut_tail_call_of(SubHandlerFor.resolve)(  #125 (line in Coconut source)
        liftHandler(handler))  #126 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(inSubsite)  #120 (line in Coconut source)


@_coconut_tco  #130 (line in Coconut source)
def getAuth(site: T.Any) -> Auth:  #130 (line in Coconut source)
    """
    getAuth :: a -> Auth
    -- what goes with the route: /auth AuthR Auth getAuth
    """  #134 (line in Coconut source)
    return _coconut_tail_call_of(Auth)()  #135 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getAuth)  #130 (line in Coconut source)


class Creds(_coconut.NamedTuple("Creds", [("credsPlugin", 'str'), ("credsIdent", 'str'), ("credsExtra", '_coconut.typing.Sequence[(_coconut.typing.Tuple[str, str])]')])):  #138 (line in Coconut source)
    """
    data Creds master = Creds {credsPlugin :: Text, credsIdent :: Text, credsExtra :: [(Text, Text)]}
    -- who a plugin has found someone to be, in its own way
    """  #142 (line in Coconut source)


    __slots__ = ()  #138 (line in Coconut source)
    _coconut_is_data = True  #138 (line in Coconut source)
    __match_args__ = ('credsPlugin', 'credsIdent', 'credsExtra')  #138 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #138 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #138 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #138 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #138 (line in Coconut source)
    def __eq__(self, other):  #138 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #138 (line in Coconut source)
    def __hash__(self):  #138 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #138 (line in Coconut source)
    if not TYPE_CHECKING:  #138 (line in Coconut source)
        credsPlugin: str  #138 (line in Coconut source)
        credsIdent: str  #138 (line in Coconut source)
        credsExtra: _coconut.typing.Sequence[(_coconut.typing.Tuple[str, str])]  #138 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #138 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #138 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #138 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #138 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #138 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (credsPlugin, credsIdent, credsExtra,) = _coconut.data_field_getters(3)  #138 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #138 (line in Coconut source)
    def __new__(cls, credsPlugin: str, credsIdent: str, credsExtra: _coconut.typing.Sequence[(_coconut.typing.Tuple[str, str])]=()):  #138 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (credsPlugin, credsIdent, credsExtra))  #138 (line in Coconut source)
    if not TYPE_CHECKING:  #138 (line in Coconut source)
        _coconut_data_defaults = {2: __new__.__defaults__[0]}  #138 (line in Coconut source)
        _field_defaults = {"credsExtra": __new__.__defaults__[0]}  #138 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('credsPlugin', 'credsIdent', 'credsExtra'))  #138 (line in Coconut source)

class AuthPlugin(_coconut.NamedTuple("AuthPlugin", [("apName", 'str'), ("apDispatch", '_coconut.typing.Callable[[str, _coconut.typing.Sequence[str]], AnyAuthHandler[T.Any]]'), ("apLogin", '_coconut.typing.Callable[[_coconut.typing.Callable[[AuthRoute], T.Any]], WidgetFor[T.Any, Unit]]')])):  #145 (line in Coconut source)
    """
    data AuthPlugin master = AuthPlugin
        { apName :: Text
        , apDispatch :: Method -> [Piece] -> AuthHandler master TypedContent
        , apLogin :: (Route Auth -> Route master) -> WidgetFor master ()
        }
    -- a way to log in: what answers requests (such as of "GET") for its pages,
    --  PluginR(apName, pieces), and what it has on the page to log in on, given
    --  what makes the site's routes from AuthRoutes
    """  #159 (line in Coconut source)


    __slots__ = ()  #145 (line in Coconut source)
    _coconut_is_data = True  #145 (line in Coconut source)
    __match_args__ = ('apName', 'apDispatch', 'apLogin')  #145 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #145 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #145 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #145 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #145 (line in Coconut source)
    def __eq__(self, other):  #145 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #145 (line in Coconut source)
    def __hash__(self):  #145 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #145 (line in Coconut source)
    if not TYPE_CHECKING:  #145 (line in Coconut source)
        apName: str  #145 (line in Coconut source)
        apDispatch: _coconut.typing.Callable[[str, _coconut.typing.Sequence[str]], AnyAuthHandler[T.Any]]  #145 (line in Coconut source)
        apLogin: _coconut.typing.Callable[[_coconut.typing.Callable[[AuthRoute], T.Any]], WidgetFor[T.Any, Unit]]  #145 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #145 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #145 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #145 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #145 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #145 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (apName, apDispatch, apLogin,) = _coconut.data_field_getters(3)  #145 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #145 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('apName', 'apDispatch', 'apLogin'))  #145 (line in Coconut source)

_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #162 (line in Coconut source)
class _coconut_union_AuthenticationResult(_coconut.union_base, _coconut.typing.Generic[_coconut_typevar_A_3]):  #162 (line in Coconut source)
    """
    data AuthenticationResult master
        = Authenticated (AuthId master) | UserError AuthMessage | ServerError Text
    """  #166 (line in Coconut source)
    __slots__ = ()  #162 (line in Coconut source)
    if TYPE_CHECKING:  #162 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Type[_coconut_union_AuthenticationResult[_coconut.typing.Any]], ...]]'  #162 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_AuthenticationResult[_coconut.typing.Any]]]'  #162 (line in Coconut source)
    else:  #162 (line in Coconut source)
        _coconut_union_variants = ('Authenticated', 'UserError', 'ServerError')  #162 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_AuthenticationResult = _coconut.class_named(_coconut_py_str('AuthenticationResult'))(_coconut_union_AuthenticationResult)  #162 (line in Coconut source)
if TYPE_CHECKING:  #167 (line in Coconut source)
    class _coconut_data_fields_Authenticated(_coconut.typing.Tuple['_coconut_typevar_A_3'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_3]):  #167 (line in Coconut source)
        __match_args__ = ('authId',)  #167 (line in Coconut source)
        def __new__(cls, authId: '_coconut_typevar_A_3'):  #167 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #167 (line in Coconut source)
        @_coconut.property  #167 (line in Coconut source)
        def authId(self) -> '_coconut_typevar_A_3':  #167 (line in Coconut source)
            raise _coconut.NotImplementedError()  #167 (line in Coconut source)
else:  #167 (line in Coconut source)
    class _coconut_data_fields_Authenticated(_coconut.NamedTuple("Authenticated", [("authId", '_coconut_typevar_A_3')]), _coconut.typing.Generic[_coconut_typevar_A_3]):  #167 (line in Coconut source)
        __slots__ = ()  #167 (line in Coconut source)
class Authenticated(_coconut_union_AuthenticationResult[_coconut_typevar_A_3], _coconut_data_fields_Authenticated[_coconut_typevar_A_3], _coconut.union_variant):  #167 (line in Coconut source)
    __slots__ = ()  #167 (line in Coconut source)
    _coconut_is_data = True  #167 (line in Coconut source)
    __match_args__ = ('authId',)  #167 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #167 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #167 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #167 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #167 (line in Coconut source)
    def __eq__(self, other):  #167 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #167 (line in Coconut source)
    def __hash__(self):  #167 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #167 (line in Coconut source)
    if not TYPE_CHECKING:  #167 (line in Coconut source)
        authId: _coconut_typevar_A_3  #167 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #167 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #167 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #167 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #167 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #167 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #167 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (authId,) = _coconut.data_field_getters(1)  #167 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #167 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('authId',))  #167 (line in Coconut source)
if TYPE_CHECKING:  #168 (line in Coconut source)
    class _coconut_data_fields_UserError(_coconut.typing.Tuple['AuthMessage'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_3]):  #168 (line in Coconut source)
        __match_args__ = ('message',)  #168 (line in Coconut source)
        def __new__(cls, message: 'AuthMessage') -> 'UserError[_coconut.typing.Any]':  #168 (line in Coconut source)
            raise _coconut.NotImplementedError()  #168 (line in Coconut source)
        @_coconut.property  #168 (line in Coconut source)
        def message(self) -> 'AuthMessage':  #168 (line in Coconut source)
            raise _coconut.NotImplementedError()  #168 (line in Coconut source)
else:  #168 (line in Coconut source)
    class _coconut_data_fields_UserError(_coconut.NamedTuple("UserError", [("message", 'AuthMessage')]), _coconut.typing.Generic[_coconut_typevar_A_3]):  #168 (line in Coconut source)
        __slots__ = ()  #168 (line in Coconut source)
class UserError(_coconut_union_AuthenticationResult[_coconut_typevar_A_3], _coconut_data_fields_UserError[_coconut_typevar_A_3], _coconut.union_variant):  #168 (line in Coconut source)
    __slots__ = ()  #168 (line in Coconut source)
    _coconut_is_data = True  #168 (line in Coconut source)
    __match_args__ = ('message',)  #168 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #168 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #168 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #168 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #168 (line in Coconut source)
    def __eq__(self, other):  #168 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #168 (line in Coconut source)
    def __hash__(self):  #168 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #168 (line in Coconut source)
    if not TYPE_CHECKING:  #168 (line in Coconut source)
        message: AuthMessage  #168 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #168 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #168 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #168 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #168 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #168 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #168 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (message,) = _coconut.data_field_getters(1)  #168 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #168 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('message',))  #168 (line in Coconut source)
if TYPE_CHECKING:  #169 (line in Coconut source)
    class _coconut_data_fields_ServerError(_coconut.typing.Tuple['str'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_3]):  #169 (line in Coconut source)
        __match_args__ = ('reason',)  #169 (line in Coconut source)
        def __new__(cls, reason: 'str') -> 'ServerError[_coconut.typing.Any]':  #169 (line in Coconut source)
            raise _coconut.NotImplementedError()  #169 (line in Coconut source)
        @_coconut.property  #169 (line in Coconut source)
        def reason(self) -> 'str':  #169 (line in Coconut source)
            raise _coconut.NotImplementedError()  #169 (line in Coconut source)
else:  #169 (line in Coconut source)
    class _coconut_data_fields_ServerError(_coconut.NamedTuple("ServerError", [("reason", 'str')]), _coconut.typing.Generic[_coconut_typevar_A_3]):  #169 (line in Coconut source)
        __slots__ = ()  #169 (line in Coconut source)
class ServerError(_coconut_union_AuthenticationResult[_coconut_typevar_A_3], _coconut_data_fields_ServerError[_coconut_typevar_A_3], _coconut.union_variant):  #169 (line in Coconut source)
    __slots__ = ()  #169 (line in Coconut source)
    _coconut_is_data = True  #169 (line in Coconut source)
    __match_args__ = ('reason',)  #169 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #169 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #169 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #169 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #169 (line in Coconut source)
    def __eq__(self, other):  #169 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #169 (line in Coconut source)
    def __hash__(self):  #169 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #169 (line in Coconut source)
    if not TYPE_CHECKING:  #169 (line in Coconut source)
        reason: str  #169 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #169 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #169 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #169 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #169 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #169 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #169 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (reason,) = _coconut.data_field_getters(1)  #169 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #169 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('reason',))  #169 (line in Coconut source)


# Sites that people can log in on:


if TYPE_CHECKING:  #162 (line in Coconut source)
    AuthenticationResult: _coconut.typing.TypeAlias = _coconut.typing.Union[Authenticated[_coconut_typevar_A_3], UserError[_coconut_typevar_A_3], ServerError[_coconut_typevar_A_3]]  #162 (line in Coconut source)
else:  #162 (line in Coconut source)
    _coconut_union_AuthenticationResult.__union_variants__ = (Authenticated, UserError, ServerError)  #162 (line in Coconut source)
    _coconut_union_AuthenticationResult.__union__ = _coconut_union_AuthenticationResult  #162 (line in Coconut source)
    AuthenticationResult = _coconut_union_AuthenticationResult  #162 (line in Coconut source)

_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #304 (line in Coconut source)
class YesodAuth():  #175 (line in Coconut source)
    """
    class (Yesod master, PathPiece (AuthId master), RenderMessage master FormMessage)
        => YesodAuth master
    -- a base class for sites. They have to define __loginDest__, __logoutDest__,
    --  __authPlugins__, and either __authenticate__ or __getAuthId__.
    """  #181 (line in Coconut source)

    #: type AuthId master
    #: -- what type of ID people have: any PathPiece
    __authId__: T.Any = str  #185 (line in Coconut source)

    #: -- (so that /auth AuthR Auth getAuth works without importing getAuth)
    getAuth = Auth()  #188 (line in Coconut source)

    @_coconut_tco  #190 (line in Coconut source)
    def __loginDest__(self) -> T.Any:  #190 (line in Coconut source)
        """
        loginDest :: master -> Route master
        -- where to go after logging in, if there isn't somewhere to go back to
        """  #194 (line in Coconut source)
        return _coconut_tail_call_of(noInstance)("YesodAuth", self)  #195 (line in Coconut source)


    @_coconut_tco  #197 (line in Coconut source)
    def __logoutDest__(self) -> T.Any:  #197 (line in Coconut source)
        """
        logoutDest :: master -> Route master
        """  #200 (line in Coconut source)
        return _coconut_tail_call_of(noInstance)("YesodAuth", self)  #201 (line in Coconut source)


    @_coconut_tco  #203 (line in Coconut source)
    def __authPlugins__(self) -> _coconut.typing.Sequence[AuthPlugin]:  #203 (line in Coconut source)
        """
        authPlugins :: master -> [AuthPlugin master]
        -- the ways to log in
        """  #207 (line in Coconut source)
        return _coconut_tail_call_of(noInstance)("YesodAuth", self)  #208 (line in Coconut source)


    @_coconut_tco  #210 (line in Coconut source)
    def __authenticate__(  #210 (line in Coconut source)
        self,  #211 (line in Coconut source)
        creds: Creds  #212 (line in Coconut source)
        ) -> HandlerFor[T.Any, AuthenticationResult[T.Any]]:  #213 (line in Coconut source)
        """
        authenticate :: Creds master -> m (AuthenticationResult master)
        -- who somebody is, which is how a site adds new users too
        """  #217 (line in Coconut source)
        if type(self).__getAuthId__ is not YesodAuth.__getAuthId__:  #222 (line in Coconut source)
            return _coconut_tail_call_of(self.__getAuthId__(creds).__fmap__)(_coconut_partial(  #219 (line in Coconut source)
                    maybe, UserError(Msg.InvalidLogin()), Authenticated))  #220 (line in Coconut source)
        return _coconut_tail_call_of(noInstance)("YesodAuth", self)  #223 (line in Coconut source)


    @_coconut_tco  #226 (line in Coconut source)
    def __getAuthId__(self, creds: Creds) -> HandlerFor[T.Any, Maybe[T.Any]]:  #226 (line in Coconut source)
        """
        getAuthId :: Creds master -> m (Maybe (AuthId master))
        """  #229 (line in Coconut source)
        return _coconut_tail_call_of(self.__authenticate__(creds).__fmap__)(  #230 (line in Coconut source)
            lambda found: Just(found.authId) if (isinstance)(found, Authenticated) else nothing)  #231 (line in Coconut source)


    @_coconut_tco  #234 (line in Coconut source)
    def __authLayout__(  #234 (line in Coconut source)
        self,  #235 (line in Coconut source)
        widget: WidgetFor[T.Any, T.Any]  #236 (line in Coconut source)
        ) -> HandlerFor[T.Any, Html]:  #237 (line in Coconut source)
        """
        authLayout :: WidgetFor master () -> m Html
        -- what's around the subsite's pages
        """  #241 (line in Coconut source)
        return _coconut_tail_call_of(defaultLayout)(widget)  #242 (line in Coconut source)


    def __loginHandler__(self) -> AnyAuthHandler[Html]:  #244 (line in Coconut source)
        """
        loginHandler :: AuthHandler master Html
        -- the page to log in on
        """  #248 (line in Coconut source)
        return defaultLoginHandler  #249 (line in Coconut source)


    @_coconut_tco  #251 (line in Coconut source)
    def __renderAuthMessage__(self, langs: _coconut.typing.Sequence[str], message: AuthMessage) -> str:  #251 (line in Coconut source)
        """
        renderAuthMessage :: master -> [Text] -> AuthMessage -> Text
        """  #254 (line in Coconut source)
        return _coconut_tail_call_of(Msg.defaultMessage)(message)  #255 (line in Coconut source)


    def __redirectToReferer__(self) -> bool:  #257 (line in Coconut source)
        """
        redirectToReferer :: master -> Bool
        -- whether to go back to the page that the link to log in or out was on
        """  #261 (line in Coconut source)
        return False  #262 (line in Coconut source)


    def __redirectToCurrent__(self) -> bool:  #264 (line in Coconut source)
        """
        redirectToCurrent :: master -> Bool
        -- whether to go back to a page that someone had to log in for
        """  #268 (line in Coconut source)
        return True  #269 (line in Coconut source)


    @_coconut_tco  #271 (line in Coconut source)
    def __authHttpManager__(self) -> HandlerFor[T.Any, Manager]:  #271 (line in Coconut source)
        """
        authHttpManager :: m Manager
        -- for plugins that ask other servers
        """  #275 (line in Coconut source)
        return _coconut_tail_call_of(liftIO)(getGlobalManager)  #276 (line in Coconut source)


    @_coconut_tco  #278 (line in Coconut source)
    def __onLogin__(self) -> HandlerFor[T.Any, Unit]:  #278 (line in Coconut source)
        """
        onLogin :: m ()
        """  #281 (line in Coconut source)
        return _coconut_tail_call_of(addMessageI)("success", Msg.NowLoggedIn())  #282 (line in Coconut source)


    @_coconut_tco  #284 (line in Coconut source)
    def __onLogout__(self) -> HandlerFor[T.Any, Unit]:  #284 (line in Coconut source)
        """
        onLogout :: m ()
        """  #287 (line in Coconut source)
        return _coconut_tail_call_of(pure)(())  #288 (line in Coconut source)


    def __maybeAuthId__(self) -> HandlerFor[T.Any, Maybe[T.Any]]:  #290 (line in Coconut source)
        """
        maybeAuthId :: m (Maybe (AuthId master))
        -- who sent this request: defaultMaybeAuthId, unless there's another way
        --  to tell, such as by a header
        """  #295 (line in Coconut source)
        return defaultMaybeAuthId  #296 (line in Coconut source)


    @_coconut_tco  #298 (line in Coconut source)
    def __onErrorHtml__(self, dest: T.Any, msg: str) -> HandlerFor[T.Any, Html]:  #298 (line in Coconut source)
        """
        onErrorHtml :: Route master -> Text -> m Html
        """  #301 (line in Coconut source)
        return _coconut_tail_call_of((bind))(addMessage("error", msg), (lambda _: redirect(dest)))  #302 (line in Coconut source)


    @_coconut_tco  #304 (line in Coconut source)
    def __runHttpRequest__(self, req: Request, inner: _coconut.typing.Callable[[Response[T.Any]], HandlerFor[T.Any, _coconut_typevar_A_4]]) -> HandlerFor[T.Any, _coconut_typevar_A_4]:  #304 (line in Coconut source)
        """
        runHttpRequest :: Request -> (Response BodyReader -> m a) -> m a
        """  #311 (line in Coconut source)
        return _coconut_tail_call_of((bind))(T.cast(T.Any, self.__authHttpManager__()),  #312 (line in Coconut source)
            (lambda manager: withRunInIO(lambda run: withResponse(req, manager, _coconut_base_compose(inner, (run, 0, False))))))  #313 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #312 (line in Coconut source)

class YesodAuthPersist(YesodAuth):  #317 (line in Coconut source)
    """
    class (YesodAuth master, YesodPersist master) => YesodAuthPersist master
    -- for sites with something for each ID, such as the row of a table that's
    --  its Key. Anyone whose row is gone isn't logged in any more.
    """  #322 (line in Coconut source)

    @_coconut_tco  #324 (line in Coconut source)
    def __getAuthEntity__(self, auth_id: T.Any) -> HandlerFor[T.Any, Maybe[T.Any]]:  #324 (line in Coconut source)
        """
        getAuthEntity :: AuthId master -> m (Maybe (AuthEntity master))
        """  #327 (line in Coconut source)
        return _coconut_tail_call_of(runDB)(get(auth_id))  #328 (line in Coconut source)


    # The methods, for the site of the request:



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #328 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #328 (line in Coconut source)

@_coconut_tco  #334 (line in Coconut source)
def _by_site(func: _coconut.typing.Callable[[T.Any], T.Any]) -> T.Any:  #334 (line in Coconut source)
    return _coconut_tail_call_of((bind))(T.cast(T.Any, getYesod), func)  #334 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_by_site)  #334 (line in Coconut source)


@_coconut_tco  #337 (line in Coconut source)
def authLayout(widget: WidgetFor[T.Any, T.Any]) -> HandlerFor[T.Any, Html]:  #337 (line in Coconut source)
    """
    authLayout :: YesodAuth master => WidgetFor master () -> m Html
    """  #340 (line in Coconut source)
    return _coconut_tail_call_of(_by_site)(_coconut.operator.methodcaller("__authLayout__", widget))  #341 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(authLayout)  #337 (line in Coconut source)


@_coconut_tco  #344 (line in Coconut source)
def authenticate(creds: Creds) -> HandlerFor[T.Any, AuthenticationResult[T.Any]]:  #344 (line in Coconut source)
    """
    authenticate :: YesodAuth master => Creds master -> m (AuthenticationResult master)
    """  #347 (line in Coconut source)
    return _coconut_tail_call_of(_by_site)(_coconut.operator.methodcaller("__authenticate__", creds))  #348 (line in Coconut source)


#: maybeAuthId :: YesodAuth master => m (Maybe (AuthId master))
#: -- who sent this request, if they've logged in
if not TYPE_CHECKING: _coconut_lazy_annotate_def(authenticate)  #344 (line in Coconut source)


maybeAuthId: HandlerFor[T.Any, Maybe[T.Any]] = _by_site(((lambda _coconut_obj: _coconut_obj.__maybeAuthId__()) if TYPE_CHECKING else _coconut.operator.methodcaller("__maybeAuthId__")))  #353 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #353 (line in Coconut source)

#: authHttpManager :: YesodAuth master => m Manager
authHttpManager: HandlerFor[T.Any, Manager] = _by_site(((lambda _coconut_obj: _coconut_obj.__authHttpManager__()) if TYPE_CHECKING else _coconut.operator.methodcaller("__authHttpManager__")))  #356 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #356 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #359 (line in Coconut source)

@_coconut_tco  #365 (line in Coconut source)
def runHttpRequest(  #359 (line in Coconut source)
    req: Request,  #360 (line in Coconut source)
    inner: _coconut.typing.Callable[[Response[T.Any]], HandlerFor[T.Any, _coconut_typevar_A_5]]  #361 (line in Coconut source)
    ) -> HandlerFor[T.Any, _coconut_typevar_A_5]:  #362 (line in Coconut source)
    """
    runHttpRequest :: YesodAuth master => Request -> (Response BodyReader -> m a) -> m a
    """  #365 (line in Coconut source)
    return _coconut_tail_call_of(_by_site)(_coconut.operator.methodcaller("__runHttpRequest__", req, inner))  #366 (line in Coconut source)


# Who someone is:


#: credsKey :: Text
#: -- where the session has the ID
if not TYPE_CHECKING: _coconut_lazy_annotate_def(runHttpRequest)  #359 (line in Coconut source)


credsKey = "_ID"  #374 (line in Coconut source)


class _Cached(_coconut.NamedTuple("_Cached", [("found", 'Maybe[T.Any]')])):  #377 (line in Coconut source)
    __slots__ = ()  #377 (line in Coconut source)
    _coconut_is_data = True  #377 (line in Coconut source)
    __match_args__ = ('found',)  #377 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #377 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #377 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #377 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #377 (line in Coconut source)
    def __eq__(self, other):  #377 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #377 (line in Coconut source)
    def __hash__(self):  #377 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #377 (line in Coconut source)
    if not TYPE_CHECKING:  #377 (line in Coconut source)
        found: Maybe[T.Any]  #377 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #377 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #377 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #377 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #377 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #377 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (found,) = _coconut.data_field_getters(1)  #377 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #377 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('found',))  #377 (line in Coconut source)


@_coconut_tco  #380 (line in Coconut source)
def _cached_entity(auth_id: T.Any) -> HandlerFor[T.Any, Maybe[T.Any]]:  #380 (line in Coconut source)
    """What an ID is for, which is only looked up once for a request."""  #381 (line in Coconut source)
    return _coconut_tail_call_of(cached(  #382 (line in Coconut source)
        _Cached,  #383 (line in Coconut source)
        _by_site(_coconut.operator.methodcaller("__getAuthEntity__", auth_id)).__fmap__(_Cached)  #384 (line in Coconut source)
        ).__fmap__)(((lambda _coconut_obj: _coconut_obj.found) if TYPE_CHECKING else _coconut.operator.attrgetter("found")))  #385 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_cached_entity)  #380 (line in Coconut source)


@do  #388 (line in Coconut source)
@_coconut_lazy_annotated  #389 (line in Coconut source)
async def _default_maybe_auth_id() -> HandlerFor[T.Any, Maybe[T.Any]]:  #389 (line in Coconut source)
    site = await getYesod  #390 (line in Coconut source)
    found = await lookupSession(credsKey)  #391 (line in Coconut source)
    auth_id = (bind)(found, _coconut_partial(fromPathPiece, site.__authId__))  #392 (line in Coconut source)
    if (isinstance)(auth_id, Nothing) or not (defines)(site, "__getAuthEntity__"):  #393 (line in Coconut source)
        return pure(auth_id)  #394 (line in Coconut source)
    entity = await _cached_entity(auth_id.x)  #395 (line in Coconut source)
    return pure(nothing if (isinstance)(entity, Nothing) else auth_id)  #396 (line in Coconut source)


#: defaultMaybeAuthId :: YesodAuthPersist master => m (Maybe (AuthId master))
#: -- by the session, and, for a YesodAuthPersist, only if there's something
#: --  for the ID that's in it

defaultMaybeAuthId = _default_maybe_auth_id()  #402 (line in Coconut source)


@do  #405 (line in Coconut source)
@_coconut_lazy_annotated  #406 (line in Coconut source)
async def _maybe_auth_pair() -> HandlerFor[T.Any, Maybe[(_coconut.typing.Tuple[T.Any, T.Any])]]:  #406 (line in Coconut source)
    found = await maybeAuthId  #407 (line in Coconut source)
    if (isinstance)(found, Nothing):  #408 (line in Coconut source)
        return pure(nothing)  #409 (line in Coconut source)
    entity = await _cached_entity(found.x)  #410 (line in Coconut source)
    return pure(entity.__fmap__(_coconut_partial((_coconut_comma_op), found.x)))  #411 (line in Coconut source)


#: maybeAuthPair :: YesodAuthPersist master => m (Maybe (AuthId master, AuthEntity master))

maybeAuthPair = _maybe_auth_pair()  #415 (line in Coconut source)

#: maybeAuth :: YesodAuthPersist master => m (Maybe (Entity val))
#: -- for IDs that are Keys
maybeAuth: HandlerFor[T.Any, Maybe[Entity[T.Any]]] = maybeAuthPair.__fmap__(  #419 (line in Coconut source)
    lambda found: found.__fmap__(lambda pair: Entity(*pair)))  #420 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #419 (line in Coconut source)


@do  #424 (line in Coconut source)
@_coconut_lazy_annotated  #425 (line in Coconut source)
async def _handle_auth_lack() -> HandlerFor[T.Any, T.Any]:  #425 (line in Coconut source)
    """Asks someone to log in, or a program that wants JSON to send something else."""  #426 (line in Coconut source)
    if await acceptsJson:  #427 (line in Coconut source)
        return notAuthenticated  #428 (line in Coconut source)
    site = await getYesod  #429 (line in Coconut source)
    await when(site.__redirectToCurrent__(), setUltDestCurrent)  #430 (line in Coconut source)
    _coconut_case_match_to_0 = site.__authRoute__()  #431 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #432 (line in Coconut source)
    if TYPE_CHECKING:  #432 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #432 (line in Coconut source)
        _coconut_match_set_name_route = _coconut.unmatched  #432 (line in Coconut source)
        route = _coconut.unmatched  #432 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #432 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #432 (line in Coconut source)
        if _coconut_match_temp_0 is not None:  #432 (line in Coconut source)
            _coconut_match_set_name_route = _coconut_match_temp_0[0]  #432 (line in Coconut source)
            _coconut_case_match_check_0 = True  #432 (line in Coconut source)
    if _coconut_case_match_check_0:  #432 (line in Coconut source)
        route = _coconut_match_set_name_route  #432 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #432 (line in Coconut source)
        return redirect(route)  #432 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #433 (line in Coconut source)
        if TYPE_CHECKING:  #433 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #433 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #433 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_match_fields(_coconut_case_match_to_0, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #433 (line in Coconut source)
            if _coconut_match_temp_1 is not None:  #433 (line in Coconut source)
                _coconut_case_match_check_0 = True  #433 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #433 (line in Coconut source)
            return permissionDenied("Please configure authRoute")  #433 (line in Coconut source)


    if _coconut_case_match_check_0 is False:  #431 (line in Coconut source)
        if TYPE_CHECKING:  #431 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #431 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #431 (line in Coconut source)
                _coconut.match_already_handled()  #431 (line in Coconut source)
            else:  #431 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_0)  #431 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #431 (line in Coconut source)

    raise _coconut_MatchError('return match site.__authRoute__():', _coconut_case_match_to_0)  #431 (line in Coconut source)


@_coconut_tco  #436 (line in Coconut source)
def _required(found: HandlerFor[T.Any, Maybe[T.Any]]) -> T.Any:  #436 (line in Coconut source)
    return _coconut_tail_call_of((bind))(T.cast(T.Any, found), _coconut_partial(maybe, _handle_auth_lack(), pure))  #437 (line in Coconut source)


#: requireAuthId :: YesodAuth master => m (AuthId master)
#: -- who sent this request, who has to log in first if they haven't
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_required)  #436 (line in Coconut source)


requireAuthId: HandlerFor[T.Any, T.Any] = _required(maybeAuthId)  #442 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #442 (line in Coconut source)

#: requireAuthPair :: YesodAuthPersist master => m (AuthId master, AuthEntity master)
requireAuthPair: HandlerFor[T.Any, (_coconut.typing.Tuple[T.Any, T.Any])] = _required(maybeAuthPair)  #445 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #445 (line in Coconut source)

#: requireAuth :: YesodAuthPersist master => m (Entity val)
requireAuth: HandlerFor[T.Any, Entity[T.Any]] = _required(maybeAuth)  #448 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #448 (line in Coconut source)


# Answers, as pages or as JSON:


@_coconut_tco  #454 (line in Coconut source)
def _message_json(msg: str) -> Value:  #454 (line in Coconut source)
    return _coconut_tail_call_of(json_object)([("message", msg),])  #454 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_message_json)  #454 (line in Coconut source)


@_coconut_tco  #457 (line in Coconut source)
def provideJsonMessage(msg: str) -> T.Any:  #457 (line in Coconut source)
    """
    provideJsonMessage :: Monad m => Text -> Writer (Endo [ProvidedRep m]) ()
    -- for selectRep: {"message": msg}
    """  #461 (line in Coconut source)
    return _coconut_tail_call_of(provideRep)(Value, pure(_message_json(msg)))  #462 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(provideJsonMessage)  #457 (line in Coconut source)


@_coconut_tco  #465 (line in Coconut source)
def _message_status(  #465 (line in Coconut source)
    status: Status,  #466 (line in Coconut source)
    msg: str,  #467 (line in Coconut source)
    html: HandlerFor[T.Any, Html]  #468 (line in Coconut source)
    ) -> HandlerFor[T.Any, TypedContent]:  #469 (line in Coconut source)
    return _coconut_tail_call_of(selectRep)(  #470 (line in Coconut source)
        provideRep(Html, html),  #471 (line in Coconut source)
        provideRep(Value, sendResponseStatus(status, _message_json(msg))))  #472 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_message_status)  #465 (line in Coconut source)


@_coconut_tco  #476 (line in Coconut source)
def messageJson401(  #476 (line in Coconut source)
    msg: str,  #477 (line in Coconut source)
    html: HandlerFor[T.Any, Html]  #478 (line in Coconut source)
    ) -> HandlerFor[T.Any, TypedContent]:  #479 (line in Coconut source)
    """
    messageJson401 :: MonadHandler m => Text -> m Html -> m TypedContent
    -- a page, or JSON with a message and a status of 401
    """  #483 (line in Coconut source)
    return _coconut_tail_call_of(_message_status)(status401, msg, html)  #484 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(messageJson401)  #476 (line in Coconut source)


def asHtml(html: Html) -> Html:  #487 (line in Coconut source)
    """
    asHtml :: Html -> Html
    """  #490 (line in Coconut source)
    return html  #491 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(asHtml)  #487 (line in Coconut source)


@_coconut_tco  #494 (line in Coconut source)
def loginErrorMessage(dest: T.Any, msg: str) -> HandlerFor[T.Any, TypedContent]:  #494 (line in Coconut source)
    """
    loginErrorMessage :: YesodAuth (HandlerSite m) => Route (HandlerSite m) -> Text -> m TypedContent
    -- goes back to a page that shows what's wrong, or says it in JSON
    """  #498 (line in Coconut source)
    return _coconut_tail_call_of(messageJson401)(msg, _by_site(_coconut.operator.methodcaller("__onErrorHtml__", dest, msg)))  #499 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(loginErrorMessage)  #494 (line in Coconut source)


@_coconut_tco  #502 (line in Coconut source)
def _login_error_i(dest: T.Any, msg: AuthMessage) -> HandlerFor[T.Any, TypedContent]:  #502 (line in Coconut source)
    return _coconut_tail_call_of((bind))(T.cast(T.Any, getMessageRender),  #503 (line in Coconut source)
        (lambda render: loginErrorMessage(dest, render(msg))))  #504 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_login_error_i)  #502 (line in Coconut source)


@_coconut_tco  #508 (line in Coconut source)
def loginErrorMessageI(dest: AuthRoute, msg: AuthMessage) -> AuthHandler[TypedContent]:  #508 (line in Coconut source)
    """
    loginErrorMessageI :: Route Auth -> AuthMessage -> AuthHandler master TypedContent
    -- loginErrorMessage, for the subsite's own handlers
    """  #512 (line in Coconut source)
    return _coconut_tail_call_of(SubHandlerFor.resolve(getRouteToParent).__bind__)(  #513 (line in Coconut source)
        lambda to_parent: inSubsite(_login_error_i(to_parent(dest), msg)))  #514 (line in Coconut source)


# Logging in and out:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(loginErrorMessageI)  #508 (line in Coconut source)


@do  #521 (line in Coconut source)
@_coconut_lazy_annotated  #522 (line in Coconut source)
async def setCredsRedirect(creds: Creds) -> HandlerFor[T.Any, TypedContent]:  #522 (line in Coconut source)
    """
    setCredsRedirect :: YesodAuth (HandlerSite m) => Creds (HandlerSite m) -> m TypedContent
    -- logs someone in, if the site's authenticate agrees, and goes on to where
    --  they were going
    """  #527 (line in Coconut source)
    site = await getYesod  #528 (line in Coconut source)
    _coconut_case_match_to_1 = await authenticate(creds)  #529 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #530 (line in Coconut source)
    if TYPE_CHECKING:  #530 (line in Coconut source)
        _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #530 (line in Coconut source)
        _coconut_match_set_name_auth_id = _coconut.unmatched  #530 (line in Coconut source)
        auth_id = _coconut.unmatched  #530 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_1, Authenticated if TYPE_CHECKING or _coconut_type(Authenticated) is _coconut_type else _coconut_checkable(Authenticated)):  #530 (line in Coconut source)
        _coconut_match_temp_2 = _coconut_match_data_fields(_coconut_case_match_to_1, Authenticated, 'Authenticated', 1)  #530 (line in Coconut source)
        if _coconut_match_temp_2 is not None:  #530 (line in Coconut source)
            _coconut_match_set_name_auth_id = _coconut_match_temp_2[0]  #530 (line in Coconut source)
            _coconut_case_match_check_1 = True  #530 (line in Coconut source)
    if _coconut_case_match_check_1:  #530 (line in Coconut source)
        auth_id = _coconut_match_set_name_auth_id  #530 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #530 (line in Coconut source)
        await setSession(credsKey, toPathPiece(auth_id))  #531 (line in Coconut source)
        await site.__onLogin__()  #532 (line in Coconut source)
        response = await selectRep(  #533 (line in Coconut source)
            provideRepType(typeHtml, redirectUltDest(site.__loginDest__())),  #534 (line in Coconut source)
            provideJsonMessage("Login Successful"))  #535 (line in Coconut source)
        return sendResponse(response)  #537 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #538 (line in Coconut source)
        if TYPE_CHECKING:  #538 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #538 (line in Coconut source)
            _coconut_match_set_name_msg = _coconut.unmatched  #538 (line in Coconut source)
            msg = _coconut.unmatched  #538 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, UserError if TYPE_CHECKING or _coconut_type(UserError) is _coconut_type else _coconut_checkable(UserError)):  #538 (line in Coconut source)
            _coconut_match_temp_3 = _coconut_match_data_fields(_coconut_case_match_to_1, UserError, 'UserError', 1)  #538 (line in Coconut source)
            if _coconut_match_temp_3 is not None:  #538 (line in Coconut source)
                _coconut_match_set_name_msg = _coconut_match_temp_3[0]  #538 (line in Coconut source)
                _coconut_case_match_check_1 = True  #538 (line in Coconut source)
        if _coconut_case_match_check_1:  #538 (line in Coconut source)
            msg = _coconut_match_set_name_msg  #538 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #538 (line in Coconut source)
            return _cannot_log_in(site, status401, msg)  #539 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #540 (line in Coconut source)
        if TYPE_CHECKING:  #540 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #540 (line in Coconut source)
            _coconut_match_set_name_reason = _coconut.unmatched  #540 (line in Coconut source)
            reason = _coconut.unmatched  #540 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, ServerError if TYPE_CHECKING or _coconut_type(ServerError) is _coconut_type else _coconut_checkable(ServerError)):  #540 (line in Coconut source)
            _coconut_match_temp_4 = _coconut_match_data_fields(_coconut_case_match_to_1, ServerError, 'ServerError', 1)  #540 (line in Coconut source)
            if _coconut_match_temp_4 is not None:  #540 (line in Coconut source)
                _coconut_match_set_name_reason = _coconut_match_temp_4[0]  #540 (line in Coconut source)
                _coconut_case_match_check_1 = True  #540 (line in Coconut source)
        if _coconut_case_match_check_1:  #540 (line in Coconut source)
            reason = _coconut_match_set_name_reason  #540 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #540 (line in Coconut source)
            await logError(reason)  #541 (line in Coconut source)
            return _cannot_log_in(site, status500, Msg.AuthError())  #542 (line in Coconut source)


    if _coconut_case_match_check_1 is False:  #529 (line in Coconut source)
        if TYPE_CHECKING:  #529 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #529 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, Authenticated) or _coconut.isinstance(_coconut_case_match_to_1, UserError) or _coconut.isinstance(_coconut_case_match_to_1, ServerError):  #529 (line in Coconut source)
                _coconut.match_already_handled()  #529 (line in Coconut source)
            else:  #529 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_1)  #529 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_1)  #529 (line in Coconut source)


@_coconut_tco  #545 (line in Coconut source)
def _cannot_log_in(  #545 (line in Coconut source)
    site: T.Any,  #546 (line in Coconut source)
    status: Status,  #547 (line in Coconut source)
    msg: AuthMessage  #548 (line in Coconut source)
    ) -> HandlerFor[T.Any, TypedContent]:  #549 (line in Coconut source)
    _coconut_case_match_to_2 = site.__authRoute__()  #550 (line in Coconut source)
    _coconut_case_match_check_2 = False  # type: _coconut.bool  #551 (line in Coconut source)
    if TYPE_CHECKING:  #551 (line in Coconut source)
        _coconut_case_match_to_2_orig = _coconut_case_match_to_2  #551 (line in Coconut source)
        _coconut_match_set_name_route = _coconut.unmatched  #551 (line in Coconut source)
        route = _coconut.unmatched  #551 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_2, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #551 (line in Coconut source)
        _coconut_match_temp_5 = _coconut_match_fields(_coconut_case_match_to_2, Just, 'Just', 1)  # type: _coconut_matched_fields  #551 (line in Coconut source)
        if _coconut_match_temp_5 is not None:  #551 (line in Coconut source)
            _coconut_match_set_name_route = _coconut_match_temp_5[0]  #551 (line in Coconut source)
            _coconut_case_match_check_2 = True  #551 (line in Coconut source)
    if _coconut_case_match_check_2:  #551 (line in Coconut source)
        route = _coconut_match_set_name_route  #551 (line in Coconut source)
    if _coconut_case_match_check_2 is True:  #551 (line in Coconut source)
        return _coconut_tail_call_of(_login_error_i)(route, msg)  #551 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #552 (line in Coconut source)
        if TYPE_CHECKING:  #552 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #552 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #552 (line in Coconut source)
            _coconut_match_temp_6 = _coconut_match_fields(_coconut_case_match_to_2, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #552 (line in Coconut source)
            if _coconut_match_temp_6 is not None:  #552 (line in Coconut source)
                _coconut_case_match_check_2 = True  #552 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #552 (line in Coconut source)
            return _coconut_tail_call_of((bind))(T.cast(T.Any, languages),  #552 (line in Coconut source)
                (lambda langs: _message_status(  #553 (line in Coconut source)
                    status,  #554 (line in Coconut source)
                    site.__renderAuthMessage__(langs, msg),  #555 (line in Coconut source)
                    authLayout(whamlet("<h1>_{msg}", msg=msg)))))  #556 (line in Coconut source)


    if _coconut_case_match_check_2 is False:  #550 (line in Coconut source)
        if TYPE_CHECKING:  #550 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #550 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_2, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(_coconut_case_match_to_2, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #550 (line in Coconut source)
                _coconut.match_already_handled()  #550 (line in Coconut source)
            else:  #550 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_2)  #550 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_2)  #550 (line in Coconut source)

    raise _coconut_MatchError('match site.__authRoute__():', _coconut_case_match_to_2)  #550 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_cannot_log_in)  #545 (line in Coconut source)


@do  #561 (line in Coconut source)
@_coconut_lazy_annotated  #562 (line in Coconut source)
async def setCreds(redirects: bool, creds: Creds) -> HandlerFor[T.Any, Unit]:  #562 (line in Coconut source)
    """
    setCreds :: YesodAuth (HandlerSite m) => Bool -> Creds (HandlerSite m) -> m ()
    -- logs someone in, and may go on to another page as setCredsRedirect does
    """  #566 (line in Coconut source)
    if redirects:  #567 (line in Coconut source)
        return setCredsRedirect(creds).__fmap__(const(()))  #568 (line in Coconut source)
    _coconut_case_match_to_3 = await authenticate(creds)  #569 (line in Coconut source)
    _coconut_case_match_check_3 = False  # type: _coconut.bool  #570 (line in Coconut source)
    if TYPE_CHECKING:  #570 (line in Coconut source)
        _coconut_match_set_name_auth_id = _coconut.unmatched  #570 (line in Coconut source)
        auth_id = _coconut.unmatched  #570 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_3, Authenticated if TYPE_CHECKING or _coconut_type(Authenticated) is _coconut_type else _coconut_checkable(Authenticated)):  #570 (line in Coconut source)
        _coconut_match_temp_7 = _coconut_match_data_fields(_coconut_case_match_to_3, Authenticated, 'Authenticated', 1)  #570 (line in Coconut source)
        if _coconut_match_temp_7 is not None:  #570 (line in Coconut source)
            _coconut_match_set_name_auth_id = _coconut_match_temp_7[0]  #570 (line in Coconut source)
            _coconut_case_match_check_3 = True  #570 (line in Coconut source)
    if _coconut_case_match_check_3:  #570 (line in Coconut source)
        auth_id = _coconut_match_set_name_auth_id  #570 (line in Coconut source)
    if _coconut_case_match_check_3 is True:  #570 (line in Coconut source)
        return setSession(credsKey, toPathPiece(auth_id))  #571 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #572 (line in Coconut source)
        return pure(())  #573 (line in Coconut source)



@do  #576 (line in Coconut source)
@_coconut_lazy_annotated  #577 (line in Coconut source)
async def clearCreds(redirects: bool) -> HandlerFor[T.Any, Unit]:  #577 (line in Coconut source)
    """
    clearCreds :: YesodAuth (HandlerSite m) => Bool -> m ()
    -- logs someone out, and may go on to the site's logoutDest
    """  #581 (line in Coconut source)
    site = await getYesod  #582 (line in Coconut source)
    await site.__onLogout__()  #583 (line in Coconut source)
    await deleteSession(credsKey)  #584 (line in Coconut source)
    if await acceptsJson:  #585 (line in Coconut source)
        return sendResponse(_message_json("Logged out successfully!"))  #586 (line in Coconut source)
    return redirectUltDest(site.__logoutDest__()) if redirects else pure(())  #587 (line in Coconut source)


# The subsite's pages:



@do  #593 (line in Coconut source)
@_coconut_lazy_annotated  #594 (line in Coconut source)
async def _default_login_handler() -> AuthHandler[Html]:  #594 (line in Coconut source)
    site = await getYesod  #595 (line in Coconut source)
    to_parent = await getRouteToParent  #596 (line in Coconut source)
    return liftHandler(authLayout((bind)(setTitleI(Msg.LoginTitle()),  #597 (line in Coconut source)
        (lambda _: mapM_(_coconut.operator.methodcaller("apLogin", to_parent), site.__authPlugins__())))))  #598 (line in Coconut source)


#: defaultLoginHandler :: AuthHandler master Html
#: -- a page with what each plugin has to log in with

defaultLoginHandler = _default_login_handler()  #604 (line in Coconut source)


_STATUS = """
$newline never
<h1>Authentication Status
$maybe _ <- auth_id
    <p>Logged in.
$nothing
    <p>Not logged in.
"""  #614 (line in Coconut source)


@do  #617 (line in Coconut source)
@_coconut_lazy_annotated  #618 (line in Coconut source)
async def getCheckR() -> AuthHandler[TypedContent]:  #618 (line in Coconut source)
    auth_id = await liftHandler(maybeAuthId)  #619 (line in Coconut source)
    return liftHandler(selectRep(  #620 (line in Coconut source)
        provideRep(Html, authLayout((bind)(setTitle("Authentication Status"),  #621 (line in Coconut source)
            (lambda _: toWidget(shamlet(_STATUS, auth_id=auth_id)))))),  #622 (line in Coconut source)
        provideRep(  #624 (line in Coconut source)
            Value, pure(json_object([("logged_in", (isinstance)(auth_id, Just)),])))))  #625 (line in Coconut source)


#: -- notes where to go back to, for sites that would like that

_set_ult_dest_referer: T.Any = _by_site(  #631 (line in Coconut source)
    lambda site: when(site.__redirectToReferer__(), setUltDestReferer))  #632 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #631 (line in Coconut source)


@do  #636 (line in Coconut source)
@_coconut_lazy_annotated  #637 (line in Coconut source)
async def getLoginR() -> AuthHandler[Html]:  #637 (line in Coconut source)
    await liftHandler(_set_ult_dest_referer)  #638 (line in Coconut source)
    site = await getYesod  #639 (line in Coconut source)
    return inSubsite(site.__loginHandler__())  #640 (line in Coconut source)



@do  #643 (line in Coconut source)
@_coconut_lazy_annotated  #644 (line in Coconut source)
async def getLogoutR() -> AuthHandler[Unit]:  #644 (line in Coconut source)
    to_parent = await getRouteToParent  #645 (line in Coconut source)
    await liftHandler(_set_ult_dest_referer)  #646 (line in Coconut source)
    return liftHandler(redirectToPost(to_parent(LogoutR())))  #647 (line in Coconut source)



@_coconut_tco  #650 (line in Coconut source)
def postLogoutR() -> AuthHandler[Unit]:  #650 (line in Coconut source)
    return _coconut_tail_call_of(inSubsite)(clearCreds(True))  #650 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(postLogoutR)  #650 (line in Coconut source)


@do  #653 (line in Coconut source)
@_coconut_lazy_annotated  #654 (line in Coconut source)
async def handlePluginR(plugin: str, pieces: _coconut.typing.Sequence[str]) -> AuthHandler[TypedContent]:  #654 (line in Coconut source)
    site = await getYesod  #655 (line in Coconut source)
    req = await waiRequest  #656 (line in Coconut source)
    found = [x for x in site.__authPlugins__() if x.apName == plugin]  #657 (line in Coconut source)
    return inSubsite(  #658 (line in Coconut source)
        found[0].apDispatch(req.requestMethod.decode("latin-1"), pieces)  #659 (line in Coconut source)
        if found  #660 (line in Coconut source)
        else notFound)  #661 (line in Coconut source)



mkYesodSubDispatch(AuthRoute, globals())(Auth)  #665 (line in Coconut source)


__all__ = [  #668 (line in Coconut source)
    "Auth",  #669 (line in Coconut source)
    "AuthRoute",  #670 (line in Coconut source)
    "CheckR",  #671 (line in Coconut source)
    "LoginR",  #672 (line in Coconut source)
    "LogoutR",  #673 (line in Coconut source)
    "PluginR",  #674 (line in Coconut source)
    "AnyAuthHandler",  #675 (line in Coconut source)
    "asHtml",  #676 (line in Coconut source)
    "authenticate",  #677 (line in Coconut source)
    "Authenticated",  #678 (line in Coconut source)
    "AuthenticationResult",  #679 (line in Coconut source)
    "AuthHandler",  #680 (line in Coconut source)
    "authHttpManager",  #681 (line in Coconut source)
    "authLayout",  #682 (line in Coconut source)
    "AuthPlugin",  #683 (line in Coconut source)
    "clearCreds",  #684 (line in Coconut source)
    "Creds",  #685 (line in Coconut source)
    "credsKey",  #686 (line in Coconut source)
    "defaultLoginHandler",  #687 (line in Coconut source)
    "defaultMaybeAuthId",  #688 (line in Coconut source)
    "getAuth",  #689 (line in Coconut source)
    "getCheckR",  #690 (line in Coconut source)
    "getLoginR",  #691 (line in Coconut source)
    "getLogoutR",  #692 (line in Coconut source)
    "handlePluginR",  #693 (line in Coconut source)
    "inSubsite",  #694 (line in Coconut source)
    "loginErrorMessage",  #695 (line in Coconut source)
    "loginErrorMessageI",  #696 (line in Coconut source)
    "maybeAuth",  #697 (line in Coconut source)
    "maybeAuthId",  #698 (line in Coconut source)
    "maybeAuthPair",  #699 (line in Coconut source)
    "messageJson401",  #700 (line in Coconut source)
    "postLogoutR",  #701 (line in Coconut source)
    "provideJsonMessage",  #702 (line in Coconut source)
    "requireAuth",  #703 (line in Coconut source)
    "requireAuthId",  #704 (line in Coconut source)
    "requireAuthPair",  #705 (line in Coconut source)
    "runHttpRequest",  #706 (line in Coconut source)
    "ServerError",  #707 (line in Coconut source)
    "setCreds",  #708 (line in Coconut source)
    "setCredsRedirect",  #709 (line in Coconut source)
    "UserError",  #710 (line in Coconut source)
    "YesodAuth",  #711 (line in Coconut source)
    "YesodAuthPersist"]  #712 (line in Coconut source)
