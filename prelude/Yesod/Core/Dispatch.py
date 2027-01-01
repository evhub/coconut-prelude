#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xa24cadf3

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../../prelude-source/Yesod/Core/Dispatch.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Yesod.Core.Dispatch: from routes and handlers to an application. Routes are a
union with @mkYesodData (see Yesod.Routes.Parse for how they're written), and
the site's type is decorated with what runs the handlers, which are found by
their names:

    @mkYesodData('''
    /           HomeR GET
    /blog/#id   BlogR GET POST
    ''')
    union AppRoute:
        data HomeR()
        data BlogR(id: int)

    @mkYesodDispatch(AppRoute, globals())
    data App() from Yesod

    type Handler[A] = HandlerFor[App, A]

    def getHomeR() -> Handler[Html] = defaultLayout(whamlet("..."))

    def getBlogR(id: int) -> Handler[Html] = ...

    warp(3000, App()) |> unIO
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



if TYPE_CHECKING:  #27 (line in Coconut source)
    import typing as T  #27 (line in Coconut source)
else:  #27 (line in Coconut source)
    try:  #27 (line in Coconut source)
        T = _coconut.typing  #27 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #27 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #27 (line in Coconut source)

from prelude.base.classes import Polymorphic  #29 (line in Coconut source)
from prelude.base.do_notation import do  #30 (line in Coconut source)
from prelude.base.io import IO  #31 (line in Coconut source)
from prelude.base.types import Just  #32 (line in Coconut source)
from prelude.base.types import Left  #32 (line in Coconut source)
from prelude.base.types import Maybe  #32 (line in Coconut source)
from prelude.base.types import Nothing  #32 (line in Coconut source)
from prelude.base.types import Right  #32 (line in Coconut source)
from prelude.base.types import Unit  #32 (line in Coconut source)
from prelude.base.types import error  #32 (line in Coconut source)
from prelude.base.types import nothing  #32 (line in Coconut source)
from prelude.Control.AutoUpdate import UpdateSettings  #33 (line in Coconut source)
from prelude.Control.AutoUpdate import mkAutoUpdate  #33 (line in Coconut source)
from prelude.Control.Monad import when  #34 (line in Coconut source)
from prelude.Control.Monad.Logger import LevelError  #35 (line in Coconut source)
from prelude.Control.Monad.Logger import LevelInfo  #35 (line in Coconut source)
from prelude.Data.CaseInsensitive import mk  #36 (line in Coconut source)
from prelude.GHC.Stack import SrcLoc  #37 (line in Coconut source)
from prelude.Network.HTTP.Types import hContentType  #38 (line in Coconut source)
from prelude.Network.HTTP.Types import status301  #38 (line in Coconut source)
from prelude.Network.HTTP.Types import status307  #38 (line in Coconut source)
from prelude.Network.Wai.Handler.Warp import defaultSettings  #39 (line in Coconut source)
from prelude.Network.Wai.Handler.Warp import defaultShouldDisplayException  #39 (line in Coconut source)
from prelude.Network.Wai.Handler.Warp import runSettings  #39 (line in Coconut source)
from prelude.Network.Wai.Handler.Warp import warpVersion  #39 (line in Coconut source)
from prelude.Network.Wai.Internal import Application  #45 (line in Coconut source)
from prelude.Network.Wai.Internal import Middleware  #45 (line in Coconut source)
from prelude.Network.Wai.Internal import Request  #45 (line in Coconut source)
from prelude.Network.Wai.Internal import Response  #45 (line in Coconut source)
from prelude.Network.Wai.Internal import responseLBS  #45 (line in Coconut source)
from prelude.Network.Wai.Middleware.AcceptOverride import acceptOverride  #52 (line in Coconut source)
from prelude.Network.Wai.Middleware.Autohead import autohead  #53 (line in Coconut source)
from prelude.Network.Wai.Middleware.Gzip import defaultGzipSettings  #54 (line in Coconut source)
from prelude.Network.Wai.Middleware.Gzip import gzip  #54 (line in Coconut source)
from prelude.Network.Wai.Middleware.MethodOverride import methodOverride  #55 (line in Coconut source)
from prelude.Network.Wai.Middleware.RequestLogger import Apache  #56 (line in Coconut source)
from prelude.Network.Wai.Middleware.RequestLogger import Callback_  #56 (line in Coconut source)
from prelude.Network.Wai.Middleware.RequestLogger import FromSocket  #56 (line in Coconut source)
from prelude.Network.Wai.Middleware.RequestLogger import defaultRequestLoggerSettings  #56 (line in Coconut source)
from prelude.Network.Wai.Middleware.RequestLogger import mkRequestLogger  #56 (line in Coconut source)
from prelude.System.Environment import lookupEnv  #63 (line in Coconut source)
from prelude.System.Log.FastLogger import pushLogStr  #64 (line in Coconut source)
from prelude.Text.Read import readMaybe  #65 (line in Coconut source)
from prelude.Yesod.Core.Class.Dispatch import subHelper  #66 (line in Coconut source)
from prelude.Yesod.Core.Class.Dispatch import yesodDispatch  #66 (line in Coconut source)
from prelude.Yesod.Core.Class.Dispatch import yesodSubDispatch  #66 (line in Coconut source)
from prelude.Yesod.Core.Class.Yesod import resolveApproot  #71 (line in Coconut source)
from prelude.Yesod.Core.Handler import badMethod  #72 (line in Coconut source)
from prelude.Yesod.Core.Handler import notFound  #72 (line in Coconut source)
from prelude.Yesod.Core.Internal.Run import yesodRunner  #73 (line in Coconut source)
from prelude.Yesod.Core.Internal.Util import getCurrentMaxExpiresRFC1123  #74 (line in Coconut source)
from prelude.Yesod.Core.Types import deferred  #75 (line in Coconut source)
from prelude.Yesod.Core.Types import HandlerFor  #75 (line in Coconut source)
from prelude.Yesod.Core.Types import Logger  #75 (line in Coconut source)
from prelude.Yesod.Core.Types import YesodRunnerEnv  #75 (line in Coconut source)
from prelude.Yesod.Core.Types import YesodSubRunnerEnv  #75 (line in Coconut source)
from prelude.Yesod.Routes.Class import MatchedRoute  #82 (line in Coconut source)
from prelude.Yesod.Routes.Class import MatchedSubsite  #82 (line in Coconut source)
from prelude.Yesod.Routes.Class import handlerNames  #82 (line in Coconut source)
from prelude.Yesod.Routes.Class import matchRoute  #82 (line in Coconut source)
from prelude.Yesod.Routes.Class import resourceHandlers  #82 (line in Coconut source)
from prelude.Yesod.Routes.Class import routesOf  #82 (line in Coconut source)
from prelude.Yesod.Routes.TH import Methods  #90 (line in Coconut source)
from prelude.Yesod.Routes.TH import Resource  #90 (line in Coconut source)


#: -- where handlers are, such as globals()
if TYPE_CHECKING:  #94 (line in Coconut source)
    Handlers = _coconut.TypeAliasType("Handlers", 'T.Mapping[str, T.Any]')  # type: _coconut.typing.TypeAlias  #94 (line in Coconut source)
else:  #94 (line in Coconut source)
    Handlers = _coconut_type_alias('Handlers', 'T.Mapping[str, T.Any]', _coconut.globals())  #94 (line in Coconut source)



# Finding handlers:


@_coconut_tco  #100 (line in Coconut source)
def _handler_for(  #100 (line in Coconut source)
    handlers: Handlers,  #101 (line in Coconut source)
    r: Resource[str],  #102 (line in Coconut source)
    method: str,  #103 (line in Coconut source)
    args: _coconut.typing.Sequence[T.Any]  #104 (line in Coconut source)
    ) -> T.Any:  #105 (line in Coconut source)
    """What handles a request of a route, or badMethod."""  #106 (line in Coconut source)
    _coconut_case_match_to_0 = r.resourceDispatch  #107 (line in Coconut source)
    if not TYPE_CHECKING:  #108 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_sentinel  #108 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #108 (line in Coconut source)
    if TYPE_CHECKING:  #108 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #108 (line in Coconut source)
        _coconut_match_set_name_methods = _coconut.unmatched  #108 (line in Coconut source)
        methods = _coconut.unmatched  #108 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Methods if TYPE_CHECKING or _coconut_type(Methods) is _coconut_type else _coconut_checkable(Methods)):  #108 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, Methods, 'Methods', 2)  # type: _coconut_matched_fields  #108 (line in Coconut source)
        if _coconut_match_temp_0 is not None:  #108 (line in Coconut source)
            _coconut_match_set_name_methods = _coconut_match_temp_0[1]  #108 (line in Coconut source)
            _coconut_case_match_check_0 = True  #108 (line in Coconut source)
    if _coconut_case_match_check_0:  #108 (line in Coconut source)
        methods = _coconut_match_set_name_methods  #108 (line in Coconut source)
    if _coconut_case_match_check_0 and not (methods and method not in methods):  #108 (line in Coconut source)
        _coconut_case_match_check_0 = False  #108 (line in Coconut source)

    if _coconut_case_match_check_0 is True:  #108 (line in Coconut source)
        if TYPE_CHECKING:  #108 (line in Coconut source)
            assert methods and method not in methods  #108 (line in Coconut source)
        return badMethod  #108 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #109 (line in Coconut source)
        if TYPE_CHECKING:  #109 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #109 (line in Coconut source)
            _coconut_match_set_name_methods = _coconut.unmatched  #109 (line in Coconut source)
            methods = _coconut.unmatched  #109 (line in Coconut source)
        if (not TYPE_CHECKING and _coconut_match_temp_0 is _coconut_case_match_to_0 or _coconut.isinstance(_coconut_case_match_to_0, Methods if TYPE_CHECKING or _coconut_type(Methods) is _coconut_type else _coconut_checkable(Methods))):  #109 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_match_fields(_coconut_case_match_to_0, Methods, 'Methods', 2) if TYPE_CHECKING or _coconut_match_temp_0 is not _coconut_case_match_to_0 else _coconut_case_match_to_0  # type: _coconut_matched_fields  #109 (line in Coconut source)
            if _coconut_match_temp_1 is not None:  #109 (line in Coconut source)
                _coconut_match_set_name_methods = _coconut_match_temp_1[1]  #109 (line in Coconut source)
                _coconut_case_match_check_0 = True  #109 (line in Coconut source)
        if _coconut_case_match_check_0:  #109 (line in Coconut source)
            methods = _coconut_match_set_name_methods  #109 (line in Coconut source)
        if _coconut_case_match_check_0 and not (methods):  #109 (line in Coconut source)
            _coconut_case_match_check_0 = False  #109 (line in Coconut source)

        if _coconut_case_match_check_0 is True:  #109 (line in Coconut source)
            if TYPE_CHECKING:  #109 (line in Coconut source)
                assert methods  #109 (line in Coconut source)
            return _coconut_tail_call_of(deferred)(lambda: _called(handlers[method.lower() + r.resourceName], args))  #110 (line in Coconut source)
    if TYPE_CHECKING:  #111 (line in Coconut source)
        methods = _coconut_sentinel  #111 (line in Coconut source)
    return _coconut_tail_call_of(deferred)(lambda: _called(handlers["handle" + r.resourceName], args))  #111 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_handler_for)  #100 (line in Coconut source)


@_coconut_tco  #114 (line in Coconut source)
def _called(handler: T.Any, args: _coconut.typing.Sequence[T.Any]) -> T.Any:  #114 (line in Coconut source)
    """A handler of a route with these fields, which doesn't have to be a function if it has none."""  #115 (line in Coconut source)
    if args or callable(handler) and not (isinstance)(handler, Polymorphic):  #118 (line in Coconut source)
        return _coconut_tail_call_of(handler)(*args)  #118 (line in Coconut source)
    return handler  #118 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_called)  #114 (line in Coconut source)


@_coconut_tco  #123 (line in Coconut source)
def _subsite_of(handlers: Handlers, site: T.Any, name: str, args: _coconut.typing.Sequence[T.Any]) -> T.Any:  #123 (line in Coconut source)
    """A route's subsite, from a function of the site, or the site's field."""  #124 (line in Coconut source)
    if name in handlers:  #125 (line in Coconut source)
        return _coconut_tail_call_of(handlers[name])(site, *args)  #125 (line in Coconut source)
    return _coconut_tail_call_of(_called)(  #125 (line in Coconut source)
        getattr(site, name), args)  #126 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_subsite_of)  #123 (line in Coconut source)


@_coconut_tco  #130 (line in Coconut source)
def _checked(tp: T.Any, handlers: Handlers, site: T.Any) -> Unit:  #130 (line in Coconut source)
    """Finds out right away if there are any handlers that aren't there."""  #131 (line in Coconut source)
    missing = [  #132 (line in Coconut source)
        name  #133 (line in Coconut source)
        for name in handlerNames(routesOf(tp))  #134 (line in Coconut source)
        if name not in handlers and not (hasattr)(site, name)]  #135 (line in Coconut source)
    if not missing:  #137 (line in Coconut source)
        return ()  #137 (line in Coconut source)
    return _coconut_tail_call_of(error)("no handlers named " + ", ".join(missing))  #137 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_checked)  #130 (line in Coconut source)


def _dispatched(  #140 (line in Coconut source)
    tp: T.Any,  #141 (line in Coconut source)
    handlers: Handlers,  #142 (line in Coconut source)
    site: T.Any,  #143 (line in Coconut source)
    run: _coconut.typing.Callable[[T.Any, Maybe[T.Any]], Application],  #144 (line in Coconut source)
    sub_env: _coconut.typing.Callable[[T.Any, _coconut.typing.Callable[[T.Any], T.Any]], YesodSubRunnerEnv]  #145 (line in Coconut source)
    ) -> Application:  #146 (line in Coconut source)
    """
    Runs the handler for a request's path, given how to run one for a route, and
    the environment for a subsite, given what makes this site's routes of its.
    """  #150 (line in Coconut source)
    _checked(tp, handlers, site)  #152 (line in Coconut source)

    @_coconut_tco  #154 (line in Coconut source)
    def _coconut_where_dispatch_0(req: Request, respond: T.Any) -> T.Any:  #154 (line in Coconut source)
        _coconut_case_match_to_1 = matchRoute(tp, req.pathInfo)  #155 (line in Coconut source)
        if not TYPE_CHECKING:  #156 (line in Coconut source)
            _coconut_match_temp_2 = _coconut_sentinel  #156 (line in Coconut source)
        _coconut_case_match_check_1 = False  # type: _coconut.bool  #156 (line in Coconut source)
        if not TYPE_CHECKING:  #156 (line in Coconut source)
            _coconut_case_fact_0 = _coconut.isinstance(_coconut_case_match_to_1, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just))  #156 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0:  #156 (line in Coconut source)
            if TYPE_CHECKING:  #156 (line in Coconut source)
                _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #156 (line in Coconut source)
                _coconut_match_set_name_r = _coconut.unmatched  #156 (line in Coconut source)
                _coconut_match_set_name_args = _coconut.unmatched  #156 (line in Coconut source)
                _coconut_match_set_name_route = _coconut.unmatched  #156 (line in Coconut source)
                r = _coconut.unmatched  #156 (line in Coconut source)
                args = _coconut.unmatched  #156 (line in Coconut source)
                route = _coconut.unmatched  #156 (line in Coconut source)
            if (not TYPE_CHECKING or _coconut.isinstance(_coconut_case_match_to_1, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just))):  #156 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_fields(_coconut_case_match_to_1, Just, 'Just', 1)  # type: _coconut_matched_fields  #156 (line in Coconut source)
                if _coconut_match_temp_2 is not None:  #156 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_temp_2[0]  #156 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_3, MatchedRoute if TYPE_CHECKING or _coconut_type(MatchedRoute) is _coconut_type else _coconut_checkable(MatchedRoute)):  #156 (line in Coconut source)
                        _coconut_match_temp_4 = _coconut_match_fields(_coconut_match_temp_3, MatchedRoute, 'MatchedRoute', 3)  # type: _coconut_matched_fields  #156 (line in Coconut source)
                        if _coconut_match_temp_4 is not None:  #156 (line in Coconut source)
                            _coconut_match_set_name_r = _coconut_match_temp_4[0]  #156 (line in Coconut source)
                            _coconut_match_set_name_args = _coconut_match_temp_4[1]  #156 (line in Coconut source)
                            _coconut_match_set_name_route = _coconut_match_temp_4[2]  #156 (line in Coconut source)
                            _coconut_case_match_check_1 = True  #156 (line in Coconut source)
            if _coconut_case_match_check_1:  #156 (line in Coconut source)
                r = _coconut_match_set_name_r  #156 (line in Coconut source)
                args = _coconut_match_set_name_args  #156 (line in Coconut source)
                route = _coconut_match_set_name_route  #156 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #156 (line in Coconut source)
            return _coconut_tail_call_of(run(  #157 (line in Coconut source)
                _handler_for(  #158 (line in Coconut source)
                    handlers, r, req.requestMethod.decode("latin-1"), args),  #159 (line in Coconut source)
                Just(route))  #161 (line in Coconut source)
                )(req, respond)  #162 (line in Coconut source)
        if _coconut_case_match_check_1 is False:  #163 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #163 (line in Coconut source)
                if TYPE_CHECKING:  #163 (line in Coconut source)
                    _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #163 (line in Coconut source)
                    _coconut_match_set_name_r = _coconut.unmatched  #163 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut.unmatched  #163 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut.unmatched  #163 (line in Coconut source)
                    _coconut_match_set_name_toRoute = _coconut.unmatched  #163 (line in Coconut source)
                    r = _coconut.unmatched  #163 (line in Coconut source)
                    args = _coconut.unmatched  #163 (line in Coconut source)
                    rest = _coconut.unmatched  #163 (line in Coconut source)
                    toRoute = _coconut.unmatched  #163 (line in Coconut source)
                if (not TYPE_CHECKING or _coconut.isinstance(_coconut_case_match_to_1, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just))):  #163 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_fields(_coconut_case_match_to_1, Just, 'Just', 1) if TYPE_CHECKING or _coconut_match_temp_2 is not _coconut_case_match_to_1 else _coconut_case_match_to_1  # type: _coconut_matched_fields  #163 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #163 (line in Coconut source)
                        _coconut_match_temp_6 = _coconut_match_temp_5[0]  #163 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_6, MatchedSubsite if TYPE_CHECKING or _coconut_type(MatchedSubsite) is _coconut_type else _coconut_checkable(MatchedSubsite)):  #163 (line in Coconut source)
                            _coconut_match_temp_7 = _coconut_match_fields(_coconut_match_temp_6, MatchedSubsite, 'MatchedSubsite', 5)  # type: _coconut_matched_fields  #163 (line in Coconut source)
                            if _coconut_match_temp_7 is not None:  #163 (line in Coconut source)
                                _coconut_match_set_name_r = _coconut_match_temp_7[0]  #163 (line in Coconut source)
                                _coconut_match_set_name_args = _coconut_match_temp_7[1]  #163 (line in Coconut source)
                                _coconut_match_set_name_rest = _coconut_match_temp_7[3]  #163 (line in Coconut source)
                                _coconut_match_set_name_toRoute = _coconut_match_temp_7[4]  #163 (line in Coconut source)
                                _coconut_case_match_check_1 = True  #163 (line in Coconut source)
                if _coconut_case_match_check_1:  #163 (line in Coconut source)
                    r = _coconut_match_set_name_r  #163 (line in Coconut source)
                    args = _coconut_match_set_name_args  #163 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #163 (line in Coconut source)
                    toRoute = _coconut_match_set_name_toRoute  #163 (line in Coconut source)
            if _coconut_case_match_check_1 is True:  #163 (line in Coconut source)
                return _coconut_tail_call_of(yesodSubDispatch(  #164 (line in Coconut source)
                    sub_env(  #165 (line in Coconut source)
                        _subsite_of(handlers, site, resourceHandlers(r)[0], args),  #166 (line in Coconut source)
                        toRoute))  #167 (line in Coconut source)
                    )(req._replace(pathInfo=rest), respond)  #169 (line in Coconut source)
        if _coconut_case_match_check_1 is False:  #170 (line in Coconut source)
            if TYPE_CHECKING:  #170 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #170 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #170 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_fields(_coconut_case_match_to_1, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #170 (line in Coconut source)
                if _coconut_match_temp_8 is not None:  #170 (line in Coconut source)
                    _coconut_case_match_check_1 = True  #170 (line in Coconut source)
            if _coconut_case_match_check_1 is True:  #170 (line in Coconut source)
                return _coconut_tail_call_of(run(notFound, nothing))(req, respond)  #170 (line in Coconut source)


        if _coconut_case_match_check_1 is False:  #155 (line in Coconut source)
            if TYPE_CHECKING:  #155 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #155 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #155 (line in Coconut source)
                    _coconut.match_already_handled()  #155 (line in Coconut source)
                elif _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Just, 1)[0] or Just):  #155 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_case_match_to_1)  #155 (line in Coconut source)
                    _coconut_exhaustiveness_field_0 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(_coconut_case_match_to_1))[0]  #155 (line in Coconut source)
                    if _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.unhandled_data_type(MatchedRoute, 3)[0] or MatchedRoute) or _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.unhandled_data_type(MatchedSubsite, 5)[0] or MatchedSubsite):  #155 (line in Coconut source)
                        _coconut.match_already_handled()  #155 (line in Coconut source)
                    else:  #155 (line in Coconut source)
                        _coconut.match_must_be_total(_coconut_exhaustiveness_field_0)  #155 (line in Coconut source)
                        _coconut.match_unhandled(_coconut_exhaustiveness_field_0)  #155 (line in Coconut source)
                else:  #155 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_case_match_to_1)  #155 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_case_match_to_1)  #155 (line in Coconut source)

        raise _coconut_MatchError('match matchRoute(tp, req.pathInfo):', _coconut_case_match_to_1)  #155 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_where_dispatch_0, None, lambda: {"Request": lambda: Request, "T": lambda: T})  #154 (line in Coconut source)


    return T.cast(T.Any, _coconut_where_dispatch_0)  #151 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_dispatched)  #140 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #173 (line in Coconut source)

