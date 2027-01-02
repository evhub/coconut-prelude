#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x3db2328f

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../prelude-source/Yesod/Auth/Email.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Yesod.Auth.Email: a plugin for logging in with an email address and a password.
Someone who registers is sent a link, which shows that the address is theirs,
and then chooses their password. Whoever has forgotten theirs does the same.

The site is a YesodAuthEmail, which has to say where all of that is kept, and
how to send an email:

    @entity(unique=[("email",)])
    data User(email: str, password: str?, verkey: str?, verified: bool)

    data App(pool: ConnectionPool) from YesodAuthEmail, YesodAuthPersist, YesodPersist, Yesod:
        __authId__ = type Key[User]
        __authEmailId__ = type Key[User]

        def __authPlugins__(self) -> AuthPlugin[] = [authEmail]
        def __afterPasswordRoute__(self) -> AppRoute = HomeR()
        def __addUnverified__(self, email: str, key: str) -> HandlerFor[App, Key[User]] =
            runDB(insert(User(email, None, key, False)))
        def __sendVerifyEmail__(self, email: str, key: str, url: str) -> HandlerFor[App, Unit] =
            liftIO(sendMail(email, url))
        ...

These methods can be either the site's own handlers or the subsite's. The pages
can be changed too, by the methods that end in Handler__.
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



import hashlib as _hashlib  #28 (line in Coconut source)
import hmac as _hmac  #29 (line in Coconut source)
import secrets as _secrets  #30 (line in Coconut source)
if TYPE_CHECKING:  #31 (line in Coconut source)
    import typing as T  #31 (line in Coconut source)
else:  #31 (line in Coconut source)
    try:  #31 (line in Coconut source)
        T = _coconut.typing  #31 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #31 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #31 (line in Coconut source)

from prelude.base.classes import bind  #33 (line in Coconut source)
from prelude.base.classes import liftA2  #33 (line in Coconut source)
from prelude.base.classes import liftA3  #33 (line in Coconut source)
from prelude.base.classes import liftIO  #33 (line in Coconut source)
from prelude.base.classes import pure  #33 (line in Coconut source)
from prelude.base.do_notation import do  #34 (line in Coconut source)
from prelude.base.foldable import mapM  #35 (line in Coconut source)
from prelude.base.foldable import sequenceA  #35 (line in Coconut source)
from prelude.base.instances import noInstance  #36 (line in Coconut source)
from prelude.base.io import IO  #37 (line in Coconut source)
from prelude.base.show import show  #38 (line in Coconut source)
from prelude.base.types import Either  #39 (line in Coconut source)
from prelude.base.types import Just  #39 (line in Coconut source)
from prelude.base.types import Left  #39 (line in Coconut source)
from prelude.base.types import Maybe  #39 (line in Coconut source)
from prelude.base.types import Nothing  #39 (line in Coconut source)
from prelude.base.types import Right  #39 (line in Coconut source)
from prelude.base.types import Unit  #39 (line in Coconut source)
from prelude.base.types import maybe  #39 (line in Coconut source)
from prelude.base.types import nothing  #39 (line in Coconut source)
from prelude.Data.Aeson import Success  #42 (line in Coconut source)
from prelude.Data.Aeson import Value  #42 (line in Coconut source)
from prelude.Data.Aeson import field  #42 (line in Coconut source)
from prelude.Data.Aeson import fieldMaybe  #42 (line in Coconut source)
from prelude.Data.Aeson import parseMaybe  #42 (line in Coconut source)
from prelude.Data.Aeson import withObject  #42 (line in Coconut source)
from prelude.Data.Maybe import fromMaybe  #43 (line in Coconut source)
from prelude.Data.Time.Clock import UTCTime  #44 (line in Coconut source)
from prelude.Data.Time.Clock import addUTCTime  #44 (line in Coconut source)
from prelude.Data.Time.Clock import getCurrentTime  #44 (line in Coconut source)
from prelude.Text.Blaze.Html import Html  #45 (line in Coconut source)
from prelude.Text.Email.Validate import canonicalizeEmail  #46 (line in Coconut source)
from prelude.Text.Email.Validate import isValid  #46 (line in Coconut source)
from prelude.Text.Read import readMaybe  #47 (line in Coconut source)
from prelude.Web.PathPieces import fromPathPiece  #48 (line in Coconut source)
from prelude.Web.PathPieces import toPathPiece  #48 (line in Coconut source)
from prelude.Yesod.Auth import AnyAuthHandler  #49 (line in Coconut source)
from prelude.Yesod.Auth import AuthHandler  #49 (line in Coconut source)
from prelude.Yesod.Auth import AuthPlugin  #49 (line in Coconut source)
from prelude.Yesod.Auth import Creds  #49 (line in Coconut source)
from prelude.Yesod.Auth import YesodAuth  #49 (line in Coconut source)
from prelude.Yesod.Auth import authLayout  #49 (line in Coconut source)
from prelude.Yesod.Auth import inSubsite  #49 (line in Coconut source)
from prelude.Yesod.Auth import loginErrorMessage  #49 (line in Coconut source)
from prelude.Yesod.Auth import loginErrorMessageI  #49 (line in Coconut source)
from prelude.Yesod.Auth import maybeAuthId  #49 (line in Coconut source)
from prelude.Yesod.Auth import messageJson401  #49 (line in Coconut source)
from prelude.Yesod.Auth import provideJsonMessage  #49 (line in Coconut source)
from prelude.Yesod.Auth import setCreds  #49 (line in Coconut source)
from prelude.Yesod.Auth import setCredsRedirect  #49 (line in Coconut source)
from prelude.Yesod.Auth import Message as Msg  #65 (line in Coconut source)
from prelude.Yesod.Auth.Message import AuthMessage  #66 (line in Coconut source)
from prelude.Yesod.Auth.Routes import AuthRoute  #67 (line in Coconut source)
from prelude.Yesod.Auth.Routes import LoginR  #67 (line in Coconut source)
from prelude.Yesod.Auth.Routes import PluginR  #67 (line in Coconut source)
from prelude.Yesod.Auth.Util import PasswordStore  #68 (line in Coconut source)
from prelude.Yesod.Core import HandlerFor  #69 (line in Coconut source)
from prelude.Yesod.Core import SubHandlerFor  #69 (line in Coconut source)
from prelude.Yesod.Core import TypedContent  #69 (line in Coconut source)
from prelude.Yesod.Core import WidgetFor  #69 (line in Coconut source)
from prelude.Yesod.Core import liftHandler  #69 (line in Coconut source)
from prelude.Yesod.Core import whamlet  #69 (line in Coconut source)
from prelude.Yesod.Core.Handler import addMessageI  #77 (line in Coconut source)
from prelude.Yesod.Core.Handler import checkCsrfHeaderOrParam  #77 (line in Coconut source)
from prelude.Yesod.Core.Handler import defaultCsrfHeaderName  #77 (line in Coconut source)
from prelude.Yesod.Core.Handler import defaultCsrfParamName  #77 (line in Coconut source)
from prelude.Yesod.Core.Handler import deleteSession  #77 (line in Coconut source)
from prelude.Yesod.Core.Handler import getMessageRender  #77 (line in Coconut source)
from prelude.Yesod.Core.Handler import getRouteToParent  #77 (line in Coconut source)
from prelude.Yesod.Core.Handler import getUrlRender  #77 (line in Coconut source)
from prelude.Yesod.Core.Handler import getYesod  #77 (line in Coconut source)
from prelude.Yesod.Core.Handler import lookupSession  #77 (line in Coconut source)
from prelude.Yesod.Core.Handler import notFound  #77 (line in Coconut source)
from prelude.Yesod.Core.Handler import provideRep  #77 (line in Coconut source)
from prelude.Yesod.Core.Handler import redirect  #77 (line in Coconut source)
from prelude.Yesod.Core.Handler import selectRep  #77 (line in Coconut source)
from prelude.Yesod.Core.Handler import setSession  #77 (line in Coconut source)
from prelude.Yesod.Core.Json import parseCheckJsonBody  #94 (line in Coconut source)
from prelude.Yesod.Core.Widget import handlerToWidget  #95 (line in Coconut source)
from prelude.Yesod.Core.Widget import setTitleI  #95 (line in Coconut source)
from prelude.Yesod.Form import Field  #96 (line in Coconut source)
from prelude.Yesod.Form import FieldSettings  #96 (line in Coconut source)
from prelude.Yesod.Form import FormInput  #96 (line in Coconut source)
from prelude.Yesod.Form import FormResult  #96 (line in Coconut source)
from prelude.Yesod.Form import FormSuccess  #96 (line in Coconut source)
from prelude.Yesod.Form import MForm  #96 (line in Coconut source)
from prelude.Yesod.Form import emailField  #96 (line in Coconut source)
from prelude.Yesod.Form import generateFormPost  #96 (line in Coconut source)
from prelude.Yesod.Form import iopt  #96 (line in Coconut source)
from prelude.Yesod.Form import ireq  #96 (line in Coconut source)
from prelude.Yesod.Form import mreq  #96 (line in Coconut source)
from prelude.Yesod.Form import passwordField  #96 (line in Coconut source)
from prelude.Yesod.Form import runInputPostResult  #96 (line in Coconut source)
from prelude.Yesod.Form import textField  #96 (line in Coconut source)


# The plugin's pages:


#: loginR, registerR, forgotPasswordR, setpassR :: AuthRoute
loginR = PluginR("email", ["login",])  #118 (line in Coconut source)
registerR = PluginR("email", ["register",])  #119 (line in Coconut source)
forgotPasswordR = PluginR("email", ["forgot-password",])  #120 (line in Coconut source)
setpassR = PluginR("email", ["set-password",])  #121 (line in Coconut source)

#: verifyURLHasSetPassText :: Text
verifyURLHasSetPassText = "has-set-pass"  #124 (line in Coconut source)


@_coconut_tco  #127 (line in Coconut source)
def verifyR(eid: str, verkey: str, hasSetPass: bool) -> AuthRoute:  #127 (line in Coconut source)
    """
    verifyR :: Text -> Text -> Bool -> AuthRoute
    -- what's sent in an email, for someone who has already chosen a password
    --  or who hasn't
    """  #132 (line in Coconut source)
    return _coconut_tail_call_of(PluginR)("email", [  #133 (line in Coconut source)
        "verify", eid, verkey, *([verifyURLHasSetPassText,] if hasSetPass else [])])  #134 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(verifyR)  #127 (line in Coconut source)


if TYPE_CHECKING:  #138 (line in Coconut source)
    Email = _coconut.TypeAliasType("Email", 'str')  # type: _coconut.typing.TypeAlias  #138 (line in Coconut source)
else:  #138 (line in Coconut source)
    Email = _coconut_type_alias('Email', 'str', _coconut.globals())  #138 (line in Coconut source)

if TYPE_CHECKING:  #139 (line in Coconut source)
    VerKey = _coconut.TypeAliasType("VerKey", 'str')  # type: _coconut.typing.TypeAlias  #139 (line in Coconut source)
else:  #139 (line in Coconut source)
    VerKey = _coconut_type_alias('VerKey', 'str', _coconut.globals())  #139 (line in Coconut source)

if TYPE_CHECKING:  #140 (line in Coconut source)
    VerUrl = _coconut.TypeAliasType("VerUrl", 'str')  # type: _coconut.typing.TypeAlias  #140 (line in Coconut source)
else:  #140 (line in Coconut source)
    VerUrl = _coconut_type_alias('VerUrl', 'str', _coconut.globals())  #140 (line in Coconut source)

if TYPE_CHECKING:  #141 (line in Coconut source)
    SaltedPass = _coconut.TypeAliasType("SaltedPass", 'str')  # type: _coconut.typing.TypeAlias  #141 (line in Coconut source)
else:  #141 (line in Coconut source)
    SaltedPass = _coconut_type_alias('SaltedPass', 'str', _coconut.globals())  #141 (line in Coconut source)

if TYPE_CHECKING:  #142 (line in Coconut source)
    VerStatus = _coconut.TypeAliasType("VerStatus", 'bool')  # type: _coconut.typing.TypeAlias  #142 (line in Coconut source)
else:  #142 (line in Coconut source)
    VerStatus = _coconut_type_alias('VerStatus', 'bool', _coconut.globals())  #142 (line in Coconut source)


#: type Identifier = Text
#: -- what someone logs in as, if a site lets them have names as well as addresses
if TYPE_CHECKING:  #146 (line in Coconut source)
    Identifier = _coconut.TypeAliasType("Identifier", 'str')  # type: _coconut.typing.TypeAlias  #146 (line in Coconut source)
else:  #146 (line in Coconut source)
    Identifier = _coconut_type_alias('Identifier', 'str', _coconut.globals())  #146 (line in Coconut source)



_coconut_typevar_I_0 = _coconut.typing.TypeVar("_coconut_typevar_I_0", infer_variance=True)  #149 (line in Coconut source)
_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #149 (line in Coconut source)
if TYPE_CHECKING:  #149 (line in Coconut source)
    class _coconut_data_fields_EmailCreds(_coconut.typing.Tuple['_coconut_typevar_I_0', 'Maybe[_coconut_typevar_A_0]', 'VerStatus', 'Maybe[VerKey]', 'Email'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_I_0, _coconut_typevar_A_0]):  #149 (line in Coconut source)
        __match_args__ = ('emailCredsId', 'emailCredsAuthId', 'emailCredsStatus', 'emailCredsVerkey', 'emailCredsEmail')  #149 (line in Coconut source)
        def __new__(cls,  #149 (line in Coconut source)
            emailCredsId: '_coconut_typevar_I_0',  #150 (line in Coconut source)
            emailCredsAuthId: 'Maybe[_coconut_typevar_A_0]',  #151 (line in Coconut source)
            emailCredsStatus: 'VerStatus',  #152 (line in Coconut source)
            emailCredsVerkey: 'Maybe[VerKey]',  #153 (line in Coconut source)
            emailCredsEmail: 'Email'):  #154 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #149 (line in Coconut source)
        @_coconut.property  #149 (line in Coconut source)
        def emailCredsId(self) -> '_coconut_typevar_I_0':  #149 (line in Coconut source)
            raise _coconut.NotImplementedError()  #149 (line in Coconut source)
        @_coconut.property  #149 (line in Coconut source)
        def emailCredsAuthId(self) -> 'Maybe[_coconut_typevar_A_0]':  #149 (line in Coconut source)
            raise _coconut.NotImplementedError()  #149 (line in Coconut source)
        @_coconut.property  #149 (line in Coconut source)
        def emailCredsStatus(self) -> 'VerStatus':  #149 (line in Coconut source)
            raise _coconut.NotImplementedError()  #149 (line in Coconut source)
        @_coconut.property  #149 (line in Coconut source)
        def emailCredsVerkey(self) -> 'Maybe[VerKey]':  #149 (line in Coconut source)
            raise _coconut.NotImplementedError()  #149 (line in Coconut source)
        @_coconut.property  #149 (line in Coconut source)
        def emailCredsEmail(self) -> 'Email':  #149 (line in Coconut source)
            raise _coconut.NotImplementedError()  #149 (line in Coconut source)
