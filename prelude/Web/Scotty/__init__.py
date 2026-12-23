#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x9b3dbcbc

# Compiled with Coconut version 3.4.0-post_dev34
# This file was compiled from ../../../prelude-source/Web/Scotty/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Web.Scotty (the scotty package): web applications as a list of routes, each
with something to do.

    @do
    async def routes() -> ScottyM[Unit]:
        await middleware(logStdoutDev)
        await get("/", html("<h1>Hello!</h1>"))
        await get("/hello/:name", pathParam("name") `bind` (name => text(f"Hello, {name}!")))
        await get("/add/:x/:y", add())
        return post("/users", create_user())

    @do
    async def add() -> ActionM[Unit]:
        x = await pathParam("x", int)       # anything that isn't one goes on to the next route
        y = await pathParam("y", int)
        return json({"sum": x + y})

    scotty(3000, routes()) |> unIO

A parameter's type is given as an argument, and is str if it isn't. For your
own types, define __parseParam__, a static method from a str to an Either[str,
...]. The names that Python has other uses for end with an underscore: next_,
raise_, and so on.

ActionM is a ReaderT over IO, so liftIO brings IO actions into it, and catch,
bracket, and so on work in it. There's no Web.Scotty.Trans: to have something
else in it as well, give it to the functions that make the actions.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
import os as _coconut_os
_coconut_header_info = ('3.4.0-post_dev34', '39', True)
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
        _coconut_module_name = _coconut_os.path.splitext(_coconut_os.path.basename(_coconut_file_dir))[0]
        if _coconut_module_name and _coconut_module_name[0].isalpha() and all(c.isalpha() or c.isdigit() for c in _coconut_module_name) and _coconut_os.path.exists(_coconut_os.path.join(_coconut_file_dir, "__init__.py")):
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
from __coconut__ import *  # pyright: ignore[reportAssignmentType]
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_SupportsLt, _coconut_SupportsLe, _coconut_SupportsGt, _coconut_SupportsGe, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
if _coconut_pop_path:
    _coconut_sys.path.pop(0)
    _coconut_loaded_header = _coconut_sys.modules.get('__coconut__')
    if _coconut_loaded_header is not None:
        _coconut_headers = _coconut_sys.__dict__.setdefault("_coconut_headers", {})
        _coconut_headers.setdefault(getattr(_coconut_loaded_header, "_coconut_header_info", None), _coconut_loaded_header)
        _coconut_headers.setdefault(_coconut_os.path.dirname(getattr(_coconut_loaded_header, "__file__", None) or ""), _coconut_loaded_header)
if _coconut_other_header is not None:
    _coconut_sys.modules['__coconut__'] = _coconut_other_header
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



import re as _re  #31 (line in Coconut source)
import sys as _sys  #32 (line in Coconut source)
import traceback as _traceback  #33 (line in Coconut source)
if TYPE_CHECKING:  #34 (line in Coconut source)
    import typing as T  #34 (line in Coconut source)
else:  #34 (line in Coconut source)
    try:  #34 (line in Coconut source)
        T = _coconut.typing  #34 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #34 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #34 (line in Coconut source)

from prelude.base.classes import bind  #36 (line in Coconut source)
from prelude.base.classes import liftIO  #36 (line in Coconut source)
from prelude.base.classes import fmap  #36 (line in Coconut source)
from prelude.base.instances import defines  #37 (line in Coconut source)
from prelude.base.instances import method  #37 (line in Coconut source)
from prelude.base.io import IO  #38 (line in Coconut source)
from prelude.base.io import putStrLn  #38 (line in Coconut source)
from prelude.base.io import unIO  #38 (line in Coconut source)
from prelude.base.types import Either  #39 (line in Coconut source)
from prelude.base.types import Just  #39 (line in Coconut source)
from prelude.base.types import Left  #39 (line in Coconut source)
from prelude.base.types import Maybe  #39 (line in Coconut source)
from prelude.base.types import Nothing  #39 (line in Coconut source)
from prelude.base.types import Right  #39 (line in Coconut source)
from prelude.base.types import Unit  #39 (line in Coconut source)
from prelude.base.types import either  #39 (line in Coconut source)
from prelude.base.types import maybe  #39 (line in Coconut source)
from prelude.base.types import nothing  #39 (line in Coconut source)
from prelude.Control.Exception import Handler  # NOQA (re-exported)  #40 (line in Coconut source)
from prelude.Control.Exception import SomeAsyncException  # NOQA (re-exported)  #40 (line in Coconut source)
from prelude.Control.Exception import _handled_type  # NOQA (re-exported)  #40 (line in Coconut source)
from prelude.Control.Exception import throwIO  # NOQA (re-exported)  #40 (line in Coconut source)
from prelude.Control.Monad.Catch import catch  # NOQA (re-exported)  #41 (line in Coconut source)
from prelude.Control.Monad.State import State  #42 (line in Coconut source)
from prelude.Control.Monad.State import execState  #42 (line in Coconut source)
from prelude.Control.Monad.State import modify  #42 (line in Coconut source)
from prelude.Control.Monad.Trans.Reader import ReaderT  #43 (line in Coconut source)
from prelude.Control.Monad.Trans.Reader import asks  #43 (line in Coconut source)
from prelude.Control.Monad.Trans.Reader import runReaderT  #43 (line in Coconut source)
from prelude.Control.Monad.Trans.Resource import runResourceT  #44 (line in Coconut source)
from prelude.Control.Monad.Trans.Resource import withInternalState  #44 (line in Coconut source)
from prelude.Data.Aeson import Error  #45 (line in Coconut source)
from prelude.Data.Aeson import Success  #45 (line in Coconut source)
from prelude.Data.Aeson import eitherDecode  #45 (line in Coconut source)
from prelude.Data.Aeson import encode  #45 (line in Coconut source)
from prelude.Data.Aeson import fromJSON  #45 (line in Coconut source)
from prelude.Data.ByteString.Builder import Builder  #46 (line in Coconut source)
from prelude.Data.ByteString.Builder import byteString  #46 (line in Coconut source)
from prelude.Data.IORef import IORef  #47 (line in Coconut source)
from prelude.Data.IORef import modifyIORef  #47 (line in Coconut source)
from prelude.Data.IORef import newIORef  #47 (line in Coconut source)
from prelude.Data.IORef import readIORef  #47 (line in Coconut source)
from prelude.Data.List import lookup  #48 (line in Coconut source)
from prelude.Network.HTTP.Types.Header import ResponseHeaders  #49 (line in Coconut source)
from prelude.Network.HTTP.Types.Header import _header_name  #49 (line in Coconut source)
from prelude.Network.HTTP.Types.Header import _to_bytes  #49 (line in Coconut source)
from prelude.Network.HTTP.Types.Header import hContentType  #49 (line in Coconut source)
from prelude.Network.HTTP.Types.Method import DELETE  #50 (line in Coconut source)
from prelude.Network.HTTP.Types.Method import GET  #50 (line in Coconut source)
from prelude.Network.HTTP.Types.Method import OPTIONS  #50 (line in Coconut source)
from prelude.Network.HTTP.Types.Method import PATCH  #50 (line in Coconut source)
from prelude.Network.HTTP.Types.Method import POST  #50 (line in Coconut source)
from prelude.Network.HTTP.Types.Method import PUT  #50 (line in Coconut source)
from prelude.Network.HTTP.Types.Method import StdMethod  #50 (line in Coconut source)
from prelude.Network.HTTP.Types.Method import renderStdMethod  #50 (line in Coconut source)
from prelude.Network.HTTP.Types.Status import Status  #51 (line in Coconut source)
from prelude.Network.HTTP.Types.Status import status200  #51 (line in Coconut source)
from prelude.Network.HTTP.Types.Status import status300  #51 (line in Coconut source)
from prelude.Network.HTTP.Types.Status import status301  #51 (line in Coconut source)
from prelude.Network.HTTP.Types.Status import status302  #51 (line in Coconut source)
from prelude.Network.HTTP.Types.Status import status303  #51 (line in Coconut source)
from prelude.Network.HTTP.Types.Status import status304  #51 (line in Coconut source)
from prelude.Network.HTTP.Types.Status import status307  #51 (line in Coconut source)
from prelude.Network.HTTP.Types.Status import status308  #51 (line in Coconut source)
from prelude.Network.HTTP.Types.Status import status400  #51 (line in Coconut source)
from prelude.Network.HTTP.Types.Status import status404  #51 (line in Coconut source)
from prelude.Network.HTTP.Types.Status import status413  #51 (line in Coconut source)
from prelude.Network.HTTP.Types.Status import status422  #51 (line in Coconut source)
from prelude.Network.HTTP.Types.Status import status500  #51 (line in Coconut source)
from prelude.Web.FormUrlEncoded import Form  #67 (line in Coconut source)
from prelude.Web.FormUrlEncoded import fromForm  #67 (line in Coconut source)
from prelude.Network.Wai import Application  #68 (line in Coconut source)
from prelude.Network.Wai import Middleware  #68 (line in Coconut source)
from prelude.Network.Wai import Request  #68 (line in Coconut source)
from prelude.Network.Wai import Response  #68 (line in Coconut source)
from prelude.Network.Wai import ResponseReceived  #68 (line in Coconut source)
from prelude.Network.Wai import StreamingBody  #68 (line in Coconut source)
from prelude.Network.Wai import responseBuilder  #68 (line in Coconut source)
from prelude.Network.Wai import responseFile  #68 (line in Coconut source)
from prelude.Network.Wai import responseLBS  #68 (line in Coconut source)
from prelude.Network.Wai import responseStream  #68 (line in Coconut source)
from prelude.Network.Wai import setRequestBodyChunks  #68 (line in Coconut source)
from prelude.Network.Wai.Handler.Warp import Port  #81 (line in Coconut source)
from prelude.Network.Wai.Handler.Warp import Settings  #81 (line in Coconut source)
from prelude.Network.Wai.Handler.Warp import defaultSettings  #81 (line in Coconut source)
from prelude.Network.Wai.Handler.Warp import getPort  #81 (line in Coconut source)
from prelude.Network.Wai.Handler.Warp import runSettings  #81 (line in Coconut source)
from prelude.Network.Wai.Handler.Warp import runSettingsSocket  #81 (line in Coconut source)
from prelude.Network.Wai.Handler.Warp import setPort  #81 (line in Coconut source)
from prelude.Network.Wai.Parse import FileInfo  #90 (line in Coconut source)
from prelude.Network.Wai.Parse import ParseRequestBodyOptions  #90 (line in Coconut source)
from prelude.Network.Wai.Parse import RequestParseException  #90 (line in Coconut source)
from prelude.Network.Wai.Parse import defaultParseRequestBodyOptions  #90 (line in Coconut source)
from prelude.Network.Wai.Parse import lbsBackEnd  #90 (line in Coconut source)
from prelude.Network.Wai.Parse import parseRequestBodyEx  #90 (line in Coconut source)
from prelude.Network.Wai.Parse import tempFileBackEnd  #90 (line in Coconut source)
from prelude.Text.Read import readEither  #99 (line in Coconut source)
from prelude.Text.Regex import matchRegexAll  #100 (line in Coconut source)
from prelude.Text.Regex import mkRegex  #100 (line in Coconut source)
from prelude.typevars import TypeForm  #101 (line in Coconut source)
from prelude.util import unalias  #102 (line in Coconut source)
import prelude.Data.Aeson as _Aeson  #103 (line in Coconut source)


#: type Param = (Text, Text)
if TYPE_CHECKING:  #107 (line in Coconut source)
    Param = _coconut.TypeAliasType("Param", '(_coconut.typing.Tuple[str, str])')  # type: _coconut.typing.TypeAlias  #107 (line in Coconut source)
else:  #107 (line in Coconut source)
    Param = _coconut_type_alias('Param', '(_coconut.typing.Tuple[str, str])', _coconut.globals())  #107 (line in Coconut source)



# What a route's action has to work with:


class _coconut_union_Content(_coconut.union_base):  #113 (line in Coconut source)
    """
    data Content
        = ContentBuilder Builder | ContentFile FilePath | ContentStream StreamingBody | ContentResponse Response
    -- the body of a response, so far
    """  #118 (line in Coconut source)
    __slots__ = ()  #113 (line in Coconut source)
    if TYPE_CHECKING:  #113 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[ContentBuilder], _coconut.typing.Type[ContentFile], _coconut.typing.Type[ContentStream], _coconut.typing.Type[ContentResponse]], ...]]'  #113 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Content]]'  #113 (line in Coconut source)
    else:  #113 (line in Coconut source)
        _coconut_union_variants = ('ContentBuilder', 'ContentFile', 'ContentStream', 'ContentResponse')  #113 (line in Coconut source)
_coconut.class_named(_coconut_py_str('Content'))(_coconut_union_Content)  #113 (line in Coconut source)
class ContentBuilder(_coconut_union_Content, _coconut.typing.NamedTuple("ContentBuilder", [("builder", 'Builder')]), _coconut.union_variant):  #119 (line in Coconut source)
    __slots__ = ()  #119 (line in Coconut source)
    _coconut_is_data = True  #119 (line in Coconut source)
    __match_args__ = ('builder',)  #119 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #119 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #119 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #119 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #119 (line in Coconut source)
    def __eq__(self, other):  #119 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #119 (line in Coconut source)
    def __hash__(self):  #119 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #119 (line in Coconut source)
    if not TYPE_CHECKING:  #119 (line in Coconut source)
        builder: Builder  #119 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #119 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #119 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #119 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #119 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #119 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (builder,) = _coconut.data_field_getters(1)  #119 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #119 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('builder',))  #119 (line in Coconut source)
class ContentFile(_coconut_union_Content, _coconut.typing.NamedTuple("ContentFile", [("path", 'str')]), _coconut.union_variant):  #120 (line in Coconut source)
    __slots__ = ()  #120 (line in Coconut source)
    _coconut_is_data = True  #120 (line in Coconut source)
    __match_args__ = ('path',)  #120 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #120 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #120 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #120 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #120 (line in Coconut source)
    def __eq__(self, other):  #120 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #120 (line in Coconut source)
    def __hash__(self):  #120 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #120 (line in Coconut source)
    if not TYPE_CHECKING:  #120 (line in Coconut source)
        path: str  #120 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #120 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #120 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #120 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #120 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #120 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (path,) = _coconut.data_field_getters(1)  #120 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #120 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('path',))  #120 (line in Coconut source)
class ContentStream(_coconut_union_Content, _coconut.typing.NamedTuple("ContentStream", [("body", 'StreamingBody')]), _coconut.union_variant):  #121 (line in Coconut source)
    __slots__ = ()  #121 (line in Coconut source)
    _coconut_is_data = True  #121 (line in Coconut source)
    __match_args__ = ('body',)  #121 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #121 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #121 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #121 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #121 (line in Coconut source)
    def __eq__(self, other):  #121 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #121 (line in Coconut source)
    def __hash__(self):  #121 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #121 (line in Coconut source)
    if not TYPE_CHECKING:  #121 (line in Coconut source)
        body: StreamingBody  #121 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #121 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #121 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #121 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #121 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #121 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (body,) = _coconut.data_field_getters(1)  #121 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #121 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('body',))  #121 (line in Coconut source)
class ContentResponse(_coconut_union_Content, _coconut.typing.NamedTuple("ContentResponse", [("res", 'Response')]), _coconut.union_variant):  #122 (line in Coconut source)
    __slots__ = ()  #122 (line in Coconut source)
    _coconut_is_data = True  #122 (line in Coconut source)
    __match_args__ = ('res',)  #122 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #122 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #122 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #122 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #122 (line in Coconut source)
    def __eq__(self, other):  #122 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #122 (line in Coconut source)
    def __hash__(self):  #122 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #122 (line in Coconut source)
    if not TYPE_CHECKING:  #122 (line in Coconut source)
        res: Response  #122 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #122 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #122 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #122 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #122 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #122 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (res,) = _coconut.data_field_getters(1)  #122 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #122 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('res',))  #122 (line in Coconut source)


if TYPE_CHECKING:  #113 (line in Coconut source)
    Content = ContentBuilder | ContentFile | ContentStream | ContentResponse  #113 (line in Coconut source)
else:  #113 (line in Coconut source)
    _coconut_union_Content.__union_variants__ = (ContentBuilder, ContentFile, ContentStream, ContentResponse)  #113 (line in Coconut source)
    _coconut_union_Content.__union__ = _coconut_union_Content  #113 (line in Coconut source)
    Content = _coconut_union_Content  #113 (line in Coconut source)

class _ScottyResponse(_coconut.typing.NamedTuple("_ScottyResponse", [("srStatus", 'Status'), ("srHeaders", 'ResponseHeaders'), ("srContent", 'Content')])):  #125 (line in Coconut source)
    __slots__ = ()  #125 (line in Coconut source)
    _coconut_is_data = True  #125 (line in Coconut source)
    __match_args__ = ('srStatus', 'srHeaders', 'srContent')  #125 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #125 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #125 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #125 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #125 (line in Coconut source)
    def __eq__(self, other):  #125 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #125 (line in Coconut source)
    def __hash__(self):  #125 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #125 (line in Coconut source)
    if not TYPE_CHECKING:  #125 (line in Coconut source)
        srStatus: Status  #125 (line in Coconut source)
        srHeaders: ResponseHeaders  #125 (line in Coconut source)
        srContent: Content  #125 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #125 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #125 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #125 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #125 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #125 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (srStatus, srHeaders, srContent,) = _coconut.data_field_getters(3)  #125 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #125 (line in Coconut source)
    def __new__(cls,  #125 (line in Coconut source)
        srStatus: Status=status200,  #126 (line in Coconut source)
        srHeaders: ResponseHeaders=[],  #127 (line in Coconut source)
        srContent: Content=ContentBuilder(byteString(b""))):  #128 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (srStatus, srHeaders, srContent))  #125 (line in Coconut source)
    if not TYPE_CHECKING:  #125 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2]}  #125 (line in Coconut source)
        _field_defaults = {"srStatus": __new__.__defaults__[0], "srHeaders": __new__.__defaults__[1], "srContent": __new__.__defaults__[2]}  #125 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('srStatus', 'srHeaders', 'srContent'))  #125 (line in Coconut source)


