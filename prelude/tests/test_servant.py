#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x1da74c8a

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../prelude-source/tests/test_servant.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Servant: APIs, servers, clients, and links."""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev144', '39', True)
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



if TYPE_CHECKING:  #3 (line in Coconut source)
    import typing as T  #3 (line in Coconut source)
else:  #3 (line in Coconut source)
    try:  #3 (line in Coconut source)
        T = _coconut.typing  #3 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #3 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #3 (line in Coconut source)

import pytest  #5 (line in Coconut source)

from prelude import IO  #7 (line in Coconut source)
from prelude import Just  #7 (line in Coconut source)
from prelude import Left  #7 (line in Coconut source)
from prelude import Maybe  #7 (line in Coconut source)
from prelude import Right  #7 (line in Coconut source)
from prelude import bind  #7 (line in Coconut source)
from prelude import nothing  #7 (line in Coconut source)
from prelude import return_  #7 (line in Coconut source)
from prelude import unIO  #7 (line in Coconut source)
from prelude.base.classes import asTypeOf  #8 (line in Coconut source)
from prelude.base.do_notation import do  #9 (line in Coconut source)
from prelude.Control.Concurrent.STM import newTVarIO  #10 (line in Coconut source)
from prelude.Control.Concurrent.STM import readTVarIO  #10 (line in Coconut source)
from prelude.Control.Monad.Trans.Reader import ReaderT  #11 (line in Coconut source)
from prelude.Control.Monad.Trans.Reader import asks  #11 (line in Coconut source)
from prelude.Control.Monad.Trans.Reader import runReaderT  #11 (line in Coconut source)
from prelude.Control.Monad.IO.Class import liftIO  #12 (line in Coconut source)
from prelude.Data.Acquire import mkAcquire  #13 (line in Coconut source)
from prelude.Data.CaseInsensitive import mk  #14 (line in Coconut source)
from prelude.Data.Conduit import Source  #15 (line in Coconut source)
from prelude.Data.Conduit import fuse  #15 (line in Coconut source)
from prelude.Data.Conduit import runConduitRes  #15 (line in Coconut source)
from prelude.Data.Conduit.Combinators import sinkList  #16 (line in Coconut source)
from prelude.Data.Conduit.Combinators import yieldMany  #16 (line in Coconut source)
from prelude.Data.IORef import modifyIORef  #17 (line in Coconut source)
from prelude.Data.IORef import newIORef  #17 (line in Coconut source)
from prelude.Data.IORef import readIORef  #17 (line in Coconut source)
from prelude.Data.Maybe import fromJust  #18 (line in Coconut source)
from prelude.Data.Maybe import fromMaybe  #18 (line in Coconut source)
from prelude.Network.HTTP.Client import defaultManagerSettings  #19 (line in Coconut source)
from prelude.Network.HTTP.Client import newManager  #19 (line in Coconut source)
from prelude.Network.HTTP.Client.Cookies import createCookieJar  #20 (line in Coconut source)
from prelude.Network.HTTP.Client.Cookies import destroyCookieJar  #20 (line in Coconut source)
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
from prelude.Servant import JSON  #26 (line in Coconut source)
from prelude.Servant import NoContent  #26 (line in Coconut source)
from prelude.Servant import PlainText  #26 (line in Coconut source)
from prelude.Servant import FormUrlEncoded  #26 (line in Coconut source)
from prelude.Servant import OctetStream  #26 (line in Coconut source)
from prelude.Servant import addHeader  #26 (line in Coconut source)
from prelude.Servant import noHeader  #26 (line in Coconut source)
from prelude.Servant import allLinks  #26 (line in Coconut source)
from prelude.Servant import safeLink  #26 (line in Coconut source)
from prelude.Servant import serve  #26 (line in Coconut source)
from prelude.Servant import serveWithContext  #26 (line in Coconut source)
from prelude.Servant import BasicAuth  #26 (line in Coconut source)
from prelude.Servant import BasicAuthCheck  #26 (line in Coconut source)
from prelude.Servant import BasicAuthData  #26 (line in Coconut source)
from prelude.Servant import BasicAuthResult  #26 (line in Coconut source)
from prelude.Servant import Authorized  #26 (line in Coconut source)
from prelude.Servant import NoSuchUser  #26 (line in Coconut source)
from prelude.Servant import Unauthorized  #26 (line in Coconut source)
from prelude.Servant import AuthProtect  #26 (line in Coconut source)
from prelude.Servant import AuthHandler  #26 (line in Coconut source)
from prelude.Servant import Capture  #26 (line in Coconut source)
from prelude.Servant import Capture_  #26 (line in Coconut source)
from prelude.Servant import CaptureAll  #26 (line in Coconut source)
from prelude.Servant import DeleteNoContent  #26 (line in Coconut source)
from prelude.Servant import Description  #26 (line in Coconut source)
from prelude.Servant import EmptyAPI  #26 (line in Coconut source)
from prelude.Servant import ErrorFormatters  #26 (line in Coconut source)
from prelude.Servant import Fragment  #26 (line in Coconut source)
from prelude.Servant import Get  #26 (line in Coconut source)
from prelude.Servant import Handler  #26 (line in Coconut source)
from prelude.Servant import Header  #26 (line in Coconut source)
from prelude.Servant import Header_  #26 (line in Coconut source)
from prelude.Servant import Host  #26 (line in Coconut source)
from prelude.Servant import HttpVersion  #26 (line in Coconut source)
from prelude.Servant import IsSecure  #26 (line in Coconut source)
from prelude.Servant import Lenient  #26 (line in Coconut source)
from prelude.Servant import NamedContext  #26 (line in Coconut source)
from prelude.Servant import NamedRoutes  #26 (line in Coconut source)
from prelude.Servant import NetstringFraming  #26 (line in Coconut source)
from prelude.Servant import NewlineFraming  #26 (line in Coconut source)
from prelude.Servant import Optional  #26 (line in Coconut source)
from prelude.Servant import Post  #26 (line in Coconut source)
from prelude.Servant import PostCreated  #26 (line in Coconut source)
from prelude.Servant import QueryFlag  #26 (line in Coconut source)
from prelude.Servant import QueryParam  #26 (line in Coconut source)
from prelude.Servant import QueryParam_  #26 (line in Coconut source)
from prelude.Servant import QueryParams  #26 (line in Coconut source)
from prelude.Servant import QueryString  #26 (line in Coconut source)
from prelude.Servant import Raw  #26 (line in Coconut source)
from prelude.Servant import RemoteHost  #26 (line in Coconut source)
from prelude.Servant import ReqBody  #26 (line in Coconut source)
from prelude.Servant import ReqBody_  #26 (line in Coconut source)
from prelude.Servant import Required  #26 (line in Coconut source)
from prelude.Servant import Resource  #26 (line in Coconut source)
from prelude.Servant import StreamBody  #26 (line in Coconut source)
from prelude.Servant import StreamGet  #26 (line in Coconut source)
from prelude.Servant import Summary  #26 (line in Coconut source)
from prelude.Servant import UVerb  #26 (line in Coconut source)
from prelude.Servant import WithHeaders  #26 (line in Coconut source)
from prelude.Servant import WithNamedContext  #26 (line in Coconut source)
from prelude.Servant import WithResource  #26 (line in Coconut source)
from prelude.Servant import WithStatus  #26 (line in Coconut source)
from prelude.Servant import emptyServer  #26 (line in Coconut source)
from prelude.Servant import err400  #26 (line in Coconut source)
from prelude.Servant import err403  #26 (line in Coconut source)
from prelude.Servant import err404  #26 (line in Coconut source)
from prelude.Servant import hoistServer  #26 (line in Coconut source)
from prelude.Servant import layout  #26 (line in Coconut source)
from prelude.Servant import throwError  #26 (line in Coconut source)
from prelude.Servant import HeaderValue  #26 (line in Coconut source)
from prelude.Servant import MissingHeader  #26 (line in Coconut source)
from prelude.Servant.Client import BaseUrl  #99 (line in Coconut source)
from prelude.Servant.Client import ClientEnv  #99 (line in Coconut source)
from prelude.Servant.Client import ClientM  #99 (line in Coconut source)
from prelude.Servant.Client import DecodeFailure  #99 (line in Coconut source)
from prelude.Servant.Client import FailureResponse  #99 (line in Coconut source)
from prelude.Servant.Client import Http  #99 (line in Coconut source)
from prelude.Servant.Client import Https  #99 (line in Coconut source)
from prelude.Servant.Client import UnsupportedContentType  #99 (line in Coconut source)
from prelude.Servant.Client import client  #99 (line in Coconut source)
from prelude.Servant.Client import hoistClient  #99 (line in Coconut source)
from prelude.Servant.Client import mkAuthenticatedRequest  #99 (line in Coconut source)
from prelude.Servant.Client import mkClientEnv  #99 (line in Coconut source)
from prelude.Servant.Client import parseBaseUrl  #99 (line in Coconut source)
from prelude.Servant.Client import runClientM  #99 (line in Coconut source)
from prelude.Servant.Client import showBaseUrl  #99 (line in Coconut source)
import prelude.Servant.Client as Client  #116 (line in Coconut source)
from prelude.Servant.Links import Link  #117 (line in Coconut source)
from prelude.Servant.Links import SingleParam  #117 (line in Coconut source)
from prelude.Servant.Server import Check  #118 (line in Coconut source)
from prelude.Servant.Server import Fail  #118 (line in Coconut source)
from prelude.Servant.Server import Matched  #118 (line in Coconut source)
from prelude.Servant.Server import ParamStage  #118 (line in Coconut source)
from prelude.Servant.Server import RouteResult  #118 (line in Coconut source)
from prelude.Servant.API import Combinator  #119 (line in Coconut source)
from prelude.tests.helpers import raised  #120 (line in Coconut source)
from prelude.Web.HttpApiData import toUrlPiece  #121 (line in Coconut source)


class User(_coconut.NamedTuple("User", [("id", 'int'), ("name", 'str')])):  #124 (line in Coconut source)
    __slots__ = ()  #124 (line in Coconut source)
    _coconut_is_data = True  #124 (line in Coconut source)
    __match_args__ = ('id', 'name')  #124 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #124 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #124 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #124 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #124 (line in Coconut source)
    def __eq__(self, other):  #124 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #124 (line in Coconut source)
    def __hash__(self):  #124 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #124 (line in Coconut source)
    if not TYPE_CHECKING:  #124 (line in Coconut source)
        id: int  #124 (line in Coconut source)
        name: str  #124 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #124 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #124 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #124 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #124 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #124 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (id, name,) = _coconut.data_field_getters(2)  #124 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #124 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('id', 'name'))  #124 (line in Coconut source)


if TYPE_CHECKING:  #127 (line in Coconut source)
    Users = _coconut.TypeAliasType("Users", '_coconut.typing.Sequence[User]')  # type: _coconut.typing.TypeAlias  #127 (line in Coconut source)
else:  #127 (line in Coconut source)
    Users = _coconut_type_alias('Users', '_coconut.typing.Sequence[User]', _coconut.globals())  #127 (line in Coconut source)


# The types that a checker finds for all of these are part of the test.

getUsers = "users" / QueryParam("min", int) / Get([JSON,], Users)  #131 (line in Coconut source)
getUser = "users" / Capture("id", int) / Get([JSON,], User)  #132 (line in Coconut source)
addUser = "users" / ReqBody([JSON,], User) / PostCreated([JSON,], User)  #133 (line in Coconut source)
removeUser = "users" / Capture("id", int) / Header("X-Reason", str) / DeleteNoContent  #134 (line in Coconut source)
api = getUsers | getUser | addUser | removeUser  #135 (line in Coconut source)

ada = User(1, "Ada")  #137 (line in Coconut source)
grace = User(2, "Grace")  #138 (line in Coconut source)
users: T.Dict[int, User] = {1: ada, 2: grace}  #139 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #139 (line in Coconut source)


@do  #142 (line in Coconut source)
@_coconut_lazy_annotated  #143 (line in Coconut source)
async def listed(least: Maybe[int]) -> Handler[Users]:  #143 (line in Coconut source)
    return return_([user for user in users.values() if user.id >= fromMaybe(0, least)])  #144 (line in Coconut source)



@_coconut_tco  #147 (line in Coconut source)
def found(uid: int) -> Handler[User]:  #147 (line in Coconut source)
    if uid in users:  #149 (line in Coconut source)
        return _coconut_tail_call_of(return_)(users[uid])  #148 (line in Coconut source)
    return _coconut_tail_call_of(throwError)(err404._replace(errBody=b"nobody"))  #150 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(found)  #147 (line in Coconut source)


@_coconut_tco  #154 (line in Coconut source)
def added(user: User) -> Handler[User]:  #154 (line in Coconut source)
    return _coconut_tail_call_of(return_)(user._replace(name=user.name.title()))  #154 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(added)  #154 (line in Coconut source)


@_coconut_tco  #157 (line in Coconut source)
def removed(uid: int, why: Maybe[str]) -> Handler[NoContent]:  #157 (line in Coconut source)
    if why == Just("left"):  #158 (line in Coconut source)
        return _coconut_tail_call_of(return_)(NoContent())  #158 (line in Coconut source)
    return _coconut_tail_call_of(throwError)(err403)  #158 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(removed)  #157 (line in Coconut source)


app: Application = serve(api, (listed, found, added, removed))  #161 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #161 (line in Coconut source)


@_coconut_tco  #164 (line in Coconut source)
def fetch(  #164 (line in Coconut source)
    app: Application,  #165 (line in Coconut source)
    path: str,  #166 (line in Coconut source)
    method: str="GET",  #167 (line in Coconut source)
    body: bytes=b"",  #168 (line in Coconut source)
    headers: _coconut.typing.Sequence[(_coconut.typing.Tuple[str, str])]=()  #169 (line in Coconut source)
    ) -> SResponse:  #170 (line in Coconut source)
    """What an application answers, without a server for it."""  #171 (line in Coconut source)
    req = setPath(defaultRequest._replace(  #172 (line in Coconut source)
        requestMethod=method.encode(),  #173 (line in Coconut source)
        requestHeaders=[(mk(name.encode()), value.encode()) for name, value in headers]),  #174 (line in Coconut source)
        path)  #175 (line in Coconut source)
    return _coconut_tail_call_of(unIO)(runSession(srequest(SRequest(req, body)), app))  #176 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fetch)  #164 (line in Coconut source)


def said(  #179 (line in Coconut source)
    app: Application,  #180 (line in Coconut source)
    path: str,  #181 (line in Coconut source)
    method: str="GET",  #182 (line in Coconut source)
    body: bytes=b"",  #183 (line in Coconut source)
    headers: _coconut.typing.Sequence[(_coconut.typing.Tuple[str, str])]=()) -> (  #184 (line in Coconut source)
    _coconut.typing.Tuple[int, bytes]):  #185 (line in Coconut source)
    _coconut_where_res_0 = fetch(app, path, method, body, headers)  #187 (line in Coconut source)


    return (_coconut_where_res_0.simpleStatus.statusCode, _coconut_where_res_0.simpleBody)  #186 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(said)  #179 (line in Coconut source)


json = ("Content-Type", "application/json")  #190 (line in Coconut source)


def test_routes() -> None:  #193 (line in Coconut source)
    assert said(app, "/users") == (  #194 (line in Coconut source)
        200, b'[{"id":1,"name":"Ada"},{"id":2,"name":"Grace"}]')  #195 (line in Coconut source)
    assert said(app, "/users/?min=2") == (200, b'[{"id":2,"name":"Grace"}]')  #197 (line in Coconut source)
    assert said(app, "/users/1") == (200, b'{"id":1,"name":"Ada"}')  #198 (line in Coconut source)
    assert said(app, "/users/7") == (404, b"nobody")  #199 (line in Coconut source)
    assert said(app, "/users", "POST", b'{"id":3,"name":"alan"}', [json,]) == (  #200 (line in Coconut source)
        201, b'{"id":3,"name":"Alan"}')  #201 (line in Coconut source)
    assert said(app, "/users/1", "DELETE", headers=[("X-Reason", "left"),]) == (204, b"")  #203 (line in Coconut source)
    assert said(app, "/users/1", "DELETE")[0] == 403  #204 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_routes)  #193 (line in Coconut source)


def test_errors() -> None:  #207 (line in Coconut source)
    assert said(app, "/")[0] == 404  #208 (line in Coconut source)
    assert said(app, "/users/1/2")[0] == 404  #209 (line in Coconut source)
    assert said(app, "/users/ada")[0] == 400  #210 (line in Coconut source)
    assert said(app, "/users", "PATCH")[0] == 405  #211 (line in Coconut source)
    assert said(app, "/users/1", "PUT")[0] == 405  #212 (line in Coconut source)
    assert said(app, "/users?min=x") == (  #213 (line in Coconut source)
        400,  #214 (line in Coconut source)
        b"Error parsing query parameter min failed: could not parse: `x' (input does not start with a digit)")  #215 (line in Coconut source)
    assert said(app, "/users", headers=[("Accept", "text/html"),])[0] == 406  #217 (line in Coconut source)
    assert said(app, "/users", "POST", b"{}", [("Content-Type", "text/plain"),])[0] == 415  #218 (line in Coconut source)
    assert said(app, "/users", "POST", b"{", [json,])[0] == 400  #219 (line in Coconut source)
    # the method is looked at before the body
    assert said(app, "/users/1", "POST", b"{", [json,])[0] == 405  #221 (line in Coconut source)
    assert said(app, "/users", "HEAD") == (200, b"")  #222 (line in Coconut source)
    assert fetch(app, "/users").simpleHeaders == [  #223 (line in Coconut source)
        (mk(b"Content-Type"), b"application/json;charset=utf-8"),]  #224 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_errors)  #207 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #228 (line in Coconut source)

@_coconut_tco  #228 (line in Coconut source)
def handling(x: _coconut_typevar_A_0) -> Handler[_coconut_typevar_A_0]:  #228 (line in Coconut source)
    return _coconut_tail_call_of(return_)(x)  #228 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(handling)  #228 (line in Coconut source)


def test_request_parts() -> None:  #231 (line in Coconut source)
    parts = (  #232 (line in Coconut source)
        "all" / CaptureAll("xs", int) / Get([JSON,], T.List[int])  #233 (line in Coconut source)
        | "params" / QueryParams("x", int) / Get([JSON,], T.List[int])  #234 (line in Coconut source)
        | "flag" / QueryFlag("on") / Get([JSON,], bool)  #235 (line in Coconut source)
        | "query" / QueryString() / Get([PlainText,], str)  #236 (line in Coconut source)
        | "required" / QueryParam_([Required,], "x", int) / Get([JSON,], int)  #237 (line in Coconut source)
        | "lenient" / QueryParam_([Optional, Lenient], "x", int) / Get([JSON,], bool)  #238 (line in Coconut source)
        | "lenient" / Capture_([Lenient,], "x", int) / Get([JSON,], bool)  #239 (line in Coconut source)
        | "header" / Header_([Required,], "X-Num", int) / Get([JSON,], int)  #240 (line in Coconut source)
        | "body" / ReqBody_([Lenient,], [JSON, FormUrlEncoded], User) / Post(  #241 (line in Coconut source)
            [PlainText,], str)  #242 (line in Coconut source)
        | "about" / Summary("What it is") / Description("...") / HttpVersion() / IsSecure() / RemoteHost() / Get(  #244 (line in Coconut source)
            [PlainText,], str)  #245 (line in Coconut source)
        | "host" / Host("a.com") / Get([PlainText,], str))  #247 (line in Coconut source)
    app = serve(parts, (  #249 (line in Coconut source)
        lambda xs: handling(list(xs)),  #250 (line in Coconut source)
        lambda xs: handling(list(xs)),  #251 (line in Coconut source)
        handling,  #252 (line in Coconut source)
        lambda query: handling(repr(query)),  #253 (line in Coconut source)
        handling,  #254 (line in Coconut source)
        lambda x: handling(  #255 (line in Coconut source)
            x == Just(Left("could not parse: `a' (input does not start with a digit)"))),  #256 (line in Coconut source)
        lambda x: handling((isinstance)(x, Left)),  #258 (line in Coconut source)
        handling,  #259 (line in Coconut source)
        lambda user: handling(user.x.name if (isinstance)(user, Right) else "bad"),  #260 (line in Coconut source)
        lambda version, secure, host: handling(f"{version.httpMajor} {secure}"),  #261 (line in Coconut source)
        lambda: handling("a")))  #262 (line in Coconut source)
    assert said(app, "/all/1/2/3") == (200, b"[1,2,3]")  #264 (line in Coconut source)
    assert said(app, "/all") == (200, b"[]")  #265 (line in Coconut source)
    assert said(app, "/all/1/b")[0] == 400  #266 (line in Coconut source)
    assert said(app, "/params?x=1&x[]=2") == (200, b"[1,2]")  #267 (line in Coconut source)
    assert said(app, "/params?x=1&x=b")[0] == 400  #268 (line in Coconut source)
    assert [said(app, "/flag" + q)[1] for q in ("", "?on", "?on=true", "?on=0")] == [  #269 (line in Coconut source)
        b"false", b"true", b"true", b"false"]  #270 (line in Coconut source)
    assert said(app, "/query?a=1&b")[1] == b"[(b'a', Just(x=b'1')), (b'b', Nothing())]"  #272 (line in Coconut source)
    assert said(app, "/required?x=3") == (200, b"3")  #273 (line in Coconut source)
    assert said(app, "/required") == (400, b"Query parameter x is required")  #274 (line in Coconut source)
    assert said(app, "/lenient?x=a") == (200, b"true")  #275 (line in Coconut source)
    assert said(app, "/lenient/a") == (200, b"true")  #276 (line in Coconut source)
    assert said(app, "/header", headers=[("X-Num", "4"),]) == (200, b"4")  #277 (line in Coconut source)
    assert (  #278 (line in Coconut source)
        said(app, "/header", headers=[("X-Num", "b"),])[1]  #279 (line in Coconut source)
        == b"Error parsing header X-Num failed: could not parse: `b' (input does not start with a digit)")  #280 (line in Coconut source)
    assert said(app, "/header") == (400, b"Header X-Num is required")  #282 (line in Coconut source)
    assert said(app, "/body", "POST", b"id=1&name=Ada", [("Content-Type", "application/x-www-form-urlencoded"),]) == (  #283 (line in Coconut source)
        200, b"Ada")  #284 (line in Coconut source)
    assert said(app, "/body", "POST", b"nope", [json,]) == (200, b"bad")  #286 (line in Coconut source)
    assert said(app, "/about") == (200, b"1 False")  #287 (line in Coconut source)
    assert said(app, "/host")[0] == 400  #288 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_request_parts)  #231 (line in Coconut source)


def test_response_headers() -> None:  #291 (line in Coconut source)
    counted = (  #292 (line in Coconut source)
        "n"  #293 (line in Coconut source)
        / Capture("n", int)  #294 (line in Coconut source)
        / Get([JSON,], WithHeaders([Header("X-Total", int), Header("X-Next", str)], int)))  #295 (line in Coconut source)
    app = serve(counted, lambda n: handling(addHeader(n * 2, noHeader(n))))  #297 (line in Coconut source)
    res = fetch(app, "/n/4")  #298 (line in Coconut source)
    assert (res.simpleBody, dict(res.simpleHeaders)[mk(b"x-total")]) == (b"4", b"8")  #299 (line in Coconut source)
    assert mk(b"x-next") not in dict(res.simpleHeaders)  #300 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_response_headers)  #291 (line in Coconut source)


def test_auth() -> None:  #303 (line in Coconut source)
    @_coconut_tco  #304 (line in Coconut source)
    def check(login: BasicAuthData) -> IO[BasicAuthResult[User]]:  #304 (line in Coconut source)
        return _coconut_tail_call_of(IO)(lambda: (  #304 (line in Coconut source)
            NoSuchUser() if login.basicAuthUsername != b"ada"  #305 (line in Coconut source)
            else Authorized(ada) if login.basicAuthPassword == b"pw" else Unauthorized()))  #306 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(check, None, lambda: {"BasicAuthData": lambda: BasicAuthData, "IO": lambda: IO, "BasicAuthResult": lambda: BasicAuthResult, "User": lambda: User})  #304 (line in Coconut source)


    secret = (  #309 (line in Coconut source)
        "secret" / BasicAuth("here", User) / Get([PlainText,], str)  #310 (line in Coconut source)
        | "token" / AuthProtect("token", User) / Get([PlainText,], str)  #311 (line in Coconut source)
        | "inner" / WithNamedContext("strict") / BasicAuth("there", User) / Get(  #312 (line in Coconut source)
            [PlainText,], str))  #313 (line in Coconut source)
    byToken = AuthHandler(  #316 (line in Coconut source)
        lambda req: handling(grace) if dict(req.requestHeaders).get(  #317 (line in Coconut source)
            mk(b"token")  #318 (line in Coconut source)
        ) == b"t" else throwError(err403))  #319 (line in Coconut source)
    app = serveWithContext(  #321 (line in Coconut source)
        secret, [  #322 (line in Coconut source)
            BasicAuthCheck(check),  #324 (line in Coconut source)
            byToken,  #325 (line in Coconut source)
            NamedContext("strict", [BasicAuthCheck(const(IO.__pure__(Unauthorized()))),])], (  #326 (line in Coconut source)
            lambda user: handling(user.name),  #329 (line in Coconut source)
            lambda user: handling(user.name),  #330 (line in Coconut source)
            lambda user: handling(user.name)))  #331 (line in Coconut source)
    right = ("Authorization", "Basic YWRhOnB3")  #334 (line in Coconut source)
    wrong = ("Authorization", "Basic YWRhOng=")  #335 (line in Coconut source)
    assert said(app, "/secret", headers=[right,]) == (200, b"Ada")  #336 (line in Coconut source)
    assert said(app, "/secret", headers=[wrong,])[0] == 403  #337 (line in Coconut source)
    asked = fetch(app, "/secret")  #338 (line in Coconut source)
    assert (asked.simpleStatus.statusCode, dict(asked.simpleHeaders)[mk(b"WWW-Authenticate")]) == (  #339 (line in Coconut source)
        401, b'Basic realm="here"')  #340 (line in Coconut source)
    assert said(app, "/token", headers=[("token", "t"),]) == (200, b"Grace")  #342 (line in Coconut source)
    assert said(app, "/token")[0] == 403  #343 (line in Coconut source)
    assert said(app, "/inner", headers=[right,])[0] == 403  #344 (line in Coconut source)
    missing = raised(lambda: serveWithContext(secret, [], (error, error, error)))  #345 (line in Coconut source)
    assert type(missing) is LookupError and "BasicAuthCheck" in str(missing)  #346 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_auth)  #303 (line in Coconut source)


def error(_: T.Any) -> T.Any:  #349 (line in Coconut source)
    raise AssertionError  #350 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(error)  #349 (line in Coconut source)


def test_context() -> None:  #353 (line in Coconut source)
    log = unIO(newIORef([]))  #354 (line in Coconut source)
    opened = mkAcquire(IO.__pure__("db"), lambda x: modifyIORef(log, lambda xs: [*xs, x]))  #355 (line in Coconut source)
    api = "db" / WithResource(str) / QueryParam("fail", bool) / Get([PlainText,], str)  #356 (line in Coconut source)
    app = serveWithContext(api, [  #357 (line in Coconut source)
        Resource(str, opened),  #358 (line in Coconut source)
        ErrorFormatters(  #359 (line in Coconut source)
            urlParseErrorFormatter=lambda _, _req, message: err400._replace(  #360 (line in Coconut source)
                errBody=b"custom"))]  #361 (line in Coconut source)
        , lambda db, fail: throwError(err404) if fail == Just(True) else handling(db + "!"))  #364 (line in Coconut source)
    assert said(app, "/db") == (200, b"db!")  #365 (line in Coconut source)
    assert said(app, "/db?fail=true")[0] == 404  #366 (line in Coconut source)
    assert said(app, "/db?fail=x") == (400, b"custom")  #367 (line in Coconut source)
    assert unIO(readIORef(log)) == ["db",] * 3  #368 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_context)  #353 (line in Coconut source)


def test_raw_and_nested() -> None:  #371 (line in Coconut source)
    raw: Application = lambda req, respond: respond(  #372 (line in Coconut source)
        responseLBS(status200, [], "/".join(req.pathInfo).encode()))  #373 (line in Coconut source)
    inner = Get([JSON,], int) | "next" / Get([JSON,], int)  #375 (line in Coconut source)
    api = "n" / Capture("n", int) / inner | "files" / Raw() | "none" / EmptyAPI()  #376 (line in Coconut source)
    app = serve(api, (lambda n: (lambda: handling(n), lambda: handling(n + 1)), raw, emptyServer))  #377 (line in Coconut source)
    assert [said(app, path) for path in ("/n/3", "/n/3/next", "/files/a/b", "/none")] == [  #378 (line in Coconut source)
        (200, b"3"), (200, b"4"), (200, b"a/b"), (404, b"")]  #379 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_raw_and_nested)  #371 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #383 (line in Coconut source)
if TYPE_CHECKING:  #383 (line in Coconut source)
    App = _coconut.TypeAliasType("App", 'ReaderT[int, T.Any, _coconut_typevar_A_1]', type_params=(_coconut_typevar_A_1,))  # type: _coconut.typing.TypeAlias  #383 (line in Coconut source)
else:  #383 (line in Coconut source)
    App = _coconut_type_alias('App', 'ReaderT[int, T.Any, _coconut_typevar_A_1]', _coconut.globals(), None, None, (_coconut_typevar_A_1,))  #383 (line in Coconut source)



def test_hoist() -> None:  #386 (line in Coconut source)
    @_coconut_tco  #387 (line in Coconut source)
    def scaled(n: int) -> App[int]:  #387 (line in Coconut source)
        return _coconut_tail_call_of(asks)(_coconut_partial((_coconut.operator.mul), n))  #387 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(scaled, None, lambda: {"int": lambda: int, "App": lambda: App})  #387 (line in Coconut source)


    api = "x" / Capture("n", int) / Get([JSON,], int) | Get([JSON,], int)  #389 (line in Coconut source)
    app = serve(api, hoistServer(api, lambda m: runReaderT(m, 10), (scaled, lambda: scaled(1))))  #390 (line in Coconut source)
    assert (said(app, "/x/4"), said(app, "/")) == ((200, b"40"), (200, b"10"))  #391 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_hoist)  #386 (line in Coconut source)


class People():  #394 (line in Coconut source)
    """The routes of a service, by name."""  #395 (line in Coconut source)
    every = Get([JSON,], Users)  #396 (line in Coconut source)
    one = Capture("id", int) / Get([JSON,], User)  #397 (line in Coconut source)


class handlers():  #400 (line in Coconut source)
    """What does them."""  #401 (line in Coconut source)

    @staticmethod  #403 (line in Coconut source)
    @_coconut_tco  #404 (line in Coconut source)
    def every() -> Handler[Users]:  #404 (line in Coconut source)
        return _coconut_tail_call_of(handling)([ada, grace])  #404 (line in Coconut source)


    @staticmethod  #406 (line in Coconut source)
    @_coconut_tco  #407 (line in Coconut source)
    def one(uid: int) -> Handler[User]:  #407 (line in Coconut source)
        return _coconut_tail_call_of(found)(uid)  #407 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #407 (line in Coconut source)

named = "people" / NamedRoutes(People)  #410 (line in Coconut source)


def test_named_routes() -> None:  #413 (line in Coconut source)
    app = serve(named, handlers)  #414 (line in Coconut source)
    assert said(app, "/people/2") == (200, b'{"id":2,"name":"Grace"}')  #415 (line in Coconut source)
    assert said(app, "/people")[1].count(b"id") == 2  #416 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_named_routes)  #413 (line in Coconut source)


def test_layout() -> None:  #419 (line in Coconut source)
    assert layout(getUser | addUser | "a/b" / Raw() | "a" / CaptureAll("xs", str) / Get([JSON,], int)) == """/
