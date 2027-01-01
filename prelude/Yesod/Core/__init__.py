#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x2d9333bb

# Compiled with Coconut version 3.4.0-post_dev140
# This file was compiled from ../../../prelude-source/Yesod/Core/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Yesod.Core (the yesod-core package): web sites whose routes are types. A site is
a union of its routes, a data type that holds what its handlers share, and a
function for each route and method:

    from prelude.Yesod.Core import *

    @mkYesodData('''
    /            HomeR   GET
    /hello/#name HelloR  GET
    ''')
    union AppRoute:
        data HomeR()
        data HelloR(name: str)

    @mkYesodDispatch(AppRoute, globals())
    data App() from Yesod

    def getHomeR() -> HandlerFor[App, Html] = defaultLayout(
        whamlet('<a href=@{HelloR("you")}>Hello?', globals())
    )

    def getHelloR(name: str) -> HandlerFor[App, Html] = defaultLayout(
        setTitle("Hello") <> whamlet("<h1>Hello, #{name}!", name=name)
    )

    warp(3000, App()) |> unIO

Links are made from routes, so they can't be broken: HelloR("you") is always
/hello/you, and a route without a handler is an error when the site starts.
Yesod.Core.Handler has what handlers can do, Yesod.Core.Widget what pages are
made of, and Yesod.Core.Class.Yesod what a site can change. A template's names
come from its other arguments: globals(), and name=name for any others.

This is everything in Haskell's Yesod.Core.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev140', '39', True)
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



if TYPE_CHECKING:  #38 (line in Coconut source)
    import typing as T  #38 (line in Coconut source)
else:  #38 (line in Coconut source)
    try:  #38 (line in Coconut source)
        T = _coconut.typing  #38 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #38 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #38 (line in Coconut source)