def mkYesodDispatch(routes: T.Any, handlers: Handlers) -> _coconut.typing.Callable[[type[_coconut_typevar_A_0]], type[_coconut_typevar_A_0]]:  #173 (line in Coconut source)
    """
    mkYesodDispatch :: String -> [ResourceTree String] -> Q [Dec]
    -- a decorator for a site's type, given its type of routes, and where the
    --  handlers are: globals() for this module, or fd{**vars(Handler.Home), ...}.
    --  A route's handler for GET is getHomeR (and so on), or handleHomeR if it
    --  has no methods. They're looked up when they're needed, so they can come
    --  after the site.
    """  #181 (line in Coconut source)

    def with_dispatch(tp: type[_coconut_typevar_A_0]) -> type[_coconut_typevar_A_0]:  #183 (line in Coconut source)
        T.cast(T.Any, tp).__routeType__ = routes  # NOQA (a decorator adds to its class)  #184 (line in Coconut source)
        T.cast(T.Any, tp).__yesodDispatch__ = lambda site, env: _dispatched(routes, handlers, site, lambda handler, route: yesodRunner(HandlerFor.resolve(handler), env, route), lambda sub, toRoute: YesodSubRunnerEnv(yesodRunner, sub, toRoute, env))  # NOQA (a decorator adds methods to its class)  #185 (line in Coconut source)
        return tp  #192 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(with_dispatch, None, lambda: {"type": lambda: type, "_coconut_typevar_A_0": lambda: _coconut_typevar_A_0})  #183 (line in Coconut source)


    return with_dispatch  #194 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mkYesodDispatch)  #173 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #197 (line in Coconut source)