├─ a/
│  ├─ b/
│  │  └─ <raw>
│  ┆
│  └─ <xs::[str]>/
│     └─•
└─ users/
   ├─ <id::int>/
   │  └─•
   ┆
   └─•
"""  #432 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_layout)  #419 (line in Coconut source)


def test_links() -> None:  #435 (line in Coconut source)
    assert toUrlPiece(safeLink(api, getUser)(3)) == "users/3"  #436 (line in Coconut source)
    assert toUrlPiece(safeLink(api, getUsers)(Just(2))) == "users?min=2"  #437 (line in Coconut source)
    assert toUrlPiece(safeLink(api, getUsers)(nothing)) == "users"  #438 (line in Coconut source)
    assert type(raised(lambda: safeLink(api, "users" / Get([JSON,], int)))) is ValueError  #439 (line in Coconut source)
    mixed = (  #440 (line in Coconut source)
        "a b" / CaptureAll("xs", str) / QueryFlag("f") / QueryParams(  #441 (line in Coconut source)
            "q", str  #442 (line in Coconut source)
        ) / Fragment(int) / Get([JSON,], int)  #443 (line in Coconut source)
        | "z" / Get([JSON,], int))  #444 (line in Coconut source)
    first, second = allLinks(mixed)  #446 (line in Coconut source)
    assert (  #447 (line in Coconut source)
        toUrlPiece((first(["x/y", "z"], True, ["1", "&"], 7)))  #448 (line in Coconut source)
        == "a%20b/x%2Fy/z?f&q[]=1&q[]=%26#7")  #449 (line in Coconut source)
    assert toUrlPiece(second) == "z"  #451 (line in Coconut source)
    assert toUrlPiece(allLinks(named).one(4)) == "people/4"  #452 (line in Coconut source)


# Clients:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_links)  #435 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #458 (line in Coconut source)

@_coconut_tco  #459 (line in Coconut source)
def running(app: Application, use: _coconut.typing.Callable[[ClientEnv], IO[_coconut_typevar_A_2]]) -> _coconut_typevar_A_2:  #458 (line in Coconut source)
    """Does something with a server that's running, on a real connection."""  #459 (line in Coconut source)
    manager = unIO(newManager(defaultManagerSettings))  #460 (line in Coconut source)
    return _coconut_tail_call_of(unIO)(withApplication(  #461 (line in Coconut source)
        IO.__pure__(app),  #462 (line in Coconut source)
        lambda port: use(mkClientEnv(manager, BaseUrl(Http(), "127.0.0.1", port)))))  #463 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(running)  #458 (line in Coconut source)


