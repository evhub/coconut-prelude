#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xb11a08e3

# Compiled with Coconut version 3.4.0-post_dev113
# This file was compiled from ../../../prelude-source/Servant/Server/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Servant.Server (the servant-server package): serving an API.

    type Users = User[]
    api = (
        "users" / QueryParam("sortby", SortBy) / Get([JSON], Users)
        | "users" / Capture("id", int) / Get([JSON], User)
        | "users" / ReqBody([JSON], User) / PostCreated([JSON], User)
    )

    def getUsers(by: Maybe[SortBy]) -> Handler[Users] = ...
    def getUser(uid: int) -> Handler[User] = ...
    def addUser(user: User) -> Handler[User] = ...

    run(8080, serve(api, (getUsers, getUser, addUser)))

There's a handler for each route, in the same order, which is a function of the
route's arguments, and a type checker sees that it's one: the type of
serve(api, ...) comes from the API. A handler for a route that hasn't got any is
a function of nothing, as an @do async def block's is:

    @do
    async def getUser(uid: int) -> Handler[User]:
        users = await liftIO(readTVarIO(store))
        return return_(users[uid]) if uid in users else throwError(err404)

What a handler needs besides its arguments can come from a monad of your own,
with hoistServer, and what the API needs, such as how to check a password, is
in the context (serveWithContext), which is a list of things such as
BasicAuthCheck and ErrorFormatters.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev113', '39', True)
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



if TYPE_CHECKING:  #33 (line in Coconut source)
    import typing as T  #33 (line in Coconut source)
else:  #33 (line in Coconut source)
    try:  #33 (line in Coconut source)
        T = _coconut.typing  #33 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #33 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #33 (line in Coconut source)