def mkYesodSubDispatch(routes: T.Any, handlers: Handlers) -> _coconut.typing.Callable[[type[_coconut_typevar_A_1]], type[_coconut_typevar_A_1]]:  #197 (line in Coconut source)
    """
    mkYesodSubDispatch :: [ResourceTree a] -> Q Exp
    -- a decorator for a subsite's type, whose handlers are SubHandlerFors
    """  #201 (line in Coconut source)

    def with_dispatch(tp: type[_coconut_typevar_A_1]) -> type[_coconut_typevar_A_1]:  #203 (line in Coconut source)
        T.cast(T.Any, tp).__yesodSubDispatch__ = lambda site, env: _dispatched(routes, handlers, site, lambda handler, route: subHelper(handler, env, route), lambda sub, toRoute: env._replace(ysreSub=sub, ysreToParentRoute=_coconut_base_compose(toRoute, (env.ysreToParentRoute, 0, False))))  # NOQA (a decorator adds methods to its class)  #204 (line in Coconut source)
        return tp  #213 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(with_dispatch, None, lambda: {"type": lambda: type, "_coconut_typevar_A_1": lambda: _coconut_typevar_A_1})  #203 (line in Coconut source)


    return with_dispatch  #215 (line in Coconut source)


# Applications:


#: getGetMaxExpires :: IO (IO Text)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(mkYesodSubDispatch)  #197 (line in Coconut source)