from prelude.base.classes import liftIO  #40 (line in Coconut source)
from prelude.base.classes import pure  #40 (line in Coconut source)
from prelude.base.types import Just  #41 (line in Coconut source)
from prelude.base.types import Maybe  #41 (line in Coconut source)
from prelude.base.types import nothing  #41 (line in Coconut source)
from prelude.Yesod.Core.Types import AddCookie  #42 (line in Coconut source)
from prelude.Yesod.Core.Types import Approot  #42 (line in Coconut source)
from prelude.Yesod.Core.Types import ApprootMaster  #42 (line in Coconut source)
from prelude.Yesod.Core.Types import ApprootRelative  #42 (line in Coconut source)
from prelude.Yesod.Core.Types import ApprootRequest  #42 (line in Coconut source)
from prelude.Yesod.Core.Types import ApprootStatic  #42 (line in Coconut source)
from prelude.Yesod.Core.Types import AuthenticationRequired  #42 (line in Coconut source)
from prelude.Yesod.Core.Types import Authorized  #42 (line in Coconut source)
from prelude.Yesod.Core.Types import AuthResult  #42 (line in Coconut source)
from prelude.Yesod.Core.Types import BadMethod  #42 (line in Coconut source)
from prelude.Yesod.Core.Types import BottomOfBody  #42 (line in Coconut source)
from prelude.Yesod.Core.Types import BottomOfHeadAsync  #42 (line in Coconut source)
from prelude.Yesod.Core.Types import BottomOfHeadAsync_  #42 (line in Coconut source)
from prelude.Yesod.Core.Types import BottomOfHeadBlocking  #42 (line in Coconut source)
from prelude.Yesod.Core.Types import DeleteCookie  #42 (line in Coconut source)
from prelude.Yesod.Core.Types import ErrorResponse  #42 (line in Coconut source)
from prelude.Yesod.Core.Types import FileUpload  #42 (line in Coconut source)
from prelude.Yesod.Core.Types import FileUploadDisk  #42 (line in Coconut source)
from prelude.Yesod.Core.Types import FileUploadMemory  #42 (line in Coconut source)
from prelude.Yesod.Core.Types import FileUploadSource  #42 (line in Coconut source)
from prelude.Yesod.Core.Types import GHState  #42 (line in Coconut source)
from prelude.Yesod.Core.Types import HandlerContents  #42 (line in Coconut source)
from prelude.Yesod.Core.Types import HandlerException  #42 (line in Coconut source)
from prelude.Yesod.Core.Types import Header  #42 (line in Coconut source)
from prelude.Yesod.Core.Types import Header_  #42 (line in Coconut source)
from prelude.Yesod.Core.Types import InternalError  #42 (line in Coconut source)
from prelude.Yesod.Core.Types import InvalidArgs  #42 (line in Coconut source)
from prelude.Yesod.Core.Types import liftHandler  #42 (line in Coconut source)
from prelude.Yesod.Core.Types import liftSubHandler  #42 (line in Coconut source)
from prelude.Yesod.Core.Types import liftWidget  #42 (line in Coconut source)
from prelude.Yesod.Core.Types import Logger  #42 (line in Coconut source)
from prelude.Yesod.Core.Types import NotAuthenticated  #42 (line in Coconut source)
from prelude.Yesod.Core.Types import NotFound  #42 (line in Coconut source)
from prelude.Yesod.Core.Types import PermissionDenied  #42 (line in Coconut source)
from prelude.Yesod.Core.Types import ScriptLoadPosition  #42 (line in Coconut source)
from prelude.Yesod.Core.Types import SessionBackend  #42 (line in Coconut source)
from prelude.Yesod.Core.Types import Unauthorized  #42 (line in Coconut source)
from prelude.Yesod.Core.Types import WaiSubsite  #42 (line in Coconut source)
from prelude.Yesod.Core.Types import WaiSubsiteRoute  #42 (line in Coconut source)
from prelude.Yesod.Core.Types import WaiSubsiteWithAuth  #42 (line in Coconut source)
from prelude.Yesod.Core.Class.Dispatch import yesodDispatch  #84 (line in Coconut source)
from prelude.Yesod.Core.Class.Dispatch import yesodSubDispatch  #84 (line in Coconut source)
from prelude.Yesod.Core.Internal.Run import runFakeHandler  #88 (line in Coconut source)
from prelude.Yesod.Core.Internal.Run import yesodRender  #88 (line in Coconut source)
from prelude.Yesod.Core.Internal.Run import yesodRunner  #88 (line in Coconut source)
from prelude.Yesod.Core.Internal.Session import clientSessionDateCacher  #93 (line in Coconut source)
from prelude.Control.Monad.Logger import LevelDebug  #96 (line in Coconut source)
from prelude.Control.Monad.Logger import LevelError  #96 (line in Coconut source)
from prelude.Control.Monad.Logger import LevelInfo  #96 (line in Coconut source)
from prelude.Control.Monad.Logger import LevelOther  #96 (line in Coconut source)
from prelude.Control.Monad.Logger import LevelWarn  #96 (line in Coconut source)
from prelude.Control.Monad.Logger import logDebug  #96 (line in Coconut source)
from prelude.Control.Monad.Logger import logDebugS  #96 (line in Coconut source)
from prelude.Control.Monad.Logger import logError  #96 (line in Coconut source)
from prelude.Control.Monad.Logger import logErrorS  #96 (line in Coconut source)
from prelude.Control.Monad.Logger import logInfo  #96 (line in Coconut source)
from prelude.Control.Monad.Logger import logInfoS  #96 (line in Coconut source)
from prelude.Control.Monad.Logger import LogLevel  #96 (line in Coconut source)
from prelude.Control.Monad.Logger import logOther  #96 (line in Coconut source)
from prelude.Control.Monad.Logger import logOtherS  #96 (line in Coconut source)
from prelude.Control.Monad.Logger import logWarn  #96 (line in Coconut source)
from prelude.Control.Monad.Logger import logWarnS  #96 (line in Coconut source)
from prelude.Network.Wai.Internal import Application  #114 (line in Coconut source)
from prelude.Text.Blaze.Html import Html  #117 (line in Coconut source)
from prelude.Text.Blaze.Html import preEscapedToHtml  #117 (line in Coconut source)
from prelude.Text.Blaze.Html import toHtml  #117 (line in Coconut source)
from prelude.Text.Cassius import cassius  #122 (line in Coconut source)
from prelude.Text.Hamlet import hamlet  #125 (line in Coconut source)
from prelude.Text.Hamlet import HtmlUrl  #125 (line in Coconut source)
from prelude.Text.Hamlet import shamlet  #125 (line in Coconut source)
from prelude.Text.Hamlet import xhamlet  #125 (line in Coconut source)
from prelude.Text.Julius import JavascriptUrl  #131 (line in Coconut source)
from prelude.Text.Julius import julius  #131 (line in Coconut source)
from prelude.Text.Julius import renderJavascriptUrl  #131 (line in Coconut source)
from prelude.Text.Lucius import CssUrl  #136 (line in Coconut source)
from prelude.Text.Lucius import lucius  #136 (line in Coconut source)
from prelude.Text.Lucius import renderCssUrl  #136 (line in Coconut source)
from prelude.Text.Shakespeare.I18N import Lang  #141 (line in Coconut source)
from prelude.Text.Shakespeare.I18N import mkMessage  #141 (line in Coconut source)
from prelude.Text.Shakespeare.I18N import renderMessage  #141 (line in Coconut source)
from prelude.Web.PathPieces import fromPathMultiPiece  #146 (line in Coconut source)
from prelude.Web.PathPieces import fromPathPiece  #146 (line in Coconut source)
from prelude.Web.PathPieces import toPathMultiPiece  #146 (line in Coconut source)
from prelude.Web.PathPieces import toPathPiece  #146 (line in Coconut source)
import prelude.Yesod.Core.Class.Breadcrumbs as _Breadcrumbs  #152 (line in Coconut source)
_coconut_star_import_0 = _coconut_star_import(_coconut.globals(), "prelude.Yesod.Core.Class.Breadcrumbs")  # NOQA (re-exported)  #153 (line in Coconut source)
from prelude.Yesod.Core.Class.Breadcrumbs import *  # NOQA (re-exported)  #153 (line in Coconut source)
_coconut_star_import_0.finish()  # NOQA (re-exported)  #153 (line in Coconut source)
import prelude.Yesod.Core.Class.Yesod as _Class  #154 (line in Coconut source)
_coconut_star_import_1 = _coconut_star_import(_coconut.globals(), "prelude.Yesod.Core.Class.Yesod")  # NOQA (re-exported)  #155 (line in Coconut source)
from prelude.Yesod.Core.Class.Yesod import *  # NOQA (re-exported)  #155 (line in Coconut source)
_coconut_star_import_1.finish()  # NOQA (re-exported)  #155 (line in Coconut source)
import prelude.Yesod.Core.Content as _Content  #156 (line in Coconut source)
_coconut_star_import_2 = _coconut_star_import(_coconut.globals(), "prelude.Yesod.Core.Content")  # NOQA (re-exported)  #157 (line in Coconut source)
from prelude.Yesod.Core.Content import *  # NOQA (re-exported)  #157 (line in Coconut source)
_coconut_star_import_2.finish()  # NOQA (re-exported)  #157 (line in Coconut source)
import prelude.Yesod.Core.Dispatch as _Dispatch  #158 (line in Coconut source)
_coconut_star_import_3 = _coconut_star_import(_coconut.globals(), "prelude.Yesod.Core.Dispatch")  # NOQA (re-exported)  #159 (line in Coconut source)
from prelude.Yesod.Core.Dispatch import *  # NOQA (re-exported)  #159 (line in Coconut source)
_coconut_star_import_3.finish()  # NOQA (re-exported)  #159 (line in Coconut source)
import prelude.Yesod.Core.Handler as _Handler  #160 (line in Coconut source)
_coconut_star_import_4 = _coconut_star_import(_coconut.globals(), "prelude.Yesod.Core.Handler")  # NOQA (re-exported)  #161 (line in Coconut source)
from prelude.Yesod.Core.Handler import *  # NOQA (re-exported)  #161 (line in Coconut source)
_coconut_star_import_4.finish()  # NOQA (re-exported)  #161 (line in Coconut source)
import prelude.Yesod.Core.Internal.LiteApp as _LiteApp  #162 (line in Coconut source)
_coconut_star_import_5 = _coconut_star_import(_coconut.globals(), "prelude.Yesod.Core.Internal.LiteApp")  # NOQA (re-exported)  #163 (line in Coconut source)
from prelude.Yesod.Core.Internal.LiteApp import *  # NOQA (re-exported)  #163 (line in Coconut source)
_coconut_star_import_5.finish()  # NOQA (re-exported)  #163 (line in Coconut source)
import prelude.Yesod.Core.Internal.Util as _Util  #164 (line in Coconut source)
_coconut_star_import_6 = _coconut_star_import(_coconut.globals(), "prelude.Yesod.Core.Internal.Util")  # NOQA (re-exported)  #165 (line in Coconut source)
from prelude.Yesod.Core.Internal.Util import *  # NOQA (re-exported)  #165 (line in Coconut source)
_coconut_star_import_6.finish()  # NOQA (re-exported)  #165 (line in Coconut source)
import prelude.Yesod.Core.Json as _Json  #166 (line in Coconut source)
_coconut_star_import_7 = _coconut_star_import(_coconut.globals(), "prelude.Yesod.Core.Json")  # NOQA (re-exported)  #167 (line in Coconut source)
from prelude.Yesod.Core.Json import *  # NOQA (re-exported)  #167 (line in Coconut source)
_coconut_star_import_7.finish()  # NOQA (re-exported)  #167 (line in Coconut source)
import prelude.Yesod.Core.Widget as _Widget  #168 (line in Coconut source)
_coconut_star_import_8 = _coconut_star_import(_coconut.globals(), "prelude.Yesod.Core.Widget")  # NOQA (re-exported)  #169 (line in Coconut source)
from prelude.Yesod.Core.Widget import *  # NOQA (re-exported)  #169 (line in Coconut source)
_coconut_star_import_8.finish()  # NOQA (re-exported)  #169 (line in Coconut source)
import prelude.Yesod.Routes.Class as _Routes  #170 (line in Coconut source)
_coconut_star_import_9 = _coconut_star_import(_coconut.globals(), "prelude.Yesod.Routes.Class")  # NOQA (re-exported)  #171 (line in Coconut source)
from prelude.Yesod.Routes.Class import *  # NOQA (re-exported)  #171 (line in Coconut source)
_coconut_star_import_9.finish()  # NOQA (re-exported)  #171 (line in Coconut source)
import prelude.Yesod.Routes.Parse as _Parse  #172 (line in Coconut source)
_coconut_star_import_10 = _coconut_star_import(_coconut.globals(), "prelude.Yesod.Routes.Parse")  # NOQA (re-exported)  #173 (line in Coconut source)
from prelude.Yesod.Routes.Parse import *  # NOQA (re-exported)  #173 (line in Coconut source)
_coconut_star_import_10.finish()  # NOQA (re-exported)  #173 (line in Coconut source)