def test_client() -> None:  #467 (line in Coconut source)
    askUsers, askUser, askAdd, askRemove = client(api)  #468 (line in Coconut source)

    @do  #470 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"ClientM": lambda: not TYPE_CHECKING and ClientM, "_coconut": lambda: not TYPE_CHECKING and _coconut, "Users": lambda: not TYPE_CHECKING and Users, "User": lambda: not TYPE_CHECKING and User})  #471 (line in Coconut source)
    async def session() -> ClientM[(_coconut.typing.Tuple[Users, User, User])]:  #471 (line in Coconut source)
        some = await askUsers(Just(2))  #472 (line in Coconut source)
        one = await askUser(some[0].id)  #473 (line in Coconut source)
        new = await askAdd(one._replace(name="alan"))  #474 (line in Coconut source)
        await askRemove(1, Just("left"))  #475 (line in Coconut source)
        return return_((some, one, new))  #476 (line in Coconut source)


    assert running(app, lambda env: runClientM(session(), env)) == Right(  #478 (line in Coconut source)
        ([grace,], grace, User(2, "Alan")))  #479 (line in Coconut source)
    failed = running(app, lambda env: runClientM(askUser(9), env))  #481 (line in Coconut source)
    _coconut_case_match_to_0 = failed  #482 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #483 (line in Coconut source)
    if TYPE_CHECKING:  #483 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #483 (line in Coconut source)
        _coconut_match_set_name_req = _coconut.unmatched  #483 (line in Coconut source)
        _coconut_match_set_name_res = _coconut.unmatched  #483 (line in Coconut source)
        req = _coconut.unmatched  #483 (line in Coconut source)
        res = _coconut.unmatched  #483 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #483 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, Left, 'Left', 1)  # type: _coconut_matched_fields  #483 (line in Coconut source)
        if _coconut_match_temp_0 is not None:  #483 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_match_temp_0[0]  #483 (line in Coconut source)
            if _coconut.isinstance(_coconut_match_temp_1, FailureResponse if TYPE_CHECKING or _coconut_type(FailureResponse) is _coconut_type else _coconut_checkable(FailureResponse)):  #483 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_fields(_coconut_match_temp_1, FailureResponse, 'FailureResponse', 2)  # type: _coconut_matched_fields  #483 (line in Coconut source)
                if _coconut_match_temp_2 is not None:  #483 (line in Coconut source)
                    _coconut_match_set_name_req = _coconut_match_temp_2[0]  #483 (line in Coconut source)
                    _coconut_match_set_name_res = _coconut_match_temp_2[1]  #483 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #483 (line in Coconut source)
    if _coconut_case_match_check_0:  #483 (line in Coconut source)
        req = _coconut_match_set_name_req  #483 (line in Coconut source)
        res = _coconut_match_set_name_res  #483 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #483 (line in Coconut source)
        if TYPE_CHECKING:  #483 (line in Coconut source)
            assert _coconut.isinstance(failed, Left)  #483 (line in Coconut source)
        assert (req.requestPath, res.responseStatusCode.statusCode, res.responseBody) == (  #484 (line in Coconut source)
            b"/users/9", 404, b"nobody")  #485 (line in Coconut source)
    else:  #487 (line in Coconut source)
        if TYPE_CHECKING:  #487 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #487 (line in Coconut source)
        other = _coconut_case_match_to_0  #487 (line in Coconut source)
        raise AssertionError(other)  #488 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_client)  #467 (line in Coconut source)


