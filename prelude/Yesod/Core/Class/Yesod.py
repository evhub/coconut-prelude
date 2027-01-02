#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x58d33f6f

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../../prelude-source/Yesod/Core/Class/Yesod.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Yesod.Core.Class.Yesod: what a site decides. A site is a data type with Yesod
as a base class, whose fields are whatever its handlers share, such as a pool of
database connections:

    data App(pool: Pool) from Yesod:
        def __approot__(self) = ApprootStatic("https://example.com")

        def __isAuthorized__(self, route, is_write) =
            match route:
                case AdminR() = ...
                case _ = pure(Authorized())

Each method has a default. Functions such as defaultLayout find the site by
themselves, in a handler.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev144', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__)))))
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
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-3])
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



if TYPE_CHECKING:  #18 (line in Coconut source)
    import typing as T  #18 (line in Coconut source)
else:  #18 (line in Coconut source)
    try:  #18 (line in Coconut source)
        T = _coconut.typing  #18 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #18 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #18 (line in Coconut source)

from prelude.base.classes import bind  #20 (line in Coconut source)
from prelude.base.classes import mappend  #20 (line in Coconut source)
from prelude.base.classes import pure  #20 (line in Coconut source)
from prelude.base.do_notation import do  #21 (line in Coconut source)
from prelude.base.foldable import mapM  #22 (line in Coconut source)
from prelude.base.io import IO  #23 (line in Coconut source)
from prelude.base.types import Either  #24 (line in Coconut source)
from prelude.base.types import Just  #24 (line in Coconut source)
from prelude.base.types import Left  #24 (line in Coconut source)
from prelude.base.types import Maybe  #24 (line in Coconut source)
from prelude.base.types import Right  #24 (line in Coconut source)
from prelude.base.types import Unit  #24 (line in Coconut source)
from prelude.base.types import either  #24 (line in Coconut source)
from prelude.base.types import maybe  #24 (line in Coconut source)
from prelude.base.types import nothing  #24 (line in Coconut source)
from prelude.Control.Exception import bracket  #35 (line in Coconut source)
from prelude.Control.Monad import when  #36 (line in Coconut source)
from prelude.Control.Monad.Logger import LevelError  #37 (line in Coconut source)
from prelude.Control.Monad.Logger import LevelInfo  #37 (line in Coconut source)
from prelude.Control.Monad.Logger import LevelOther  #37 (line in Coconut source)
from prelude.Control.Monad.Logger import LogFunc  #37 (line in Coconut source)
from prelude.Control.Monad.Logger import LogLevel  #37 (line in Coconut source)
from prelude.Control.Monad.Logger import LogSource  #37 (line in Coconut source)
from prelude.Control.Monad.Logger import monadLoggerLog  #37 (line in Coconut source)
from prelude.Control.Monad.Logger import toLogStr  #37 (line in Coconut source)
from prelude.Control.Monad.Trans.Resource import InternalState  #47 (line in Coconut source)
from prelude.Control.Monad.Trans.Resource import closeInternalState  #47 (line in Coconut source)
from prelude.Control.Monad.Trans.Resource import createInternalState  #47 (line in Coconut source)
from prelude.Data.Aeson import object  #52 (line in Coconut source)
from prelude.Data.ByteString.Builder import toLazyByteString  #53 (line in Coconut source)
from prelude.Data.IORef import newIORef  #54 (line in Coconut source)
from prelude.Data.IORef import readIORef  #54 (line in Coconut source)
from prelude.Data.List import nub  #55 (line in Coconut source)
from prelude.Data.Maybe import fromMaybe  #56 (line in Coconut source)
from prelude.GHC.Stack import SrcLoc  #57 (line in Coconut source)
from prelude.Network.HTTP.Types import hCookie  #58 (line in Coconut source)
from prelude.Network.HTTP.Types.URI import encodePath  #59 (line in Coconut source)
from prelude.Network.Wai.Internal import KnownLength  #60 (line in Coconut source)
from prelude.Network.Wai.Internal import Request  #60 (line in Coconut source)
from prelude.Network.Wai.Internal import RequestBodyLength  #60 (line in Coconut source)
from prelude.Network.Wai.Parse import lbsBackEnd  #61 (line in Coconut source)
from prelude.Network.Wai.Parse import tempFileBackEnd  #61 (line in Coconut source)
from prelude.Network.Wai.Request import appearsSecure  #62 (line in Coconut source)
from prelude.System.Log.FastLogger import defaultBufSize  #63 (line in Coconut source)
from prelude.System.Log.FastLogger import newStdoutLoggerSet  #63 (line in Coconut source)
from prelude.System.Log.FastLogger.Date import newTimeCache  #64 (line in Coconut source)
from prelude.System.Log.FastLogger.Date import simpleTimeFormat  #64 (line in Coconut source)
from prelude.Text.Blaze.Html import Html  #65 (line in Coconut source)
from prelude.Text.Blaze.Html import preEscapedToHtml  #65 (line in Coconut source)
from prelude.Text.Hamlet import HtmlUrl  #66 (line in Coconut source)
from prelude.Text.Hamlet import Render  #66 (line in Coconut source)
from prelude.Text.Hamlet import hamlet  #66 (line in Coconut source)
from prelude.Text.Julius import Javascript  #67 (line in Coconut source)
from prelude.Text.Julius import renderJavascript  #67 (line in Coconut source)
from prelude.Control.Exception.Safe import catchAny  #68 (line in Coconut source)
from prelude.Web.ClientSession import Key  #69 (line in Coconut source)
from prelude.Web.ClientSession import defaultKeyFile  #69 (line in Coconut source)
from prelude.Web.ClientSession import getKey  #69 (line in Coconut source)
from prelude.Web.ClientSession import getKeyEnv  #69 (line in Coconut source)
from prelude.Web.ClientSession import randomIV  #69 (line in Coconut source)
from prelude.Web.Cookie import SameSiteOption  #70 (line in Coconut source)
from prelude.Web.Cookie import SetCookie  #70 (line in Coconut source)
from prelude.Web.Cookie import defaultSetCookie  #70 (line in Coconut source)
from prelude.Web.Cookie import parseCookies  #70 (line in Coconut source)
from prelude.Web.Cookie import sameSiteLax  #70 (line in Coconut source)
from prelude.Web.Cookie import sameSiteStrict  #70 (line in Coconut source)
from prelude.Yesod.Core.Content import typeHtml  #78 (line in Coconut source)
from prelude.Yesod.Core.Content import typeJson  #78 (line in Coconut source)
from prelude.Yesod.Core.Content import typePlain  #78 (line in Coconut source)
from prelude.Yesod.Core.Handler import addHeader  #79 (line in Coconut source)
from prelude.Yesod.Core.Handler import checkCsrfHeaderOrParam  #79 (line in Coconut source)
from prelude.Yesod.Core.Handler import defaultCsrfHeaderName  #79 (line in Coconut source)
from prelude.Yesod.Core.Handler import defaultCsrfParamName  #79 (line in Coconut source)
from prelude.Yesod.Core.Handler import getCurrentRoute  #79 (line in Coconut source)
from prelude.Yesod.Core.Handler import getMessages  #79 (line in Coconut source)
from prelude.Yesod.Core.Handler import getUrlRender  #79 (line in Coconut source)
from prelude.Yesod.Core.Handler import getUrlRenderParams  #79 (line in Coconut source)
from prelude.Yesod.Core.Handler import getYesod  #79 (line in Coconut source)
from prelude.Yesod.Core.Handler import notAuthenticated  #79 (line in Coconut source)
from prelude.Yesod.Core.Handler import permissionDenied  #79 (line in Coconut source)
from prelude.Yesod.Core.Handler import provideRepType  #79 (line in Coconut source)
from prelude.Yesod.Core.Handler import redirect  #79 (line in Coconut source)
from prelude.Yesod.Core.Handler import selectRep  #79 (line in Coconut source)
from prelude.Yesod.Core.Handler import setCsrfCookie  #79 (line in Coconut source)
from prelude.Yesod.Core.Handler import setCsrfCookieWithCookie  #79 (line in Coconut source)
from prelude.Yesod.Core.Handler import setUltDestCurrent  #79 (line in Coconut source)
from prelude.Yesod.Core.Handler import waiRequest  #79 (line in Coconut source)
from prelude.Yesod.Core.Handler import withUrlRenderer  #79 (line in Coconut source)
from prelude.Yesod.Core.Internal.Session import clientSessionDateCacher  #100 (line in Coconut source)
from prelude.Yesod.Core.Internal.Session import decodeClientSession  #100 (line in Coconut source)
from prelude.Yesod.Core.Internal.Session import encodeClientSession  #100 (line in Coconut source)
from prelude.Yesod.Core.Types import AddCookie  #105 (line in Coconut source)
from prelude.Yesod.Core.Types import Approot  #105 (line in Coconut source)
from prelude.Yesod.Core.Types import ApprootMaster  #105 (line in Coconut source)
from prelude.Yesod.Core.Types import ApprootRelative  #105 (line in Coconut source)
from prelude.Yesod.Core.Types import ApprootRequest  #105 (line in Coconut source)
from prelude.Yesod.Core.Types import ApprootStatic  #105 (line in Coconut source)
from prelude.Yesod.Core.Types import AuthenticationRequired  #105 (line in Coconut source)
from prelude.Yesod.Core.Types import Authorized  #105 (line in Coconut source)
from prelude.Yesod.Core.Types import AuthResult  #105 (line in Coconut source)
from prelude.Yesod.Core.Types import BadMethod  #105 (line in Coconut source)
from prelude.Yesod.Core.Types import BottomOfBody  #105 (line in Coconut source)
from prelude.Yesod.Core.Types import BottomOfHeadAsync_  #105 (line in Coconut source)
from prelude.Yesod.Core.Types import BottomOfHeadBlocking  #105 (line in Coconut source)
from prelude.Yesod.Core.Types import ClientSessionDateCache  #105 (line in Coconut source)
from prelude.Yesod.Core.Types import ErrorResponse  #105 (line in Coconut source)
from prelude.Yesod.Core.Types import FileUpload  #105 (line in Coconut source)
from prelude.Yesod.Core.Types import FileUploadDisk  #105 (line in Coconut source)
from prelude.Yesod.Core.Types import FileUploadMemory  #105 (line in Coconut source)
from prelude.Yesod.Core.Types import GWData  #105 (line in Coconut source)
from prelude.Yesod.Core.Types import HandlerFor  #105 (line in Coconut source)
from prelude.Yesod.Core.Types import Header  #105 (line in Coconut source)
from prelude.Yesod.Core.Types import InternalError  #105 (line in Coconut source)
from prelude.Yesod.Core.Types import InvalidArgs  #105 (line in Coconut source)
from prelude.Yesod.Core.Types import Local  #105 (line in Coconut source)
from prelude.Yesod.Core.Types import Location  #105 (line in Coconut source)
from prelude.Yesod.Core.Types import Logger  #105 (line in Coconut source)
from prelude.Yesod.Core.Types import NotAuthenticated  #105 (line in Coconut source)
from prelude.Yesod.Core.Types import NotFound  #105 (line in Coconut source)
from prelude.Yesod.Core.Types import PageContent  #105 (line in Coconut source)
from prelude.Yesod.Core.Types import PermissionDenied  #105 (line in Coconut source)
from prelude.Yesod.Core.Types import Remote  #105 (line in Coconut source)
from prelude.Yesod.Core.Types import SaveSession  #105 (line in Coconut source)
from prelude.Yesod.Core.Types import ScriptLoadPosition  #105 (line in Coconut source)
from prelude.Yesod.Core.Types import SessionBackend  #105 (line in Coconut source)
from prelude.Yesod.Core.Types import SessionMap  #105 (line in Coconut source)
from prelude.Yesod.Core.Types import TypedContent  #105 (line in Coconut source)
from prelude.Yesod.Core.Types import Unauthorized  #105 (line in Coconut source)
from prelude.Yesod.Core.Types import WidgetData  #105 (line in Coconut source)
from prelude.Yesod.Core.Types import WidgetFor  #105 (line in Coconut source)
from prelude.Yesod.Core.Types import handlerFor  #105 (line in Coconut source)
from prelude.Yesod.Core.Types import inHandler  #105 (line in Coconut source)
from prelude.Yesod.Core.Types import loggerPutStr  #105 (line in Coconut source)
from prelude.Yesod.Core.Types import runWidgetFor  #105 (line in Coconut source)
from prelude.Yesod.Core.Widget import setTitle  #151 (line in Coconut source)
from prelude.Yesod.Core.Widget import toWidget  #151 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #154 (line in Coconut source)
if TYPE_CHECKING:  #154 (line in Coconut source)
    _H = _coconut.TypeAliasType("_H", 'HandlerFor[T.Any, _coconut_typevar_A_0]', type_params=(_coconut_typevar_A_0,))  # type: _coconut.typing.TypeAlias  #154 (line in Coconut source)
else:  #154 (line in Coconut source)
    _H = _coconut_type_alias('_H', 'HandlerFor[T.Any, _coconut_typevar_A_0]', _coconut.globals(), None, None, (_coconut_typevar_A_0,))  #154 (line in Coconut source)