getGetMaxExpires: IO[IO[str]] = mkAutoUpdate(  #222 (line in Coconut source)
    UpdateSettings(getCurrentMaxExpiresRFC1123, 24 * 60 * 60 * 1000000))  #223 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #222 (line in Coconut source)


@do  #227 (line in Coconut source)
@_coconut_lazy_annotated  #228 (line in Coconut source)
async def _env_with(logger: Logger, site: T.Any) -> IO[YesodRunnerEnv]:  #228 (line in Coconut source)
    sessions = await site.__makeSessionBackend__()  #229 (line in Coconut source)
    get_max_expires = await getGetMaxExpires  #230 (line in Coconut source)
    return IO.__pure__(YesodRunnerEnv(logger, site, sessions, get_max_expires))  #231 (line in Coconut source)



@_coconut_tco  #234 (line in Coconut source)
def mkYesodRunnerEnv(site: T.Any) -> IO[YesodRunnerEnv]:  #234 (line in Coconut source)
    """
    mkYesodRunnerEnv :: Yesod site => site -> IO (YesodRunnerEnv site)
    """  #237 (line in Coconut source)
    return _coconut_tail_call_of(site.__makeLogger__().__bind__)(_coconut_complex_partial(_env_with, {1: site}, 2, ()))  #238 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mkYesodRunnerEnv)  #234 (line in Coconut source)