def test_client_errors() -> None:  #491 (line in Coconut source)
    wrong = "users" / Get([JSON,], int) | "users" / Get([PlainText,], str)  #492 (line in Coconut source)
    asNumber, asText = client(wrong)  #493 (line in Coconut source)
    assert (isinstance)(running(app, lambda env: runClientM(asNumber(), env)).x, DecodeFailure)  #494 (line in Coconut source)
    assert (isinstance)(running(app, lambda env: runClientM(asText(), env)).x, FailureResponse)  #495 (line in Coconut source)
    plain = "users" / Get([JSON,], str)  #496 (line in Coconut source)
    html = serve("users" / Get([PlainText,], str), lambda: handling("hi"))  #497 (line in Coconut source)
    lying: Application = lambda req, respond: respond(  #498 (line in Coconut source)
        responseLBS(status200, [(mk(b"Content-Type"), b"text/html"),], b"hi"))  #499 (line in Coconut source)
    assert (  #501 (line in Coconut source)
        (isinstance)(  #503 (line in Coconut source)
        running(lying, lambda env: runClientM(client(plain)(), env)).x,  #502 (line in Coconut source)
        UnsupportedContentType))  #503 (line in Coconut source)
    assert (  #505 (line in Coconut source)
        (isinstance)(  #507 (line in Coconut source)
        running(html, lambda env: runClientM(client(plain)(), env)).x,  #506 (line in Coconut source)
        FailureResponse))  #507 (line in Coconut source)
    manager = unIO(newManager(defaultManagerSettings))  #509 (line in Coconut source)
    nowhere = mkClientEnv(manager, BaseUrl(Http(), "127.0.0.1", 1))  #510 (line in Coconut source)
    assert (isinstance)(unIO(runClientM(asText(), nowhere)).x, Client.ConnectionError)  #511 (line in Coconut source)
    unknown: T.Any = client(api)[1]  #512 (line in Coconut source)
    assert type(raised(lambda: unknown())) is TypeError  #513 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_client_errors)  #491 (line in Coconut source)