_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #336 (line in Coconut source)
_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #343 (line in Coconut source)
class Yesod():  #157 (line in Coconut source)
    """
    class RenderRoute site => Yesod site
    -- a base class for sites
    """  #161 (line in Coconut source)

    def __approot__(self) -> Approot[T.Any]:  #163 (line in Coconut source)
        """
        approot :: Approot site
        -- what comes before routes in URLs: where the request was sent, unless
        --  that isn't known
        """  #168 (line in Coconut source)
        return guessApproot  #169 (line in Coconut source)


    @_coconut_tco  #171 (line in Coconut source)
    def __catchHandlerExceptions__(  #171 (line in Coconut source)
        self,  #172 (line in Coconut source)
        action: IO[T.Any],  #173 (line in Coconut source)
        handler: _coconut.typing.Callable[[BaseException], IO[T.Any]]  #174 (line in Coconut source)
        ) -> IO[T.Any]:  #175 (line in Coconut source)
        """
        catchHandlerExceptions :: MonadUnliftIO m => site -> m a -> (SomeException -> m a) -> m a
        """  #178 (line in Coconut source)
        return _coconut_tail_call_of(catchAny)(action, handler)  #179 (line in Coconut source)


    @_coconut_tco  #181 (line in Coconut source)
    def __errorHandler__(self, err: ErrorResponse) -> _H[TypedContent]:  #181 (line in Coconut source)
        """
        errorHandler :: ErrorResponse -> HandlerFor site TypedContent
        """  #184 (line in Coconut source)
        return _coconut_tail_call_of(defaultErrorHandler)(err)  #185 (line in Coconut source)


    @_coconut_tco  #187 (line in Coconut source)
    def __defaultLayout__(self, widget: WidgetFor[T.Any, T.Any]) -> _H[Html]:  #187 (line in Coconut source)
        """
        defaultLayout :: WidgetFor site () -> HandlerFor site Html
        -- the page around a widget. To change it, use widgetToPageContent.
        """  #191 (line in Coconut source)
        return _coconut_tail_call_of(_plain_layout)(widget)  #192 (line in Coconut source)


    def __urlParamRenderOverride__(  #194 (line in Coconut source)
        self,  #195 (line in Coconut source)
        route: T.Any,  #196 (line in Coconut source)
        query: _coconut.typing.Sequence[(_coconut.typing.Tuple[str, str])]  #197 (line in Coconut source)
        ) -> Maybe[str]:  #198 (line in Coconut source)
        """
        urlParamRenderOverride :: site -> Route site -> [(Text, Text)] -> Maybe Builder
        -- URLs for some routes, such as of files that are on another server
        """  #202 (line in Coconut source)
        return nothing  #203 (line in Coconut source)


    @_coconut_tco  #205 (line in Coconut source)
    def __isAuthorized__(self, route: T.Any, is_write: bool) -> _H[AuthResult]:  #205 (line in Coconut source)
        """
        isAuthorized :: Route site -> Bool -> HandlerFor site AuthResult
        -- who can see a route, or if it's a write request, change things by it
        """  #209 (line in Coconut source)
        return _coconut_tail_call_of(pure)(Authorized())  #210 (line in Coconut source)


    @_coconut_tco  #212 (line in Coconut source)
    def __isWriteRequest__(self, route: T.Any) -> _H[bool]:  #212 (line in Coconut source)
        """
        isWriteRequest :: Route site -> HandlerFor site Bool
        """  #215 (line in Coconut source)
        return _coconut_tail_call_of(waiRequest.__fmap__)(  #216 (line in Coconut source)
            lambda req: req.requestMethod not in (b"GET", b"HEAD", b"OPTIONS", b"TRACE"))  #217 (line in Coconut source)


    def __authRoute__(self) -> Maybe[T.Any]:  #220 (line in Coconut source)
        """
        authRoute :: site -> Maybe (Route site)
        -- where to log in
        """  #224 (line in Coconut source)
        return nothing  #225 (line in Coconut source)


    @_coconut_tco  #227 (line in Coconut source)
    def __cleanPath__(self, pieces: _coconut.typing.Sequence[str]) -> Either[_coconut.typing.Sequence[str], _coconut.typing.Sequence[str]]:  #227 (line in Coconut source)
        """
        cleanPath :: site -> [Text] -> Either [Text] [Text]
        -- the pieces of a path to find a route by, or those of the path to
        --  redirect to: without the empty ones
        """  #232 (line in Coconut source)
        _coconut_where_corrected_0 = [s for s in pieces if s]  #238 (line in Coconut source)

        if _coconut_where_corrected_0 == [*pieces,]:  #234 (line in Coconut source)
            return _coconut_tail_call_of(Right)([s[1:] if _is_dashes(s) else s for s in pieces])  #234 (line in Coconut source)
        return _coconut_tail_call_of(Left)(_coconut_where_corrected_0)  #236 (line in Coconut source)


    def __joinPath__(self, root: str, pieces: _coconut.typing.Sequence[str], query: _coconut.typing.Sequence[(_coconut.typing.Tuple[str, str])]) -> str:  #240 (line in Coconut source)
        """
        joinPath :: site -> Text -> [Text] -> [(Text, Text)] -> Builder
        -- a URL, the opposite of cleanPath
        """  #244 (line in Coconut source)
        return root + toLazyByteString(  #245 (line in Coconut source)
            encodePath(  #246 (line in Coconut source)
                ["-" + s if _is_dashes(s) else s for s in pieces] or ["",], [  #247 (line in Coconut source)
                    (name.encode(), Just(value.encode()) if value else nothing)  #249 (line in Coconut source)
                    for name, value in query])  #250 (line in Coconut source)
            ).decode("utf-8", "replace")  #253 (line in Coconut source)


    @_coconut_tco  #255 (line in Coconut source)
    def __addStaticContent__(  #255 (line in Coconut source)
        self,  #256 (line in Coconut source)
        extension: str,  #257 (line in Coconut source)
        mime_type: str,  #258 (line in Coconut source)
        content: bytes  #259 (line in Coconut source)
        ) -> _H[Maybe[Either[str, (_coconut.typing.Tuple[T.Any, _coconut.typing.Sequence[(_coconut.typing.Tuple[str, str])]])]]]:  #260 (line in Coconut source)
        """
        addStaticContent ::
            Text -> Text -> ByteString -> HandlerFor site (Maybe (Either Text (Route site, [(Text, Text)])))
        -- puts a page's styles or scripts into a file, and gives its URL or
        --  route. With Nothing, they're put into the page.
        """  #266 (line in Coconut source)
        return _coconut_tail_call_of(pure)(nothing)  #267 (line in Coconut source)


    @_coconut_tco  #269 (line in Coconut source)
    def __maximumContentLength__(self, route: Maybe[T.Any]) -> Maybe[int]:  #269 (line in Coconut source)
        """
        maximumContentLength :: site -> Maybe (Route site) -> Maybe Word64
        -- of a request's body: two megabytes
        """  #273 (line in Coconut source)
        return _coconut_tail_call_of(Just)(2 * 1024 * 1024)  #274 (line in Coconut source)


    @_coconut_tco  #276 (line in Coconut source)
    def __maximumContentLengthIO__(self, route: Maybe[T.Any]) -> IO[Maybe[int]]:  #276 (line in Coconut source)
        """
        maximumContentLengthIO :: site -> Maybe (Route site) -> IO (Maybe Word64)
        """  #279 (line in Coconut source)
        return _coconut_tail_call_of(IO.__pure__)(self.__maximumContentLength__(route))  #280 (line in Coconut source)


    def __makeLogger__(self) -> IO[Logger]:  #282 (line in Coconut source)
        """
        makeLogger :: site -> IO Logger
        """  #285 (line in Coconut source)
        return defaultMakeLogger  #286 (line in Coconut source)


    @_coconut_tco  #288 (line in Coconut source)
    def __messageLoggerSource__(self, logger: Logger) -> LogFunc:  #288 (line in Coconut source)
        """
        messageLoggerSource :: site -> Logger -> Loc -> LogSource -> LogLevel -> LogStr -> IO ()
        """  #291 (line in Coconut source)
        return _coconut_tail_call_of(defaultMessageLoggerSource)(self.__shouldLogIO__, logger)  #292 (line in Coconut source)


    @_coconut_tco  #294 (line in Coconut source)
    def __jsLoader__(self) -> ScriptLoadPosition:  #294 (line in Coconut source)
        """
        jsLoader :: site -> ScriptLoadPosition site
        """  #297 (line in Coconut source)
        return _coconut_tail_call_of(BottomOfBody)()  #298 (line in Coconut source)


    def __jsAttributes__(self) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[str, str])]:  #300 (line in Coconut source)
        """
        jsAttributes :: site -> [(Text, Text)]
        -- what the page's own <script> has
        """  #304 (line in Coconut source)
        return []  #305 (line in Coconut source)


    @_coconut_tco  #307 (line in Coconut source)
    def __jsAttributesHandler__(self) -> _H[_coconut.typing.Sequence[(_coconut.typing.Tuple[str, str])]]:  #307 (line in Coconut source)
        """
        jsAttributesHandler :: HandlerFor site [(Text, Text)]
        """  #310 (line in Coconut source)
        return _coconut_tail_call_of(pure)(self.__jsAttributes__())  #311 (line in Coconut source)


    @_coconut_tco  #313 (line in Coconut source)
    def __makeSessionBackend__(self) -> IO[Maybe[SessionBackend]]:  #313 (line in Coconut source)
        """
        makeSessionBackend :: site -> IO (Maybe SessionBackend)
        -- where sessions are kept: in cookies, for two hours after they were
        --  last used. Nothing is for no sessions.
        """  #318 (line in Coconut source)
        return _coconut_tail_call_of(defaultClientSessionBackend(120, defaultKeyFile).__fmap__)(Just)  #319 (line in Coconut source)


    @_coconut_tco  #321 (line in Coconut source)
    def __fileUpload__(self, size: RequestBodyLength) -> FileUpload:  #321 (line in Coconut source)
        """
        fileUpload :: site -> RequestBodyLength -> FileUpload
        -- where to put files: in memory if they're all small, or on the disk
        """  #325 (line in Coconut source)
        _coconut_case_match_to_0 = size  #326 (line in Coconut source)
        _coconut_case_match_check_0 = False  # type: _coconut.bool  #327 (line in Coconut source)
        if TYPE_CHECKING:  #327 (line in Coconut source)
            _coconut_match_set_name_n = _coconut.unmatched  #327 (line in Coconut source)
            n = _coconut.unmatched  #327 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, KnownLength if TYPE_CHECKING or _coconut_type(KnownLength) is _coconut_type else _coconut_checkable(KnownLength)):  #327 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, KnownLength, 'KnownLength', 1)  # type: _coconut_matched_fields  #327 (line in Coconut source)
            if _coconut_match_temp_0 is not None:  #327 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_match_temp_0[0]  #327 (line in Coconut source)
                _coconut_case_match_check_0 = True  #327 (line in Coconut source)
        if _coconut_case_match_check_0:  #327 (line in Coconut source)
            n = _coconut_match_set_name_n  #327 (line in Coconut source)
        if _coconut_case_match_check_0 and not (n <= 50000):  #327 (line in Coconut source)
            _coconut_case_match_check_0 = False  #327 (line in Coconut source)

        if _coconut_case_match_check_0 is True:  #327 (line in Coconut source)
            if TYPE_CHECKING:  #327 (line in Coconut source)
                assert n <= 50000  #327 (line in Coconut source)
            return _coconut_tail_call_of(FileUploadMemory)(lbsBackEnd)  #327 (line in Coconut source)
        return _coconut_tail_call_of(FileUploadDisk)(tempFileBackEnd)  #328 (line in Coconut source)


    @_coconut_tco  #330 (line in Coconut source)
    def __shouldLogIO__(self, source: LogSource, level: LogLevel) -> IO[bool]:  #330 (line in Coconut source)
        """
        shouldLogIO :: site -> LogSource -> LogLevel -> IO Bool
        """  #333 (line in Coconut source)
        return _coconut_tail_call_of(defaultShouldLogIO)(source, level)  #334 (line in Coconut source)


    @_coconut_tco  #336 (line in Coconut source)
    def __yesodMiddleware__(self, handler: _H[_coconut_typevar_A_1]) -> _H[_coconut_typevar_A_1]:  #336 (line in Coconut source)
        """
        yesodMiddleware :: ToTypedContent res => HandlerFor site res -> HandlerFor site res
        -- what goes around every handler, which is what checks isAuthorized
        """  #340 (line in Coconut source)
        return _coconut_tail_call_of(defaultYesodMiddleware)(handler)  #341 (line in Coconut source)


    @_coconut_tco  #343 (line in Coconut source)
    def __yesodWithInternalState__(self, route: Maybe[T.Any], func: _coconut.typing.Callable[[InternalState], IO[_coconut_typevar_A_2]]) -> IO[_coconut_typevar_A_2]:  #343 (line in Coconut source)
        """
        yesodWithInternalState :: site -> Maybe (Route site) -> (InternalState -> IO a) -> IO a
        """  #350 (line in Coconut source)
        return _coconut_tail_call_of(bracket)(createInternalState, closeInternalState, func)  #351 (line in Coconut source)


    @_coconut_tco  #353 (line in Coconut source)
    def __defaultMessageWidget__(  #353 (line in Coconut source)
        self,  #354 (line in Coconut source)
        title: _coconut.typing.Union[Html, str],  #355 (line in Coconut source)
        body: HtmlUrl[T.Any]  #356 (line in Coconut source)
        ) -> WidgetFor[T.Any, Unit]:  #357 (line in Coconut source)
        """
        defaultMessageWidget :: Html -> HtmlUrl (Route site) -> WidgetFor site ()
        -- what the pages for errors have in them
        """  #361 (line in Coconut source)
        return _coconut_tail_call_of((bind))(setTitle(title), const(  #362 (line in Coconut source)
            toWidget(hamlet("<h1>#{title}\n^{body}", title=title, body=body))))  #363 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #362 (line in Coconut source)

def _is_dashes(s: str) -> bool:  #367 (line in Coconut source)
    return not s.strip("-")  #367 (line in Coconut source)


# The site's methods, as functions:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_dashes)  #367 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #373 (line in Coconut source)

@_coconut_tco  #373 (line in Coconut source)
def _by_site(func: _coconut.typing.Callable[[T.Any], _H[_coconut_typevar_A_3]]) -> _H[_coconut_typevar_A_3]:  #373 (line in Coconut source)
    return _coconut_tail_call_of((bind))(T.cast(T.Any, getYesod), func)  #373 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_by_site)  #373 (line in Coconut source)


@inHandler  #376 (line in Coconut source)
@_coconut_tco  #377 (line in Coconut source)
@_coconut_lazy_annotated  #377 (line in Coconut source)
def defaultLayout(widget: WidgetFor[T.Any, T.Any]) -> HandlerFor[T.Any, Html]:  #377 (line in Coconut source)
    """
    defaultLayout :: Yesod site => WidgetFor site () -> HandlerFor site Html
    -- a whole page, with the site's layout
    """  #381 (line in Coconut source)
    return _coconut_tail_call_of(_by_site)(_coconut.operator.methodcaller("__defaultLayout__", widget))  #382 (line in Coconut source)