class _Body():  #132 (line in Coconut source)
    """A request's body, which any number of routes can read, as long as they read all of it."""  #133 (line in Coconut source)
    __slots__ = ("request", "limit", "whole", "size")  #134 (line in Coconut source)

    def __init__(self, req: Request) -> None:  #136 (line in Coconut source)
        self.request = req  # NOQA (a body's state)  #137 (line in Coconut source)
        self.whole: _coconut.typing.Optional[bytes] = None  # NOQA (all of it, once it's been read)  #138 (line in Coconut source)
        self.size = 0  # NOQA (how much of it has been read)  #139 (line in Coconut source)
        self.limit = float("inf")  # NOQA (how big it can be)  #140 (line in Coconut source)


    def chunk(self) -> bytes:  #142 (line in Coconut source)
        """The next piece of it."""  #143 (line in Coconut source)
        if self.whole is not None:  #144 (line in Coconut source)
            raise RuntimeError("bodyReader: the body was read already")  #145 (line in Coconut source)
        piece = unIO(self.request.requestBody)  #146 (line in Coconut source)
        self.size += len(piece)  # NOQA (a body's state)  #147 (line in Coconut source)
        if self.size > self.limit:  #148 (line in Coconut source)
            raise RequestTooLarge()  #149 (line in Coconut source)
        return piece  #150 (line in Coconut source)


    @_coconut_tco  #152 (line in Coconut source)
    def read(self) -> bytes:  #152 (line in Coconut source)
        if self.whole is None:  #153 (line in Coconut source)
            self.whole = b"".join(iter(self.chunk, b""))  # NOQA (as above)  #154 (line in Coconut source)
        return _coconut_tail_call_of(T.cast)(bytes, self.whole)  #155 (line in Coconut source)


    @_coconut_tco  #157 (line in Coconut source)
    def again(self) -> Request:  #157 (line in Coconut source)
        """The request, with the body to be read from the start."""  #158 (line in Coconut source)
        pieces = iter([self.read(),])  #159 (line in Coconut source)
        return _coconut_tail_call_of(setRequestBodyChunks)(IO(lambda: next(pieces, b"")), self.request)  #160 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #160 (line in Coconut source)

class ActionEnv(_coconut.typing.NamedTuple("ActionEnv", [("envReq", 'Request'), ("envPathParams", '_coconut.typing.Sequence[Param]'), ("envQueryParams", '_coconut.typing.Sequence[Param]'), ("envBody", '_Body'), ("envResponse", 'IORef[_ScottyResponse]')])):  #163 (line in Coconut source)
    """What an action works with."""  #170 (line in Coconut source)


#: type ActionM = ActionT IO
#: -- what a route does: reads the request, and puts together a response
    __slots__ = ()  #163 (line in Coconut source)
    _coconut_is_data = True  #163 (line in Coconut source)
    __match_args__ = ('envReq', 'envPathParams', 'envQueryParams', 'envBody', 'envResponse')  #163 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #163 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #163 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #163 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #163 (line in Coconut source)
    def __eq__(self, other):  #163 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #163 (line in Coconut source)
    def __hash__(self):  #163 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #163 (line in Coconut source)
    if not TYPE_CHECKING:  #163 (line in Coconut source)
        envReq: Request  #163 (line in Coconut source)
        envPathParams: _coconut.typing.Sequence[Param]  #163 (line in Coconut source)
        envQueryParams: _coconut.typing.Sequence[Param]  #163 (line in Coconut source)
        envBody: _Body  #163 (line in Coconut source)
        envResponse: IORef[_ScottyResponse]  #163 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #163 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #163 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #163 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #163 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #163 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (envReq, envPathParams, envQueryParams, envBody, envResponse,) = _coconut.data_field_getters(5)  #163 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #163 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('envReq', 'envPathParams', 'envQueryParams', 'envBody', 'envResponse'))  #163 (line in Coconut source)

_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #175 (line in Coconut source)
if TYPE_CHECKING:  #175 (line in Coconut source)
    ActionM = _coconut.TypeAliasType("ActionM", 'ReaderT[ActionEnv, IO, _coconut_typevar_A_0]', type_params=(_coconut_typevar_A_0,))  # type: _coconut.typing.TypeAlias  #175 (line in Coconut source)
else:  #175 (line in Coconut source)
    ActionM = _coconut_type_alias('ActionM', 'ReaderT[ActionEnv, IO, _coconut_typevar_A_0]', _coconut.globals(), None, None, (_coconut_typevar_A_0,))  #175 (line in Coconut source)



# Exceptions:


class _ActionError(Exception):  #181 (line in Coconut source)
    """What next_, finish, and redirect throw."""  #182 (line in Coconut source)


class _Next(_ActionError):  #185 (line in Coconut source)
    """Go on to the next route."""  #186 (line in Coconut source)


class _Finish(_ActionError):  #189 (line in Coconut source)
    """Leave the response as it is."""  #190 (line in Coconut source)


class _Redirect(_ActionError):  #193 (line in Coconut source)
    """Go somewhere else."""  #194 (line in Coconut source)


class StatusError(Exception):  #197 (line in Coconut source)
    """
    data StatusError = StatusError Status Text
    -- what raiseStatus throws
    """  #201 (line in Coconut source)

    def __init__(self, status: Status, message: str) -> None:  #203 (line in Coconut source)
        super().__init__(status, message)  #204 (line in Coconut source)
        self.status = status  # NOQA (an exception's fields)  #205 (line in Coconut source)
        self.message = message  # NOQA (an exception's fields)  #206 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  # NOQA (an exception's fields)  #206 (line in Coconut source)

class ScottyException(Exception):  #209 (line in Coconut source)
    """
    data ScottyException
        = RequestTooLarge
        | MalformedJSON ByteString Text
        | MalformedForm Text
        | FailedToParseJSON ByteString Text
        | PathParameterNotFound Text
        | QueryParameterNotFound Text
        | FormFieldNotFound Text
        | FailedToParseParameter Text Text Text
        | WaiRequestParseException RequestParseException
    -- each of which is a subclass, and has a response to go with it
    """  #222 (line in Coconut source)

    def _response(self) -> (_coconut.typing.Tuple[Status, bytes]):  #224 (line in Coconut source)
        return (status400, str(self).encode())  #224 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #224 (line in Coconut source)

class RequestTooLarge(ScottyException):  #227 (line in Coconut source)
    """RequestTooLarge :: ScottyException"""  #228 (line in Coconut source)

    def __str__(self) -> str:  #230 (line in Coconut source)
        return "Request body is too large"  #230 (line in Coconut source)


    def _response(self) -> (_coconut.typing.Tuple[Status, bytes]):  #232 (line in Coconut source)
        return (status413, str(self).encode())  #232 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #232 (line in Coconut source)

class MalformedJSON(ScottyException):  #235 (line in Coconut source)
    """MalformedJSON :: ByteString -> Text -> ScottyException"""  #236 (line in Coconut source)

    def __str__(self) -> str:  #238 (line in Coconut source)
        return (f"jsonData: malformed\nBody: {self.args[0].decode('utf-8', 'replace')}\nError: {self.args[1]}\n")  #239 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #238 (line in Coconut source)

class MalformedForm(ScottyException):  #243 (line in Coconut source)
    """MalformedForm :: Text -> ScottyException"""  #244 (line in Coconut source)

    def __str__(self) -> str:  #246 (line in Coconut source)
        return f"formData: malformed\nError: {self.args[0]}\n"  #246 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #246 (line in Coconut source)

class FailedToParseJSON(ScottyException):  #249 (line in Coconut source)
    """FailedToParseJSON :: ByteString -> Text -> ScottyException"""  #250 (line in Coconut source)

    def __str__(self) -> str:  #252 (line in Coconut source)
        return (f"jsonData: failed to parse\nBody: {self.args[0].decode('utf-8', 'replace')}\nError: {self.args[1]}\n")  #253 (line in Coconut source)


    def _response(self) -> (_coconut.typing.Tuple[Status, bytes]):  #256 (line in Coconut source)
        return (status422, str(self).encode())  #256 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #256 (line in Coconut source)

class PathParameterNotFound(ScottyException):  #259 (line in Coconut source)
    """PathParameterNotFound :: Text -> ScottyException"""  #260 (line in Coconut source)

    def __str__(self) -> str:  #262 (line in Coconut source)
        return f"Path parameter {self.args[0]} not found"  #262 (line in Coconut source)


    def _response(self) -> (_coconut.typing.Tuple[Status, bytes]):  #264 (line in Coconut source)
        return (status500, str(self).encode())  #264 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #264 (line in Coconut source)

class QueryParameterNotFound(ScottyException):  #267 (line in Coconut source)
    """QueryParameterNotFound :: Text -> ScottyException"""  #268 (line in Coconut source)

    def __str__(self) -> str:  #270 (line in Coconut source)
        return f"Query parameter {self.args[0]} not found"  #270 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #270 (line in Coconut source)

class FormFieldNotFound(ScottyException):  #273 (line in Coconut source)
    """FormFieldNotFound :: Text -> ScottyException"""  #274 (line in Coconut source)

    def __str__(self) -> str:  #276 (line in Coconut source)
        return f"Form field {self.args[0]} not found"  #276 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #276 (line in Coconut source)

class FailedToParseParameter(ScottyException):  #279 (line in Coconut source)
    """FailedToParseParameter :: Text -> Text -> Text -> ScottyException"""  #280 (line in Coconut source)

    def __str__(self) -> str:  #282 (line in Coconut source)
        return f"Failed to parse parameter {self.args[0]} {self.args[1]} : {self.args[2]}"  #282 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #282 (line in Coconut source)

class WaiRequestParseException(ScottyException):  #285 (line in Coconut source)
    """WaiRequestParseException :: RequestParseException -> ScottyException"""  #286 (line in Coconut source)

    def __str__(self) -> str:  #288 (line in Coconut source)
        return f"wai-extra Exception: {self.args[0]}"  #288 (line in Coconut source)


    def _response(self) -> (_coconut.typing.Tuple[Status, bytes]):  #290 (line in Coconut source)
        return (status413, str(self).encode())  #290 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #290 (line in Coconut source)

@_coconut_tco  #293 (line in Coconut source)
def throw(exc: BaseException) -> ActionM[T.Any]:  #293 (line in Coconut source)
    """
    throw :: Exception e => e -> ActionM a
    """  #296 (line in Coconut source)
    return _coconut_tail_call_of(liftIO)(throwIO(exc))  #297 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(throw)  #293 (line in Coconut source)


@_coconut_tco  #300 (line in Coconut source)
def raiseStatus(code: Status, message: str) -> ActionM[T.Any]:  #300 (line in Coconut source)
    """
    raiseStatus :: Status -> Text -> ActionM a
    """  #303 (line in Coconut source)
    return _coconut_tail_call_of(throw)(StatusError(code, message))  #304 (line in Coconut source)


#: raise :: Text -> ActionM a
#: -- raiseStatus(status500)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(raiseStatus)  #300 (line in Coconut source)


raise_: _coconut.typing.Callable[[str], ActionM[T.Any]] = _coconut_partial(raiseStatus, status500)  #309 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #309 (line in Coconut source)

#: next :: ActionM ()
#: -- gives up on this route, and goes on to the next one that matches
next_: ActionM[T.Any] = liftIO(IO(lambda: _raise(_Next())))  #313 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #313 (line in Coconut source)

#: finish :: ActionM a
#: -- stops here, with the response as it is
finish: ActionM[T.Any] = liftIO(IO(lambda: _raise(_Finish())))  #317 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #317 (line in Coconut source)


def _raise(exc: Exception) -> T.Any:  #320 (line in Coconut source)
    raise exc  #321 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_raise)  #320 (line in Coconut source)


@_coconut_tco  #324 (line in Coconut source)
def redirect(url: str) -> ActionM[T.Any]:  #324 (line in Coconut source)
    """
    redirect :: Text -> ActionM a
    -- redirect302
    """  #328 (line in Coconut source)
    return _coconut_tail_call_of(redirect302)(url)  #329 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(redirect)  #324 (line in Coconut source)


def _redirecting(status: Status) -> _coconut.typing.Callable[[str], ActionM[T.Any]]:  #332 (line in Coconut source)
    return lambda url: throw(_Redirect(status, url))  #332 (line in Coconut source)


#: redirect300, redirect301, redirect302, redirect303, redirect304, redirect307, redirect308 :: Text -> ActionM a
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_redirecting)  #332 (line in Coconut source)


redirect300 = _redirecting(status300)  #336 (line in Coconut source)
redirect301 = _redirecting(status301)  #337 (line in Coconut source)
redirect302 = _redirecting(status302)  #338 (line in Coconut source)
redirect303 = _redirecting(status303)  #339 (line in Coconut source)
redirect304 = _redirecting(status304)  #340 (line in Coconut source)
redirect307 = _redirecting(status307)  #341 (line in Coconut source)
redirect308 = _redirecting(status308)  #342 (line in Coconut source)


#: rescue :: Exception e => ActionM a -> (e -> ActionM a) -> ActionM a
rescue = catch  #346 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #349 (line in Coconut source)

@_coconut_tco  #349 (line in Coconut source)
def liftAndCatchIO(action: IO[_coconut_typevar_A_1]) -> ActionM[_coconut_typevar_A_1]:  #349 (line in Coconut source)
    """
    liftAndCatchIO :: IO a -> ActionM a
    """  #352 (line in Coconut source)
    return _coconut_tail_call_of(liftIO)(action)  #353 (line in Coconut source)


# The request:

#: request :: ActionM Request
if not TYPE_CHECKING: _coconut_lazy_annotate_def(liftAndCatchIO)  #349 (line in Coconut source)


request: ActionM[Request] = asks(((lambda _coconut_obj: _coconut_obj.envReq) if TYPE_CHECKING else _coconut.operator.attrgetter("envReq")))  #359 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #359 (line in Coconut source)


@_coconut_tco  #362 (line in Coconut source)
def header(name: str) -> ActionM[Maybe[str]]:  #362 (line in Coconut source)
    """
    header :: Text -> ActionM (Maybe Text)
    """  #365 (line in Coconut source)
    return _coconut_tail_call_of(asks)(lambda env: fmap(_decode, lookup(_header_name(name), env.envReq.requestHeaders)))  #366 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(header)  #362 (line in Coconut source)


@_coconut_tco  #369 (line in Coconut source)
def _decode(s: bytes) -> str:  #369 (line in Coconut source)
    return _coconut_tail_call_of(s.decode)("utf-8", "replace")  #369 (line in Coconut source)


#: headers :: ActionM [(Text, Text)]
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_decode)  #369 (line in Coconut source)


headers: ActionM[_coconut.typing.Sequence[(_coconut.typing.Tuple[str, str])]] = asks(lambda env: [  #373 (line in Coconut source)
    (_decode(name.original), _decode(value)) for name, value in env.envReq.requestHeaders])  #374 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #373 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #378 (line in Coconut source)

@_coconut_tco  #378 (line in Coconut source)
def _with_body(func: _coconut.typing.Callable[[_Body], _coconut_typevar_A_2]) -> ActionM[_coconut_typevar_A_2]:  #378 (line in Coconut source)
    def _coconut_lambda_0(env: ActionEnv):  #379 (line in Coconut source)
        return env.envBody  #379 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_0, None, lambda: {"ActionEnv": lambda: ActionEnv})  #379 (line in Coconut source)



    return _coconut_tail_call_of((bind))(asks(_coconut_lambda_0), (lambda found: liftIO(IO(lambda: func(found)))))  #379 (line in Coconut source)


#: body :: ActionM ByteString
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_body)  #378 (line in Coconut source)


body: ActionM[bytes] = _with_body(((lambda _coconut_obj: _coconut_obj.read()) if TYPE_CHECKING else _coconut.operator.methodcaller("read")))  #383 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #383 (line in Coconut source)

#: bodyReader :: ActionM (IO ByteString)
#: -- the body a piece at a time, with b"" at the end
bodyReader: ActionM[IO[bytes]] = asks(lambda env: IO(env.envBody.chunk))  #387 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #387 (line in Coconut source)


@_coconut_tco  #390 (line in Coconut source)
def jsonData(tp: T.Any=_Aeson.Value) -> ActionM[T.Any]:  #390 (line in Coconut source)
    """
    jsonData :: FromJSON a => ActionM a
    -- the body, as JSON for a type
    """  #394 (line in Coconut source)
    return _coconut_tail_call_of((bind))(body, (lambda contents: liftIO(IO(lambda: _parse_json(tp, contents)))))  #395 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(jsonData)  #390 (line in Coconut source)


def _parse_json(tp: T.Any, contents: bytes) -> T.Any:  #398 (line in Coconut source)
    if not contents:  #399 (line in Coconut source)
        raise MalformedJSON(contents, "no data")  #400 (line in Coconut source)
    value = either(lambda reason: _raise(MalformedJSON(contents, reason)), ident, eitherDecode(_Aeson.Value, contents))  #401 (line in Coconut source)
    _coconut_case_match_to_0 = fromJSON(tp, value)  #402 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #403 (line in Coconut source)
    if TYPE_CHECKING:  #403 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #403 (line in Coconut source)
        _coconut_match_set_name_x = _coconut_sentinel  #403 (line in Coconut source)
        x = _coconut_sentinel  #403 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Success):  #403 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, Success, 'Success', 1)  # type: _coconut_matched_fields  #403 (line in Coconut source)
        if _coconut_match_temp_0 is not None:  #403 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_match_temp_0[0]  #403 (line in Coconut source)
            _coconut_case_match_check_0 = True  #403 (line in Coconut source)
    if _coconut_case_match_check_0:  #403 (line in Coconut source)
        x = _coconut_match_set_name_x  #403 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #403 (line in Coconut source)
        return x  #404 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #405 (line in Coconut source)
        if TYPE_CHECKING:  #405 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #405 (line in Coconut source)
            _coconut_match_set_name_reason = _coconut_sentinel  #405 (line in Coconut source)
            reason = _coconut_sentinel  #405 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Error):  #405 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_match_fields(_coconut_case_match_to_0, Error, 'Error', 1)  # type: _coconut_matched_fields  #405 (line in Coconut source)
            if _coconut_match_temp_1 is not None:  #405 (line in Coconut source)
                _coconut_match_set_name_reason = _coconut_match_temp_1[0]  #405 (line in Coconut source)
                _coconut_case_match_check_0 = True  #405 (line in Coconut source)
        if _coconut_case_match_check_0:  #405 (line in Coconut source)
            reason = _coconut_match_set_name_reason  #405 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #405 (line in Coconut source)
            raise FailedToParseJSON(contents, reason)  #406 (line in Coconut source)


# Parameters:


    if _coconut_case_match_check_0 is False:  #402 (line in Coconut source)
        if TYPE_CHECKING:  #402 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #402 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Success, 1)[0] or Success) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Error, 1)[0] or Error):  #402 (line in Coconut source)
                _coconut.match_already_handled()  #402 (line in Coconut source)
            else:  #402 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_0)  #402 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #402 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parse_json)  #398 (line in Coconut source)


if TYPE_CHECKING:  #412 (line in Coconut source)
    @_coconut_tco  #412 (line in Coconut source)
    def parseParam(tp: T.Any, s: str) -> Either[str, T.Any]:  #412 (line in Coconut source)
        """
    parseParam :: Parsable a => Text -> Either Text a
    -- given the type. It's defined for your own types by a static method,
    --  __parseParam__, or else is what read does.
    """  #412 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #412 (line in Coconut source)