if TYPE_CHECKING:  #516 (line in Coconut source)
    Flags = _coconut.TypeAliasType("Flags", '(_coconut.typing.Tuple[bool, T.List[int]])')  # type: _coconut.typing.TypeAlias  #516 (line in Coconut source)
else:  #516 (line in Coconut source)
    Flags = _coconut_type_alias('Flags', '(_coconut.typing.Tuple[bool, T.List[int]])', _coconut.globals())  #516 (line in Coconut source)



def test_client_parts() -> None:  #519 (line in Coconut source)
    parts = (  #520 (line in Coconut source)
        "echo" / CaptureAll("xs", str) / QueryString() / Get([PlainText,], str)  #521 (line in Coconut source)
        | "flags" / QueryFlag("on") / QueryParams("x", int) / Get([JSON,], Flags)  #522 (line in Coconut source)
        | "auth" / BasicAuth("r", bytes) / Get([OctetStream,], bytes)  #523 (line in Coconut source)
        | "token" / AuthProtect("t", str) / Get([PlainText,], str)  #524 (line in Coconut source)
        | "counted" / Get(  #525 (line in Coconut source)
            [JSON,], WithHeaders([Header("X-Total", int), Header("X-Next", str)], int))  #526 (line in Coconut source)
        | "raw" / Raw()  #528 (line in Coconut source)
        | "either" / Capture("n", int) / UVerb(GET(), [JSON,], {200: int, 404: str}))  #529 (line in Coconut source)
    app = serveWithContext(parts, [  #531 (line in Coconut source)
        BasicAuthCheck(lambda login: IO.__pure__(Authorized(login.basicAuthPassword))),  #532 (line in Coconut source)
        AuthHandler(lambda req: handling(dict(req.requestHeaders)[mk(b"token")].decode()))], (  #533 (line in Coconut source)
        lambda xs, query: handling(f"{list(xs)} {query}"),  #535 (line in Coconut source)
        lambda on, xs: handling((on, list(xs))),  #536 (line in Coconut source)
        handling,  #537 (line in Coconut source)
        handling,  #538 (line in Coconut source)
        lambda: handling(addHeader(5, noHeader(1))),  #539 (line in Coconut source)
        lambda req, respond: respond(responseLBS(status200, [], req.requestMethod)),  #540 (line in Coconut source)
        lambda n: handling(WithStatus(200, n) if n else WithStatus(404, "none"))))  #541 (line in Coconut source)
    echo, flags, auth, token, counted, raw, either_ = client(parts)  #543 (line in Coconut source)

    @do  #545 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"ClientM": lambda: not TYPE_CHECKING and ClientM, "T": lambda: not TYPE_CHECKING and T})  #546 (line in Coconut source)
    async def session() -> ClientM[T.Any]:  #546 (line in Coconut source)
        echoed = await echo(["a b", "c/d", "é"], [(b"k", Just(b"&=")), (b"z", nothing)])  #547 (line in Coconut source)
        flagged = await flags(True, [1, 2])  #548 (line in Coconut source)
        password = await auth(BasicAuthData(b"me", b"p:w"))  #549 (line in Coconut source)
        named = await token(  #550 (line in Coconut source)
            mkAuthenticatedRequest("tok", lambda t, req: Client.addHeader("token", t, req)))  #551 (line in Coconut source)
        total = await counted()  #553 (line in Coconut source)
        method = await raw(b"PATCH")  #554 (line in Coconut source)
        good = await either_(3)  #555 (line in Coconut source)
        bad = await either_(0)  #556 (line in Coconut source)
        return return_((  #557 (line in Coconut source)
            echoed,  #558 (line in Coconut source)
            flagged,  #559 (line in Coconut source)
            password,  #560 (line in Coconut source)
            named,  #561 (line in Coconut source)
            total.getResponse,  #562 (line in Coconut source)
            total.getHeadersHList,  #563 (line in Coconut source)
            method.responseBody,  #564 (line in Coconut source)
            good,  #565 (line in Coconut source)
            bad))  #566 (line in Coconut source)


    assert running(app, lambda env: runClientM(session(), env)) == Right((  #569 (line in Coconut source)
        "['a b', 'c/d', 'é'] [(b'k', Just(x=b'&=')), (b'z', Nothing())]",  #570 (line in Coconut source)
        (True, [1, 2]),  #571 (line in Coconut source)
        b"p:w",  #572 (line in Coconut source)
        "tok",  #573 (line in Coconut source)
        1,  #574 (line in Coconut source)
        (HeaderValue(5), MissingHeader()),  #575 (line in Coconut source)
        b"PATCH",  #576 (line in Coconut source)
        WithStatus(200, 3),  #577 (line in Coconut source)
        WithStatus(404, "none")))  #578 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_client_parts)  #519 (line in Coconut source)