@inHandler  #385 (line in Coconut source)
@_coconut_tco  #386 (line in Coconut source)
@_coconut_lazy_annotated  #386 (line in Coconut source)
def isAuthorized(route: T.Any, is_write: bool) -> HandlerFor[T.Any, AuthResult]:  #386 (line in Coconut source)
    """
    isAuthorized :: Yesod site => Route site -> Bool -> HandlerFor site AuthResult
    """  #389 (line in Coconut source)
    return _coconut_tail_call_of(_by_site)(_coconut.operator.methodcaller("__isAuthorized__", route, is_write))  #390 (line in Coconut source)



@inHandler  #393 (line in Coconut source)
@_coconut_tco  #394 (line in Coconut source)
@_coconut_lazy_annotated  #394 (line in Coconut source)
def isWriteRequest(route: T.Any) -> HandlerFor[T.Any, bool]:  #394 (line in Coconut source)
    """
    isWriteRequest :: Yesod site => Route site -> HandlerFor site Bool
    """  #397 (line in Coconut source)
    return _coconut_tail_call_of(_by_site)(_coconut.operator.methodcaller("__isWriteRequest__", route))  #398 (line in Coconut source)


#: jsAttributesHandler :: Yesod site => HandlerFor site [(Text, Text)]

jsAttributesHandler: HandlerFor[T.Any, _coconut.typing.Sequence[(_coconut.typing.Tuple[str, str])]] = _by_site(  #402 (line in Coconut source)
    ((lambda _coconut_obj: _coconut_obj.__jsAttributesHandler__()) if TYPE_CHECKING else _coconut.operator.methodcaller("__jsAttributesHandler__")))  #403 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(),  #402 (line in Coconut source)
    _coconut.globals())  #403 (line in Coconut source)


def defaultMessageWidget(  #407 (line in Coconut source)
    title: _coconut.typing.Union[Html, str],  #408 (line in Coconut source)
    body: HtmlUrl[T.Any]  #409 (line in Coconut source)
    ) -> WidgetFor[T.Any, Unit]:  #410 (line in Coconut source)
    """
    defaultMessageWidget :: Yesod site => Html -> HtmlUrl (Route site) -> WidgetFor site ()
    """  #413 (line in Coconut source)
    return T.cast(T.Any, _by_site(_coconut.operator.methodcaller("__defaultMessageWidget__", title, body)))  #414 (line in Coconut source)


# Where the site is:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(defaultMessageWidget)  #407 (line in Coconut source)


@_coconut_tco  #420 (line in Coconut source)
def resolveApproot(site: T.Any, req: Request) -> str:  #420 (line in Coconut source)
    """
    resolveApproot :: Yesod master => master -> Request -> ResolvedApproot
    """  #423 (line in Coconut source)
    return _coconut_tail_call_of(getApprootText)(site.__approot__(), site, req)  #424 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(resolveApproot)  #420 (line in Coconut source)


if TYPE_CHECKING:  #427 (line in Coconut source)
    @_coconut_tco  #427 (line in Coconut source)
    def getApprootText(root: Approot[T.Any], site: T.Any, req: Request) -> str:  #427 (line in Coconut source)
        """
    getApprootText :: Approot site -> site -> Request -> Text
    """  #427 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #427 (line in Coconut source)
            if _coconut.isinstance(root, _coconut.unhandled_data_type(ApprootRelative, 0)[0] or ApprootRelative) or _coconut.isinstance(root, _coconut.unhandled_data_type(ApprootStatic, 1)[0] or ApprootStatic) or _coconut.isinstance(root, _coconut.unhandled_data_type(ApprootMaster, 1)[0] or ApprootMaster) or _coconut.isinstance(root, _coconut.unhandled_data_type(ApprootRequest, 1)[0] or ApprootRequest):  #427 (line in Coconut source)
                pass  #427 (line in Coconut source)
            else:  #427 (line in Coconut source)
                _coconut.match_must_be_total(root)  #427 (line in Coconut source)
        _coconut_case_fields_0 = _coconut_match_fields(None, ApprootRelative, 'ApprootRelative', 0)  # type: _coconut_matched_fields  #432 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, ApprootStatic, 'ApprootStatic', 1)  # type: _coconut_matched_fields  #433 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, ApprootMaster, 'ApprootMaster', 1)  # type: _coconut_matched_fields  #434 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, ApprootRequest, 'ApprootRequest', 1)  # type: _coconut_matched_fields  #435 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(ApprootRelative, _coconut.typing.cast(ApprootRelative, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #432 (line in Coconut source)
        if _coconut.is_instance(root, _coconut_case_instance_0):  #432 (line in Coconut source)
            return ""  #432 (line in Coconut source)
        if _coconut.isinstance(root, ApprootStatic):  #433 (line in Coconut source)
            _coconut_case_root_0 = _coconut.data_fields_tuple(_coconut.fields_of(ApprootStatic)(root))[0]  #433 (line in Coconut source)
            return _coconut_case_root_0  #433 (line in Coconut source)
        if _coconut.isinstance(root, ApprootMaster):  #434 (line in Coconut source)
            _coconut_case_func_0 = _coconut.data_fields_tuple(_coconut.fields_of(ApprootMaster)(root))[0]  #434 (line in Coconut source)
            return _coconut_case_func_0(site)  #434 (line in Coconut source)
        if _coconut.isinstance(root, ApprootRequest):  #435 (line in Coconut source)
            _coconut_case_func_1 = _coconut.data_fields_tuple(_coconut.fields_of(ApprootRequest)(root))[0]  #435 (line in Coconut source)
            return _coconut_case_func_1(site, req)  #435 (line in Coconut source)


        raise _coconut.NotImplementedError  #427 (line in Coconut source)