@_coconut_tco  #176 (line in Coconut source)
def maybeAuthorized(route: T.Any, is_write: bool) -> HandlerFor[T.Any, Maybe[T.Any]]:  #176 (line in Coconut source)
    """
    maybeAuthorized :: Yesod site => Route site -> Bool -> HandlerFor site (Maybe (Route site))
    -- a route, if the user can go there
    """  #180 (line in Coconut source)
    return _coconut_tail_call_of(isAuthorized(route, is_write).__fmap__)(  #181 (line in Coconut source)
        lambda result: Just(route) if result == Authorized() else nothing)  #182 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(maybeAuthorized)  #176 (line in Coconut source)


@_coconut_tco  #186 (line in Coconut source)
def unauthorizedI(msg: T.Any) -> HandlerFor[T.Any, AuthResult]:  #186 (line in Coconut source)
    """
    unauthorizedI :: (MonadHandler m, RenderMessage (HandlerSite m) msg) => msg -> m AuthResult
    """  #189 (line in Coconut source)
    return _coconut_tail_call_of(getMessageRender.__fmap__)(lambda render: Unauthorized(render(msg)))  #190 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unauthorizedI)  #186 (line in Coconut source)


__all__ = [  #193 (line in Coconut source)
    *_LiteApp.__all__,  #194 (line in Coconut source)
    *_Content.__all__,  #195 (line in Coconut source)
    *_Dispatch.__all__,  #196 (line in Coconut source)
    *_Handler.__all__,  #197 (line in Coconut source)
    *_Widget.__all__,  #198 (line in Coconut source)
    *_Json.__all__,  #199 (line in Coconut source)
    *_Util.__all__,  #200 (line in Coconut source)
    *_Class.__all__,  #201 (line in Coconut source)
    *_Breadcrumbs.__all__,  #202 (line in Coconut source)
    *_Routes.__all__,  #203 (line in Coconut source)
    *_Parse.__all__,  #204 (line in Coconut source)
    "AddCookie",  #205 (line in Coconut source)
    "Application",  #206 (line in Coconut source)
    "Approot",  #207 (line in Coconut source)
    "ApprootMaster",  #208 (line in Coconut source)
    "ApprootRelative",  #209 (line in Coconut source)
    "ApprootRequest",  #210 (line in Coconut source)
    "ApprootStatic",  #211 (line in Coconut source)
    "AuthenticationRequired",  #212 (line in Coconut source)
    "Authorized",  #213 (line in Coconut source)
    "AuthResult",  #214 (line in Coconut source)
    "BadMethod",  #215 (line in Coconut source)
    "BottomOfBody",  #216 (line in Coconut source)
    "BottomOfHeadAsync",  #217 (line in Coconut source)
    "BottomOfHeadAsync_",  #218 (line in Coconut source)
    "BottomOfHeadBlocking",  #219 (line in Coconut source)
    "cassius",  #220 (line in Coconut source)
    "clientSessionDateCacher",  #221 (line in Coconut source)
    "CssUrl",  #222 (line in Coconut source)
    "DeleteCookie",  #223 (line in Coconut source)
    "ErrorResponse",  #224 (line in Coconut source)
    "FileUpload",  #225 (line in Coconut source)
    "FileUploadDisk",  #226 (line in Coconut source)
    "FileUploadMemory",  #227 (line in Coconut source)
    "FileUploadSource",  #228 (line in Coconut source)
    "fromPathMultiPiece",  #229 (line in Coconut source)
    "fromPathPiece",  #230 (line in Coconut source)
    "GHState",  #231 (line in Coconut source)
    "hamlet",  #232 (line in Coconut source)
    "HandlerContents",  #233 (line in Coconut source)
    "HandlerException",  #234 (line in Coconut source)
    "Header",  #235 (line in Coconut source)
    "Header_",  #236 (line in Coconut source)
    "Html",  #237 (line in Coconut source)
    "HtmlUrl",  #238 (line in Coconut source)
    "InternalError",  #239 (line in Coconut source)
    "InvalidArgs",  #240 (line in Coconut source)
    "JavascriptUrl",  #241 (line in Coconut source)
    "julius",  #242 (line in Coconut source)
    "Lang",  #243 (line in Coconut source)
    "LevelDebug",  #244 (line in Coconut source)
    "LevelError",  #245 (line in Coconut source)
    "LevelInfo",  #246 (line in Coconut source)
    "LevelOther",  #247 (line in Coconut source)
    "LevelWarn",  #248 (line in Coconut source)
    "liftHandler",  #249 (line in Coconut source)
    "liftIO",  #250 (line in Coconut source)
    "liftSubHandler",  #251 (line in Coconut source)
    "liftWidget",  #252 (line in Coconut source)
    "logDebug",  #253 (line in Coconut source)
    "logDebugS",  #254 (line in Coconut source)
    "logError",  #255 (line in Coconut source)
    "logErrorS",  #256 (line in Coconut source)
    "Logger",  #257 (line in Coconut source)
    "logInfo",  #258 (line in Coconut source)
    "logInfoS",  #259 (line in Coconut source)
    "LogLevel",  #260 (line in Coconut source)
    "logOther",  #261 (line in Coconut source)
    "logOtherS",  #262 (line in Coconut source)
    "logWarn",  #263 (line in Coconut source)
    "logWarnS",  #264 (line in Coconut source)
    "lucius",  #265 (line in Coconut source)
    "maybeAuthorized",  #266 (line in Coconut source)
    "mkMessage",  #267 (line in Coconut source)
    "NotAuthenticated",  #268 (line in Coconut source)
    "NotFound",  #269 (line in Coconut source)
    "PermissionDenied",  #270 (line in Coconut source)
    "preEscapedToHtml",  #271 (line in Coconut source)
    "pure",  #272 (line in Coconut source)
    "renderCssUrl",  #273 (line in Coconut source)
    "renderJavascriptUrl",  #274 (line in Coconut source)
    "renderMessage",  #275 (line in Coconut source)
    "runFakeHandler",  #276 (line in Coconut source)
    "ScriptLoadPosition",  #277 (line in Coconut source)
    "SessionBackend",  #278 (line in Coconut source)
    "shamlet",  #279 (line in Coconut source)
    "toHtml",  #280 (line in Coconut source)
    "toPathMultiPiece",  #281 (line in Coconut source)
    "toPathPiece",  #282 (line in Coconut source)
    "Unauthorized",  #283 (line in Coconut source)
    "unauthorizedI",  #284 (line in Coconut source)
    "WaiSubsite",  #285 (line in Coconut source)
    "WaiSubsiteRoute",  #286 (line in Coconut source)
    "WaiSubsiteWithAuth",  #287 (line in Coconut source)
    "xhamlet",  #288 (line in Coconut source)
    "yesodDispatch",  #289 (line in Coconut source)
    "yesodRender",  #290 (line in Coconut source)
    "yesodRunner",  #291 (line in Coconut source)
    "yesodSubDispatch"]  #292 (line in Coconut source)