@pytest.mark.parametrize("framing", [NewlineFraming, NetstringFraming])  #582 (line in Coconut source)
@_coconut_lazy_annotated  #583 (line in Coconut source)
def test_streams(framing: T.Any) -> None:  #583 (line in Coconut source)
    streams = (  #584 (line in Coconut source)
        "numbers" / Capture("n", int) / StreamGet(framing, JSON, int)  #585 (line in Coconut source)
        | "sum" / StreamBody(framing, JSON, int) / Post([JSON,], int))  #586 (line in Coconut source)

    @do  #589 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"Source": lambda: not TYPE_CHECKING and Source, "int": lambda: not TYPE_CHECKING and int, "Handler": lambda: not TYPE_CHECKING and Handler})  #590 (line in Coconut source)
    async def total(xs: Source[int]) -> Handler[int]:  #590 (line in Coconut source)
        got = await liftIO(runConduitRes(fuse(xs, sinkList)))  #591 (line in Coconut source)
        return return_(sum(got))  #592 (line in Coconut source)


    app = serve(streams, (lambda n: handling(yieldMany(range(n))), total))  #594 (line in Coconut source)
    numbers, add = client(streams)  #595 (line in Coconut source)

    @do  #597 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"ClientM": lambda: not TYPE_CHECKING and ClientM, "_coconut": lambda: not TYPE_CHECKING and _coconut, "int": lambda: not TYPE_CHECKING and int})  #598 (line in Coconut source)
    async def session() -> ClientM[(_coconut.typing.Tuple[_coconut.typing.Sequence[int], int])]:  #598 (line in Coconut source)
        source = await numbers(1000)  #599 (line in Coconut source)
        got = await liftIO(runConduitRes(fuse(source, sinkList)))  #600 (line in Coconut source)
        summed = await add(yieldMany(range(100)))  #601 (line in Coconut source)
        return return_((got, summed))  #602 (line in Coconut source)


    assert running(app, lambda env: runClientM(session(), env)) == Right(  #604 (line in Coconut source)
        (list(range(1000)), 4950))  #605 (line in Coconut source)
    failed = running(serve(EmptyAPI(), emptyServer), lambda env: runClientM(numbers(1), env))  #607 (line in Coconut source)
    assert (isinstance)(failed.x, FailureResponse)  #608 (line in Coconut source)