@_coconut_tco  #241 (line in Coconut source)
def toWaiAppPlain(site: T.Any) -> IO[Application]:  #241 (line in Coconut source)
    """
    toWaiAppPlain :: YesodDispatch site => site -> IO Application
    -- without any middleware
    """  #245 (line in Coconut source)
    return _coconut_tail_call_of(mkYesodRunnerEnv(site).__fmap__)(toWaiAppYre)  #246 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toWaiAppPlain)  #241 (line in Coconut source)


def toWaiAppYre(env: YesodRunnerEnv) -> Application:  #249 (line in Coconut source)
    """
    toWaiAppYre :: YesodDispatch site => YesodRunnerEnv site -> Application
    """  #252 (line in Coconut source)
    _coconut_where_site_0 = env.yreSite  #254 (line in Coconut source)
    _coconut_where_dispatch_1 = yesodDispatch(env)  #255 (line in Coconut source)

    @_coconut_tco  #257 (line in Coconut source)
    def _coconut_where_clean_0(req: Request, respond: T.Any) -> T.Any:  #257 (line in Coconut source)
        _coconut_case_match_to_2 = _coconut_where_site_0.__cleanPath__(req.pathInfo)  #258 (line in Coconut source)
        _coconut_case_match_check_2 = False  # type: _coconut.bool  #259 (line in Coconut source)
        if TYPE_CHECKING:  #259 (line in Coconut source)
            _coconut_case_match_to_2_orig = _coconut_case_match_to_2  #259 (line in Coconut source)
            _coconut_match_set_name_pieces = _coconut.unmatched  #259 (line in Coconut source)
            pieces = _coconut.unmatched  #259 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #259 (line in Coconut source)
            _coconut_match_temp_9 = _coconut_match_fields(_coconut_case_match_to_2, Right, 'Right', 1)  # type: _coconut_matched_fields  #259 (line in Coconut source)
            if _coconut_match_temp_9 is not None:  #259 (line in Coconut source)
                _coconut_match_set_name_pieces = _coconut_match_temp_9[0]  #259 (line in Coconut source)
                _coconut_case_match_check_2 = True  #259 (line in Coconut source)
        if _coconut_case_match_check_2:  #259 (line in Coconut source)
            pieces = _coconut_match_set_name_pieces  #259 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #259 (line in Coconut source)
            return _coconut_tail_call_of(_coconut_where_dispatch_1)(req._replace(pathInfo=pieces), respond)  #259 (line in Coconut source)
        if _coconut_case_match_check_2 is False:  #260 (line in Coconut source)
            if TYPE_CHECKING:  #260 (line in Coconut source)
                _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #260 (line in Coconut source)
                _coconut_match_set_name_pieces = _coconut.unmatched  #260 (line in Coconut source)
                pieces = _coconut.unmatched  #260 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_2, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #260 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_fields(_coconut_case_match_to_2, Left, 'Left', 1)  # type: _coconut_matched_fields  #260 (line in Coconut source)
                if _coconut_match_temp_10 is not None:  #260 (line in Coconut source)
                    _coconut_match_set_name_pieces = _coconut_match_temp_10[0]  #260 (line in Coconut source)
                    _coconut_case_match_check_2 = True  #260 (line in Coconut source)
            if _coconut_case_match_check_2:  #260 (line in Coconut source)
                pieces = _coconut_match_set_name_pieces  #260 (line in Coconut source)
            if _coconut_case_match_check_2 is True:  #260 (line in Coconut source)
                return _coconut_tail_call_of(respond)(_to_clean_path(_coconut_where_site_0, pieces, req))  #260 (line in Coconut source)


        if _coconut_case_match_check_2 is False:  #258 (line in Coconut source)
            if TYPE_CHECKING:  #258 (line in Coconut source)
                _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #258 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_2, _coconut.unhandled_data_type(Right, 1)[0] or Right) or _coconut.isinstance(_coconut_case_match_to_2, _coconut.unhandled_data_type(Left, 1)[0] or Left):  #258 (line in Coconut source)
                    _coconut.match_already_handled()  #258 (line in Coconut source)
                else:  #258 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_case_match_to_2)  #258 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_case_match_to_2)  #258 (line in Coconut source)

        raise _coconut_MatchError('match site.__cleanPath__(req.pathInfo):', _coconut_case_match_to_2)  #258 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_where_clean_0, None, lambda: {"Request": lambda: Request, "T": lambda: T})  #257 (line in Coconut source)


    return T.cast(T.Any, _coconut_where_clean_0)  #253 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(toWaiAppYre)  #249 (line in Coconut source)


