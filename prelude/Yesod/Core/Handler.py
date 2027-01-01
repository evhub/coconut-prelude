#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x37521147

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../../prelude-source/Yesod/Core/Handler.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Yesod.Core.Handler: what handlers can do. They can look at a request, its
parameters, files, cookies, and session, and end with a response of any type
that Yesod.Core.Content knows:

    @do
    async def getSearchR() -> Handler[Html]:
        query = await lookupGetParam("q")
        when_ = await lookupHeader("If-Modified-Since")
        ...
        return defaultLayout(...)

Or they can end early: notFound, redirect(HomeR()), permissionDenied("no!"),
sendFile(typePng, "cat.png"), and others that never give a result throw a
HandlerException, which the site turns into a response.

All of these also work in widgets, and in transformers over either. The
functions whose results can be of different types, such as cached, take the type
first.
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



import secrets as _secrets  #22 (line in Coconut source)
if TYPE_CHECKING:  #23 (line in Coconut source)
    import typing as T  #23 (line in Coconut source)
else:  #23 (line in Coconut source)
    try:  #23 (line in Coconut source)
        T = _coconut.typing  #23 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #23 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #23 (line in Coconut source)

from prelude.base.classes import bind  #25 (line in Coconut source)
from prelude.base.classes import liftIO  #25 (line in Coconut source)
from prelude.base.classes import pure  #25 (line in Coconut source)
from prelude.base.do_notation import do  #26 (line in Coconut source)
from prelude.base.instances import defines  #27 (line in Coconut source)
from prelude.base.instances import method  #27 (line in Coconut source)
from prelude.base.instances import noInstance  #27 (line in Coconut source)
from prelude.base.io import IO  #28 (line in Coconut source)
from prelude.base.types import Just  #29 (line in Coconut source)
from prelude.base.types import Maybe  #29 (line in Coconut source)
from prelude.base.types import Nothing  #29 (line in Coconut source)
from prelude.base.types import Unit  #29 (line in Coconut source)
from prelude.base.types import maybe  #29 (line in Coconut source)
from prelude.base.types import nothing  #29 (line in Coconut source)
from prelude.Control.Monad.IO.Unlift import withRunInIO  #37 (line in Coconut source)
from prelude.Control.Monad.Trans.Resource import InternalState  #38 (line in Coconut source)
from prelude.Control.Monad.Trans.Resource import liftResourceT  #38 (line in Coconut source)
from prelude.Control.Monad.Trans.Resource import resourceForkIO  #38 (line in Coconut source)
from prelude.Control.Monad.Trans.Resource import runResourceT  #38 (line in Coconut source)
from prelude.Control.Monad.Trans.Resource import withInternalState  #38 (line in Coconut source)
from prelude.Control.Monad.Trans.Writer import Writer  #45 (line in Coconut source)
from prelude.Control.Monad.Trans.Writer import execWriter  #45 (line in Coconut source)
from prelude.Control.Monad.Trans.Writer import tell  #45 (line in Coconut source)
from prelude.Control.Exception import catch  #46 (line in Coconut source)
from prelude.Data.Aeson import toJSON  #47 (line in Coconut source)
from prelude.Data.CaseInsensitive import mk  #48 (line in Coconut source)
from prelude.Data.Conduit import ConduitT  #49 (line in Coconut source)
from prelude.Data.Conduit import Flush  #49 (line in Coconut source)
from prelude.Data.Conduit import Flush_  #49 (line in Coconut source)
from prelude.Data.Conduit import runConduit  #49 (line in Coconut source)
from prelude.Data.Conduit import runConduitRes  #49 (line in Coconut source)
from prelude.Data.Conduit import transPipe  #49 (line in Coconut source)
from prelude.Data.Conduit import yield_  #49 (line in Coconut source)
from prelude.Data.Conduit import _coconut_op_U2e_U7c  #58 (line in Coconut source)
import prelude.Data.Conduit.Combinators as _C  #59 (line in Coconut source)
from prelude.Data.IORef import modifyIORef  #60 (line in Coconut source)
from prelude.Data.IORef import newIORef  #60 (line in Coconut source)
from prelude.Data.IORef import readIORef  #60 (line in Coconut source)
from prelude.Data.Maybe import listToMaybe  #61 (line in Coconut source)
from prelude.Data.Time.Clock import UTCTime  #62 (line in Coconut source)
from prelude.Data.Time.Clock import addUTCTime  #62 (line in Coconut source)
from prelude.Data.Time.Clock import getCurrentTime  #62 (line in Coconut source)
from prelude.Network.HTTP.Types import Status  #63 (line in Coconut source)
from prelude.Network.HTTP.Types import http11  #63 (line in Coconut source)
from prelude.Network.HTTP.Types import status200  #63 (line in Coconut source)
from prelude.Network.HTTP.Types import status204  #63 (line in Coconut source)
from prelude.Network.HTTP.Types import status302  #63 (line in Coconut source)
from prelude.Network.HTTP.Types import status303  #63 (line in Coconut source)
from prelude.Network.HTTP.Types import status304  #63 (line in Coconut source)
from prelude.Network.HTTP.Types import status500  #63 (line in Coconut source)
from prelude.Network.HTTP.Types import urlEncode  #63 (line in Coconut source)
from prelude.Network.Wai.Internal import Application  #74 (line in Coconut source)
from prelude.Network.Wai.Internal import FilePart  #74 (line in Coconut source)
from prelude.Network.Wai.Internal import KnownLength  #74 (line in Coconut source)
from prelude.Network.Wai.Internal import Request  #74 (line in Coconut source)
from prelude.Network.Wai.Internal import Response  #74 (line in Coconut source)
from prelude.Network.Wai.Internal import getRequestBodyChunk  #74 (line in Coconut source)
from prelude.Network.Wai.Internal import responseLBS  #74 (line in Coconut source)
from prelude.Network.Wai.Internal import responseRaw  #74 (line in Coconut source)
from prelude.Network.Wai.Internal import setRequestBodyChunks  #74 (line in Coconut source)
from prelude.Network.Wai.Middleware.HttpAuth import extractBasicAuth  #85 (line in Coconut source)
from prelude.Network.Wai.Middleware.HttpAuth import extractBearerAuth  #85 (line in Coconut source)
import prelude.Network.Wai.Parse as _Parse  #86 (line in Coconut source)
from prelude.System.Directory import getFileSize  #87 (line in Coconut source)
from prelude.Text.Blaze.Html import Html  #88 (line in Coconut source)
from prelude.Text.Blaze.Html import preEscapedToHtml  #88 (line in Coconut source)
from prelude.Text.Blaze.Html import toHtml  #88 (line in Coconut source)
from prelude.Text.Blaze.Html.Renderer.Text import renderHtml  #89 (line in Coconut source)
from prelude.Text.Hamlet import HtmlUrl  #90 (line in Coconut source)
from prelude.Text.Hamlet import Render  #90 (line in Coconut source)
from prelude.Text.Hamlet import hamlet  #90 (line in Coconut source)
from prelude.Text.Shakespeare.I18N import renderMessage  #91 (line in Coconut source)
from prelude.Web.Cookie import SetCookie  #92 (line in Coconut source)
from prelude.Web.Cookie import defaultSetCookie  #92 (line in Coconut source)
from prelude.Web.PathPieces import toPathPiece  #93 (line in Coconut source)
from prelude.Yesod.Core.Content import contentTypeTypes  #94 (line in Coconut source)
from prelude.Yesod.Core.Content import getContentType  #94 (line in Coconut source)
from prelude.Yesod.Core.Content import simpleContentType  #94 (line in Coconut source)
from prelude.Yesod.Core.Content import toContent  #94 (line in Coconut source)
from prelude.Yesod.Core.Content import toFlushBuilder  #94 (line in Coconut source)
from prelude.Yesod.Core.Content import toTypedContent  #94 (line in Coconut source)
from prelude.Yesod.Core.Internal.Util import formatRFC1123  #102 (line in Coconut source)
from prelude.Yesod.Core.Types import AddCookie  #103 (line in Coconut source)
from prelude.Yesod.Core.Types import BadMethod  #103 (line in Coconut source)
from prelude.Yesod.Core.Types import Content  #103 (line in Coconut source)
from prelude.Yesod.Core.Types import ContentSource  #103 (line in Coconut source)
from prelude.Yesod.Core.Types import ContentType  #103 (line in Coconut source)
from prelude.Yesod.Core.Types import DeleteCookie  #103 (line in Coconut source)
from prelude.Yesod.Core.Types import ErrorResponse  #103 (line in Coconut source)
from prelude.Yesod.Core.Types import FileInfo  #103 (line in Coconut source)
from prelude.Yesod.Core.Types import FileUpload  #103 (line in Coconut source)
from prelude.Yesod.Core.Types import FileUploadDisk  #103 (line in Coconut source)
from prelude.Yesod.Core.Types import FileUploadMemory  #103 (line in Coconut source)
from prelude.Yesod.Core.Types import FileUploadSource  #103 (line in Coconut source)
from prelude.Yesod.Core.Types import GHState  #103 (line in Coconut source)
from prelude.Yesod.Core.Types import HandlerContents  #103 (line in Coconut source)
from prelude.Yesod.Core.Types import HandlerData  #103 (line in Coconut source)
from prelude.Yesod.Core.Types import HandlerFor  #103 (line in Coconut source)
from prelude.Yesod.Core.Types import HCContent  #103 (line in Coconut source)
from prelude.Yesod.Core.Types import HCCreated  #103 (line in Coconut source)
from prelude.Yesod.Core.Types import HCError  #103 (line in Coconut source)
from prelude.Yesod.Core.Types import HCRedirect  #103 (line in Coconut source)
from prelude.Yesod.Core.Types import HCSendFile  #103 (line in Coconut source)
from prelude.Yesod.Core.Types import HCWai  #103 (line in Coconut source)
from prelude.Yesod.Core.Types import HCWaiApp  #103 (line in Coconut source)
from prelude.Yesod.Core.Types import Header  #103 (line in Coconut source)
from prelude.Yesod.Core.Types import Header_  #103 (line in Coconut source)
from prelude.Yesod.Core.Types import InvalidArgs  #103 (line in Coconut source)
from prelude.Yesod.Core.Types import NotAuthenticated  #103 (line in Coconut source)
from prelude.Yesod.Core.Types import NotFound  #103 (line in Coconut source)
from prelude.Yesod.Core.Types import PermissionDenied  #103 (line in Coconut source)
from prelude.Yesod.Core.Types import RequestBodyContents  #103 (line in Coconut source)
from prelude.Yesod.Core.Types import RunHandlerEnv  #103 (line in Coconut source)
from prelude.Yesod.Core.Types import SessionMap  #103 (line in Coconut source)
from prelude.Yesod.Core.Types import SubHandlerFor  #103 (line in Coconut source)
from prelude.Yesod.Core.Types import TypedContent  #103 (line in Coconut source)
from prelude.Yesod.Core.Types import YesodRequest  #103 (line in Coconut source)
from prelude.Yesod.Core.Types import handlerFor  #103 (line in Coconut source)
from prelude.Yesod.Core.Types import inHandler  #103 (line in Coconut source)
from prelude.Yesod.Core.Types import liftHandler  #103 (line in Coconut source)
from prelude.Yesod.Core.Types import liftSubHandler  #103 (line in Coconut source)
from prelude.Yesod.Core.Types import runHandlerFor  #103 (line in Coconut source)
from prelude.Yesod.Core.Types import subHandlerFor  #103 (line in Coconut source)
from prelude.Yesod.Core.Types import throwContents  #103 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #149 (line in Coconut source)
if TYPE_CHECKING:  #149 (line in Coconut source)
    _H = _coconut.TypeAliasType("_H", 'HandlerFor[T.Any, _coconut_typevar_A_0]', type_params=(_coconut_typevar_A_0,))  # type: _coconut.typing.TypeAlias  #149 (line in Coconut source)
else:  #149 (line in Coconut source)
    _H = _coconut_type_alias('_H', 'HandlerFor[T.Any, _coconut_typevar_A_0]', _coconut.globals(), None, None, (_coconut_typevar_A_0,))  #149 (line in Coconut source)



# The state that a handler has:


#: get :: MonadHandler m => m GHState
_get: _H[GHState] = handlerFor(lambda hd: readIORef(hd.handlerState))  #156 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #156 (line in Coconut source)


@_coconut_tco  #159 (line in Coconut source)
def _modify(func: _coconut.typing.Callable[[GHState], GHState]) -> _H[Unit]:  #159 (line in Coconut source)
    return _coconut_tail_call_of(liftHandler)(handlerFor(lambda hd: modifyIORef(hd.handlerState, func)))  #160 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_modify)  #159 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #163 (line in Coconut source)

@_coconut_tco  #163 (line in Coconut source)
def _gets(func: _coconut.typing.Callable[[GHState], _coconut_typevar_A_1]) -> _H[_coconut_typevar_A_1]:  #163 (line in Coconut source)
    return _coconut_tail_call_of(liftHandler)(_get.__fmap__(func))  #163 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_gets)  #163 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #166 (line in Coconut source)

@_coconut_tco  #167 (line in Coconut source)
def _asks(func: _coconut.typing.Callable[[HandlerData], _coconut_typevar_A_2]) -> _H[_coconut_typevar_A_2]:  #166 (line in Coconut source)
    return _coconut_tail_call_of(liftHandler)(handlerFor(lambda hd: IO.__pure__(func(hd))))  #167 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_asks)  #166 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #170 (line in Coconut source)

@_coconut_tco  #170 (line in Coconut source)
def _from_env(func: _coconut.typing.Callable[[RunHandlerEnv], _coconut_typevar_A_3]) -> _H[_coconut_typevar_A_3]:  #170 (line in Coconut source)
    return _coconut_tail_call_of(_asks)(_coconut_base_compose(((lambda _coconut_obj: _coconut_obj.handlerEnv) if TYPE_CHECKING else _coconut.operator.attrgetter("handlerEnv")), (func, 0, False)))  #170 (line in Coconut source)


#: getYesod :: MonadHandler m => m (HandlerSite m)
#: -- the site
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_from_env)  #170 (line in Coconut source)


getYesod: _H[T.Any] = _from_env(((lambda _coconut_obj: _coconut_obj.rheSite) if TYPE_CHECKING else _coconut.operator.attrgetter("rheSite")))  #175 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #175 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #178 (line in Coconut source)

@_coconut_tco  #181 (line in Coconut source)
def getsYesod(func: _coconut.typing.Callable[[T.Any], _coconut_typevar_A_4]) -> _H[_coconut_typevar_A_4]:  #178 (line in Coconut source)
    """
    getsYesod :: MonadHandler m => (HandlerSite m -> a) -> m a
    """  #181 (line in Coconut source)
    return _coconut_tail_call_of(_from_env)(_coconut_base_compose(((lambda _coconut_obj: _coconut_obj.rheSite) if TYPE_CHECKING else _coconut.operator.attrgetter("rheSite")), (func, 0, False)))  #182 (line in Coconut source)


#: getUrlRenderParams :: MonadHandler m => m (Route (HandlerSite m) -> [(Text, Text)] -> Text)
#: -- what makes the URL of a route, and a query
if not TYPE_CHECKING: _coconut_lazy_annotate_def(getsYesod)  #178 (line in Coconut source)


getUrlRenderParams: _H[Render[T.Any]] = _from_env(((lambda _coconut_obj: _coconut_obj.rheRender) if TYPE_CHECKING else _coconut.operator.attrgetter("rheRender")))  #187 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #187 (line in Coconut source)

#: getUrlRender :: MonadHandler m => m (Route (HandlerSite m) -> Text)
getUrlRender: _H[_coconut.typing.Callable[[T.Any], str]] = _from_env(lambda env: lambda route: env.rheRender(route, []))  #190 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #190 (line in Coconut source)

#: getCurrentRoute :: MonadHandler m => m (Maybe (Route (HandlerSite m)))
#: -- Nothing if there's no route for the request
getCurrentRoute: _H[Maybe[T.Any]] = _from_env(((lambda _coconut_obj: _coconut_obj.rheRoute) if TYPE_CHECKING else _coconut.operator.attrgetter("rheRoute")))  #194 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #194 (line in Coconut source)

#: getRequest :: MonadHandler m => m YesodRequest
getRequest: _H[YesodRequest] = _asks(((lambda _coconut_obj: _coconut_obj.handlerRequest) if TYPE_CHECKING else _coconut.operator.attrgetter("handlerRequest")))  #197 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #197 (line in Coconut source)