def test_client_cookies_and_middleware() -> None:  #611 (line in Coconut source)
    setting = "set" / Get([JSON,], WithHeaders([Header("Set-Cookie", str),], int)) | "get" / Header("Cookie", str) / Get(  #612 (line in Coconut source)
        [PlainText,], str)  #613 (line in Coconut source)
    app = serve(  #615 (line in Coconut source)
        setting, (  #616 (line in Coconut source)
            lambda: handling(addHeader("a=1; Path=/", 1)),  #618 (line in Coconut source)
            lambda cookie: handling(fromMaybe("none", cookie))))  #619 (line in Coconut source)
    set_, get_ = client(setting)  #622 (line in Coconut source)

    @do  #624 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"ClientM": lambda: not TYPE_CHECKING and ClientM, "_coconut": lambda: not TYPE_CHECKING and _coconut, "str": lambda: not TYPE_CHECKING and str})  #625 (line in Coconut source)
    async def session() -> ClientM[(_coconut.typing.Tuple[str, str])]:  #625 (line in Coconut source)
        before = await get_(nothing)  #626 (line in Coconut source)
        await set_()  #627 (line in Coconut source)
        after = await get_(nothing)  #628 (line in Coconut source)
        return return_((before, after))  #629 (line in Coconut source)


    jar = unIO(newTVarIO(createCookieJar([])))  #631 (line in Coconut source)
    seen = unIO(newIORef([]))  #632 (line in Coconut source)

    def logged(app: Client.ClientApplication) -> Client.ClientApplication:  #634 (line in Coconut source)
        return lambda req: (bind)(liftIO(modifyIORef(seen, lambda paths: [*paths, req.requestPath])),  #635 (line in Coconut source)
            (lambda _: app(req)))  #636 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(logged, None, lambda: {"Client": lambda: Client})  #634 (line in Coconut source)


    assert running(app, lambda env: runClientM(  #639 (line in Coconut source)
        session(), env._replace(cookieJar=Just(jar), middleware=logged)  #640 (line in Coconut source)
        )) == Right(("none", "a=1"))  #641 (line in Coconut source)
    assert unIO(readIORef(seen)) == [b"/get", b"/set", b"/get"]  #642 (line in Coconut source)
    assert len(destroyCookieJar(unIO(readTVarIO(jar)))) == 1  #643 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_client_cookies_and_middleware)  #611 (line in Coconut source)