else:  #149 (line in Coconut source)
    class _coconut_data_fields_EmailCreds(_coconut.NamedTuple("EmailCreds", [("emailCredsId", '_coconut_typevar_I_0'), ("emailCredsAuthId", 'Maybe[_coconut_typevar_A_0]'), ("emailCredsStatus", 'VerStatus'), ("emailCredsVerkey", 'Maybe[VerKey]'), ("emailCredsEmail", 'Email')]), _coconut.typing.Generic[_coconut_typevar_I_0, _coconut_typevar_A_0]):  #149 (line in Coconut source)
        __slots__ = ()  #149 (line in Coconut source)
class EmailCreds(_coconut_data_fields_EmailCreds[_coconut_typevar_I_0, _coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_I_0, _coconut_typevar_A_0]):  #149 (line in Coconut source)
    """
    data EmailCreds site = EmailCreds
        { emailCredsId :: AuthEmailId site
        , emailCredsAuthId :: Maybe (AuthId site)
        , emailCredsStatus :: VerStatus
        , emailCredsVerkey :: Maybe VerKey
        , emailCredsEmail :: Email
        }
    -- what a site knows of an address, and whether that has been verified
    """  #165 (line in Coconut source)


    # Passwords:


    __slots__ = ()  #149 (line in Coconut source)
    _coconut_is_data = True  #149 (line in Coconut source)
    __match_args__ = ('emailCredsId', 'emailCredsAuthId', 'emailCredsStatus', 'emailCredsVerkey', 'emailCredsEmail')  #149 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #149 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #149 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #149 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #149 (line in Coconut source)
    def __eq__(self, other):  #149 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #149 (line in Coconut source)
    def __hash__(self):  #149 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #149 (line in Coconut source)
    if not TYPE_CHECKING:  #149 (line in Coconut source)
        emailCredsId: _coconut_typevar_I_0  #149 (line in Coconut source)
        emailCredsAuthId: Maybe[_coconut_typevar_A_0]  #149 (line in Coconut source)
        emailCredsStatus: VerStatus  #149 (line in Coconut source)
        emailCredsVerkey: Maybe[VerKey]  #149 (line in Coconut source)
        emailCredsEmail: Email  #149 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #149 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #149 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #149 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #149 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #149 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #149 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (emailCredsId, emailCredsAuthId, emailCredsStatus, emailCredsVerkey, emailCredsEmail,) = _coconut.data_field_getters(5)  #149 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #149 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('emailCredsId', 'emailCredsAuthId', 'emailCredsStatus', 'emailCredsVerkey', 'emailCredsEmail'))  #149 (line in Coconut source)

@_coconut_tco  #171 (line in Coconut source)
def saltPass(password: str) -> IO[SaltedPass]:  #171 (line in Coconut source)
    """
    saltPass :: Text -> IO Text
    """  #174 (line in Coconut source)
    return _coconut_tail_call_of(PasswordStore.makePassword(password.encode(), 16).__fmap__)(((lambda _coconut_obj: _coconut_obj.decode()) if TYPE_CHECKING else _coconut.operator.methodcaller("decode")))  #175 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(saltPass)  #171 (line in Coconut source)


_SALT_LENGTH = 5  #178 (line in Coconut source)


def saltPass_(salt: str, password: str) -> SaltedPass:  #181 (line in Coconut source)
    """
    saltPass' :: String -> String -> String
    -- what the package did long ago, with MD5, which is only for reading
    --  passwords that are that old
    """  #186 (line in Coconut source)
    return salt + _hashlib.md5((salt + password).encode()).hexdigest()  #187 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(saltPass_)  #181 (line in Coconut source)


@_coconut_tco  #190 (line in Coconut source)
def isValidPass(password: str, salted: SaltedPass) -> bool:  #190 (line in Coconut source)
    """
    isValidPass :: Text -> SaltedPass -> Bool
    """  #193 (line in Coconut source)
    if TYPE_CHECKING:  #194 (line in Coconut source)
        return PasswordStore.verifyPassword(password.encode(), salted.encode()) or (  #194 (line in Coconut source)
            _hmac.compare_digest(  #195 (line in Coconut source)
                salted.encode(), saltPass_(salted[:_SALT_LENGTH], password).encode()))  #196 (line in Coconut source)
    else:  #194 (line in Coconut source)
        _coconut_tail_operand_0 = PasswordStore.verifyPassword(password.encode(), salted.encode())  #194 (line in Coconut source)
        if _coconut_tail_operand_0:  #195 (line in Coconut source)
            return _coconut_tail_operand_0  #195 (line in Coconut source)
        return _coconut_tail_call_of(_hmac.compare_digest)(  #195 (line in Coconut source)
                salted.encode(), saltPass_(salted[:_SALT_LENGTH], password).encode())  #196 (line in Coconut source)



#: loginLinkKey :: Text
#: -- what the session has after someone has followed a link from an email
if not TYPE_CHECKING: _coconut_lazy_annotate_def(isValidPass)  #190 (line in Coconut source)


loginLinkKey = "_AUTH_EMAIL_LOGIN_LINK"  #203 (line in Coconut source)


@_coconut_tco  #206 (line in Coconut source)
def setLoginLinkKey(auth_id: T.Any) -> HandlerFor[T.Any, Unit]:  #206 (line in Coconut source)
    """
    setLoginLinkKey :: (MonadHandler m, YesodAuthEmail (HandlerSite m)) => AuthId (HandlerSite m) -> m ()
    -- lets someone choose a new password without the old one, for half an hour
    """  #210 (line in Coconut source)
    return _coconut_tail_call_of((bind))(HandlerFor.__liftIO__(getCurrentTime),  #211 (line in Coconut source)
        (lambda now: setSession(loginLinkKey, show((toPathPiece(auth_id), now)))))  #212 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setLoginLinkKey)  #206 (line in Coconut source)


if TYPE_CHECKING:  #216 (line in Coconut source)
    _Link = _coconut.TypeAliasType("_Link", '(_coconut.typing.Tuple[str, UTCTime])')  # type: _coconut.typing.TypeAlias  #216 (line in Coconut source)
else:  #216 (line in Coconut source)
    _Link = _coconut_type_alias('_Link', '(_coconut.typing.Tuple[str, UTCTime])', _coconut.globals())  #216 (line in Coconut source)



# Sites:


class YesodAuthEmail(YesodAuth):  #222 (line in Coconut source)
    """
    class (YesodAuth site, PathPiece (AuthEmailId site)) => YesodAuthEmail site
    -- a base class for sites
    """  #226 (line in Coconut source)

    #: type AuthEmailId site
    #: -- what type of ID addresses have: any PathPiece
    __authEmailId__: T.Any = str  #230 (line in Coconut source)

    @_coconut_tco  #232 (line in Coconut source)
    def __addUnverified__(self, email: Email, key: VerKey) -> AnyAuthHandler[T.Any]:  #232 (line in Coconut source)
        """
        addUnverified :: Email -> VerKey -> AuthHandler site (AuthEmailId site)
        -- a new address, that nobody has shown to be theirs yet
        """  #236 (line in Coconut source)
        return _coconut_tail_call_of(noInstance)("YesodAuthEmail", self)  #237 (line in Coconut source)


    @_coconut_tco  #239 (line in Coconut source)
    def __addUnverifiedWithPass__(  #239 (line in Coconut source)
        self,  #240 (line in Coconut source)
        email: Email,  #241 (line in Coconut source)
        key: VerKey,  #242 (line in Coconut source)
        password: SaltedPass  #243 (line in Coconut source)
        ) -> AnyAuthHandler[T.Any]:  #244 (line in Coconut source)
        """
        addUnverifiedWithPass :: Email -> VerKey -> SaltedPass -> AuthHandler site (AuthEmailId site)
        -- for a site whose page to register on has a password too
        """  #248 (line in Coconut source)
        return _coconut_tail_call_of(self.__addUnverified__)(email, key)  #249 (line in Coconut source)


    @_coconut_tco  #251 (line in Coconut source)
    def __sendVerifyEmail__(  #251 (line in Coconut source)
        self,  #252 (line in Coconut source)
        email: Email,  #253 (line in Coconut source)
        key: VerKey,  #254 (line in Coconut source)
        url: VerUrl  #255 (line in Coconut source)
        ) -> AnyAuthHandler[Unit]:  #256 (line in Coconut source)
        """
        sendVerifyEmail :: Email -> VerKey -> VerUrl -> AuthHandler site ()
        """  #259 (line in Coconut source)
        return _coconut_tail_call_of(noInstance)("YesodAuthEmail", self)  #260 (line in Coconut source)


    @_coconut_tco  #262 (line in Coconut source)
    def __sendForgotPasswordEmail__(  #262 (line in Coconut source)
        self,  #263 (line in Coconut source)
        email: Email,  #264 (line in Coconut source)
        key: VerKey,  #265 (line in Coconut source)
        url: VerUrl  #266 (line in Coconut source)
        ) -> AnyAuthHandler[Unit]:  #267 (line in Coconut source)
        """
        sendForgotPasswordEmail :: Email -> VerKey -> VerUrl -> AuthHandler site ()
        """  #270 (line in Coconut source)
        return _coconut_tail_call_of(self.__sendVerifyEmail__)(email, key, url)  #271 (line in Coconut source)


    @_coconut_tco  #273 (line in Coconut source)
    def __getVerifyKey__(self, email_id: T.Any) -> AnyAuthHandler[Maybe[VerKey]]:  #273 (line in Coconut source)
        """
        getVerifyKey :: AuthEmailId site -> AuthHandler site (Maybe VerKey)
        """  #276 (line in Coconut source)
        return _coconut_tail_call_of(noInstance)("YesodAuthEmail", self)  #277 (line in Coconut source)


    @_coconut_tco  #279 (line in Coconut source)
    def __setVerifyKey__(self, email_id: T.Any, key: VerKey) -> AnyAuthHandler[Unit]:  #279 (line in Coconut source)
        """
        setVerifyKey :: AuthEmailId site -> VerKey -> AuthHandler site ()
        """  #282 (line in Coconut source)
        return _coconut_tail_call_of(noInstance)("YesodAuthEmail", self)  #283 (line in Coconut source)


    @_coconut_tco  #285 (line in Coconut source)
    def __hashAndSaltPassword__(self, password: str) -> AnyAuthHandler[SaltedPass]:  #285 (line in Coconut source)
        """
        hashAndSaltPassword :: Text -> AuthHandler site SaltedPass
        """  #288 (line in Coconut source)
        return _coconut_tail_call_of(liftIO)(saltPass(password))  #289 (line in Coconut source)


    @_coconut_tco  #291 (line in Coconut source)
    def __verifyPassword__(  #291 (line in Coconut source)
        self,  #292 (line in Coconut source)
        password: str,  #293 (line in Coconut source)
        salted: SaltedPass  #294 (line in Coconut source)
        ) -> AnyAuthHandler[bool]:  #295 (line in Coconut source)
        """
        verifyPassword :: Text -> SaltedPass -> AuthHandler site Bool
        """  #298 (line in Coconut source)
        return _coconut_tail_call_of(pure)(isValidPass(password, salted))  #299 (line in Coconut source)


    @_coconut_tco  #301 (line in Coconut source)
    def __verifyAccount__(self, email_id: T.Any) -> AnyAuthHandler[Maybe[T.Any]]:  #301 (line in Coconut source)
        """
        verifyAccount :: AuthEmailId site -> AuthHandler site (Maybe (AuthId site))
        -- notes that an address is someone's, and gives who that is
        """  #305 (line in Coconut source)
        return _coconut_tail_call_of(noInstance)("YesodAuthEmail", self)  #306 (line in Coconut source)


    @_coconut_tco  #308 (line in Coconut source)
    def __getPassword__(self, auth_id: T.Any) -> AnyAuthHandler[Maybe[SaltedPass]]:  #308 (line in Coconut source)
        """
        getPassword :: AuthId site -> AuthHandler site (Maybe SaltedPass)
        """  #311 (line in Coconut source)
        return _coconut_tail_call_of(noInstance)("YesodAuthEmail", self)  #312 (line in Coconut source)


    @_coconut_tco  #314 (line in Coconut source)
    def __setPassword__(  #314 (line in Coconut source)
        self,  #315 (line in Coconut source)
        auth_id: T.Any,  #316 (line in Coconut source)
        password: SaltedPass  #317 (line in Coconut source)
        ) -> AnyAuthHandler[Unit]:  #318 (line in Coconut source)
        """
        setPassword :: AuthId site -> SaltedPass -> AuthHandler site ()
        """  #321 (line in Coconut source)
        return _coconut_tail_call_of(noInstance)("YesodAuthEmail", self)  #322 (line in Coconut source)


    @_coconut_tco  #324 (line in Coconut source)
    def __getEmailCreds__(  #324 (line in Coconut source)
        self,  #325 (line in Coconut source)
        identifier: Identifier  #326 (line in Coconut source)
        ) -> AnyAuthHandler[Maybe[EmailCreds[T.Any, T.Any]]]:  #327 (line in Coconut source)
        """
        getEmailCreds :: Identifier -> AuthHandler site (Maybe (EmailCreds site))
        """  #330 (line in Coconut source)
        return _coconut_tail_call_of(noInstance)("YesodAuthEmail", self)  #331 (line in Coconut source)


    @_coconut_tco  #333 (line in Coconut source)
    def __getEmail__(self, email_id: T.Any) -> AnyAuthHandler[Maybe[Email]]:  #333 (line in Coconut source)
        """
        getEmail :: AuthEmailId site -> AuthHandler site (Maybe Email)
        """  #336 (line in Coconut source)
        return _coconut_tail_call_of(noInstance)("YesodAuthEmail", self)  #337 (line in Coconut source)


    @_coconut_tco  #339 (line in Coconut source)
    def __randomKey__(self) -> IO[VerKey]:  #339 (line in Coconut source)
        """
        randomKey :: site -> IO VerKey
        -- something that nobody can guess
        """  #343 (line in Coconut source)
        return _coconut_tail_call_of(IO)(lambda: _secrets.token_urlsafe(16))  #344 (line in Coconut source)


    @_coconut_tco  #346 (line in Coconut source)
    def __afterPasswordRoute__(self) -> T.Any:  #346 (line in Coconut source)
        """
        afterPasswordRoute :: site -> Route site
        -- where to go after choosing a password
        """  #350 (line in Coconut source)
        return _coconut_tail_call_of(noInstance)("YesodAuthEmail", self)  #351 (line in Coconut source)


    @_coconut_tco  #353 (line in Coconut source)
    def __afterPasswordRouteHandler__(self) -> AnyAuthHandler[T.Any]:  #353 (line in Coconut source)
        """
        afterPasswordRouteHandler :: AuthHandler site (Route site)
        """  #356 (line in Coconut source)
        return _coconut_tail_call_of(pure)(self.__afterPasswordRoute__())  #357 (line in Coconut source)


    @_coconut_tco  #359 (line in Coconut source)
    def __afterVerificationWithPass__(self) -> T.Any:  #359 (line in Coconut source)
        """
        afterVerificationWithPass :: site -> Route site
        """  #362 (line in Coconut source)
        return _coconut_tail_call_of(self.__afterPasswordRoute__)()  #363 (line in Coconut source)


    @_coconut_tco  #365 (line in Coconut source)
    def __needOldPassword__(self, auth_id: T.Any) -> AnyAuthHandler[bool]:  #365 (line in Coconut source)
        """
        needOldPassword :: AuthId site -> AuthHandler site Bool
        -- whether someone has to know their password to change it: unless they
        --  have just followed a link from an email
        """  #370 (line in Coconut source)
        return _coconut_tail_call_of(_need_old_password)(auth_id)  #371 (line in Coconut source)


    @_coconut_tco  #373 (line in Coconut source)
    def __checkPasswordSecurity__(  #373 (line in Coconut source)
        self,  #374 (line in Coconut source)
        auth_id: T.Any,  #375 (line in Coconut source)
        password: str  #376 (line in Coconut source)
        ) -> AnyAuthHandler[Either[str, Unit]]:  #377 (line in Coconut source)
        """
        checkPasswordSecurity :: AuthId site -> Text -> AuthHandler site (Either Text ())
        -- what's wrong with a new password, if anything is
        """  #381 (line in Coconut source)
        return _coconut_tail_call_of(pure)(  #382 (line in Coconut source)
            Right(())  #383 (line in Coconut source)
            if len(password) >= 3  #384 (line in Coconut source)
            else Left("Password must be at least three characters"))  #385 (line in Coconut source)


    @_coconut_tco  #388 (line in Coconut source)
    def __confirmationEmailSentResponse__(  #388 (line in Coconut source)
        self,  #389 (line in Coconut source)
        identifier: str  #390 (line in Coconut source)
        ) -> AnyAuthHandler[TypedContent]:  #391 (line in Coconut source)
        """
        confirmationEmailSentResponse :: Text -> AuthHandler site TypedContent
        """  #394 (line in Coconut source)
        return _coconut_tail_call_of(_email_sent)(Msg.ConfirmationEmailSent(identifier))  #395 (line in Coconut source)


    def __emailPreviouslyRegisteredResponse__(  #397 (line in Coconut source)
        self,  #398 (line in Coconut source)
        identifier: str  #399 (line in Coconut source)
        ) -> Maybe[AnyAuthHandler[TypedContent]]:  #400 (line in Coconut source)
        """
        emailPreviouslyRegisteredResponse :: MonadAuthHandler site m => Text -> Maybe (m TypedContent)
        -- what to say to someone who registers again, rather than sending them
        --  another email. (That lets anyone find out who's registered.)
        """  #405 (line in Coconut source)
        return nothing  #406 (line in Coconut source)


    @_coconut_tco  #408 (line in Coconut source)
    def __normalizeEmailAddress__(self, email: str) -> str:  #408 (line in Coconut source)
        """
        normalizeEmailAddress :: site -> Text -> Text
        """  #411 (line in Coconut source)
        return _coconut_tail_call_of(email.lower)()  #412 (line in Coconut source)


    @_coconut_tco  #414 (line in Coconut source)
    def __emailLoginHandler__(  #414 (line in Coconut source)
        self,  #415 (line in Coconut source)
        to_parent: _coconut.typing.Callable[[AuthRoute], T.Any]  #416 (line in Coconut source)
        ) -> WidgetFor[T.Any, Unit]:  #417 (line in Coconut source)
        """
        emailLoginHandler :: (Route Auth -> Route site) -> WidgetFor site ()
        """  #420 (line in Coconut source)
        return _coconut_tail_call_of(defaultEmailLoginHandler)(to_parent)  #421 (line in Coconut source)


    def __registerHandler__(self) -> AnyAuthHandler[Html]:  #423 (line in Coconut source)
        """
        registerHandler :: AuthHandler site Html
        """  #426 (line in Coconut source)
        return defaultRegisterHandler  #427 (line in Coconut source)


    def __forgotPasswordHandler__(self) -> AnyAuthHandler[Html]:  #429 (line in Coconut source)
        """
        forgotPasswordHandler :: AuthHandler site Html
        """  #432 (line in Coconut source)
        return defaultForgotPasswordHandler  #433 (line in Coconut source)


    @_coconut_tco  #435 (line in Coconut source)
    def __setPasswordHandler__(self, needOld: bool) -> AnyAuthHandler[TypedContent]:  #435 (line in Coconut source)
        """
        setPasswordHandler :: Bool -> AuthHandler site TypedContent
        -- given whether it has to ask for the old password
        """  #439 (line in Coconut source)
        return _coconut_tail_call_of(defaultSetPasswordHandler)(needOld)  #440 (line in Coconut source)


    @_coconut_tco  #442 (line in Coconut source)
    def __registerHelper__(self, dest: AuthRoute) -> AnyAuthHandler[TypedContent]:  #442 (line in Coconut source)
        """
        registerHelper :: Route Auth -> AuthHandler site TypedContent
        -- what registers someone, or goes back to dest to say what's wrong
        """  #446 (line in Coconut source)
        return _coconut_tail_call_of(defaultRegisterHelper)(False, False, dest)  #447 (line in Coconut source)


    @_coconut_tco  #449 (line in Coconut source)
    def __passwordResetHelper__(  #449 (line in Coconut source)
        self,  #450 (line in Coconut source)
        dest: AuthRoute  #451 (line in Coconut source)
        ) -> AnyAuthHandler[TypedContent]:  #452 (line in Coconut source)
        """
        passwordResetHelper :: Route Auth -> AuthHandler site TypedContent
        """  #455 (line in Coconut source)
        return _coconut_tail_call_of(defaultRegisterHelper)(True, True, dest)  #456 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #456 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #456 (line in Coconut source)

_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #459 (line in Coconut source)

@_coconut_tco  #460 (line in Coconut source)
def _ask(func: _coconut.typing.Callable[[T.Any], AnyAuthHandler[_coconut_typevar_A_1]]) -> AuthHandler[_coconut_typevar_A_1]:  #459 (line in Coconut source)
    """What the site answers by one of its methods."""  #460 (line in Coconut source)
    return _coconut_tail_call_of(inSubsite(getYesod).__bind__)(lambda site: inSubsite(func(site)))  #461 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_ask)  #459 (line in Coconut source)