@_coconut_tco  #263 (line in Coconut source)
def _to_clean_path(site: T.Any, pieces: _coconut.typing.Sequence[str], req: Request) -> Response:  #263 (line in Coconut source)
    return _coconut_tail_call_of(responseLBS)(  #264 (line in Coconut source)
        status301 if req.requestMethod == b"GET" else status307, [  #265 (line in Coconut source)
            (hContentType, b"text/plain"), (  #267 (line in Coconut source)
                mk(b"Location"),  #269 (line in Coconut source)
                site.__joinPath__(resolveApproot(site, req), pieces, []).encode()  #270 (line in Coconut source)
                + req.rawQueryString)],  #271 (line in Coconut source)
        b"Redirecting")  #274 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_to_clean_path)  #263 (line in Coconut source)


@_coconut_tco  #278 (line in Coconut source)
def toWaiApp(site: T.Any) -> IO[Application]:  #278 (line in Coconut source)
    """
    toWaiApp :: YesodDispatch site => site -> IO Application
    -- with the middleware of mkDefaultMiddlewares
    """  #282 (line in Coconut source)
    return _coconut_tail_call_of(site.__makeLogger__().__bind__)(_coconut_complex_partial(toWaiAppLogger, {1: site}, 2, ()))  #283 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toWaiApp)  #278 (line in Coconut source)


_here = SrcLoc("", "", 0)  #286 (line in Coconut source)


@do  #289 (line in Coconut source)
@_coconut_lazy_annotated  #290 (line in Coconut source)
async def toWaiAppLogger(logger: Logger, site: T.Any) -> IO[Application]:  #290 (line in Coconut source)
    """
    toWaiAppLogger :: YesodDispatch site => Logger -> site -> IO Application
    """  #293 (line in Coconut source)
    env = await _env_with(logger, site)  #294 (line in Coconut source)
    app = toWaiAppYre(env)  #295 (line in Coconut source)
    await site.__messageLoggerSource__(logger)(  #296 (line in Coconut source)
        _here, "yesod-core", LevelInfo(), "Application launched")  #297 (line in Coconut source)
    middleware = await mkDefaultMiddlewares(logger)  #299 (line in Coconut source)
    return IO.__pure__(middleware(app))  #300 (line in Coconut source)