else:  #412 (line in Coconut source)
    @_coconut_tco  #412 (line in Coconut source)
    @_coconut_match_params('0 tp, s', {"tp": 'T.Any', "s": 'str', "return": 'Either[str, T.Any]'})  #417 (line in Coconut source)
    def parseParam(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #412 (line in Coconut source)
        """
    parseParam :: Parsable a => Text -> Either Text a
    -- given the type. It's defined for your own types by a static method,
    --  __parseParam__, or else is what read does.
    """  #412 (line in Coconut source)
        def _coconut_mock_0(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #412 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #412 (line in Coconut source)
        while True:  #412 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  #412 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #412 (line in Coconut source)

            if TYPE_CHECKING:  #412 (line in Coconut source)
                _coconut_match_args_orig = _coconut_match_args  #412 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #412 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #412 (line in Coconut source)
            if not _coconut_match_check_0:  #419 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #419 (line in Coconut source)
                if TYPE_CHECKING:  #419 (line in Coconut source)
                    _coconut_match_set_name_tp = _coconut_sentinel  #419 (line in Coconut source)
                    _coconut_match_set_name_s = _coconut_sentinel  #419 (line in Coconut source)
                    tp = _coconut_sentinel  #419 (line in Coconut source)
                    s = _coconut_sentinel  #419 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("tp" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("s" in _coconut_match_kwargs)):  #419 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tp")  #419 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("s")  #419 (line in Coconut source)
                    _coconut_match_set_name_tp = _coconut_match_temp_2  #419 (line in Coconut source)
                    _coconut_match_set_name_s = _coconut_match_temp_3  #419 (line in Coconut source)
                    if not _coconut_match_kwargs:  #419 (line in Coconut source)
                        _coconut_match_check_0 = True  #419 (line in Coconut source)
                if _coconut_match_check_0:  #419 (line in Coconut source)
                    tp = _coconut_match_set_name_tp  #419 (line in Coconut source)
                    s = _coconut_match_set_name_s  #419 (line in Coconut source)
                    if unalias(tp) is not tp:  #419 (line in Coconut source)

                        try:  #419 (line in Coconut source)
                            _coconut_tre_check_0 = parseParam is _coconut_recursive_func_0  #419 (line in Coconut source)
                        except _coconut.NameError:  #419 (line in Coconut source)
                            _coconut_tre_check_0 = False  #419 (line in Coconut source)
                        if _coconut_tre_check_0:  #419 (line in Coconut source)
                            (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(unalias(tp), s)  #419 (line in Coconut source)
                            continue  #419 (line in Coconut source)
                        else:  #419 (line in Coconut source)
                            return _coconut_tail_call_of(parseParam)(unalias(tp), s)  #419 (line in Coconut source)

                    else:  #419 (line in Coconut source)
                        _coconut_match_check_0 = False  #419 (line in Coconut source)

            if not _coconut_match_check_0:  #420 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #420 (line in Coconut source)
                if TYPE_CHECKING:  #420 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #420 (line in Coconut source)
                    _coconut_match_set_name_tp = _coconut_sentinel  #420 (line in Coconut source)
                    _coconut_match_set_name_s = _coconut_sentinel  #420 (line in Coconut source)
                    tp = _coconut_sentinel  #420 (line in Coconut source)
                    s = _coconut_sentinel  #420 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("tp" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("s" in _coconut_match_kwargs)):  #420 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tp")  #420 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("s")  #420 (line in Coconut source)
                    if (defines)(_coconut_match_temp_4, "__parseParam__"):  #420 (line in Coconut source)
                        _coconut_match_set_name_tp = _coconut_match_temp_4  #420 (line in Coconut source)
                        _coconut_match_set_name_s = _coconut_match_temp_5  #420 (line in Coconut source)
                        if not _coconut_match_kwargs:  #420 (line in Coconut source)
                            _coconut_match_check_0 = True  #420 (line in Coconut source)
                if _coconut_match_check_0:  #420 (line in Coconut source)
                    tp = _coconut_match_set_name_tp  #420 (line in Coconut source)
                    s = _coconut_match_set_name_s  #420 (line in Coconut source)

                    return _coconut_tail_call_of(method(tp, "__parseParam__"))(s)  #420 (line in Coconut source)

            if not _coconut_match_check_0:  #421 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #421 (line in Coconut source)
                if TYPE_CHECKING:  #421 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #421 (line in Coconut source)
                    _coconut_match_set_name_s = _coconut_sentinel  #421 (line in Coconut source)
                    s = _coconut_sentinel  #421 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("s" in _coconut_match_kwargs)):  #421 (line in Coconut source)
                    if _coconut_match_args[0] == str:  #421 (line in Coconut source)
                        _coconut_match_temp_6 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("s")  #421 (line in Coconut source)
                        _coconut_match_set_name_s = _coconut_match_temp_6  #421 (line in Coconut source)
                        if not _coconut_match_kwargs:  #421 (line in Coconut source)
                            _coconut_match_check_0 = True  #421 (line in Coconut source)
                if _coconut_match_check_0:  #421 (line in Coconut source)
                    s = _coconut_match_set_name_s  #421 (line in Coconut source)

                    return _coconut_tail_call_of(Right)(s)  #421 (line in Coconut source)

            if not _coconut_match_check_0:  #422 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #422 (line in Coconut source)
                if TYPE_CHECKING:  #422 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #422 (line in Coconut source)
                    _coconut_match_set_name_s = _coconut_sentinel  #422 (line in Coconut source)
                    s = _coconut_sentinel  #422 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("s" in _coconut_match_kwargs)):  #422 (line in Coconut source)
                    if _coconut_match_args[0] == bytes:  #422 (line in Coconut source)
                        _coconut_match_temp_7 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("s")  #422 (line in Coconut source)
                        _coconut_match_set_name_s = _coconut_match_temp_7  #422 (line in Coconut source)
                        if not _coconut_match_kwargs:  #422 (line in Coconut source)
                            _coconut_match_check_0 = True  #422 (line in Coconut source)
                if _coconut_match_check_0:  #422 (line in Coconut source)
                    s = _coconut_match_set_name_s  #422 (line in Coconut source)

                    return _coconut_tail_call_of(Right)(s.encode())  #422 (line in Coconut source)

            if not _coconut_match_check_0:  #423 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #423 (line in Coconut source)
                if TYPE_CHECKING:  #423 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #423 (line in Coconut source)
                    _coconut_match_set_name_s = _coconut_sentinel  #423 (line in Coconut source)
                    s = _coconut_sentinel  #423 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("s" in _coconut_match_kwargs)):  #423 (line in Coconut source)
                    if _coconut_match_args[0] == bool:  #423 (line in Coconut source)
                        _coconut_match_temp_8 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("s")  #423 (line in Coconut source)
                        _coconut_match_set_name_s = _coconut_match_temp_8  #423 (line in Coconut source)
                        if not _coconut_match_kwargs:  #423 (line in Coconut source)
                            _coconut_match_check_0 = True  #423 (line in Coconut source)
                if _coconut_match_check_0:  #423 (line in Coconut source)
                    s = _coconut_match_set_name_s  #423 (line in Coconut source)

                    return _coconut_tail_call_of(_parse_bool)(s.lower())  #423 (line in Coconut source)

            if not _coconut_match_check_0:  #424 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #424 (line in Coconut source)
                if TYPE_CHECKING:  #424 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #424 (line in Coconut source)
                    _coconut_match_set_name_s = _coconut_sentinel  #424 (line in Coconut source)
                    s = _coconut_sentinel  #424 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("s" in _coconut_match_kwargs)):  #424 (line in Coconut source)
                    if _coconut_match_args[0] == int:  #424 (line in Coconut source)
                        _coconut_match_temp_9 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("s")  #424 (line in Coconut source)
                        _coconut_match_set_name_s = _coconut_match_temp_9  #424 (line in Coconut source)
                        if not _coconut_match_kwargs:  #424 (line in Coconut source)
                            _coconut_match_check_0 = True  #424 (line in Coconut source)
                if _coconut_match_check_0:  #424 (line in Coconut source)
                    s = _coconut_match_set_name_s  #424 (line in Coconut source)

                    if _INTEGER.fullmatch(s):  #424 (line in Coconut source)
                        return _coconut_tail_call_of(Right)(int(s))  #424 (line in Coconut source)
                    return _no_parse  #424 (line in Coconut source)

            if not _coconut_match_check_0:  #425 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #425 (line in Coconut source)
                if TYPE_CHECKING:  #425 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #425 (line in Coconut source)
                    _coconut_match_set_name_s = _coconut_sentinel  #425 (line in Coconut source)
                    s = _coconut_sentinel  #425 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("s" in _coconut_match_kwargs)):  #425 (line in Coconut source)
                    if _coconut_match_args[0] == float:  #425 (line in Coconut source)
                        _coconut_match_temp_10 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("s")  #425 (line in Coconut source)
                        _coconut_match_set_name_s = _coconut_match_temp_10  #425 (line in Coconut source)
                        if not _coconut_match_kwargs:  #425 (line in Coconut source)
                            _coconut_match_check_0 = True  #425 (line in Coconut source)
                if _coconut_match_check_0:  #425 (line in Coconut source)
                    s = _coconut_match_set_name_s  #425 (line in Coconut source)

                    if _NUMBER.fullmatch(s):  #425 (line in Coconut source)
                        return _coconut_tail_call_of(Right)(float(s))  #425 (line in Coconut source)
                    return _no_parse  #425 (line in Coconut source)

            if not _coconut_match_check_0:  #426 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #426 (line in Coconut source)
                if TYPE_CHECKING:  #426 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #426 (line in Coconut source)
                    _coconut_match_set_name_tp = _coconut_sentinel  #426 (line in Coconut source)
                    _coconut_match_set_name_s = _coconut_sentinel  #426 (line in Coconut source)
                    tp = _coconut_sentinel  #426 (line in Coconut source)
                    s = _coconut_sentinel  #426 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("tp" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("s" in _coconut_match_kwargs)):  #426 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tp")  #426 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("s")  #426 (line in Coconut source)
                    _coconut_match_set_name_tp = _coconut_match_temp_11  #426 (line in Coconut source)
                    _coconut_match_set_name_s = _coconut_match_temp_12  #426 (line in Coconut source)
                    if not _coconut_match_kwargs:  #426 (line in Coconut source)
                        _coconut_match_check_0 = True  #426 (line in Coconut source)
                if _coconut_match_check_0:  #426 (line in Coconut source)
                    tp = _coconut_match_set_name_tp  #426 (line in Coconut source)
                    s = _coconut_match_set_name_s  #426 (line in Coconut source)
                    if T.get_origin(tp) in _LISTS:  #426 (line in Coconut source)

                        return _coconut_tail_call_of(parseParamList)(T.get_args(tp)[0], s)  #426 (line in Coconut source)
                    else:  #426 (line in Coconut source)
                        _coconut_match_check_0 = False  #426 (line in Coconut source)

            if not _coconut_match_check_0:  #427 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #427 (line in Coconut source)
                if TYPE_CHECKING:  #427 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #427 (line in Coconut source)
                    _coconut_match_set_name_tp = _coconut_sentinel  #427 (line in Coconut source)
                    _coconut_match_set_name_s = _coconut_sentinel  #427 (line in Coconut source)
                    tp = _coconut_sentinel  #427 (line in Coconut source)
                    s = _coconut_sentinel  #427 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("tp" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("s" in _coconut_match_kwargs)):  #427 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tp")  #427 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("s")  #427 (line in Coconut source)
                    _coconut_match_set_name_tp = _coconut_match_temp_13  #427 (line in Coconut source)
                    _coconut_match_set_name_s = _coconut_match_temp_14  #427 (line in Coconut source)
                    if not _coconut_match_kwargs:  #427 (line in Coconut source)
                        _coconut_match_check_0 = True  #427 (line in Coconut source)
                if _coconut_match_check_0:  #427 (line in Coconut source)
                    tp = _coconut_match_set_name_tp  #427 (line in Coconut source)
                    s = _coconut_match_set_name_s  #427 (line in Coconut source)

                    return _coconut_tail_call_of(readEither)(s, tp)  #427 (line in Coconut source)



            if _coconut_match_check_0 is False:  #412 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def parseParam:', _coconut_match_args, _coconut_match_kwargs)  #412 (line in Coconut source)
            return None  #412 (line in Coconut source)

    _coconut_recursive_func_0 = parseParam  #412 (line in Coconut source)



_no_parse: Either[str, T.Any] = Left("readEither: no parse")  #430 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #430 (line in Coconut source)
_INTEGER = _re.compile("-?[0-9]+", _re.ASCII)  #431 (line in Coconut source)
_NUMBER = _re.compile(r"-?[0-9]+(\.[0-9]+)?([eE][-+]?[0-9]+)?", _re.ASCII)  #432 (line in Coconut source)
_LISTS = (T.get_origin(T.Sequence[int]), list)  #433 (line in Coconut source)


if TYPE_CHECKING:  #436 (line in Coconut source)
    @_coconut_tco  #436 (line in Coconut source)
    def _parse_bool(s: str) -> Either[str, bool]:  #436 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #436 (line in Coconut source)
else:  #436 (line in Coconut source)
    @_coconut_tco  #436 (line in Coconut source)
    @_coconut_match_params('1 s', {"s": 'str', "return": 'Either[str, bool]'})  #437 (line in Coconut source)
    def _parse_bool(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #436 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #436 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #436 (line in Coconut source)

        if TYPE_CHECKING:  #436 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #436 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #436 (line in Coconut source)
        if not _coconut_match_check_1:  #438 (line in Coconut source)
            if _coconut_match_args_len == 1:  #438 (line in Coconut source)
                if _coconut_match_args[0] == "true":  #438 (line in Coconut source)
                    if not _coconut_match_kwargs:  #438 (line in Coconut source)
                        _coconut_match_check_1 = True  #438 (line in Coconut source)
            if _coconut_match_check_1:  #438 (line in Coconut source)

                return _coconut_tail_call_of(Right)(True)  #438 (line in Coconut source)

        if not _coconut_match_check_1:  #439 (line in Coconut source)
            if TYPE_CHECKING:  #439 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #439 (line in Coconut source)
            if _coconut_match_args_len == 1:  #439 (line in Coconut source)
                if _coconut_match_args[0] == "false":  #439 (line in Coconut source)
                    if not _coconut_match_kwargs:  #439 (line in Coconut source)
                        _coconut_match_check_1 = True  #439 (line in Coconut source)
            if _coconut_match_check_1:  #439 (line in Coconut source)

                return _coconut_tail_call_of(Right)(False)  #439 (line in Coconut source)

        if not _coconut_match_check_1:  #440 (line in Coconut source)
            if TYPE_CHECKING:  #440 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #440 (line in Coconut source)
            if _coconut_match_args_len == 1:  #440 (line in Coconut source)
                if not _coconut_match_kwargs:  #440 (line in Coconut source)
                    _coconut_match_check_1 = True  #440 (line in Coconut source)
            if _coconut_match_check_1:  #440 (line in Coconut source)

                return _coconut_tail_call_of(Left)("parseParam Bool: no parse")  #440 (line in Coconut source)



        if _coconut_match_check_1 is False:  #436 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _parse_bool:', _coconut_match_args, _coconut_match_kwargs)  #436 (line in Coconut source)




_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #443 (line in Coconut source)

@_coconut_tco  #443 (line in Coconut source)
def parseParamList(tp: TypeForm[_coconut_typevar_A_3], s: str) -> Either[str, T.List[_coconut_typevar_A_3]]:  #443 (line in Coconut source)
    """
    parseParamList :: Parsable a => Text -> Either Text [a]
    -- several of them, between commas
    """  #447 (line in Coconut source)
    found = [parseParam(tp, piece) for piece in s.split(",")]  #448 (line in Coconut source)
    problems = [x for x in found if (isinstance)(x, Left)]  #449 (line in Coconut source)
    if problems:  #450 (line in Coconut source)
        return _coconut_tail_call_of(Left)(problems[0].x)  #450 (line in Coconut source)
    return _coconut_tail_call_of(Right)([x.x for x in found if (isinstance)(x, Right)])  #450 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseParamList)  #443 (line in Coconut source)


if TYPE_CHECKING:  #453 (line in Coconut source)
    @_coconut_tco  #453 (line in Coconut source)
    def _given(tp: T.Any, found: Maybe[str], missing: _coconut.typing.Callable[[], T.Any], invalid: _coconut.typing.Callable[[str, str], T.Any]) -> T.Any:  #453 (line in Coconut source)
        """A parameter's value, or what to do if it isn't there or can't be parsed."""  #453 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #453 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_0(tp: T.Any, found: Maybe[str], missing: _coconut.typing.Callable[[], T.Any], invalid: _coconut.typing.Callable[[str, str], T.Any]) -> None:  #453 (line in Coconut source)
        if _coconut.isinstance(found, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing) or _coconut.isinstance(found, _coconut.unhandled_data_type(Just, 1)[0] or Just):  #453 (line in Coconut source)
            pass  #453 (line in Coconut source)
        else:  #453 (line in Coconut source)
            _coconut.match_must_be_total(found)  #453 (line in Coconut source)

else:  #453 (line in Coconut source)
    @_coconut_tco  #453 (line in Coconut source)
    @_coconut_match_params('2 tp, found, missing, invalid', {"tp": 'T.Any', "found": 'Maybe[str]', "missing": '_coconut.typing.Callable[[], T.Any]', "invalid": '_coconut.typing.Callable[[str, str], T.Any]', "return": 'T.Any'})  #454 (line in Coconut source)
    def _given(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #453 (line in Coconut source)
        """A parameter's value, or what to do if it isn't there or can't be parsed."""  #453 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #453 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #453 (line in Coconut source)

        if TYPE_CHECKING:  #453 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #453 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #453 (line in Coconut source)
        if not _coconut_match_check_2:  #456 (line in Coconut source)
            if TYPE_CHECKING:  #456 (line in Coconut source)
                _coconut_match_set_name_missing = _coconut_sentinel  #456 (line in Coconut source)
                missing = _coconut_sentinel  #456 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("missing" not in _coconut_match_kwargs):  #456 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[1]  #456 (line in Coconut source)
                _coconut_match_set_name_missing = _coconut_match_args[2]  #456 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_15, Nothing):  #456 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_match_fields(_coconut_match_temp_15, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #456 (line in Coconut source)
                    if _coconut_match_temp_16 is not None:  #456 (line in Coconut source)
                        if not _coconut_match_kwargs:  #456 (line in Coconut source)
                            _coconut_match_check_2 = True  #456 (line in Coconut source)
            if _coconut_match_check_2:  #456 (line in Coconut source)
                missing = _coconut_match_set_name_missing  #456 (line in Coconut source)

                return _coconut_tail_call_of(missing)()  #456 (line in Coconut source)

        if not _coconut_match_check_2:  #457 (line in Coconut source)
            if TYPE_CHECKING:  #457 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #457 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_sentinel  #457 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_sentinel  #457 (line in Coconut source)
                _coconut_match_set_name_invalid = _coconut_sentinel  #457 (line in Coconut source)
                tp = _coconut_sentinel  #457 (line in Coconut source)
                s = _coconut_sentinel  #457 (line in Coconut source)
                invalid = _coconut_sentinel  #457 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ("tp" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("invalid" in _coconut_match_kwargs)):  #457 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_args[0]  #457 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[1]  #457 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("invalid")  #457 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_17, Just):  #457 (line in Coconut source)
                    _coconut_match_temp_19 = _coconut_match_fields(_coconut_match_temp_17, Just, 'Just', 1)  # type: _coconut_matched_fields  #457 (line in Coconut source)
                    _coconut_match_set_name_invalid = _coconut_match_temp_18  #457 (line in Coconut source)
                    if _coconut_match_temp_19 is not None:  #457 (line in Coconut source)
                        _coconut_match_set_name_s = _coconut_match_temp_19[0]  #457 (line in Coconut source)
                        if not _coconut_match_kwargs:  #457 (line in Coconut source)
                            _coconut_match_check_2 = True  #457 (line in Coconut source)
            if _coconut_match_check_2:  #457 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #457 (line in Coconut source)
                s = _coconut_match_set_name_s  #457 (line in Coconut source)
                invalid = _coconut_match_set_name_invalid  #457 (line in Coconut source)

                return _coconut_tail_call_of(either)(_coconut_partial(invalid, s), ident, parseParam(tp, s))  #457 (line in Coconut source)



        if _coconut_match_check_2 is False:  #453 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _given:', _coconut_match_args, _coconut_match_kwargs)  #453 (line in Coconut source)




@_coconut_tco  #460 (line in Coconut source)
def _param(  #460 (line in Coconut source)
    params_of: _coconut.typing.Callable[[ActionEnv], _coconut.typing.Sequence[Param]],  #461 (line in Coconut source)
    missing: _coconut.typing.Callable[[str], Exception],  #462 (line in Coconut source)
    invalid: (_coconut.typing.Callable[[str, str, str], Exception]),  #463 (line in Coconut source)
    name: str,  #464 (line in Coconut source)
    tp: T.Any,  #465 (line in Coconut source)
    ) -> ActionM[T.Any]:  #466 (line in Coconut source)
    @_coconut_tco  #467 (line in Coconut source)
    def _coconut_lambda_1(env: ActionEnv):  #467 (line in Coconut source)
        return _coconut_tail_call_of(lookup)(name, params_of(env))  #467 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_1, None, lambda: {"ActionEnv": lambda: ActionEnv})  #467 (line in Coconut source)



    return _coconut_tail_call_of((bind))(asks(_coconut_lambda_1), (lambda found: liftIO(IO(lambda: (  #467 (line in Coconut source)
        _given(tp, found, lambda: _raise(missing(name)), lambda s, reason: _raise(invalid(name, s, reason))))))))  #468 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_param)  #460 (line in Coconut source)


@_coconut_tco  #472 (line in Coconut source)
def _param_maybe(params_of: _coconut.typing.Callable[[ActionEnv], _coconut.typing.Sequence[Param]], name: str, tp: T.Any) -> ActionM[Maybe[T.Any]]:  #472 (line in Coconut source)
    return _coconut_tail_call_of(asks)(lambda env: _parse_maybe(tp, name, params_of(env)))  #473 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_param_maybe)  #472 (line in Coconut source)


@_coconut_tco  #476 (line in Coconut source)
def _parse_maybe(tp: T.Any, name: str, found: _coconut.typing.Sequence[Param]) -> Maybe[T.Any]:  #476 (line in Coconut source)
    return _coconut_tail_call_of((bind))(lookup(name, found), (lambda s: either(const(nothing), Just, parseParam(tp, s))))  #477 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parse_maybe)  #476 (line in Coconut source)


if not TYPE_CHECKING:  #488 (line in Coconut source)
    def _coconut_match_default_0():  #488 (line in Coconut source)
        return str  #488 (line in Coconut source)
if TYPE_CHECKING:  #480 (line in Coconut source)
    _coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #480 (line in Coconut source)
    @_coconut.typing.overload  #480 (line in Coconut source)
    @_coconut_tco  #480 (line in Coconut source)
    def pathParam(name: str) -> ActionM[str]:  #480 (line in Coconut source)
        """
    pathParam :: Parsable a => Text -> ActionM a
    -- what a :name in the route matched. If it isn't one of its type, this is
    --  next_.
    """  #480 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #480 (line in Coconut source)
    @_coconut.typing.overload  #480 (line in Coconut source)
    @_coconut_tco  #480 (line in Coconut source)
    def pathParam(name: str, tp: TypeForm[_coconut_typevar_A_4]) -> ActionM[_coconut_typevar_A_4]:  #480 (line in Coconut source)
        """
    pathParam :: Parsable a => Text -> ActionM a
    -- what a :name in the route matched. If it isn't one of its type, this is
    --  next_.
    """  #480 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #480 (line in Coconut source)
    @_coconut_tco  #480 (line in Coconut source)
    def pathParam(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #480 (line in Coconut source)
        """
    pathParam :: Parsable a => Text -> ActionM a
    -- what a :name in the route matched. If it isn't one of its type, this is
    --  next_.
    """  #480 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #480 (line in Coconut source)
else:  #480 (line in Coconut source)
    @_coconut_tco  #480 (line in Coconut source)
    @_coconut_match_params('0 name, tp=...')  #485 (line in Coconut source)
    def pathParam(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #480 (line in Coconut source)
        """
    pathParam :: Parsable a => Text -> ActionM a
    -- what a :name in the route matched. If it isn't one of its type, this is
    --  next_.
    """  #480 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #480 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #480 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #480 (line in Coconut source)
        if not _coconut_match_check_3:  #488 (line in Coconut source)
            if TYPE_CHECKING:  #488 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_sentinel  #488 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_sentinel  #488 (line in Coconut source)
                name = _coconut_sentinel  #488 (line in Coconut source)
                tp = _coconut_sentinel  #488 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("name" in _coconut_match_kwargs)) and (not (_coconut_match_args_len > 1 and "tp" in _coconut_match_kwargs)):  #488 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("name")  #488 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("tp") if "tp" in _coconut_match_kwargs else _coconut_sentinel  #488 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_match_temp_20  #488 (line in Coconut source)
                if not TYPE_CHECKING and _coconut_match_temp_21 is _coconut_sentinel:  #488 (line in Coconut source)
                    _coconut_match_temp_21 = _coconut_match_default_0()  #488 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_21  #488 (line in Coconut source)
                if not _coconut_match_kwargs:  #488 (line in Coconut source)
                    _coconut_match_check_3 = True  #488 (line in Coconut source)
            if _coconut_match_check_3:  #488 (line in Coconut source)
                name = _coconut_match_set_name_name  #488 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #488 (line in Coconut source)

                return _coconut_tail_call_of(_param)(((lambda _coconut_obj: _coconut_obj.envPathParams) if TYPE_CHECKING else _coconut.operator.attrgetter("envPathParams")), PathParameterNotFound, lambda _name, _s, _reason: _Next(), name, tp)  #488 (line in Coconut source)



        if _coconut_match_check_3 is False:  #480 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def pathParam[A]:', _coconut_match_args, _coconut_match_kwargs)  #480 (line in Coconut source)




if not TYPE_CHECKING:  #498 (line in Coconut source)
    def _coconut_match_default_1():  #498 (line in Coconut source)
        return str  #498 (line in Coconut source)
if TYPE_CHECKING:  #491 (line in Coconut source)
    _coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #491 (line in Coconut source)
    @_coconut.typing.overload  #491 (line in Coconut source)
    @_coconut_tco  #491 (line in Coconut source)
    def queryParam(name: str) -> ActionM[str]:  #491 (line in Coconut source)
        """
    queryParam :: Parsable a => Text -> ActionM a
    -- what's after the question mark in the URL
    """  #491 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #491 (line in Coconut source)
    @_coconut.typing.overload  #491 (line in Coconut source)
    @_coconut_tco  #491 (line in Coconut source)
    def queryParam(name: str, tp: TypeForm[_coconut_typevar_A_5]) -> ActionM[_coconut_typevar_A_5]:  #491 (line in Coconut source)
        """
    queryParam :: Parsable a => Text -> ActionM a
    -- what's after the question mark in the URL
    """  #491 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #491 (line in Coconut source)
    @_coconut_tco  #491 (line in Coconut source)
    def queryParam(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #491 (line in Coconut source)
        """
    queryParam :: Parsable a => Text -> ActionM a
    -- what's after the question mark in the URL
    """  #491 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #491 (line in Coconut source)
else:  #491 (line in Coconut source)
    @_coconut_tco  #491 (line in Coconut source)
    @_coconut_match_params('0 name, tp=...')  #495 (line in Coconut source)
    def queryParam(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #491 (line in Coconut source)
        """
    queryParam :: Parsable a => Text -> ActionM a
    -- what's after the question mark in the URL
    """  #491 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #491 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #491 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #491 (line in Coconut source)
        if not _coconut_match_check_4:  #498 (line in Coconut source)
            if TYPE_CHECKING:  #498 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_sentinel  #498 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_sentinel  #498 (line in Coconut source)
                name = _coconut_sentinel  #498 (line in Coconut source)
                tp = _coconut_sentinel  #498 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("name" in _coconut_match_kwargs)) and (not (_coconut_match_args_len > 1 and "tp" in _coconut_match_kwargs)):  #498 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("name")  #498 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("tp") if "tp" in _coconut_match_kwargs else _coconut_sentinel  #498 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_match_temp_22  #498 (line in Coconut source)
                if not TYPE_CHECKING and _coconut_match_temp_23 is _coconut_sentinel:  #498 (line in Coconut source)
                    _coconut_match_temp_23 = _coconut_match_default_1()  #498 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_23  #498 (line in Coconut source)
                if not _coconut_match_kwargs:  #498 (line in Coconut source)
                    _coconut_match_check_4 = True  #498 (line in Coconut source)
            if _coconut_match_check_4:  #498 (line in Coconut source)
                name = _coconut_match_set_name_name  #498 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #498 (line in Coconut source)

                return _coconut_tail_call_of(_param)(((lambda _coconut_obj: _coconut_obj.envQueryParams) if TYPE_CHECKING else _coconut.operator.attrgetter("envQueryParams")), QueryParameterNotFound, FailedToParseParameter, name, tp)  #498 (line in Coconut source)



        if _coconut_match_check_4 is False:  #491 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def queryParam[A]:', _coconut_match_args, _coconut_match_kwargs)  #491 (line in Coconut source)




if not TYPE_CHECKING:  #508 (line in Coconut source)
    def _coconut_match_default_2():  #508 (line in Coconut source)
        return str  #508 (line in Coconut source)
if TYPE_CHECKING:  #501 (line in Coconut source)
    _coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #501 (line in Coconut source)
    @_coconut.typing.overload  #501 (line in Coconut source)
    @_coconut_tco  #501 (line in Coconut source)
    def formParam(name: str) -> ActionM[str]:  #501 (line in Coconut source)
        """
    formParam :: Parsable a => Text -> ActionM a
    -- a field of the form in the request's body
    """  #501 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #501 (line in Coconut source)
    @_coconut.typing.overload  #501 (line in Coconut source)
    @_coconut_tco  #501 (line in Coconut source)
    def formParam(name: str, tp: TypeForm[_coconut_typevar_A_6]) -> ActionM[_coconut_typevar_A_6]:  #501 (line in Coconut source)
        """
    formParam :: Parsable a => Text -> ActionM a
    -- a field of the form in the request's body
    """  #501 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #501 (line in Coconut source)
    @_coconut_tco  #501 (line in Coconut source)
    def formParam(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #501 (line in Coconut source)
        """
    formParam :: Parsable a => Text -> ActionM a
    -- a field of the form in the request's body
    """  #501 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #501 (line in Coconut source)
else:  #501 (line in Coconut source)
    @_coconut_tco  #501 (line in Coconut source)
    @_coconut_match_params('0 name, tp=...')  #505 (line in Coconut source)
    def formParam(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #501 (line in Coconut source)
        """
    formParam :: Parsable a => Text -> ActionM a
    -- a field of the form in the request's body
    """  #501 (line in Coconut source)

        _coconut_match_check_5 = False  # type: _coconut.bool  #501 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #501 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #501 (line in Coconut source)
        if not _coconut_match_check_5:  #508 (line in Coconut source)
            if TYPE_CHECKING:  #508 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_sentinel  #508 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_sentinel  #508 (line in Coconut source)
                name = _coconut_sentinel  #508 (line in Coconut source)
                tp = _coconut_sentinel  #508 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("name" in _coconut_match_kwargs)) and (not (_coconut_match_args_len > 1 and "tp" in _coconut_match_kwargs)):  #508 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("name")  #508 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("tp") if "tp" in _coconut_match_kwargs else _coconut_sentinel  #508 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_match_temp_24  #508 (line in Coconut source)
                if not TYPE_CHECKING and _coconut_match_temp_25 is _coconut_sentinel:  #508 (line in Coconut source)
                    _coconut_match_temp_25 = _coconut_match_default_2()  #508 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_25  #508 (line in Coconut source)
                if not _coconut_match_kwargs:  #508 (line in Coconut source)
                    _coconut_match_check_5 = True  #508 (line in Coconut source)
            if _coconut_match_check_5:  #508 (line in Coconut source)
                name = _coconut_match_set_name_name  #508 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #508 (line in Coconut source)

                return _coconut_tail_call_of((bind))(formParams,  #508 (line in Coconut source)
                    (lambda found: _param(const(found), FormFieldNotFound, FailedToParseParameter, name, tp)))  #509 (line in Coconut source)



        if _coconut_match_check_5 is False:  #501 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def formParam[A]:', _coconut_match_args, _coconut_match_kwargs)  #501 (line in Coconut source)




if not TYPE_CHECKING:  #520 (line in Coconut source)
    def _coconut_match_default_3():  #520 (line in Coconut source)
        return str  #520 (line in Coconut source)
if TYPE_CHECKING:  #513 (line in Coconut source)
    _coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #513 (line in Coconut source)
    @_coconut.typing.overload  #513 (line in Coconut source)
    @_coconut_tco  #513 (line in Coconut source)
    def pathParamMaybe(name: str) -> ActionM[Maybe[str]]:  #513 (line in Coconut source)
        """
    pathParamMaybe :: Parsable a => Text -> ActionM (Maybe a)
    -- Nothing if it isn't there, or isn't one of its type
    """  #513 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #513 (line in Coconut source)
    @_coconut.typing.overload  #513 (line in Coconut source)
    @_coconut_tco  #513 (line in Coconut source)
    def pathParamMaybe(name: str, tp: TypeForm[_coconut_typevar_A_7]) -> ActionM[Maybe[_coconut_typevar_A_7]]:  #513 (line in Coconut source)
        """
    pathParamMaybe :: Parsable a => Text -> ActionM (Maybe a)
    -- Nothing if it isn't there, or isn't one of its type
    """  #513 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #513 (line in Coconut source)
    @_coconut_tco  #513 (line in Coconut source)
    def pathParamMaybe(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #513 (line in Coconut source)
        """
    pathParamMaybe :: Parsable a => Text -> ActionM (Maybe a)
    -- Nothing if it isn't there, or isn't one of its type
    """  #513 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #513 (line in Coconut source)
else:  #513 (line in Coconut source)
    @_coconut_tco  #513 (line in Coconut source)
    @_coconut_match_params('0 name, tp=...')  #517 (line in Coconut source)
    def pathParamMaybe(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #513 (line in Coconut source)
        """
    pathParamMaybe :: Parsable a => Text -> ActionM (Maybe a)
    -- Nothing if it isn't there, or isn't one of its type
    """  #513 (line in Coconut source)

        _coconut_match_check_6 = False  # type: _coconut.bool  #513 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #513 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #513 (line in Coconut source)
        if not _coconut_match_check_6:  #520 (line in Coconut source)
            if TYPE_CHECKING:  #520 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_sentinel  #520 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_sentinel  #520 (line in Coconut source)
                name = _coconut_sentinel  #520 (line in Coconut source)
                tp = _coconut_sentinel  #520 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("name" in _coconut_match_kwargs)) and (not (_coconut_match_args_len > 1 and "tp" in _coconut_match_kwargs)):  #520 (line in Coconut source)
                _coconut_match_temp_26 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("name")  #520 (line in Coconut source)
                _coconut_match_temp_27 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("tp") if "tp" in _coconut_match_kwargs else _coconut_sentinel  #520 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_match_temp_26  #520 (line in Coconut source)
                if not TYPE_CHECKING and _coconut_match_temp_27 is _coconut_sentinel:  #520 (line in Coconut source)
                    _coconut_match_temp_27 = _coconut_match_default_3()  #520 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_27  #520 (line in Coconut source)
                if not _coconut_match_kwargs:  #520 (line in Coconut source)
                    _coconut_match_check_6 = True  #520 (line in Coconut source)
            if _coconut_match_check_6:  #520 (line in Coconut source)
                name = _coconut_match_set_name_name  #520 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #520 (line in Coconut source)

                return _coconut_tail_call_of(_param_maybe)(((lambda _coconut_obj: _coconut_obj.envPathParams) if TYPE_CHECKING else _coconut.operator.attrgetter("envPathParams")), name, tp)  #520 (line in Coconut source)



        if _coconut_match_check_6 is False:  #513 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def pathParamMaybe[A]:', _coconut_match_args, _coconut_match_kwargs)  #513 (line in Coconut source)




if not TYPE_CHECKING:  #529 (line in Coconut source)
    def _coconut_match_default_4():  #529 (line in Coconut source)
        return str  #529 (line in Coconut source)
if TYPE_CHECKING:  #523 (line in Coconut source)
    _coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #523 (line in Coconut source)
    @_coconut.typing.overload  #523 (line in Coconut source)
    @_coconut_tco  #523 (line in Coconut source)
    def queryParamMaybe(name: str) -> ActionM[Maybe[str]]:  #523 (line in Coconut source)
        """
    queryParamMaybe :: Parsable a => Text -> ActionM (Maybe a)
    """  #523 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #523 (line in Coconut source)
    @_coconut.typing.overload  #523 (line in Coconut source)
    @_coconut_tco  #523 (line in Coconut source)
    def queryParamMaybe(name: str, tp: TypeForm[_coconut_typevar_A_8]) -> ActionM[Maybe[_coconut_typevar_A_8]]:  #523 (line in Coconut source)
        """
    queryParamMaybe :: Parsable a => Text -> ActionM (Maybe a)
    """  #523 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #523 (line in Coconut source)
    @_coconut_tco  #523 (line in Coconut source)
    def queryParamMaybe(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #523 (line in Coconut source)
        """
    queryParamMaybe :: Parsable a => Text -> ActionM (Maybe a)
    """  #523 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #523 (line in Coconut source)
else:  #523 (line in Coconut source)
    @_coconut_tco  #523 (line in Coconut source)
    @_coconut_match_params('0 name, tp=...')  #526 (line in Coconut source)
    def queryParamMaybe(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #523 (line in Coconut source)
        """
    queryParamMaybe :: Parsable a => Text -> ActionM (Maybe a)
    """  #523 (line in Coconut source)

        _coconut_match_check_7 = False  # type: _coconut.bool  #523 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #523 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #523 (line in Coconut source)
        if not _coconut_match_check_7:  #529 (line in Coconut source)
            if TYPE_CHECKING:  #529 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_sentinel  #529 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_sentinel  #529 (line in Coconut source)
                name = _coconut_sentinel  #529 (line in Coconut source)
                tp = _coconut_sentinel  #529 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("name" in _coconut_match_kwargs)) and (not (_coconut_match_args_len > 1 and "tp" in _coconut_match_kwargs)):  #529 (line in Coconut source)
                _coconut_match_temp_28 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("name")  #529 (line in Coconut source)
                _coconut_match_temp_29 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("tp") if "tp" in _coconut_match_kwargs else _coconut_sentinel  #529 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_match_temp_28  #529 (line in Coconut source)
                if not TYPE_CHECKING and _coconut_match_temp_29 is _coconut_sentinel:  #529 (line in Coconut source)
                    _coconut_match_temp_29 = _coconut_match_default_4()  #529 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_29  #529 (line in Coconut source)
                if not _coconut_match_kwargs:  #529 (line in Coconut source)
                    _coconut_match_check_7 = True  #529 (line in Coconut source)
            if _coconut_match_check_7:  #529 (line in Coconut source)
                name = _coconut_match_set_name_name  #529 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #529 (line in Coconut source)

                return _coconut_tail_call_of(_param_maybe)(((lambda _coconut_obj: _coconut_obj.envQueryParams) if TYPE_CHECKING else _coconut.operator.attrgetter("envQueryParams")), name, tp)  #529 (line in Coconut source)



        if _coconut_match_check_7 is False:  #523 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def queryParamMaybe[A]:', _coconut_match_args, _coconut_match_kwargs)  #523 (line in Coconut source)




if not TYPE_CHECKING:  #538 (line in Coconut source)
    def _coconut_match_default_5():  #538 (line in Coconut source)
        return str  #538 (line in Coconut source)
if TYPE_CHECKING:  #532 (line in Coconut source)
    _coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #532 (line in Coconut source)
    @_coconut.typing.overload  #532 (line in Coconut source)
    @_coconut_tco  #532 (line in Coconut source)
    def formParamMaybe(name: str) -> ActionM[Maybe[str]]:  #532 (line in Coconut source)
        """
    formParamMaybe :: Parsable a => Text -> ActionM (Maybe a)
    """  #532 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #532 (line in Coconut source)
    @_coconut.typing.overload  #532 (line in Coconut source)
    @_coconut_tco  #532 (line in Coconut source)
    def formParamMaybe(name: str, tp: TypeForm[_coconut_typevar_A_9]) -> ActionM[Maybe[_coconut_typevar_A_9]]:  #532 (line in Coconut source)
        """
    formParamMaybe :: Parsable a => Text -> ActionM (Maybe a)
    """  #532 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #532 (line in Coconut source)
    @_coconut_tco  #532 (line in Coconut source)
    def formParamMaybe(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #532 (line in Coconut source)
        """
    formParamMaybe :: Parsable a => Text -> ActionM (Maybe a)
    """  #532 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #532 (line in Coconut source)
else:  #532 (line in Coconut source)
    @_coconut_tco  #532 (line in Coconut source)
    @_coconut_match_params('0 name, tp=...')  #535 (line in Coconut source)
    def formParamMaybe(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #532 (line in Coconut source)
        """
    formParamMaybe :: Parsable a => Text -> ActionM (Maybe a)
    """  #532 (line in Coconut source)

        _coconut_match_check_8 = False  # type: _coconut.bool  #532 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #532 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #532 (line in Coconut source)
        if not _coconut_match_check_8:  #538 (line in Coconut source)
            if TYPE_CHECKING:  #538 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_sentinel  #538 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_sentinel  #538 (line in Coconut source)
                name = _coconut_sentinel  #538 (line in Coconut source)
                tp = _coconut_sentinel  #538 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("name" in _coconut_match_kwargs)) and (not (_coconut_match_args_len > 1 and "tp" in _coconut_match_kwargs)):  #538 (line in Coconut source)
                _coconut_match_temp_30 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("name")  #538 (line in Coconut source)
                _coconut_match_temp_31 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("tp") if "tp" in _coconut_match_kwargs else _coconut_sentinel  #538 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_match_temp_30  #538 (line in Coconut source)
                if not TYPE_CHECKING and _coconut_match_temp_31 is _coconut_sentinel:  #538 (line in Coconut source)
                    _coconut_match_temp_31 = _coconut_match_default_5()  #538 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_31  #538 (line in Coconut source)
                if not _coconut_match_kwargs:  #538 (line in Coconut source)
                    _coconut_match_check_8 = True  #538 (line in Coconut source)
            if _coconut_match_check_8:  #538 (line in Coconut source)
                name = _coconut_match_set_name_name  #538 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #538 (line in Coconut source)

                return _coconut_tail_call_of((fmap))(_coconut_partial(_parse_maybe, tp, name), formParams)  #538 (line in Coconut source)



        if _coconut_match_check_8 is False:  #532 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def formParamMaybe[A]:', _coconut_match_args, _coconut_match_kwargs)  #532 (line in Coconut source)




captureParam = pathParam  #541 (line in Coconut source)
captureParamMaybe = pathParamMaybe  #542 (line in Coconut source)

#: pathParams :: ActionM [Param]
pathParams: ActionM[_coconut.typing.Sequence[Param]] = asks(((lambda _coconut_obj: _coconut_obj.envPathParams) if TYPE_CHECKING else _coconut.operator.attrgetter("envPathParams")))  #545 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #545 (line in Coconut source)
captureParams = pathParams  #546 (line in Coconut source)

#: queryParams :: ActionM [Param]
queryParams: ActionM[_coconut.typing.Sequence[Param]] = asks(((lambda _coconut_obj: _coconut_obj.envQueryParams) if TYPE_CHECKING else _coconut.operator.attrgetter("envQueryParams")))  #549 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #549 (line in Coconut source)


def _decode_param(param: (_coconut.typing.Tuple[bytes, bytes])) -> Param:  #552 (line in Coconut source)
    return (_decode(param[0]), _decode(param[1]))  #552 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_decode_param)  #552 (line in Coconut source)


_coconut_typevar_C_0 = _coconut.typing.TypeVar("_coconut_typevar_C_0", infer_variance=True)  #555 (line in Coconut source)

def _decode_file(found: (_coconut.typing.Tuple[bytes, FileInfo[_coconut_typevar_C_0]])) -> (_coconut.typing.Tuple[str, FileInfo[_coconut_typevar_C_0]]):  #555 (line in Coconut source)
    return (_decode(found[0]), found[1])  #555 (line in Coconut source)


#: ActionM's files, by the names of their fields
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_decode_file)  #555 (line in Coconut source)


_coconut_typevar_C_1 = _coconut.typing.TypeVar("_coconut_typevar_C_1", infer_variance=True)  #559 (line in Coconut source)
if TYPE_CHECKING:  #559 (line in Coconut source)
    _Files = _coconut.TypeAliasType("_Files", '_coconut.typing.Sequence[(_coconut.typing.Tuple[str, FileInfo[_coconut_typevar_C_1]])]', type_params=(_coconut_typevar_C_1,))  # type: _coconut.typing.TypeAlias  #559 (line in Coconut source)
else:  #559 (line in Coconut source)
    _Files = _coconut_type_alias('_Files', '_coconut.typing.Sequence[(_coconut.typing.Tuple[str, FileInfo[_coconut_typevar_C_1]])]', _coconut.globals(), None, None, (_coconut_typevar_C_1,))  #559 (line in Coconut source)



def _parse_form(options: ParseRequestBodyOptions, back_end: T.Any, found: _Body) -> (_coconut.typing.Tuple[_coconut.typing.Sequence[Param], _Files[T.Any]]):  #562 (line in Coconut source)
    try:  #563 (line in Coconut source)
        fields, sent = unIO(parseRequestBodyEx(options, back_end, found.again()))  #564 (line in Coconut source)
        return ([_decode_param(field) for field in fields], [_decode_file(one) for one in sent])  #565 (line in Coconut source)
    except RequestParseException as err:  #566 (line in Coconut source)
        raise WaiRequestParseException(err) from err  #567 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parse_form)  #562 (line in Coconut source)


_form: ActionM[(_coconut.typing.Tuple[_coconut.typing.Sequence[Param], _Files[bytes]])] = _with_body(_coconut_partial(_parse_form, defaultParseRequestBodyOptions, lbsBackEnd))  #570 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #570 (line in Coconut source)

#: formParams :: ActionM [Param]
formParams: ActionM[_coconut.typing.Sequence[Param]] = (fmap)(_coconut.operator.itemgetter((0)), _form)  #573 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #573 (line in Coconut source)


_coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", infer_variance=True)  #576 (line in Coconut source)

@_coconut_tco  #576 (line in Coconut source)
def formData(tp: TypeForm[_coconut_typevar_A_10]) -> ActionM[_coconut_typevar_A_10]:  #576 (line in Coconut source)
    """
    formData :: FromForm a => ActionM a
    -- the form that was sent, as a data type, or whatever else
    --  Web.FormUrlEncoded can make of one
    """  #581 (line in Coconut source)
    return _coconut_tail_call_of((bind))(formParams, (lambda params: liftIO(IO(lambda: (  #582 (line in Coconut source)
        either(lambda reason: _raise(MalformedForm(reason)), ident, fromForm(tp, Form.fromList(params))))))))  #583 (line in Coconut source)


#: files :: ActionM [File ByteString]
#: -- what was sent in the form's file fields: [(name, FileInfo), ...]
if not TYPE_CHECKING: _coconut_lazy_annotate_def(formData)  #576 (line in Coconut source)


files: ActionM[_Files[bytes]] = (fmap)(_coconut.operator.itemgetter((1)), _form)  #589 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #589 (line in Coconut source)


@_coconut_tco  #592 (line in Coconut source)
def filesOpts(options: ParseRequestBodyOptions, use: _coconut.typing.Callable[[_coconut.typing.Sequence[Param], _Files[str]], ActionM[T.Any]]) -> ActionM[T.Any]:  #592 (line in Coconut source)
    """
    filesOpts :: ParseRequestBodyOptions -> ([Param] -> [File FilePath] -> ActionM a) -> ActionM a
    -- with the files saved as temporary ones, which are deleted afterward
    """  #596 (line in Coconut source)
    def _coconut_lambda_builder_0(_coconut_lambda_locals_0, _coconut_lambda_refs_0):  #597 (line in Coconut source)
        if TYPE_CHECKING:  #597 (line in Coconut source)
            state = _coconut.typing.cast(_coconut.typing.Any, None)  #597 (line in Coconut source)
        else:  #597 (line in Coconut source)
            try: state = _coconut_lambda_locals_0['state'] if 'state' in _coconut_lambda_locals_0 else _coconut_lambda_refs_0()[0]()  #597 (line in Coconut source)
            except _coconut.NameError: pass  #597 (line in Coconut source)
        @_coconut_tco  #597 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #597 (line in Coconut source)
        def _coconut_lambda_2(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #597 (line in Coconut source)
            _coconut_match_check_9 = False  #597 (line in Coconut source)
            if TYPE_CHECKING:  #597 (line in Coconut source)
                _coconut_match_set_name_fields = _coconut_sentinel  #597 (line in Coconut source)
                _coconut_match_set_name_sent = _coconut_sentinel  #597 (line in Coconut source)
                fields = _coconut_sentinel  #597 (line in Coconut source)
                sent = _coconut_sentinel  #597 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #598 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #597 (line in Coconut source)
            if _coconut_match_args_len == 1:  #597 (line in Coconut source)
                _coconut_match_temp_32 = _coconut_match_args[0]  #597 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_32, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_32, _coconut.list) or _coconut.isinstance(_coconut_match_temp_32, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_32) == 2):  #597 (line in Coconut source)
                    _coconut_match_set_name_fields = _coconut_match_temp_32[0]  #597 (line in Coconut source)
                    _coconut_match_set_name_sent = _coconut_match_temp_32[1]  #597 (line in Coconut source)
                    if not _coconut_match_kwargs:  #597 (line in Coconut source)
                        _coconut_match_check_9 = True  #597 (line in Coconut source)
            if _coconut_match_check_9:  #597 (line in Coconut source)
                fields = _coconut_match_set_name_fields  #597 (line in Coconut source)
                sent = _coconut_match_set_name_sent  #597 (line in Coconut source)
            if _coconut_match_check_9 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_32, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_32, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_32, _coconut.str_like_types)):  #597 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'_with_body(_parse_form$(options, tempFileBackEnd$(state))) `bind` (def ((fields, sent)) => use(fields, sent))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #597 (line in Coconut source)
            if _coconut_match_check_9 is False:  #597 (line in Coconut source)
                raise _coconut_FunctionMatchError('_with_body(_parse_form$(options, tempFileBackEnd$(state))) `bind` (def ((fields, sent)) => use(fields, sent))', _coconut_match_args, _coconut_match_kwargs)  #597 (line in Coconut source)
            return _coconut_tail_call_of(use)(fields, sent)  #598 (line in Coconut source)

        return _coconut_lambda_2  #597 (line in Coconut source)
    return _coconut_tail_call_of(runResourceT)(withInternalState(lambda state:  #597 (line in Coconut source)
        ((bind)(_with_body(_coconut_partial(_parse_form, options, _coconut_partial(tempFileBackEnd, state))), (_coconut_lambda_builder_0(_coconut.locals(), TYPE_CHECKING or (lambda: (lambda: state, ))))))))  #598 (line in Coconut source)


# The response:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(filesOpts)  #592 (line in Coconut source)


@_coconut_tco  #605 (line in Coconut source)
def _modify_response(func: _coconut.typing.Callable[[_ScottyResponse], _ScottyResponse]) -> ActionM[Unit]:  #605 (line in Coconut source)
    def _coconut_lambda_3(env: ActionEnv):  #606 (line in Coconut source)
        return env.envResponse  #606 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_3, None, lambda: {"ActionEnv": lambda: ActionEnv})  #606 (line in Coconut source)



    return _coconut_tail_call_of((bind))(asks(_coconut_lambda_3), (lambda ref: liftIO(modifyIORef(ref, func))))  #606 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_modify_response)  #605 (line in Coconut source)


@_coconut_tco  #609 (line in Coconut source)
def _set_content(content: Content) -> ActionM[Unit]:  #609 (line in Coconut source)
    return _coconut_tail_call_of(_modify_response)(lambda res: res._replace(srContent=content))  #609 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_set_content)  #609 (line in Coconut source)


@_coconut_tco  #612 (line in Coconut source)
def status(code: Status) -> ActionM[Unit]:  #612 (line in Coconut source)
    """
    status :: Status -> ActionM ()
    -- it's status200 until then
    """  #616 (line in Coconut source)
    return _coconut_tail_call_of(_modify_response)(lambda res: res._replace(srStatus=code))  #617 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(status)  #612 (line in Coconut source)


@_coconut_tco  #620 (line in Coconut source)
def _change_headers(func: _coconut.typing.Callable[[ResponseHeaders], ResponseHeaders]) -> ActionM[Unit]:  #620 (line in Coconut source)
    return _coconut_tail_call_of(_modify_response)(lambda res: res._replace(srHeaders=func(res.srHeaders)))  #621 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_change_headers)  #620 (line in Coconut source)


@_coconut_tco  #624 (line in Coconut source)
def addHeader(name: str, value: str) -> ActionM[Unit]:  #624 (line in Coconut source)
    """
    addHeader :: Text -> Text -> ActionM ()
    -- as well as any others with the name
    """  #628 (line in Coconut source)
    return _coconut_tail_call_of(_change_headers)(lambda headers: [(_header_name(name), _to_bytes(value)), *headers])  #629 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(addHeader)  #624 (line in Coconut source)


@_coconut_tco  #632 (line in Coconut source)
def setHeader(name: str, value: str) -> ActionM[Unit]:  #632 (line in Coconut source)
    """
    setHeader :: Text -> Text -> ActionM ()
    -- in place of any others with the name
    """  #636 (line in Coconut source)
    return _coconut_tail_call_of(_change_headers)(lambda headers: [  #637 (line in Coconut source)
        (_header_name(name), _to_bytes(value)), *(header for header in headers if header[0] != _header_name(name))])  #638 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setHeader)  #632 (line in Coconut source)


@_coconut_tco  #642 (line in Coconut source)
def _with_type(content_type: bytes, contents: bytes) -> ActionM[Unit]:  #642 (line in Coconut source)
    """Set the body, and its type unless there's one already."""  #643 (line in Coconut source)
    return _coconut_tail_call_of(_modify_response)(lambda res: res._replace(  #644 (line in Coconut source)
        srContent=ContentBuilder(byteString(contents)),  #645 (line in Coconut source)
        srHeaders=(  #646 (line in Coconut source)
            res.srHeaders if any((name == hContentType for name, _value in res.srHeaders))  #647 (line in Coconut source)
            else [(hContentType, content_type), *res.srHeaders])))  #648 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_type)  #642 (line in Coconut source)


@_coconut_tco  #653 (line in Coconut source)
def text(contents: str) -> ActionM[Unit]:  #653 (line in Coconut source)
    """
    text :: Text -> ActionM ()
    """  #656 (line in Coconut source)
    return _coconut_tail_call_of(_with_type)(b"text/plain; charset=utf-8", contents.encode())  #657 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(text)  #653 (line in Coconut source)


@_coconut_tco  #660 (line in Coconut source)
def html(contents: str) -> ActionM[Unit]:  #660 (line in Coconut source)
    """
    html :: Text -> ActionM ()
    -- for making it, see Lucid: html(renderText(page))
    """  #664 (line in Coconut source)
    return _coconut_tail_call_of(_with_type)(b"text/html; charset=utf-8", contents.encode())  #665 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(html)  #660 (line in Coconut source)


@_coconut_tco  #668 (line in Coconut source)
def json(x: T.Any) -> ActionM[Unit]:  #668 (line in Coconut source)
    """
    json :: ToJSON a => a -> ActionM ()
    """  #671 (line in Coconut source)
    return _coconut_tail_call_of(_with_type)(b"application/json; charset=utf-8", encode(x))  #672 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(json)  #668 (line in Coconut source)


@_coconut_tco  #675 (line in Coconut source)
def file(path: str) -> ActionM[Unit]:  #675 (line in Coconut source)
    """
    file :: FilePath -> ActionM ()
    -- (this doesn't set its type)
    """  #679 (line in Coconut source)
    return _coconut_tail_call_of(_set_content)(ContentFile(path))  #680 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(file)  #675 (line in Coconut source)


@_coconut_tco  #683 (line in Coconut source)
def stream(contents: StreamingBody) -> ActionM[Unit]:  #683 (line in Coconut source)
    """
    stream :: StreamingBody -> ActionM ()
    """  #686 (line in Coconut source)
    return _coconut_tail_call_of(_set_content)(ContentStream(contents))  #687 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(stream)  #683 (line in Coconut source)


@_coconut_tco  #690 (line in Coconut source)
def raw(contents: bytes) -> ActionM[Unit]:  #690 (line in Coconut source)
    """
    raw :: ByteString -> ActionM ()
    """  #693 (line in Coconut source)
    return _coconut_tail_call_of(_set_content)(ContentBuilder(byteString(contents)))  #694 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(raw)  #690 (line in Coconut source)


@_coconut_tco  #697 (line in Coconut source)
def nested(app: Application) -> ActionM[Unit]:  #697 (line in Coconut source)
    """
    nested :: Application -> ActionM ()
    -- whatever another application would answer
    """  #701 (line in Coconut source)
    return _coconut_tail_call_of((bind))((bind)(request, (lambda req: liftIO((bind)(newIORef(nothing), (lambda ref: ((bind)(  #702 (line in Coconut source)
        app(req, lambda res: fmap(const(ResponseReceived()), modifyIORef(ref, const(res)))), (lambda _: readIORef(ref))))))))),  #703 (line in Coconut source)
        (_coconut_base_compose(ContentResponse, (_set_content, 0, False))))  #704 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(nested)  #697 (line in Coconut source)


def _coconut_lambda_4(env: ActionEnv):  #707 (line in Coconut source)
    return env.envResponse  #707 (line in Coconut source)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_4)  #707 (line in Coconut source)



_get_response: ActionM[_ScottyResponse] = (bind)(asks(_coconut_lambda_4), (lambda ref: liftIO(readIORef(ref))))  #710 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #707 (line in Coconut source)

#: getResponseStatus :: ActionM Status
getResponseStatus: ActionM[Status] = (fmap)(((lambda _coconut_obj: _coconut_obj.srStatus) if TYPE_CHECKING else _coconut.operator.attrgetter("srStatus")), _get_response)  #712 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #712 (line in Coconut source)
#: getResponseHeaders :: ActionM ResponseHeaders
getResponseHeaders: ActionM[ResponseHeaders] = (fmap)(((lambda _coconut_obj: _coconut_obj.srHeaders) if TYPE_CHECKING else _coconut.operator.attrgetter("srHeaders")), _get_response)  #714 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #714 (line in Coconut source)
#: getResponseContent :: ActionM Content
getResponseContent: ActionM[Content] = (fmap)(((lambda _coconut_obj: _coconut_obj.srContent) if TYPE_CHECKING else _coconut.operator.attrgetter("srContent")), _get_response)  #716 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #716 (line in Coconut source)


@_coconut_tco  #719 (line in Coconut source)
def _make_response(res: _ScottyResponse) -> Response:  #719 (line in Coconut source)
    _coconut_case_match_to_1 = res.srContent  #720 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #721 (line in Coconut source)
    if TYPE_CHECKING:  #721 (line in Coconut source)
        _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #721 (line in Coconut source)
        _coconut_match_set_name_builder = _coconut_sentinel  #721 (line in Coconut source)
        builder = _coconut_sentinel  #721 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_1, ContentBuilder):  #721 (line in Coconut source)
        _coconut_match_temp_33 = _coconut_case_match_to_1 if _coconut_type(_coconut_case_match_to_1) is ContentBuilder and _coconut.len(_coconut_case_match_to_1) == 1 else _coconut_match_data_fields(_coconut_case_match_to_1, ContentBuilder, 'ContentBuilder', 1)  #721 (line in Coconut source)
        if _coconut_match_temp_33 is not None:  #721 (line in Coconut source)
            _coconut_match_set_name_builder = _coconut_match_temp_33[0]  #721 (line in Coconut source)
            _coconut_case_match_check_1 = True  #721 (line in Coconut source)
    if _coconut_case_match_check_1:  #721 (line in Coconut source)
        builder = _coconut_match_set_name_builder  #721 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #721 (line in Coconut source)
        return _coconut_tail_call_of(responseBuilder)(res.srStatus, res.srHeaders, builder)  #721 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #722 (line in Coconut source)
        if TYPE_CHECKING:  #722 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #722 (line in Coconut source)
            _coconut_match_set_name_path = _coconut_sentinel  #722 (line in Coconut source)
            path = _coconut_sentinel  #722 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, ContentFile):  #722 (line in Coconut source)
            _coconut_match_temp_34 = _coconut_case_match_to_1 if _coconut_type(_coconut_case_match_to_1) is ContentFile and _coconut.len(_coconut_case_match_to_1) == 1 else _coconut_match_data_fields(_coconut_case_match_to_1, ContentFile, 'ContentFile', 1)  #722 (line in Coconut source)
            if _coconut_match_temp_34 is not None:  #722 (line in Coconut source)
                _coconut_match_set_name_path = _coconut_match_temp_34[0]  #722 (line in Coconut source)
                _coconut_case_match_check_1 = True  #722 (line in Coconut source)
        if _coconut_case_match_check_1:  #722 (line in Coconut source)
            path = _coconut_match_set_name_path  #722 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #722 (line in Coconut source)
            return _coconut_tail_call_of(responseFile)(res.srStatus, res.srHeaders, path)  #722 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #723 (line in Coconut source)
        if TYPE_CHECKING:  #723 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #723 (line in Coconut source)
            _coconut_match_set_name_contents = _coconut_sentinel  #723 (line in Coconut source)
            contents = _coconut_sentinel  #723 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, ContentStream):  #723 (line in Coconut source)
            _coconut_match_temp_35 = _coconut_case_match_to_1 if _coconut_type(_coconut_case_match_to_1) is ContentStream and _coconut.len(_coconut_case_match_to_1) == 1 else _coconut_match_data_fields(_coconut_case_match_to_1, ContentStream, 'ContentStream', 1)  #723 (line in Coconut source)
            if _coconut_match_temp_35 is not None:  #723 (line in Coconut source)
                _coconut_match_set_name_contents = _coconut_match_temp_35[0]  #723 (line in Coconut source)
                _coconut_case_match_check_1 = True  #723 (line in Coconut source)
        if _coconut_case_match_check_1:  #723 (line in Coconut source)
            contents = _coconut_match_set_name_contents  #723 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #723 (line in Coconut source)
            return _coconut_tail_call_of(responseStream)(res.srStatus, res.srHeaders, contents)  #723 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #724 (line in Coconut source)
        if TYPE_CHECKING:  #724 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #724 (line in Coconut source)
            _coconut_match_set_name_other = _coconut_sentinel  #724 (line in Coconut source)
            other = _coconut_sentinel  #724 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, ContentResponse):  #724 (line in Coconut source)
            _coconut_match_temp_36 = _coconut_case_match_to_1 if _coconut_type(_coconut_case_match_to_1) is ContentResponse and _coconut.len(_coconut_case_match_to_1) == 1 else _coconut_match_data_fields(_coconut_case_match_to_1, ContentResponse, 'ContentResponse', 1)  #724 (line in Coconut source)
            if _coconut_match_temp_36 is not None:  #724 (line in Coconut source)
                _coconut_match_set_name_other = _coconut_match_temp_36[0]  #724 (line in Coconut source)
                _coconut_case_match_check_1 = True  #724 (line in Coconut source)
        if _coconut_case_match_check_1:  #724 (line in Coconut source)
            other = _coconut_match_set_name_other  #724 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #724 (line in Coconut source)
            return other  #724 (line in Coconut source)


# Routes:


    if _coconut_case_match_check_1 is False:  #720 (line in Coconut source)
        if TYPE_CHECKING:  #720 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #720 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, ContentBuilder) or _coconut.isinstance(_coconut_case_match_to_1, ContentFile) or _coconut.isinstance(_coconut_case_match_to_1, ContentStream) or _coconut.isinstance(_coconut_case_match_to_1, ContentResponse):  #720 (line in Coconut source)
                _coconut.match_already_handled()  #720 (line in Coconut source)
            else:  #720 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_1)  #720 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_1)  #720 (line in Coconut source)

    raise _coconut_MatchError('match res.srContent:', _coconut_case_match_to_1)  #720 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_make_response)  #719 (line in Coconut source)


class _coconut_union_RoutePattern(_coconut.union_base):  #730 (line in Coconut source)
    """
    data RoutePattern = Capture Text | Literal Text | Function (Request -> Maybe [Param])
    -- a str is a Capture
    """  #734 (line in Coconut source)
    __slots__ = ()  #730 (line in Coconut source)
    if TYPE_CHECKING:  #730 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Capture], _coconut.typing.Type[Literal], _coconut.typing.Type[Function]], ...]]'  #730 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_RoutePattern]]'  #730 (line in Coconut source)
    else:  #730 (line in Coconut source)
        _coconut_union_variants = ('Capture', 'Literal', 'Function')  #730 (line in Coconut source)
_coconut.class_named(_coconut_py_str('RoutePattern'))(_coconut_union_RoutePattern)  #730 (line in Coconut source)
class Capture(_coconut_union_RoutePattern, _coconut.typing.NamedTuple("Capture", [("pattern", 'str')]), _coconut.union_variant):  #735 (line in Coconut source)
    __slots__ = ()  #735 (line in Coconut source)
    _coconut_is_data = True  #735 (line in Coconut source)
    __match_args__ = ('pattern',)  #735 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #735 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #735 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #735 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #735 (line in Coconut source)
    def __eq__(self, other):  #735 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #735 (line in Coconut source)
    def __hash__(self):  #735 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #735 (line in Coconut source)
    if not TYPE_CHECKING:  #735 (line in Coconut source)
        pattern: str  #735 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #735 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #735 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #735 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #735 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #735 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (pattern,) = _coconut.data_field_getters(1)  #735 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #735 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('pattern',))  #735 (line in Coconut source)
class Literal(_coconut_union_RoutePattern, _coconut.typing.NamedTuple("Literal", [("path", 'str')]), _coconut.union_variant):  #736 (line in Coconut source)
    __slots__ = ()  #736 (line in Coconut source)
    _coconut_is_data = True  #736 (line in Coconut source)
    __match_args__ = ('path',)  #736 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #736 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #736 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #736 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #736 (line in Coconut source)
    def __eq__(self, other):  #736 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #736 (line in Coconut source)
    def __hash__(self):  #736 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #736 (line in Coconut source)
    if not TYPE_CHECKING:  #736 (line in Coconut source)
        path: str  #736 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #736 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #736 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #736 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #736 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #736 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (path,) = _coconut.data_field_getters(1)  #736 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #736 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('path',))  #736 (line in Coconut source)
class Function(_coconut_union_RoutePattern, _coconut.typing.NamedTuple("Function", [("func", '_coconut.typing.Callable[[Request], Maybe[_coconut.typing.Sequence[Param]]]')]), _coconut.union_variant):  #737 (line in Coconut source)
    __slots__ = ()  #737 (line in Coconut source)
    _coconut_is_data = True  #737 (line in Coconut source)
    __match_args__ = ('func',)  #737 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #737 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #737 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #737 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #737 (line in Coconut source)
    def __eq__(self, other):  #737 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #737 (line in Coconut source)
    def __hash__(self):  #737 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #737 (line in Coconut source)
    if not TYPE_CHECKING:  #737 (line in Coconut source)
        func: _coconut.typing.Callable[[Request], Maybe[_coconut.typing.Sequence[Param]]]  #737 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #737 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #737 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #737 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #737 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #737 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (func,) = _coconut.data_field_getters(1)  #737 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #737 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('func',))  #737 (line in Coconut source)


#: capture :: String -> RoutePattern
#: -- a path in which anything after a colon can be anything (see pathParam)
if TYPE_CHECKING:  #730 (line in Coconut source)
    RoutePattern = Capture | Literal | Function  #730 (line in Coconut source)
else:  #730 (line in Coconut source)
    _coconut_union_RoutePattern.__union_variants__ = (Capture, Literal, Function)  #730 (line in Coconut source)
    _coconut_union_RoutePattern.__union__ = _coconut_union_RoutePattern  #730 (line in Coconut source)
    RoutePattern = _coconut_union_RoutePattern  #730 (line in Coconut source)

capture: _coconut.typing.Callable[[str], RoutePattern] = Capture  #742 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #742 (line in Coconut source)

#: literal :: String -> RoutePattern
#: -- a path in which a colon's only a colon
literal: _coconut.typing.Callable[[str], RoutePattern] = Literal  #746 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #746 (line in Coconut source)

#: function :: (Request -> Maybe [Param]) -> RoutePattern
#: -- Nothing for a request that isn't for this route, or what pathParam gets
function: _coconut.typing.Callable[[_coconut.typing.Callable[[Request], Maybe[_coconut.typing.Sequence[Param]]]], RoutePattern] = Function  #750 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #750 (line in Coconut source)


def regex(pattern: str) -> RoutePattern:  #753 (line in Coconut source)
    """
    regex :: String -> RoutePattern
    -- pathParam("0") is what it matched, and pathParam("1") and so on are its
    --  groups
    """  #758 (line in Coconut source)
    _coconut_where_compiled_0 = mkRegex(pattern)  #760 (line in Coconut source)


    return Function(lambda req: fmap(_groups, matchRegexAll(_coconut_where_compiled_0, _path(req))))  #759 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(regex)  #753 (line in Coconut source)


def _groups(match_: (_coconut.typing.Tuple[str, str, str, _coconut.typing.Sequence[str]])) -> _coconut.typing.Sequence[Param]:  #763 (line in Coconut source)
    return [(str(i), group) for i, group in enumerate([match_[1], *match_[3]])]  #764 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_groups)  #763 (line in Coconut source)


def _path(req: Request) -> str:  #767 (line in Coconut source)
    return "/" + "/".join(req.pathInfo)  #767 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_path)  #767 (line in Coconut source)


if TYPE_CHECKING:  #770 (line in Coconut source)
    @_coconut_tco  #770 (line in Coconut source)
    def _match_route(pattern: RoutePattern, req: Request) -> Maybe[_coconut.typing.Sequence[Param]]:  #770 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #770 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_1(pattern: RoutePattern, req: Request) -> None:  #770 (line in Coconut source)
        if _coconut.isinstance(pattern, Literal) or _coconut.isinstance(pattern, Function) or _coconut.isinstance(pattern, Capture):  #770 (line in Coconut source)
            pass  #770 (line in Coconut source)
        else:  #770 (line in Coconut source)
            _coconut.match_must_be_total(pattern)  #770 (line in Coconut source)

else:  #770 (line in Coconut source)
    @_coconut_tco  #770 (line in Coconut source)
    @_coconut_match_params('1 pattern, req', {"pattern": 'RoutePattern', "req": 'Request', "return": 'Maybe[_coconut.typing.Sequence[Param]]'})  #771 (line in Coconut source)
    def _match_route(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #770 (line in Coconut source)

        _coconut_match_check_10 = False  # type: _coconut.bool  #770 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #770 (line in Coconut source)

        if TYPE_CHECKING:  #770 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #770 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #770 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #770 (line in Coconut source)
        if not _coconut_match_check_10:  #772 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #772 (line in Coconut source)
            if TYPE_CHECKING:  #772 (line in Coconut source)
                _coconut_match_set_name_path = _coconut_sentinel  #772 (line in Coconut source)
                _coconut_match_set_name_req = _coconut_sentinel  #772 (line in Coconut source)
                path = _coconut_sentinel  #772 (line in Coconut source)
                req = _coconut_sentinel  #772 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("req" in _coconut_match_kwargs)):  #772 (line in Coconut source)
                _coconut_match_temp_37 = _coconut_match_args[0]  #772 (line in Coconut source)
                _coconut_match_temp_38 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("req")  #772 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_37, Literal):  #772 (line in Coconut source)
                    _coconut_match_temp_39 = _coconut_match_temp_37 if _coconut_type(_coconut_match_temp_37) is Literal and _coconut.len(_coconut_match_temp_37) == 1 else _coconut_match_data_fields(_coconut_match_temp_37, Literal, 'Literal', 1)  #772 (line in Coconut source)
                    _coconut_match_set_name_req = _coconut_match_temp_38  #772 (line in Coconut source)
                    if _coconut_match_temp_39 is not None:  #772 (line in Coconut source)
                        _coconut_match_set_name_path = _coconut_match_temp_39[0]  #772 (line in Coconut source)
                        if not _coconut_match_kwargs:  #772 (line in Coconut source)
                            _coconut_match_check_10 = True  #772 (line in Coconut source)
            if _coconut_match_check_10:  #772 (line in Coconut source)
                path = _coconut_match_set_name_path  #772 (line in Coconut source)
                req = _coconut_match_set_name_req  #772 (line in Coconut source)

                if path == _path(req):  #772 (line in Coconut source)
                    return _coconut_tail_call_of(Just)([])  #772 (line in Coconut source)
                return nothing  #772 (line in Coconut source)

        if not _coconut_match_check_10:  #773 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #773 (line in Coconut source)
            if TYPE_CHECKING:  #773 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #773 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #773 (line in Coconut source)
                _coconut_match_set_name_req = _coconut_sentinel  #773 (line in Coconut source)
                func = _coconut_sentinel  #773 (line in Coconut source)
                req = _coconut_sentinel  #773 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("req" in _coconut_match_kwargs)):  #773 (line in Coconut source)
                _coconut_match_temp_40 = _coconut_match_args[0]  #773 (line in Coconut source)
                _coconut_match_temp_41 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("req")  #773 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_40, Function):  #773 (line in Coconut source)
                    _coconut_match_temp_42 = _coconut_match_temp_40 if _coconut_type(_coconut_match_temp_40) is Function and _coconut.len(_coconut_match_temp_40) == 1 else _coconut_match_data_fields(_coconut_match_temp_40, Function, 'Function', 1)  #773 (line in Coconut source)
                    _coconut_match_set_name_req = _coconut_match_temp_41  #773 (line in Coconut source)
                    if _coconut_match_temp_42 is not None:  #773 (line in Coconut source)
                        _coconut_match_set_name_func = _coconut_match_temp_42[0]  #773 (line in Coconut source)
                        if not _coconut_match_kwargs:  #773 (line in Coconut source)
                            _coconut_match_check_10 = True  #773 (line in Coconut source)
            if _coconut_match_check_10:  #773 (line in Coconut source)
                func = _coconut_match_set_name_func  #773 (line in Coconut source)
                req = _coconut_match_set_name_req  #773 (line in Coconut source)

                return _coconut_tail_call_of(func)(req)  #773 (line in Coconut source)

        if not _coconut_match_check_10:  #774 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #774 (line in Coconut source)
            if TYPE_CHECKING:  #774 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #774 (line in Coconut source)
                _coconut_match_set_name_pattern = _coconut_sentinel  #774 (line in Coconut source)
                _coconut_match_set_name_req = _coconut_sentinel  #774 (line in Coconut source)
                pattern = _coconut_sentinel  #774 (line in Coconut source)
                req = _coconut_sentinel  #774 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("req" in _coconut_match_kwargs)):  #774 (line in Coconut source)
                _coconut_match_temp_43 = _coconut_match_args[0]  #774 (line in Coconut source)
                _coconut_match_temp_44 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("req")  #774 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_43, Capture):  #774 (line in Coconut source)
                    _coconut_match_temp_45 = _coconut_match_temp_43 if _coconut_type(_coconut_match_temp_43) is Capture and _coconut.len(_coconut_match_temp_43) == 1 else _coconut_match_data_fields(_coconut_match_temp_43, Capture, 'Capture', 1)  #774 (line in Coconut source)
                    _coconut_match_set_name_req = _coconut_match_temp_44  #774 (line in Coconut source)
                    if _coconut_match_temp_45 is not None:  #774 (line in Coconut source)
                        _coconut_match_set_name_pattern = _coconut_match_temp_45[0]  #774 (line in Coconut source)
                        if not _coconut_match_kwargs:  #774 (line in Coconut source)
                            _coconut_match_check_10 = True  #774 (line in Coconut source)
            if _coconut_match_check_10:  #774 (line in Coconut source)
                pattern = _coconut_match_set_name_pattern  #774 (line in Coconut source)
                req = _coconut_match_set_name_req  #774 (line in Coconut source)

                return _coconut_tail_call_of(_match_segments)(pattern.split("/"), _without_repeats(["", *req.pathInfo]))  #774 (line in Coconut source)



        if _coconut_match_check_10 is False:  #770 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _match_route:', _coconut_match_args, _coconut_match_kwargs)  #770 (line in Coconut source)




def _without_repeats(segments: _coconut.typing.Sequence[str]) -> _coconut.typing.Sequence[str]:  #777 (line in Coconut source)
    """Without the empty segments that are from having several slashes in a row."""  #778 (line in Coconut source)
    return [segment for segment, after in zip(segments, [*segments[1:], None]) if segment or after != ""]  #779 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_without_repeats)  #777 (line in Coconut source)


@_coconut_tco  #782 (line in Coconut source)
def _match_segments(pattern: _coconut.typing.Sequence[str], segments: _coconut.typing.Sequence[str]) -> Maybe[_coconut.typing.Sequence[Param]]:  #782 (line in Coconut source)
    pairs = list(zip(pattern, segments))  #783 (line in Coconut source)
# (either can have a slash at its end)
    left = [*pattern[len(pairs):], *segments[len(pairs):]]  #785 (line in Coconut source)
    if any(left) or not all((wanted.startswith(":") or wanted == segment for wanted, segment in pairs)):  #786 (line in Coconut source)
        return nothing  #787 (line in Coconut source)
    return _coconut_tail_call_of(Just)([(wanted[1:], segment) for wanted, segment in reversed(pairs) if wanted.startswith(":")])  #788 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_match_segments)  #782 (line in Coconut source)


class _Route(_coconut.typing.NamedTuple("_Route", [("method", '_coconut.typing.Optional[StdMethod]'), ("pattern", 'RoutePattern'), ("action", 'ActionM[T.Any]'), ("limit", 'float'), ("handler", 'Maybe[Handler[T.Any]]')])):  #791 (line in Coconut source)
    __slots__ = ()  #791 (line in Coconut source)
    _coconut_is_data = True  #791 (line in Coconut source)
    __match_args__ = ('method', 'pattern', 'action', 'limit', 'handler')  #791 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #791 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #791 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #791 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #791 (line in Coconut source)
    def __eq__(self, other):  #791 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #791 (line in Coconut source)
    def __hash__(self):  #791 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #791 (line in Coconut source)
    if not TYPE_CHECKING:  #791 (line in Coconut source)
        method: _coconut.typing.Optional[StdMethod]  #791 (line in Coconut source)
        pattern: RoutePattern  #791 (line in Coconut source)
        action: ActionM[T.Any]  #791 (line in Coconut source)
        limit: float  #791 (line in Coconut source)
        handler: Maybe[Handler[T.Any]]  #791 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #791 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #791 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #791 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #791 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #791 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (method, pattern, action, limit, handler,) = _coconut.data_field_getters(5)  #791 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #791 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('method', 'pattern', 'action', 'limit', 'handler'))  #791 (line in Coconut source)


class ScottyState(_coconut.typing.NamedTuple("ScottyState", [("middlewares", '_coconut.typing.Sequence[Middleware]'), ("routes", '_coconut.typing.Sequence[_Route]'), ("handler", 'Maybe[Handler[T.Any]]'), ("limit", 'float')])):  #800 (line in Coconut source)
    """
    data ScottyState
    -- what a ScottyM puts together
    """  #809 (line in Coconut source)


#: defaultScottyState :: ScottyState
    __slots__ = ()  #800 (line in Coconut source)
    _coconut_is_data = True  #800 (line in Coconut source)
    __match_args__ = ('middlewares', 'routes', 'handler', 'limit')  #800 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #800 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #800 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #800 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #800 (line in Coconut source)
    def __eq__(self, other):  #800 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #800 (line in Coconut source)
    def __hash__(self):  #800 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #800 (line in Coconut source)
    if not TYPE_CHECKING:  #800 (line in Coconut source)
        middlewares: _coconut.typing.Sequence[Middleware]  #800 (line in Coconut source)
        routes: _coconut.typing.Sequence[_Route]  #800 (line in Coconut source)
        handler: Maybe[Handler[T.Any]]  #800 (line in Coconut source)
        limit: float  #800 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #800 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #800 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #800 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #800 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #800 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (middlewares, routes, handler, limit,) = _coconut.data_field_getters(4)  #800 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #800 (line in Coconut source)
    def __new__(cls,  #800 (line in Coconut source)
        middlewares: _coconut.typing.Sequence[Middleware]=[],  #801 (line in Coconut source)
        routes: _coconut.typing.Sequence[_Route]=[],  #802 (line in Coconut source)
        handler: Maybe[Handler[T.Any]]=nothing,  #803 (line in Coconut source)
        limit: float=float("inf")):  #804 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (middlewares, routes, handler, limit))  #800 (line in Coconut source)
    if not TYPE_CHECKING:  #800 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2], 3: __new__.__defaults__[3]}  #800 (line in Coconut source)
        _field_defaults = {"middlewares": __new__.__defaults__[0], "routes": __new__.__defaults__[1], "handler": __new__.__defaults__[2], "limit": __new__.__defaults__[3]}  #800 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('middlewares', 'routes', 'handler', 'limit'))  #800 (line in Coconut source)

defaultScottyState: ScottyState = ScottyState()  #813 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #813 (line in Coconut source)

#: type ScottyM = ScottyT IO
_coconut_typevar_A_11 = _coconut.typing.TypeVar("_coconut_typevar_A_11", infer_variance=True)  #816 (line in Coconut source)
if TYPE_CHECKING:  #816 (line in Coconut source)
    ScottyM = _coconut.TypeAliasType("ScottyM", 'State[ScottyState, _coconut_typevar_A_11]', type_params=(_coconut_typevar_A_11,))  # type: _coconut.typing.TypeAlias  #816 (line in Coconut source)
else:  #816 (line in Coconut source)
    ScottyM = _coconut_type_alias('ScottyM', 'State[ScottyState, _coconut_typevar_A_11]', _coconut.globals(), None, None, (_coconut_typevar_A_11,))  #816 (line in Coconut source)



@_coconut_tco  #819 (line in Coconut source)
def middleware(added: Middleware) -> ScottyM[Unit]:  #819 (line in Coconut source)
    """
    middleware :: Middleware -> ScottyM ()
    -- for all of the routes, wherever this is. The first is the outermost.
    """  #823 (line in Coconut source)
    return _coconut_tail_call_of(modify)(lambda state: state._replace(middlewares=[*state.middlewares, added]))  #824 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(middleware)  #819 (line in Coconut source)


@_coconut_tco  #827 (line in Coconut source)
def defaultHandler(handler: Handler[T.Any]) -> ScottyM[Unit]:  #827 (line in Coconut source)
    """
    defaultHandler :: ErrorHandler IO -> ScottyM ()
    -- what the routes after this do with exceptions of a type:
    --  defaultHandler(Handler(def (e: ValueError) => status(status400)))
    """  #832 (line in Coconut source)
    return _coconut_tail_call_of(modify)(lambda state: state._replace(handler=Just(handler)))  #833 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(defaultHandler)  #827 (line in Coconut source)


@_coconut_tco  #836 (line in Coconut source)
def setMaxRequestBodySize(kilobytes: int) -> ScottyM[Unit]:  #836 (line in Coconut source)
    """
    setMaxRequestBodySize :: Kilobytes -> ScottyM ()
    -- for the routes after this
    """  #840 (line in Coconut source)
    if kilobytes <= 0:  #841 (line in Coconut source)
        raise ValueError("Requires request body size to be greater than 0")  #842 (line in Coconut source)
    return _coconut_tail_call_of(modify)(lambda state: state._replace(limit=kilobytes * 1024))  #843 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setMaxRequestBodySize)  #836 (line in Coconut source)


@_coconut_tco  #846 (line in Coconut source)
def _add_route(method_: _coconut.typing.Optional[StdMethod], pattern: _coconut.typing.Union[RoutePattern, str], action: ActionM[T.Any]) -> ScottyM[Unit]:  #846 (line in Coconut source)
    return _coconut_tail_call_of(modify)(lambda state: state._replace(routes=[*state.routes, _Route(  #847 (line in Coconut source)
        method_, Capture(pattern) if (isinstance)(pattern, str) else pattern, action, state.limit, state.handler)]))  #848 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_add_route)  #846 (line in Coconut source)


@_coconut_tco  #852 (line in Coconut source)
def addroute(method_: StdMethod, pattern: _coconut.typing.Union[RoutePattern, str], action: ActionM[T.Any]) -> ScottyM[Unit]:  #852 (line in Coconut source)
    """
    addroute :: StdMethod -> RoutePattern -> ActionM () -> ScottyM ()
    """  #855 (line in Coconut source)
    return _coconut_tail_call_of(_add_route)(method_, pattern, action)  #856 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(addroute)  #852 (line in Coconut source)


@_coconut_tco  #859 (line in Coconut source)
def matchAny(pattern: _coconut.typing.Union[RoutePattern, str], action: ActionM[T.Any]) -> ScottyM[Unit]:  #859 (line in Coconut source)
    """
    matchAny :: RoutePattern -> ActionM () -> ScottyM ()
    -- a route for every method
    """  #863 (line in Coconut source)
    return _coconut_tail_call_of(_add_route)(None, pattern, action)  #864 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(matchAny)  #859 (line in Coconut source)


@_coconut_tco  #867 (line in Coconut source)
def notFound(action: ActionM[T.Any]) -> ScottyM[Unit]:  #867 (line in Coconut source)
    """
    notFound :: ActionM () -> ScottyM ()
    -- for whatever no route before this answered, with a status of 404 unless
    --  the action sets another
    """  #872 (line in Coconut source)
    return _coconut_tail_call_of(matchAny)(Function(lambda req: Just([("path", _path(req)),])), (bind)(status(status404), (lambda _: action)))  #873 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(notFound)  #867 (line in Coconut source)


if TYPE_CHECKING:  #876 (line in Coconut source)
    _AddRoute = _coconut.TypeAliasType("_AddRoute", '_coconut.typing.Callable[[_coconut.typing.Union[RoutePattern, str], ActionM[T.Any]], ScottyM[Unit]]')  # type: _coconut.typing.TypeAlias  #876 (line in Coconut source)
else:  #876 (line in Coconut source)
    _AddRoute = _coconut_type_alias('_AddRoute', '_coconut.typing.Callable[[_coconut.typing.Union[RoutePattern, str], ActionM[T.Any]], ScottyM[Unit]]', _coconut.globals())  #876 (line in Coconut source)


#: get :: RoutePattern -> ActionM () -> ScottyM ()
get: _AddRoute = _coconut_partial(addroute, GET())  #879 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #879 (line in Coconut source)
#: post :: RoutePattern -> ActionM () -> ScottyM ()
post: _AddRoute = _coconut_partial(addroute, POST())  #881 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #881 (line in Coconut source)
#: put :: RoutePattern -> ActionM () -> ScottyM ()
put: _AddRoute = _coconut_partial(addroute, PUT())  #883 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #883 (line in Coconut source)
#: delete :: RoutePattern -> ActionM () -> ScottyM ()
delete: _AddRoute = _coconut_partial(addroute, DELETE())  #885 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #885 (line in Coconut source)
#: patch :: RoutePattern -> ActionM () -> ScottyM ()
patch: _AddRoute = _coconut_partial(addroute, PATCH())  #887 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #887 (line in Coconut source)
#: options :: RoutePattern -> ActionM () -> ScottyM ()
options: _AddRoute = _coconut_partial(addroute, OPTIONS())  #889 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #889 (line in Coconut source)


# Running it:


class Options(_coconut.typing.NamedTuple("Options", [("verbose", 'int'), ("settings", 'Settings')])):  #895 (line in Coconut source)
    """
    data Options = Options {verbose :: Int, settings :: Settings}
    -- whether to say when it starts, and when a route throws something, and
    --  Warp's settings
    """  #900 (line in Coconut source)


#: defaultOptions :: Options
    __slots__ = ()  #895 (line in Coconut source)
    _coconut_is_data = True  #895 (line in Coconut source)
    __match_args__ = ('verbose', 'settings')  #895 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #895 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #895 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #895 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #895 (line in Coconut source)
    def __eq__(self, other):  #895 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #895 (line in Coconut source)
    def __hash__(self):  #895 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #895 (line in Coconut source)
    if not TYPE_CHECKING:  #895 (line in Coconut source)
        verbose: int  #895 (line in Coconut source)
        settings: Settings  #895 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #895 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #895 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #895 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #895 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #895 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (verbose, settings,) = _coconut.data_field_getters(2)  #895 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #895 (line in Coconut source)
    def __new__(cls, verbose: int=1, settings: Settings=defaultSettings):  #895 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (verbose, settings))  #895 (line in Coconut source)
    if not TYPE_CHECKING:  #895 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1]}  #895 (line in Coconut source)
        _field_defaults = {"verbose": __new__.__defaults__[0], "settings": __new__.__defaults__[1]}  #895 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('verbose', 'settings'))  #895 (line in Coconut source)

defaultOptions: Options = Options()  #904 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #904 (line in Coconut source)

if TYPE_CHECKING:  #906 (line in Coconut source)
    _RunAction = _coconut.TypeAliasType("_RunAction", '_coconut.typing.Callable[[ActionM[T.Any]], T.Any]')  # type: _coconut.typing.TypeAlias  #906 (line in Coconut source)
else:  #906 (line in Coconut source)
    _RunAction = _coconut_type_alias('_RunAction', '_coconut.typing.Callable[[ActionM[T.Any]], T.Any]', _coconut.globals())  #906 (line in Coconut source)



@_coconut_tco  #909 (line in Coconut source)
def _is_answered(handler: Maybe[Handler[T.Any]], verbose: int, run: _RunAction, action: ActionM[T.Any]) -> bool:  #909 (line in Coconut source)
    """Run an action, returning whether there's a response, rather than the next route having to be tried."""  #910 (line in Coconut source)
    try:  #911 (line in Coconut source)
        run(action)  #912 (line in Coconut source)
        return True  #913 (line in Coconut source)
    except SomeAsyncException:  #914 (line in Coconut source)
        raise  #915 (line in Coconut source)
    except Exception as exc:  #916 (line in Coconut source)
        return _coconut_tail_call_of(_recover)(handler, verbose, run, exc)  #917 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_answered)  #909 (line in Coconut source)


if TYPE_CHECKING:  #920 (line in Coconut source)
    @_coconut_tco  #920 (line in Coconut source)
    def _recover(handler: Maybe[Handler[T.Any]], verbose: int, run: _RunAction, exc: Exception) -> bool:  #920 (line in Coconut source)
        """The response for an exception."""  #920 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #920 (line in Coconut source)
else:  #920 (line in Coconut source)
    @_coconut_tco  #920 (line in Coconut source)
    @_coconut_match_params('1 handler, verbose, run, exc', {"handler": 'Maybe[Handler[T.Any]]', "verbose": 'int', "run": '_RunAction', "exc": 'Exception', "return": 'bool'})  #921 (line in Coconut source)
    def _recover(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #920 (line in Coconut source)
        """The response for an exception."""  #920 (line in Coconut source)

        _coconut_match_check_11 = False  # type: _coconut.bool  #920 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #920 (line in Coconut source)

        if TYPE_CHECKING:  #920 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #920 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #920 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #920 (line in Coconut source)
        if not _coconut_match_check_11:  #923 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #923 (line in Coconut source)
            if TYPE_CHECKING:  #923 (line in Coconut source)
                _coconut_match_set_name_exc = _coconut_sentinel  #923 (line in Coconut source)
                exc = _coconut_sentinel  #923 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 3) != ("exc" in _coconut_match_kwargs)):  #923 (line in Coconut source)
                _coconut_match_temp_46 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("exc")  #923 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_46, _Next):  #923 (line in Coconut source)
                    _coconut_match_set_name_exc = _coconut_match_temp_46  #923 (line in Coconut source)
                    if not _coconut_match_kwargs:  #923 (line in Coconut source)
                        _coconut_match_check_11 = True  #923 (line in Coconut source)
            if _coconut_match_check_11:  #923 (line in Coconut source)
                exc = _coconut_match_set_name_exc  #923 (line in Coconut source)

                return False  #923 (line in Coconut source)

        if not _coconut_match_check_11:  #924 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #924 (line in Coconut source)
            if TYPE_CHECKING:  #924 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #924 (line in Coconut source)
                _coconut_match_set_name_exc = _coconut_sentinel  #924 (line in Coconut source)
                exc = _coconut_sentinel  #924 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 3) != ("exc" in _coconut_match_kwargs)):  #924 (line in Coconut source)
                _coconut_match_temp_47 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("exc")  #924 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_47, _Finish):  #924 (line in Coconut source)
                    _coconut_match_set_name_exc = _coconut_match_temp_47  #924 (line in Coconut source)
                    if not _coconut_match_kwargs:  #924 (line in Coconut source)
                        _coconut_match_check_11 = True  #924 (line in Coconut source)
            if _coconut_match_check_11:  #924 (line in Coconut source)
                exc = _coconut_match_set_name_exc  #924 (line in Coconut source)

                return True  #924 (line in Coconut source)

        if not _coconut_match_check_11:  #925 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #925 (line in Coconut source)
            if TYPE_CHECKING:  #925 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #925 (line in Coconut source)
                _coconut_match_set_name_run = _coconut_sentinel  #925 (line in Coconut source)
                _coconut_match_set_name_exc = _coconut_sentinel  #925 (line in Coconut source)
                run = _coconut_sentinel  #925 (line in Coconut source)
                exc = _coconut_sentinel  #925 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 2) != ("run" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("exc" in _coconut_match_kwargs)):  #925 (line in Coconut source)
                _coconut_match_temp_48 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("run")  #925 (line in Coconut source)
                _coconut_match_temp_49 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("exc")  #925 (line in Coconut source)
                _coconut_match_set_name_run = _coconut_match_temp_48  #925 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_49, _Redirect):  #925 (line in Coconut source)
                    _coconut_match_set_name_exc = _coconut_match_temp_49  #925 (line in Coconut source)
                    if not _coconut_match_kwargs:  #925 (line in Coconut source)
                        _coconut_match_check_11 = True  #925 (line in Coconut source)
            if _coconut_match_check_11:  #925 (line in Coconut source)
                run = _coconut_match_set_name_run  #925 (line in Coconut source)
                exc = _coconut_match_set_name_exc  #925 (line in Coconut source)

                run((bind)(status(exc.args[0]), (lambda _: setHeader("Location", exc.args[1]))))  #926 (line in Coconut source)
                return True  #927 (line in Coconut source)

        if not _coconut_match_check_11:  #928 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #928 (line in Coconut source)
            if TYPE_CHECKING:  #928 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #928 (line in Coconut source)
                _coconut_match_set_name_handler = _coconut_sentinel  #928 (line in Coconut source)
                _coconut_match_set_name_verbose = _coconut_sentinel  #928 (line in Coconut source)
                _coconut_match_set_name_run = _coconut_sentinel  #928 (line in Coconut source)
                _coconut_match_set_name_exc = _coconut_sentinel  #928 (line in Coconut source)
                handler = _coconut_sentinel  #928 (line in Coconut source)
                verbose = _coconut_sentinel  #928 (line in Coconut source)
                run = _coconut_sentinel  #928 (line in Coconut source)
                exc = _coconut_sentinel  #928 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 1) != ("verbose" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("run" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("exc" in _coconut_match_kwargs)):  #928 (line in Coconut source)
                _coconut_match_temp_50 = _coconut_match_args[0]  #928 (line in Coconut source)
                _coconut_match_temp_51 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("verbose")  #928 (line in Coconut source)
                _coconut_match_temp_52 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("run")  #928 (line in Coconut source)
                _coconut_match_temp_53 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("exc")  #928 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_50, Just):  #928 (line in Coconut source)
                    _coconut_match_temp_54 = _coconut_match_fields(_coconut_match_temp_50, Just, 'Just', 1)  # type: _coconut_matched_fields  #928 (line in Coconut source)
                    _coconut_match_set_name_verbose = _coconut_match_temp_51  #928 (line in Coconut source)
                    _coconut_match_set_name_run = _coconut_match_temp_52  #928 (line in Coconut source)
                    _coconut_match_set_name_exc = _coconut_match_temp_53  #928 (line in Coconut source)
                    if _coconut_match_temp_54 is not None:  #928 (line in Coconut source)
                        _coconut_match_set_name_handler = _coconut_match_temp_54[0]  #928 (line in Coconut source)
                        if not _coconut_match_kwargs:  #928 (line in Coconut source)
                            _coconut_match_check_11 = True  #928 (line in Coconut source)
            if _coconut_match_check_11:  #928 (line in Coconut source)
                handler = _coconut_match_set_name_handler  #928 (line in Coconut source)
                verbose = _coconut_match_set_name_verbose  #928 (line in Coconut source)
                run = _coconut_match_set_name_run  #928 (line in Coconut source)
                exc = _coconut_match_set_name_exc  #928 (line in Coconut source)
                if (isinstance)(exc, _handled_type(handler.handler)):  #928 (line in Coconut source)

                    return _coconut_tail_call_of(_is_answered)(nothing, verbose, run, handler.handler(exc))  #929 (line in Coconut source)
                else:  #928 (line in Coconut source)
                    _coconut_match_check_11 = False  #928 (line in Coconut source)

        if not _coconut_match_check_11:  #930 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #930 (line in Coconut source)
            if TYPE_CHECKING:  #930 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #930 (line in Coconut source)
                _coconut_match_set_name_run = _coconut_sentinel  #930 (line in Coconut source)
                _coconut_match_set_name_exc = _coconut_sentinel  #930 (line in Coconut source)
                run = _coconut_sentinel  #930 (line in Coconut source)
                exc = _coconut_sentinel  #930 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 2) != ("run" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("exc" in _coconut_match_kwargs)):  #930 (line in Coconut source)
                _coconut_match_temp_55 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("run")  #930 (line in Coconut source)
                _coconut_match_temp_56 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("exc")  #930 (line in Coconut source)
                _coconut_match_set_name_run = _coconut_match_temp_55  #930 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_56, StatusError):  #930 (line in Coconut source)
                    _coconut_match_set_name_exc = _coconut_match_temp_56  #930 (line in Coconut source)
                    if not _coconut_match_kwargs:  #930 (line in Coconut source)
                        _coconut_match_check_11 = True  #930 (line in Coconut source)
            if _coconut_match_check_11:  #930 (line in Coconut source)
                run = _coconut_match_set_name_run  #930 (line in Coconut source)
                exc = _coconut_match_set_name_exc  #930 (line in Coconut source)

                title = f"{exc.status.statusCode} {_decode(exc.status.statusMessage)}"  #931 (line in Coconut source)
                run((bind)(status(exc.status), (lambda _: html(f"<h1>{title}</h1>{exc.message}"))))  #932 (line in Coconut source)
                return True  #933 (line in Coconut source)

        if not _coconut_match_check_11:  #934 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #934 (line in Coconut source)
            if TYPE_CHECKING:  #934 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #934 (line in Coconut source)
                _coconut_match_set_name_run = _coconut_sentinel  #934 (line in Coconut source)
                _coconut_match_set_name_exc = _coconut_sentinel  #934 (line in Coconut source)
                run = _coconut_sentinel  #934 (line in Coconut source)
                exc = _coconut_sentinel  #934 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 2) != ("run" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("exc" in _coconut_match_kwargs)):  #934 (line in Coconut source)
                _coconut_match_temp_57 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("run")  #934 (line in Coconut source)
                _coconut_match_temp_58 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("exc")  #934 (line in Coconut source)
                _coconut_match_set_name_run = _coconut_match_temp_57  #934 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_58, ScottyException):  #934 (line in Coconut source)
                    _coconut_match_set_name_exc = _coconut_match_temp_58  #934 (line in Coconut source)
                    if not _coconut_match_kwargs:  #934 (line in Coconut source)
                        _coconut_match_check_11 = True  #934 (line in Coconut source)
            if _coconut_match_check_11:  #934 (line in Coconut source)
                run = _coconut_match_set_name_run  #934 (line in Coconut source)
                exc = _coconut_match_set_name_exc  #934 (line in Coconut source)

                code, message = exc._response()  #935 (line in Coconut source)
                run((bind)(status(code), (lambda _: text(_decode(message)))))  #936 (line in Coconut source)
                return True  #937 (line in Coconut source)

        if not _coconut_match_check_11:  #938 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #938 (line in Coconut source)
            if TYPE_CHECKING:  #938 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #938 (line in Coconut source)
                _coconut_match_set_name_verbose = _coconut_sentinel  #938 (line in Coconut source)
                _coconut_match_set_name_run = _coconut_sentinel  #938 (line in Coconut source)
                _coconut_match_set_name_exc = _coconut_sentinel  #938 (line in Coconut source)
                verbose = _coconut_sentinel  #938 (line in Coconut source)
                run = _coconut_sentinel  #938 (line in Coconut source)
                exc = _coconut_sentinel  #938 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 1) != ("verbose" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("run" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("exc" in _coconut_match_kwargs)):  #938 (line in Coconut source)
                _coconut_match_temp_59 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("verbose")  #938 (line in Coconut source)
                _coconut_match_temp_60 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("run")  #938 (line in Coconut source)
                _coconut_match_temp_61 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("exc")  #938 (line in Coconut source)
                _coconut_match_set_name_verbose = _coconut_match_temp_59  #938 (line in Coconut source)
                _coconut_match_set_name_run = _coconut_match_temp_60  #938 (line in Coconut source)
                _coconut_match_set_name_exc = _coconut_match_temp_61  #938 (line in Coconut source)
                if not _coconut_match_kwargs:  #938 (line in Coconut source)
                    _coconut_match_check_11 = True  #938 (line in Coconut source)
            if _coconut_match_check_11:  #938 (line in Coconut source)
                verbose = _coconut_match_set_name_verbose  #938 (line in Coconut source)
                run = _coconut_match_set_name_run  #938 (line in Coconut source)
                exc = _coconut_match_set_name_exc  #938 (line in Coconut source)

                if verbose > 0:  #939 (line in Coconut source)
                    print("".join(_traceback.format_exception(type(exc), exc, exc.__traceback__)), file=_sys.stderr, end="")  #940 (line in Coconut source)
                run(status(status500))  #941 (line in Coconut source)
                return True  #942 (line in Coconut source)



        if _coconut_match_check_11 is False:  #920 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _recover:', _coconut_match_args, _coconut_match_kwargs)  #920 (line in Coconut source)




@_coconut_tco  #945 (line in Coconut source)
def _try_route(verbose: int, req: Request, body_: _Body, route: _Route) -> _coconut.typing.Optional[Response]:  #945 (line in Coconut source)
    """What a route answers, if it's for this request, and doesn't leave it to the next."""  #946 (line in Coconut source)
    if route.method is not None and renderStdMethod(route.method) != req.requestMethod:  #947 (line in Coconut source)
        return None  #948 (line in Coconut source)
    _coconut_case_match_to_2 = _match_route(route.pattern, req)  #949 (line in Coconut source)
    _coconut_case_match_check_2 = False  # type: _coconut.bool  #950 (line in Coconut source)
    if TYPE_CHECKING:  #950 (line in Coconut source)
        _coconut_case_match_to_2_orig = _coconut_case_match_to_2  #950 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_2, Nothing):  #950 (line in Coconut source)
        _coconut_match_temp_62 = _coconut_match_fields(_coconut_case_match_to_2, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #950 (line in Coconut source)
        if _coconut_match_temp_62 is not None:  #950 (line in Coconut source)
            _coconut_case_match_check_2 = True  #950 (line in Coconut source)
    if _coconut_case_match_check_2 is True:  #950 (line in Coconut source)
        return None  #951 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #952 (line in Coconut source)
        if TYPE_CHECKING:  #952 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #952 (line in Coconut source)
            _coconut_match_set_name_params = _coconut_sentinel  #952 (line in Coconut source)
            params = _coconut_sentinel  #952 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, Just):  #952 (line in Coconut source)
            _coconut_match_temp_63 = _coconut_match_fields(_coconut_case_match_to_2, Just, 'Just', 1)  # type: _coconut_matched_fields  #952 (line in Coconut source)
            if _coconut_match_temp_63 is not None:  #952 (line in Coconut source)
                _coconut_match_set_name_params = _coconut_match_temp_63[0]  #952 (line in Coconut source)
                _coconut_case_match_check_2 = True  #952 (line in Coconut source)
        if _coconut_case_match_check_2:  #952 (line in Coconut source)
            params = _coconut_match_set_name_params  #952 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #952 (line in Coconut source)
            body_.limit = route.limit  # NOQA (as each route can have its own)  #953 (line in Coconut source)
            query = [(_decode(name), maybe("", _decode, value)) for name, value in req.queryString]  #954 (line in Coconut source)
            ref = unIO(newIORef(_ScottyResponse()))  #955 (line in Coconut source)
            env = ActionEnv(req, params, query, body_, ref)  #956 (line in Coconut source)
            answered = _is_answered(route.handler, verbose, lambda action: unIO(runReaderT(action, env)), route.action)  #957 (line in Coconut source)
            if answered:  #958 (line in Coconut source)
                return _coconut_tail_call_of(_make_response)(unIO(readIORef(ref)))  #958 (line in Coconut source)
            return None  #958 (line in Coconut source)


    if _coconut_case_match_check_2 is False:  #949 (line in Coconut source)
        if TYPE_CHECKING:  #949 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #949 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_2, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing) or _coconut.isinstance(_coconut_case_match_to_2, _coconut.unhandled_data_type(Just, 1)[0] or Just):  #949 (line in Coconut source)
                _coconut.match_already_handled()  #949 (line in Coconut source)
            else:  #949 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_2)  #949 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_2)  #949 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_try_route)  #945 (line in Coconut source)


def _find_response(verbose: int, routes: _coconut.typing.Sequence[_Route], req: Request) -> Response:  #961 (line in Coconut source)
    return next((found for found in map(_coconut_partial(_try_route, verbose, req, _Body(req)), routes) if found is not None), _not_found)  #962 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_find_response)  #961 (line in Coconut source)


_not_found: Response = responseLBS(status404, [("Content-Type", "text/html"),], b"<h1>404: File Not Found!</h1>")  #965 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #965 (line in Coconut source)


def _application(verbose: int, state: ScottyState) -> Application:  #968 (line in Coconut source)
    return reduce(lambda app, added: added(app), reversed(state.middlewares), lambda req, respond:  #969 (line in Coconut source)
        ((bind)(IO(lambda: _find_response(verbose, state.routes, req)), respond)))  #970 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_application)  #968 (line in Coconut source)


@_coconut_tco  #974 (line in Coconut source)
def scottyApp(defs: ScottyM[T.Any]) -> IO[Application]:  #974 (line in Coconut source)
    """
    scottyApp :: ScottyM () -> IO Application
    -- to run some other way, or to test (see Test.Hspec.Wai)
    """  #978 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _application(1, execState(defs, defaultScottyState)))  #979 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(scottyApp)  #974 (line in Coconut source)


@_coconut_tco  #982 (line in Coconut source)
def _start(opts: Options, defs: ScottyM[T.Any], run: _coconut.typing.Callable[[Application], IO[Unit]]) -> IO[Unit]:  #982 (line in Coconut source)
    app = _application(opts.verbose, execState(defs, defaultScottyState))  #983 (line in Coconut source)
    banner = f"Setting phasers to stun... (port {getPort(opts.settings)}) (ctrl-c to quit)"  #984 (line in Coconut source)
    return _coconut_tail_call_of((bind))((putStrLn(banner) if opts.verbose > 0 else IO.__pure__(())), (lambda _: run(app)))  #985 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_start)  #982 (line in Coconut source)


@_coconut_tco  #988 (line in Coconut source)
def scottyOpts(opts: Options, defs: ScottyM[T.Any]) -> IO[Unit]:  #988 (line in Coconut source)
    """
    scottyOpts :: Options -> ScottyM () -> IO ()
    """  #991 (line in Coconut source)
    return _coconut_tail_call_of(_start)(opts, defs, _coconut_partial(runSettings, opts.settings))  #992 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(scottyOpts)  #988 (line in Coconut source)


@_coconut_tco  #995 (line in Coconut source)
def scottySocket(opts: Options, sock: T.Any, defs: ScottyM[T.Any]) -> IO[Unit]:  #995 (line in Coconut source)
    """
    scottySocket :: Options -> Socket -> ScottyM () -> IO ()
    """  #998 (line in Coconut source)
    return _coconut_tail_call_of(_start)(opts, defs, _coconut_partial(runSettingsSocket, opts.settings, sock))  #999 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(scottySocket)  #995 (line in Coconut source)


@_coconut_tco  #1002 (line in Coconut source)
def scotty(port: Port, defs: ScottyM[T.Any]) -> IO[Unit]:  #1002 (line in Coconut source)
    """
    scotty :: Port -> ScottyM () -> IO ()
    """  #1005 (line in Coconut source)
    return _coconut_tail_call_of(scottyOpts)(defaultOptions._replace(settings=setPort(port, defaultSettings)), defs)  #1006 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(scotty)  #1002 (line in Coconut source)


__all__ = [  #1009 (line in Coconut source)
    "catch",  #1010 (line in Coconut source)
    "raise_",  #1011 (line in Coconut source)
    "Content",  #1012 (line in Coconut source)
    "ActionEnv",  #1013 (line in Coconut source)
    "StatusError",  #1014 (line in Coconut source)
    "ScottyException",  #1015 (line in Coconut source)
    "RequestTooLarge",  #1016 (line in Coconut source)
    "MalformedJSON",  #1017 (line in Coconut source)
    "MalformedForm",  #1018 (line in Coconut source)
    "FailedToParseJSON",  #1019 (line in Coconut source)
    "PathParameterNotFound",  #1020 (line in Coconut source)
    "QueryParameterNotFound",  #1021 (line in Coconut source)
    "FormFieldNotFound",  #1022 (line in Coconut source)
    "FailedToParseParameter",  #1023 (line in Coconut source)
    "WaiRequestParseException",  #1024 (line in Coconut source)
    "throw",  #1025 (line in Coconut source)
    "raiseStatus",  #1026 (line in Coconut source)
    "next_",  #1027 (line in Coconut source)
    "finish",  #1028 (line in Coconut source)
    "redirect",  #1029 (line in Coconut source)
    "redirect300",  #1030 (line in Coconut source)
    "redirect301",  #1031 (line in Coconut source)
    "redirect302",  #1032 (line in Coconut source)
    "redirect303",  #1033 (line in Coconut source)
    "redirect304",  #1034 (line in Coconut source)
    "redirect307",  #1035 (line in Coconut source)
    "redirect308",  #1036 (line in Coconut source)
    "rescue",  #1037 (line in Coconut source)
    "liftAndCatchIO",  #1038 (line in Coconut source)
    "request",  #1039 (line in Coconut source)
    "header",  #1040 (line in Coconut source)
    "headers",  #1041 (line in Coconut source)
    "body",  #1042 (line in Coconut source)
    "bodyReader",  #1043 (line in Coconut source)
    "jsonData",  #1044 (line in Coconut source)
    "formData",  #1045 (line in Coconut source)
    "parseParam",  #1046 (line in Coconut source)
    "parseParamList",  #1047 (line in Coconut source)
    "pathParam",  #1048 (line in Coconut source)
    "queryParam",  #1049 (line in Coconut source)
    "formParam",  #1050 (line in Coconut source)
    "pathParamMaybe",  #1051 (line in Coconut source)
    "queryParamMaybe",  #1052 (line in Coconut source)
    "formParamMaybe",  #1053 (line in Coconut source)
    "captureParam",  #1054 (line in Coconut source)
    "captureParamMaybe",  #1055 (line in Coconut source)
    "pathParams",  #1056 (line in Coconut source)
    "captureParams",  #1057 (line in Coconut source)
    "queryParams",  #1058 (line in Coconut source)
    "formParams",  #1059 (line in Coconut source)
    "files",  #1060 (line in Coconut source)
    "filesOpts",  #1061 (line in Coconut source)
    "status",  #1062 (line in Coconut source)
    "addHeader",  #1063 (line in Coconut source)
    "setHeader",  #1064 (line in Coconut source)
    "text",  #1065 (line in Coconut source)
    "html",  #1066 (line in Coconut source)
    "json",  #1067 (line in Coconut source)
    "file",  #1068 (line in Coconut source)
    "stream",  #1069 (line in Coconut source)
    "raw",  #1070 (line in Coconut source)
    "nested",  #1071 (line in Coconut source)
    "getResponseStatus",  #1072 (line in Coconut source)
    "getResponseHeaders",  #1073 (line in Coconut source)
    "getResponseContent",  #1074 (line in Coconut source)
    "RoutePattern",  #1075 (line in Coconut source)
    "capture",  #1076 (line in Coconut source)
    "literal",  #1077 (line in Coconut source)
    "function",  #1078 (line in Coconut source)
    "regex",  #1079 (line in Coconut source)
    "ScottyState",  #1080 (line in Coconut source)
    "defaultScottyState",  #1081 (line in Coconut source)
    "middleware",  #1082 (line in Coconut source)
    "defaultHandler",  #1083 (line in Coconut source)
    "setMaxRequestBodySize",  #1084 (line in Coconut source)
    "addroute",  #1085 (line in Coconut source)
    "matchAny",  #1086 (line in Coconut source)
    "notFound",  #1087 (line in Coconut source)
    "get",  #1088 (line in Coconut source)
    "post",  #1089 (line in Coconut source)
    "put",  #1090 (line in Coconut source)
    "delete",  #1091 (line in Coconut source)
    "patch",  #1092 (line in Coconut source)
    "options",  #1093 (line in Coconut source)
    "Options",  #1094 (line in Coconut source)
    "defaultOptions",  #1095 (line in Coconut source)
    "scottyApp",  #1096 (line in Coconut source)
    "scottyOpts",  #1097 (line in Coconut source)
    "scottySocket",  #1098 (line in Coconut source)
    "scotty",  #1099 (line in Coconut source)
    "Param",  #1100 (line in Coconut source)
    "ActionM",  #1101 (line in Coconut source)
    "ScottyM",  #1102 (line in Coconut source)
    "ContentBuilder",  #1103 (line in Coconut source)
    "ContentFile",  #1104 (line in Coconut source)
    "ContentStream",  #1105 (line in Coconut source)
    "ContentResponse",  #1106 (line in Coconut source)
    "Capture",  #1107 (line in Coconut source)
    "Literal",  #1108 (line in Coconut source)
    "Function",  #1109 (line in Coconut source)
    "liftIO",  #1110 (line in Coconut source)
    "Handler"]  #1111 (line in Coconut source)