#: waiRequest :: MonadHandler m => m Request
waiRequest: _H[Request] = _asks(((lambda _coconut_obj: _coconut_obj.handlerRequest.reqWaiRequest) if TYPE_CHECKING else _coconut.operator.attrgetter("handlerRequest.reqWaiRequest")))  #200 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #200 (line in Coconut source)

#: languages :: MonadHandler m => m [Text]
#: -- the ones that the user wants, with the best first
languages: _H[_coconut.typing.Sequence[str]] = _asks(((lambda _coconut_obj: _coconut_obj.handlerRequest.reqLangs) if TYPE_CHECKING else _coconut.operator.attrgetter("handlerRequest.reqLangs")))  #204 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #204 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #207 (line in Coconut source)

@_coconut_tco  #211 (line in Coconut source)
def withUrlRenderer(func: _coconut.typing.Callable[[Render[T.Any]], _coconut_typevar_A_5]) -> _H[_coconut_typevar_A_5]:  #207 (line in Coconut source)
    """
    withUrlRenderer :: MonadHandler m => ((Route (HandlerSite m) -> [(Text, Text)] -> Text) -> output) -> m output
    -- such as a template's output
    """  #211 (line in Coconut source)
    return _coconut_tail_call_of(_from_env)(_coconut_base_compose(((lambda _coconut_obj: _coconut_obj.rheRender) if TYPE_CHECKING else _coconut.operator.attrgetter("rheRender")), (func, 0, False)))  #212 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withUrlRenderer)  #207 (line in Coconut source)


giveUrlRenderer = withUrlRenderer  #215 (line in Coconut source)
hamletToRepHtml: _coconut.typing.Callable[[HtmlUrl[T.Any]], _H[Html]] = withUrlRenderer  #216 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #216 (line in Coconut source)

#: getMessageRender :: (MonadHandler m, RenderMessage (HandlerSite m) message) => m (message -> Text)
#: -- what translates a message into the user's language
getMessageRender: _H[_coconut.typing.Callable[[T.Any], str]] = _asks(  #220 (line in Coconut source)
    lambda hd: lambda msg: renderMessage(hd.handlerEnv.rheSite, hd.handlerRequest.reqLangs, msg))  #221 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #220 (line in Coconut source)


# Ending early:


@_coconut_tco  #228 (line in Coconut source)
def _ending(contents: HandlerContents) -> T.Any:  #228 (line in Coconut source)
    return _coconut_tail_call_of(liftIO)(throwContents(contents))  #228 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_ending)  #228 (line in Coconut source)


@_coconut_tco  #231 (line in Coconut source)
def _failing(err: ErrorResponse) -> T.Any:  #231 (line in Coconut source)
    return _coconut_tail_call_of(_ending)(HCError(err))  #231 (line in Coconut source)


#: notFound :: MonadHandler m => m a
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_failing)  #231 (line in Coconut source)


notFound: _H[T.Any] = _failing(NotFound())  #235 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #235 (line in Coconut source)

#: badMethod :: MonadHandler m => m a
badMethod: _H[T.Any] = (bind)(T.cast(T.Any, waiRequest),  #238 (line in Coconut source)
    (lambda req: _failing(BadMethod(req.requestMethod))))  #239 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #238 (line in Coconut source)

#: notAuthenticated :: MonadHandler m => m a
notAuthenticated: _H[T.Any] = _failing(NotAuthenticated())  #243 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #243 (line in Coconut source)


@_coconut_tco  #246 (line in Coconut source)
def permissionDenied(reason: str) -> _H[T.Any]:  #246 (line in Coconut source)
    """
    permissionDenied :: MonadHandler m => Text -> m a
    """  #249 (line in Coconut source)
    return _coconut_tail_call_of(_failing)(PermissionDenied(reason))  #250 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(permissionDenied)  #246 (line in Coconut source)


@_coconut_tco  #253 (line in Coconut source)
def permissionDeniedI(reason: T.Any) -> _H[T.Any]:  #253 (line in Coconut source)
    """
    permissionDeniedI :: (RenderMessage (HandlerSite m) msg, MonadHandler m) => msg -> m a
    """  #256 (line in Coconut source)
    return _coconut_tail_call_of((bind))(getMessageRender, (lambda render: permissionDenied(render(reason))))  #257 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(permissionDeniedI)  #253 (line in Coconut source)


@_coconut_tco  #260 (line in Coconut source)
def invalidArgs(messages: _coconut.typing.Sequence[str]) -> _H[T.Any]:  #260 (line in Coconut source)
    """
    invalidArgs :: MonadHandler m => [Text] -> m a
    """  #263 (line in Coconut source)
    return _coconut_tail_call_of(_failing)(InvalidArgs(messages))  #264 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(invalidArgs)  #260 (line in Coconut source)


@_coconut_tco  #267 (line in Coconut source)
def invalidArgsI(messages: _coconut.typing.Sequence[T.Any]) -> _H[T.Any]:  #267 (line in Coconut source)
    """
    invalidArgsI :: (MonadHandler m, RenderMessage (HandlerSite m) msg) => [msg] -> m a
    """  #270 (line in Coconut source)
    return _coconut_tail_call_of((bind))(getMessageRender, (lambda render: invalidArgs([render(msg) for msg in messages])))  #271 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(invalidArgsI)  #267 (line in Coconut source)


@_coconut_tco  #274 (line in Coconut source)
def sendFile(content_type: ContentType, path: str) -> _H[T.Any]:  #274 (line in Coconut source)
    """
    sendFile :: MonadHandler m => ContentType -> FilePath -> m a
    """  #277 (line in Coconut source)
    return _coconut_tail_call_of(_ending)(HCSendFile(content_type, path, nothing))  #278 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sendFile)  #274 (line in Coconut source)


@_coconut_tco  #281 (line in Coconut source)
def sendFilePart(  #281 (line in Coconut source)
    content_type: ContentType,  #282 (line in Coconut source)
    path: str,  #283 (line in Coconut source)
    offset: int,  #284 (line in Coconut source)
    count: int  #285 (line in Coconut source)
    ) -> _H[T.Any]:  #286 (line in Coconut source)
    """
    sendFilePart :: MonadHandler m => ContentType -> FilePath -> Integer -> Integer -> m a
    """  #289 (line in Coconut source)
    return _coconut_tail_call_of((bind))(T.cast(T.Any, liftIO(getFileSize(path))),  #290 (line in Coconut source)
        (lambda size: _ending(  #291 (line in Coconut source)
            HCSendFile(content_type, path, Just(FilePart(offset, count, size))))))  #292 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sendFilePart)  #281 (line in Coconut source)


@_coconut_tco  #297 (line in Coconut source)
def sendResponse(x: T.Any) -> _H[T.Any]:  #297 (line in Coconut source)
    """
    sendResponse :: (MonadHandler m, ToTypedContent c) => c -> m a
    """  #300 (line in Coconut source)
    return _coconut_tail_call_of(sendResponseStatus)(status200, x)  #301 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sendResponse)  #297 (line in Coconut source)


@_coconut_tco  #304 (line in Coconut source)
def sendResponseStatus(status: Status, x: T.Any) -> _H[T.Any]:  #304 (line in Coconut source)
    """
    sendResponseStatus :: (MonadHandler m, ToTypedContent c) => Status -> c -> m a
    """  #307 (line in Coconut source)
    return _coconut_tail_call_of(_ending)(HCContent(status, toTypedContent(x)))  #308 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sendResponseStatus)  #304 (line in Coconut source)


@_coconut_tco  #311 (line in Coconut source)
def sendStatusJSON(status: Status, x: T.Any) -> _H[T.Any]:  #311 (line in Coconut source)
    """
    sendStatusJSON :: (MonadHandler m, ToJSON c) => Status -> c -> m a
    """  #314 (line in Coconut source)
    return _coconut_tail_call_of(sendResponseStatus)(status, toJSON(x))  #315 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sendStatusJSON)  #311 (line in Coconut source)


@_coconut_tco  #318 (line in Coconut source)
def sendResponseCreated(route: T.Any) -> _H[T.Any]:  #318 (line in Coconut source)
    """
    sendResponseCreated :: MonadHandler m => Route (HandlerSite m) -> m a
    """  #321 (line in Coconut source)
    return _coconut_tail_call_of((bind))(getUrlRender, (lambda render: _ending(HCCreated(render(route)))))  #322 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sendResponseCreated)  #318 (line in Coconut source)


@_coconut_tco  #325 (line in Coconut source)
def sendWaiResponse(response: Response) -> _H[T.Any]:  #325 (line in Coconut source)
    """
    sendWaiResponse :: MonadHandler m => Response -> m b
    """  #328 (line in Coconut source)
    return _coconut_tail_call_of(_ending)(HCWai(response))  #329 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sendWaiResponse)  #325 (line in Coconut source)


@_coconut_tco  #332 (line in Coconut source)
def sendWaiApplication(app: Application) -> _H[T.Any]:  #332 (line in Coconut source)
    """
    sendWaiApplication :: MonadHandler m => Application -> m b
    """  #335 (line in Coconut source)
    return _coconut_tail_call_of(_ending)(HCWaiApp(app))  #336 (line in Coconut source)


#: sendResponseNoContent :: MonadHandler m => m a
if not TYPE_CHECKING: _coconut_lazy_annotate_def(sendWaiApplication)  #332 (line in Coconut source)


sendResponseNoContent: _H[T.Any] = sendWaiResponse(responseLBS(status204, [], b""))  #340 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #340 (line in Coconut source)

#: notModified :: MonadHandler m => m a
notModified: _H[T.Any] = sendWaiResponse(responseLBS(status304, [], b""))  #343 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #343 (line in Coconut source)

_no_raw_responses = responseLBS(  #345 (line in Coconut source)
    status500,  #346 (line in Coconut source)
    [("Content-Type", b"text/plain"),],  #347 (line in Coconut source)
    b"sendRawResponse: backend does not support raw responses")  #348 (line in Coconut source)


@_coconut_tco  #352 (line in Coconut source)
def sendRawResponseNoConduit(  #352 (line in Coconut source)
    raw: _coconut.typing.Callable[[IO[bytes], _coconut.typing.Callable[[bytes], IO[Unit]]], _H[T.Any]]  #353 (line in Coconut source)
    ) -> _H[T.Any]:  #354 (line in Coconut source)
    """
    sendRawResponseNoConduit ::
        (MonadHandler m, MonadUnliftIO m) => (IO ByteString -> (ByteString -> IO ()) -> m ()) -> m a
    -- takes over the connection
    """  #359 (line in Coconut source)
    return _coconut_tail_call_of(withRunInIO)(lambda run: throwContents(  #360 (line in Coconut source)
        HCWai(  #361 (line in Coconut source)
            responseRaw(  #362 (line in Coconut source)
                lambda receive, send: run(raw(receive, send)).__fmap__(const(())),  #363 (line in Coconut source)
                _no_raw_responses))))  #364 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sendRawResponseNoConduit)  #352 (line in Coconut source)


@_coconut_tco  #370 (line in Coconut source)
def sendRawResponse(  #370 (line in Coconut source)
    raw: _coconut.typing.Callable[[ConduitT[T.Any, bytes, Unit], ConduitT[bytes, T.Any, Unit]], _H[T.Any]]  #371 (line in Coconut source)
    ) -> _H[T.Any]:  #372 (line in Coconut source)
    """
    sendRawResponse ::
        (MonadHandler m, MonadUnliftIO m)
        => (ConduitT () ByteString IO () -> ConduitT ByteString Void IO () -> m ())
        -> m a
    """  #378 (line in Coconut source)
    return _coconut_tail_call_of(sendRawResponseNoConduit)(lambda receive, send: raw(  #379 (line in Coconut source)
        T.cast(T.Any, _C.repeatWhileM(receive, (_coconut_complex_partial(_coconut.operator.ne, {1: b""}, 2, ())))), T.cast(T.Any, _C.mapM_(send))))  #380 (line in Coconut source)


# Redirecting:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sendRawResponse)  #370 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #387 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #387 (line in Coconut source)
if TYPE_CHECKING:  #387 (line in Coconut source)
    class _coconut_data_fields_Fragment(_coconut.typing.Tuple['_coconut_typevar_A_6', '_coconut_typevar_B_0'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_6, _coconut_typevar_B_0]):  #387 (line in Coconut source)
        __match_args__ = ('url', 'fragment')  #387 (line in Coconut source)
        def __new__(cls, url: '_coconut_typevar_A_6', fragment: '_coconut_typevar_B_0'):  #387 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #387 (line in Coconut source)
        @_coconut.property  #387 (line in Coconut source)
        def url(self) -> '_coconut_typevar_A_6':  #387 (line in Coconut source)
            raise _coconut.NotImplementedError()  #387 (line in Coconut source)
        @_coconut.property  #387 (line in Coconut source)
        def fragment(self) -> '_coconut_typevar_B_0':  #387 (line in Coconut source)
            raise _coconut.NotImplementedError()  #387 (line in Coconut source)
else:  #387 (line in Coconut source)
    class _coconut_data_fields_Fragment(_coconut.NamedTuple("Fragment", [("url", '_coconut_typevar_A_6'), ("fragment", '_coconut_typevar_B_0')]), _coconut.typing.Generic[_coconut_typevar_A_6, _coconut_typevar_B_0]):  #387 (line in Coconut source)
        __slots__ = ()  #387 (line in Coconut source)
class Fragment(_coconut_data_fields_Fragment[_coconut_typevar_A_6, _coconut_typevar_B_0], _coconut.typing.Generic[_coconut_typevar_A_6, _coconut_typevar_B_0]):  #387 (line in Coconut source)
    """
    data Fragment a b = a :#: b
    -- a URL, and a place in its page
    """  #391 (line in Coconut source)


    __slots__ = ()  #387 (line in Coconut source)
    _coconut_is_data = True  #387 (line in Coconut source)
    __match_args__ = ('url', 'fragment')  #387 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #387 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #387 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #387 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #387 (line in Coconut source)
    def __eq__(self, other):  #387 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #387 (line in Coconut source)
    def __hash__(self):  #387 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #387 (line in Coconut source)
    if not TYPE_CHECKING:  #387 (line in Coconut source)
        url: _coconut_typevar_A_6  #387 (line in Coconut source)
        fragment: _coconut_typevar_B_0  #387 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #387 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #387 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #387 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #387 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #387 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #387 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (url, fragment,) = _coconut.data_field_getters(2)  #387 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #387 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('url', 'fragment'))  #387 (line in Coconut source)

if TYPE_CHECKING:  #394 (line in Coconut source)
    @inHandler  #394 (line in Coconut source)
    @_coconut_tco  #394 (line in Coconut source)
    def toTextUrl(url: T.Any) -> _H[str]:  #394 (line in Coconut source)
        """
    toTextUrl :: (RedirectUrl master a, MonadHandler m, HandlerSite m ~ master) => a -> m Text
    -- the URL of a route, of a pair of a route and a query (a list or a dict),
    --  or of a Fragment; a str is a URL already. Overridden by the
    --  __toTextUrl__ method.
    """  #394 (line in Coconut source)

        _coconut_case_url_0 = url  #403 (line in Coconut source)
        if (defines)(_coconut_case_url_0, "__toTextUrl__"):  #403 (line in Coconut source)
            return method(_coconut_case_url_0, "__toTextUrl__")()  #403 (line in Coconut source)
        _coconut_case_url_1 = _coconut_sentinel  #404 (line in Coconut source)
        if (defines)(_coconut_case_url_1, "__renderRoute__"):  #404 (line in Coconut source)
            return getUrlRender.__fmap__(  #404 (line in Coconut source)
                lambda render: render(_coconut_case_url_1))  #405 (line in Coconut source)
        if _coconut.isinstance(url, str):  #407 (line in Coconut source)
            _coconut_case_url_2 = _coconut_sentinel  #407 (line in Coconut source)
            return HandlerFor.__pure__(_coconut_case_url_2)  #407 (line in Coconut source)
        if _coconut.isinstance(url, Fragment):  #408 (line in Coconut source)
            _coconut_case_url_3 = fragment = _coconut_sentinel  #408 (line in Coconut source)
            return toTextUrl(_coconut_case_url_3).__fmap__(  #408 (line in Coconut source)
                lambda root: f"{root}#{toPathPiece(fragment)}")  #409 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((url,)))  #411 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(T.Mapping, _coconut.typing.cast(T.Mapping, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #411 (line in Coconut source)
        if _coconut.isinstance(url, _coconut.abc.Sequence) and not _coconut.isinstance(url, (_coconut.str, _coconut.bytes)) and _coconut.len(url) == 2 and _coconut.bool():  #411 (line in Coconut source)
            _coconut_case_route_0 = _coconut_case_query_0 = _coconut_sentinel  #411 (line in Coconut source)
            _coconut_case_item_0 = url[1]  # pyright: ignore[reportGeneralTypeIssues]  #411 (line in Coconut source)
            assert _coconut.is_instance(_coconut_case_item_0, _coconut_case_instance_0)  #411 (line in Coconut source)
            return toTextUrl((_coconut_case_route_0, [*_coconut_case_query_0.items(),]))  #411 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((url,)))  #412 (line in Coconut source)
        if _coconut.isinstance(url, _coconut.abc.Sequence) and not _coconut.isinstance(url, (_coconut.str, _coconut.bytes)) and _coconut.len(url) == 2:  #412 (line in Coconut source)
            _coconut_case_route_1 = _coconut_case_query_1 = _coconut_sentinel  #412 (line in Coconut source)
            return getUrlRenderParams.__fmap__(lambda render: render(_coconut_case_route_1, _coconut_case_query_1))  #412 (line in Coconut source)
        _coconut_case_url_4 = _coconut_sentinel  #413 (line in Coconut source)
        return noInstance("RedirectUrl", _coconut_case_url_4)  #413 (line in Coconut source)