@do  #464 (line in Coconut source)
@_coconut_lazy_annotated  #465 (line in Coconut source)
async def _need_old_password(auth_id: T.Any) -> HandlerFor[T.Any, bool]:  #465 (line in Coconut source)
    found = await lookupSession(loginLinkKey)  #466 (line in Coconut source)
    now = await liftIO(getCurrentTime)  #467 (line in Coconut source)
    if TYPE_CHECKING:  #468 (line in Coconut source)
        _coconut_lambda_0 = (  #471 (line in Coconut source)
            lambda _coconut_lambda_arg_0: ([((  #470 (line in Coconut source)
                whose != toPathPiece(auth_id) or addUTCTime(60 * 30, when) <= now)) for  #471 (line in Coconut source)
            [whose, when] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #470 (line in Coconut source)
    else:  #468 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #468 (line in Coconut source)
        def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #468 (line in Coconut source)
            if TYPE_CHECKING:  #468 (line in Coconut source)
                _coconut_match_set_name_whose = _coconut.unmatched  #468 (line in Coconut source)
                _coconut_match_set_name_when = _coconut.unmatched  #468 (line in Coconut source)
                whose = _coconut.unmatched  #468 (line in Coconut source)
                when = _coconut.unmatched  #468 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #471 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #468 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #468 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((whose, when))', _coconut_match_args, _coconut_match_kwargs)  #468 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_match_args[0]  #468 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_0) == 2)):  #468 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((whose, when))', _coconut_match_args, _coconut_match_kwargs)  #468 (line in Coconut source)
            _coconut_match_set_name_whose = _coconut_match_temp_0[0]  #468 (line in Coconut source)
            _coconut_match_set_name_when = _coconut_match_temp_0[1]  #468 (line in Coconut source)
            if _coconut_match_kwargs:  #468 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((whose, when))', _coconut_match_args, _coconut_match_kwargs)  #468 (line in Coconut source)
            whose = _coconut_match_set_name_whose  #468 (line in Coconut source)
            when = _coconut_match_set_name_when  #468 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #468 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((whose, when))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #468 (line in Coconut source)
            return (whose != toPathPiece(auth_id) or addUTCTime(60 * 30, when) <= now)  #471 (line in Coconut source)

    return pure(maybe(  #468 (line in Coconut source)
        True,  #469 (line in Coconut source)
        (((lambda _coconut_lambda_arg_0: ([((  #470 (line in Coconut source)
            whose != toPathPiece(auth_id) or addUTCTime(60 * 30, when) <= now)) for  #471 (line in Coconut source)
        [whose, when] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0)),  #470 (line in Coconut source)
        (bind)(found, (lambda s: readMaybe(s, _Link)))))  #473 (line in Coconut source)


# Forms, whose fields each page puts in a template of its own:



@_coconut_tco  #480 (line in Coconut source)
def _settings(  #480 (line in Coconut source)
    label: AuthMessage,  #481 (line in Coconut source)
    name: str,  #482 (line in Coconut source)
    id_: str,  #483 (line in Coconut source)
    *attrs: (_coconut.typing.Tuple[str, str])  #484 (line in Coconut source)
    ) -> FieldSettings:  #485 (line in Coconut source)
    return _coconut_tail_call_of(FieldSettings)(label, fsId=Just(id_), fsName=Just(name), fsAttrs=attrs)  #486 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_settings)  #480 (line in Coconut source)


if TYPE_CHECKING:  #489 (line in Coconut source)
    _Fields = _coconut.TypeAliasType("_Fields", '_coconut.typing.Sequence[(_coconut.typing.Tuple[Field[T.Any, str], FieldSettings])]')  # type: _coconut.typing.TypeAlias  #489 (line in Coconut source)
else:  #489 (line in Coconut source)
    _Fields = _coconut_type_alias('_Fields', '_coconut.typing.Sequence[(_coconut.typing.Tuple[Field[T.Any, str], FieldSettings])]', _coconut.globals())  #489 (line in Coconut source)



@do  #492 (line in Coconut source)
@_coconut_lazy_annotated  #493 (line in Coconut source)
async def _with_fields(  #493 (line in Coconut source)
    template: str,  #494 (line in Coconut source)
    scope: T.Mapping[str, T.Any],  #495 (line in Coconut source)
    fields: _Fields,  #496 (line in Coconut source)
    extra: Html  #497 (line in Coconut source)
    ) -> MForm[T.Any, (_coconut.typing.Tuple[FormResult[_coconut.typing.Sequence[str]], WidgetFor[T.Any, Unit]])]:  #498 (line in Coconut source)
    if TYPE_CHECKING:  #499 (line in Coconut source)
        _coconut_lambda_1 = (lambda _coconut_lambda_arg_0: ([(mreq(kind, settings)) for [kind, settings] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #499 (line in Coconut source)
    else:  #499 (line in Coconut source)
        @_coconut_tco  #499 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #499 (line in Coconut source)
        def _coconut_lambda_1(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #499 (line in Coconut source)
            if TYPE_CHECKING:  #499 (line in Coconut source)
                _coconut_match_set_name_kind = _coconut.unmatched  #499 (line in Coconut source)
                _coconut_match_set_name_settings = _coconut.unmatched  #499 (line in Coconut source)
                kind = _coconut.unmatched  #499 (line in Coconut source)
                settings = _coconut.unmatched  #499 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #499 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #499 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #499 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((kind, settings))', _coconut_match_args, _coconut_match_kwargs)  #499 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_match_args[0]  #499 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list) or _coconut.isinstance(_coconut_match_temp_1, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_1, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_1) == 2)):  #499 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((kind, settings))', _coconut_match_args, _coconut_match_kwargs)  #499 (line in Coconut source)
            _coconut_match_set_name_kind = _coconut_match_temp_1[0]  #499 (line in Coconut source)
            _coconut_match_set_name_settings = _coconut_match_temp_1[1]  #499 (line in Coconut source)
            if _coconut_match_kwargs:  #499 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((kind, settings))', _coconut_match_args, _coconut_match_kwargs)  #499 (line in Coconut source)
            kind = _coconut_match_set_name_kind  #499 (line in Coconut source)
            settings = _coconut_match_set_name_settings  #499 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_1, _coconut.str_like_types)):  #499 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((kind, settings))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #499 (line in Coconut source)
            return _coconut_tail_call_of(mreq)(kind, settings)  #499 (line in Coconut source)

    made = await mapM((((lambda _coconut_lambda_arg_0: ([(mreq(kind, settings)) for [kind, settings] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_1)), fields)  #499 (line in Coconut source)
    return pure((  #500 (line in Coconut source)
        sequenceA([result for result, _ in made]),  #501 (line in Coconut source)
        whamlet(  #502 (line in Coconut source)
            template,  #503 (line in Coconut source)
            scope,  #504 (line in Coconut source)
            extra=extra,  #505 (line in Coconut source)
            views=[view for _, view in made],  #506 (line in Coconut source)
            view=made[0][1],  #507 (line in Coconut source)
            other=made[-1][1])))  #508 (line in Coconut source)



@_coconut_tco  #513 (line in Coconut source)
def _form(  #513 (line in Coconut source)
    template: str,  #514 (line in Coconut source)
    fields: _Fields,  #515 (line in Coconut source)
    **scope: T.Any  #516 (line in Coconut source)
    ) -> HandlerFor[T.Any, (_coconut.typing.Tuple[WidgetFor[T.Any, Unit], T.Any])]:  #517 (line in Coconut source)
    return _coconut_tail_call_of(generateFormPost)(_coconut_partial(_with_fields, template, scope, fields))  #518 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_form)  #513 (line in Coconut source)


_AUTOFOCUS = ("autofocus", "")  #521 (line in Coconut source)


_LOGIN_FIELDS = """
#{extra}
<div>
    ^{view.fvInput}
<div>
    ^{other.fvInput}
"""  #530 (line in Coconut source)

_LOGIN = """
<form method="post" action="@{to_parent(loginR)}" enctype=#{enctype}>
    <div id="emailLoginForm">
        ^{widget}
        <div>
            <button type=submit .btn .btn-success>
                _{Msg.LoginViaEmail}
            &nbsp;
            <a href="@{to_parent(registerR)}" .btn .btn-default>
                _{Msg.RegisterLong}
"""  #542 (line in Coconut source)


@do  #545 (line in Coconut source)
@_coconut_lazy_annotated  #546 (line in Coconut source)
async def defaultEmailLoginHandler(  #546 (line in Coconut source)
    to_parent: _coconut.typing.Callable[[AuthRoute], T.Any]  #547 (line in Coconut source)
    ) -> WidgetFor[T.Any, Unit]:  #548 (line in Coconut source)
    """
    defaultEmailLoginHandler :: YesodAuthEmail master => (Route Auth -> Route master) -> WidgetFor master ()
    """  #551 (line in Coconut source)
    render = await handlerToWidget(getMessageRender)  #552 (line in Coconut source)
    widget, enctype = await handlerToWidget(_form(_LOGIN_FIELDS, [(  #553 (line in Coconut source)
            emailField,  #555 (line in Coconut source)
            _settings(  #556 (line in Coconut source)
                Msg.Email(), "email", "email",  #557 (line in Coconut source)
                _AUTOFOCUS, ("placeholder", render(Msg.Email())))), (  #558 (line in Coconut source)
            passwordField,  #562 (line in Coconut source)
            _settings(  #563 (line in Coconut source)
                Msg.Password(), "password", "password",  #564 (line in Coconut source)
                ("placeholder", render(Msg.Password()))))]))  #565 (line in Coconut source)
    return whamlet(  #569 (line in Coconut source)
        _LOGIN,  #570 (line in Coconut source)
        widget=widget,  #571 (line in Coconut source)
        enctype=enctype,  #572 (line in Coconut source)
        to_parent=to_parent,  #573 (line in Coconut source)
        loginR=loginR,  #574 (line in Coconut source)
        registerR=registerR,  #575 (line in Coconut source)
        Msg=Msg)  #576 (line in Coconut source)



_ONE_FIELD = """
#{extra}
^{view.fvLabel}
^{view.fvInput}
"""  #584 (line in Coconut source)


@do  #587 (line in Coconut source)
@_coconut_lazy_annotated  #588 (line in Coconut source)
async def _one_field_page(  #588 (line in Coconut source)
    title: AuthMessage,  #589 (line in Coconut source)
    settings: FieldSettings,  #590 (line in Coconut source)
    template: str,  #591 (line in Coconut source)
    dest: AuthRoute  #592 (line in Coconut source)
    ) -> AuthHandler[Html]:  #593 (line in Coconut source)
    """A page with a form that only asks for an address."""  #594 (line in Coconut source)
    widget, enctype = await liftHandler(_form(_ONE_FIELD, [(emailField, settings),]))  #595 (line in Coconut source)
    to_parent = await getRouteToParent  #596 (line in Coconut source)
    return liftHandler(authLayout((bind)(setTitleI(title), (lambda _: whamlet(  #597 (line in Coconut source)
        template, widget=widget, enctype=enctype, action=to_parent(dest), Msg=Msg)))))  #598 (line in Coconut source)


#: defaultRegisterHandler :: YesodAuthEmail master => AuthHandler master Html

defaultRegisterHandler: AuthHandler[Html] = _one_field_page(  #603 (line in Coconut source)
    Msg.RegisterLong(),  #604 (line in Coconut source)
    _settings(Msg.Email(), "email", "email", _AUTOFOCUS),  #605 (line in Coconut source)
    """
<p>_{Msg.EnterEmail}
<form method="post" action="@{action}" enctype=#{enctype}>
    <div id="registerForm">
        ^{widget}
    <button .btn>_{Msg.Register}
""",  #612 (line in Coconut source)
    registerR)  #613 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #603 (line in Coconut source)

#: defaultForgotPasswordHandler :: YesodAuthEmail master => AuthHandler master Html
defaultForgotPasswordHandler: AuthHandler[Html] = _one_field_page(  #617 (line in Coconut source)
    Msg.PasswordResetTitle(),  #618 (line in Coconut source)
    _settings(Msg.ProvideIdentifier(), "email", "forgotPassword", _AUTOFOCUS),  #619 (line in Coconut source)
    """
<p>_{Msg.PasswordResetPrompt}
<form method=post action=@{action} enctype=#{enctype}>
    <div id="forgotPasswordForm">
        ^{widget}
        <button .btn>_{Msg.SendPasswordResetEmail}
""",  #626 (line in Coconut source)
    forgotPasswordR)  #627 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #617 (line in Coconut source)


_PASSWORD_FIELDS = """
#{extra}
<table>
    $forall view <- views
        <tr>
            <th>
                ^{view.fvLabel}
            <td>
                ^{view.fvInput}
    <tr>
        <td colspan="2">
            <input type=submit value=_{Msg.SetPassTitle}>
"""  #643 (line in Coconut source)

_SET_PASSWORD = """
<h3>_{Msg.SetPass}
<form method="post" action="@{action}" enctype=#{enctype}>
    ^{widget}
"""  #649 (line in Coconut source)


@do  #652 (line in Coconut source)
@_coconut_lazy_annotated  #653 (line in Coconut source)
async def defaultSetPasswordHandler(needOld: bool) -> AuthHandler[TypedContent]:  #653 (line in Coconut source)
    """
    defaultSetPasswordHandler :: YesodAuthEmail master => Bool -> AuthHandler master TypedContent
    """  #656 (line in Coconut source)
    render = await getMessageRender  #657 (line in Coconut source)
    to_parent = await getRouteToParent  #658 (line in Coconut source)
    fields = [*(  #659 (line in Coconut source)
            [_settings(Msg.CurrentPassword(), "current", "currentPassword"),]  #661 (line in Coconut source)
            if needOld  #662 (line in Coconut source)
            else []),  #663 (line in Coconut source)
        _settings(Msg.NewPass(), "new", "newPassword"),  #665 (line in Coconut source)
        _settings(Msg.ConfirmPass(), "confirm", "confirmPassword")]  #666 (line in Coconut source)
    @_coconut_tco  #668 (line in Coconut source)
    @_coconut_match_params('1 _coconut_match_arg_0')  #668 (line in Coconut source)
    def _coconut_lambda_2(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #668 (line in Coconut source)
        if TYPE_CHECKING:  #668 (line in Coconut source)
            _coconut_match_set_name_widget = _coconut.unmatched  #668 (line in Coconut source)
            _coconut_match_set_name_enctype = _coconut.unmatched  #668 (line in Coconut source)
            widget = _coconut.unmatched  #668 (line in Coconut source)
            enctype = _coconut.unmatched  #668 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #675 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #668 (line in Coconut source)
        if not (_coconut_match_args_len == 1):  #668 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((widget, enctype))', _coconut_match_args, _coconut_match_kwargs)  #668 (line in Coconut source)
        _coconut_match_temp_2 = _coconut_match_args[0]  #668 (line in Coconut source)
        if not (((_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list) or _coconut.isinstance(_coconut_match_temp_2, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_2, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_2) == 2)):  #668 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((widget, enctype))', _coconut_match_args, _coconut_match_kwargs)  #668 (line in Coconut source)
        _coconut_match_set_name_widget = _coconut_match_temp_2[0]  #668 (line in Coconut source)
        _coconut_match_set_name_enctype = _coconut_match_temp_2[1]  #668 (line in Coconut source)
        if _coconut_match_kwargs:  #668 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((widget, enctype))', _coconut_match_args, _coconut_match_kwargs)  #668 (line in Coconut source)
        widget = _coconut_match_set_name_widget  #668 (line in Coconut source)
        enctype = _coconut_match_set_name_enctype  #668 (line in Coconut source)
        if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_2, _coconut.str_like_types)):  #668 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((widget, enctype))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #668 (line in Coconut source)
        return _coconut_tail_call_of(authLayout)((bind)(  #675 (line in Coconut source)
            setTitleI(Msg.SetPassTitle()), (lambda _: whamlet(  #676 (line in Coconut source)
                _SET_PASSWORD,  #677 (line in Coconut source)
                widget=widget,  #678 (line in Coconut source)
                enctype=enctype,  #679 (line in Coconut source)
                action=to_parent(setpassR),  #680 (line in Coconut source)
                Msg=Msg))))  #681 (line in Coconut source)

    page = (bind)(T.cast(T.Any, _form(  #668 (line in Coconut source)
        _PASSWORD_FIELDS, [  #669 (line in Coconut source)
            (passwordField, settings._replace(fsAttrs=[_AUTOFOCUS,] if i == 0 else []))  #671 (line in Coconut source)
            for i, settings in enumerate(fields)],  #672 (line in Coconut source)
        Msg=Msg)), (_coconut_lambda_2))  #674 (line in Coconut source)
    return liftHandler(selectRep(  #684 (line in Coconut source)
        provideJsonMessage(render(Msg.SetPass())), provideRep(Html, page)))  #685 (line in Coconut source)



@do  #689 (line in Coconut source)
@_coconut_lazy_annotated  #690 (line in Coconut source)
async def _email_sent(msg: AuthMessage) -> HandlerFor[T.Any, TypedContent]:  #690 (line in Coconut source)
    render = await getMessageRender  #691 (line in Coconut source)
    return selectRep(  #692 (line in Coconut source)
        provideJsonMessage(render(msg)),  #693 (line in Coconut source)
        provideRep(Html, authLayout(  #694 (line in Coconut source)
            (bind)(setTitleI(Msg.ConfirmationEmailSentTitle()),  #695 (line in Coconut source)
                (lambda _: whamlet("<p>_{msg}", msg=msg))))))  #696 (line in Coconut source)


# What's sent, as a form or as JSON:



_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #706 (line in Coconut source)

@do  #705 (line in Coconut source)
@_coconut_lazy_annotated  #706 (line in Coconut source)
async def _json_body(  #706 (line in Coconut source)
    parser: _coconut.typing.Callable[[Value], Either[str, _coconut_typevar_A_2]]  #707 (line in Coconut source)
    ) -> AuthHandler[Maybe[_coconut_typevar_A_2]]:  #708 (line in Coconut source)
    given = await liftHandler(parseCheckJsonBody(Value))  #709 (line in Coconut source)
    return pure(  #710 (line in Coconut source)
        parseMaybe(parser, given.x) if (isinstance)(given, Success) else nothing)  #711 (line in Coconut source)



_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #716 (line in Coconut source)

@do  #715 (line in Coconut source)
@_coconut_lazy_annotated  #716 (line in Coconut source)
async def _form_or_json(  #716 (line in Coconut source)
    form: FormInput[T.Any, _coconut_typevar_A_3],  #717 (line in Coconut source)
    parser: _coconut.typing.Callable[[Value], Either[str, _coconut_typevar_A_3]]  #718 (line in Coconut source)
    ) -> AuthHandler[Maybe[_coconut_typevar_A_3]]:  #719 (line in Coconut source)
    _coconut_case_match_to_0 = await liftHandler(runInputPostResult(form))  #720 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #721 (line in Coconut source)
    if TYPE_CHECKING:  #721 (line in Coconut source)
        _coconut_match_set_name_x = _coconut.unmatched  #721 (line in Coconut source)
        x = _coconut.unmatched  #721 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, FormSuccess if TYPE_CHECKING or _coconut_type(FormSuccess) is _coconut_type else _coconut_checkable(FormSuccess)):  #721 (line in Coconut source)
        _coconut_match_temp_3 = _coconut_match_fields(_coconut_case_match_to_0, FormSuccess, 'FormSuccess', 1)  # type: _coconut_matched_fields  #721 (line in Coconut source)
        if _coconut_match_temp_3 is not None:  #721 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_match_temp_3[0]  #721 (line in Coconut source)
            _coconut_case_match_check_0 = True  #721 (line in Coconut source)
    if _coconut_case_match_check_0:  #721 (line in Coconut source)
        x = _coconut_match_set_name_x  #721 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #721 (line in Coconut source)
        return pure(Just(x))  #722 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #723 (line in Coconut source)
        return _json_body(parser)  #724 (line in Coconut source)



@_coconut_tco  #727 (line in Coconut source)
def _parse_register(value: Value) -> Either[str, (_coconut.typing.Tuple[str, Maybe[str]])]:  #727 (line in Coconut source)
    return _coconut_tail_call_of(withObject)(  #727 (line in Coconut source)
        "email",  #728 (line in Coconut source)
        lambda o: liftA2(  #729 (line in Coconut source)
            (_coconut_comma_op), field(o, "email", str), fieldMaybe(o, "password", str)),  #730 (line in Coconut source)
        value)  #732 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parse_register)  #727 (line in Coconut source)


@_coconut_tco  #736 (line in Coconut source)
def _parse_creds(value: Value) -> Either[str, (_coconut.typing.Tuple[str, str])]:  #736 (line in Coconut source)
    return _coconut_tail_call_of(withObject)(  #736 (line in Coconut source)
        "creds",  #737 (line in Coconut source)
        lambda o: liftA2((_coconut_comma_op), field(o, "email", str), field(o, "password", str)),  #738 (line in Coconut source)
        value)  #739 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parse_creds)  #736 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #743 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #743 (line in Coconut source)
_coconut_typevar_C_0 = _coconut.typing.TypeVar("_coconut_typevar_C_0", infer_variance=True)  #743 (line in Coconut source)

def _triple(x: _coconut_typevar_A_4, y: _coconut_typevar_B_0, z: _coconut_typevar_C_0) -> (_coconut.typing.Tuple[_coconut_typevar_A_4, _coconut_typevar_B_0, _coconut_typevar_C_0]):  #743 (line in Coconut source)
    return (x, y, z)  #743 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_triple)  #743 (line in Coconut source)


@_coconut_tco  #746 (line in Coconut source)
def _parse_password(value: Value) -> Either[str, (_coconut.typing.Tuple[str, str, Maybe[str]])]:  #746 (line in Coconut source)
    return _coconut_tail_call_of(withObject)(  #746 (line in Coconut source)
        "password",  #747 (line in Coconut source)
        lambda o: liftA3(  #748 (line in Coconut source)
            _triple,  #749 (line in Coconut source)
            field(o, "new", str),  #750 (line in Coconut source)
            field(o, "confirm", str),  #751 (line in Coconut source)
            fieldMaybe(o, "current", str)),  #752 (line in Coconut source)
        value)  #754 (line in Coconut source)


# Registering, and asking for a new password:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parse_password)  #746 (line in Coconut source)


@_coconut_tco  #761 (line in Coconut source)
def _identifier(  #761 (line in Coconut source)
    site: T.Any,  #762 (line in Coconut source)
    allow_username: bool,  #763 (line in Coconut source)
    given: Maybe[str]  #764 (line in Coconut source)
    ) -> Either[AuthMessage, str]:  #765 (line in Coconut source)
    _coconut_case_match_to_1 = (given, (bind)(given, canonicalizeEmail))  #766 (line in Coconut source)
    if not TYPE_CHECKING:  #767 (line in Coconut source)
        _coconut_match_temp_4 = _coconut_sentinel  #767 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #767 (line in Coconut source)
    if not TYPE_CHECKING:  #767 (line in Coconut source)
        _coconut_case_fact_0 = _coconut.len(_coconut_case_match_to_1) if (_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_1, "ndim", 1) != 0)) else -1  #767 (line in Coconut source)
    if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #767 (line in Coconut source)
        if TYPE_CHECKING:  #767 (line in Coconut source)
            _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #767 (line in Coconut source)
            _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_1,)))  #767 (line in Coconut source)
            _coconut_match_set_name_email = _coconut.unmatched  #767 (line in Coconut source)
            email = _coconut.unmatched  #767 (line in Coconut source)
        if ((_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_1, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_1) == 2):  #767 (line in Coconut source)
            _coconut_match_temp_5 = _coconut_case_match_to_1[1]  #767 (line in Coconut source)
            if _coconut.isinstance(_coconut_match_temp_5, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #767 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_fields(_coconut_match_temp_5, Just, 'Just', 1)  # type: _coconut_matched_fields  #767 (line in Coconut source)
                if _coconut_match_temp_6 is not None:  #767 (line in Coconut source)
                    _coconut_match_set_name_email = _coconut_match_temp_6[0]  #767 (line in Coconut source)
                    _coconut_case_match_check_1 = True  #767 (line in Coconut source)
        if _coconut_case_match_check_1:  #767 (line in Coconut source)
            email = _coconut_match_set_name_email  #767 (line in Coconut source)
        if _coconut_case_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_1, _coconut.str_like_types)):  #767 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (_, Just(email))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #767 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #767 (line in Coconut source)
        return _coconut_tail_call_of(Right)(  #767 (line in Coconut source)
            site.__normalizeEmailAddress__(email.decode("utf-8", "replace")))  #768 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #770 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #770 (line in Coconut source)
            if TYPE_CHECKING:  #770 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #770 (line in Coconut source)
                assert not _coconut.isinstance(_coconut_case_match_to_1[1], _coconut.unhandled_data_type(Just, 1)[0] or Just)  #770 (line in Coconut source)
                _coconut_case_match_to_1 = (_coconut_case_match_to_1[0], _coconut_case_match_to_1[1])  #770 (line in Coconut source)
                _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_1,)))  #770 (line in Coconut source)
                _coconut_match_set_name_name = _coconut.unmatched  #770 (line in Coconut source)
                name = _coconut.unmatched  #770 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_1, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_1) == 2):  #770 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_case_match_to_1[0]  #770 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_7, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #770 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_fields(_coconut_match_temp_7, Just, 'Just', 1)  # type: _coconut_matched_fields  #770 (line in Coconut source)
                    if _coconut_match_temp_4 is not None:  #770 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_4[0]  #770 (line in Coconut source)
                        _coconut_case_match_check_1 = True  #770 (line in Coconut source)
            if _coconut_case_match_check_1:  #770 (line in Coconut source)
                name = _coconut_match_set_name_name  #770 (line in Coconut source)
            if _coconut_case_match_check_1 and not (allow_username):  #770 (line in Coconut source)
                _coconut_case_match_check_1 = False  #770 (line in Coconut source)
                if not TYPE_CHECKING:  #770 (line in Coconut source)
                    _coconut_case_fact_0 = _coconut.len(_coconut_case_match_to_1) if (_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_1, "ndim", 1) != 0)) else -1  #770 (line in Coconut source)

            if _coconut_case_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_1, _coconut.str_like_types)):  #770 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (Just(name), _)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #770 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #770 (line in Coconut source)
            if TYPE_CHECKING:  #770 (line in Coconut source)
                assert allow_username  #770 (line in Coconut source)
            return _coconut_tail_call_of(Right)(name.strip())  #770 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #771 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #771 (line in Coconut source)
            if TYPE_CHECKING:  #771 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #771 (line in Coconut source)
                assert not _coconut.isinstance(_coconut_case_match_to_1[1], _coconut.unhandled_data_type(Just, 1)[0] or Just)  #771 (line in Coconut source)
                _coconut_case_match_to_1 = (_coconut_case_match_to_1[0], _coconut_case_match_to_1[1])  #771 (line in Coconut source)
                _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_1,)))  #771 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_1, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_1) == 2):  #771 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_case_match_to_1[0]  #771 (line in Coconut source)
                if (not TYPE_CHECKING and _coconut_match_temp_4 is _coconut_match_temp_8 or _coconut.isinstance(_coconut_match_temp_8, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just))):  #771 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_fields(_coconut_match_temp_8, Just, 'Just', 1) if TYPE_CHECKING or _coconut_match_temp_4 is not _coconut_match_temp_8 else _coconut_match_temp_8  # type: _coconut_matched_fields  #771 (line in Coconut source)
                    if _coconut_match_temp_9 is not None:  #771 (line in Coconut source)
                        _coconut_case_match_check_1 = True  #771 (line in Coconut source)
            if _coconut_case_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_1, _coconut.str_like_types)):  #771 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (Just(_), _)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #771 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #771 (line in Coconut source)
            return _coconut_tail_call_of(Left)(Msg.InvalidEmailAddress())  #771 (line in Coconut source)
    return _coconut_tail_call_of(Left)(Msg.NoIdentifierProvided())  #772 (line in Coconut source)