@_coconut_tco  #303 (line in Coconut source)
def mkDefaultMiddlewares(logger: Logger) -> IO[Middleware]:  #303 (line in Coconut source)
    """
    mkDefaultMiddlewares :: Logger -> IO Middleware
    -- logs requests, and does what defaultMiddlewaresNoLogging does
    """  #307 (line in Coconut source)
    return _coconut_tail_call_of(mkRequestLogger(  #308 (line in Coconut source)
        defaultRequestLoggerSettings._replace(  #309 (line in Coconut source)
            destination=Callback_(_coconut_partial(pushLogStr, logger.loggerSet)),  #310 (line in Coconut source)
            outputFormat=Apache(FromSocket()))  #311 (line in Coconut source)
        ).__fmap__)(lambda log: _coconut_base_compose(defaultMiddlewaresNoLogging, (log, 0, False)))  #313 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mkDefaultMiddlewares)  #303 (line in Coconut source)


@_coconut_tco  #316 (line in Coconut source)
def defaultMiddlewaresNoLogging(app: Application) -> Application:  #316 (line in Coconut source)
    """
    defaultMiddlewaresNoLogging :: Middleware
    -- compresses responses, answers HEAD with GET's handlers, and lets forms
    --  choose other methods (_method) and types of response (_accept)
    """  #321 (line in Coconut source)
    return _coconut_tail_call_of((acceptOverride))(  #322 (line in Coconut source)
        (autohead)(  #326 (line in Coconut source)
        (gzip(defaultGzipSettings))(  #325 (line in Coconut source)
        (methodOverride)(app))))  #324 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(defaultMiddlewaresNoLogging)  #316 (line in Coconut source)


@do  #331 (line in Coconut source)
@_coconut_lazy_annotated  #332 (line in Coconut source)
async def warp(port: int, site: T.Any) -> IO[Unit]:  #332 (line in Coconut source)
    """
    warp :: YesodDispatch site => Int -> site -> IO ()
    -- runs a site
    """  #336 (line in Coconut source)
    logger = await site.__makeLogger__()  #337 (line in Coconut source)
    app = await toWaiAppLogger(logger, site)  #338 (line in Coconut source)
    return runSettings(  #339 (line in Coconut source)
        defaultSettings._replace(  #340 (line in Coconut source)
            settingsPort=port,  #341 (line in Coconut source)
            settingsServerName=f"Warp/{warpVersion} + Yesod (core)".encode(),  #342 (line in Coconut source)
            settingsOnException=lambda _, exc: when(  #343 (line in Coconut source)
                defaultShouldDisplayException(exc),  #344 (line in Coconut source)
                site.__messageLoggerSource__(logger)(  #345 (line in Coconut source)
                    _here, "yesod-core", LevelError(), f"Exception from Warp: {exc!r}"))),  #346 (line in Coconut source)
        app)  #350 (line in Coconut source)



warpDebug = warp  #354 (line in Coconut source)


@_coconut_tco  #357 (line in Coconut source)
def warpEnv(site: T.Any) -> IO[Unit]:  #357 (line in Coconut source)
    """
    warpEnv :: YesodDispatch site => site -> IO ()
    -- on the port that the PORT environment variable says
    """  #361 (line in Coconut source)
    return _coconut_tail_call_of(lookupEnv("PORT").__bind__)(lambda found: warp(_port_of(found), site))  #362 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(warpEnv)  #357 (line in Coconut source)