else:  #394 (line in Coconut source)
    @inHandler  #394 (line in Coconut source)
    @_coconut_tco  #395 (line in Coconut source)
    @_coconut_match_params('0 url', {"url": 'T.Any', "return": '_H[str]'})  #395 (line in Coconut source)
    def toTextUrl(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #395 (line in Coconut source)
        """
    toTextUrl :: (RedirectUrl master a, MonadHandler m, HandlerSite m ~ master) => a -> m Text
    -- the URL of a route, of a pair of a route and a query (a list or a dict),
    --  or of a Fragment; a str is a URL already. Overridden by the
    --  __toTextUrl__ method.
    """  #395 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #395 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #395 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #395 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #395 (line in Coconut source)
        if not _coconut_match_check_0:  #403 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #403 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("url" in _coconut_match_kwargs)):  #403 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("url")  #403 (line in Coconut source)
                _coconut_match_set_name_url = _coconut_match_temp_0  #403 (line in Coconut source)
                if not _coconut_match_kwargs:  #403 (line in Coconut source)
                    _coconut_match_check_0 = True  #403 (line in Coconut source)
            if _coconut_match_check_0:  #403 (line in Coconut source)
                url = _coconut_match_set_name_url  #403 (line in Coconut source)
                if (defines)(url, "__toTextUrl__"):  #403 (line in Coconut source)

                    return _coconut_tail_call_of(method(url, "__toTextUrl__"))()  #403 (line in Coconut source)
                else:  #403 (line in Coconut source)
                    _coconut_match_check_0 = False  #403 (line in Coconut source)

        if not _coconut_match_check_0:  #404 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #404 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("url" in _coconut_match_kwargs)):  #404 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("url")  #404 (line in Coconut source)
                _coconut_match_set_name_url = _coconut_match_temp_1  #404 (line in Coconut source)
                if not _coconut_match_kwargs:  #404 (line in Coconut source)
                    _coconut_match_check_0 = True  #404 (line in Coconut source)
            if _coconut_match_check_0:  #404 (line in Coconut source)
                url = _coconut_match_set_name_url  #404 (line in Coconut source)
                if (defines)(url, "__renderRoute__"):  #404 (line in Coconut source)

                    return _coconut_tail_call_of(getUrlRender.__fmap__)(  #404 (line in Coconut source)
                        lambda render: render(url))  #405 (line in Coconut source)
                else:  #404 (line in Coconut source)
                    _coconut_match_check_0 = False  #404 (line in Coconut source)

        if not _coconut_match_check_0:  #407 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #407 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("url" in _coconut_match_kwargs)):  #407 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("url")  #407 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_temp_2, str):  #407 (line in Coconut source)
                    _coconut_match_set_name_url = _coconut_match_temp_2  #407 (line in Coconut source)
                    if not _coconut_match_kwargs:  #407 (line in Coconut source)
                        _coconut_match_check_0 = True  #407 (line in Coconut source)
            if _coconut_match_check_0:  #407 (line in Coconut source)
                url = _coconut_match_set_name_url  #407 (line in Coconut source)

                return _coconut_tail_call_of(HandlerFor.__pure__)(url)  #407 (line in Coconut source)

        if not _coconut_match_check_0:  #408 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #408 (line in Coconut source)
            if _coconut_match_args_len == 1:  #408 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0]  #408 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_3, Fragment):  #408 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_temp_3 if _coconut_type(_coconut_match_temp_3) is Fragment and _coconut.len(_coconut_match_temp_3) == 2 else _coconut_match_data_fields(_coconut_match_temp_3, Fragment, 'Fragment', 2)  #408 (line in Coconut source)
                    if _coconut_match_temp_4 is not None:  #408 (line in Coconut source)
                        _coconut_match_set_name_url = _coconut_match_temp_4[0]  #408 (line in Coconut source)
                        _coconut_match_set_name_fragment = _coconut_match_temp_4[1]  #408 (line in Coconut source)
                        if not _coconut_match_kwargs:  #408 (line in Coconut source)
                            _coconut_match_check_0 = True  #408 (line in Coconut source)
            if _coconut_match_check_0:  #408 (line in Coconut source)
                url = _coconut_match_set_name_url  #408 (line in Coconut source)
                fragment = _coconut_match_set_name_fragment  #408 (line in Coconut source)

                return _coconut_tail_call_of(toTextUrl(url).__fmap__)(  #408 (line in Coconut source)
                    lambda root: f"{root}#{toPathPiece(fragment)}")  #409 (line in Coconut source)

        if not _coconut_match_check_0:  #411 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #411 (line in Coconut source)
            if _coconut_match_args_len == 1:  #411 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[0]  #411 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_5, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_5, _coconut.list) or _coconut.isinstance(_coconut_match_temp_5, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_5, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_5) == 2):  #411 (line in Coconut source)
                    _coconut_match_set_name_route = _coconut_match_temp_5[0]  #411 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_5[1], T.Mapping):  #411 (line in Coconut source)
                        _coconut_match_set_name_query = _coconut_match_temp_5[1]  #411 (line in Coconut source)
                        if not _coconut_match_kwargs:  #411 (line in Coconut source)
                            _coconut_match_check_0 = True  #411 (line in Coconut source)
            if _coconut_match_check_0:  #411 (line in Coconut source)
                route = _coconut_match_set_name_route  #411 (line in Coconut source)
                query = _coconut_match_set_name_query  #411 (line in Coconut source)
                if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_5, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_5, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_5, _coconut.str_like_types)):  #411 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case((route, query `isinstance` T.Mapping))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #411 (line in Coconut source)

                return _coconut_tail_call_of(toTextUrl)((route, [*query.items(),]))  #411 (line in Coconut source)

        if not _coconut_match_check_0:  #412 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #412 (line in Coconut source)
            if _coconut_match_args_len == 1:  #412 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0]  #412 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_6, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_6, _coconut.list) or _coconut.isinstance(_coconut_match_temp_6, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_6, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_6) == 2):  #412 (line in Coconut source)
                    _coconut_match_set_name_route = _coconut_match_temp_6[0]  #412 (line in Coconut source)
                    _coconut_match_set_name_query = _coconut_match_temp_6[1]  #412 (line in Coconut source)
                    if not _coconut_match_kwargs:  #412 (line in Coconut source)
                        _coconut_match_check_0 = True  #412 (line in Coconut source)
            if _coconut_match_check_0:  #412 (line in Coconut source)
                route = _coconut_match_set_name_route  #412 (line in Coconut source)
                query = _coconut_match_set_name_query  #412 (line in Coconut source)
                if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_6, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_6, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_6, _coconut.str_like_types)):  #412 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case((route, query))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #412 (line in Coconut source)

                return _coconut_tail_call_of(getUrlRenderParams.__fmap__)(lambda render: render(route, query))  #412 (line in Coconut source)

        if not _coconut_match_check_0:  #413 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #413 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("url" in _coconut_match_kwargs)):  #413 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("url")  #413 (line in Coconut source)
                _coconut_match_set_name_url = _coconut_match_temp_7  #413 (line in Coconut source)
                if not _coconut_match_kwargs:  #413 (line in Coconut source)
                    _coconut_match_check_0 = True  #413 (line in Coconut source)
            if _coconut_match_check_0:  #413 (line in Coconut source)
                url = _coconut_match_set_name_url  #413 (line in Coconut source)

                return _coconut_tail_call_of(noInstance)("RedirectUrl", url)  #413 (line in Coconut source)



        if _coconut_match_check_0 is False:  #395 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def toTextUrl', _coconut_match_args, _coconut_match_kwargs)  #395 (line in Coconut source)




@_coconut_tco  #416 (line in Coconut source)
def redirectWith(status: Status, url: T.Any) -> _H[T.Any]:  #416 (line in Coconut source)
    """
    redirectWith :: (MonadHandler m, RedirectUrl (HandlerSite m) url) => Status -> url -> m a
    """  #419 (line in Coconut source)
    return _coconut_tail_call_of((bind))(toTextUrl(url), (lambda found: _ending(HCRedirect(status, found))))  #420 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(redirectWith)  #416 (line in Coconut source)


@_coconut_tco  #423 (line in Coconut source)
def redirect(url: T.Any) -> _H[T.Any]:  #423 (line in Coconut source)
    """
    redirect :: (MonadHandler m, RedirectUrl (HandlerSite m) url) => url -> m a
    -- with a 303 (or for HTTP 1.0, a 302), so that the browser gets what's there
    """  #427 (line in Coconut source)
    return _coconut_tail_call_of((bind))(waiRequest, (lambda req: redirectWith(  #428 (line in Coconut source)
        status303 if req.httpVersion == http11 else status302, url)))  #429 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(redirect)  #423 (line in Coconut source)


@inHandler  #433 (line in Coconut source)
@do  #434 (line in Coconut source)
@_coconut_lazy_annotated  #435 (line in Coconut source)
async def redirectToPost(url: T.Any) -> _H[T.Any]:  #435 (line in Coconut source)
    """
    redirectToPost :: (MonadHandler m, RedirectUrl (HandlerSite m) url) => url -> m a
    -- a page that posts a form to a URL as soon as it's loaded
    """  #439 (line in Coconut source)
    found = await toTextUrl(url)  #440 (line in Coconut source)
    req = await getRequest  #441 (line in Coconut source)
    page = await withUrlRenderer(  #442 (line in Coconut source)
        hamlet(  #443 (line in Coconut source)
            """
$newline never
$doctype 5
<html>
    <head>
        <title>Redirecting...
    <body>
        <form id="form" method="post" action=#{url}>
            $maybe token <- token
                <input type=hidden name=#{name} value=#{token}>
            <noscript>
                <p>Javascript has been disabled; please click on the button below to be redirected.
            <input type="submit" value="Continue">
        <script>
          window.onload = function() { document.getElementById('form').submit(); };
""",  #459 (line in Coconut source)
            url=found,  #460 (line in Coconut source)
            token=req.reqToken,  #461 (line in Coconut source)
            name=defaultCsrfParamName))  #462 (line in Coconut source)
    return sendResponse(page)  #465 (line in Coconut source)


# The session:


#: getSession :: MonadHandler m => m SessionMap

getSession: _H[SessionMap] = _gets(((lambda _coconut_obj: _coconut_obj.ghsSession) if TYPE_CHECKING else _coconut.operator.attrgetter("ghsSession")))  #472 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #472 (line in Coconut source)


@_coconut_tco  #475 (line in Coconut source)
def _modify_session(func: _coconut.typing.Callable[[SessionMap], SessionMap]) -> _H[Unit]:  #475 (line in Coconut source)
    return _coconut_tail_call_of(_modify)(lambda s: s._replace(ghsSession=func(s.ghsSession)))  #476 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_modify_session)  #475 (line in Coconut source)


@_coconut_tco  #479 (line in Coconut source)
def lookupSessionBS(key: str) -> _H[Maybe[bytes]]:  #479 (line in Coconut source)
    """
    lookupSessionBS :: MonadHandler m => Text -> m (Maybe ByteString)
    """  #482 (line in Coconut source)
    return _coconut_tail_call_of(_gets)(lambda s: Just(s.ghsSession[key]) if key in s.ghsSession else nothing)  #483 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lookupSessionBS)  #479 (line in Coconut source)


@_coconut_tco  #486 (line in Coconut source)
def lookupSession(key: str) -> _H[Maybe[str]]:  #486 (line in Coconut source)
    """
    lookupSession :: MonadHandler m => Text -> m (Maybe Text)
    """  #489 (line in Coconut source)
    return _coconut_tail_call_of(lookupSessionBS(key).__fmap__)(_coconut.operator.methodcaller("__fmap__", _decode))  #490 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lookupSession)  #486 (line in Coconut source)


@_coconut_tco  #493 (line in Coconut source)
def setSessionBS(key: str, value: bytes) -> _H[Unit]:  #493 (line in Coconut source)
    """
    setSessionBS :: MonadHandler m => Text -> ByteString -> m ()
    """  #496 (line in Coconut source)
    return _coconut_tail_call_of(_modify_session)(lambda session: _coconut_frozendict({**session, key: value}))  #497 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setSessionBS)  #493 (line in Coconut source)


@_coconut_tco  #500 (line in Coconut source)
def setSession(key: str, value: str) -> _H[Unit]:  #500 (line in Coconut source)
    """
    setSession :: MonadHandler m => Text -> Text -> m ()
    """  #503 (line in Coconut source)
    return _coconut_tail_call_of(setSessionBS)(key, value.encode())  #504 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setSession)  #500 (line in Coconut source)


@_coconut_tco  #507 (line in Coconut source)
def deleteSession(key: str) -> _H[Unit]:  #507 (line in Coconut source)
    """
    deleteSession :: MonadHandler m => Text -> m ()
    """  #510 (line in Coconut source)
    return _coconut_tail_call_of(_modify_session)(  #511 (line in Coconut source)
        lambda session: frozendict({k: v for k, v in session.items() if k != key}))  #512 (line in Coconut source)


#: clearSession :: MonadHandler m => m ()
if not TYPE_CHECKING: _coconut_lazy_annotate_def(deleteSession)  #507 (line in Coconut source)


clearSession: _H[Unit] = _modify_session(const(_coconut_frozendict()))  #517 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #517 (line in Coconut source)


@_coconut_tco  #520 (line in Coconut source)
def _decode(s: bytes) -> str:  #520 (line in Coconut source)
    return _coconut_tail_call_of(s.decode)("utf-8", "replace")  #520 (line in Coconut source)


#: -- the session's key for the user's language
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_decode)  #520 (line in Coconut source)


langKey = "_LANG"  #524 (line in Coconut source)
#: -- and for the token that forms have
tokenKey = "_TOKEN"  #526 (line in Coconut source)


@_coconut_tco  #529 (line in Coconut source)
def setLanguage(lang: str) -> _H[Unit]:  #529 (line in Coconut source)
    """
    setLanguage :: MonadHandler m => Text -> m ()
    """  #532 (line in Coconut source)
    return _coconut_tail_call_of(setSession)(langKey, lang)  #533 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setLanguage)  #529 (line in Coconut source)


_ULT_DEST = "_ULT"  #536 (line in Coconut source)


@_coconut_tco  #539 (line in Coconut source)
def setUltDest(url: T.Any) -> _H[Unit]:  #539 (line in Coconut source)
    """
    setUltDest :: (MonadHandler m, RedirectUrl (HandlerSite m) url) => url -> m ()
    -- where redirectUltDest should go, such as once the user has logged in
    """  #543 (line in Coconut source)
    return _coconut_tail_call_of((bind))(toTextUrl(url), _coconut_partial(setSession, _ULT_DEST))  #544 (line in Coconut source)


#: setUltDestCurrent :: MonadHandler m => m ()
if not TYPE_CHECKING: _coconut_lazy_annotate_def(setUltDest)  #539 (line in Coconut source)


setUltDestCurrent: _H[Unit] = (bind)(T.cast(T.Any, getCurrentRoute),  #548 (line in Coconut source)
    (lambda found: maybe(  #549 (line in Coconut source)
        pure(()),  #550 (line in Coconut source)
        lambda route: (bind)(getRequest, (lambda req: setUltDest((route, req.reqGetParams)))),  #551 (line in Coconut source)
        found)))  #552 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #548 (line in Coconut source)