def test_named_client() -> None:  #646 (line in Coconut source)
    found_ = running(  #647 (line in Coconut source)
        serve(named, handlers), lambda env: runClientM(client(named).one(2), env))  #648 (line in Coconut source)
    assert found_ == Right(grace)  #650 (line in Coconut source)
    inIO = running(  #651 (line in Coconut source)
        app, lambda env: hoistClient(api, lambda m: runClientM(m, env), client(api))[1](1))  #652 (line in Coconut source)
    assert inIO == Right(ada)  #654 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_named_client)  #646 (line in Coconut source)


def test_base_urls() -> None:  #657 (line in Coconut source)
    urls = ["a.com", "http://a.com:8080/v1/", "https://a.com", "https://a.com:80"]  #658 (line in Coconut source)
    parsed = [fromJust(asTypeOf(parseBaseUrl(url), nothing)) for url in urls]  #659 (line in Coconut source)
    assert parsed == [  #660 (line in Coconut source)
        BaseUrl(Http(), "a.com", 80),  #661 (line in Coconut source)
        BaseUrl(Http(), "a.com", 8080, "/v1"),  #662 (line in Coconut source)
        BaseUrl(Https(), "a.com", 443),  #663 (line in Coconut source)
        BaseUrl(Https(), "a.com", 80)]  #664 (line in Coconut source)
    assert [showBaseUrl(url) for url in parsed] == [  #666 (line in Coconut source)
        "http://a.com", "http://a.com:8080/v1", "https://a.com", "https://a.com:80"]  #667 (line in Coconut source)
    assert asTypeOf(parseBaseUrl("http://a.com/?x=1"), nothing) == nothing  #669 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_base_urls)  #657 (line in Coconut source)


class Page(_coconut.NamedTuple("Page", [("size", 'int')]), Combinator[T.Tuple[int], T.Tuple[int]]):  #672 (line in Coconut source)
    """A combinator of our own: ?page=3, as how many things to skip."""  #673 (line in Coconut source)
    __slots__ = ()  #672 (line in Coconut source)
    _coconut_is_data = True  #672 (line in Coconut source)
    __match_args__ = ('size',)  #672 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #672 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #672 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #672 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #672 (line in Coconut source)
    def __eq__(self, other):  #672 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #672 (line in Coconut source)
    def __hash__(self):  #672 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #672 (line in Coconut source)
    if not TYPE_CHECKING:  #672 (line in Coconut source)
        size: int  #672 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #672 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #672 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #672 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #672 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #672 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (size,) = _coconut.data_field_getters(1)  #672 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #672 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #672 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #672 (line in Coconut source)
        __iter_getitem__ = None  #672 (line in Coconut source)
    linkArgs = 1  #674 (line in Coconut source)

    def __checks__(self, _: T.Any) -> T.List[Check]:  #676 (line in Coconut source)
        return [Check(ParamStage, lambda asked: IO.__pure__(self.skipped(asked.request))),]  #677 (line in Coconut source)


    @_coconut_tco  #680 (line in Coconut source)
    def skipped(self, req: Request) -> RouteResult[int]:  #680 (line in Coconut source)
        given = dict(req.queryString).get(b"page", Just(b"1"))  #681 (line in Coconut source)
        if (isinstance)(given, Just) and given.x.isdigit():  #684 (line in Coconut source)
            return _coconut_tail_call_of(Matched)((int(given.x) - 1) * self.size)  #683 (line in Coconut source)
        return _coconut_tail_call_of(Fail)(err400)  #685 (line in Coconut source)


    @_coconut_tco  #688 (line in Coconut source)
    def __addToRequest__(self, req: Client.Request, page: int) -> Client.Request:  #688 (line in Coconut source)
        return _coconut_tail_call_of(Client.appendToQueryString)("page", Just(str(page)), req)  #689 (line in Coconut source)


    @_coconut_tco  #691 (line in Coconut source)
    def __addToLink__(self, link: Link, page: int) -> Link:  #691 (line in Coconut source)
        return _coconut_tail_call_of(link._replace)(  #692 (line in Coconut source)
            linkQueryParams=(*link.linkQueryParams, SingleParam("page", str(page))))  #693 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('size',))  #692 (line in Coconut source)

def test_own_combinator() -> None:  #697 (line in Coconut source)
    paged = "items" / Page(10) / Get([JSON,], int)  #698 (line in Coconut source)
    app = serve(paged, handling)  #699 (line in Coconut source)
    assert [said(app, path) for path in ("/items", "/items?page=3")] == [  #700 (line in Coconut source)
        (200, b"0"), (200, b"20")]  #701 (line in Coconut source)
    assert said(app, "/items?page=x")[0] == 400  #703 (line in Coconut source)
    assert running(app, lambda env: runClientM(client(paged)(5), env)) == Right(40)  #704 (line in Coconut source)
    assert toUrlPiece(safeLink(paged, paged)(5)) == "items?page=5"  #705 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_own_combinator)  #697 (line in Coconut source)