@_coconut_tco  #365 (line in Coconut source)
def _port_of(found: Maybe[str]) -> int:  #365 (line in Coconut source)
    _coconut_case_match_to_3 = found.__fmap__(lambda s: (s, readMaybe(s, int)))  #366 (line in Coconut source)
    if not TYPE_CHECKING:  #367 (line in Coconut source)
        _coconut_match_temp_11 = _coconut_sentinel  #367 (line in Coconut source)
    _coconut_case_match_check_3 = False  # type: _coconut.bool  #367 (line in Coconut source)
    if not TYPE_CHECKING:  #367 (line in Coconut source)
        _coconut_case_fact_1 = _coconut.isinstance(_coconut_case_match_to_3, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just))  #367 (line in Coconut source)
    if TYPE_CHECKING or _coconut_case_fact_1:  #367 (line in Coconut source)
        if TYPE_CHECKING:  #367 (line in Coconut source)
            _coconut_case_match_to_3_orig = _coconut_case_match_to_3  #367 (line in Coconut source)
            _coconut_match_set_name_port = _coconut.unmatched  #367 (line in Coconut source)
            port = _coconut.unmatched  #367 (line in Coconut source)
        if (not TYPE_CHECKING or _coconut.isinstance(_coconut_case_match_to_3, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just))):  #367 (line in Coconut source)
            _coconut_match_temp_11 = _coconut_match_fields(_coconut_case_match_to_3, Just, 'Just', 1)  # type: _coconut_matched_fields  #367 (line in Coconut source)
            if _coconut_match_temp_11 is not None:  #367 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_temp_11[0]  #367 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_12, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_12, _coconut.list) or _coconut.isinstance(_coconut_match_temp_12, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_12, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_12) == 2):  #367 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_temp_12[1]  #367 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_13, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #367 (line in Coconut source)
                        _coconut_match_temp_14 = _coconut_match_fields(_coconut_match_temp_13, Just, 'Just', 1)  # type: _coconut_matched_fields  #367 (line in Coconut source)
                        if _coconut_match_temp_14 is not None:  #367 (line in Coconut source)
                            _coconut_match_set_name_port = _coconut_match_temp_14[0]  #367 (line in Coconut source)
                            _coconut_case_match_check_3 = True  #367 (line in Coconut source)
        if _coconut_case_match_check_3:  #367 (line in Coconut source)
            port = _coconut_match_set_name_port  #367 (line in Coconut source)
        if _coconut_case_match_check_3 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_12, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_12, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_12, _coconut.str_like_types)):  #367 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case Just((_, Just(port)))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #367 (line in Coconut source)
    if _coconut_case_match_check_3 is True:  #367 (line in Coconut source)
        return port  #367 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #368 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_1:  #368 (line in Coconut source)
            if TYPE_CHECKING:  #368 (line in Coconut source)
                _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #368 (line in Coconut source)
                _coconut_match_set_name_s = _coconut.unmatched  #368 (line in Coconut source)
                s = _coconut.unmatched  #368 (line in Coconut source)
            if (not TYPE_CHECKING or _coconut.isinstance(_coconut_case_match_to_3, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just))):  #368 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_fields(_coconut_case_match_to_3, Just, 'Just', 1) if TYPE_CHECKING or _coconut_match_temp_11 is not _coconut_case_match_to_3 else _coconut_case_match_to_3  # type: _coconut_matched_fields  #368 (line in Coconut source)
                if _coconut_match_temp_15 is not None:  #368 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_match_temp_15[0]  #368 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_16, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_16, _coconut.list) or _coconut.isinstance(_coconut_match_temp_16, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_16, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_16) == 2):  #368 (line in Coconut source)
                        _coconut_match_set_name_s = _coconut_match_temp_16[0]  #368 (line in Coconut source)
                        _coconut_case_match_check_3 = True  #368 (line in Coconut source)
            if _coconut_case_match_check_3:  #368 (line in Coconut source)
                s = _coconut_match_set_name_s  #368 (line in Coconut source)
            if _coconut_case_match_check_3 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_16, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_16, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_16, _coconut.str_like_types)):  #368 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case Just((s, _))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #368 (line in Coconut source)
        if _coconut_case_match_check_3 is True:  #368 (line in Coconut source)
            return _coconut_tail_call_of(error)(f"warpEnv: invalid PORT environment variable: {s!r}")  #369 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #370 (line in Coconut source)
        if TYPE_CHECKING:  #370 (line in Coconut source)
            _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #370 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_3, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #370 (line in Coconut source)
            _coconut_match_temp_17 = _coconut_match_fields(_coconut_case_match_to_3, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #370 (line in Coconut source)
            if _coconut_match_temp_17 is not None:  #370 (line in Coconut source)
                _coconut_case_match_check_3 = True  #370 (line in Coconut source)
        if _coconut_case_match_check_3 is True:  #370 (line in Coconut source)
            return _coconut_tail_call_of(error)("warpEnv: no PORT environment variable found")  #370 (line in Coconut source)


    if _coconut_case_match_check_3 is False:  #366 (line in Coconut source)
        if TYPE_CHECKING:  #366 (line in Coconut source)
            _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #366 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_3, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #366 (line in Coconut source)
                _coconut.match_already_handled()  #366 (line in Coconut source)
            elif _coconut.isinstance(_coconut_case_match_to_3, _coconut.unhandled_data_type(Just, 1)[0] or Just):  #366 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_3)  #366 (line in Coconut source)
                _coconut_exhaustiveness_field_1 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(_coconut_case_match_to_3))[0]  #366 (line in Coconut source)
                if _coconut.isinstance(_coconut_exhaustiveness_field_1, _coconut.tuple) and _coconut.len(_coconut_exhaustiveness_field_1) == 2:  #366 (line in Coconut source)
                    _coconut.match_already_handled()  #366 (line in Coconut source)
                else:  #366 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut.tuple_leftover(_coconut_exhaustiveness_field_1, _coconut_exhaustiveness_field_1 if not _coconut.isinstance(_coconut_exhaustiveness_field_1, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #366 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_exhaustiveness_field_1)  #366 (line in Coconut source)
            else:  #366 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_3)  #366 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_3)  #366 (line in Coconut source)

    raise _coconut_MatchError('match found.__fmap__(s => (s, readMaybe(s, int))):', _coconut_case_match_to_3)  #366 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_port_of)  #365 (line in Coconut source)


__all__ = [  #373 (line in Coconut source)
    "defaultMiddlewaresNoLogging",  #374 (line in Coconut source)
    "getGetMaxExpires",  #375 (line in Coconut source)
    "Handlers",  #376 (line in Coconut source)
    "mkDefaultMiddlewares",  #377 (line in Coconut source)
    "mkYesodDispatch",  #378 (line in Coconut source)
    "mkYesodRunnerEnv",  #379 (line in Coconut source)
    "mkYesodSubDispatch",  #380 (line in Coconut source)
    "toWaiApp",  #381 (line in Coconut source)
    "toWaiAppLogger",  #382 (line in Coconut source)
    "toWaiAppPlain",  #383 (line in Coconut source)
    "toWaiAppYre",  #384 (line in Coconut source)
    "warp",  #385 (line in Coconut source)
    "warpDebug",  #386 (line in Coconut source)
    "warpEnv"]  #387 (line in Coconut source)