#: setUltDestReferer :: MonadHandler m => m ()
#: -- to the page that the user came from, if nothing's set yet
setUltDestReferer: _H[Unit] = (bind)(T.cast(T.Any, lookupSession(_ULT_DEST)),  #558 (line in Coconut source)
    (lambda found:  #559 (line in Coconut source)
        ((bind)(waiRequest,  #560 (line in Coconut source)
            (lambda req: maybe(  #561 (line in Coconut source)
                pure(()), _coconut_base_compose(((lambda _coconut_obj: _coconut_obj.decode("latin-1")) if TYPE_CHECKING else _coconut.operator.methodcaller("decode", "latin-1")), (setUltDest, 0, False)), req.requestHeaderReferer)))  #562 (line in Coconut source)
        if found == nothing  #565 (line in Coconut source)
        else pure(()))))  #566 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #558 (line in Coconut source)

#: clearUltDest :: MonadHandler m => m ()
clearUltDest: _H[Unit] = deleteSession(_ULT_DEST)  #571 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #571 (line in Coconut source)


@inHandler  #574 (line in Coconut source)
@do  #575 (line in Coconut source)
@_coconut_lazy_annotated  #576 (line in Coconut source)
async def redirectUltDest(default: T.Any) -> _H[T.Any]:  #576 (line in Coconut source)
    """
    redirectUltDest :: (RedirectUrl (HandlerSite m) url, MonadHandler m) => url -> m a
    """  #579 (line in Coconut source)
    found = await lookupSession(_ULT_DEST)  #580 (line in Coconut source)
    await clearUltDest  #581 (line in Coconut source)
    return maybe(redirect(default), redirect, found)  #582 (line in Coconut source)


# Messages, which the next page shows:



_MESSAGES = "_MSG"  #588 (line in Coconut source)


@_coconut_tco  #591 (line in Coconut source)
def addMessage(status: str, msg: _coconut.typing.Union[Html, str]) -> _H[Unit]:  #591 (line in Coconut source)
    """
    addMessage :: MonadHandler m => Text -> Html -> m ()
    -- a message, with a word for what kind it is, such as "error"
    """  #595 (line in Coconut source)
    return _coconut_tail_call_of((bind))(lookupSessionBS(_MESSAGES),  #596 (line in Coconut source)
        (lambda found: setSessionBS(  #597 (line in Coconut source)
            _MESSAGES,  #598 (line in Coconut source)
            b"\0".join([  #599 (line in Coconut source)
                    *maybe([], lambda x: [x,], found),  #601 (line in Coconut source)
                    status.encode(),  #602 (line in Coconut source)
                    renderHtml(toHtml(msg)).encode()]))))  #603 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(addMessage)  #591 (line in Coconut source)


@_coconut_tco  #610 (line in Coconut source)
def addMessageI(status: str, msg: T.Any) -> _H[Unit]:  #610 (line in Coconut source)
    """
    addMessageI :: (MonadHandler m, RenderMessage (HandlerSite m) msg) => Text -> msg -> m ()
    """  #613 (line in Coconut source)
    return _coconut_tail_call_of((bind))(getMessageRender, (lambda render: addMessage(status, render(msg))))  #614 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(addMessageI)  #610 (line in Coconut source)


@_coconut_tco  #617 (line in Coconut source)
def setMessage(msg: _coconut.typing.Union[Html, str]) -> _H[Unit]:  #617 (line in Coconut source)
    """
    setMessage :: MonadHandler m => Html -> m ()
    """  #620 (line in Coconut source)
    return _coconut_tail_call_of(addMessage)("", msg)  #621 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setMessage)  #617 (line in Coconut source)


@_coconut_tco  #624 (line in Coconut source)
def setMessageI(msg: T.Any) -> _H[Unit]:  #624 (line in Coconut source)
    """
    setMessageI :: (MonadHandler m, RenderMessage (HandlerSite m) msg) => msg -> m ()
    """  #627 (line in Coconut source)
    return _coconut_tail_call_of(addMessageI)("", msg)  #628 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setMessageI)  #624 (line in Coconut source)


def _messages(found: bytes) -> _coconut.typing.Sequence[((_coconut.typing.Tuple[str, Html]))]:  #631 (line in Coconut source)
    return [(_decode(status), preEscapedToHtml(_decode(msg)))  #632 (line in Coconut source)
        for status, msg in groupsof(2, found.split(b"\0"), fillvalue=b"")]  #633 (line in Coconut source)


#: getMessages :: MonadHandler m => m [(Text, Html)]
#: -- the messages that were added, which are taken out of the session
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_messages)  #631 (line in Coconut source)


getMessages: _H[_coconut.typing.Sequence[((_coconut.typing.Tuple[str, Html]))]] = (bind)(T.cast(T.Any, lookupSessionBS(_MESSAGES)),  #639 (line in Coconut source)
    (lambda found: deleteSession(_MESSAGES).__fmap__(const(maybe([], _messages, found)))))  #640 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #639 (line in Coconut source)

#: getMessage :: MonadHandler m => m (Maybe Html)
getMessage: _H[Maybe[Html]] = getMessages.__fmap__(  #644 (line in Coconut source)
    lambda found: listToMaybe([msg for _, msg in found]))  #645 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #644 (line in Coconut source)


# Headers and cookies of the response:


@_coconut_tco  #652 (line in Coconut source)
def _add_header(header: Header) -> _H[Unit]:  #652 (line in Coconut source)
    return _coconut_tail_call_of(_modify)(lambda s: s._replace(ghsHeaders=[*s.ghsHeaders, header]))  #653 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_add_header)  #652 (line in Coconut source)


@_coconut_tco  #656 (line in Coconut source)
def addHeader(name: str, value: str) -> _H[Unit]:  #656 (line in Coconut source)
    """
    addHeader :: MonadHandler m => Text -> Text -> m ()
    """  #659 (line in Coconut source)
    return _coconut_tail_call_of(_add_header)(Header_(mk(name.encode()), value.encode()))  #660 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(addHeader)  #656 (line in Coconut source)


setHeader = addHeader  #663 (line in Coconut source)


@_coconut_tco  #666 (line in Coconut source)
def replaceOrAddHeader(name: str, value: str) -> _H[Unit]:  #666 (line in Coconut source)
    """
    replaceOrAddHeader :: MonadHandler m => Text -> Text -> m ()
    """  #669 (line in Coconut source)
    _coconut_where_header_0 = Header_(mk(name.encode()), value.encode())  #671 (line in Coconut source)

    def _coconut_where_is_same_0(x: Header) -> bool:  #673 (line in Coconut source)
        return (isinstance)(x, Header_) and x.name == _coconut_where_header_0.name  #674 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_where_is_same_0, None, lambda: {"Header": lambda: Header, "bool": lambda: bool})  #673 (line in Coconut source)


    def _coconut_where_replaced_0(headers: _coconut.typing.Sequence[Header]) -> _coconut.typing.Sequence[Header]:  #676 (line in Coconut source)
        _coconut_where_places_0 = [i for i, x in enumerate(headers) if _coconut_where_is_same_0(x)]  #683 (line in Coconut source)
        _coconut_where_first_0 = _coconut_where_places_0[0] if _coconut_where_places_0 else len(headers)  #684 (line in Coconut source)


        return ([*headers[:_coconut_where_first_0],  #678 (line in Coconut source)
                _coconut_where_header_0,  #679 (line in Coconut source)
                *(x for x in headers[_coconut_where_first_0:] if not _coconut_where_is_same_0(x))])  #680 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_where_replaced_0, None, lambda: {"_coconut": lambda: _coconut, "Header": lambda: Header})  #676 (line in Coconut source)


    return _coconut_tail_call_of(_modify)(lambda s: s._replace(ghsHeaders=_coconut_where_replaced_0(s.ghsHeaders)))  #670 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(replaceOrAddHeader)  #666 (line in Coconut source)


@_coconut_tco  #687 (line in Coconut source)
def setCookie(cookie: SetCookie) -> _H[Unit]:  #687 (line in Coconut source)
    """
    setCookie :: MonadHandler m => SetCookie -> m ()
    """  #690 (line in Coconut source)
    return _coconut_tail_call_of(_modify)(lambda s: s._replace(  #691 (line in Coconut source)
        ghsHeaders=[  #692 (line in Coconut source)
            *s.ghsHeaders,  #693 (line in Coconut source)
            DeleteCookie(  #694 (line in Coconut source)
                cookie.setCookieName, maybe(b"/", ident, cookie.setCookiePath)),  #695 (line in Coconut source)
            AddCookie(cookie)]))  #697 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setCookie)  #687 (line in Coconut source)


@_coconut_tco  #702 (line in Coconut source)
def deleteCookie(name: str, path: str) -> _H[Unit]:  #702 (line in Coconut source)
    """
    deleteCookie :: MonadHandler m => Text -> Text -> m ()
    """  #705 (line in Coconut source)
    return _coconut_tail_call_of(_add_header)(DeleteCookie(name.encode(), path.encode()))  #706 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(deleteCookie)  #702 (line in Coconut source)


@_coconut_tco  #709 (line in Coconut source)
def getExpires(minutes: int) -> T.Any:  #709 (line in Coconut source)
    """
    getExpires :: MonadIO m => Int -> m UTCTime
    -- the time in so many minutes, for a cookie's setCookieExpires
    """  #713 (line in Coconut source)
    return _coconut_tail_call_of(liftIO)(getCurrentTime.__fmap__(lambda t: addUTCTime(minutes * 60, t)))  #714 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getExpires)  #709 (line in Coconut source)


@_coconut_tco  #717 (line in Coconut source)
def addContentDispositionFileName(name: str) -> _H[Unit]:  #717 (line in Coconut source)
    """
    addContentDispositionFileName :: MonadHandler m => Text -> m ()
    -- has the browser save the response, as a file of this name
    """  #721 (line in Coconut source)
    return _coconut_tail_call_of(addHeader)(  #722 (line in Coconut source)
        "Content-Disposition",  #723 (line in Coconut source)
        "attachment; filename*=UTF-8''" + urlEncode(True, name.encode()).decode())  #724 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(addContentDispositionFileName)  #717 (line in Coconut source)


@_coconut_tco  #728 (line in Coconut source)
def cacheSeconds(n: int) -> _H[Unit]:  #728 (line in Coconut source)
    """
    cacheSeconds :: MonadHandler m => Int -> m ()
    """  #731 (line in Coconut source)
    return _coconut_tail_call_of(setHeader)("Cache-Control", f"max-age={n}, public")  #732 (line in Coconut source)


#: neverExpires :: MonadHandler m => m ()
if not TYPE_CHECKING: _coconut_lazy_annotate_def(cacheSeconds)  #728 (line in Coconut source)


neverExpires: _H[Unit] = (  #736 (line in Coconut source)
    (bind)(  #739 (line in Coconut source)
    (bind)(  #738 (line in Coconut source)
    T.cast(T.Any, _from_env(((lambda _coconut_obj: _coconut_obj.rheMaxExpires) if TYPE_CHECKING else _coconut.operator.attrgetter("rheMaxExpires")))),  #737 (line in Coconut source)
    _coconut_partial(setHeader, "Expires")),  #738 (line in Coconut source)
    const(cacheSeconds(60 * 60 * 24 * 365))))  #739 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #736 (line in Coconut source)

#: alreadyExpired :: MonadHandler m => m ()
alreadyExpired: _H[Unit] = setHeader("Expires", "Thu, 01 Jan 1970 05:05:05 GMT")  #743 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #743 (line in Coconut source)


@_coconut_tco  #746 (line in Coconut source)
def expiresAt(t: UTCTime) -> _H[Unit]:  #746 (line in Coconut source)
    """
    expiresAt :: MonadHandler m => UTCTime -> m ()
    """  #749 (line in Coconut source)
    return _coconut_tail_call_of(setHeader)("Expires", formatRFC1123(t))  #750 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(expiresAt)  #746 (line in Coconut source)


def _etags(found: Maybe[bytes]) -> _coconut.typing.Sequence[bytes]:  #753 (line in Coconut source)
    """The tags in an If-None-Match header."""  #754 (line in Coconut source)
    return [tag.strip() for tag in maybe(b"", ident, found).split(b",")]  #755 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_etags)  #753 (line in Coconut source)


@_coconut_tco  #758 (line in Coconut source)
def _tagged(is_same: _coconut.typing.Callable[[_coconut.typing.Sequence[bytes]], bool], tag: str) -> _H[Unit]:  #758 (line in Coconut source)
    return _coconut_tail_call_of((bind))(lookupHeader("If-None-Match"), (lambda found: (  #759 (line in Coconut source)
        notModified if is_same(_etags(found)) else addHeader("etag", tag))))  #760 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_tagged)  #758 (line in Coconut source)


@_coconut_tco  #764 (line in Coconut source)
def setEtag(etag: str) -> _H[Unit]:  #764 (line in Coconut source)
    """
    setEtag :: MonadHandler m => Text -> m ()
    -- a name for this version of the response. If that's the one that the
    --  client has, this is the end.
    """  #769 (line in Coconut source)
    return _coconut_tail_call_of(_tagged)(lambda tags: f'"{etag}"'.encode() in tags or etag.encode() in tags, f'"{etag}"')  #770 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setEtag)  #764 (line in Coconut source)


@_coconut_tco  #773 (line in Coconut source)
def setWeakEtag(etag: str) -> _H[Unit]:  #773 (line in Coconut source)
    """
    setWeakEtag :: MonadHandler m => Text -> m ()
    -- for versions that are only equivalent
    """  #777 (line in Coconut source)
    _coconut_where_tag_0 = f'W/"{etag}"'  #779 (line in Coconut source)


    # What's in a request:


    return _coconut_tail_call_of(_tagged)((_coconut_partial(_coconut_in, _coconut_where_tag_0.encode())), _coconut_where_tag_0)  #778 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(setWeakEtag)  #773 (line in Coconut source)


_coconut_typevar_K_0 = _coconut.typing.TypeVar("_coconut_typevar_K_0", infer_variance=True)  #785 (line in Coconut source)
_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #785 (line in Coconut source)

def _all_of(key: _coconut_typevar_K_0, pairs: _coconut.typing.Sequence[((_coconut.typing.Tuple[_coconut_typevar_K_0, _coconut_typevar_A_7]))]) -> _coconut.typing.Sequence[_coconut_typevar_A_7]:  #785 (line in Coconut source)
    return [x for k, x in pairs if k == key]  #785 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_all_of)  #785 (line in Coconut source)


@_coconut_tco  #788 (line in Coconut source)
def lookupHeaders(name: str) -> _H[_coconut.typing.Sequence[bytes]]:  #788 (line in Coconut source)
    """
    lookupHeaders :: MonadHandler m => CI ByteString -> m [ByteString]
    """  #791 (line in Coconut source)
    return _coconut_tail_call_of(waiRequest.__fmap__)(  #792 (line in Coconut source)
        lambda req: _all_of(T.cast(T.Any, mk(name.encode())), req.requestHeaders))  #793 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lookupHeaders)  #788 (line in Coconut source)


@_coconut_tco  #797 (line in Coconut source)
def lookupHeader(name: str) -> _H[Maybe[bytes]]:  #797 (line in Coconut source)
    """
    lookupHeader :: MonadHandler m => CI ByteString -> m (Maybe ByteString)
    """  #800 (line in Coconut source)
    return _coconut_tail_call_of(lookupHeaders(name).__fmap__)(listToMaybe)  #801 (line in Coconut source)


#: lookupBasicAuth :: MonadHandler m => m (Maybe (Text, Text))
#: -- the user and password in an Authorization header
if not TYPE_CHECKING: _coconut_lazy_annotate_def(lookupHeader)  #797 (line in Coconut source)


lookupBasicAuth: _H[Maybe[(_coconut.typing.Tuple[str, str])]] = lookupHeader("Authorization").__fmap__(  #806 (line in Coconut source)
    lambda found: maybe(nothing, extractBasicAuth, found).__fmap__(  #807 (line in Coconut source)
        lambda pair: (_decode(pair[0]), _decode(pair[1]))))  #808 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #806 (line in Coconut source)

#: lookupBearerAuth :: MonadHandler m => m (Maybe Text)
#: -- the token in one
lookupBearerAuth: _H[Maybe[str]] = lookupHeader("Authorization").__fmap__(  #814 (line in Coconut source)
    lambda found: maybe(nothing, extractBearerAuth, found).__fmap__(_decode))  #815 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #814 (line in Coconut source)