from prelude.base.types import Either  # NOQA (re-exported)  #35 (line in Coconut source)
from prelude.Network.Wai import Application  #36 (line in Coconut source)
from prelude.Servant.API.Internal import Api  #37 (line in Coconut source)
from prelude.Servant.API.Internal import Several  #37 (line in Coconut source)
from prelude.Servant.API.Internal import hoistRoutes  #37 (line in Coconut source)
from prelude.Servant.Internal import Handler  # NOQA (re-exported)  #38 (line in Coconut source)
from prelude.Servant.Internal import ServerError  # NOQA (re-exported)  #38 (line in Coconut source)
from prelude.Servant.Server.Internal import CaptureStage  # NOQA (re-exported)  #39 (line in Coconut source)
from prelude.Servant.Server.Internal import MethodStage  # NOQA (re-exported)  #39 (line in Coconut source)
from prelude.Servant.Server.Internal import AuthStage  # NOQA (re-exported)  #39 (line in Coconut source)
from prelude.Servant.Server.Internal import AcceptStage  # NOQA (re-exported)  #39 (line in Coconut source)
from prelude.Servant.Server.Internal import ContentTypeStage  # NOQA (re-exported)  #39 (line in Coconut source)
from prelude.Servant.Server.Internal import ParamStage  # NOQA (re-exported)  #39 (line in Coconut source)
from prelude.Servant.Server.Internal import HeaderStage  # NOQA (re-exported)  #39 (line in Coconut source)
from prelude.Servant.Server.Internal import BodyStage  # NOQA (re-exported)  #39 (line in Coconut source)
from prelude.Servant.Server.Internal import Asked  # NOQA (re-exported)  #39 (line in Coconut source)
from prelude.Servant.Server.Internal import AuthHandler  # NOQA (re-exported)  #39 (line in Coconut source)
from prelude.Servant.Server.Internal import Authorized  # NOQA (re-exported)  #39 (line in Coconut source)
from prelude.Servant.Server.Internal import BadPassword  # NOQA (re-exported)  #39 (line in Coconut source)
from prelude.Servant.Server.Internal import BasicAuthCheck  # NOQA (re-exported)  #39 (line in Coconut source)
from prelude.Servant.Server.Internal import BasicAuthResult  # NOQA (re-exported)  #39 (line in Coconut source)
from prelude.Servant.Server.Internal import Check  # NOQA (re-exported)  #39 (line in Coconut source)
from prelude.Servant.Server.Internal import Context  # NOQA (re-exported)  #39 (line in Coconut source)
from prelude.Servant.Server.Internal import ErrorFormatters  # NOQA (re-exported)  #39 (line in Coconut source)
from prelude.Servant.Server.Internal import Fail  # NOQA (re-exported)  #39 (line in Coconut source)
from prelude.Servant.Server.Internal import FailFatal  # NOQA (re-exported)  #39 (line in Coconut source)
from prelude.Servant.Server.Internal import Matched  # NOQA (re-exported)  #39 (line in Coconut source)
from prelude.Servant.Server.Internal import NamedContext  # NOQA (re-exported)  #39 (line in Coconut source)
from prelude.Servant.Server.Internal import NoSuchUser  # NOQA (re-exported)  #39 (line in Coconut source)
from prelude.Servant.Server.Internal import Resource  # NOQA (re-exported)  #39 (line in Coconut source)
from prelude.Servant.Server.Internal import RouteResult  # NOQA (re-exported)  #39 (line in Coconut source)
from prelude.Servant.Server.Internal import Unauthorized  # NOQA (re-exported)  #39 (line in Coconut source)
from prelude.Servant.Server.Internal import checksOf  # NOQA (re-exported)  #39 (line in Coconut source)
from prelude.Servant.Server.Internal import defaultErrorFormatters  # NOQA (re-exported)  #39 (line in Coconut source)
from prelude.Servant.Server.Internal import getContextEntry  # NOQA (re-exported)  #39 (line in Coconut source)
from prelude.Servant.Server.Internal import makeRouter  # NOQA (re-exported)  #39 (line in Coconut source)
from prelude.Servant.Server.Internal import responseServerError  # NOQA (re-exported)  #39 (line in Coconut source)
from prelude.Servant.Server.Internal import routerApplication  # NOQA (re-exported)  #39 (line in Coconut source)
from prelude.Servant.Server.Internal import routerLayout  # NOQA (re-exported)  #39 (line in Coconut source)
from prelude.Servant.Server.Internal import runHandler  # NOQA (re-exported)  #39 (line in Coconut source)
from prelude.Servant.Server.Internal import toApplication  # NOQA (re-exported)  #39 (line in Coconut source)


_coconut_typevar_S_0 = _coconut.typing.TypeVar("_coconut_typevar_S_0", infer_variance=True)  #77 (line in Coconut source)
_coconut_typevar_C_0 = _coconut.typing.TypeVar("_coconut_typevar_C_0", infer_variance=True)  #77 (line in Coconut source)

@_coconut_tco  #80 (line in Coconut source)
def serve(api: Api[_coconut_typevar_S_0, _coconut_typevar_C_0], server: _coconut_typevar_S_0) -> Application:  #77 (line in Coconut source)
    """
    serve :: HasServer api '[] => Proxy api -> Server api -> Application
    """  #80 (line in Coconut source)
    return _coconut_tail_call_of(serveWithContext)(api, [], server)  #81 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(serve)  #77 (line in Coconut source)


_coconut_typevar_S_1 = _coconut.typing.TypeVar("_coconut_typevar_S_1", infer_variance=True)  #84 (line in Coconut source)
_coconut_typevar_C_1 = _coconut.typing.TypeVar("_coconut_typevar_C_1", infer_variance=True)  #84 (line in Coconut source)

@_coconut_tco  #88 (line in Coconut source)
def serveWithContext(api: Api[_coconut_typevar_S_1, _coconut_typevar_C_1], context: Context, server: _coconut_typevar_S_1) -> Application:  #84 (line in Coconut source)
    """
    serveWithContext :: HasServer api context => Proxy api -> Context context -> Server api -> Application
    -- with what the API needs: serveWithContext(api, [BasicAuthCheck(check)], server)
    """  #88 (line in Coconut source)
    return _coconut_tail_call_of(toApplication)(  #89 (line in Coconut source)
        routerApplication(makeRouter(api, context, checkServer(api, server)), context))  #90 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(serveWithContext)  #84 (line in Coconut source)