else:  #427 (line in Coconut source)
    @_coconut_tco  #427 (line in Coconut source)
    @_coconut_match_params('1 root, site, req', {"root": 'Approot[T.Any]', "site": 'T.Any', "req": 'Request', "return": 'str'})  #427 (line in Coconut source)
    def getApprootText(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #427 (line in Coconut source)
        """
    getApprootText :: Approot site -> site -> Request -> Text
    """  #427 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #427 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #427 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #427 (line in Coconut source)
        if not _coconut_match_check_0:  #432 (line in Coconut source)
            if _coconut_match_args_len == 3:  #432 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0]  #432 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_1, ApprootRelative if TYPE_CHECKING or _coconut_type(ApprootRelative) is _coconut_type else _coconut_checkable(ApprootRelative)):  #432 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_fields(_coconut_match_temp_1, ApprootRelative, 'ApprootRelative', 0)  # type: _coconut_matched_fields  #432 (line in Coconut source)
                    if _coconut_match_temp_2 is not None:  #432 (line in Coconut source)
                        if not _coconut_match_kwargs:  #432 (line in Coconut source)
                            _coconut_match_check_0 = True  #432 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_2 is None:  #432 (line in Coconut source)
                        _coconut_match_check_0 = None  #432 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_1, ApprootRelative, 'ApprootRelative', 0, ())  #432 (line in Coconut source)
            if _coconut_match_check_0:  #432 (line in Coconut source)

                return ""  #432 (line in Coconut source)

        if not _coconut_match_check_0:  #433 (line in Coconut source)
            if _coconut_match_args_len == 3:  #433 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0]  #433 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_3, ApprootStatic if TYPE_CHECKING or _coconut_type(ApprootStatic) is _coconut_type else _coconut_checkable(ApprootStatic)):  #433 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_fields(_coconut_match_temp_3, ApprootStatic, 'ApprootStatic', 1)  # type: _coconut_matched_fields  #433 (line in Coconut source)
                    if _coconut_match_temp_4 is not None:  #433 (line in Coconut source)
                        _coconut_match_set_name_root = _coconut_match_temp_4[0]  #433 (line in Coconut source)
                        if not _coconut_match_kwargs:  #433 (line in Coconut source)
                            _coconut_match_check_0 = True  #433 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_4 is None:  #433 (line in Coconut source)
                        _coconut_match_check_0 = None  #433 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_3, ApprootStatic, 'ApprootStatic', 1, ())  #433 (line in Coconut source)
            if _coconut_match_check_0:  #433 (line in Coconut source)
                root = _coconut_match_set_name_root  #433 (line in Coconut source)

                return root  #433 (line in Coconut source)

        if not _coconut_match_check_0:  #434 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("site" not in _coconut_match_kwargs):  #434 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[0]  #434 (line in Coconut source)
                _coconut_match_set_name_site = _coconut_match_args[1]  #434 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_5, ApprootMaster if TYPE_CHECKING or _coconut_type(ApprootMaster) is _coconut_type else _coconut_checkable(ApprootMaster)):  #434 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_fields(_coconut_match_temp_5, ApprootMaster, 'ApprootMaster', 1)  # type: _coconut_matched_fields  #434 (line in Coconut source)
                    if _coconut_match_temp_6 is not None:  #434 (line in Coconut source)
                        _coconut_match_set_name_func = _coconut_match_temp_6[0]  #434 (line in Coconut source)
                        if not _coconut_match_kwargs:  #434 (line in Coconut source)
                            _coconut_match_check_0 = True  #434 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_6 is None:  #434 (line in Coconut source)
                        _coconut_match_check_0 = None  #434 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_5, ApprootMaster, 'ApprootMaster', 1, ())  #434 (line in Coconut source)
            if _coconut_match_check_0:  #434 (line in Coconut source)
                func = _coconut_match_set_name_func  #434 (line in Coconut source)
                site = _coconut_match_set_name_site  #434 (line in Coconut source)

                return _coconut_tail_call_of(func)(site)  #434 (line in Coconut source)

        if not _coconut_match_check_0:  #435 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("site" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("req" in _coconut_match_kwargs)):  #435 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[0]  #435 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("site")  #435 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("req")  #435 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_7, ApprootRequest if TYPE_CHECKING or _coconut_type(ApprootRequest) is _coconut_type else _coconut_checkable(ApprootRequest)):  #435 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_fields(_coconut_match_temp_7, ApprootRequest, 'ApprootRequest', 1)  # type: _coconut_matched_fields  #435 (line in Coconut source)
                    _coconut_match_set_name_site = _coconut_match_temp_8  #435 (line in Coconut source)
                    _coconut_match_set_name_req = _coconut_match_temp_9  #435 (line in Coconut source)
                    if _coconut_match_temp_10 is not None:  #435 (line in Coconut source)
                        _coconut_match_set_name_func = _coconut_match_temp_10[0]  #435 (line in Coconut source)
                        if not _coconut_match_kwargs:  #435 (line in Coconut source)
                            _coconut_match_check_0 = True  #435 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_10 is None:  #435 (line in Coconut source)
                        _coconut_match_check_0 = None  #435 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_7, ApprootRequest, 'ApprootRequest', 1, ())  #435 (line in Coconut source)
            if _coconut_match_check_0:  #435 (line in Coconut source)
                func = _coconut_match_set_name_func  #435 (line in Coconut source)
                site = _coconut_match_set_name_site  #435 (line in Coconut source)
                req = _coconut_match_set_name_req  #435 (line in Coconut source)

                return _coconut_tail_call_of(func)(site, req)  #435 (line in Coconut source)



        if not _coconut_match_check_0:  #427 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def getApprootText', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #427 (line in Coconut source)




@_coconut_tco  #438 (line in Coconut source)
def guessApprootOr(fallback: Approot[T.Any]) -> Approot[T.Any]:  #438 (line in Coconut source)
    """
    guessApprootOr :: Approot site -> Approot site
    -- from the request's Host header, or if it has none, the fallback
    """  #442 (line in Coconut source)
    return _coconut_tail_call_of(ApprootRequest)(lambda site, req: maybe(  #443 (line in Coconut source)
        getApprootText(fallback, site, req),  #444 (line in Coconut source)
        lambda host: (  #445 (line in Coconut source)
            ("https://" if appearsSecure(req) else "http://") + host.decode("latin-1")),  #446 (line in Coconut source)
        req.requestHeaderHost))  #448 (line in Coconut source)


#: guessApproot :: Approot site
if not TYPE_CHECKING: _coconut_lazy_annotate_def(guessApprootOr)  #438 (line in Coconut source)


guessApproot: Approot[T.Any] = guessApprootOr(ApprootRelative())  #453 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #453 (line in Coconut source)


# Logging:


#: defaultMakeLogger :: IO Logger
#: -- one that writes to stdout
defaultMakeLogger: IO[Logger] = newStdoutLoggerSet(defaultBufSize).__bind__(  #461 (line in Coconut source)
    lambda logs: newTimeCache(simpleTimeFormat).__fmap__(_coconut_partial(Logger, logs)))  #462 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #461 (line in Coconut source)


def defaultMessageLoggerSource(  #466 (line in Coconut source)
    should_log: _coconut.typing.Callable[[LogSource, LogLevel], IO[bool]],  #467 (line in Coconut source)
    logger: Logger  #468 (line in Coconut source)
    ) -> LogFunc:  #469 (line in Coconut source)
    """
    defaultMessageLoggerSource ::
        (LogSource -> LogLevel -> IO Bool) -> Logger -> Loc -> LogSource -> LogLevel -> LogStr -> IO ()
    """  #473 (line in Coconut source)
    return lambda loc, source, level, msg: should_log(source, level).__bind__(  #474 (line in Coconut source)
        lambda wanted: when(  #475 (line in Coconut source)
            wanted,  #476 (line in Coconut source)
            formatLogMessage(logger.loggerDate, loc, source, level, msg).__bind__(  #477 (line in Coconut source)
                _coconut_partial(loggerPutStr, logger))))  #478 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(defaultMessageLoggerSource)  #466 (line in Coconut source)


@_coconut_tco  #484 (line in Coconut source)
def defaultShouldLogIO(source: LogSource, level: LogLevel) -> IO[bool]:  #484 (line in Coconut source)
    """
    defaultShouldLogIO :: LogSource -> LogLevel -> IO Bool
    -- everything but debugging
    """  #488 (line in Coconut source)
    return _coconut_tail_call_of(IO.__pure__)(level >= LevelInfo())  #489 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(defaultShouldLogIO)  #484 (line in Coconut source)


@_coconut_tco  #492 (line in Coconut source)
def formatLogMessage(  #492 (line in Coconut source)
    get_date: IO[str],  #493 (line in Coconut source)
    loc: SrcLoc,  #494 (line in Coconut source)
    source: LogSource,  #495 (line in Coconut source)
    level: LogLevel,  #496 (line in Coconut source)
    msg: T.Any  #497 (line in Coconut source)
    ) -> IO[str]:  #498 (line in Coconut source)
    """
    formatLogMessage :: IO ZonedDate -> Loc -> LogSource -> LogLevel -> LogStr -> IO LogStr
    """  #501 (line in Coconut source)
    _coconut_where_name_0 = (  #505 (line in Coconut source)
        level.name  #506 (line in Coconut source)
        if (isinstance)(level, LevelOther)  #507 (line in Coconut source)
        else type(level).__name__.removeprefix("Level"))  #508 (line in Coconut source)
    _coconut_where_from_source_0 = "#" + source if source else ""  #510 (line in Coconut source)
    _coconut_where_place_0 = (  #511 (line in Coconut source)
        f" @({loc.srcLocModule} {loc.srcLocFile}:{loc.srcLocStartLine})"  #512 (line in Coconut source)
        if loc.srcLocFile  #513 (line in Coconut source)
        else "")  #514 (line in Coconut source)


    # Middleware:


    return _coconut_tail_call_of(get_date.__fmap__)(  #502 (line in Coconut source)
        lambda now: f"{now} [{_coconut_where_name_0}{_coconut_where_from_source_0}] {toLogStr(msg)}{_coconut_where_place_0}\n")  #503 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(formatLogMessage)  #492 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #522 (line in Coconut source)

@do  #521 (line in Coconut source)
@_coconut_lazy_annotated  #522 (line in Coconut source)
async def defaultYesodMiddleware(  #522 (line in Coconut source)
    handler: HandlerFor[T.Any, _coconut_typevar_A_4]  #523 (line in Coconut source)
    ) -> HandlerFor[T.Any, _coconut_typevar_A_4]:  #524 (line in Coconut source)
    """
    defaultYesodMiddleware :: Yesod site => HandlerFor site res -> HandlerFor site res
    """  #527 (line in Coconut source)
    await addHeader("Vary", "Accept, Accept-Language")  #528 (line in Coconut source)
    await addHeader("X-XSS-Protection", "1; mode=block")  #529 (line in Coconut source)
    await authorizationCheck  #530 (line in Coconut source)
    return handler  #531 (line in Coconut source)



@_coconut_tco  #534 (line in Coconut source)
def _login(route: T.Any) -> _H[T.Any]:  #534 (line in Coconut source)
    """Sends people to log in, and programs an error."""  #535 (line in Coconut source)
    return _coconut_tail_call_of(selectRep)(  #536 (line in Coconut source)
        provideRepType(  #537 (line in Coconut source)
            typeHtml, (bind)(T.cast(T.Any, setUltDestCurrent), const(redirect(route)))),  #538 (line in Coconut source)
        provideRepType(typeJson, notAuthenticated))  #540 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_login)  #534 (line in Coconut source)


if TYPE_CHECKING:  #544 (line in Coconut source)
    @_coconut_tco  #544 (line in Coconut source)
    def _enforced(result: AuthResult, site: T.Any) -> HandlerFor[T.Any, T.Any]:  #544 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #544 (line in Coconut source)
            if _coconut.isinstance(result, _coconut.unhandled_data_type(Authorized, 0)[0] or Authorized) or _coconut.isinstance(result, _coconut.unhandled_data_type(AuthenticationRequired, 0)[0] or AuthenticationRequired) or _coconut.isinstance(result, _coconut.unhandled_data_type(Unauthorized, 1)[0] or Unauthorized):  #544 (line in Coconut source)
                pass  #544 (line in Coconut source)
            else:  #544 (line in Coconut source)
                _coconut.match_must_be_total(result)  #544 (line in Coconut source)
        _coconut_case_fields_4 = _coconut_match_fields(None, Authorized, 'Authorized', 0)  # type: _coconut_matched_fields  #546 (line in Coconut source)
        _coconut_case_fields_5 = _coconut_match_fields(None, AuthenticationRequired, 'AuthenticationRequired', 0)  # type: _coconut_matched_fields  #547 (line in Coconut source)
        _coconut_case_fields_6 = _coconut_match_fields(None, Unauthorized, 'Unauthorized', 1)  # type: _coconut_matched_fields  #549 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(Authorized, _coconut.typing.cast(Authorized, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #546 (line in Coconut source)
        if _coconut.is_instance(result, _coconut_case_instance_1):  #546 (line in Coconut source)
            return pure(())  #546 (line in Coconut source)
        _coconut_case_instance_2 = _coconut.instance_of(AuthenticationRequired, _coconut.typing.cast(AuthenticationRequired, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #547 (line in Coconut source)
        if _coconut.is_instance(result, _coconut_case_instance_2):  #547 (line in Coconut source)
            return maybe(notAuthenticated, _login, site.__authRoute__())  #548 (line in Coconut source)
        if _coconut.isinstance(result, Unauthorized):  #549 (line in Coconut source)
            reason = _coconut.data_fields_tuple(_coconut.fields_of(Unauthorized)(result))[0]  #549 (line in Coconut source)
            return permissionDenied(reason)  #549 (line in Coconut source)


        raise _coconut.NotImplementedError  #544 (line in Coconut source)
else:  #544 (line in Coconut source)
    @_coconut_tco  #544 (line in Coconut source)
    @_coconut_match_params('1 result, site', {"result": 'AuthResult', "site": 'T.Any', "return": 'HandlerFor[T.Any, T.Any]'})  #544 (line in Coconut source)
    def _enforced(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #544 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #544 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #544 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #544 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #544 (line in Coconut source)
        if not _coconut_match_check_1:  #546 (line in Coconut source)
            if _coconut_match_args_len == 2:  #546 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[0]  #546 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_11, Authorized if TYPE_CHECKING or _coconut_type(Authorized) is _coconut_type else _coconut_checkable(Authorized)):  #546 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_fields(_coconut_match_temp_11, Authorized, 'Authorized', 0)  # type: _coconut_matched_fields  #546 (line in Coconut source)
                    if _coconut_match_temp_12 is not None:  #546 (line in Coconut source)
                        if not _coconut_match_kwargs:  #546 (line in Coconut source)
                            _coconut_match_check_1 = True  #546 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_12 is None:  #546 (line in Coconut source)
                        _coconut_match_check_1 = None  #546 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_11, Authorized, 'Authorized', 0, ())  #546 (line in Coconut source)
            if _coconut_match_check_1:  #546 (line in Coconut source)

                return _coconut_tail_call_of(pure)(())  #546 (line in Coconut source)

        if not _coconut_match_check_1:  #547 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #547 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("site" in _coconut_match_kwargs)):  #547 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[0]  #547 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("site")  #547 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_13, AuthenticationRequired if TYPE_CHECKING or _coconut_type(AuthenticationRequired) is _coconut_type else _coconut_checkable(AuthenticationRequired)):  #547 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_fields(_coconut_match_temp_13, AuthenticationRequired, 'AuthenticationRequired', 0)  # type: _coconut_matched_fields  #547 (line in Coconut source)
                    _coconut_match_set_name_site = _coconut_match_temp_14  #547 (line in Coconut source)
                    if _coconut_match_temp_15 is not None:  #547 (line in Coconut source)
                        if not _coconut_match_kwargs:  #547 (line in Coconut source)
                            _coconut_match_check_1 = True  #547 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_15 is None:  #547 (line in Coconut source)
                        _coconut_match_check_1 = None  #547 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_13, AuthenticationRequired, 'AuthenticationRequired', 0, ())  #547 (line in Coconut source)
            if _coconut_match_check_1:  #547 (line in Coconut source)
                site = _coconut_match_set_name_site  #547 (line in Coconut source)

                return _coconut_tail_call_of(maybe)(notAuthenticated, _login, site.__authRoute__())  #548 (line in Coconut source)

        if not _coconut_match_check_1:  #549 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #549 (line in Coconut source)
            if _coconut_match_args_len == 2:  #549 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[0]  #549 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_16, Unauthorized if TYPE_CHECKING or _coconut_type(Unauthorized) is _coconut_type else _coconut_checkable(Unauthorized)):  #549 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_fields(_coconut_match_temp_16, Unauthorized, 'Unauthorized', 1)  # type: _coconut_matched_fields  #549 (line in Coconut source)
                    if _coconut_match_temp_17 is not None:  #549 (line in Coconut source)
                        _coconut_match_set_name_reason = _coconut_match_temp_17[0]  #549 (line in Coconut source)
                        if not _coconut_match_kwargs:  #549 (line in Coconut source)
                            _coconut_match_check_1 = True  #549 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_17 is None:  #549 (line in Coconut source)
                        _coconut_match_check_1 = None  #549 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_16, Unauthorized, 'Unauthorized', 1, ())  #549 (line in Coconut source)
            if _coconut_match_check_1:  #549 (line in Coconut source)
                reason = _coconut_match_set_name_reason  #549 (line in Coconut source)

                return _coconut_tail_call_of(permissionDenied)(reason)  #549 (line in Coconut source)



        if not _coconut_match_check_1:  #544 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _enforced', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_1 is None and _coconut_match_left_out_1)  #544 (line in Coconut source)




@do  #552 (line in Coconut source)
@_coconut_lazy_annotated  #553 (line in Coconut source)
async def _check_authorized(route: T.Any) -> _H[Unit]:  #553 (line in Coconut source)
    is_write = await isWriteRequest(route)  #554 (line in Coconut source)
    result = await isAuthorized(route, is_write)  #555 (line in Coconut source)
    site = await getYesod  #556 (line in Coconut source)
    return _enforced(result, site)  #557 (line in Coconut source)


#: authorizationCheck :: Yesod site => HandlerFor site ()
#: -- ends with an error, or a redirect to log in, if isAuthorized says so

authorizationCheck: HandlerFor[T.Any, Unit] = (bind)(T.cast(T.Any, getCurrentRoute),  #562 (line in Coconut source)
    (_coconut_partial(maybe, pure(()), _check_authorized)))  #563 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #562 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #567 (line in Coconut source)

@_coconut_tco  #574 (line in Coconut source)
def sslOnlyMiddleware(  #567 (line in Coconut source)
    minutes: int,  #568 (line in Coconut source)
    handler: HandlerFor[T.Any, _coconut_typevar_A_5]  #569 (line in Coconut source)
    ) -> HandlerFor[T.Any, _coconut_typevar_A_5]:  #570 (line in Coconut source)
    """
    sslOnlyMiddleware :: Int -> HandlerFor site res -> HandlerFor site res
    -- tells browsers to only use HTTPS for the next so many minutes
    """  #574 (line in Coconut source)
    return _coconut_tail_call_of((bind))(T.cast(  #575 (line in Coconut source)
        T.Any,  #576 (line in Coconut source)
        addHeader(  #577 (line in Coconut source)
            "Strict-Transport-Security", f"max-age={minutes * 60}; includeSubDomains")),  #578 (line in Coconut source)
        const(handler))  #580 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sslOnlyMiddleware)  #567 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #583 (line in Coconut source)

@_coconut_tco  #588 (line in Coconut source)
def defaultCsrfCheckMiddleware(  #583 (line in Coconut source)
    handler: HandlerFor[T.Any, _coconut_typevar_A_6]  #584 (line in Coconut source)
    ) -> HandlerFor[T.Any, _coconut_typevar_A_6]:  #585 (line in Coconut source)
    """
    defaultCsrfCheckMiddleware :: Yesod site => HandlerFor site res -> HandlerFor site res
    """  #588 (line in Coconut source)
    return _coconut_tail_call_of(csrfCheckMiddleware)(  #589 (line in Coconut source)
        handler,  #590 (line in Coconut source)
        (bind)(T.cast(T.Any, getCurrentRoute), _coconut_partial(maybe, pure(False), isWriteRequest)),  #591 (line in Coconut source)
        defaultCsrfHeaderName,  #592 (line in Coconut source)
        defaultCsrfParamName)  #593 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(defaultCsrfCheckMiddleware)  #583 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #598 (line in Coconut source)

@do  #597 (line in Coconut source)
@_coconut_lazy_annotated  #598 (line in Coconut source)
async def csrfCheckMiddleware(  #598 (line in Coconut source)
    handler: HandlerFor[T.Any, _coconut_typevar_A_7],  #599 (line in Coconut source)
    should_check: HandlerFor[T.Any, bool],  #600 (line in Coconut source)
    header: str,  #601 (line in Coconut source)
    param: str  #602 (line in Coconut source)
    ) -> HandlerFor[T.Any, _coconut_typevar_A_7]:  #603 (line in Coconut source)
    """
    csrfCheckMiddleware ::
        HandlerFor site res -> HandlerFor site Bool -> CI ByteString -> Text -> HandlerFor site res
    -- only goes on with requests that have the session's token
    """  #608 (line in Coconut source)
    is_needed = await should_check  #609 (line in Coconut source)
    await when(is_needed, checkCsrfHeaderOrParam(header, param))  #610 (line in Coconut source)
    return handler  #611 (line in Coconut source)



_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #614 (line in Coconut source)

@_coconut_tco  #619 (line in Coconut source)
def defaultCsrfSetCookieMiddleware(  #614 (line in Coconut source)
    handler: HandlerFor[T.Any, _coconut_typevar_A_8]  #615 (line in Coconut source)
    ) -> HandlerFor[T.Any, _coconut_typevar_A_8]:  #616 (line in Coconut source)
    """
    defaultCsrfSetCookieMiddleware :: HandlerFor site res -> HandlerFor site res
    """  #619 (line in Coconut source)
    return _coconut_tail_call_of((bind))(T.cast(T.Any, setCsrfCookie), const(handler))  #620 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(defaultCsrfSetCookieMiddleware)  #614 (line in Coconut source)


_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #623 (line in Coconut source)

@_coconut_tco  #629 (line in Coconut source)
def csrfSetCookieMiddleware(  #623 (line in Coconut source)
    handler: HandlerFor[T.Any, _coconut_typevar_A_9],  #624 (line in Coconut source)
    cookie: SetCookie  #625 (line in Coconut source)
    ) -> HandlerFor[T.Any, _coconut_typevar_A_9]:  #626 (line in Coconut source)
    """
    csrfSetCookieMiddleware :: HandlerFor site res -> SetCookie -> HandlerFor site res
    """  #629 (line in Coconut source)
    return _coconut_tail_call_of((bind))(T.cast(T.Any, setCsrfCookieWithCookie(cookie)), const(handler))  #630 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(csrfSetCookieMiddleware)  #623 (line in Coconut source)


_coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", infer_variance=True)  #633 (line in Coconut source)

@_coconut_tco  #639 (line in Coconut source)
def defaultCsrfMiddleware(handler: HandlerFor[T.Any, _coconut_typevar_A_10]) -> HandlerFor[T.Any, _coconut_typevar_A_10]:  #633 (line in Coconut source)
    """
    defaultCsrfMiddleware :: Yesod site => HandlerFor site res -> HandlerFor site res
    -- protects every request that changes things from being sent by other sites:
    --      def __yesodMiddleware__(self, handler) =
    --          defaultYesodMiddleware(defaultCsrfMiddleware(handler))
    """  #639 (line in Coconut source)
    return _coconut_tail_call_of(defaultCsrfSetCookieMiddleware)(defaultCsrfCheckMiddleware(handler))  #640 (line in Coconut source)


# Pages:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(defaultCsrfMiddleware)  #633 (line in Coconut source)


_LAYOUT = """
$newline never
$doctype 5
<html>
    <head>
        <title>#{page.pageTitle}
        $maybe description <- page.pageDescription
            <meta name="description" content="#{description}">
        ^{page.pageHead}
    <body>
        $forall (status, msg) <- msgs
            <p class="message #{status}">#{msg}
        ^{page.pageBody}
"""  #659 (line in Coconut source)


@do  #662 (line in Coconut source)
@_coconut_lazy_annotated  #663 (line in Coconut source)
async def _plain_layout(widget: WidgetFor[T.Any, T.Any]) -> _H[Html]:  #663 (line in Coconut source)
    page = await widgetToPageContent(widget)  #664 (line in Coconut source)
    msgs = await getMessages  #665 (line in Coconut source)
    return withUrlRenderer(hamlet(_LAYOUT, page=page, msgs=msgs))  #666 (line in Coconut source)



@inHandler  #669 (line in Coconut source)
@do  #670 (line in Coconut source)
@_coconut_lazy_annotated  #671 (line in Coconut source)
async def widgetToPageContent(  #671 (line in Coconut source)
    widget: WidgetFor[T.Any, T.Any]  #672 (line in Coconut source)
    ) -> HandlerFor[T.Any, PageContent[T.Any]]:  #673 (line in Coconut source)
    """
    widgetToPageContent :: Yesod site => WidgetFor site () -> HandlerFor site (PageContent (Route site))
    -- a widget, as the parts of a page that a layout needs
    """  #677 (line in Coconut source)
    attrs = await jsAttributesHandler  #678 (line in Coconut source)
    data_ = await handlerFor(lambda hd: newIORef(GWData()).__bind__(  #679 (line in Coconut source)
        lambda ref: runWidgetFor(widget, WidgetData(ref, hd)).__bind__(  #680 (line in Coconut source)
            lambda _: readIORef(ref))))  #681 (line in Coconut source)
    site = await getYesod  #684 (line in Coconut source)
    render = await getUrlRenderParams  #685 (line in Coconut source)
    if TYPE_CHECKING:  #686 (line in Coconut source)
        _coconut_lambda_0 = (  #688 (line in Coconut source)
            lambda _coconut_lambda_arg_0: ([((  #687 (line in Coconut source)
                _stored(render, "css", "text/css; charset=utf-8", css).__fmap__(  #688 (line in Coconut source)
                    lambda found: (media, css, found)))) for  #689 (line in Coconut source)
            [media, css] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #687 (line in Coconut source)
    else:  #686 (line in Coconut source)
        @_coconut_tco  #686 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #686 (line in Coconut source)
        def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #686 (line in Coconut source)
            if TYPE_CHECKING:  #686 (line in Coconut source)
                _coconut_match_set_name_media = _coconut.unmatched  #686 (line in Coconut source)
                _coconut_match_set_name_css = _coconut.unmatched  #686 (line in Coconut source)
                media = _coconut.unmatched  #686 (line in Coconut source)
                css = _coconut.unmatched  #686 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #688 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #686 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #686 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((media, css))', _coconut_match_args, _coconut_match_kwargs)  #686 (line in Coconut source)
            _coconut_match_temp_18 = _coconut_match_args[0]  #686 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_18, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_18, _coconut.list) or _coconut.isinstance(_coconut_match_temp_18, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_18, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_18) == 2)):  #686 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((media, css))', _coconut_match_args, _coconut_match_kwargs)  #686 (line in Coconut source)
            _coconut_match_set_name_media = _coconut_match_temp_18[0]  #686 (line in Coconut source)
            _coconut_match_set_name_css = _coconut_match_temp_18[1]  #686 (line in Coconut source)
            if _coconut_match_kwargs:  #686 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((media, css))', _coconut_match_args, _coconut_match_kwargs)  #686 (line in Coconut source)
            media = _coconut_match_set_name_media  #686 (line in Coconut source)
            css = _coconut_match_set_name_css  #686 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_18, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_18, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_18, _coconut.str_like_types)):  #686 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((media, css))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #686 (line in Coconut source)
            return _coconut_tail_call_of(_stored(render, "css", "text/css; charset=utf-8", css).__fmap__)(  #688 (line in Coconut source)
                        lambda found: (media, css, found))  #689 (line in Coconut source)

    styles = await mapM(  #686 (line in Coconut source)
        (((lambda _coconut_lambda_arg_0: ([((  #687 (line in Coconut source)
            _stored(render, "css", "text/css; charset=utf-8", css).__fmap__(  #688 (line in Coconut source)
                lambda found: (media, css, found)))) for  #689 (line in Coconut source)
        [media, css] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0)),  #687 (line in Coconut source)
        sorted(data_.gwdCss.items(), key=lambda pair: maybe("", (lambda s: "1" + s), pair[0])))  #692 (line in Coconut source)
    code = data_.gwdJavascript  #694 (line in Coconut source)
    script_url = await maybe(  #695 (line in Coconut source)
        pure(nothing),  #696 (line in Coconut source)
        lambda js: _stored(  #697 (line in Coconut source)
            render, "js", "text/javascript; charset=utf-8", renderJavascript(js)),  #698 (line in Coconut source)
        code)  #700 (line in Coconut source)
    return pure(  #702 (line in Coconut source)
        _page_of(site, render, attrs, data_, [*styles,], code, script_url))  #703 (line in Coconut source)



@_coconut_tco  #707 (line in Coconut source)
def _stored(  #707 (line in Coconut source)
    render: Render[T.Any],  #708 (line in Coconut source)
    extension: str,  #709 (line in Coconut source)
    mime_type: str,  #710 (line in Coconut source)
    content: str  #711 (line in Coconut source)
    ) -> _H[Maybe[str]]:  #712 (line in Coconut source)
    """The URL of a file that the site has put something in, if it does that."""  #713 (line in Coconut source)
    return _coconut_tail_call_of(_by_site(_coconut.operator.methodcaller("__addStaticContent__", extension, mime_type, content.encode())).__fmap__)(  #714 (line in Coconut source)
        lambda found: found.__fmap__(_coconut_lambda_partial(either, ident, lambda pair: render(*pair))))  #715 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_stored)  #707 (line in Coconut source)


_SCRIPTS = """
$newline never
$forall s <- scripts
    <script src="#{url(s.scriptLocation)}" *{s.scriptAttributes}>
$maybe j <- code
    $maybe s <- script_url
        <script src="#{s}" *{attrs}>
    $nothing
        <script *{attrs}>^{as_html(j)}
"""  #728 (line in Coconut source)

_HEAD = """
$newline never
^{data_.gwdHead}
$forall s <- stylesheets
    <link rel="stylesheet" href="#{url(s.styleLocation)}" *{s.styleAttributes}>
$forall (media, css, found) <- styles
    $maybe t <- found
        $maybe m <- media
            <link rel=stylesheet media=#{m} href=#{t}>
        $nothing
            <link rel=stylesheet href=#{t}>
    $nothing
        $maybe m <- media
            <style media=#{m}>#{raw(css)}
        $nothing
            <style>#{raw(css)}
"""  #746 (line in Coconut source)


def _js_to_html(code: Javascript) -> HtmlUrl[T.Any]:  #749 (line in Coconut source)
    return const(preEscapedToHtml(renderJavascript(code)))  #750 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_js_to_html)  #749 (line in Coconut source)


@_coconut_tco  #753 (line in Coconut source)
def _page_of(  #753 (line in Coconut source)
    site: T.Any,  #754 (line in Coconut source)
    render: Render[T.Any],  #755 (line in Coconut source)
    attrs: _coconut.typing.Sequence[(_coconut.typing.Tuple[str, str])],  #756 (line in Coconut source)
    data_: GWData,  #757 (line in Coconut source)
    styles: _coconut.typing.Sequence[T.Any],  #758 (line in Coconut source)
    code: Maybe[Javascript],  #759 (line in Coconut source)
    script_url: Maybe[str]  #760 (line in Coconut source)
    ) -> PageContent[T.Any]:  #761 (line in Coconut source)
    @_coconut_tco  #762 (line in Coconut source)
    def _coconut_where_url_0(where_: Location[T.Any]) -> str:  #768 (line in Coconut source)
        _coconut_case_match_to_1 = where_  #769 (line in Coconut source)
        _coconut_case_match_check_1 = False  # type: _coconut.bool  #770 (line in Coconut source)
        if TYPE_CHECKING:  #770 (line in Coconut source)
            _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #770 (line in Coconut source)
            _coconut_match_set_name_route = _coconut.unmatched  #770 (line in Coconut source)
            route = _coconut.unmatched  #770 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, Local if TYPE_CHECKING or _coconut_type(Local) is _coconut_type else _coconut_checkable(Local)):  #770 (line in Coconut source)
            _coconut_match_temp_19 = _coconut_match_fields(_coconut_case_match_to_1, Local, 'Local', 1)  # type: _coconut_matched_fields  #770 (line in Coconut source)
            if _coconut_match_temp_19 is not None:  #770 (line in Coconut source)
                _coconut_match_set_name_route = _coconut_match_temp_19[0]  #770 (line in Coconut source)
                _coconut_case_match_check_1 = True  #770 (line in Coconut source)
        if _coconut_case_match_check_1:  #770 (line in Coconut source)
            route = _coconut_match_set_name_route  #770 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #770 (line in Coconut source)
            return _coconut_tail_call_of(render)(route, [])  #770 (line in Coconut source)
        if _coconut_case_match_check_1 is False:  #771 (line in Coconut source)
            if TYPE_CHECKING:  #771 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #771 (line in Coconut source)
                _coconut_match_set_name_found = _coconut.unmatched  #771 (line in Coconut source)
                found = _coconut.unmatched  #771 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, Remote if TYPE_CHECKING or _coconut_type(Remote) is _coconut_type else _coconut_checkable(Remote)):  #771 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_fields(_coconut_case_match_to_1, Remote, 'Remote', 1)  # type: _coconut_matched_fields  #771 (line in Coconut source)
                if _coconut_match_temp_20 is not None:  #771 (line in Coconut source)
                    _coconut_match_set_name_found = _coconut_match_temp_20[0]  #771 (line in Coconut source)
                    _coconut_case_match_check_1 = True  #771 (line in Coconut source)
            if _coconut_case_match_check_1:  #771 (line in Coconut source)
                found = _coconut_match_set_name_found  #771 (line in Coconut source)
            if _coconut_case_match_check_1 is True:  #771 (line in Coconut source)
                return found  #771 (line in Coconut source)

        if _coconut_case_match_check_1 is False:  #769 (line in Coconut source)
            if TYPE_CHECKING:  #769 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #769 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Local, 1)[0] or Local) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Remote, 1)[0] or Remote):  #769 (line in Coconut source)
                    _coconut.match_already_handled()  #769 (line in Coconut source)
                else:  #769 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_case_match_to_1)  #769 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_case_match_to_1)  #769 (line in Coconut source)

        raise _coconut_MatchError('match where_:', _coconut_case_match_to_1)  #769 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_where_url_0, None, lambda: {"Location": lambda: Location, "T": lambda: T, "str": lambda: str})  #768 (line in Coconut source)


    _coconut_where_scripts_0 = [*nub(data_.gwdScripts),]  #773 (line in Coconut source)
    _coconut_where_regular_0 = hamlet(  #774 (line in Coconut source)
        _SCRIPTS,  #775 (line in Coconut source)
        url=  #776 (line in Coconut source)
        _coconut_where_url_0, scripts=_coconut_where_scripts_0,  #777 (line in Coconut source)
        code=code,  #778 (line in Coconut source)
        script_url=script_url,  #779 (line in Coconut source)
        attrs=attrs,  #780 (line in Coconut source)
        as_html=_js_to_html  #781 (line in Coconut source)
        )(render)  #782 (line in Coconut source)
    _coconut_where_head_0 = hamlet(  #783 (line in Coconut source)
        _HEAD,  #784 (line in Coconut source)
        url=_coconut_where_url_0,  #785 (line in Coconut source)
        raw=preEscapedToHtml,  #786 (line in Coconut source)
        data_=data_._replace(gwdHead=const(data_.gwdHead)),  #787 (line in Coconut source)
        stylesheets=nub(data_.gwdStylesheets),  #788 (line in Coconut source)
        styles=styles  #789 (line in Coconut source)
        )(render)  #790 (line in Coconut source)

    _coconut_where_loader_0, _coconut_where_body_end_0 = _placed(  #792 (line in Coconut source)
        site.__jsLoader__(),  #793 (line in Coconut source)
        _coconut_where_regular_0, lambda load: load(  #795 (line in Coconut source)
                [*(_coconut_where_url_0(s.scriptLocation) for s in _coconut_where_scripts_0),  #797 (line in Coconut source)
                *maybe([], lambda s: [s,], script_url)],  #798 (line in Coconut source)
            nothing if script_url != nothing else code.__fmap__(_js_to_html)  #800 (line in Coconut source)
        )(render))  #801 (line in Coconut source)


    return _coconut_tail_call_of(PageContent)(  #762 (line in Coconut source)
        fromMaybe(preEscapedToHtml(""), data_.gwdTitle),  #763 (line in Coconut source)
        data_.gwdDescription,  #764 (line in Coconut source)
        const(mappend(_coconut_where_head_0, _coconut_where_loader_0)),  #765 (line in Coconut source)
        const(mappend(data_.gwdBody, _coconut_where_body_end_0)))  #766 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_page_of)  #753 (line in Coconut source)


if TYPE_CHECKING:  #805 (line in Coconut source)
    def _placed(position: ScriptLoadPosition, regular: Html, load: _coconut.typing.Callable[[T.Any], Html]) -> (_coconut.typing.Tuple[Html, Html]):  #805 (line in Coconut source)
        """What goes at the end of a page's head, and of its body."""  #805 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_2() -> None:  #805 (line in Coconut source)
            if _coconut.isinstance(position, _coconut.unhandled_data_type(BottomOfBody, 0)[0] or BottomOfBody) or _coconut.isinstance(position, _coconut.unhandled_data_type(BottomOfHeadBlocking, 0)[0] or BottomOfHeadBlocking) or _coconut.isinstance(position, _coconut.unhandled_data_type(BottomOfHeadAsync_, 1)[0] or BottomOfHeadAsync_):  #805 (line in Coconut source)
                pass  #805 (line in Coconut source)
            else:  #805 (line in Coconut source)
                _coconut.match_must_be_total(position)  #805 (line in Coconut source)
        _coconut_case_fields_7 = _coconut_match_fields(None, BottomOfBody, 'BottomOfBody', 0)  # type: _coconut_matched_fields  #812 (line in Coconut source)
        _coconut_case_fields_8 = _coconut_match_fields(None, BottomOfHeadBlocking, 'BottomOfHeadBlocking', 0)  # type: _coconut_matched_fields  #813 (line in Coconut source)
        _coconut_case_fields_9 = _coconut_match_fields(None, BottomOfHeadAsync_, 'BottomOfHeadAsync_', 1)  # type: _coconut_matched_fields  #814 (line in Coconut source)
        _coconut_case_instance_3 = _coconut.instance_of(BottomOfBody, _coconut.typing.cast(BottomOfBody, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #812 (line in Coconut source)
        if _coconut.is_instance(position, _coconut_case_instance_3):  #812 (line in Coconut source)
            return (preEscapedToHtml(""), regular)  #812 (line in Coconut source)
        _coconut_case_instance_4 = _coconut.instance_of(BottomOfHeadBlocking, _coconut.typing.cast(BottomOfHeadBlocking, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #813 (line in Coconut source)
        if _coconut.is_instance(position, _coconut_case_instance_4):  #813 (line in Coconut source)
            return (regular, preEscapedToHtml(""))  #813 (line in Coconut source)
        if _coconut.isinstance(position, BottomOfHeadAsync_):  #814 (line in Coconut source)
            func = _coconut.data_fields_tuple(_coconut.fields_of(BottomOfHeadAsync_)(position))[0]  #814 (line in Coconut source)
            return (load(func), preEscapedToHtml(""))  #814 (line in Coconut source)


        # Errors:


        raise _coconut.NotImplementedError  #805 (line in Coconut source)
else:  #805 (line in Coconut source)
    @_coconut_match_params('1 position, regular, load', {"position": 'ScriptLoadPosition', "regular": 'Html', "load": '_coconut.typing.Callable[[T.Any], Html]', "return": '(_coconut.typing.Tuple[Html, Html])'})  #805 (line in Coconut source)
    def _placed(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #805 (line in Coconut source)
        """What goes at the end of a page's head, and of its body."""  #805 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #805 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #805 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #805 (line in Coconut source)
        if not _coconut_match_check_2:  #812 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("regular" not in _coconut_match_kwargs):  #812 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[0]  #812 (line in Coconut source)
                _coconut_match_set_name_regular = _coconut_match_args[1]  #812 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_21, BottomOfBody if TYPE_CHECKING or _coconut_type(BottomOfBody) is _coconut_type else _coconut_checkable(BottomOfBody)):  #812 (line in Coconut source)
                    _coconut_match_temp_22 = _coconut_match_fields(_coconut_match_temp_21, BottomOfBody, 'BottomOfBody', 0)  # type: _coconut_matched_fields  #812 (line in Coconut source)
                    if _coconut_match_temp_22 is not None:  #812 (line in Coconut source)
                        if not _coconut_match_kwargs:  #812 (line in Coconut source)
                            _coconut_match_check_2 = True  #812 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_22 is None:  #812 (line in Coconut source)
                        _coconut_match_check_2 = None  #812 (line in Coconut source)
                        _coconut_match_left_out_2 = (_coconut_match_temp_21, BottomOfBody, 'BottomOfBody', 0, ())  #812 (line in Coconut source)
            if _coconut_match_check_2:  #812 (line in Coconut source)
                regular = _coconut_match_set_name_regular  #812 (line in Coconut source)

                return (preEscapedToHtml(""), regular)  #812 (line in Coconut source)

        if not _coconut_match_check_2:  #813 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("regular" not in _coconut_match_kwargs):  #813 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[0]  #813 (line in Coconut source)
                _coconut_match_set_name_regular = _coconut_match_args[1]  #813 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_23, BottomOfHeadBlocking if TYPE_CHECKING or _coconut_type(BottomOfHeadBlocking) is _coconut_type else _coconut_checkable(BottomOfHeadBlocking)):  #813 (line in Coconut source)
                    _coconut_match_temp_24 = _coconut_match_fields(_coconut_match_temp_23, BottomOfHeadBlocking, 'BottomOfHeadBlocking', 0)  # type: _coconut_matched_fields  #813 (line in Coconut source)
                    if _coconut_match_temp_24 is not None:  #813 (line in Coconut source)
                        if not _coconut_match_kwargs:  #813 (line in Coconut source)
                            _coconut_match_check_2 = True  #813 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_24 is None:  #813 (line in Coconut source)
                        _coconut_match_check_2 = None  #813 (line in Coconut source)
                        _coconut_match_left_out_2 = (_coconut_match_temp_23, BottomOfHeadBlocking, 'BottomOfHeadBlocking', 0, ())  #813 (line in Coconut source)
            if _coconut_match_check_2:  #813 (line in Coconut source)
                regular = _coconut_match_set_name_regular  #813 (line in Coconut source)

                return (regular, preEscapedToHtml(""))  #813 (line in Coconut source)

        if not _coconut_match_check_2:  #814 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("load" in _coconut_match_kwargs)):  #814 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_args[0]  #814 (line in Coconut source)
                _coconut_match_temp_26 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("load")  #814 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_25, BottomOfHeadAsync_ if TYPE_CHECKING or _coconut_type(BottomOfHeadAsync_) is _coconut_type else _coconut_checkable(BottomOfHeadAsync_)):  #814 (line in Coconut source)
                    _coconut_match_temp_27 = _coconut_match_fields(_coconut_match_temp_25, BottomOfHeadAsync_, 'BottomOfHeadAsync_', 1)  # type: _coconut_matched_fields  #814 (line in Coconut source)
                    _coconut_match_set_name_load = _coconut_match_temp_26  #814 (line in Coconut source)
                    if _coconut_match_temp_27 is not None:  #814 (line in Coconut source)
                        _coconut_match_set_name_func = _coconut_match_temp_27[0]  #814 (line in Coconut source)
                        if not _coconut_match_kwargs:  #814 (line in Coconut source)
                            _coconut_match_check_2 = True  #814 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_27 is None:  #814 (line in Coconut source)
                        _coconut_match_check_2 = None  #814 (line in Coconut source)
                        _coconut_match_left_out_2 = (_coconut_match_temp_25, BottomOfHeadAsync_, 'BottomOfHeadAsync_', 1, ())  #814 (line in Coconut source)
            if _coconut_match_check_2:  #814 (line in Coconut source)
                func = _coconut_match_set_name_func  #814 (line in Coconut source)
                load = _coconut_match_set_name_load  #814 (line in Coconut source)

                return (load(func), preEscapedToHtml(""))  #814 (line in Coconut source)






        if not _coconut_match_check_2:  #805 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _placed', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_2 is None and _coconut_match_left_out_2)  #805 (line in Coconut source)




class _Problem(_coconut.NamedTuple("_Problem", [("title", 'str'), ("html", 'str'), ("names", 'T.Mapping[str, T.Any]'), ("json", '_coconut.typing.Sequence[T.Any]'), ("text", 'str')])):  #820 (line in Coconut source)
    """What the pages for an error say."""  #827 (line in Coconut source)


    __slots__ = ()  #820 (line in Coconut source)
    _coconut_is_data = True  #820 (line in Coconut source)
    __match_args__ = ('title', 'html', 'names', 'json', 'text')  #820 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #820 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #820 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #820 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #820 (line in Coconut source)
    def __eq__(self, other):  #820 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #820 (line in Coconut source)
    def __hash__(self):  #820 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #820 (line in Coconut source)
    if not TYPE_CHECKING:  #820 (line in Coconut source)
        title: str  #820 (line in Coconut source)
        html: str  #820 (line in Coconut source)
        names: T.Mapping[str, T.Any]  #820 (line in Coconut source)
        json: _coconut.typing.Sequence[T.Any]  #820 (line in Coconut source)
        text: str  #820 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #820 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #820 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #820 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #820 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #820 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (title, html, names, json, text,) = _coconut.data_field_getters(5)  #820 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #820 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('title', 'html', 'names', 'json', 'text'))  #820 (line in Coconut source)

if TYPE_CHECKING:  #830 (line in Coconut source)
    def _problem_of(err: ErrorResponse) -> _Problem:  #830 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_3() -> None:  #830 (line in Coconut source)
            if _coconut.isinstance(err, _coconut.unhandled_data_type(NotFound, 0)[0] or NotFound) or _coconut.isinstance(err, _coconut.unhandled_data_type(NotAuthenticated, 0)[0] or NotAuthenticated) or _coconut.isinstance(err, _coconut.unhandled_data_type(PermissionDenied, 1)[0] or PermissionDenied) or _coconut.isinstance(err, _coconut.unhandled_data_type(InvalidArgs, 1)[0] or InvalidArgs) or _coconut.isinstance(err, _coconut.unhandled_data_type(InternalError, 1)[0] or InternalError) or _coconut.isinstance(err, _coconut.unhandled_data_type(BadMethod, 1)[0] or BadMethod):  #830 (line in Coconut source)
                pass  #830 (line in Coconut source)
            else:  #830 (line in Coconut source)
                _coconut.match_must_be_total(err)  #830 (line in Coconut source)
        _coconut_case_fields_10 = _coconut_match_fields(None, NotFound, 'NotFound', 0)  # type: _coconut_matched_fields  #832 (line in Coconut source)
        _coconut_case_fields_11 = _coconut_match_fields(None, NotAuthenticated, 'NotAuthenticated', 0)  # type: _coconut_matched_fields  #835 (line in Coconut source)
        _coconut_case_fields_12 = _coconut_match_fields(None, PermissionDenied, 'PermissionDenied', 1)  # type: _coconut_matched_fields  #842 (line in Coconut source)
        _coconut_case_fields_13 = _coconut_match_fields(None, InvalidArgs, 'InvalidArgs', 1)  # type: _coconut_matched_fields  #849 (line in Coconut source)
        _coconut_case_fields_14 = _coconut_match_fields(None, InternalError, 'InternalError', 1)  # type: _coconut_matched_fields  #856 (line in Coconut source)
        _coconut_case_fields_15 = _coconut_match_fields(None, BadMethod, 'BadMethod', 1)  # type: _coconut_matched_fields  #863 (line in Coconut source)
        _coconut_case_instance_5 = _coconut.instance_of(NotFound, _coconut.typing.cast(NotFound, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #832 (line in Coconut source)
        if _coconut.is_instance(err, _coconut_case_instance_5):  #832 (line in Coconut source)
            return _Problem(  #832 (line in Coconut source)
                "Not Found", "<p>#{path}", {}, [("message", "Not Found"),], "Not Found")  #833 (line in Coconut source)
        _coconut_case_instance_6 = _coconut.instance_of(NotAuthenticated, _coconut.typing.cast(NotAuthenticated, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #835 (line in Coconut source)
        if _coconut.is_instance(err, _coconut_case_instance_6):  #835 (line in Coconut source)
            return _Problem(  #835 (line in Coconut source)
                "Not logged in",  #836 (line in Coconut source)
                '<p style="display:none;">Set the authRoute and the user will be redirected there.', {},  #837 (line in Coconut source)
                [("message", "Not logged in"),],  #839 (line in Coconut source)
                "Not logged in")  #840 (line in Coconut source)
        if _coconut.isinstance(err, PermissionDenied):  #842 (line in Coconut source)
            reason = _coconut.data_fields_tuple(_coconut.fields_of(PermissionDenied)(err))[0]  #842 (line in Coconut source)
            return _Problem(  #842 (line in Coconut source)
                "Permission Denied",  #843 (line in Coconut source)
                "<p>#{reason}",  #844 (line in Coconut source)
                {"reason": reason},  #845 (line in Coconut source)
                [("message", f"Permission Denied. {reason}"),],  #846 (line in Coconut source)
                f"Permission Denied. {reason}")  #847 (line in Coconut source)
        if _coconut.isinstance(err, InvalidArgs):  #849 (line in Coconut source)
            messages = _coconut.data_fields_tuple(_coconut.fields_of(InvalidArgs)(err))[0]  #849 (line in Coconut source)
            return _Problem(  #849 (line in Coconut source)
                "Invalid Arguments",  #850 (line in Coconut source)
                "<ul>\n    $forall msg <- messages\n        <li>#{msg}",  #851 (line in Coconut source)
                {"messages": messages},  #852 (line in Coconut source)
                [("message", "Invalid Arguments"), ("errors", [*messages,])],  #853 (line in Coconut source)
                "Invalid Arguments: " + " ".join(messages))  #854 (line in Coconut source)
        if _coconut.isinstance(err, InternalError):  #856 (line in Coconut source)
            message = _coconut.data_fields_tuple(_coconut.fields_of(InternalError)(err))[0]  #856 (line in Coconut source)
            return _Problem(  #856 (line in Coconut source)
                "Internal Server Error",  #857 (line in Coconut source)
                "<pre>#{message}",  #858 (line in Coconut source)
                {"message": message},  #859 (line in Coconut source)
                [("message", "Internal Server Error"), ("error", message)],  #860 (line in Coconut source)
                f"Internal Server Error: {message}")  #861 (line in Coconut source)
        if _coconut.isinstance(err, BadMethod):  #863 (line in Coconut source)
            method = _coconut.data_fields_tuple(_coconut.fields_of(BadMethod)(err))[0]  #863 (line in Coconut source)
            _coconut_where_name_1 = method.decode("utf-8", "replace")  #870 (line in Coconut source)


            return _Problem(  #863 (line in Coconut source)
                "Method Not Supported",  #864 (line in Coconut source)
                "<p>Method <code>#{method}</code> not supported",  #865 (line in Coconut source)
                {"method": _coconut_where_name_1},  #866 (line in Coconut source)
                [("message", "Bad method"), ("method", _coconut_where_name_1)],  #867 (line in Coconut source)
                f"Bad Method {_coconut_where_name_1}")  #868 (line in Coconut source)

        raise _coconut.NotImplementedError  #830 (line in Coconut source)
else:  #830 (line in Coconut source)
    @_coconut_match_params('1 err', {"err": 'ErrorResponse', "return": '_Problem'})  #830 (line in Coconut source)
    def _problem_of(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #830 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #830 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #830 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #830 (line in Coconut source)
        if not _coconut_match_check_3:  #832 (line in Coconut source)
            if _coconut_match_args_len == 1:  #832 (line in Coconut source)
                _coconut_match_temp_28 = _coconut_match_args[0]  #832 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_28, NotFound if TYPE_CHECKING or _coconut_type(NotFound) is _coconut_type else _coconut_checkable(NotFound)):  #832 (line in Coconut source)
                    _coconut_match_temp_29 = _coconut_match_fields(_coconut_match_temp_28, NotFound, 'NotFound', 0)  # type: _coconut_matched_fields  #832 (line in Coconut source)
                    if _coconut_match_temp_29 is not None:  #832 (line in Coconut source)
                        if not _coconut_match_kwargs:  #832 (line in Coconut source)
                            _coconut_match_check_3 = True  #832 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_29 is None:  #832 (line in Coconut source)
                        _coconut_match_check_3 = None  #832 (line in Coconut source)
                        _coconut_match_left_out_3 = (_coconut_match_temp_28, NotFound, 'NotFound', 0, ())  #832 (line in Coconut source)
            if _coconut_match_check_3:  #832 (line in Coconut source)

                return _Problem(  #832 (line in Coconut source)
                    "Not Found", "<p>#{path}", {}, [("message", "Not Found"),], "Not Found")  #833 (line in Coconut source)

        if not _coconut_match_check_3:  #835 (line in Coconut source)
            if _coconut_match_args_len == 1:  #835 (line in Coconut source)
                _coconut_match_temp_30 = _coconut_match_args[0]  #835 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_30, NotAuthenticated if TYPE_CHECKING or _coconut_type(NotAuthenticated) is _coconut_type else _coconut_checkable(NotAuthenticated)):  #835 (line in Coconut source)
                    _coconut_match_temp_31 = _coconut_match_fields(_coconut_match_temp_30, NotAuthenticated, 'NotAuthenticated', 0)  # type: _coconut_matched_fields  #835 (line in Coconut source)
                    if _coconut_match_temp_31 is not None:  #835 (line in Coconut source)
                        if not _coconut_match_kwargs:  #835 (line in Coconut source)
                            _coconut_match_check_3 = True  #835 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_31 is None:  #835 (line in Coconut source)
                        _coconut_match_check_3 = None  #835 (line in Coconut source)
                        _coconut_match_left_out_3 = (_coconut_match_temp_30, NotAuthenticated, 'NotAuthenticated', 0, ())  #835 (line in Coconut source)
            if _coconut_match_check_3:  #835 (line in Coconut source)

                return _Problem(  #835 (line in Coconut source)
                    "Not logged in",  #836 (line in Coconut source)
                    '<p style="display:none;">Set the authRoute and the user will be redirected there.', {},  #837 (line in Coconut source)
                    [("message", "Not logged in"),],  #839 (line in Coconut source)
                    "Not logged in")  #840 (line in Coconut source)

        if not _coconut_match_check_3:  #842 (line in Coconut source)
            if _coconut_match_args_len == 1:  #842 (line in Coconut source)
                _coconut_match_temp_32 = _coconut_match_args[0]  #842 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_32, PermissionDenied if TYPE_CHECKING or _coconut_type(PermissionDenied) is _coconut_type else _coconut_checkable(PermissionDenied)):  #842 (line in Coconut source)
                    _coconut_match_temp_33 = _coconut_match_fields(_coconut_match_temp_32, PermissionDenied, 'PermissionDenied', 1)  # type: _coconut_matched_fields  #842 (line in Coconut source)
                    if _coconut_match_temp_33 is not None:  #842 (line in Coconut source)
                        _coconut_match_set_name_reason = _coconut_match_temp_33[0]  #842 (line in Coconut source)
                        if not _coconut_match_kwargs:  #842 (line in Coconut source)
                            _coconut_match_check_3 = True  #842 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_33 is None:  #842 (line in Coconut source)
                        _coconut_match_check_3 = None  #842 (line in Coconut source)
                        _coconut_match_left_out_3 = (_coconut_match_temp_32, PermissionDenied, 'PermissionDenied', 1, ())  #842 (line in Coconut source)
            if _coconut_match_check_3:  #842 (line in Coconut source)
                reason = _coconut_match_set_name_reason  #842 (line in Coconut source)

                return _Problem(  #842 (line in Coconut source)
                    "Permission Denied",  #843 (line in Coconut source)
                    "<p>#{reason}",  #844 (line in Coconut source)
                    {"reason": reason},  #845 (line in Coconut source)
                    [("message", f"Permission Denied. {reason}"),],  #846 (line in Coconut source)
                    f"Permission Denied. {reason}")  #847 (line in Coconut source)

        if not _coconut_match_check_3:  #849 (line in Coconut source)
            if _coconut_match_args_len == 1:  #849 (line in Coconut source)
                _coconut_match_temp_34 = _coconut_match_args[0]  #849 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_34, InvalidArgs if TYPE_CHECKING or _coconut_type(InvalidArgs) is _coconut_type else _coconut_checkable(InvalidArgs)):  #849 (line in Coconut source)
                    _coconut_match_temp_35 = _coconut_match_fields(_coconut_match_temp_34, InvalidArgs, 'InvalidArgs', 1)  # type: _coconut_matched_fields  #849 (line in Coconut source)
                    if _coconut_match_temp_35 is not None:  #849 (line in Coconut source)
                        _coconut_match_set_name_messages = _coconut_match_temp_35[0]  #849 (line in Coconut source)
                        if not _coconut_match_kwargs:  #849 (line in Coconut source)
                            _coconut_match_check_3 = True  #849 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_35 is None:  #849 (line in Coconut source)
                        _coconut_match_check_3 = None  #849 (line in Coconut source)
                        _coconut_match_left_out_3 = (_coconut_match_temp_34, InvalidArgs, 'InvalidArgs', 1, ())  #849 (line in Coconut source)
            if _coconut_match_check_3:  #849 (line in Coconut source)
                messages = _coconut_match_set_name_messages  #849 (line in Coconut source)

                return _Problem(  #849 (line in Coconut source)
                    "Invalid Arguments",  #850 (line in Coconut source)
                    "<ul>\n    $forall msg <- messages\n        <li>#{msg}",  #851 (line in Coconut source)
                    {"messages": messages},  #852 (line in Coconut source)
                    [("message", "Invalid Arguments"), ("errors", [*messages,])],  #853 (line in Coconut source)
                    "Invalid Arguments: " + " ".join(messages))  #854 (line in Coconut source)

        if not _coconut_match_check_3:  #856 (line in Coconut source)
            if _coconut_match_args_len == 1:  #856 (line in Coconut source)
                _coconut_match_temp_36 = _coconut_match_args[0]  #856 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_36, InternalError if TYPE_CHECKING or _coconut_type(InternalError) is _coconut_type else _coconut_checkable(InternalError)):  #856 (line in Coconut source)
                    _coconut_match_temp_37 = _coconut_match_fields(_coconut_match_temp_36, InternalError, 'InternalError', 1)  # type: _coconut_matched_fields  #856 (line in Coconut source)
                    if _coconut_match_temp_37 is not None:  #856 (line in Coconut source)
                        _coconut_match_set_name_message = _coconut_match_temp_37[0]  #856 (line in Coconut source)
                        if not _coconut_match_kwargs:  #856 (line in Coconut source)
                            _coconut_match_check_3 = True  #856 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_37 is None:  #856 (line in Coconut source)
                        _coconut_match_check_3 = None  #856 (line in Coconut source)
                        _coconut_match_left_out_3 = (_coconut_match_temp_36, InternalError, 'InternalError', 1, ())  #856 (line in Coconut source)
            if _coconut_match_check_3:  #856 (line in Coconut source)
                message = _coconut_match_set_name_message  #856 (line in Coconut source)

                return _Problem(  #856 (line in Coconut source)
                    "Internal Server Error",  #857 (line in Coconut source)
                    "<pre>#{message}",  #858 (line in Coconut source)
                    {"message": message},  #859 (line in Coconut source)
                    [("message", "Internal Server Error"), ("error", message)],  #860 (line in Coconut source)
                    f"Internal Server Error: {message}")  #861 (line in Coconut source)

        if not _coconut_match_check_3:  #863 (line in Coconut source)
            if _coconut_match_args_len == 1:  #863 (line in Coconut source)
                _coconut_match_temp_38 = _coconut_match_args[0]  #863 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_38, BadMethod if TYPE_CHECKING or _coconut_type(BadMethod) is _coconut_type else _coconut_checkable(BadMethod)):  #863 (line in Coconut source)
                    _coconut_match_temp_39 = _coconut_match_fields(_coconut_match_temp_38, BadMethod, 'BadMethod', 1)  # type: _coconut_matched_fields  #863 (line in Coconut source)
                    if _coconut_match_temp_39 is not None:  #863 (line in Coconut source)
                        _coconut_match_set_name_method = _coconut_match_temp_39[0]  #863 (line in Coconut source)
                        if not _coconut_match_kwargs:  #863 (line in Coconut source)
                            _coconut_match_check_3 = True  #863 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_39 is None:  #863 (line in Coconut source)
                        _coconut_match_check_3 = None  #863 (line in Coconut source)
                        _coconut_match_left_out_3 = (_coconut_match_temp_38, BadMethod, 'BadMethod', 1, ())  #863 (line in Coconut source)
            if _coconut_match_check_3:  #863 (line in Coconut source)
                method = _coconut_match_set_name_method  #863 (line in Coconut source)

                _coconut_where_name_1 = method.decode("utf-8", "replace")  #870 (line in Coconut source)


                return _Problem(  #863 (line in Coconut source)
                    "Method Not Supported",  #864 (line in Coconut source)
                    "<p>Method <code>#{method}</code> not supported",  #865 (line in Coconut source)
                    {"method": _coconut_where_name_1},  #866 (line in Coconut source)
                    [("message", "Bad method"), ("method", _coconut_where_name_1)],  #867 (line in Coconut source)
                    f"Bad Method {_coconut_where_name_1}")  #868 (line in Coconut source)


        if not _coconut_match_check_3:  #830 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _problem_of', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_3 is None and _coconut_match_left_out_3)  #830 (line in Coconut source)




@do  #873 (line in Coconut source)
@_coconut_lazy_annotated  #874 (line in Coconut source)
async def _problem_page(problem: _Problem) -> _H[Html]:  #874 (line in Coconut source)
    req = await waiRequest  #875 (line in Coconut source)
    path = req.rawPathInfo.decode("utf-8", "replace")  #876 (line in Coconut source)
    names = _coconut_frozendict({"path": path, **problem.names})  #877 (line in Coconut source)
    return defaultLayout(  #878 (line in Coconut source)
        defaultMessageWidget(problem.title, hamlet(problem.html, names)))  #879 (line in Coconut source)



@do  #883 (line in Coconut source)
@_coconut_lazy_annotated  #884 (line in Coconut source)
async def _problem_json(err: ErrorResponse, problem: _Problem) -> _H[T.Any]:  #884 (line in Coconut source)
    site = await getYesod  #885 (line in Coconut source)
    render = await getUrlRender  #886 (line in Coconut source)
    login = (  #887 (line in Coconut source)
        maybe([], lambda route: [("authentication_url", render(route)),], site.__authRoute__())  #888 (line in Coconut source)
        if (isinstance)(err, NotAuthenticated)  #889 (line in Coconut source)
        else [])  #890 (line in Coconut source)
    await when(  #892 (line in Coconut source)
        (isinstance)(err, NotAuthenticated),  #893 (line in Coconut source)
        addHeader(  #894 (line in Coconut source)
            "WWW-Authenticate",  #895 (line in Coconut source)
            'RedirectJSON realm="application", param="authentication_url"'))  #896 (line in Coconut source)
    return pure(object([*problem.json, *login]))  #899 (line in Coconut source)



_nowhere = SrcLoc("", "", 0)  #902 (line in Coconut source)


@_coconut_tco  #905 (line in Coconut source)
def defaultErrorHandler(err: ErrorResponse) -> HandlerFor[T.Any, TypedContent]:  #905 (line in Coconut source)
    """
    defaultErrorHandler :: Yesod site => ErrorResponse -> HandlerFor site TypedContent
    -- an error as a page, JSON, or plain text, whichever the client wants
    """  #909 (line in Coconut source)
    _coconut_where_problem_0 = _problem_of(err)  #917 (line in Coconut source)
    _coconut_where_logged_0 = (  #918 (line in Coconut source)
        monadLoggerLog(_nowhere, "yesod-core", LevelError(), err.message)  #919 (line in Coconut source)
        if (isinstance)(err, InternalError)  #920 (line in Coconut source)
        else pure(()))  #921 (line in Coconut source)


    # Sessions:


    return _coconut_tail_call_of((bind))(T.cast(T.Any, _coconut_where_logged_0), const(  #910 (line in Coconut source)
        selectRep(  #911 (line in Coconut source)
            provideRepType(typeHtml, _problem_page(_coconut_where_problem_0)),  #912 (line in Coconut source)
            provideRepType(typeJson, _problem_json(err, _coconut_where_problem_0)),  #913 (line in Coconut source)
            provideRepType(typePlain, pure(_coconut_where_problem_0.text)))))  #914 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(defaultErrorHandler)  #905 (line in Coconut source)


def customizeSessionCookies(  #928 (line in Coconut source)
    customize: _coconut.typing.Callable[[SetCookie], SetCookie]) -> _coconut.typing.Callable[[SessionBackend], SessionBackend]:  #929 (line in Coconut source)
    """
    customizeSessionCookies :: (SetCookie -> SetCookie) -> SessionBackend -> SessionBackend
    """  #933 (line in Coconut source)
    @_coconut_tco  #934 (line in Coconut source)
    def _coconut_where_changed_0(header: Header) -> Header:  #941 (line in Coconut source)
        _coconut_case_match_to_2 = header  #942 (line in Coconut source)
        _coconut_case_match_check_2 = False  # type: _coconut.bool  #943 (line in Coconut source)
        if TYPE_CHECKING:  #943 (line in Coconut source)
            _coconut_case_match_to_2_orig = _coconut_case_match_to_2  #943 (line in Coconut source)
            _coconut_match_set_name_cookie = _coconut.unmatched  #943 (line in Coconut source)
            cookie = _coconut.unmatched  #943 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, AddCookie if TYPE_CHECKING or _coconut_type(AddCookie) is _coconut_type else _coconut_checkable(AddCookie)):  #943 (line in Coconut source)
            _coconut_match_temp_40 = _coconut_match_fields(_coconut_case_match_to_2, AddCookie, 'AddCookie', 1)  # type: _coconut_matched_fields  #943 (line in Coconut source)
            if _coconut_match_temp_40 is not None:  #943 (line in Coconut source)
                _coconut_match_set_name_cookie = _coconut_match_temp_40[0]  #943 (line in Coconut source)
                _coconut_case_match_check_2 = True  #943 (line in Coconut source)
        if _coconut_case_match_check_2:  #943 (line in Coconut source)
            cookie = _coconut_match_set_name_cookie  #943 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #943 (line in Coconut source)
            return _coconut_tail_call_of(AddCookie)(customize(cookie))  #943 (line in Coconut source)
        if TYPE_CHECKING:  #944 (line in Coconut source)
            other = _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #944 (line in Coconut source)
            assert not _coconut.isinstance(_coconut_case_match_to_2, _coconut.unhandled_data_type(AddCookie, 1)[0] or AddCookie)  #944 (line in Coconut source)
        other = _coconut_case_match_to_2  #944 (line in Coconut source)
        return other  #944 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_where_changed_0, None, lambda: {"Header": lambda: Header})  #941 (line in Coconut source)


    return lambda backend: SessionBackend(  #934 (line in Coconut source)
        lambda req: backend.sbLoadSession(req).__fmap__(  #935 (line in Coconut source)
            lambda pair: (  #936 (line in Coconut source)
                pair[0], lambda session: pair[1](session).__fmap__(_coconut_base_compose(_coconut_builtin_partial(map, _coconut_where_changed_0), (list, 0, False))))))  #937 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(customizeSessionCookies)  #928 (line in Coconut source)


def _customized(  #947 (line in Coconut source)
    customize: _coconut.typing.Callable[[SetCookie], SetCookie]) -> _coconut.typing.Callable[[IO[Maybe[SessionBackend]]], IO[Maybe[SessionBackend]]]:  #948 (line in Coconut source)
    return _coconut_partial(fmap, _coconut_partial(fmap, customizeSessionCookies(customize)))  #950 (line in Coconut source)


#: sslOnlySessions :: IO (Maybe SessionBackend) -> IO (Maybe SessionBackend)
#: -- only sends sessions over HTTPS
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_customized)  #947 (line in Coconut source)


sslOnlySessions = _customized(((lambda _coconut_obj: _coconut_obj._replace(setCookieSecure=True)) if TYPE_CHECKING else _coconut.operator.methodcaller("_replace", setCookieSecure=True)))  #955 (line in Coconut source)


@_coconut_tco  #958 (line in Coconut source)
def _same_site(option: SameSiteOption) -> T.Any:  #958 (line in Coconut source)
    return _coconut_tail_call_of(_customized)(_coconut.operator.methodcaller("_replace", setCookieSameSite=Just(option)))  #959 (line in Coconut source)


#: laxSameSiteSessions :: IO (Maybe SessionBackend) -> IO (Maybe SessionBackend)
#: -- other sites' requests don't come with the session, except for links
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_same_site)  #958 (line in Coconut source)


laxSameSiteSessions = _same_site(sameSiteLax)  #964 (line in Coconut source)
#: strictSameSiteSessions :: IO (Maybe SessionBackend) -> IO (Maybe SessionBackend)
strictSameSiteSessions = _same_site(sameSiteStrict)  #966 (line in Coconut source)


def _backend_with(minutes: int) -> _coconut.typing.Callable[[Key], IO[SessionBackend]]:  #969 (line in Coconut source)
    return lambda key: clientSessionDateCacher(minutes * 60).__fmap__(  #970 (line in Coconut source)
        lambda pair: clientSessionBackend(key, pair[0]))  #971 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_backend_with)  #969 (line in Coconut source)


@_coconut_tco  #975 (line in Coconut source)
def defaultClientSessionBackend(minutes: int, path: str) -> IO[SessionBackend]:  #975 (line in Coconut source)
    """
    defaultClientSessionBackend :: Int -> FilePath -> IO SessionBackend
    -- for sessions that last for so many minutes, with the key in a file,
    --  which is made if it isn't there
    """  #980 (line in Coconut source)
    return _coconut_tail_call_of(getKey(path).__bind__)(_backend_with(minutes))  #981 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(defaultClientSessionBackend)  #975 (line in Coconut source)


@_coconut_tco  #984 (line in Coconut source)
def envClientSessionBackend(minutes: int, name: str) -> IO[SessionBackend]:  #984 (line in Coconut source)
    """
    envClientSessionBackend :: Int -> String -> IO SessionBackend
    -- with the key in an environment variable
    """  #988 (line in Coconut source)
    return _coconut_tail_call_of(getKeyEnv(name).__bind__)(_backend_with(minutes))  #989 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(envClientSessionBackend)  #984 (line in Coconut source)


@_coconut_tco  #992 (line in Coconut source)
def clientSessionBackend(  #992 (line in Coconut source)
    key: Key,  #993 (line in Coconut source)
    get_date: IO[ClientSessionDateCache]  #994 (line in Coconut source)
    ) -> SessionBackend:  #995 (line in Coconut source)
    """
    clientSessionBackend :: Key -> IO ClientSessionDateCache -> SessionBackend
    """  #998 (line in Coconut source)
    return _coconut_tail_call_of(SessionBackend)(_coconut_partial(loadClientSession, key, get_date, b"_SESSION"))  #999 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(clientSessionBackend)  #992 (line in Coconut source)


@_coconut_tco  #1002 (line in Coconut source)
def loadClientSession(  #1002 (line in Coconut source)
    key: Key,  #1003 (line in Coconut source)
    get_date: IO[ClientSessionDateCache],  #1004 (line in Coconut source)
    name: bytes,  #1005 (line in Coconut source)
    req: Request  #1006 (line in Coconut source)
    ) -> IO[(_coconut.typing.Tuple[SessionMap, SaveSession])]:  #1007 (line in Coconut source)
    """
    loadClientSession ::
        Key -> IO ClientSessionDateCache -> ByteString -> Request -> IO (SessionMap, SaveSession)
    """  #1011 (line in Coconut source)
    _coconut_where_cookies_0 = [  #1013 (line in Coconut source)
        value  #1014 (line in Coconut source)
        for header, raw in req.requestHeaders  #1015 (line in Coconut source)
        if header == hCookie  #1016 (line in Coconut source)
        for k, value in parseCookies(raw)  #1017 (line in Coconut source)
        if k == name]  #1018 (line in Coconut source)

    def _coconut_where_session_at_0(date: ClientSessionDateCache) -> SessionMap:  #1021 (line in Coconut source)
        _coconut_case_match_to_3 = [decodeClientSession(key, date, b"", value) for value in _coconut_where_cookies_0]  #1022 (line in Coconut source)
        _coconut_case_match_check_3 = False  # type: _coconut.bool  #1023 (line in Coconut source)
        if TYPE_CHECKING:  #1023 (line in Coconut source)
            _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_3,)))  #1023 (line in Coconut source)
            _coconut_match_set_name_session = _coconut.unmatched  #1023 (line in Coconut source)
            session = _coconut.unmatched  #1023 (line in Coconut source)
        if ((_coconut.isinstance(_coconut_case_match_to_3, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_3, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_3, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_3, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_3) == 1):  #1023 (line in Coconut source)
            _coconut_match_temp_41 = _coconut_case_match_to_3[0]  #1023 (line in Coconut source)
            if _coconut.isinstance(_coconut_match_temp_41, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #1023 (line in Coconut source)
                _coconut_match_temp_42 = _coconut_match_fields(_coconut_match_temp_41, Just, 'Just', 1)  # type: _coconut_matched_fields  #1023 (line in Coconut source)
                if _coconut_match_temp_42 is not None:  #1023 (line in Coconut source)
                    _coconut_match_set_name_session = _coconut_match_temp_42[0]  #1023 (line in Coconut source)
                    _coconut_case_match_check_3 = True  #1023 (line in Coconut source)
        if _coconut_case_match_check_3:  #1023 (line in Coconut source)
            session = _coconut_match_set_name_session  #1023 (line in Coconut source)
        if _coconut_case_match_check_3 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_3, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_3, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_3, _coconut.str_like_types)):  #1023 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case [Just(session)]\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #1023 (line in Coconut source)
        if _coconut_case_match_check_3 is True:  #1023 (line in Coconut source)
            return session  #1023 (line in Coconut source)
        return _coconut_frozendict()  #1024 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_where_session_at_0, None, lambda: {"ClientSessionDateCache": lambda: ClientSessionDateCache, "SessionMap": lambda: SessionMap})  #1021 (line in Coconut source)


    @_coconut_tco  #1026 (line in Coconut source)
    def _coconut_where_save_0(date: ClientSessionDateCache, session: SessionMap) -> IO[_coconut.typing.Sequence[Header]]:  #1026 (line in Coconut source)
        return _coconut_tail_call_of(randomIV.__fmap__)(lambda iv: [  #1027 (line in Coconut source)
            AddCookie(  #1028 (line in Coconut source)
                defaultSetCookie._replace(  #1029 (line in Coconut source)
                    setCookieName=name,  #1030 (line in Coconut source)
                    setCookieValue=encodeClientSession(  #1031 (line in Coconut source)
                        key, iv, date, b"", session),  #1032 (line in Coconut source)
                    setCookiePath=Just(b"/"),  #1034 (line in Coconut source)
                    setCookieExpires=Just(date.csdcExpires),  #1035 (line in Coconut source)
                    setCookieHttpOnly=True)),])  #1036 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_where_save_0, None, lambda: {"ClientSessionDateCache": lambda: ClientSessionDateCache, "SessionMap": lambda: SessionMap, "IO": lambda: IO, "_coconut": lambda: _coconut, "Header": lambda: Header})  #1026 (line in Coconut source)


    return _coconut_tail_call_of(get_date.__fmap__)(lambda date: (_coconut_where_session_at_0(date), _coconut_partial(_coconut_where_save_0, date)))  #1012 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(loadClientSession)  #1002 (line in Coconut source)


__all__ = [  #1042 (line in Coconut source)
    "authorizationCheck",  #1043 (line in Coconut source)
    "clientSessionBackend",  #1044 (line in Coconut source)
    "csrfCheckMiddleware",  #1045 (line in Coconut source)
    "csrfSetCookieMiddleware",  #1046 (line in Coconut source)
    "customizeSessionCookies",  #1047 (line in Coconut source)
    "defaultClientSessionBackend",  #1048 (line in Coconut source)
    "defaultCsrfCheckMiddleware",  #1049 (line in Coconut source)
    "defaultCsrfMiddleware",  #1050 (line in Coconut source)
    "defaultCsrfSetCookieMiddleware",  #1051 (line in Coconut source)
    "defaultErrorHandler",  #1052 (line in Coconut source)
    "defaultLayout",  #1053 (line in Coconut source)
    "defaultMakeLogger",  #1054 (line in Coconut source)
    "defaultMessageLoggerSource",  #1055 (line in Coconut source)
    "defaultMessageWidget",  #1056 (line in Coconut source)
    "defaultShouldLogIO",  #1057 (line in Coconut source)
    "defaultYesodMiddleware",  #1058 (line in Coconut source)
    "envClientSessionBackend",  #1059 (line in Coconut source)
    "formatLogMessage",  #1060 (line in Coconut source)
    "getApprootText",  #1061 (line in Coconut source)
    "guessApproot",  #1062 (line in Coconut source)
    "guessApprootOr",  #1063 (line in Coconut source)
    "isAuthorized",  #1064 (line in Coconut source)
    "isWriteRequest",  #1065 (line in Coconut source)
    "jsAttributesHandler",  #1066 (line in Coconut source)
    "laxSameSiteSessions",  #1067 (line in Coconut source)
    "loadClientSession",  #1068 (line in Coconut source)
    "resolveApproot",  #1069 (line in Coconut source)
    "sslOnlyMiddleware",  #1070 (line in Coconut source)
    "sslOnlySessions",  #1071 (line in Coconut source)
    "strictSameSiteSessions",  #1072 (line in Coconut source)
    "widgetToPageContent",  #1073 (line in Coconut source)
    "Yesod"]  #1074 (line in Coconut source)