@_coconut_tco  #819 (line in Coconut source)
def lookupGetParams(name: str) -> _H[_coconut.typing.Sequence[str]]:  #819 (line in Coconut source)
    """
    lookupGetParams :: MonadHandler m => Text -> m [Text]
    """  #822 (line in Coconut source)
    return _coconut_tail_call_of(getRequest.__fmap__)(lambda req: _all_of(name, req.reqGetParams))  #823 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lookupGetParams)  #819 (line in Coconut source)


@_coconut_tco  #826 (line in Coconut source)
def lookupGetParam(name: str) -> _H[Maybe[str]]:  #826 (line in Coconut source)
    """
    lookupGetParam :: MonadHandler m => Text -> m (Maybe Text)
    """  #829 (line in Coconut source)
    return _coconut_tail_call_of(lookupGetParams(name).__fmap__)(listToMaybe)  #830 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lookupGetParam)  #826 (line in Coconut source)


@_coconut_tco  #833 (line in Coconut source)
def lookupCookies(name: str) -> _H[_coconut.typing.Sequence[str]]:  #833 (line in Coconut source)
    """
    lookupCookies :: MonadHandler m => Text -> m [Text]
    """  #836 (line in Coconut source)
    return _coconut_tail_call_of(getRequest.__fmap__)(lambda req: _all_of(name, req.reqCookies))  #837 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lookupCookies)  #833 (line in Coconut source)


@_coconut_tco  #840 (line in Coconut source)
def lookupCookie(name: str) -> _H[Maybe[str]]:  #840 (line in Coconut source)
    """
    lookupCookie :: MonadHandler m => Text -> m (Maybe Text)
    """  #843 (line in Coconut source)
    return _coconut_tail_call_of(lookupCookies(name).__fmap__)(listToMaybe)  #844 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lookupCookie)  #840 (line in Coconut source)