#: -- an address's ID, whether it's verified, its key, and itself
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_identifier)  #761 (line in Coconut source)


if TYPE_CHECKING:  #776 (line in Coconut source)
    _Registration = _coconut.TypeAliasType("_Registration", '(_coconut.typing.Tuple[T.Any, bool, VerKey, Email])')  # type: _coconut.typing.TypeAlias  #776 (line in Coconut source)
else:  #776 (line in Coconut source)
    _Registration = _coconut_type_alias('_Registration', '(_coconut.typing.Tuple[T.Any, bool, VerKey, Email])', _coconut.globals())  #776 (line in Coconut source)



@do  #779 (line in Coconut source)
@_coconut_lazy_annotated  #780 (line in Coconut source)
async def _registration(  #780 (line in Coconut source)
    allow_username: bool,  #781 (line in Coconut source)
    identifier: str,  #782 (line in Coconut source)
    password: Maybe[str]  #783 (line in Coconut source)
    ) -> AuthHandler[Maybe[_Registration]]:  #784 (line in Coconut source)
    """Finds someone's address, or adds it."""  #785 (line in Coconut source)
    site = await getYesod  #786 (line in Coconut source)
    found = await _ask(_coconut.operator.methodcaller("__getEmailCreds__", identifier))  #787 (line in Coconut source)
    if (isinstance)(found, Just) and (isinstance)(found.x.emailCredsVerkey, Just):  #788 (line in Coconut source)
        email_id, _, verified, verkey, email = found.x  #789 (line in Coconut source)
        return pure(Just((email_id, verified, verkey.x, email)))  #790 (line in Coconut source)
    if (isinstance)(found, Nothing) and allow_username:  #791 (line in Coconut source)
        return pure(nothing)  #792 (line in Coconut source)
    key = await liftIO(site.__randomKey__())  #793 (line in Coconut source)
    if (isinstance)(found, Just):  #794 (line in Coconut source)
        await _ask(_coconut.operator.methodcaller("__setVerifyKey__", found.x.emailCredsId, key))  #795 (line in Coconut source)
        return pure(Just((  #796 (line in Coconut source)
            found.x.emailCredsId, found.x.emailCredsStatus, key, found.x.emailCredsEmail)))  #797 (line in Coconut source)
    new_id = (  #799 (line in Coconut source)
        await _ask(_coconut.operator.methodcaller("__addUnverified__", identifier, key))  #800 (line in Coconut source)
        if (isinstance)(password, Nothing)  #801 (line in Coconut source)
        else await _add_with_password(identifier, key, password.x))  #802 (line in Coconut source)
    return pure(Just((new_id, False, key, identifier)))  #804 (line in Coconut source)



@do  #807 (line in Coconut source)
@_coconut_lazy_annotated  #808 (line in Coconut source)
async def _add_with_password(  #808 (line in Coconut source)
    email: str,  #809 (line in Coconut source)
    key: VerKey,  #810 (line in Coconut source)
    password: str  #811 (line in Coconut source)
    ) -> AuthHandler[T.Any]:  #812 (line in Coconut source)
    salted = await _ask(_coconut.operator.methodcaller("__hashAndSaltPassword__", password))  #813 (line in Coconut source)
    return _ask(_coconut.operator.methodcaller("__addUnverifiedWithPass__", email, key, salted))  #814 (line in Coconut source)



@do  #817 (line in Coconut source)
@_coconut_lazy_annotated  #818 (line in Coconut source)
async def defaultRegisterHelper(  #818 (line in Coconut source)
    allowUsername: bool,  #819 (line in Coconut source)
    forgotPassword: bool,  #820 (line in Coconut source)
    dest: AuthRoute  #821 (line in Coconut source)
    ) -> AuthHandler[TypedContent]:  #822 (line in Coconut source)
    """
    defaultRegisterHelper :: YesodAuthEmail master => Bool -> Bool -> Route Auth -> AuthHandler master TypedContent
    -- whether people can give a name instead of an address, and whether
    --  they've forgotten their password rather than being new
    """  #827 (line in Coconut source)
    site = await getYesod  #828 (line in Coconut source)
    await liftHandler(  #829 (line in Coconut source)
        checkCsrfHeaderOrParam(defaultCsrfHeaderName, defaultCsrfParamName))  #830 (line in Coconut source)
    given = await _form_or_json(  #832 (line in Coconut source)
        liftA2((_coconut_comma_op), ireq(textField, "email"), iopt(textField, "password")),  #833 (line in Coconut source)
        _parse_register)  #834 (line in Coconut source)
    identifier = _identifier(site, allowUsername, given.__fmap__(_coconut.operator.itemgetter((0))))  #836 (line in Coconut source)
    if (isinstance)(identifier, Left):  #837 (line in Coconut source)
        return loginErrorMessageI(dest, identifier.x)  #838 (line in Coconut source)
    password = nothing if forgotPassword else (bind)(given, (_coconut.operator.itemgetter((1))))  #839 (line in Coconut source)
    found = await _registration(allowUsername, identifier.x, password)  #840 (line in Coconut source)
    if (isinstance)(found, Nothing):  #841 (line in Coconut source)
        return loginErrorMessageI(dest, Msg.IdentifierNotFound(identifier.x))  #842 (line in Coconut source)
    email_id, verified, key, email = found.x  #843 (line in Coconut source)
    already = (  #844 (line in Coconut source)
        site.__emailPreviouslyRegisteredResponse__(identifier.x)  #845 (line in Coconut source)
        if verified and not forgotPassword  #846 (line in Coconut source)
        else nothing)  #847 (line in Coconut source)
    if (isinstance)(already, Just):  #849 (line in Coconut source)
        return inSubsite(already.x)  #850 (line in Coconut source)
    render = await getUrlRender  #851 (line in Coconut source)
    to_parent = await getRouteToParent  #852 (line in Coconut source)
    url = (  #853 (line in Coconut source)
        (render)(  #856 (line in Coconut source)
        (to_parent)(  #855 (line in Coconut source)
        verifyR(toPathPiece(email_id), key, (isinstance)(password, Just)))))  #854 (line in Coconut source)
    await _ask(  #858 (line in Coconut source)
        _coconut.operator.methodcaller("__sendForgotPasswordEmail__", email, key, url)  #859 (line in Coconut source)
        if forgotPassword  #860 (line in Coconut source)
        else _coconut.operator.methodcaller("__sendVerifyEmail__", email, key, url))  #861 (line in Coconut source)
    return _ask(_coconut.operator.methodcaller("__confirmationEmailSentResponse__", identifier.x))  #863 (line in Coconut source)