if TYPE_CHECKING:  #94 (line in Coconut source)
    def checkServer(api: Api[T.Any, T.Any], server: T.Any) -> T.Any:  #94 (line in Coconut source)
        """
    Whether a server has something for each part of an API, which is what Haskell
    would find out when it's compiled (and a type checker does here).
    """  #94 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, Several, 'Several', 1)  # type: _coconut_matched_fields  #100 (line in Coconut source)
        if _coconut.isinstance(api, Several):  #100 (line in Coconut source)
            apis = _coconut.data_fields_tuple(_coconut.fields_of(Several)(api))[0]  #100 (line in Coconut source)
            if not (isinstance)(server, tuple) or len(server) != len(apis):  #101 (line in Coconut source)
                raise TypeError(  #102 (line in Coconut source)
                    f"this API needs a tuple of {len(apis)} servers, not {server!r}")  #103 (line in Coconut source)
            return tuple((checkServer(api, one) for api, one in zip(apis, server)))  #105 (line in Coconut source)
        return server  #106 (line in Coconut source)


else:  #94 (line in Coconut source)
    @_coconut_match_params('0 api, server', {"api": 'Api[T.Any, T.Any]', "server": 'T.Any', "return": 'T.Any'})  #94 (line in Coconut source)
    def checkServer(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #94 (line in Coconut source)
        """
    Whether a server has something for each part of an API, which is what Haskell
    would find out when it's compiled (and a type checker does here).
    """  #94 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #94 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #94 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #94 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #94 (line in Coconut source)
        if not _coconut_match_check_0:  #100 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #100 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("server" in _coconut_match_kwargs)):  #100 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #100 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("server")  #100 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, Several):  #100 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_fields(_coconut_match_temp_0, Several, 'Several', 1)  # type: _coconut_matched_fields  #100 (line in Coconut source)
                    _coconut_match_set_name_server = _coconut_match_temp_1  #100 (line in Coconut source)
                    if _coconut_match_temp_2 is not None:  #100 (line in Coconut source)
                        _coconut_match_set_name_apis = _coconut_match_temp_2[0]  #100 (line in Coconut source)
                        if not _coconut_match_kwargs:  #100 (line in Coconut source)
                            _coconut_match_check_0 = True  #100 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_2 is None:  #100 (line in Coconut source)
                        _coconut_match_check_0 = None  #100 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_0, Several, 'Several', 1, ())  #100 (line in Coconut source)
            if _coconut_match_check_0:  #100 (line in Coconut source)
                apis = _coconut_match_set_name_apis  #100 (line in Coconut source)
                server = _coconut_match_set_name_server  #100 (line in Coconut source)

                if not (isinstance)(server, tuple) or len(server) != len(apis):  #101 (line in Coconut source)
                    raise TypeError(  #102 (line in Coconut source)
                        f"this API needs a tuple of {len(apis)} servers, not {server!r}")  #103 (line in Coconut source)
                return tuple((checkServer(api, one) for api, one in zip(apis, server)))  #105 (line in Coconut source)

        if not _coconut_match_check_0:  #106 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #106 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("api" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("server" in _coconut_match_kwargs)):  #106 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("api")  #106 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("server")  #106 (line in Coconut source)
                _coconut_match_set_name_api = _coconut_match_temp_3  #106 (line in Coconut source)
                _coconut_match_set_name_server = _coconut_match_temp_4  #106 (line in Coconut source)
                if not _coconut_match_kwargs:  #106 (line in Coconut source)
                    _coconut_match_check_0 = True  #106 (line in Coconut source)
            if _coconut_match_check_0:  #106 (line in Coconut source)
                api = _coconut_match_set_name_api  #106 (line in Coconut source)
                server = _coconut_match_set_name_server  #106 (line in Coconut source)

                return server  #106 (line in Coconut source)



        if not _coconut_match_check_0:  #94 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def checkServer', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #94 (line in Coconut source)




@_coconut_tco  #109 (line in Coconut source)
def hoistServer(  #109 (line in Coconut source)
    api: Api[T.Any, T.Any],  #110 (line in Coconut source)
    nat: _coconut.typing.Callable[[T.Any], Handler[T.Any]],  #111 (line in Coconut source)
    server: T.Any  #112 (line in Coconut source)
    ) -> T.Any:  #113 (line in Coconut source)
    """
    hoistServer :: HasServer api '[] => Proxy api -> (forall x. m x -> n x) -> ServerT api m -> ServerT api n
    -- a server whose handlers are in another monad, given how to run that in
    --  Handler: hoistServer(api, app => runReaderT(app, config), server)
    """  #118 (line in Coconut source)
    return _coconut_tail_call_of(hoistRoutes)(api, "serverArgs", nat, server)  #119 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hoistServer)  #109 (line in Coconut source)


@_coconut_tco  #122 (line in Coconut source)
def serveWithContextT(  #122 (line in Coconut source)
    api: Api[T.Any, T.Any],  #123 (line in Coconut source)
    context: Context,  #124 (line in Coconut source)
    nat: _coconut.typing.Callable[[T.Any], Handler[T.Any]],  #125 (line in Coconut source)
    server: T.Any  #126 (line in Coconut source)
    ) -> Application:  #127 (line in Coconut source)
    """
    serveWithContextT :: HasServer api context => Proxy api -> Context context -> (forall x. m x -> Handler x) -> ServerT api m -> Application
    """  #130 (line in Coconut source)
    return _coconut_tail_call_of(serveWithContext)(api, context, hoistServer(api, nat, server))  #131 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(serveWithContextT)  #122 (line in Coconut source)


class EmptyServer(_coconut.collections.namedtuple("EmptyServer", ())):  #134 (line in Coconut source)
    """
    data EmptyServer = EmptyServer
    """  #137 (line in Coconut source)


    #: emptyServer :: ServerT EmptyAPI m
    #: -- a server for an EmptyAPI
    __slots__ = ()  #134 (line in Coconut source)
    _coconut_is_data = True  #134 (line in Coconut source)
    __match_args__ = ()  #134 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #134 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #134 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #134 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #134 (line in Coconut source)
    def __eq__(self, other):  #134 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #134 (line in Coconut source)
    def __hash__(self):  #134 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #134 (line in Coconut source)
    if not TYPE_CHECKING:  #134 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #134 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #134 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #134 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #134 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #134 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #134 (line in Coconut source)

emptyServer: EmptyServer = EmptyServer()  #142 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #142 (line in Coconut source)


@_coconut_tco  #145 (line in Coconut source)
def layout(api: Api[T.Any, T.Any]) -> str:  #145 (line in Coconut source)
    """
    layout :: HasServer api '[] => Proxy api -> Text
    -- a picture of the routes, as they're tried: • is an endpoint, and a
    --  dotted line goes on to what's tried if there isn't one
    """  #150 (line in Coconut source)
    return _coconut_tail_call_of(layoutWithContext)(api, [])  #151 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(layout)  #145 (line in Coconut source)


@_coconut_tco  #154 (line in Coconut source)
def layoutWithContext(api: Api[T.Any, T.Any], context: Context) -> str:  #154 (line in Coconut source)
    """
    layoutWithContext :: HasServer api context => Proxy api -> Context context -> Text
    """  #157 (line in Coconut source)
    return _coconut_tail_call_of(routerLayout)(makeRouter(api, context, None))  #158 (line in Coconut source)


# The errors that there are statuses for:

#: err300 :: ServerError
if not TYPE_CHECKING: _coconut_lazy_annotate_def(layoutWithContext)  #154 (line in Coconut source)


err300 = ServerError(300, "Multiple Choices")  #164 (line in Coconut source)
#: err301 :: ServerError
err301 = ServerError(301, "Moved Permanently")  #166 (line in Coconut source)
#: err302 :: ServerError
err302 = ServerError(302, "Found")  #168 (line in Coconut source)
#: err303 :: ServerError
err303 = ServerError(303, "See Other")  #170 (line in Coconut source)
#: err304 :: ServerError
err304 = ServerError(304, "Not Modified")  #172 (line in Coconut source)
#: err305 :: ServerError
err305 = ServerError(305, "Use Proxy")  #174 (line in Coconut source)
#: err307 :: ServerError
err307 = ServerError(307, "Temporary Redirect")  #176 (line in Coconut source)
#: err400 :: ServerError
err400 = ServerError(400, "Bad Request")  #178 (line in Coconut source)
#: err401 :: ServerError
err401 = ServerError(401, "Unauthorized")  #180 (line in Coconut source)
#: err402 :: ServerError
err402 = ServerError(402, "Payment Required")  #182 (line in Coconut source)
#: err403 :: ServerError
err403 = ServerError(403, "Forbidden")  #184 (line in Coconut source)
#: err404 :: ServerError
err404 = ServerError(404, "Not Found")  #186 (line in Coconut source)
#: err405 :: ServerError
err405 = ServerError(405, "Method Not Allowed")  #188 (line in Coconut source)
#: err406 :: ServerError
err406 = ServerError(406, "Not Acceptable")  #190 (line in Coconut source)
#: err407 :: ServerError
err407 = ServerError(407, "Proxy Authentication Required")  #192 (line in Coconut source)
#: err409 :: ServerError
err409 = ServerError(409, "Conflict")  #194 (line in Coconut source)
#: err410 :: ServerError
err410 = ServerError(410, "Gone")  #196 (line in Coconut source)
#: err411 :: ServerError
err411 = ServerError(411, "Length Required")  #198 (line in Coconut source)
#: err412 :: ServerError
err412 = ServerError(412, "Precondition Failed")  #200 (line in Coconut source)
#: err413 :: ServerError
err413 = ServerError(413, "Request Entity Too Large")  #202 (line in Coconut source)
#: err414 :: ServerError
err414 = ServerError(414, "Request-URI Too Large")  #204 (line in Coconut source)
#: err415 :: ServerError
err415 = ServerError(415, "Unsupported Media Type")  #206 (line in Coconut source)
#: err416 :: ServerError
err416 = ServerError(416, "Request range not satisfiable")  #208 (line in Coconut source)
#: err417 :: ServerError
err417 = ServerError(417, "Expectation Failed")  #210 (line in Coconut source)
#: err418 :: ServerError
err418 = ServerError(418, "I'm a teapot")  #212 (line in Coconut source)
#: err422 :: ServerError
err422 = ServerError(422, "Unprocessable Entity")  #214 (line in Coconut source)
#: err429 :: ServerError
err429 = ServerError(429, "Too Many Requests")  #216 (line in Coconut source)
#: err500 :: ServerError
err500 = ServerError(500, "Internal Server Error")  #218 (line in Coconut source)
#: err501 :: ServerError
err501 = ServerError(501, "Not Implemented")  #220 (line in Coconut source)
#: err502 :: ServerError
err502 = ServerError(502, "Bad Gateway")  #222 (line in Coconut source)
#: err503 :: ServerError
err503 = ServerError(503, "Service Unavailable")  #224 (line in Coconut source)
#: err504 :: ServerError
err504 = ServerError(504, "Gateway Time-out")  #226 (line in Coconut source)
#: err505 :: ServerError
err505 = ServerError(505, "HTTP Version not supported")  #228 (line in Coconut source)


__all__ = [  #231 (line in Coconut source)
    "CaptureStage",  #232 (line in Coconut source)
    "MethodStage",  #233 (line in Coconut source)
    "AuthStage",  #234 (line in Coconut source)
    "AcceptStage",  #235 (line in Coconut source)
    "ContentTypeStage",  #236 (line in Coconut source)
    "ParamStage",  #237 (line in Coconut source)
    "HeaderStage",  #238 (line in Coconut source)
    "BodyStage",  #239 (line in Coconut source)
    "Asked",  #240 (line in Coconut source)
    "AuthHandler",  #241 (line in Coconut source)
    "Authorized",  #242 (line in Coconut source)
    "BadPassword",  #243 (line in Coconut source)
    "BasicAuthCheck",  #244 (line in Coconut source)
    "BasicAuthResult",  #245 (line in Coconut source)
    "Check",  #246 (line in Coconut source)
    "Context",  #247 (line in Coconut source)
    "ErrorFormatters",  #248 (line in Coconut source)
    "Fail",  #249 (line in Coconut source)
    "FailFatal",  #250 (line in Coconut source)
    "Matched",  #251 (line in Coconut source)
    "NamedContext",  #252 (line in Coconut source)
    "NoSuchUser",  #253 (line in Coconut source)
    "Resource",  #254 (line in Coconut source)
    "RouteResult",  #255 (line in Coconut source)
    "Unauthorized",  #256 (line in Coconut source)
    "checksOf",  #257 (line in Coconut source)
    "defaultErrorFormatters",  #258 (line in Coconut source)
    "getContextEntry",  #259 (line in Coconut source)
    "makeRouter",  #260 (line in Coconut source)
    "responseServerError",  #261 (line in Coconut source)
    "routerApplication",  #262 (line in Coconut source)
    "routerLayout",  #263 (line in Coconut source)
    "runHandler",  #264 (line in Coconut source)
    "toApplication",  #265 (line in Coconut source)
    "Handler",  #266 (line in Coconut source)
    "ServerError",  #267 (line in Coconut source)
    "serve",  #268 (line in Coconut source)
    "serveWithContext",  #269 (line in Coconut source)
    "checkServer",  #270 (line in Coconut source)
    "hoistServer",  #271 (line in Coconut source)
    "serveWithContextT",  #272 (line in Coconut source)
    "EmptyServer",  #273 (line in Coconut source)
    "emptyServer",  #274 (line in Coconut source)
    "layout",  #275 (line in Coconut source)
    "layoutWithContext",  #276 (line in Coconut source)
    "err300",  #277 (line in Coconut source)
    "err301",  #278 (line in Coconut source)
    "err302",  #279 (line in Coconut source)
    "err303",  #280 (line in Coconut source)
    "err304",  #281 (line in Coconut source)
    "err305",  #282 (line in Coconut source)
    "err307",  #283 (line in Coconut source)
    "err400",  #284 (line in Coconut source)
    "err401",  #285 (line in Coconut source)
    "err402",  #286 (line in Coconut source)
    "err403",  #287 (line in Coconut source)
    "err404",  #288 (line in Coconut source)
    "err405",  #289 (line in Coconut source)
    "err406",  #290 (line in Coconut source)
    "err407",  #291 (line in Coconut source)
    "err409",  #292 (line in Coconut source)
    "err410",  #293 (line in Coconut source)
    "err411",  #294 (line in Coconut source)
    "err412",  #295 (line in Coconut source)
    "err413",  #296 (line in Coconut source)
    "err414",  #297 (line in Coconut source)
    "err415",  #298 (line in Coconut source)
    "err416",  #299 (line in Coconut source)
    "err417",  #300 (line in Coconut source)
    "err418",  #301 (line in Coconut source)
    "err422",  #302 (line in Coconut source)
    "err429",  #303 (line in Coconut source)
    "err500",  #304 (line in Coconut source)
    "err501",  #305 (line in Coconut source)
    "err502",  #306 (line in Coconut source)
    "err503",  #307 (line in Coconut source)
    "err504",  #308 (line in Coconut source)
    "err505"]  #309 (line in Coconut source)