@_coconut_tco  #847 (line in Coconut source)
def _run_body(hd: HandlerData, state: GHState) -> IO[RequestBodyContents]:  #847 (line in Coconut source)
    """The form in a request's body, which is only read once."""  #848 (line in Coconut source)
    _coconut_case_match_to_0 = state.ghsRBC  #849 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #850 (line in Coconut source)
    if TYPE_CHECKING:  #850 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #850 (line in Coconut source)
        _coconut_match_set_name_found = _coconut.unmatched  #850 (line in Coconut source)
        found = _coconut.unmatched  #850 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #850 (line in Coconut source)
        _coconut_match_temp_8 = _coconut_match_fields(_coconut_case_match_to_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #850 (line in Coconut source)
        if _coconut_match_temp_8 is not None:  #850 (line in Coconut source)
            _coconut_match_set_name_found = _coconut_match_temp_8[0]  #850 (line in Coconut source)
            _coconut_case_match_check_0 = True  #850 (line in Coconut source)
    if _coconut_case_match_check_0:  #850 (line in Coconut source)
        found = _coconut_match_set_name_found  #850 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #850 (line in Coconut source)
        return _coconut_tail_call_of(IO.__pure__)(found)  #850 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #851 (line in Coconut source)
        if TYPE_CHECKING:  #851 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #851 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #851 (line in Coconut source)
            _coconut_match_temp_9 = _coconut_match_fields(_coconut_case_match_to_0, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #851 (line in Coconut source)
            if _coconut_match_temp_9 is not None:  #851 (line in Coconut source)
                _coconut_case_match_check_0 = True  #851 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #851 (line in Coconut source)
            _coconut_where_req_0 = hd.handlerRequest.reqWaiRequest  #859 (line in Coconut source)


            #: runRequestBody :: MonadHandler m => m RequestBodyContents
            #: -- the fields and files of a form that was posted
            return _coconut_tail_call_of(_read_body(  #852 (line in Coconut source)
                hd.handlerEnv.rheUpload(_coconut_where_req_0.requestBodyLength), _coconut_where_req_0, hd.handlerResource  #853 (line in Coconut source)
                ).__bind__)(  #854 (line in Coconut source)
                lambda found: modifyIORef(  #855 (line in Coconut source)
                    hd.handlerState, _coconut.operator.methodcaller("_replace", ghsRBC=Just(found))  #856 (line in Coconut source)
                ).__fmap__(const(found)))  #857 (line in Coconut source)

    if _coconut_case_match_check_0 is False:  #849 (line in Coconut source)
        if TYPE_CHECKING:  #849 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #849 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #849 (line in Coconut source)
                _coconut.match_already_handled()  #849 (line in Coconut source)
            else:  #849 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_0)  #849 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #849 (line in Coconut source)

    raise _coconut_MatchError('match state.ghsRBC:', _coconut_case_match_to_0)  #849 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_run_body)  #847 (line in Coconut source)


runRequestBody: _H[RequestBodyContents] = liftHandler(  #864 (line in Coconut source)
    handlerFor(lambda hd: readIORef(hd.handlerState).__bind__(_coconut_partial(_run_body, hd))))  #865 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #864 (line in Coconut source)


if TYPE_CHECKING:  #869 (line in Coconut source)
    @_coconut_tco  #869 (line in Coconut source)
    def _read_body(upload: FileUpload, req: Request, state: InternalState) -> IO[RequestBodyContents]:  #869 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #869 (line in Coconut source)
            if _coconut.isinstance(upload, _coconut.unhandled_data_type(FileUploadMemory, 1)[0] or FileUploadMemory) or _coconut.isinstance(upload, _coconut.unhandled_data_type(FileUploadDisk, 1)[0] or FileUploadDisk) or _coconut.isinstance(upload, _coconut.unhandled_data_type(FileUploadSource, 1)[0] or FileUploadSource):  #869 (line in Coconut source)
                pass  #869 (line in Coconut source)
            else:  #869 (line in Coconut source)
                _coconut.match_must_be_total(upload)  #869 (line in Coconut source)
        _coconut_case_fields_0 = _coconut_match_fields(None, FileUploadMemory, 'FileUploadMemory', 1)  # type: _coconut_matched_fields  #875 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, FileUploadDisk, 'FileUploadDisk', 1)  # type: _coconut_matched_fields  #876 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, FileUploadSource, 'FileUploadSource', 1)  # type: _coconut_matched_fields  #878 (line in Coconut source)
        if _coconut.isinstance(upload, FileUploadMemory):  #875 (line in Coconut source)
            _coconut_case_back_end_0 = _coconut.data_fields_tuple(_coconut.fields_of(FileUploadMemory)(upload))[0]  #875 (line in Coconut source)
            return _read_form(_coconut_case_back_end_0, mkFileInfoLBS, req)  #875 (line in Coconut source)
        if _coconut.isinstance(upload, FileUploadDisk):  #876 (line in Coconut source)
            _coconut_case_back_end_1 = _coconut.data_fields_tuple(_coconut.fields_of(FileUploadDisk)(upload))[0]  #876 (line in Coconut source)
            return _read_form(_coconut_partial(_coconut_case_back_end_1, state), mkFileInfoFile, req)  #877 (line in Coconut source)
        if _coconut.isinstance(upload, FileUploadSource):  #878 (line in Coconut source)
            _coconut_case_back_end_2 = _coconut.data_fields_tuple(_coconut.fields_of(FileUploadSource)(upload))[0]  #878 (line in Coconut source)
            return _read_form(_coconut_case_back_end_2, mkFileInfoSource, req)  #879 (line in Coconut source)


        raise _coconut.NotImplementedError  #869 (line in Coconut source)
else:  #869 (line in Coconut source)
    @_coconut_tco  #869 (line in Coconut source)
    @_coconut_match_params('1 upload, req, state', {"upload": 'FileUpload', "req": 'Request', "state": 'InternalState', "return": 'IO[RequestBodyContents]'})  #869 (line in Coconut source)
    def _read_body(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #869 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #869 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #869 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #869 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #869 (line in Coconut source)
        if not _coconut_match_check_1:  #875 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("req" not in _coconut_match_kwargs):  #875 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[0]  #875 (line in Coconut source)
                _coconut_match_set_name_req = _coconut_match_args[1]  #875 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_10, FileUploadMemory if TYPE_CHECKING or _coconut_type(FileUploadMemory) is _coconut_type else _coconut_checkable(FileUploadMemory)):  #875 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_fields(_coconut_match_temp_10, FileUploadMemory, 'FileUploadMemory', 1)  # type: _coconut_matched_fields  #875 (line in Coconut source)
                    if _coconut_match_temp_11 is not None:  #875 (line in Coconut source)
                        _coconut_match_set_name_back_end = _coconut_match_temp_11[0]  #875 (line in Coconut source)
                        if not _coconut_match_kwargs:  #875 (line in Coconut source)
                            _coconut_match_check_1 = True  #875 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_11 is None:  #875 (line in Coconut source)
                        _coconut_match_check_1 = None  #875 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_10, FileUploadMemory, 'FileUploadMemory', 1, ())  #875 (line in Coconut source)
            if _coconut_match_check_1:  #875 (line in Coconut source)
                back_end = _coconut_match_set_name_back_end  #875 (line in Coconut source)
                req = _coconut_match_set_name_req  #875 (line in Coconut source)

                return _coconut_tail_call_of(_read_form)(back_end, mkFileInfoLBS, req)  #875 (line in Coconut source)

        if not _coconut_match_check_1:  #876 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #876 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("req" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("state" in _coconut_match_kwargs)):  #876 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[0]  #876 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("req")  #876 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("state")  #876 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_12, FileUploadDisk if TYPE_CHECKING or _coconut_type(FileUploadDisk) is _coconut_type else _coconut_checkable(FileUploadDisk)):  #876 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_fields(_coconut_match_temp_12, FileUploadDisk, 'FileUploadDisk', 1)  # type: _coconut_matched_fields  #876 (line in Coconut source)
                    _coconut_match_set_name_req = _coconut_match_temp_13  #876 (line in Coconut source)
                    _coconut_match_set_name_state = _coconut_match_temp_14  #876 (line in Coconut source)
                    if _coconut_match_temp_15 is not None:  #876 (line in Coconut source)
                        _coconut_match_set_name_back_end = _coconut_match_temp_15[0]  #876 (line in Coconut source)
                        if not _coconut_match_kwargs:  #876 (line in Coconut source)
                            _coconut_match_check_1 = True  #876 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_15 is None:  #876 (line in Coconut source)
                        _coconut_match_check_1 = None  #876 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_12, FileUploadDisk, 'FileUploadDisk', 1, ())  #876 (line in Coconut source)
            if _coconut_match_check_1:  #876 (line in Coconut source)
                back_end = _coconut_match_set_name_back_end  #876 (line in Coconut source)
                req = _coconut_match_set_name_req  #876 (line in Coconut source)
                state = _coconut_match_set_name_state  #876 (line in Coconut source)

                return _coconut_tail_call_of(_read_form)(_coconut_partial(back_end, state), mkFileInfoFile, req)  #877 (line in Coconut source)

        if not _coconut_match_check_1:  #878 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #878 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("req" not in _coconut_match_kwargs):  #878 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[0]  #878 (line in Coconut source)
                _coconut_match_set_name_req = _coconut_match_args[1]  #878 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_16, FileUploadSource if TYPE_CHECKING or _coconut_type(FileUploadSource) is _coconut_type else _coconut_checkable(FileUploadSource)):  #878 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_fields(_coconut_match_temp_16, FileUploadSource, 'FileUploadSource', 1)  # type: _coconut_matched_fields  #878 (line in Coconut source)
                    if _coconut_match_temp_17 is not None:  #878 (line in Coconut source)
                        _coconut_match_set_name_back_end = _coconut_match_temp_17[0]  #878 (line in Coconut source)
                        if not _coconut_match_kwargs:  #878 (line in Coconut source)
                            _coconut_match_check_1 = True  #878 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_17 is None:  #878 (line in Coconut source)
                        _coconut_match_check_1 = None  #878 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_16, FileUploadSource, 'FileUploadSource', 1, ())  #878 (line in Coconut source)
            if _coconut_match_check_1:  #878 (line in Coconut source)
                back_end = _coconut_match_set_name_back_end  #878 (line in Coconut source)
                req = _coconut_match_set_name_req  #878 (line in Coconut source)

                return _coconut_tail_call_of(_read_form)(back_end, mkFileInfoSource, req)  #879 (line in Coconut source)



        if not _coconut_match_check_1:  #869 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _read_body', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_1 is None and _coconut_match_left_out_0)  #869 (line in Coconut source)




@_coconut_tco  #882 (line in Coconut source)
def _read_form(  #882 (line in Coconut source)
    back_end: T.Any,  #883 (line in Coconut source)
    make: _coconut.typing.Callable[[str, str, T.Any], FileInfo],  #884 (line in Coconut source)
    req: Request  #885 (line in Coconut source)
    ) -> IO[RequestBodyContents]:  #886 (line in Coconut source)
    if TYPE_CHECKING:  #887 (line in Coconut source)
        _coconut_lambda_0 = (  #888 (line in Coconut source)
            lambda _coconut_lambda_arg_0: ([((  #887 (line in Coconut source)
            [(_decode(name), _decode(value)) for name, value in fields], [  #888 (line in Coconut source)
                (_decode(name), make(_decode(path), _decode(info.fileContentType), content))  #890 (line in Coconut source)
                for name, info in files  #891 (line in Coconut source)
                for path in [_unquoted(info.fileName),]  #892 (line in Coconut source)
                for content in [info.fileContent,]  #893 (line in Coconut source)
                if path])) for  #894 (line in Coconut source)
            [fields, files] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #887 (line in Coconut source)
    else:  #887 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #887 (line in Coconut source)
        def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #887 (line in Coconut source)
            if TYPE_CHECKING:  #887 (line in Coconut source)
                _coconut_match_set_name_fields = _coconut.unmatched  #887 (line in Coconut source)
                _coconut_match_set_name_files = _coconut.unmatched  #887 (line in Coconut source)
                fields = _coconut.unmatched  #887 (line in Coconut source)
                files = _coconut.unmatched  #887 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #888 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #887 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #887 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((fields, files))', _coconut_match_args, _coconut_match_kwargs)  #887 (line in Coconut source)
            _coconut_match_temp_18 = _coconut_match_args[0]  #887 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_18, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_18, _coconut.list) or _coconut.isinstance(_coconut_match_temp_18, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_18, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_18) == 2)):  #887 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((fields, files))', _coconut_match_args, _coconut_match_kwargs)  #887 (line in Coconut source)
            _coconut_match_set_name_fields = _coconut_match_temp_18[0]  #887 (line in Coconut source)
            _coconut_match_set_name_files = _coconut_match_temp_18[1]  #887 (line in Coconut source)
            if _coconut_match_kwargs:  #887 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((fields, files))', _coconut_match_args, _coconut_match_kwargs)  #887 (line in Coconut source)
            fields = _coconut_match_set_name_fields  #887 (line in Coconut source)
            files = _coconut_match_set_name_files  #887 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_18, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_18, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_18, _coconut.str_like_types)):  #887 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((fields, files))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #887 (line in Coconut source)
            return ([(_decode(name), _decode(value)) for name, value in fields], [  #888 (line in Coconut source)
                    (_decode(name), make(_decode(path), _decode(info.fileContentType), content))  #890 (line in Coconut source)
                    for name, info in files  #891 (line in Coconut source)
                    for path in [_unquoted(info.fileName),]  #892 (line in Coconut source)
                    for content in [info.fileContent,]  #893 (line in Coconut source)
                    if path])  #894 (line in Coconut source)

    return _coconut_tail_call_of(_Parse.parseRequestBody(back_end, req).__fmap__)(((lambda _coconut_lambda_arg_0: ([((  #887 (line in Coconut source)
        [(_decode(name), _decode(value)) for name, value in fields], [  #888 (line in Coconut source)
            (_decode(name), make(_decode(path), _decode(info.fileContentType), content))  #890 (line in Coconut source)
            for name, info in files  #891 (line in Coconut source)
            for path in [_unquoted(info.fileName),]  #892 (line in Coconut source)
            for content in [info.fileContent,]  #893 (line in Coconut source)
            if path])) for  #894 (line in Coconut source)
        [fields, files] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0))  #887 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_read_form)  #882 (line in Coconut source)


def _unquoted(s: bytes) -> bytes:  #899 (line in Coconut source)
    return (s[1:-1] if len(s) >= 2 and s[:1] == s[-1:] and s[:1] in (b'"', b"'") else s)  #900 (line in Coconut source)


#: getPostParams :: MonadHandler m => m [(Text, Text)]
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_unquoted)  #899 (line in Coconut source)


getPostParams: _H[_coconut.typing.Sequence[(_coconut.typing.Tuple[str, str])]] = runRequestBody.__fmap__(_coconut.operator.itemgetter((0)))  #905 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #905 (line in Coconut source)


@_coconut_tco  #908 (line in Coconut source)
def lookupPostParams(name: str) -> _H[_coconut.typing.Sequence[str]]:  #908 (line in Coconut source)
    """
    lookupPostParams :: (MonadResource m, MonadHandler m) => Text -> m [Text]
    """  #911 (line in Coconut source)
    return _coconut_tail_call_of(getPostParams.__fmap__)(_coconut_partial(_all_of, name))  #912 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lookupPostParams)  #908 (line in Coconut source)


@_coconut_tco  #915 (line in Coconut source)
def lookupPostParam(name: str) -> _H[Maybe[str]]:  #915 (line in Coconut source)
    """
    lookupPostParam :: (MonadResource m, MonadHandler m) => Text -> m (Maybe Text)
    """  #918 (line in Coconut source)
    return _coconut_tail_call_of(lookupPostParams(name).__fmap__)(listToMaybe)  #919 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lookupPostParam)  #915 (line in Coconut source)


@_coconut_tco  #922 (line in Coconut source)
def lookupFiles(name: str) -> _H[_coconut.typing.Sequence[FileInfo]]:  #922 (line in Coconut source)
    """
    lookupFiles :: MonadHandler m => Text -> m [FileInfo]
    """  #925 (line in Coconut source)
    return _coconut_tail_call_of(runRequestBody.__fmap__)(lambda found: _all_of(name, found[1]))  #926 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lookupFiles)  #922 (line in Coconut source)


@_coconut_tco  #929 (line in Coconut source)
def lookupFile(name: str) -> _H[Maybe[FileInfo]]:  #929 (line in Coconut source)
    """
    lookupFile :: MonadHandler m => Text -> m (Maybe FileInfo)
    """  #932 (line in Coconut source)
    return _coconut_tail_call_of(lookupFiles(name).__fmap__)(listToMaybe)  #933 (line in Coconut source)


#: rawRequestBody :: MonadHandler m => ConduitT i ByteString m ()
#: -- the body as it is, a piece at a time
if not TYPE_CHECKING: _coconut_lazy_annotate_def(lookupFile)  #929 (line in Coconut source)


rawRequestBody: ConduitT[T.Any, bytes, Unit] = T.cast(  #938 (line in Coconut source)
    T.Any,  #939 (line in Coconut source)
    _C.repeatWhileM(  #940 (line in Coconut source)
        (bind)(T.cast(T.Any, waiRequest), (_coconut_base_compose(getRequestBodyChunk, (liftIO, 0, False)))), (_coconut_complex_partial(_coconut.operator.ne, {1: b""}, 2, ()))))  #941 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #938 (line in Coconut source)


# Files:


@_coconut_tco  #949 (line in Coconut source)
def mkFileInfoLBS(name: str, content_type: str, content: bytes) -> FileInfo:  #949 (line in Coconut source)
    """
    mkFileInfoLBS :: Text -> Text -> ByteString -> FileInfo
    """  #952 (line in Coconut source)
    return _coconut_tail_call_of(mkFileInfoSource)(name, content_type, yield_(content))  #953 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mkFileInfoLBS)  #949 (line in Coconut source)


@_coconut_tco  #956 (line in Coconut source)
def mkFileInfoFile(name: str, content_type: str, path: str) -> FileInfo:  #956 (line in Coconut source)
    """
    mkFileInfoFile :: Text -> Text -> FilePath -> FileInfo
    """  #959 (line in Coconut source)
    return _coconut_tail_call_of(mkFileInfoSource)(name, content_type, _C.sourceFile(path))  #960 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mkFileInfoFile)  #956 (line in Coconut source)


@_coconut_tco  #963 (line in Coconut source)
def mkFileInfoSource(  #963 (line in Coconut source)
    name: str,  #964 (line in Coconut source)
    content_type: str,  #965 (line in Coconut source)
    source: ConduitT[T.Any, bytes, Unit]  #966 (line in Coconut source)
    ) -> FileInfo:  #967 (line in Coconut source)
    """
    mkFileInfoSource :: Text -> Text -> ConduitT () ByteString (ResourceT IO) () -> FileInfo
    """  #970 (line in Coconut source)
    return _coconut_tail_call_of(FileInfo)(name, content_type, source, lambda path: runConduitRes((_coconut_op_U2e_U7c)(  #971 (line in Coconut source)
        source, _C.sinkFile(path))))  #972 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mkFileInfoSource)  #963 (line in Coconut source)


@_coconut_tco  #976 (line in Coconut source)
def fileSource(info: FileInfo) -> ConduitT[T.Any, bytes, Unit]:  #976 (line in Coconut source)
    """
    fileSource :: MonadResource m => FileInfo -> ConduitT () ByteString m ()
    """  #979 (line in Coconut source)
    return _coconut_tail_call_of(transPipe)(liftResourceT, info.fileSourceRaw)  #980 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fileSource)  #976 (line in Coconut source)


@_coconut_tco  #983 (line in Coconut source)
def fileSourceByteString(info: FileInfo) -> _H[bytes]:  #983 (line in Coconut source)
    """
    fileSourceByteString :: MonadResource m => FileInfo -> m ByteString
    """  #986 (line in Coconut source)
    return _coconut_tail_call_of(runConduit((_coconut_op_U2e_U7c)(fileSource(info), _C.sinkList)).__fmap__)(b"".join)  #987 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fileSourceByteString)  #983 (line in Coconut source)


@_coconut_tco  #990 (line in Coconut source)
def fileMove(info: FileInfo, path: str) -> IO[Unit]:  #990 (line in Coconut source)
    """
    fileMove :: FileInfo -> FilePath -> IO ()
    -- saves a file
    """  #994 (line in Coconut source)
    return _coconut_tail_call_of(info.fileMove)(path)  #995 (line in Coconut source)


# Choosing what type of response to give:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fileMove)  #990 (line in Coconut source)


class ProvidedRep(_coconut.NamedTuple("ProvidedRep", [("contentType", 'ContentType'), ("content", '_H[Content]')])):  #1001 (line in Coconut source)
    """
    data ProvidedRep m = ProvidedRep ContentType (m Content)
    """  #1004 (line in Coconut source)


    __slots__ = ()  #1001 (line in Coconut source)
    _coconut_is_data = True  #1001 (line in Coconut source)
    __match_args__ = ('contentType', 'content')  #1001 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #1001 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #1001 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #1001 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #1001 (line in Coconut source)
    def __eq__(self, other):  #1001 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #1001 (line in Coconut source)
    def __hash__(self):  #1001 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #1001 (line in Coconut source)
    if not TYPE_CHECKING:  #1001 (line in Coconut source)
        contentType: ContentType  #1001 (line in Coconut source)
        content: _H[Content]  #1001 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #1001 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #1001 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #1001 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #1001 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #1001 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (contentType, content,) = _coconut.data_field_getters(2)  #1001 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #1001 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('contentType', 'content'))  #1001 (line in Coconut source)

if TYPE_CHECKING:  #1007 (line in Coconut source)
    _Reps = _coconut.TypeAliasType("_Reps", 'Writer[T.List[ProvidedRep], T.Any, Unit]')  # type: _coconut.typing.TypeAlias  #1007 (line in Coconut source)
else:  #1007 (line in Coconut source)
    _Reps = _coconut_type_alias('_Reps', 'Writer[T.List[ProvidedRep], T.Any, Unit]', _coconut.globals())  #1007 (line in Coconut source)



_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #1010 (line in Coconut source)

@_coconut_tco  #1014 (line in Coconut source)
def provideRep(tp: T.Any, handler: _H[_coconut_typevar_A_8]) -> _Reps:  #1010 (line in Coconut source)
    """
    provideRep :: (Monad m, HasContentType a) => m a -> Writer (Endo [ProvidedRep m]) ()
    -- given the handler's type of result, which says what type of content it is
    """  #1014 (line in Coconut source)
    return _coconut_tail_call_of(provideRepType)(getContentType(tp), handler)  #1015 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(provideRep)  #1010 (line in Coconut source)


_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #1018 (line in Coconut source)

@_coconut_tco  #1021 (line in Coconut source)
def provideRepType(content_type: ContentType, handler: _H[_coconut_typevar_A_9]) -> _Reps:  #1018 (line in Coconut source)
    """
    provideRepType :: (Monad m, ToContent a) => ContentType -> m a -> Writer (Endo [ProvidedRep m]) ()
    """  #1021 (line in Coconut source)
    return _coconut_tail_call_of(tell)(  #1022 (line in Coconut source)
        [ProvidedRep(content_type, HandlerFor.resolve(handler).__fmap__(toContent)),])  #1023 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(provideRepType)  #1018 (line in Coconut source)


@_coconut_tco  #1027 (line in Coconut source)
def selectRep(*provided: _Reps) -> _H[TypedContent]:  #1027 (line in Coconut source)
    """
    selectRep :: MonadHandler m => Writer (Endo [ProvidedRep m]) () -> m TypedContent
    -- runs the handler for the type of content that the client would rather
    --  have, or the first one if it doesn't want any of them:
    --      selectRep(provideRep(Html, page), provideRep(Value, pure(toJSON(x))))
    """  #1033 (line in Coconut source)
    _coconut_where_reps_0 = [rep for reps in provided for rep in execWriter(reps)]  #1039 (line in Coconut source)


    return _coconut_tail_call_of((bind))(getRequest, (lambda req: (  #1034 (line in Coconut source)
        _represent(next(_acceptable(_coconut_where_reps_0, req.reqAccept), _coconut_where_reps_0[0]))  #1035 (line in Coconut source)
        if  #1036 (line in Coconut source)
        _coconut_where_reps_0 else sendResponseStatus(status500, "No reps provided to selectRep"))))  #1037 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(selectRep)  #1027 (line in Coconut source)


@_coconut_tco  #1042 (line in Coconut source)
def _represent(rep: ProvidedRep) -> _H[TypedContent]:  #1042 (line in Coconut source)
    return _coconut_tail_call_of(liftHandler)(  #1042 (line in Coconut source)
        rep.content.__fmap__(_coconut_partial(TypedContent, rep.contentType)))  #1043 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_represent)  #1042 (line in Coconut source)


def _acceptable(  #1047 (line in Coconut source)
    reps: _coconut.typing.Sequence[ProvidedRep],  #1048 (line in Coconut source)
    accept: _coconut.typing.Sequence[ContentType]  #1049 (line in Coconut source)
    ) -> T.Iterator[ProvidedRep]:  #1050 (line in Coconut source)
    """The representations that a client accepts, from what it wants most."""  #1051 (line in Coconut source)
    named = {name: rep for rep in reversed(reps) for name in _names(rep.contentType)}  #1052 (line in Coconut source)
    of_main = {contentTypeTypes(rep.contentType)[0]: rep for rep in reversed(reps)}  #1053 (line in Coconut source)
    return (  #1054 (line in Coconut source)
        rep  #1055 (line in Coconut source)
        for wanted in accept  #1056 (line in Coconut source)
        for main, sub in [contentTypeTypes(wanted),]  #1057 (line in Coconut source)
        for rep in (  #1058 (line in Coconut source)
            reps[:1]  #1059 (line in Coconut source)
            if main == sub == b"*"  #1060 (line in Coconut source)
            else [of_main.get(main),]  #1061 (line in Coconut source)
            if sub == b"*"  #1062 (line in Coconut source)
            else [named.get(name) for name in _names(wanted)])  #1063 (line in Coconut source)
        if rep is not None)  #1065 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_acceptable)  #1047 (line in Coconut source)


def _names(content_type: ContentType) -> _coconut.typing.Sequence[ContentType]:  #1069 (line in Coconut source)
    """What a type of content can be asked for as, from the most exact."""  #1070 (line in Coconut source)
    return [  #1071 (line in Coconut source)
        content_type,  #1072 (line in Coconut source)
        content_type.replace(b" ", b""),  #1073 (line in Coconut source)
        simpleContentType(content_type)]  #1074 (line in Coconut source)


# Making responses while they're sent:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_names)  #1069 (line in Coconut source)


@_coconut_tco  #1081 (line in Coconut source)
def respond(content_type: ContentType, x: T.Any) -> _H[TypedContent]:  #1081 (line in Coconut source)
    """
    respond :: (Monad m, ToContent a) => ContentType -> a -> m TypedContent
    """  #1084 (line in Coconut source)
    return _coconut_tail_call_of(pure)(TypedContent(content_type, toContent(x)))  #1085 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(respond)  #1081 (line in Coconut source)


@_coconut_tco  #1088 (line in Coconut source)
def respondSource(  #1088 (line in Coconut source)
    content_type: ContentType,  #1089 (line in Coconut source)
    source: ConduitT[T.Any, T.Any, Unit]  #1090 (line in Coconut source)
    ) -> _H[TypedContent]:  #1091 (line in Coconut source)
    """
    respondSource :: ContentType -> ConduitT () (Flush Builder) (HandlerFor site) () -> HandlerFor site TypedContent
    -- what the source gives is sent as it comes (see sendChunk and sendFlush)
    """  #1095 (line in Coconut source)
    return _coconut_tail_call_of(liftHandler)(  #1096 (line in Coconut source)
        handlerFor(lambda hd: IO.__pure__(  #1097 (line in Coconut source)
            TypedContent(  #1098 (line in Coconut source)
                content_type,  #1099 (line in Coconut source)
                ContentSource(  #1100 (line in Coconut source)
                    transPipe(lambda m: liftIO(runHandlerFor(m, hd)), source))))))  #1101 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(respondSource)  #1088 (line in Coconut source)


@_coconut_tco  #1108 (line in Coconut source)
def sendChunk(x: T.Any) -> ConduitT[T.Any, Flush[T.Any], Unit]:  #1108 (line in Coconut source)
    """
    sendChunk :: (Monad m, ToFlushBuilder a) => a -> ConduitT i (Flush Builder) m ()
    """  #1111 (line in Coconut source)
    return _coconut_tail_call_of(yield_)(toFlushBuilder(x))  #1112 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sendChunk)  #1108 (line in Coconut source)


sendChunkBS = sendChunk  #1115 (line in Coconut source)
sendChunkLBS = sendChunk  #1116 (line in Coconut source)
sendChunkText = sendChunk  #1117 (line in Coconut source)
sendChunkLazyText = sendChunk  #1118 (line in Coconut source)
sendChunkHtml = sendChunk  #1119 (line in Coconut source)

#: sendFlush :: Monad m => ConduitT i (Flush Builder) m ()
#: -- sends what there is so far
sendFlush: ConduitT[T.Any, Flush[T.Any], Unit] = yield_(Flush_())  #1123 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #1123 (line in Coconut source)


# Names, and results that are kept for the rest of a request:


#: newIdent :: MonadHandler m => m Text
#: -- a name that nothing else in the page has, for an id or a class
newIdent: _H[str] = (bind)(T.cast(  #1131 (line in Coconut source)
    T.Any, _modify(lambda s: s._replace(ghsIdent=s.ghsIdent + 1))),  #1132 (line in Coconut source)
    const(_gets(lambda s: f"hident{s.ghsIdent}")))  #1133 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #1131 (line in Coconut source)


_coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", infer_variance=True)  #1136 (line in Coconut source)

@_coconut_tco  #1139 (line in Coconut source)
def cacheGet(tp: type[_coconut_typevar_A_10]) -> _H[Maybe[_coconut_typevar_A_10]]:  #1136 (line in Coconut source)
    """
    cacheGet :: (MonadHandler m, Typeable a) => m (Maybe a)
    """  #1139 (line in Coconut source)
    return _coconut_tail_call_of(_gets)(lambda s: Just(s.ghsCache[tp]) if tp in s.ghsCache else nothing)  #1140 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cacheGet)  #1136 (line in Coconut source)


_coconut_typevar_A_11 = _coconut.typing.TypeVar("_coconut_typevar_A_11", infer_variance=True)  #1143 (line in Coconut source)

@_coconut_tco  #1146 (line in Coconut source)
def cacheSet(tp: type[_coconut_typevar_A_11], x: _coconut_typevar_A_11) -> _H[Unit]:  #1143 (line in Coconut source)
    """
    cacheSet :: (MonadHandler m, Typeable a) => a -> m ()
    """  #1146 (line in Coconut source)
    return _coconut_tail_call_of(_modify)(lambda s: s._replace(ghsCache=_coconut_frozendict({**s.ghsCache, tp: x})))  #1147 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cacheSet)  #1143 (line in Coconut source)


_coconut_typevar_A_12 = _coconut.typing.TypeVar("_coconut_typevar_A_12", infer_variance=True)  #1150 (line in Coconut source)

@_coconut_tco  #1155 (line in Coconut source)
def cached(tp: type[_coconut_typevar_A_12], action: _H[_coconut_typevar_A_12]) -> _H[_coconut_typevar_A_12]:  #1150 (line in Coconut source)
    """
    cached :: (MonadHandler m, Typeable a) => m a -> m a
    -- the action's result, which is found at most once in a request. There's
    --  one for each type, so give those of your own types.
    """  #1155 (line in Coconut source)
    return _coconut_tail_call_of((bind))(T.cast(T.Any, cacheGet(tp)), (lambda found: maybe(  #1156 (line in Coconut source)
        (bind)(T.cast(T.Any, action), (lambda x: cacheSet(tp, x).__fmap__(const(x)))),  #1157 (line in Coconut source)
        pure,  #1158 (line in Coconut source)
        found)))  #1159 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cached)  #1150 (line in Coconut source)


_coconut_typevar_A_13 = _coconut.typing.TypeVar("_coconut_typevar_A_13", infer_variance=True)  #1163 (line in Coconut source)

@_coconut_tco  #1166 (line in Coconut source)
def cacheByGet(tp: type[_coconut_typevar_A_13], key: bytes) -> _H[Maybe[_coconut_typevar_A_13]]:  #1163 (line in Coconut source)
    """
    cacheByGet :: (MonadHandler m, Typeable a) => ByteString -> m (Maybe a)
    """  #1166 (line in Coconut source)
    return _coconut_tail_call_of(_gets)(lambda s: (  #1167 (line in Coconut source)
        Just(s.ghsCacheBy[tp, key]) if (tp, key) in s.ghsCacheBy else nothing))  #1168 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cacheByGet)  #1163 (line in Coconut source)


_coconut_typevar_A_14 = _coconut.typing.TypeVar("_coconut_typevar_A_14", infer_variance=True)  #1172 (line in Coconut source)

@_coconut_tco  #1175 (line in Coconut source)
def cacheBySet(tp: type[_coconut_typevar_A_14], key: bytes, x: _coconut_typevar_A_14) -> _H[Unit]:  #1172 (line in Coconut source)
    """
    cacheBySet :: (MonadHandler m, Typeable a) => ByteString -> a -> m ()
    """  #1175 (line in Coconut source)
    return _coconut_tail_call_of(_modify)(lambda s: s._replace(ghsCacheBy=_coconut_frozendict({**s.ghsCacheBy, (tp, key): x})))  #1176 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cacheBySet)  #1172 (line in Coconut source)


_coconut_typevar_A_15 = _coconut.typing.TypeVar("_coconut_typevar_A_15", infer_variance=True)  #1179 (line in Coconut source)

@_coconut_tco  #1183 (line in Coconut source)
def cachedBy(tp: type[_coconut_typevar_A_15], key: bytes, action: _H[_coconut_typevar_A_15]) -> _H[_coconut_typevar_A_15]:  #1179 (line in Coconut source)
    """
    cachedBy :: (MonadHandler m, Typeable a) => ByteString -> m a -> m a
    -- cached, with a result for each key as well
    """  #1183 (line in Coconut source)
    return _coconut_tail_call_of((bind))(T.cast(T.Any, cacheByGet(tp, key)), (lambda found: maybe(  #1184 (line in Coconut source)
        (bind)(T.cast(T.Any, action), (lambda x: cacheBySet(tp, key, x).__fmap__(const(x)))),  #1185 (line in Coconut source)
        pure,  #1186 (line in Coconut source)
        found)))  #1187 (line in Coconut source)


# Running handlers elsewhere:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cachedBy)  #1179 (line in Coconut source)


def _detached(hd: HandlerData, state: GHState) -> _coconut.typing.Callable[[_H[T.Any]], IO[T.Any]]:  #1194 (line in Coconut source)
    """Runs handlers that don't depend on a request being there any more."""  #1195 (line in Coconut source)
    _coconut_where_req_1 = setRequestBodyChunks(  #1210 (line in Coconut source)
        IO.__pure__(b""), hd.handlerRequest.reqWaiRequest  #1211 (line in Coconut source)
        )._replace(requestBodyLength=KnownLength(0))  #1212 (line in Coconut source)


    #: handlerToIO :: MonadIO m => HandlerFor site (HandlerFor site a -> m a)
    #: -- what runs handlers in IO, even once this one is done. They have no body to
    #: --  read, and their changes to the session and headers are forgotten.
    return lambda m: runResourceT(  #1196 (line in Coconut source)
        withInternalState(lambda resources: liftIO(  #1197 (line in Coconut source)
            newIORef(  #1198 (line in Coconut source)
                GHState(state.ghsSession)  #1199 (line in Coconut source)
            ).__bind__(lambda ref: runHandlerFor(  #1200 (line in Coconut source)
                m,  #1201 (line in Coconut source)
                hd._replace(  #1202 (line in Coconut source)
                    handlerRequest=hd.handlerRequest._replace(reqWaiRequest=_coconut_where_req_1),  #1203 (line in Coconut source)
                    handlerState=ref,  #1204 (line in Coconut source)
                    handlerResource=resources))))))  #1205 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_detached)  #1194 (line in Coconut source)


handlerToIO: _H[_coconut.typing.Callable[[_H[T.Any]], IO[T.Any]]] = liftHandler(  #1218 (line in Coconut source)
    handlerFor(lambda hd: readIORef(hd.handlerState).__fmap__(_coconut_partial(_detached, hd))))  #1219 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #1218 (line in Coconut source)


@_coconut_tco  #1223 (line in Coconut source)
def forkHandler(  #1223 (line in Coconut source)
    on_error: _coconut.typing.Callable[[Exception], _H[Unit]],  #1224 (line in Coconut source)
    handler: _H[Unit]  #1225 (line in Coconut source)
    ) -> _H[Unit]:  #1226 (line in Coconut source)
    """
    forkHandler :: (SomeException -> HandlerFor site ()) -> HandlerFor site () -> HandlerFor site ()
    -- runs a handler in another thread
    """  #1230 (line in Coconut source)
    def _coconut_lambda_builder_0(_coconut_lambda_locals_0, _coconut_lambda_refs_0):  #1231 (line in Coconut source)
        if TYPE_CHECKING:  #1231 (line in Coconut source)
            run = _coconut.typing.cast(_coconut.typing.Any, None)  #1231 (line in Coconut source)
        else:  #1231 (line in Coconut source)
            try: run = _coconut_lambda_locals_0['run'] if 'run' in _coconut_lambda_locals_0 else _coconut_lambda_refs_0()[0]()  #1231 (line in Coconut source)
            except _coconut.NameError: pass  #1231 (line in Coconut source)
        @_coconut_tco  #1231 (line in Coconut source)
        def _coconut_lambda_1(e: Exception):  #1234 (line in Coconut source)
            return _coconut_tail_call_of(run)(on_error(e))  #1234 (line in Coconut source)
        if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_1, None,  #1231 (line in Coconut source)
                    lambda: {"Exception": lambda: Exception})  #1234 (line in Coconut source)




        return _coconut_lambda_1  #1231 (line in Coconut source)
    return _coconut_tail_call_of((bind))(T.cast(T.Any, handlerToIO), (lambda run: (  #1231 (line in Coconut source)
        liftResourceT(  #1232 (line in Coconut source)
            resourceForkIO(  #1233 (line in Coconut source)
                liftIO(catch(run(handler), _coconut_lambda_builder_0(_coconut.locals(), TYPE_CHECKING or (lambda: (lambda: run, ))))))  #1234 (line in Coconut source)
        ).__fmap__(const(())))))  #1236 (line in Coconut source)


# Protection from requests that other sites make (CSRF):


if not TYPE_CHECKING: _coconut_lazy_annotate_def(forkHandler)  #1223 (line in Coconut source)


defaultCsrfCookieName = b"XSRF-TOKEN"  #1243 (line in Coconut source)
defaultCsrfHeaderName = "X-XSRF-TOKEN"  #1244 (line in Coconut source)
defaultCsrfParamName = "_token"  #1245 (line in Coconut source)


@_coconut_tco  #1248 (line in Coconut source)
def setCsrfCookieWithCookie(cookie: SetCookie) -> _H[Unit]:  #1248 (line in Coconut source)
    """
    setCsrfCookieWithCookie :: MonadHandler m => SetCookie -> m ()
    """  #1251 (line in Coconut source)
    return _coconut_tail_call_of((bind))(getRequest, (lambda req: maybe(  #1252 (line in Coconut source)
        pure(()),  #1253 (line in Coconut source)
        lambda token: setCookie(cookie._replace(setCookieValue=token.encode())),  #1254 (line in Coconut source)
        req.reqToken)))  #1255 (line in Coconut source)


#: setCsrfCookie :: MonadHandler m => m ()
#: -- a cookie with the session's token, for scripts to send in a header
if not TYPE_CHECKING: _coconut_lazy_annotate_def(setCsrfCookieWithCookie)  #1248 (line in Coconut source)


setCsrfCookie: _H[Unit] = setCsrfCookieWithCookie(  #1261 (line in Coconut source)
    defaultSetCookie._replace(  #1262 (line in Coconut source)
        setCookieName=defaultCsrfCookieName, setCookiePath=Just(b"/")))  #1263 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #1261 (line in Coconut source)


class _Checked(_coconut.NamedTuple("_Checked", [("valid", 'bool'), ("expected", 'str')])):  #1268 (line in Coconut source)
    __slots__ = ()  #1268 (line in Coconut source)
    _coconut_is_data = True  #1268 (line in Coconut source)
    __match_args__ = ('valid', 'expected')  #1268 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #1268 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #1268 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #1268 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #1268 (line in Coconut source)
    def __eq__(self, other):  #1268 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #1268 (line in Coconut source)
    def __hash__(self):  #1268 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #1268 (line in Coconut source)
    if not TYPE_CHECKING:  #1268 (line in Coconut source)
        valid: bool  #1268 (line in Coconut source)
        expected: str  #1268 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #1268 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #1268 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #1268 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #1268 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #1268 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (valid, expected,) = _coconut.data_field_getters(2)  #1268 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #1268 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('valid', 'expected'))  #1268 (line in Coconut source)


@_coconut_tco  #1271 (line in Coconut source)
def _check_token(found: Maybe[str], where_: str) -> _H[_Checked]:  #1271 (line in Coconut source)
    return _coconut_tail_call_of(getRequest.__fmap__)(lambda req: _Checked(  #1272 (line in Coconut source)
        _is_valid(req.reqToken, found),  #1273 (line in Coconut source)
        where_ + maybe(  #1274 (line in Coconut source)
            " (which is not currently set)",  #1275 (line in Coconut source)
            lambda value: f" (which has the current, incorrect value: '{value}')",  #1276 (line in Coconut source)
            found)))  #1277 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_check_token)  #1271 (line in Coconut source)


if TYPE_CHECKING:  #1282 (line in Coconut source)
    @_coconut_tco  #1282 (line in Coconut source)
    def _is_valid(token: Maybe[str], found: Maybe[str]) -> bool:  #1282 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #1282 (line in Coconut source)
            if _coconut.isinstance(token, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #1282 (line in Coconut source)
                pass  #1282 (line in Coconut source)
            elif _coconut.isinstance(token, _coconut.unhandled_data_type(Just, 1)[0] or Just):  #1282 (line in Coconut source)
                _coconut.match_unhandled(token)  #1282 (line in Coconut source)
                if _coconut.isinstance(found, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(found, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #1282 (line in Coconut source)
                    pass  #1282 (line in Coconut source)
                else:  #1282 (line in Coconut source)
                    _coconut.match_must_be_total(found)  #1282 (line in Coconut source)
            else:  #1282 (line in Coconut source)
                _coconut.match_must_be_total(token)  #1282 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #1284 (line in Coconut source)
        _coconut_case_fields_4 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #1285 (line in Coconut source)
        _coconut_case_fields_5 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #1287 (line in Coconut source)
        _coconut_case_fields_6 = _coconut_match_fields(None, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #1287 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #1284 (line in Coconut source)
        if _coconut.is_instance(token, _coconut_case_instance_1):  #1284 (line in Coconut source)
            return True  #1284 (line in Coconut source)
        if _coconut.isinstance(token, Just) and _coconut.isinstance(found, Just):  #1285 (line in Coconut source)
            _coconut_case_token_0 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(token))[0]  #1285 (line in Coconut source)
            _coconut_case_found_0 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(found))[0]  #1285 (line in Coconut source)
            return _secrets.compare_digest(_coconut_case_token_0.encode(), _coconut_case_found_0.encode())  #1286 (line in Coconut source)
        _coconut_case_instance_2 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #1287 (line in Coconut source)
        if _coconut.isinstance(token, Just) and _coconut.is_instance(found, _coconut_case_instance_2):  #1287 (line in Coconut source)
            return False  #1287 (line in Coconut source)


        raise _coconut.NotImplementedError  #1282 (line in Coconut source)
else:  #1282 (line in Coconut source)
    @_coconut_tco  #1282 (line in Coconut source)
    @_coconut_match_params('2 token, found', {"token": 'Maybe[str]', "found": 'Maybe[str]', "return": 'bool'})  #1282 (line in Coconut source)
    def _is_valid(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #1282 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #1282 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #1282 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #1282 (line in Coconut source)
        if not TYPE_CHECKING:  #1282 (line in Coconut source)
            _coconut_match_temp_19 = _coconut_sentinel  #1282 (line in Coconut source)
        if not _coconut_match_check_2:  #1284 (line in Coconut source)
            if _coconut_match_args_len == 2:  #1284 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[0]  #1284 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_20, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #1284 (line in Coconut source)
                    _coconut_match_temp_21 = _coconut_match_fields(_coconut_match_temp_20, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #1284 (line in Coconut source)
                    if _coconut_match_temp_21 is not None:  #1284 (line in Coconut source)
                        if not _coconut_match_kwargs:  #1284 (line in Coconut source)
                            _coconut_match_check_2 = True  #1284 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_21 is None:  #1284 (line in Coconut source)
                        _coconut_match_check_2 = None  #1284 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_20, Nothing, 'Nothing', 0, ())  #1284 (line in Coconut source)
            if _coconut_match_check_2:  #1284 (line in Coconut source)

                return True  #1284 (line in Coconut source)

        if not _coconut_match_check_2:  #1285 (line in Coconut source)
            if not TYPE_CHECKING:  #1285 (line in Coconut source)
                _coconut_case_fact_0 = (_coconut.isinstance(_coconut_match_args[0], Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just))) if _coconut_match_args_len == 2 else False  #1285 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #1285 (line in Coconut source)
                if _coconut_match_args_len == 2:  #1285 (line in Coconut source)
                    _coconut_match_temp_22 = _coconut_match_args[0]  #1285 (line in Coconut source)
                    _coconut_match_temp_23 = _coconut_match_args[1]  #1285 (line in Coconut source)
                    if ((not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_22, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)))) and (_coconut.isinstance(_coconut_match_temp_23, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just))):  #1285 (line in Coconut source)
                        _coconut_match_temp_19 = _coconut_match_fields(_coconut_match_temp_22, Just, 'Just', 1)  # type: _coconut_matched_fields  #1285 (line in Coconut source)
                        _coconut_match_temp_24 = _coconut_match_fields(_coconut_match_temp_23, Just, 'Just', 1)  # type: _coconut_matched_fields  #1285 (line in Coconut source)
                        if (_coconut_match_temp_19 is not None) and (_coconut_match_temp_24 is not None):  #1285 (line in Coconut source)
                            _coconut_match_set_name_token = _coconut_match_temp_19[0]  #1285 (line in Coconut source)
                            _coconut_match_set_name_found = _coconut_match_temp_24[0]  #1285 (line in Coconut source)
                            if not _coconut_match_kwargs:  #1285 (line in Coconut source)
                                _coconut_match_check_2 = True  #1285 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_19 is None:  #1285 (line in Coconut source)
                            _coconut_match_check_2 = None  #1285 (line in Coconut source)
                            _coconut_match_left_out_1 = (_coconut_match_temp_22, Just, 'Just', 1, ())  #1285 (line in Coconut source)
                if _coconut_match_check_2:  #1285 (line in Coconut source)
                    token = _coconut_match_set_name_token  #1285 (line in Coconut source)
                    found = _coconut_match_set_name_found  #1285 (line in Coconut source)

                    return _coconut_tail_call_of(_secrets.compare_digest)(token.encode(), found.encode())  #1286 (line in Coconut source)

        if not _coconut_match_check_2:  #1287 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #1287 (line in Coconut source)
                if _coconut_match_args_len == 2:  #1287 (line in Coconut source)
                    _coconut_match_temp_25 = _coconut_match_args[0]  #1287 (line in Coconut source)
                    _coconut_match_temp_26 = _coconut_match_args[1]  #1287 (line in Coconut source)
                    if ((not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_25, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)))) and (_coconut.isinstance(_coconut_match_temp_26, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing))):  #1287 (line in Coconut source)
                        _coconut_match_temp_27 = _coconut_match_fields(_coconut_match_temp_25, Just, 'Just', 1) if TYPE_CHECKING or _coconut_match_temp_19 is not _coconut_match_temp_25 else _coconut_match_temp_25  # type: _coconut_matched_fields  #1287 (line in Coconut source)
                        _coconut_match_temp_28 = _coconut_match_fields(_coconut_match_temp_26, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #1287 (line in Coconut source)
                        if (_coconut_match_temp_27 is not None) and (_coconut_match_temp_28 is not None):  #1287 (line in Coconut source)
                            if not _coconut_match_kwargs:  #1287 (line in Coconut source)
                                _coconut_match_check_2 = True  #1287 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_27 is None:  #1287 (line in Coconut source)
                            _coconut_match_check_2 = None  #1287 (line in Coconut source)
                            _coconut_match_left_out_1 = (_coconut_match_temp_25, Just, 'Just', 1, ())  #1287 (line in Coconut source)
                if _coconut_match_check_2:  #1287 (line in Coconut source)

                    return False  #1287 (line in Coconut source)



        if not _coconut_match_check_2:  #1282 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _is_valid', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_2 is None and _coconut_match_left_out_1)  #1282 (line in Coconut source)




@_coconut_tco  #1290 (line in Coconut source)
def _check_header(name: str) -> _H[_Checked]:  #1290 (line in Coconut source)
    return _coconut_tail_call_of((bind))(lookupHeader(name), (lambda found: _check_token(  #1291 (line in Coconut source)
        found.__fmap__(_decode), f"  - An HTTP header named {name}")))  #1292 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_check_header)  #1290 (line in Coconut source)


@_coconut_tco  #1296 (line in Coconut source)
def _check_param(name: str) -> _H[_Checked]:  #1296 (line in Coconut source)
    return _coconut_tail_call_of((bind))(lookupPostParam(name), (lambda found: _check_token(  #1297 (line in Coconut source)
        found, f"  - A POST parameter named {name}")))  #1298 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_check_param)  #1296 (line in Coconut source)


@_coconut_tco  #1302 (line in Coconut source)
def _forbid(*checks: _Checked) -> _H[Unit]:  #1302 (line in Coconut source)
    if any(_coconut_obj.valid for  #1304 (line in Coconut source)
        _coconut_obj in checks):  #1305 (line in Coconut source)
        return _coconut_tail_call_of(pure)(())  #1303 (line in Coconut source)
    return _coconut_tail_call_of(permissionDenied)(_csrf_error([check.expected for check in checks]))  #1305 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_forbid)  #1302 (line in Coconut source)


def _csrf_error(places: _coconut.typing.Sequence[str]) -> str:  #1309 (line in Coconut source)
    return "\n".join([  #1309 (line in Coconut source)
        "A valid CSRF token wasn't present. Because the request could have been forged, it's been rejected altogether.",  #1310 (line in Coconut source)
        "If you're a developer of this site, these tips will help you debug the issue:",  #1311 (line in Coconut source)
        "- Read the Yesod.Core.Handler docs of the yesod-core package for details on CSRF protection.",  #1312 (line in Coconut source)
        "- Check that your HTTP client is persisting cookies between requests, like a browser does.",  #1313 (line in Coconut source)
        f"- By default, the CSRF token is sent to the client in a cookie named {defaultCsrfCookieName.decode()}.",  #1314 (line in Coconut source)
        "- The server is looking for the token in the following locations:",  #1315 (line in Coconut source)
        *places])  #1316 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_csrf_error)  #1309 (line in Coconut source)


@_coconut_tco  #1320 (line in Coconut source)
def hasValidCsrfHeaderNamed(name: str) -> _H[bool]:  #1320 (line in Coconut source)
    """
    hasValidCsrfHeaderNamed :: MonadHandler m => CI ByteString -> m Bool
    """  #1323 (line in Coconut source)
    return _coconut_tail_call_of(_check_header(name).__fmap__)(((lambda _coconut_obj: _coconut_obj.valid) if TYPE_CHECKING else _coconut.operator.attrgetter("valid")))  #1324 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hasValidCsrfHeaderNamed)  #1320 (line in Coconut source)


@_coconut_tco  #1327 (line in Coconut source)
def checkCsrfHeaderNamed(name: str) -> _H[Unit]:  #1327 (line in Coconut source)
    """
    checkCsrfHeaderNamed :: MonadHandler m => CI ByteString -> m ()
    """  #1330 (line in Coconut source)
    return _coconut_tail_call_of((bind))(_check_header(name), _forbid)  #1331 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(checkCsrfHeaderNamed)  #1327 (line in Coconut source)


@_coconut_tco  #1334 (line in Coconut source)
def hasValidCsrfParamNamed(name: str) -> _H[bool]:  #1334 (line in Coconut source)
    """
    hasValidCsrfParamNamed :: MonadHandler m => Text -> m Bool
    """  #1337 (line in Coconut source)
    return _coconut_tail_call_of(_check_param(name).__fmap__)(((lambda _coconut_obj: _coconut_obj.valid) if TYPE_CHECKING else _coconut.operator.attrgetter("valid")))  #1338 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hasValidCsrfParamNamed)  #1334 (line in Coconut source)


@_coconut_tco  #1341 (line in Coconut source)
def checkCsrfParamNamed(name: str) -> _H[Unit]:  #1341 (line in Coconut source)
    """
    checkCsrfParamNamed :: MonadHandler m => Text -> m ()
    """  #1344 (line in Coconut source)
    return _coconut_tail_call_of((bind))(_check_param(name), _forbid)  #1345 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(checkCsrfParamNamed)  #1341 (line in Coconut source)


@inHandler  #1348 (line in Coconut source)
@do  #1349 (line in Coconut source)
@_coconut_lazy_annotated  #1350 (line in Coconut source)
async def checkCsrfHeaderOrParam(header: str, param: str) -> _H[Unit]:  #1350 (line in Coconut source)
    """
    checkCsrfHeaderOrParam :: (MonadHandler m, MonadLogger m) => CI ByteString -> Text -> m ()
    """  #1353 (line in Coconut source)
    in_header = await _check_header(header)  #1354 (line in Coconut source)
    in_param = await _check_param(param)  #1355 (line in Coconut source)
    return _forbid(in_header, in_param)  #1356 (line in Coconut source)


# In subsites:


#: getSubYesod :: MonadHandler m => m (SubHandlerSite m)
#: -- the subsite

getSubYesod: SubHandlerFor[T.Any, T.Any, T.Any] = liftSubHandler(  #1364 (line in Coconut source)
    subHandlerFor(lambda hd: IO.__pure__(hd.handlerEnv.rheChild)))  #1365 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #1364 (line in Coconut source)

#: getRouteToParent :: MonadHandler m => m (Route (SubHandlerSite m) -> Route (HandlerSite m))
#: -- what makes the whole site's route from one of the subsite
getRouteToParent: SubHandlerFor[T.Any, T.Any, _coconut.typing.Callable[[T.Any], T.Any]] = liftSubHandler(  #1370 (line in Coconut source)
    subHandlerFor(lambda hd: IO.__pure__(hd.handlerEnv.rheRouteToMaster)))  #1371 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #1370 (line in Coconut source)

#: getSubCurrentRoute :: MonadHandler m => m (Maybe (Route (SubHandlerSite m)))
getSubCurrentRoute: SubHandlerFor[T.Any, T.Any, Maybe[T.Any]] = liftSubHandler(  #1375 (line in Coconut source)
    subHandlerFor(lambda hd: IO.__pure__(hd.handlerEnv.rheRoute)))  #1376 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #1375 (line in Coconut source)


__all__ = [  #1380 (line in Coconut source)
    "addContentDispositionFileName",  #1381 (line in Coconut source)
    "addHeader",  #1382 (line in Coconut source)
    "addMessage",  #1383 (line in Coconut source)
    "addMessageI",  #1384 (line in Coconut source)
    "alreadyExpired",  #1385 (line in Coconut source)
    "badMethod",  #1386 (line in Coconut source)
    "cacheByGet",  #1387 (line in Coconut source)
    "cacheBySet",  #1388 (line in Coconut source)
    "cached",  #1389 (line in Coconut source)
    "cachedBy",  #1390 (line in Coconut source)
    "cacheGet",  #1391 (line in Coconut source)
    "cacheSeconds",  #1392 (line in Coconut source)
    "cacheSet",  #1393 (line in Coconut source)
    "checkCsrfHeaderNamed",  #1394 (line in Coconut source)
    "checkCsrfHeaderOrParam",  #1395 (line in Coconut source)
    "checkCsrfParamNamed",  #1396 (line in Coconut source)
    "clearSession",  #1397 (line in Coconut source)
    "clearUltDest",  #1398 (line in Coconut source)
    "defaultCsrfCookieName",  #1399 (line in Coconut source)
    "defaultCsrfHeaderName",  #1400 (line in Coconut source)
    "defaultCsrfParamName",  #1401 (line in Coconut source)
    "deleteCookie",  #1402 (line in Coconut source)
    "deleteSession",  #1403 (line in Coconut source)
    "expiresAt",  #1404 (line in Coconut source)
    "FileInfo",  #1405 (line in Coconut source)
    "fileMove",  #1406 (line in Coconut source)
    "fileSource",  #1407 (line in Coconut source)
    "fileSourceByteString",  #1408 (line in Coconut source)
    "forkHandler",  #1409 (line in Coconut source)
    "Fragment",  #1410 (line in Coconut source)
    "getCurrentRoute",  #1411 (line in Coconut source)
    "getExpires",  #1412 (line in Coconut source)
    "getMessage",  #1413 (line in Coconut source)
    "getMessageRender",  #1414 (line in Coconut source)
    "getMessages",  #1415 (line in Coconut source)
    "getPostParams",  #1416 (line in Coconut source)
    "getRequest",  #1417 (line in Coconut source)
    "getRouteToParent",  #1418 (line in Coconut source)
    "getSession",  #1419 (line in Coconut source)
    "getSubCurrentRoute",  #1420 (line in Coconut source)
    "getSubYesod",  #1421 (line in Coconut source)
    "getsYesod",  #1422 (line in Coconut source)
    "getUrlRender",  #1423 (line in Coconut source)
    "getUrlRenderParams",  #1424 (line in Coconut source)
    "getYesod",  #1425 (line in Coconut source)
    "giveUrlRenderer",  #1426 (line in Coconut source)
    "hamletToRepHtml",  #1427 (line in Coconut source)
    "HandlerFor",  #1428 (line in Coconut source)
    "handlerToIO",  #1429 (line in Coconut source)
    "hasValidCsrfHeaderNamed",  #1430 (line in Coconut source)
    "hasValidCsrfParamNamed",  #1431 (line in Coconut source)
    "invalidArgs",  #1432 (line in Coconut source)
    "invalidArgsI",  #1433 (line in Coconut source)
    "langKey",  #1434 (line in Coconut source)
    "languages",  #1435 (line in Coconut source)
    "lookupBasicAuth",  #1436 (line in Coconut source)
    "lookupBearerAuth",  #1437 (line in Coconut source)
    "lookupCookie",  #1438 (line in Coconut source)
    "lookupCookies",  #1439 (line in Coconut source)
    "lookupFile",  #1440 (line in Coconut source)
    "lookupFiles",  #1441 (line in Coconut source)
    "lookupGetParam",  #1442 (line in Coconut source)
    "lookupGetParams",  #1443 (line in Coconut source)
    "lookupHeader",  #1444 (line in Coconut source)
    "lookupHeaders",  #1445 (line in Coconut source)
    "lookupPostParam",  #1446 (line in Coconut source)
    "lookupPostParams",  #1447 (line in Coconut source)
    "lookupSession",  #1448 (line in Coconut source)
    "lookupSessionBS",  #1449 (line in Coconut source)
    "mkFileInfoFile",  #1450 (line in Coconut source)
    "mkFileInfoLBS",  #1451 (line in Coconut source)
    "mkFileInfoSource",  #1452 (line in Coconut source)
    "neverExpires",  #1453 (line in Coconut source)
    "newIdent",  #1454 (line in Coconut source)
    "notAuthenticated",  #1455 (line in Coconut source)
    "notFound",  #1456 (line in Coconut source)
    "notModified",  #1457 (line in Coconut source)
    "permissionDenied",  #1458 (line in Coconut source)
    "permissionDeniedI",  #1459 (line in Coconut source)
    "ProvidedRep",  #1460 (line in Coconut source)
    "provideRep",  #1461 (line in Coconut source)
    "provideRepType",  #1462 (line in Coconut source)
    "rawRequestBody",  #1463 (line in Coconut source)
    "redirect",  #1464 (line in Coconut source)
    "redirectToPost",  #1465 (line in Coconut source)
    "redirectUltDest",  #1466 (line in Coconut source)
    "redirectWith",  #1467 (line in Coconut source)
    "replaceOrAddHeader",  #1468 (line in Coconut source)
    "RequestBodyContents",  #1469 (line in Coconut source)
    "respond",  #1470 (line in Coconut source)
    "respondSource",  #1471 (line in Coconut source)
    "runRequestBody",  #1472 (line in Coconut source)
    "selectRep",  #1473 (line in Coconut source)
    "sendChunk",  #1474 (line in Coconut source)
    "sendChunkBS",  #1475 (line in Coconut source)
    "sendChunkHtml",  #1476 (line in Coconut source)
    "sendChunkLazyText",  #1477 (line in Coconut source)
    "sendChunkLBS",  #1478 (line in Coconut source)
    "sendChunkText",  #1479 (line in Coconut source)
    "sendFile",  #1480 (line in Coconut source)
    "sendFilePart",  #1481 (line in Coconut source)
    "sendFlush",  #1482 (line in Coconut source)
    "sendRawResponse",  #1483 (line in Coconut source)
    "sendRawResponseNoConduit",  #1484 (line in Coconut source)
    "sendResponse",  #1485 (line in Coconut source)
    "sendResponseCreated",  #1486 (line in Coconut source)
    "sendResponseNoContent",  #1487 (line in Coconut source)
    "sendResponseStatus",  #1488 (line in Coconut source)
    "sendStatusJSON",  #1489 (line in Coconut source)
    "sendWaiApplication",  #1490 (line in Coconut source)
    "sendWaiResponse",  #1491 (line in Coconut source)
    "SessionMap",  #1492 (line in Coconut source)
    "setCookie",  #1493 (line in Coconut source)
    "setCsrfCookie",  #1494 (line in Coconut source)
    "setCsrfCookieWithCookie",  #1495 (line in Coconut source)
    "setEtag",  #1496 (line in Coconut source)
    "setHeader",  #1497 (line in Coconut source)
    "setLanguage",  #1498 (line in Coconut source)
    "setMessage",  #1499 (line in Coconut source)
    "setMessageI",  #1500 (line in Coconut source)
    "setSession",  #1501 (line in Coconut source)
    "setSessionBS",  #1502 (line in Coconut source)
    "setUltDest",  #1503 (line in Coconut source)
    "setUltDestCurrent",  #1504 (line in Coconut source)
    "setUltDestReferer",  #1505 (line in Coconut source)
    "setWeakEtag",  #1506 (line in Coconut source)
    "SubHandlerFor",  #1507 (line in Coconut source)
    "tokenKey",  #1508 (line in Coconut source)
    "toTextUrl",  #1509 (line in Coconut source)
    "waiRequest",  #1510 (line in Coconut source)
    "withUrlRenderer",  #1511 (line in Coconut source)
    "YesodRequest"]  #1512 (line in Coconut source)