# Following the link in an email:



@do  #869 (line in Coconut source)
@_coconut_lazy_annotated  #870 (line in Coconut source)
async def _invalid_key() -> AuthHandler[TypedContent]:  #870 (line in Coconut source)
    msg = Msg.InvalidKey()  #871 (line in Coconut source)
    render = await getMessageRender  #872 (line in Coconut source)
    return liftHandler(messageJson401(render(msg), authLayout(  #873 (line in Coconut source)
        (bind)(setTitleI(msg), (lambda _: whamlet("$newline never\n<p>_{msg}", msg=msg))))))  #874 (line in Coconut source)



@do  #878 (line in Coconut source)
@_coconut_lazy_annotated  #879 (line in Coconut source)
async def _get_verify(  #879 (line in Coconut source)
    email_id: T.Any,  #880 (line in Coconut source)
    key: VerKey,  #881 (line in Coconut source)
    has_password: bool  #882 (line in Coconut source)
    ) -> AuthHandler[TypedContent]:  #883 (line in Coconut source)
    real_key = await _ask(_coconut.operator.methodcaller("__getVerifyKey__", email_id))  #884 (line in Coconut source)
    email = await _ask(_coconut.operator.methodcaller("__getEmail__", email_id))  #885 (line in Coconut source)
    if (isinstance)(email, Nothing) or not _hmac.compare_digest(  #886 (line in Coconut source)
        fromMaybe("", real_key).encode(), key.encode()  #887 (line in Coconut source)
        ) or not key:  #888 (line in Coconut source)
        return _invalid_key()  #889 (line in Coconut source)
    user = await _ask(_coconut.operator.methodcaller("__verifyAccount__", email_id))  #890 (line in Coconut source)
    if (isinstance)(user, Nothing):  #891 (line in Coconut source)
        return _invalid_key()  #892 (line in Coconut source)
    await liftHandler(setCreds(  #893 (line in Coconut source)
        False, Creds("email-verify", email.x, [("verifiedEmail", email.x),])))  #894 (line in Coconut source)
    await liftHandler(setLoginLinkKey(user.x))  #896 (line in Coconut source)
    site = await getYesod  #897 (line in Coconut source)
    to_parent = await getRouteToParent  #898 (line in Coconut source)
    return _said(  #899 (line in Coconut source)
        Msg.EmailVerified() if has_password else Msg.EmailVerifiedChangePass(),  #900 (line in Coconut source)
        site.__afterVerificationWithPass__() if has_password else to_parent(setpassR))  #901 (line in Coconut source)



@do  #905 (line in Coconut source)
@_coconut_lazy_annotated  #906 (line in Coconut source)
async def _said(msg: AuthMessage, route: T.Any) -> AuthHandler[TypedContent]:  #906 (line in Coconut source)
    """Goes to a page that shows a message, or says it as JSON."""  #907 (line in Coconut source)
    render = await getMessageRender  #908 (line in Coconut source)
    return liftHandler(selectRep(  #909 (line in Coconut source)
        provideRep(Html, (bind)(addMessageI("success", msg), (lambda _: redirect(route)))),  #910 (line in Coconut source)
        provideJsonMessage(render(msg))))  #911 (line in Coconut source)


# Logging in:



@do  #918 (line in Coconut source)
@_coconut_lazy_annotated  #919 (line in Coconut source)
async def _valid_password(auth_id: T.Any, password: str) -> AuthHandler[bool]:  #919 (line in Coconut source)
    found: Maybe[str] = await _ask(_coconut.operator.methodcaller("__getPassword__", auth_id))  #920 (line in Coconut source)
    _coconut_case_match_to_2 = found  #921 (line in Coconut source)
    _coconut_case_match_check_2 = False  # type: _coconut.bool  #922 (line in Coconut source)
    if TYPE_CHECKING:  #922 (line in Coconut source)
        _coconut_case_match_to_2_orig = _coconut_case_match_to_2  #922 (line in Coconut source)
        _coconut_match_set_name_salted = _coconut.unmatched  #922 (line in Coconut source)
        salted = _coconut.unmatched  #922 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_2, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #922 (line in Coconut source)
        _coconut_match_temp_10 = _coconut_match_fields(_coconut_case_match_to_2, Just, 'Just', 1)  # type: _coconut_matched_fields  #922 (line in Coconut source)
        if _coconut_match_temp_10 is not None:  #922 (line in Coconut source)
            _coconut_match_set_name_salted = _coconut_match_temp_10[0]  #922 (line in Coconut source)
            _coconut_case_match_check_2 = True  #922 (line in Coconut source)
    if _coconut_case_match_check_2:  #922 (line in Coconut source)
        salted = _coconut_match_set_name_salted  #922 (line in Coconut source)
    if _coconut_case_match_check_2 is True:  #922 (line in Coconut source)
        return _ask(_coconut.operator.methodcaller("__verifyPassword__", password, salted))  #923 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #924 (line in Coconut source)
        if TYPE_CHECKING:  #924 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #924 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #924 (line in Coconut source)
            _coconut_match_temp_11 = _coconut_match_fields(_coconut_case_match_to_2, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #924 (line in Coconut source)
            if _coconut_match_temp_11 is not None:  #924 (line in Coconut source)
                _coconut_case_match_check_2 = True  #924 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #924 (line in Coconut source)
            return pure(False)  #925 (line in Coconut source)


    if _coconut_case_match_check_2 is False:  #921 (line in Coconut source)
        if TYPE_CHECKING:  #921 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #921 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_2, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(_coconut_case_match_to_2, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #921 (line in Coconut source)
                _coconut.match_already_handled()  #921 (line in Coconut source)
            else:  #921 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_2)  #921 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_2)  #921 (line in Coconut source)
            assert not _coconut.isinstance(found, (_coconut.unhandled_data_type(Just, 1)[0] or Just, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing))  #921 (line in Coconut source)


@do  #928 (line in Coconut source)
@_coconut_lazy_annotated  #929 (line in Coconut source)
async def _can_log_in(  #929 (line in Coconut source)
    found: Maybe[EmailCreds[T.Any, T.Any]],  #930 (line in Coconut source)
    password: str  #931 (line in Coconut source)
    ) -> AuthHandler[bool]:  #932 (line in Coconut source)
    _coconut_case_match_to_3 = found  #933 (line in Coconut source)
    _coconut_case_match_check_3 = False  # type: _coconut.bool  #934 (line in Coconut source)
    if TYPE_CHECKING:  #934 (line in Coconut source)
        _coconut_match_set_name_auth_id = _coconut.unmatched  #934 (line in Coconut source)
        auth_id = _coconut.unmatched  #934 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_3, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #934 (line in Coconut source)
        _coconut_match_temp_12 = _coconut_match_fields(_coconut_case_match_to_3, Just, 'Just', 1)  # type: _coconut_matched_fields  #934 (line in Coconut source)
        if _coconut_match_temp_12 is not None:  #934 (line in Coconut source)
            _coconut_match_temp_13 = _coconut_match_temp_12[0]  #934 (line in Coconut source)
            if _coconut.isinstance(_coconut_match_temp_13, EmailCreds):  #934 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_temp_13 if _coconut_type(_coconut_match_temp_13) is EmailCreds and _coconut.len(_coconut_match_temp_13) == 5 else _coconut_match_data_fields(_coconut_match_temp_13, EmailCreds, 'EmailCreds', 5)  #934 (line in Coconut source)
                if (_coconut_match_temp_14 is not None) and (_coconut_match_temp_14[2] is True):  #934 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_temp_14[1]  #934 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_15, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #934 (line in Coconut source)
                        _coconut_match_temp_16 = _coconut_match_fields(_coconut_match_temp_15, Just, 'Just', 1)  # type: _coconut_matched_fields  #934 (line in Coconut source)
                        if _coconut_match_temp_16 is not None:  #934 (line in Coconut source)
                            _coconut_match_set_name_auth_id = _coconut_match_temp_16[0]  #934 (line in Coconut source)
                            _coconut_case_match_check_3 = True  #934 (line in Coconut source)
    if _coconut_case_match_check_3:  #934 (line in Coconut source)
        auth_id = _coconut_match_set_name_auth_id  #934 (line in Coconut source)
    if _coconut_case_match_check_3 is True:  #934 (line in Coconut source)
        return _valid_password(auth_id, password)  #935 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #936 (line in Coconut source)
        return pure(False)  #937 (line in Coconut source)



@do  #940 (line in Coconut source)
@_coconut_lazy_annotated  #941 (line in Coconut source)
async def _post_login() -> AuthHandler[TypedContent]:  #941 (line in Coconut source)
    given = await _form_or_json(  #942 (line in Coconut source)
        liftA2((_coconut_comma_op), ireq(textField, "email"), ireq(textField, "password")),  #943 (line in Coconut source)
        _parse_creds)  #944 (line in Coconut source)
    if (isinstance)(given, Nothing):  #946 (line in Coconut source)
        return loginErrorMessageI(LoginR(), Msg.NoIdentifierProvided())  #947 (line in Coconut source)
    identifier, password = given.x  #948 (line in Coconut source)
    found = await _ask(_coconut.operator.methodcaller("__getEmailCreds__", identifier))  #949 (line in Coconut source)
    is_email = isValid(identifier)  #950 (line in Coconut source)
    if (isinstance)(found, Just) and await _can_log_in(found, password):  #951 (line in Coconut source)
        email = found.x.emailCredsEmail  #952 (line in Coconut source)
        return liftHandler(setCredsRedirect(Creds(  #953 (line in Coconut source)
            "email" if is_email else "username", email, [("verifiedEmail", email),])))  #954 (line in Coconut source)
    return loginErrorMessageI(  #956 (line in Coconut source)
        LoginR(), Msg.InvalidEmailPass() if is_email else Msg.InvalidUsernamePass())  #957 (line in Coconut source)


# Choosing a password:



@do  #964 (line in Coconut source)
@_coconut_lazy_annotated  #965 (line in Coconut source)
async def _get_password() -> AuthHandler[TypedContent]:  #965 (line in Coconut source)
    who: Maybe[T.Any] = await liftHandler(maybeAuthId)  #966 (line in Coconut source)
    _coconut_case_match_to_4 = who  #967 (line in Coconut source)
    _coconut_case_match_check_4 = False  # type: _coconut.bool  #968 (line in Coconut source)
    if TYPE_CHECKING:  #968 (line in Coconut source)
        _coconut_case_match_to_4_orig = _coconut_case_match_to_4  #968 (line in Coconut source)
        _coconut_match_set_name_auth_id = _coconut.unmatched  #968 (line in Coconut source)
        auth_id = _coconut.unmatched  #968 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_4, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #968 (line in Coconut source)
        _coconut_match_temp_17 = _coconut_match_fields(_coconut_case_match_to_4, Just, 'Just', 1)  # type: _coconut_matched_fields  #968 (line in Coconut source)
        if _coconut_match_temp_17 is not None:  #968 (line in Coconut source)
            _coconut_match_set_name_auth_id = _coconut_match_temp_17[0]  #968 (line in Coconut source)
            _coconut_case_match_check_4 = True  #968 (line in Coconut source)
    if _coconut_case_match_check_4:  #968 (line in Coconut source)
        auth_id = _coconut_match_set_name_auth_id  #968 (line in Coconut source)
    if _coconut_case_match_check_4 is True:  #968 (line in Coconut source)
        need_old = await _ask(_coconut.operator.methodcaller("__needOldPassword__", auth_id))  #969 (line in Coconut source)
        return _ask(_coconut.operator.methodcaller("__setPasswordHandler__", need_old))  #970 (line in Coconut source)
    if _coconut_case_match_check_4 is False:  #971 (line in Coconut source)
        if TYPE_CHECKING:  #971 (line in Coconut source)
            _coconut_case_match_to_4 = _coconut_case_match_to_4_orig  #971 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_4, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #971 (line in Coconut source)
            _coconut_match_temp_18 = _coconut_match_fields(_coconut_case_match_to_4, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #971 (line in Coconut source)
            if _coconut_match_temp_18 is not None:  #971 (line in Coconut source)
                _coconut_case_match_check_4 = True  #971 (line in Coconut source)
        if _coconut_case_match_check_4 is True:  #971 (line in Coconut source)
            return loginErrorMessageI(LoginR(), Msg.BadSetPass())  #972 (line in Coconut source)


    if _coconut_case_match_check_4 is False:  #967 (line in Coconut source)
        if TYPE_CHECKING:  #967 (line in Coconut source)
            _coconut_case_match_to_4 = _coconut_case_match_to_4_orig  #967 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_4, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(_coconut_case_match_to_4, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #967 (line in Coconut source)
                _coconut.match_already_handled()  #967 (line in Coconut source)
            else:  #967 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_4)  #967 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_4)  #967 (line in Coconut source)
            assert not _coconut.isinstance(who, (_coconut.unhandled_data_type(Just, 1)[0] or Just, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing))  #967 (line in Coconut source)


@_coconut_tco  #975 (line in Coconut source)
def _password_error(msg: str) -> AuthHandler[TypedContent]:  #975 (line in Coconut source)
    return _coconut_tail_call_of(SubHandlerFor.resolve(getRouteToParent).__bind__)(  #976 (line in Coconut source)
        lambda to_parent: inSubsite(loginErrorMessage(to_parent(setpassR), msg)))  #977 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_password_error)  #975 (line in Coconut source)


@do  #981 (line in Coconut source)
@_coconut_lazy_annotated  #982 (line in Coconut source)
async def _confirm_password(  #982 (line in Coconut source)
    auth_id: T.Any,  #983 (line in Coconut source)
    sent: Maybe[(_coconut.typing.Tuple[str, str, Maybe[str]])]  #984 (line in Coconut source)
    ) -> AuthHandler[TypedContent]:  #985 (line in Coconut source)
    if (isinstance)(sent, Nothing) or sent.x[0] != sent.x[1]:  #986 (line in Coconut source)
        return loginErrorMessageI(setpassR, Msg.PassMismatch())  #987 (line in Coconut source)
    new, *_ = sent.x  #988 (line in Coconut source)
    problem = await _ask(_coconut.operator.methodcaller("__checkPasswordSecurity__", auth_id, new))  #989 (line in Coconut source)
    if (isinstance)(problem, Left):  #990 (line in Coconut source)
        return _password_error(problem.x)  #991 (line in Coconut source)
    salted = await _ask(_coconut.operator.methodcaller("__hashAndSaltPassword__", new))  #992 (line in Coconut source)
    await _ask(_coconut.operator.methodcaller("__setPassword__", auth_id, salted))  #993 (line in Coconut source)
    await liftHandler(deleteSession(loginLinkKey))  #994 (line in Coconut source)
    route = await _ask(((lambda _coconut_obj: _coconut_obj.__afterPasswordRouteHandler__()) if TYPE_CHECKING else _coconut.operator.methodcaller("__afterPasswordRouteHandler__")))  #995 (line in Coconut source)
    return _said(Msg.PassUpdated(), route)  #996 (line in Coconut source)



@do  #999 (line in Coconut source)
@_coconut_lazy_annotated  #1000 (line in Coconut source)
async def _post_password() -> AuthHandler[TypedContent]:  #1000 (line in Coconut source)
    found = await liftHandler(maybeAuthId)  #1001 (line in Coconut source)
    if (isinstance)(found, Nothing):  #1002 (line in Coconut source)
        return loginErrorMessageI(LoginR(), Msg.BadSetPass())  #1003 (line in Coconut source)
    auth_id = found.x  #1004 (line in Coconut source)
    sent = await _form_or_json(  #1005 (line in Coconut source)
        liftA3(  #1006 (line in Coconut source)
            _triple,  #1007 (line in Coconut source)
            ireq(textField, "new"),  #1008 (line in Coconut source)
            ireq(textField, "confirm"),  #1009 (line in Coconut source)
            iopt(textField, "current")),  #1010 (line in Coconut source)
        _parse_password)  #1012 (line in Coconut source)
    if not await _ask(_coconut.operator.methodcaller("__needOldPassword__", auth_id)):  #1014 (line in Coconut source)
        return _confirm_password(auth_id, sent)  #1015 (line in Coconut source)
    if (isinstance)(await _ask(_coconut.operator.methodcaller("__getPassword__", auth_id)), Nothing):  #1016 (line in Coconut source)
        return _password_error(  #1017 (line in Coconut source)
            "You do not currently have a password set on your account")  #1018 (line in Coconut source)
    _coconut_case_match_to_5 = (bind)(sent, (_coconut.operator.itemgetter((2))))  #1020 (line in Coconut source)
    _coconut_case_match_check_5 = False  # type: _coconut.bool  #1021 (line in Coconut source)
    if TYPE_CHECKING:  #1021 (line in Coconut source)
        _coconut_case_match_to_5_orig = _coconut_case_match_to_5  #1021 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_5, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #1021 (line in Coconut source)
        _coconut_match_temp_19 = _coconut_match_fields(_coconut_case_match_to_5, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #1021 (line in Coconut source)
        if _coconut_match_temp_19 is not None:  #1021 (line in Coconut source)
            _coconut_case_match_check_5 = True  #1021 (line in Coconut source)
    if _coconut_case_match_check_5 is True:  #1021 (line in Coconut source)
        return loginErrorMessageI(LoginR(), Msg.BadSetPass())  #1022 (line in Coconut source)
    if _coconut_case_match_check_5 is False:  #1023 (line in Coconut source)
        if TYPE_CHECKING:  #1023 (line in Coconut source)
            _coconut_case_match_to_5 = _coconut_case_match_to_5_orig  #1023 (line in Coconut source)
            _coconut_match_set_name_current = _coconut.unmatched  #1023 (line in Coconut source)
            current = _coconut.unmatched  #1023 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_5, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #1023 (line in Coconut source)
            _coconut_match_temp_20 = _coconut_match_fields(_coconut_case_match_to_5, Just, 'Just', 1)  # type: _coconut_matched_fields  #1023 (line in Coconut source)
            if _coconut_match_temp_20 is not None:  #1023 (line in Coconut source)
                _coconut_match_set_name_current = _coconut_match_temp_20[0]  #1023 (line in Coconut source)
                _coconut_case_match_check_5 = True  #1023 (line in Coconut source)
        if _coconut_case_match_check_5:  #1023 (line in Coconut source)
            current = _coconut_match_set_name_current  #1023 (line in Coconut source)
        if _coconut_case_match_check_5 is True:  #1023 (line in Coconut source)
            return (  #1024 (line in Coconut source)
                _confirm_password(auth_id, sent)  #1025 (line in Coconut source)
                if await _valid_password(auth_id, current)  #1026 (line in Coconut source)
                else _password_error("Invalid current password, please try again"))  #1027 (line in Coconut source)


    # The plugin:


    if _coconut_case_match_check_5 is False:  #1020 (line in Coconut source)
        if TYPE_CHECKING:  #1020 (line in Coconut source)
            _coconut_case_match_to_5 = _coconut_case_match_to_5_orig  #1020 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_5, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing) or _coconut.isinstance(_coconut_case_match_to_5, _coconut.unhandled_data_type(Just, 1)[0] or Just):  #1020 (line in Coconut source)
                _coconut.match_already_handled()  #1020 (line in Coconut source)
            else:  #1020 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_5)  #1020 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_5)  #1020 (line in Coconut source)


@_coconut_tco  #1034 (line in Coconut source)
def _verify(eid: str, key: VerKey, has_password: bool) -> AuthHandler[T.Any]:  #1034 (line in Coconut source)
    return _coconut_tail_call_of(inSubsite(getYesod).__bind__)(lambda site: maybe(  #1035 (line in Coconut source)
        inSubsite(notFound),  #1036 (line in Coconut source)
        lambda email_id: _get_verify(email_id, key, has_password),  #1037 (line in Coconut source)
        fromPathPiece(site.__authEmailId__, eid)))  #1038 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_verify)  #1034 (line in Coconut source)


if TYPE_CHECKING:  #1042 (line in Coconut source)
    @_coconut_tco  #1042 (line in Coconut source)
    def _dispatch(method: str, pieces: _coconut.typing.Sequence[str]) -> AnyAuthHandler[T.Any]:  #1042 (line in Coconut source)

        _coconut.must_not_be_text(_coconut.matched_text((pieces,)))  #1044 (line in Coconut source)
        _coconut_case_item_0 = pieces  #1044 (line in Coconut source)
        if method == "GET" and _coconut.bool():  #1044 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_0, (_coconut.str, _coconut.bytes))  #1044 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_0) == 1  #1044 (line in Coconut source)
            _coconut_case_item_1 = _coconut_case_item_0[0]  # pyright: ignore[reportGeneralTypeIssues]  #1044 (line in Coconut source)
            assert _coconut_case_item_1 == "register"  #1044 (line in Coconut source)
            return _ask(((lambda _coconut_obj: _coconut_obj.__registerHandler__()) if TYPE_CHECKING else _coconut.operator.methodcaller("__registerHandler__")))  #1044 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((pieces,)))  #1045 (line in Coconut source)
        _coconut_case_item_2 = pieces  #1045 (line in Coconut source)
        if method == "POST" and _coconut.bool():  #1045 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_2, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_2, (_coconut.str, _coconut.bytes))  #1045 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_2) == 1  #1045 (line in Coconut source)
            _coconut_case_item_3 = _coconut_case_item_2[0]  # pyright: ignore[reportGeneralTypeIssues]  #1045 (line in Coconut source)
            assert _coconut_case_item_3 == "register"  #1045 (line in Coconut source)
            return _ask(_coconut.operator.methodcaller("__registerHelper__", registerR))  #1045 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((pieces,)))  #1046 (line in Coconut source)
        _coconut_case_item_4 = pieces  #1046 (line in Coconut source)
        if method == "GET" and _coconut.bool():  #1046 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_4, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_4, (_coconut.str, _coconut.bytes))  #1046 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_4) == 1  #1046 (line in Coconut source)
            _coconut_case_item_5 = _coconut_case_item_4[0]  # pyright: ignore[reportGeneralTypeIssues]  #1046 (line in Coconut source)
            assert _coconut_case_item_5 == "forgot-password"  #1046 (line in Coconut source)
            return _ask(((lambda _coconut_obj: _coconut_obj.__forgotPasswordHandler__()) if TYPE_CHECKING else _coconut.operator.methodcaller("__forgotPasswordHandler__")))  #1046 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((pieces,)))  #1047 (line in Coconut source)
        _coconut_case_item_6 = pieces  #1047 (line in Coconut source)
        if method == "POST" and _coconut.bool():  #1047 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_6, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_6, (_coconut.str, _coconut.bytes))  #1047 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_6) == 1  #1047 (line in Coconut source)
            _coconut_case_item_7 = _coconut_case_item_6[0]  # pyright: ignore[reportGeneralTypeIssues]  #1047 (line in Coconut source)
            assert _coconut_case_item_7 == "forgot-password"  #1047 (line in Coconut source)
            return _ask(_coconut.operator.methodcaller("__passwordResetHelper__", forgotPasswordR))  #1047 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((pieces,)))  #1048 (line in Coconut source)
        _coconut_case_item_8 = pieces  #1048 (line in Coconut source)
        if method == "GET" and _coconut.bool():  #1048 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_8, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_8, (_coconut.str, _coconut.bytes))  #1048 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_8) == 3  #1048 (line in Coconut source)
            _coconut_case_item_9 = _coconut_case_item_8[0]  # pyright: ignore[reportGeneralTypeIssues]  #1048 (line in Coconut source)
            assert _coconut_case_item_9 == "verify"  #1048 (line in Coconut source)
            _coconut_case_eid_0 = _coconut_case_item_8[1]  # pyright: ignore[reportGeneralTypeIssues]  #1048 (line in Coconut source)
            _coconut_case_key_0 = _coconut_case_item_8[2]  # pyright: ignore[reportGeneralTypeIssues]  #1048 (line in Coconut source)
            return _verify(_coconut_case_eid_0, _coconut_case_key_0, False)  #1048 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((pieces,)))  #1049 (line in Coconut source)
        _coconut_case_item_10 = pieces  #1049 (line in Coconut source)
        if method == "GET" and _coconut.bool():  #1049 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_10, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_10, (_coconut.str, _coconut.bytes))  #1049 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_10) == 4  #1049 (line in Coconut source)
            _coconut_case_item_11 = _coconut_case_item_10[0]  # pyright: ignore[reportGeneralTypeIssues]  #1049 (line in Coconut source)
            assert _coconut_case_item_11 == "verify"  #1049 (line in Coconut source)
            _coconut_case_eid_1 = _coconut_case_item_10[1]  # pyright: ignore[reportGeneralTypeIssues]  #1049 (line in Coconut source)
            _coconut_case_key_1 = _coconut_case_item_10[2]  # pyright: ignore[reportGeneralTypeIssues]  #1049 (line in Coconut source)
            has_password = _coconut_case_item_10[3]  # pyright: ignore[reportGeneralTypeIssues]  #1049 (line in Coconut source)
            return _verify(  #1049 (line in Coconut source)
                _coconut_case_eid_1, _coconut_case_key_1, has_password == verifyURLHasSetPassText)  #1050 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((pieces,)))  #1052 (line in Coconut source)
        _coconut_case_item_12 = pieces  #1052 (line in Coconut source)
        if method == "POST" and _coconut.bool():  #1052 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_12, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_12, (_coconut.str, _coconut.bytes))  #1052 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_12) == 1  #1052 (line in Coconut source)
            _coconut_case_item_13 = _coconut_case_item_12[0]  # pyright: ignore[reportGeneralTypeIssues]  #1052 (line in Coconut source)
            assert _coconut_case_item_13 == "login"  #1052 (line in Coconut source)
            return _post_login()  #1052 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((pieces,)))  #1053 (line in Coconut source)
        _coconut_case_item_14 = pieces  #1053 (line in Coconut source)
        if method == "GET" and _coconut.bool():  #1053 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_14, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_14, (_coconut.str, _coconut.bytes))  #1053 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_14) == 1  #1053 (line in Coconut source)
            _coconut_case_item_15 = _coconut_case_item_14[0]  # pyright: ignore[reportGeneralTypeIssues]  #1053 (line in Coconut source)
            assert _coconut_case_item_15 == "set-password"  #1053 (line in Coconut source)
            return _get_password()  #1053 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((pieces,)))  #1054 (line in Coconut source)
        _coconut_case_item_16 = pieces  #1054 (line in Coconut source)
        if method == "POST" and _coconut.bool():  #1054 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_16, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_16, (_coconut.str, _coconut.bytes))  #1054 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_16) == 1  #1054 (line in Coconut source)
            _coconut_case_item_17 = _coconut_case_item_16[0]  # pyright: ignore[reportGeneralTypeIssues]  #1054 (line in Coconut source)
            assert _coconut_case_item_17 == "set-password"  #1054 (line in Coconut source)
            return _post_password()  #1054 (line in Coconut source)
        return notFound  #1055 (line in Coconut source)


#: authEmail :: YesodAuthEmail m => AuthPlugin m
else:  #1042 (line in Coconut source)
    @_coconut_tco  #1042 (line in Coconut source)
    @_coconut_match_params('2 method, pieces', {"method": 'str', "pieces": '_coconut.typing.Sequence[str]', "return": 'AnyAuthHandler[T.Any]'})  #1042 (line in Coconut source)
    def _dispatch(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #1042 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #1042 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #1042 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #1042 (line in Coconut source)
        if not _coconut_match_check_0:  #1044 (line in Coconut source)
            if _coconut_match_args_len == 2:  #1044 (line in Coconut source)
                if _coconut_match_args[0] == "GET":  #1044 (line in Coconut source)
                    _coconut_match_temp_21 = _coconut_match_args[1]  #1044 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_21, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_21, _coconut.list) or _coconut.isinstance(_coconut_match_temp_21, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_21, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_21) == 1) and (_coconut_match_temp_21[0] == "register"):  #1044 (line in Coconut source)
                        if not _coconut_match_kwargs:  #1044 (line in Coconut source)
                            _coconut_match_check_0 = True  #1044 (line in Coconut source)
            if _coconut_match_check_0:  #1044 (line in Coconut source)
                if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_21, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_21, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_21, _coconut.str_like_types)):  #1044 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case("GET", ["register"])\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #1044 (line in Coconut source)

                return _coconut_tail_call_of(_ask)(((lambda _coconut_obj: _coconut_obj.__registerHandler__()) if TYPE_CHECKING else _coconut.operator.methodcaller("__registerHandler__")))  #1044 (line in Coconut source)

        if not _coconut_match_check_0:  #1045 (line in Coconut source)
            if _coconut_match_args_len == 2:  #1045 (line in Coconut source)
                if _coconut_match_args[0] == "POST":  #1045 (line in Coconut source)
                    _coconut_match_temp_22 = _coconut_match_args[1]  #1045 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_22, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_22, _coconut.list) or _coconut.isinstance(_coconut_match_temp_22, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_22, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_22) == 1) and (_coconut_match_temp_22[0] == "register"):  #1045 (line in Coconut source)
                        if not _coconut_match_kwargs:  #1045 (line in Coconut source)
                            _coconut_match_check_0 = True  #1045 (line in Coconut source)
            if _coconut_match_check_0:  #1045 (line in Coconut source)
                if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_22, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_22, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_22, _coconut.str_like_types)):  #1045 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case("POST", ["register"])\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #1045 (line in Coconut source)

                return _coconut_tail_call_of(_ask)(_coconut.operator.methodcaller("__registerHelper__", registerR))  #1045 (line in Coconut source)

        if not _coconut_match_check_0:  #1046 (line in Coconut source)
            if _coconut_match_args_len == 2:  #1046 (line in Coconut source)
                if _coconut_match_args[0] == "GET":  #1046 (line in Coconut source)
                    _coconut_match_temp_23 = _coconut_match_args[1]  #1046 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_23, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_23, _coconut.list) or _coconut.isinstance(_coconut_match_temp_23, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_23, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_23) == 1) and (_coconut_match_temp_23[0] == "forgot-password"):  #1046 (line in Coconut source)
                        if not _coconut_match_kwargs:  #1046 (line in Coconut source)
                            _coconut_match_check_0 = True  #1046 (line in Coconut source)
            if _coconut_match_check_0:  #1046 (line in Coconut source)
                if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_23, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_23, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_23, _coconut.str_like_types)):  #1046 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case("GET", ["forgot-password"])\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #1046 (line in Coconut source)

                return _coconut_tail_call_of(_ask)(((lambda _coconut_obj: _coconut_obj.__forgotPasswordHandler__()) if TYPE_CHECKING else _coconut.operator.methodcaller("__forgotPasswordHandler__")))  #1046 (line in Coconut source)

        if not _coconut_match_check_0:  #1047 (line in Coconut source)
            if _coconut_match_args_len == 2:  #1047 (line in Coconut source)
                if _coconut_match_args[0] == "POST":  #1047 (line in Coconut source)
                    _coconut_match_temp_24 = _coconut_match_args[1]  #1047 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_24, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_24, _coconut.list) or _coconut.isinstance(_coconut_match_temp_24, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_24, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_24) == 1) and (_coconut_match_temp_24[0] == "forgot-password"):  #1047 (line in Coconut source)
                        if not _coconut_match_kwargs:  #1047 (line in Coconut source)
                            _coconut_match_check_0 = True  #1047 (line in Coconut source)
            if _coconut_match_check_0:  #1047 (line in Coconut source)
                if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_24, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_24, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_24, _coconut.str_like_types)):  #1047 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case("POST", ["forgot-password"])\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #1047 (line in Coconut source)

                return _coconut_tail_call_of(_ask)(_coconut.operator.methodcaller("__passwordResetHelper__", forgotPasswordR))  #1047 (line in Coconut source)

        if not _coconut_match_check_0:  #1048 (line in Coconut source)
            if _coconut_match_args_len == 2:  #1048 (line in Coconut source)
                if _coconut_match_args[0] == "GET":  #1048 (line in Coconut source)
                    _coconut_match_temp_25 = _coconut_match_args[1]  #1048 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_25, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_25, _coconut.list) or _coconut.isinstance(_coconut_match_temp_25, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_25, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_25) == 3) and (_coconut_match_temp_25[0] == "verify"):  #1048 (line in Coconut source)
                        _coconut_match_set_name_eid = _coconut_match_temp_25[1]  #1048 (line in Coconut source)
                        _coconut_match_set_name_key = _coconut_match_temp_25[2]  #1048 (line in Coconut source)
                        if not _coconut_match_kwargs:  #1048 (line in Coconut source)
                            _coconut_match_check_0 = True  #1048 (line in Coconut source)
            if _coconut_match_check_0:  #1048 (line in Coconut source)
                eid = _coconut_match_set_name_eid  #1048 (line in Coconut source)
                key = _coconut_match_set_name_key  #1048 (line in Coconut source)
                if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_25, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_25, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_25, _coconut.str_like_types)):  #1048 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case("GET", ["verify", eid, key])\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #1048 (line in Coconut source)

                return _coconut_tail_call_of(_verify)(eid, key, False)  #1048 (line in Coconut source)

        if not _coconut_match_check_0:  #1049 (line in Coconut source)
            if _coconut_match_args_len == 2:  #1049 (line in Coconut source)
                if _coconut_match_args[0] == "GET":  #1049 (line in Coconut source)
                    _coconut_match_temp_26 = _coconut_match_args[1]  #1049 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_26, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_26, _coconut.list) or _coconut.isinstance(_coconut_match_temp_26, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_26, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_26) == 4) and (_coconut_match_temp_26[0] == "verify"):  #1049 (line in Coconut source)
                        _coconut_match_set_name_eid = _coconut_match_temp_26[1]  #1049 (line in Coconut source)
                        _coconut_match_set_name_key = _coconut_match_temp_26[2]  #1049 (line in Coconut source)
                        _coconut_match_set_name_has_password = _coconut_match_temp_26[3]  #1049 (line in Coconut source)
                        if not _coconut_match_kwargs:  #1049 (line in Coconut source)
                            _coconut_match_check_0 = True  #1049 (line in Coconut source)
            if _coconut_match_check_0:  #1049 (line in Coconut source)
                eid = _coconut_match_set_name_eid  #1049 (line in Coconut source)
                key = _coconut_match_set_name_key  #1049 (line in Coconut source)
                has_password = _coconut_match_set_name_has_password  #1049 (line in Coconut source)
                if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_26, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_26, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_26, _coconut.str_like_types)):  #1049 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case("GET", ["verify", eid, key, has_password])\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #1049 (line in Coconut source)

                return _coconut_tail_call_of(_verify)(  #1049 (line in Coconut source)
                    eid, key, has_password == verifyURLHasSetPassText)  #1050 (line in Coconut source)

        if not _coconut_match_check_0:  #1052 (line in Coconut source)
            if _coconut_match_args_len == 2:  #1052 (line in Coconut source)
                if _coconut_match_args[0] == "POST":  #1052 (line in Coconut source)
                    _coconut_match_temp_27 = _coconut_match_args[1]  #1052 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_27, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_27, _coconut.list) or _coconut.isinstance(_coconut_match_temp_27, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_27, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_27) == 1) and (_coconut_match_temp_27[0] == "login"):  #1052 (line in Coconut source)
                        if not _coconut_match_kwargs:  #1052 (line in Coconut source)
                            _coconut_match_check_0 = True  #1052 (line in Coconut source)
            if _coconut_match_check_0:  #1052 (line in Coconut source)
                if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_27, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_27, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_27, _coconut.str_like_types)):  #1052 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case("POST", ["login"])\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #1052 (line in Coconut source)

                return _coconut_tail_call_of(_post_login)()  #1052 (line in Coconut source)

        if not _coconut_match_check_0:  #1053 (line in Coconut source)
            if _coconut_match_args_len == 2:  #1053 (line in Coconut source)
                if _coconut_match_args[0] == "GET":  #1053 (line in Coconut source)
                    _coconut_match_temp_28 = _coconut_match_args[1]  #1053 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_28, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_28, _coconut.list) or _coconut.isinstance(_coconut_match_temp_28, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_28, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_28) == 1) and (_coconut_match_temp_28[0] == "set-password"):  #1053 (line in Coconut source)
                        if not _coconut_match_kwargs:  #1053 (line in Coconut source)
                            _coconut_match_check_0 = True  #1053 (line in Coconut source)
            if _coconut_match_check_0:  #1053 (line in Coconut source)
                if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_28, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_28, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_28, _coconut.str_like_types)):  #1053 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case("GET", ["set-password"])\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #1053 (line in Coconut source)

                return _coconut_tail_call_of(_get_password)()  #1053 (line in Coconut source)

        if not _coconut_match_check_0:  #1054 (line in Coconut source)
            if _coconut_match_args_len == 2:  #1054 (line in Coconut source)
                if _coconut_match_args[0] == "POST":  #1054 (line in Coconut source)
                    _coconut_match_temp_29 = _coconut_match_args[1]  #1054 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_29, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_29, _coconut.list) or _coconut.isinstance(_coconut_match_temp_29, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_29, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_29) == 1) and (_coconut_match_temp_29[0] == "set-password"):  #1054 (line in Coconut source)
                        if not _coconut_match_kwargs:  #1054 (line in Coconut source)
                            _coconut_match_check_0 = True  #1054 (line in Coconut source)
            if _coconut_match_check_0:  #1054 (line in Coconut source)
                if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_29, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_29, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_29, _coconut.str_like_types)):  #1054 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case("POST", ["set-password"])\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #1054 (line in Coconut source)

                return _coconut_tail_call_of(_post_password)()  #1054 (line in Coconut source)

        if not _coconut_match_check_0:  #1055 (line in Coconut source)
            if _coconut_match_args_len == 2:  #1055 (line in Coconut source)
                if not _coconut_match_kwargs:  #1055 (line in Coconut source)
                    _coconut_match_check_0 = True  #1055 (line in Coconut source)
            if _coconut_match_check_0:  #1055 (line in Coconut source)

                return notFound  #1055 (line in Coconut source)




        if _coconut_match_check_0 is False:  #1042 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _dispatch', _coconut_match_args, _coconut_match_kwargs)  #1042 (line in Coconut source)




authEmail = AuthPlugin(  #1059 (line in Coconut source)
    "email",  #1060 (line in Coconut source)
    _dispatch,  #1061 (line in Coconut source)
    lambda to_parent: (bind)(T.cast(T.Any, getYesod), (_coconut.operator.methodcaller("__emailLoginHandler__", to_parent))))  #1062 (line in Coconut source)


__all__ = [  #1066 (line in Coconut source)
    "authEmail",  #1067 (line in Coconut source)
    "defaultEmailLoginHandler",  #1068 (line in Coconut source)
    "defaultForgotPasswordHandler",  #1069 (line in Coconut source)
    "defaultRegisterHandler",  #1070 (line in Coconut source)
    "defaultRegisterHelper",  #1071 (line in Coconut source)
    "defaultSetPasswordHandler",  #1072 (line in Coconut source)
    "Email",  #1073 (line in Coconut source)
    "EmailCreds",  #1074 (line in Coconut source)
    "forgotPasswordR",  #1075 (line in Coconut source)
    "Identifier",  #1076 (line in Coconut source)
    "isValidPass",  #1077 (line in Coconut source)
    "loginLinkKey",  #1078 (line in Coconut source)
    "loginR",  #1079 (line in Coconut source)
    "registerR",  #1080 (line in Coconut source)
    "SaltedPass",  #1081 (line in Coconut source)
    "saltPass",  #1082 (line in Coconut source)
    "saltPass_",  #1083 (line in Coconut source)
    "setLoginLinkKey",  #1084 (line in Coconut source)
    "setpassR",  #1085 (line in Coconut source)
    "verifyR",  #1086 (line in Coconut source)
    "verifyURLHasSetPassText",  #1087 (line in Coconut source)
    "VerKey",  #1088 (line in Coconut source)
    "VerStatus",  #1089 (line in Coconut source)
    "VerUrl",  #1090 (line in Coconut source)
    "YesodAuthEmail"]  #1091 (line in Coconut source)
