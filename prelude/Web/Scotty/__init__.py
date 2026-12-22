#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xd631a3e7

# Compiled with Coconut version 3.4.0-post_dev20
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
_coconut_header_info = ('3.4.0-post_dev20', '39', True)
_coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
_coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.abspath(__file__))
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
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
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
from prelude.util import unalias  #101 (line in Coconut source)
import prelude.Data.Aeson as _Aeson  #102 (line in Coconut source)


#: type Param = (Text, Text)
if TYPE_CHECKING:  #106 (line in Coconut source)
    Param: _coconut.typing.TypeAlias = '(_coconut.typing.Tuple[str, str])'  #106 (line in Coconut source)
else:  #106 (line in Coconut source)
    Param = _coconut_type_alias('Param', '(_coconut.typing.Tuple[str, str])', _coconut.globals())  #106 (line in Coconut source)



# What a route's action has to work with:


class _coconut_union_Content(_coconut.union_base):  #112 (line in Coconut source)
    """
    data Content
        = ContentBuilder Builder | ContentFile FilePath | ContentStream StreamingBody | ContentResponse Response
    -- the body of a response, so far
    """  #117 (line in Coconut source)
    __slots__ = ()  #112 (line in Coconut source)
    if TYPE_CHECKING:  #112 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[ContentBuilder], _coconut.typing.Type[ContentFile], _coconut.typing.Type[ContentStream], _coconut.typing.Type[ContentResponse]], ...]]'  #112 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Content]]'  #112 (line in Coconut source)
    else:  #112 (line in Coconut source)
        _coconut_union_variants = ('ContentBuilder', 'ContentFile', 'ContentStream', 'ContentResponse')  #112 (line in Coconut source)
_coconut.class_named(_coconut_py_str('Content'))(_coconut_union_Content)  #112 (line in Coconut source)
class ContentBuilder(_coconut_union_Content, _coconut.typing.NamedTuple("ContentBuilder", [("builder", 'Builder')]), _coconut.union_variant):  #118 (line in Coconut source)
    __slots__ = ()  #118 (line in Coconut source)
    _coconut_is_data = True  #118 (line in Coconut source)
    __match_args__ = ('builder',)  #118 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #118 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #118 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #118 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #118 (line in Coconut source)
    def __eq__(self, other):  #118 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #118 (line in Coconut source)
    def __hash__(self):  #118 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #118 (line in Coconut source)
    if not TYPE_CHECKING:  #118 (line in Coconut source)
        builder: Builder  #118 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #118 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #118 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #118 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #118 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #118 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (builder,) = _coconut.data_field_getters(1)  #118 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #118 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('builder',))  #118 (line in Coconut source)
class ContentFile(_coconut_union_Content, _coconut.typing.NamedTuple("ContentFile", [("path", 'str')]), _coconut.union_variant):  #119 (line in Coconut source)
    __slots__ = ()  #119 (line in Coconut source)
    _coconut_is_data = True  #119 (line in Coconut source)
    __match_args__ = ('path',)  #119 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #119 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #119 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #119 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #119 (line in Coconut source)
    def __eq__(self, other):  #119 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #119 (line in Coconut source)
    def __hash__(self):  #119 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #119 (line in Coconut source)
    if not TYPE_CHECKING:  #119 (line in Coconut source)
        path: str  #119 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #119 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #119 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #119 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #119 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #119 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (path,) = _coconut.data_field_getters(1)  #119 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #119 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('path',))  #119 (line in Coconut source)
class ContentStream(_coconut_union_Content, _coconut.typing.NamedTuple("ContentStream", [("body", 'StreamingBody')]), _coconut.union_variant):  #120 (line in Coconut source)
    __slots__ = ()  #120 (line in Coconut source)
    _coconut_is_data = True  #120 (line in Coconut source)
    __match_args__ = ('body',)  #120 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #120 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #120 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #120 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #120 (line in Coconut source)
    def __eq__(self, other):  #120 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #120 (line in Coconut source)
    def __hash__(self):  #120 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #120 (line in Coconut source)
    if not TYPE_CHECKING:  #120 (line in Coconut source)
        body: StreamingBody  #120 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #120 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #120 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #120 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #120 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #120 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (body,) = _coconut.data_field_getters(1)  #120 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #120 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('body',))  #120 (line in Coconut source)
class ContentResponse(_coconut_union_Content, _coconut.typing.NamedTuple("ContentResponse", [("res", 'Response')]), _coconut.union_variant):  #121 (line in Coconut source)
    __slots__ = ()  #121 (line in Coconut source)
    _coconut_is_data = True  #121 (line in Coconut source)
    __match_args__ = ('res',)  #121 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #121 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #121 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #121 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #121 (line in Coconut source)
    def __eq__(self, other):  #121 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #121 (line in Coconut source)
    def __hash__(self):  #121 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #121 (line in Coconut source)
    if not TYPE_CHECKING:  #121 (line in Coconut source)
        res: Response  #121 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #121 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #121 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #121 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #121 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #121 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (res,) = _coconut.data_field_getters(1)  #121 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #121 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('res',))  #121 (line in Coconut source)


if TYPE_CHECKING:  #112 (line in Coconut source)
    Content = ContentBuilder | ContentFile | ContentStream | ContentResponse  #112 (line in Coconut source)
else:  #112 (line in Coconut source)
    _coconut_union_Content.__union_variants__ = (ContentBuilder, ContentFile, ContentStream, ContentResponse)  #112 (line in Coconut source)
    _coconut_union_Content.__union__ = _coconut_union_Content  #112 (line in Coconut source)
    Content = _coconut_union_Content  #112 (line in Coconut source)

class _ScottyResponse(_coconut.typing.NamedTuple("_ScottyResponse", [("srStatus", 'Status'), ("srHeaders", 'ResponseHeaders'), ("srContent", 'Content')])):  #124 (line in Coconut source)
    __slots__ = ()  #124 (line in Coconut source)
    _coconut_is_data = True  #124 (line in Coconut source)
    __match_args__ = ('srStatus', 'srHeaders', 'srContent')  #124 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #124 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #124 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #124 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #124 (line in Coconut source)
    def __eq__(self, other):  #124 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #124 (line in Coconut source)
    def __hash__(self):  #124 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #124 (line in Coconut source)
    if not TYPE_CHECKING:  #124 (line in Coconut source)
        srStatus: Status  #124 (line in Coconut source)
        srHeaders: ResponseHeaders  #124 (line in Coconut source)
        srContent: Content  #124 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #124 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #124 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #124 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #124 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #124 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (srStatus, srHeaders, srContent,) = _coconut.data_field_getters(3)  #124 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #124 (line in Coconut source)
    def __new__(cls,  #124 (line in Coconut source)
        srStatus: Status=status200,  #125 (line in Coconut source)
        srHeaders: ResponseHeaders=[],  #126 (line in Coconut source)
        srContent: Content=ContentBuilder(byteString(b""))):  #127 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (srStatus, srHeaders, srContent))  #124 (line in Coconut source)
    if not TYPE_CHECKING:  #124 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2]}  #124 (line in Coconut source)
        _field_defaults = {"srStatus": __new__.__defaults__[0], "srHeaders": __new__.__defaults__[1], "srContent": __new__.__defaults__[2]}  #124 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('srStatus', 'srHeaders', 'srContent'))  #124 (line in Coconut source)


class _Body():  #131 (line in Coconut source)
    """A request's body, which any number of routes can read, as long as they read all of it."""  #132 (line in Coconut source)
    __slots__ = ("request", "limit", "whole", "size")  #133 (line in Coconut source)

    def __init__(self, req: Request) -> None:  #135 (line in Coconut source)
        self.request = req  # NOQA (a body's state)  #136 (line in Coconut source)
        self.whole: _coconut.typing.Optional[bytes] = None  # NOQA (all of it, once it's been read)  #137 (line in Coconut source)
        self.size = 0  # NOQA (how much of it has been read)  #138 (line in Coconut source)
        self.limit = float("inf")  # NOQA (how big it can be)  #139 (line in Coconut source)


    def chunk(self) -> bytes:  #141 (line in Coconut source)
        """The next piece of it."""  #142 (line in Coconut source)
        if self.whole is not None:  #143 (line in Coconut source)
            raise RuntimeError("bodyReader: the body was read already")  #144 (line in Coconut source)
        piece = unIO(self.request.requestBody)  #145 (line in Coconut source)
        self.size += len(piece)  # NOQA (a body's state)  #146 (line in Coconut source)
        if self.size > self.limit:  #147 (line in Coconut source)
            raise RequestTooLarge()  #148 (line in Coconut source)
        return piece  #149 (line in Coconut source)


    @_coconut_tco  #151 (line in Coconut source)
    def read(self) -> bytes:  #151 (line in Coconut source)
        if self.whole is None:  #152 (line in Coconut source)
            self.whole = b"".join(iter(self.chunk, b""))  # NOQA (as above)  #153 (line in Coconut source)
        return _coconut_tail_call_of(T.cast)(bytes, self.whole)  #154 (line in Coconut source)


    @_coconut_tco  #156 (line in Coconut source)
    def again(self) -> Request:  #156 (line in Coconut source)
        """The request, with the body to be read from the start."""  #157 (line in Coconut source)
        pieces = iter([self.read(),])  #158 (line in Coconut source)
        return _coconut_tail_call_of(setRequestBodyChunks)(IO(lambda: next(pieces, b"")), self.request)  #159 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #159 (line in Coconut source)

class ActionEnv(_coconut.typing.NamedTuple("ActionEnv", [("envReq", 'Request'), ("envPathParams", '_coconut.typing.Sequence[Param]'), ("envQueryParams", '_coconut.typing.Sequence[Param]'), ("envBody", '_Body'), ("envResponse", 'IORef[_ScottyResponse]')])):  #162 (line in Coconut source)
    """What an action works with."""  #169 (line in Coconut source)


#: type ActionM = ActionT IO
#: -- what a route does: reads the request, and puts together a response
    __slots__ = ()  #162 (line in Coconut source)
    _coconut_is_data = True  #162 (line in Coconut source)
    __match_args__ = ('envReq', 'envPathParams', 'envQueryParams', 'envBody', 'envResponse')  #162 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #162 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #162 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #162 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #162 (line in Coconut source)
    def __eq__(self, other):  #162 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #162 (line in Coconut source)
    def __hash__(self):  #162 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #162 (line in Coconut source)
    if not TYPE_CHECKING:  #162 (line in Coconut source)
        envReq: Request  #162 (line in Coconut source)
        envPathParams: _coconut.typing.Sequence[Param]  #162 (line in Coconut source)
        envQueryParams: _coconut.typing.Sequence[Param]  #162 (line in Coconut source)
        envBody: _Body  #162 (line in Coconut source)
        envResponse: IORef[_ScottyResponse]  #162 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #162 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #162 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #162 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #162 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #162 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (envReq, envPathParams, envQueryParams, envBody, envResponse,) = _coconut.data_field_getters(5)  #162 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #162 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('envReq', 'envPathParams', 'envQueryParams', 'envBody', 'envResponse'))  #162 (line in Coconut source)

_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #174 (line in Coconut source)
if TYPE_CHECKING:  #174 (line in Coconut source)
    ActionM: _coconut.typing.TypeAlias = 'ReaderT[ActionEnv, IO, _coconut_typevar_A_0]'  #174 (line in Coconut source)
else:  #174 (line in Coconut source)
    ActionM = _coconut_type_alias('ActionM', 'ReaderT[ActionEnv, IO, _coconut_typevar_A_0]', _coconut.globals(), None, None, (_coconut_typevar_A_0,))  #174 (line in Coconut source)



# Exceptions:


class _ActionError(Exception):  #180 (line in Coconut source)
    """What next_, finish, and redirect throw."""  #181 (line in Coconut source)


class _Next(_ActionError):  #184 (line in Coconut source)
    """Go on to the next route."""  #185 (line in Coconut source)


class _Finish(_ActionError):  #188 (line in Coconut source)
    """Leave the response as it is."""  #189 (line in Coconut source)


class _Redirect(_ActionError):  #192 (line in Coconut source)
    """Go somewhere else."""  #193 (line in Coconut source)


class StatusError(Exception):  #196 (line in Coconut source)
    """
    data StatusError = StatusError Status Text
    -- what raiseStatus throws
    """  #200 (line in Coconut source)

    def __init__(self, status: Status, message: str) -> None:  #202 (line in Coconut source)
        super().__init__(status, message)  #203 (line in Coconut source)
        self.status = status  # NOQA (an exception's fields)  #204 (line in Coconut source)
        self.message = message  # NOQA (an exception's fields)  #205 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  # NOQA (an exception's fields)  #205 (line in Coconut source)

class ScottyException(Exception):  #208 (line in Coconut source)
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
    """  #221 (line in Coconut source)

    def _response(self) -> (_coconut.typing.Tuple[Status, bytes]):  #223 (line in Coconut source)
        return (status400, str(self).encode())  #223 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #223 (line in Coconut source)

class RequestTooLarge(ScottyException):  #226 (line in Coconut source)
    """RequestTooLarge :: ScottyException"""  #227 (line in Coconut source)

    def __str__(self) -> str:  #229 (line in Coconut source)
        return "Request body is too large"  #229 (line in Coconut source)


    def _response(self) -> (_coconut.typing.Tuple[Status, bytes]):  #231 (line in Coconut source)
        return (status413, str(self).encode())  #231 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #231 (line in Coconut source)

class MalformedJSON(ScottyException):  #234 (line in Coconut source)
    """MalformedJSON :: ByteString -> Text -> ScottyException"""  #235 (line in Coconut source)

    def __str__(self) -> str:  #237 (line in Coconut source)
        return ("jsonData: malformed\nBody: {_coconut_format_0}\nError: {_coconut_format_1}\n".format(_coconut_format_0=(self.args[0].decode('utf-8', 'replace')), _coconut_format_1=(self.args[1])))  #238 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #237 (line in Coconut source)

class MalformedForm(ScottyException):  #242 (line in Coconut source)
    """MalformedForm :: Text -> ScottyException"""  #243 (line in Coconut source)

    def __str__(self) -> str:  #245 (line in Coconut source)
        return "formData: malformed\nError: {_coconut_format_0}\n".format(_coconut_format_0=(self.args[0]))  #245 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #245 (line in Coconut source)

class FailedToParseJSON(ScottyException):  #248 (line in Coconut source)
    """FailedToParseJSON :: ByteString -> Text -> ScottyException"""  #249 (line in Coconut source)

    def __str__(self) -> str:  #251 (line in Coconut source)
        return ("jsonData: failed to parse\nBody: {_coconut_format_0}\nError: {_coconut_format_1}\n".format(_coconut_format_0=(self.args[0].decode('utf-8', 'replace')), _coconut_format_1=(self.args[1])))  #252 (line in Coconut source)


    def _response(self) -> (_coconut.typing.Tuple[Status, bytes]):  #255 (line in Coconut source)
        return (status422, str(self).encode())  #255 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #255 (line in Coconut source)

class PathParameterNotFound(ScottyException):  #258 (line in Coconut source)
    """PathParameterNotFound :: Text -> ScottyException"""  #259 (line in Coconut source)

    def __str__(self) -> str:  #261 (line in Coconut source)
        return "Path parameter {_coconut_format_0} not found".format(_coconut_format_0=(self.args[0]))  #261 (line in Coconut source)


    def _response(self) -> (_coconut.typing.Tuple[Status, bytes]):  #263 (line in Coconut source)
        return (status500, str(self).encode())  #263 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #263 (line in Coconut source)

class QueryParameterNotFound(ScottyException):  #266 (line in Coconut source)
    """QueryParameterNotFound :: Text -> ScottyException"""  #267 (line in Coconut source)

    def __str__(self) -> str:  #269 (line in Coconut source)
        return "Query parameter {_coconut_format_0} not found".format(_coconut_format_0=(self.args[0]))  #269 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #269 (line in Coconut source)

class FormFieldNotFound(ScottyException):  #272 (line in Coconut source)
    """FormFieldNotFound :: Text -> ScottyException"""  #273 (line in Coconut source)

    def __str__(self) -> str:  #275 (line in Coconut source)
        return "Form field {_coconut_format_0} not found".format(_coconut_format_0=(self.args[0]))  #275 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #275 (line in Coconut source)

class FailedToParseParameter(ScottyException):  #278 (line in Coconut source)
    """FailedToParseParameter :: Text -> Text -> Text -> ScottyException"""  #279 (line in Coconut source)

    def __str__(self) -> str:  #281 (line in Coconut source)
        return "Failed to parse parameter {_coconut_format_0} {_coconut_format_1} : {_coconut_format_2}".format(_coconut_format_0=(self.args[0]), _coconut_format_1=(self.args[1]), _coconut_format_2=(self.args[2]))  #281 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #281 (line in Coconut source)

class WaiRequestParseException(ScottyException):  #284 (line in Coconut source)
    """WaiRequestParseException :: RequestParseException -> ScottyException"""  #285 (line in Coconut source)

    def __str__(self) -> str:  #287 (line in Coconut source)
        return "wai-extra Exception: {_coconut_format_0}".format(_coconut_format_0=(self.args[0]))  #287 (line in Coconut source)


    def _response(self) -> (_coconut.typing.Tuple[Status, bytes]):  #289 (line in Coconut source)
        return (status413, str(self).encode())  #289 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #289 (line in Coconut source)

@_coconut_tco  #292 (line in Coconut source)
def throw(exc: BaseException) -> ActionM[T.Any]:  #292 (line in Coconut source)
    """
    throw :: Exception e => e -> ActionM a
    """  #295 (line in Coconut source)
    return _coconut_tail_call_of(liftIO)(throwIO(exc))  #296 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(throw)  #292 (line in Coconut source)


@_coconut_tco  #299 (line in Coconut source)
def raiseStatus(code: Status, message: str) -> ActionM[T.Any]:  #299 (line in Coconut source)
    """
    raiseStatus :: Status -> Text -> ActionM a
    """  #302 (line in Coconut source)
    return _coconut_tail_call_of(throw)(StatusError(code, message))  #303 (line in Coconut source)


#: raise :: Text -> ActionM a
#: -- raiseStatus(status500)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(raiseStatus)  #299 (line in Coconut source)


raise_: _coconut.typing.Callable[[str], ActionM[T.Any]] = _coconut_partial(raiseStatus, status500)  #308 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #308 (line in Coconut source)

#: next :: ActionM ()
#: -- gives up on this route, and goes on to the next one that matches
next_: ActionM[T.Any] = liftIO(IO(lambda: _raise(_Next())))  #312 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #312 (line in Coconut source)

#: finish :: ActionM a
#: -- stops here, with the response as it is
finish: ActionM[T.Any] = liftIO(IO(lambda: _raise(_Finish())))  #316 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #316 (line in Coconut source)


def _raise(exc: Exception) -> T.Any:  #319 (line in Coconut source)
    raise exc  #320 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_raise)  #319 (line in Coconut source)


@_coconut_tco  #323 (line in Coconut source)
def redirect(url: str) -> ActionM[T.Any]:  #323 (line in Coconut source)
    """
    redirect :: Text -> ActionM a
    -- redirect302
    """  #327 (line in Coconut source)
    return _coconut_tail_call_of(redirect302)(url)  #328 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(redirect)  #323 (line in Coconut source)


def _redirecting(status: Status) -> _coconut.typing.Callable[[str], ActionM[T.Any]]:  #331 (line in Coconut source)
    return lambda url: throw(_Redirect(status, url))  #331 (line in Coconut source)


#: redirect300, redirect301, redirect302, redirect303, redirect304, redirect307, redirect308 :: Text -> ActionM a
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_redirecting)  #331 (line in Coconut source)


redirect300 = _redirecting(status300)  #335 (line in Coconut source)
redirect301 = _redirecting(status301)  #336 (line in Coconut source)
redirect302 = _redirecting(status302)  #337 (line in Coconut source)
redirect303 = _redirecting(status303)  #338 (line in Coconut source)
redirect304 = _redirecting(status304)  #339 (line in Coconut source)
redirect307 = _redirecting(status307)  #340 (line in Coconut source)
redirect308 = _redirecting(status308)  #341 (line in Coconut source)


#: rescue :: Exception e => ActionM a -> (e -> ActionM a) -> ActionM a
rescue = catch  #345 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #348 (line in Coconut source)

@_coconut_tco  #348 (line in Coconut source)
def liftAndCatchIO(action: IO[_coconut_typevar_A_1]) -> ActionM[_coconut_typevar_A_1]:  #348 (line in Coconut source)
    """
    liftAndCatchIO :: IO a -> ActionM a
    """  #351 (line in Coconut source)
    return _coconut_tail_call_of(liftIO)(action)  #352 (line in Coconut source)


# The request:

#: request :: ActionM Request
if not TYPE_CHECKING: _coconut_lazy_annotate_def(liftAndCatchIO)  #348 (line in Coconut source)


request: ActionM[Request] = asks(((lambda _coconut_obj: _coconut_obj.envReq) if TYPE_CHECKING else _coconut.operator.attrgetter("envReq")))  #358 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #358 (line in Coconut source)


@_coconut_tco  #361 (line in Coconut source)
def header(name: str) -> ActionM[Maybe[str]]:  #361 (line in Coconut source)
    """
    header :: Text -> ActionM (Maybe Text)
    """  #364 (line in Coconut source)
    return _coconut_tail_call_of(asks)(lambda env: fmap(_decode, lookup(_header_name(name), env.envReq.requestHeaders)))  #365 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(header)  #361 (line in Coconut source)


@_coconut_tco  #368 (line in Coconut source)
def _decode(s: bytes) -> str:  #368 (line in Coconut source)
    return _coconut_tail_call_of(s.decode)("utf-8", "replace")  #368 (line in Coconut source)


#: headers :: ActionM [(Text, Text)]
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_decode)  #368 (line in Coconut source)


headers: ActionM[_coconut.typing.Sequence[(_coconut.typing.Tuple[str, str])]] = asks(lambda env: [  #372 (line in Coconut source)
    (_decode(name.original), _decode(value)) for name, value in env.envReq.requestHeaders])  #373 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #372 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #377 (line in Coconut source)

@_coconut_tco  #377 (line in Coconut source)
def _with_body(func: _coconut.typing.Callable[[_Body], _coconut_typevar_A_2]) -> ActionM[_coconut_typevar_A_2]:  #377 (line in Coconut source)
    def _coconut_lambda_0(env: ActionEnv):  #378 (line in Coconut source)
        return env.envBody  #378 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_0, None, {"ActionEnv": lambda: ActionEnv})  #378 (line in Coconut source)



    return _coconut_tail_call_of((bind))(asks(_coconut_lambda_0), (lambda found: liftIO(IO(lambda: func(found)))))  #378 (line in Coconut source)


#: body :: ActionM ByteString
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_body)  #377 (line in Coconut source)


body: ActionM[bytes] = _with_body(((lambda _coconut_obj: _coconut_obj.read()) if TYPE_CHECKING else _coconut.operator.methodcaller("read")))  #382 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #382 (line in Coconut source)

#: bodyReader :: ActionM (IO ByteString)
#: -- the body a piece at a time, with b"" at the end
bodyReader: ActionM[IO[bytes]] = asks(lambda env: IO(env.envBody.chunk))  #386 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #386 (line in Coconut source)


@_coconut_tco  #389 (line in Coconut source)
def jsonData(tp: T.Any=_Aeson.Value) -> ActionM[T.Any]:  #389 (line in Coconut source)
    """
    jsonData :: FromJSON a => ActionM a
    -- the body, as JSON for a type
    """  #393 (line in Coconut source)
    return _coconut_tail_call_of((bind))(body, (lambda contents: liftIO(IO(lambda: _parse_json(tp, contents)))))  #394 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(jsonData)  #389 (line in Coconut source)


def _parse_json(tp: T.Any, contents: bytes) -> T.Any:  #397 (line in Coconut source)
    if not contents:  #398 (line in Coconut source)
        raise MalformedJSON(contents, "no data")  #399 (line in Coconut source)
    value = either(lambda reason: _raise(MalformedJSON(contents, reason)), ident, eitherDecode(_Aeson.Value, contents))  #400 (line in Coconut source)
    _coconut_case_match_to_0 = fromJSON(tp, value)  #401 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #402 (line in Coconut source)
    if TYPE_CHECKING:  #402 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #402 (line in Coconut source)
        _coconut_match_set_name_x = _coconut_sentinel  #402 (line in Coconut source)
        x = _coconut_sentinel  #402 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Success):  #402 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, Success, 'Success', 1)  #402 (line in Coconut source)
        if _coconut_match_temp_0 is not None:  #402 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_match_temp_0[0]  #402 (line in Coconut source)
            _coconut_case_match_check_0 = True  #402 (line in Coconut source)
    if _coconut_case_match_check_0:  #402 (line in Coconut source)
        x = _coconut_match_set_name_x  #402 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #402 (line in Coconut source)
        return x  #403 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #404 (line in Coconut source)
        if TYPE_CHECKING:  #404 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #404 (line in Coconut source)
            _coconut_match_set_name_reason = _coconut_sentinel  #404 (line in Coconut source)
            reason = _coconut_sentinel  #404 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Error):  #404 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_match_fields(_coconut_case_match_to_0, Error, 'Error', 1)  #404 (line in Coconut source)
            if _coconut_match_temp_1 is not None:  #404 (line in Coconut source)
                _coconut_match_set_name_reason = _coconut_match_temp_1[0]  #404 (line in Coconut source)
                _coconut_case_match_check_0 = True  #404 (line in Coconut source)
        if _coconut_case_match_check_0:  #404 (line in Coconut source)
            reason = _coconut_match_set_name_reason  #404 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #404 (line in Coconut source)
            raise FailedToParseJSON(contents, reason)  #405 (line in Coconut source)


# Parameters:


    if _coconut_case_match_check_0 is False:  #401 (line in Coconut source)
        if TYPE_CHECKING:  #401 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #401 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, Success) or _coconut.isinstance(_coconut_case_match_to_0, Error):  #401 (line in Coconut source)
                _coconut.match_already_handled()  #401 (line in Coconut source)
            else:  #401 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_0)  #401 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #401 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parse_json)  #397 (line in Coconut source)


if TYPE_CHECKING:  #411 (line in Coconut source)
    @_coconut_tco  #411 (line in Coconut source)
    def parseParam(tp: T.Any, s: str) -> Either[str, T.Any]:  #411 (line in Coconut source)
        """
    parseParam :: Parsable a => Text -> Either Text a
    -- given the type. It's defined for your own types by a static method,
    --  __parseParam__, or else is what read does.
    """  #411 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #411 (line in Coconut source)
else:  #411 (line in Coconut source)
    @_coconut_tco  #411 (line in Coconut source)
    @_coconut_match_params('0 tp, s', {"tp": 'T.Any', "s": 'str', "return": 'Either[str, T.Any]'})  #416 (line in Coconut source)
    def parseParam(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #411 (line in Coconut source)
        """
    parseParam :: Parsable a => Text -> Either Text a
    -- given the type. It's defined for your own types by a static method,
    --  __parseParam__, or else is what read does.
    """  #411 (line in Coconut source)
        def _coconut_mock_0(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #411 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #411 (line in Coconut source)
        while True:  #411 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  #411 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #411 (line in Coconut source)

            if TYPE_CHECKING:  #411 (line in Coconut source)
                _coconut_match_args_orig = _coconut_match_args  #411 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #411 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #411 (line in Coconut source)
            if not _coconut_match_check_0:  #418 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #418 (line in Coconut source)
                if TYPE_CHECKING:  #418 (line in Coconut source)
                    _coconut_match_set_name_tp = _coconut_sentinel  #418 (line in Coconut source)
                    _coconut_match_set_name_s = _coconut_sentinel  #418 (line in Coconut source)
                    tp = _coconut_sentinel  #418 (line in Coconut source)
                    s = _coconut_sentinel  #418 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("tp" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("s" in _coconut_match_kwargs)):  #418 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tp")  #418 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("s")  #418 (line in Coconut source)
                    _coconut_match_set_name_tp = _coconut_match_temp_2  #418 (line in Coconut source)
                    _coconut_match_set_name_s = _coconut_match_temp_3  #418 (line in Coconut source)
                    if not _coconut_match_kwargs:  #418 (line in Coconut source)
                        _coconut_match_check_0 = True  #418 (line in Coconut source)
                if _coconut_match_check_0:  #418 (line in Coconut source)
                    tp = _coconut_match_set_name_tp  #418 (line in Coconut source)
                    s = _coconut_match_set_name_s  #418 (line in Coconut source)
                    if unalias(tp) is not tp:  #418 (line in Coconut source)

                        try:  #418 (line in Coconut source)
                            _coconut_tre_check_0 = parseParam is _coconut_recursive_func_0  #418 (line in Coconut source)
                        except _coconut.NameError:  #418 (line in Coconut source)
                            _coconut_tre_check_0 = False  #418 (line in Coconut source)
                        if _coconut_tre_check_0:  #418 (line in Coconut source)
                            (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(unalias(tp), s)  #418 (line in Coconut source)
                            continue  #418 (line in Coconut source)
                        else:  #418 (line in Coconut source)
                            return _coconut_tail_call_of(parseParam)(unalias(tp), s)  #418 (line in Coconut source)

                    else:  #418 (line in Coconut source)
                        _coconut_match_check_0 = False  #418 (line in Coconut source)

            if not _coconut_match_check_0:  #419 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #419 (line in Coconut source)
                if TYPE_CHECKING:  #419 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #419 (line in Coconut source)
                    _coconut_match_set_name_tp = _coconut_sentinel  #419 (line in Coconut source)
                    _coconut_match_set_name_s = _coconut_sentinel  #419 (line in Coconut source)
                    tp = _coconut_sentinel  #419 (line in Coconut source)
                    s = _coconut_sentinel  #419 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("tp" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("s" in _coconut_match_kwargs)):  #419 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tp")  #419 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("s")  #419 (line in Coconut source)
                    if (defines)(_coconut_match_temp_4, "__parseParam__"):  #419 (line in Coconut source)
                        _coconut_match_set_name_tp = _coconut_match_temp_4  #419 (line in Coconut source)
                        _coconut_match_set_name_s = _coconut_match_temp_5  #419 (line in Coconut source)
                        if not _coconut_match_kwargs:  #419 (line in Coconut source)
                            _coconut_match_check_0 = True  #419 (line in Coconut source)
                if _coconut_match_check_0:  #419 (line in Coconut source)
                    tp = _coconut_match_set_name_tp  #419 (line in Coconut source)
                    s = _coconut_match_set_name_s  #419 (line in Coconut source)

                    return _coconut_tail_call_of(method(tp, "__parseParam__"))(s)  #419 (line in Coconut source)

            if not _coconut_match_check_0:  #420 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #420 (line in Coconut source)
                if TYPE_CHECKING:  #420 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #420 (line in Coconut source)
                    _coconut_match_set_name_s = _coconut_sentinel  #420 (line in Coconut source)
                    s = _coconut_sentinel  #420 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("s" in _coconut_match_kwargs)):  #420 (line in Coconut source)
                    if _coconut_match_args[0] == str:  #420 (line in Coconut source)
                        _coconut_match_temp_6 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("s")  #420 (line in Coconut source)
                        _coconut_match_set_name_s = _coconut_match_temp_6  #420 (line in Coconut source)
                        if not _coconut_match_kwargs:  #420 (line in Coconut source)
                            _coconut_match_check_0 = True  #420 (line in Coconut source)
                if _coconut_match_check_0:  #420 (line in Coconut source)
                    s = _coconut_match_set_name_s  #420 (line in Coconut source)

                    return _coconut_tail_call_of(Right)(s)  #420 (line in Coconut source)

            if not _coconut_match_check_0:  #421 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #421 (line in Coconut source)
                if TYPE_CHECKING:  #421 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #421 (line in Coconut source)
                    _coconut_match_set_name_s = _coconut_sentinel  #421 (line in Coconut source)
                    s = _coconut_sentinel  #421 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("s" in _coconut_match_kwargs)):  #421 (line in Coconut source)
                    if _coconut_match_args[0] == bytes:  #421 (line in Coconut source)
                        _coconut_match_temp_7 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("s")  #421 (line in Coconut source)
                        _coconut_match_set_name_s = _coconut_match_temp_7  #421 (line in Coconut source)
                        if not _coconut_match_kwargs:  #421 (line in Coconut source)
                            _coconut_match_check_0 = True  #421 (line in Coconut source)
                if _coconut_match_check_0:  #421 (line in Coconut source)
                    s = _coconut_match_set_name_s  #421 (line in Coconut source)

                    return _coconut_tail_call_of(Right)(s.encode())  #421 (line in Coconut source)

            if not _coconut_match_check_0:  #422 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #422 (line in Coconut source)
                if TYPE_CHECKING:  #422 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #422 (line in Coconut source)
                    _coconut_match_set_name_s = _coconut_sentinel  #422 (line in Coconut source)
                    s = _coconut_sentinel  #422 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("s" in _coconut_match_kwargs)):  #422 (line in Coconut source)
                    if _coconut_match_args[0] == bool:  #422 (line in Coconut source)
                        _coconut_match_temp_8 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("s")  #422 (line in Coconut source)
                        _coconut_match_set_name_s = _coconut_match_temp_8  #422 (line in Coconut source)
                        if not _coconut_match_kwargs:  #422 (line in Coconut source)
                            _coconut_match_check_0 = True  #422 (line in Coconut source)
                if _coconut_match_check_0:  #422 (line in Coconut source)
                    s = _coconut_match_set_name_s  #422 (line in Coconut source)

                    return _coconut_tail_call_of(_parse_bool)(s.lower())  #422 (line in Coconut source)

            if not _coconut_match_check_0:  #423 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #423 (line in Coconut source)
                if TYPE_CHECKING:  #423 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #423 (line in Coconut source)
                    _coconut_match_set_name_s = _coconut_sentinel  #423 (line in Coconut source)
                    s = _coconut_sentinel  #423 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("s" in _coconut_match_kwargs)):  #423 (line in Coconut source)
                    if _coconut_match_args[0] == int:  #423 (line in Coconut source)
                        _coconut_match_temp_9 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("s")  #423 (line in Coconut source)
                        _coconut_match_set_name_s = _coconut_match_temp_9  #423 (line in Coconut source)
                        if not _coconut_match_kwargs:  #423 (line in Coconut source)
                            _coconut_match_check_0 = True  #423 (line in Coconut source)
                if _coconut_match_check_0:  #423 (line in Coconut source)
                    s = _coconut_match_set_name_s  #423 (line in Coconut source)

                    if _INTEGER.fullmatch(s):  #423 (line in Coconut source)
                        return _coconut_tail_call_of(Right)(int(s))  #423 (line in Coconut source)
                    return _no_parse  #423 (line in Coconut source)

            if not _coconut_match_check_0:  #424 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #424 (line in Coconut source)
                if TYPE_CHECKING:  #424 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #424 (line in Coconut source)
                    _coconut_match_set_name_s = _coconut_sentinel  #424 (line in Coconut source)
                    s = _coconut_sentinel  #424 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("s" in _coconut_match_kwargs)):  #424 (line in Coconut source)
                    if _coconut_match_args[0] == float:  #424 (line in Coconut source)
                        _coconut_match_temp_10 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("s")  #424 (line in Coconut source)
                        _coconut_match_set_name_s = _coconut_match_temp_10  #424 (line in Coconut source)
                        if not _coconut_match_kwargs:  #424 (line in Coconut source)
                            _coconut_match_check_0 = True  #424 (line in Coconut source)
                if _coconut_match_check_0:  #424 (line in Coconut source)
                    s = _coconut_match_set_name_s  #424 (line in Coconut source)

                    if _NUMBER.fullmatch(s):  #424 (line in Coconut source)
                        return _coconut_tail_call_of(Right)(float(s))  #424 (line in Coconut source)
                    return _no_parse  #424 (line in Coconut source)

            if not _coconut_match_check_0:  #425 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #425 (line in Coconut source)
                if TYPE_CHECKING:  #425 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #425 (line in Coconut source)
                    _coconut_match_set_name_tp = _coconut_sentinel  #425 (line in Coconut source)
                    _coconut_match_set_name_s = _coconut_sentinel  #425 (line in Coconut source)
                    tp = _coconut_sentinel  #425 (line in Coconut source)
                    s = _coconut_sentinel  #425 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("tp" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("s" in _coconut_match_kwargs)):  #425 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tp")  #425 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("s")  #425 (line in Coconut source)
                    _coconut_match_set_name_tp = _coconut_match_temp_11  #425 (line in Coconut source)
                    _coconut_match_set_name_s = _coconut_match_temp_12  #425 (line in Coconut source)
                    if not _coconut_match_kwargs:  #425 (line in Coconut source)
                        _coconut_match_check_0 = True  #425 (line in Coconut source)
                if _coconut_match_check_0:  #425 (line in Coconut source)
                    tp = _coconut_match_set_name_tp  #425 (line in Coconut source)
                    s = _coconut_match_set_name_s  #425 (line in Coconut source)
                    if T.get_origin(tp) in _LISTS:  #425 (line in Coconut source)

                        return _coconut_tail_call_of(parseParamList)(T.get_args(tp)[0], s)  #425 (line in Coconut source)
                    else:  #425 (line in Coconut source)
                        _coconut_match_check_0 = False  #425 (line in Coconut source)

            if not _coconut_match_check_0:  #426 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #426 (line in Coconut source)
                if TYPE_CHECKING:  #426 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #426 (line in Coconut source)
                    _coconut_match_set_name_tp = _coconut_sentinel  #426 (line in Coconut source)
                    _coconut_match_set_name_s = _coconut_sentinel  #426 (line in Coconut source)
                    tp = _coconut_sentinel  #426 (line in Coconut source)
                    s = _coconut_sentinel  #426 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("tp" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("s" in _coconut_match_kwargs)):  #426 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tp")  #426 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("s")  #426 (line in Coconut source)
                    _coconut_match_set_name_tp = _coconut_match_temp_13  #426 (line in Coconut source)
                    _coconut_match_set_name_s = _coconut_match_temp_14  #426 (line in Coconut source)
                    if not _coconut_match_kwargs:  #426 (line in Coconut source)
                        _coconut_match_check_0 = True  #426 (line in Coconut source)
                if _coconut_match_check_0:  #426 (line in Coconut source)
                    tp = _coconut_match_set_name_tp  #426 (line in Coconut source)
                    s = _coconut_match_set_name_s  #426 (line in Coconut source)

                    return _coconut_tail_call_of(readEither)(s, tp)  #426 (line in Coconut source)



            if _coconut_match_check_0 is False:  #411 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def parseParam:', _coconut_match_args)  #411 (line in Coconut source)
            return None  #411 (line in Coconut source)

    _coconut_recursive_func_0 = parseParam  #411 (line in Coconut source)



_no_parse: Either[str, T.Any] = Left("readEither: no parse")  #429 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #429 (line in Coconut source)
_INTEGER = _re.compile("-?[0-9]+", _re.ASCII)  #430 (line in Coconut source)
_NUMBER = _re.compile(r"-?[0-9]+(\.[0-9]+)?([eE][-+]?[0-9]+)?", _re.ASCII)  #431 (line in Coconut source)
_LISTS = (T.get_origin(T.Sequence[int]), list)  #432 (line in Coconut source)


if TYPE_CHECKING:  #435 (line in Coconut source)
    @_coconut_tco  #435 (line in Coconut source)
    def _parse_bool(s: str) -> Either[str, bool]:  #435 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #435 (line in Coconut source)
else:  #435 (line in Coconut source)
    @_coconut_tco  #435 (line in Coconut source)
    @_coconut_match_params('1 s', {"s": 'str', "return": 'Either[str, bool]'})  #436 (line in Coconut source)
    def _parse_bool(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #435 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #435 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #435 (line in Coconut source)

        if TYPE_CHECKING:  #435 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #435 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #435 (line in Coconut source)
        if not _coconut_match_check_1:  #437 (line in Coconut source)
            if _coconut_match_args_len == 1:  #437 (line in Coconut source)
                if _coconut_match_args[0] == "true":  #437 (line in Coconut source)
                    if not _coconut_match_kwargs:  #437 (line in Coconut source)
                        _coconut_match_check_1 = True  #437 (line in Coconut source)
            if _coconut_match_check_1:  #437 (line in Coconut source)

                return _coconut_tail_call_of(Right)(True)  #437 (line in Coconut source)

        if not _coconut_match_check_1:  #438 (line in Coconut source)
            if TYPE_CHECKING:  #438 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #438 (line in Coconut source)
            if _coconut_match_args_len == 1:  #438 (line in Coconut source)
                if _coconut_match_args[0] == "false":  #438 (line in Coconut source)
                    if not _coconut_match_kwargs:  #438 (line in Coconut source)
                        _coconut_match_check_1 = True  #438 (line in Coconut source)
            if _coconut_match_check_1:  #438 (line in Coconut source)

                return _coconut_tail_call_of(Right)(False)  #438 (line in Coconut source)

        if not _coconut_match_check_1:  #439 (line in Coconut source)
            if TYPE_CHECKING:  #439 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #439 (line in Coconut source)
            if _coconut_match_args_len == 1:  #439 (line in Coconut source)
                if not _coconut_match_kwargs:  #439 (line in Coconut source)
                    _coconut_match_check_1 = True  #439 (line in Coconut source)
            if _coconut_match_check_1:  #439 (line in Coconut source)

                return _coconut_tail_call_of(Left)("parseParam Bool: no parse")  #439 (line in Coconut source)



        if _coconut_match_check_1 is False:  #435 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _parse_bool:', _coconut_match_args)  #435 (line in Coconut source)




@_coconut_tco  #442 (line in Coconut source)
def parseParamList(tp: T.Any, s: str) -> Either[str, T.Any]:  #442 (line in Coconut source)
    """
    parseParamList :: Parsable a => Text -> Either Text [a]
    -- several of them, between commas
    """  #446 (line in Coconut source)
    found = [parseParam(tp, piece) for piece in s.split(",")]  #447 (line in Coconut source)
    problems = [x for x in found if (isinstance)(x, Left)]  #448 (line in Coconut source)
    if problems:  #449 (line in Coconut source)
        return problems[0]  #449 (line in Coconut source)
    return _coconut_tail_call_of(Right)([either(ident, ident, x) for x in found])  #449 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseParamList)  #442 (line in Coconut source)


if TYPE_CHECKING:  #452 (line in Coconut source)
    @_coconut_tco  #452 (line in Coconut source)
    def _given(tp: T.Any, found: Maybe[str], missing: _coconut.typing.Callable[[], T.Any], invalid: _coconut.typing.Callable[[str, str], T.Any]) -> T.Any:  #452 (line in Coconut source)
        """A parameter's value, or what to do if it isn't there or can't be parsed."""  #452 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #452 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_0(tp: T.Any, found: Maybe[str], missing: _coconut.typing.Callable[[], T.Any], invalid: _coconut.typing.Callable[[str, str], T.Any]) -> None:  #452 (line in Coconut source)
        if _coconut.isinstance(found, Nothing) or _coconut.isinstance(found, Just):  #452 (line in Coconut source)
            pass  #452 (line in Coconut source)
        else:  #452 (line in Coconut source)
            _coconut.match_must_be_total(found)  #452 (line in Coconut source)

else:  #452 (line in Coconut source)
    @_coconut_tco  #452 (line in Coconut source)
    @_coconut_match_params('2 tp, found, missing, invalid', {"tp": 'T.Any', "found": 'Maybe[str]', "missing": '_coconut.typing.Callable[[], T.Any]', "invalid": '_coconut.typing.Callable[[str, str], T.Any]', "return": 'T.Any'})  #453 (line in Coconut source)
    def _given(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #452 (line in Coconut source)
        """A parameter's value, or what to do if it isn't there or can't be parsed."""  #452 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #452 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #452 (line in Coconut source)

        if TYPE_CHECKING:  #452 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #452 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #452 (line in Coconut source)
        if not _coconut_match_check_2:  #455 (line in Coconut source)
            if TYPE_CHECKING:  #455 (line in Coconut source)
                _coconut_match_set_name_missing = _coconut_sentinel  #455 (line in Coconut source)
                missing = _coconut_sentinel  #455 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("missing" not in _coconut_match_kwargs):  #455 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[1]  #455 (line in Coconut source)
                _coconut_match_set_name_missing = _coconut_match_args[2]  #455 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_15, Nothing):  #455 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_match_fields(_coconut_match_temp_15, Nothing, 'Nothing', 0)  #455 (line in Coconut source)
                    if _coconut_match_temp_16 is not None:  #455 (line in Coconut source)
                        if not _coconut_match_kwargs:  #455 (line in Coconut source)
                            _coconut_match_check_2 = True  #455 (line in Coconut source)
            if _coconut_match_check_2:  #455 (line in Coconut source)
                missing = _coconut_match_set_name_missing  #455 (line in Coconut source)

                return _coconut_tail_call_of(missing)()  #455 (line in Coconut source)

        if not _coconut_match_check_2:  #456 (line in Coconut source)
            if TYPE_CHECKING:  #456 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #456 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_sentinel  #456 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_sentinel  #456 (line in Coconut source)
                _coconut_match_set_name_invalid = _coconut_sentinel  #456 (line in Coconut source)
                tp = _coconut_sentinel  #456 (line in Coconut source)
                s = _coconut_sentinel  #456 (line in Coconut source)
                invalid = _coconut_sentinel  #456 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ("tp" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("invalid" in _coconut_match_kwargs)):  #456 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_args[0]  #456 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[1]  #456 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("invalid")  #456 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_17, Just):  #456 (line in Coconut source)
                    _coconut_match_temp_19 = _coconut_match_fields(_coconut_match_temp_17, Just, 'Just', 1)  #456 (line in Coconut source)
                    _coconut_match_set_name_invalid = _coconut_match_temp_18  #456 (line in Coconut source)
                    if _coconut_match_temp_19 is not None:  #456 (line in Coconut source)
                        _coconut_match_set_name_s = _coconut_match_temp_19[0]  #456 (line in Coconut source)
                        if not _coconut_match_kwargs:  #456 (line in Coconut source)
                            _coconut_match_check_2 = True  #456 (line in Coconut source)
            if _coconut_match_check_2:  #456 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #456 (line in Coconut source)
                s = _coconut_match_set_name_s  #456 (line in Coconut source)
                invalid = _coconut_match_set_name_invalid  #456 (line in Coconut source)

                return _coconut_tail_call_of(either)(_coconut_partial(invalid, s), ident, parseParam(tp, s))  #456 (line in Coconut source)



        if _coconut_match_check_2 is False:  #452 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _given:', _coconut_match_args)  #452 (line in Coconut source)




@_coconut_tco  #459 (line in Coconut source)
def _param(  #459 (line in Coconut source)
    params_of: _coconut.typing.Callable[[ActionEnv], _coconut.typing.Sequence[Param]],  #460 (line in Coconut source)
    missing: _coconut.typing.Callable[[str], Exception],  #461 (line in Coconut source)
    invalid: (_coconut.typing.Callable[[str, str, str], Exception]),  #462 (line in Coconut source)
    name: str,  #463 (line in Coconut source)
    tp: T.Any,  #464 (line in Coconut source)
    ) -> ActionM[T.Any]:  #465 (line in Coconut source)
    @_coconut_tco  #466 (line in Coconut source)
    def _coconut_lambda_1(env: ActionEnv):  #466 (line in Coconut source)
        return _coconut_tail_call_of(lookup)(name, params_of(env))  #466 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_1, None, {"ActionEnv": lambda: ActionEnv})  #466 (line in Coconut source)



    return _coconut_tail_call_of((bind))(asks(_coconut_lambda_1), (lambda found: liftIO(IO(lambda: (  #466 (line in Coconut source)
        _given(tp, found, lambda: _raise(missing(name)), lambda s, reason: _raise(invalid(name, s, reason))))))))  #467 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_param)  #459 (line in Coconut source)


@_coconut_tco  #471 (line in Coconut source)
def _param_maybe(params_of: _coconut.typing.Callable[[ActionEnv], _coconut.typing.Sequence[Param]], name: str, tp: T.Any) -> ActionM[Maybe[T.Any]]:  #471 (line in Coconut source)
    return _coconut_tail_call_of(asks)(lambda env: _parse_maybe(tp, name, params_of(env)))  #472 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_param_maybe)  #471 (line in Coconut source)


@_coconut_tco  #475 (line in Coconut source)
def _parse_maybe(tp: T.Any, name: str, found: _coconut.typing.Sequence[Param]) -> Maybe[T.Any]:  #475 (line in Coconut source)
    return _coconut_tail_call_of((bind))(lookup(name, found), (lambda s: either(const(nothing), Just, parseParam(tp, s))))  #476 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parse_maybe)  #475 (line in Coconut source)


if TYPE_CHECKING:  #479 (line in Coconut source)
    _coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #479 (line in Coconut source)
    @_coconut.typing.overload  #479 (line in Coconut source)
    @_coconut_tco  #479 (line in Coconut source)
    def pathParam(name: str) -> ActionM[str]:  #479 (line in Coconut source)
        """
    pathParam :: Parsable a => Text -> ActionM a
    -- what a :name in the route matched. If it isn't one of its type, this is
    --  next_.
    """  #479 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #479 (line in Coconut source)
    @_coconut.typing.overload  #479 (line in Coconut source)
    @_coconut_tco  #479 (line in Coconut source)
    def pathParam(name: str, tp: T.Type[_coconut_typevar_A_3]) -> ActionM[_coconut_typevar_A_3]:  #479 (line in Coconut source)
        """
    pathParam :: Parsable a => Text -> ActionM a
    -- what a :name in the route matched. If it isn't one of its type, this is
    --  next_.
    """  #479 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #479 (line in Coconut source)
    @_coconut.typing.overload  #479 (line in Coconut source)
    @_coconut_tco  #479 (line in Coconut source)
    def pathParam(name: str, tp: T.Any) -> ActionM[T.Any]:  #479 (line in Coconut source)
        """
    pathParam :: Parsable a => Text -> ActionM a
    -- what a :name in the route matched. If it isn't one of its type, this is
    --  next_.
    """  #479 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #479 (line in Coconut source)
    @_coconut_tco  #479 (line in Coconut source)
    def pathParam(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #479 (line in Coconut source)
        """
    pathParam :: Parsable a => Text -> ActionM a
    -- what a :name in the route matched. If it isn't one of its type, this is
    --  next_.
    """  #479 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #479 (line in Coconut source)
else:  #479 (line in Coconut source)
    @_coconut_tco  #479 (line in Coconut source)
    @_coconut_match_params('0 name, tp=...')  #484 (line in Coconut source)
    def pathParam(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #479 (line in Coconut source)
        """
    pathParam :: Parsable a => Text -> ActionM a
    -- what a :name in the route matched. If it isn't one of its type, this is
    --  next_.
    """  #479 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #479 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #479 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #479 (line in Coconut source)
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
                if _coconut_match_temp_21 is _coconut_sentinel:  #488 (line in Coconut source)
                    _coconut_match_temp_22 = _coconut.globals().copy()  #488 (line in Coconut source)
                    _coconut_match_temp_22.update(_coconut.locals())  #488 (line in Coconut source)
                    if not TYPE_CHECKING:  #488 (line in Coconut source)
                        try:  #488 (line in Coconut source)
                            _coconut_match_temp_22["str"] = str  #488 (line in Coconut source)
                        except _coconut.NameError:  #488 (line in Coconut source)
                            pass  #488 (line in Coconut source)

                    _coconut_match_temp_22["name"] = _coconut_match_set_name_name  #488 (line in Coconut source)
                    _coconut_exec('_coconut_match_temp_21 = str', _coconut_match_temp_22)  #488 (line in Coconut source)
                    _coconut_match_temp_21 = _coconut_match_temp_22["_coconut_match_temp_21"]  #488 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_21  #488 (line in Coconut source)
                if not _coconut_match_kwargs:  #488 (line in Coconut source)
                    _coconut_match_check_3 = True  #488 (line in Coconut source)
            if _coconut_match_check_3:  #488 (line in Coconut source)
                name = _coconut_match_set_name_name  #488 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #488 (line in Coconut source)

                return _coconut_tail_call_of(_param)(((lambda _coconut_obj: _coconut_obj.envPathParams) if TYPE_CHECKING else _coconut.operator.attrgetter("envPathParams")), PathParameterNotFound, lambda _name, _s, _reason: _Next(), name, tp)  #488 (line in Coconut source)



        if _coconut_match_check_3 is False:  #479 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def pathParam[A]:', _coconut_match_args)  #479 (line in Coconut source)




if TYPE_CHECKING:  #491 (line in Coconut source)
    _coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #491 (line in Coconut source)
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
    def queryParam(name: str, tp: T.Type[_coconut_typevar_A_4]) -> ActionM[_coconut_typevar_A_4]:  #491 (line in Coconut source)
        """
    queryParam :: Parsable a => Text -> ActionM a
    -- what's after the question mark in the URL
    """  #491 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #491 (line in Coconut source)
    @_coconut.typing.overload  #491 (line in Coconut source)
    @_coconut_tco  #491 (line in Coconut source)
    def queryParam(name: str, tp: T.Any) -> ActionM[T.Any]:  #491 (line in Coconut source)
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
        if not _coconut_match_check_4:  #499 (line in Coconut source)
            if TYPE_CHECKING:  #499 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_sentinel  #499 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_sentinel  #499 (line in Coconut source)
                name = _coconut_sentinel  #499 (line in Coconut source)
                tp = _coconut_sentinel  #499 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("name" in _coconut_match_kwargs)) and (not (_coconut_match_args_len > 1 and "tp" in _coconut_match_kwargs)):  #499 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("name")  #499 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("tp") if "tp" in _coconut_match_kwargs else _coconut_sentinel  #499 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_match_temp_23  #499 (line in Coconut source)
                if _coconut_match_temp_24 is _coconut_sentinel:  #499 (line in Coconut source)
                    _coconut_match_temp_25 = _coconut.globals().copy()  #499 (line in Coconut source)
                    _coconut_match_temp_25.update(_coconut.locals())  #499 (line in Coconut source)
                    if not TYPE_CHECKING:  #499 (line in Coconut source)
                        try:  #499 (line in Coconut source)
                            _coconut_match_temp_25["str"] = str  #499 (line in Coconut source)
                        except _coconut.NameError:  #499 (line in Coconut source)
                            pass  #499 (line in Coconut source)

                    _coconut_match_temp_25["name"] = _coconut_match_set_name_name  #499 (line in Coconut source)
                    _coconut_exec('_coconut_match_temp_24 = str', _coconut_match_temp_25)  #499 (line in Coconut source)
                    _coconut_match_temp_24 = _coconut_match_temp_25["_coconut_match_temp_24"]  #499 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_24  #499 (line in Coconut source)
                if not _coconut_match_kwargs:  #499 (line in Coconut source)
                    _coconut_match_check_4 = True  #499 (line in Coconut source)
            if _coconut_match_check_4:  #499 (line in Coconut source)
                name = _coconut_match_set_name_name  #499 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #499 (line in Coconut source)

                return _coconut_tail_call_of(_param)(((lambda _coconut_obj: _coconut_obj.envQueryParams) if TYPE_CHECKING else _coconut.operator.attrgetter("envQueryParams")), QueryParameterNotFound, FailedToParseParameter, name, tp)  #499 (line in Coconut source)



        if _coconut_match_check_4 is False:  #491 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def queryParam[A]:', _coconut_match_args)  #491 (line in Coconut source)




if TYPE_CHECKING:  #502 (line in Coconut source)
    _coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #502 (line in Coconut source)
    @_coconut.typing.overload  #502 (line in Coconut source)
    @_coconut_tco  #502 (line in Coconut source)
    def formParam(name: str) -> ActionM[str]:  #502 (line in Coconut source)
        """
    formParam :: Parsable a => Text -> ActionM a
    -- a field of the form in the request's body
    """  #502 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #502 (line in Coconut source)
    @_coconut.typing.overload  #502 (line in Coconut source)
    @_coconut_tco  #502 (line in Coconut source)
    def formParam(name: str, tp: T.Type[_coconut_typevar_A_5]) -> ActionM[_coconut_typevar_A_5]:  #502 (line in Coconut source)
        """
    formParam :: Parsable a => Text -> ActionM a
    -- a field of the form in the request's body
    """  #502 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #502 (line in Coconut source)
    @_coconut.typing.overload  #502 (line in Coconut source)
    @_coconut_tco  #502 (line in Coconut source)
    def formParam(name: str, tp: T.Any) -> ActionM[T.Any]:  #502 (line in Coconut source)
        """
    formParam :: Parsable a => Text -> ActionM a
    -- a field of the form in the request's body
    """  #502 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #502 (line in Coconut source)
    @_coconut_tco  #502 (line in Coconut source)
    def formParam(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #502 (line in Coconut source)
        """
    formParam :: Parsable a => Text -> ActionM a
    -- a field of the form in the request's body
    """  #502 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #502 (line in Coconut source)
else:  #502 (line in Coconut source)
    @_coconut_tco  #502 (line in Coconut source)
    @_coconut_match_params('0 name, tp=...')  #506 (line in Coconut source)
    def formParam(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #502 (line in Coconut source)
        """
    formParam :: Parsable a => Text -> ActionM a
    -- a field of the form in the request's body
    """  #502 (line in Coconut source)

        _coconut_match_check_5 = False  # type: _coconut.bool  #502 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #502 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #502 (line in Coconut source)
        if not _coconut_match_check_5:  #510 (line in Coconut source)
            if TYPE_CHECKING:  #510 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_sentinel  #510 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_sentinel  #510 (line in Coconut source)
                name = _coconut_sentinel  #510 (line in Coconut source)
                tp = _coconut_sentinel  #510 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("name" in _coconut_match_kwargs)) and (not (_coconut_match_args_len > 1 and "tp" in _coconut_match_kwargs)):  #510 (line in Coconut source)
                _coconut_match_temp_26 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("name")  #510 (line in Coconut source)
                _coconut_match_temp_27 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("tp") if "tp" in _coconut_match_kwargs else _coconut_sentinel  #510 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_match_temp_26  #510 (line in Coconut source)
                if _coconut_match_temp_27 is _coconut_sentinel:  #510 (line in Coconut source)
                    _coconut_match_temp_28 = _coconut.globals().copy()  #510 (line in Coconut source)
                    _coconut_match_temp_28.update(_coconut.locals())  #510 (line in Coconut source)
                    if not TYPE_CHECKING:  #510 (line in Coconut source)
                        try:  #510 (line in Coconut source)
                            _coconut_match_temp_28["str"] = str  #510 (line in Coconut source)
                        except _coconut.NameError:  #510 (line in Coconut source)
                            pass  #510 (line in Coconut source)

                    _coconut_match_temp_28["name"] = _coconut_match_set_name_name  #510 (line in Coconut source)
                    _coconut_exec('_coconut_match_temp_27 = str', _coconut_match_temp_28)  #510 (line in Coconut source)
                    _coconut_match_temp_27 = _coconut_match_temp_28["_coconut_match_temp_27"]  #510 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_27  #510 (line in Coconut source)
                if not _coconut_match_kwargs:  #510 (line in Coconut source)
                    _coconut_match_check_5 = True  #510 (line in Coconut source)
            if _coconut_match_check_5:  #510 (line in Coconut source)
                name = _coconut_match_set_name_name  #510 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #510 (line in Coconut source)

                return _coconut_tail_call_of((bind))(formParams,  #510 (line in Coconut source)
                    (lambda found: _param(const(found), FormFieldNotFound, FailedToParseParameter, name, tp)))  #511 (line in Coconut source)



        if _coconut_match_check_5 is False:  #502 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def formParam[A]:', _coconut_match_args)  #502 (line in Coconut source)




if TYPE_CHECKING:  #515 (line in Coconut source)
    _coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #515 (line in Coconut source)
    @_coconut.typing.overload  #515 (line in Coconut source)
    @_coconut_tco  #515 (line in Coconut source)
    def pathParamMaybe(name: str) -> ActionM[Maybe[str]]:  #515 (line in Coconut source)
        """
    pathParamMaybe :: Parsable a => Text -> ActionM (Maybe a)
    -- Nothing if it isn't there, or isn't one of its type
    """  #515 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #515 (line in Coconut source)
    @_coconut.typing.overload  #515 (line in Coconut source)
    @_coconut_tco  #515 (line in Coconut source)
    def pathParamMaybe(name: str, tp: T.Type[_coconut_typevar_A_6]) -> ActionM[Maybe[_coconut_typevar_A_6]]:  #515 (line in Coconut source)
        """
    pathParamMaybe :: Parsable a => Text -> ActionM (Maybe a)
    -- Nothing if it isn't there, or isn't one of its type
    """  #515 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #515 (line in Coconut source)
    @_coconut.typing.overload  #515 (line in Coconut source)
    @_coconut_tco  #515 (line in Coconut source)
    def pathParamMaybe(name: str, tp: T.Any) -> ActionM[Maybe[T.Any]]:  #515 (line in Coconut source)
        """
    pathParamMaybe :: Parsable a => Text -> ActionM (Maybe a)
    -- Nothing if it isn't there, or isn't one of its type
    """  #515 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #515 (line in Coconut source)
    @_coconut_tco  #515 (line in Coconut source)
    def pathParamMaybe(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #515 (line in Coconut source)
        """
    pathParamMaybe :: Parsable a => Text -> ActionM (Maybe a)
    -- Nothing if it isn't there, or isn't one of its type
    """  #515 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #515 (line in Coconut source)
else:  #515 (line in Coconut source)
    @_coconut_tco  #515 (line in Coconut source)
    @_coconut_match_params('0 name, tp=...')  #519 (line in Coconut source)
    def pathParamMaybe(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #515 (line in Coconut source)
        """
    pathParamMaybe :: Parsable a => Text -> ActionM (Maybe a)
    -- Nothing if it isn't there, or isn't one of its type
    """  #515 (line in Coconut source)

        _coconut_match_check_6 = False  # type: _coconut.bool  #515 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #515 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #515 (line in Coconut source)
        if not _coconut_match_check_6:  #523 (line in Coconut source)
            if TYPE_CHECKING:  #523 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_sentinel  #523 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_sentinel  #523 (line in Coconut source)
                name = _coconut_sentinel  #523 (line in Coconut source)
                tp = _coconut_sentinel  #523 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("name" in _coconut_match_kwargs)) and (not (_coconut_match_args_len > 1 and "tp" in _coconut_match_kwargs)):  #523 (line in Coconut source)
                _coconut_match_temp_29 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("name")  #523 (line in Coconut source)
                _coconut_match_temp_30 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("tp") if "tp" in _coconut_match_kwargs else _coconut_sentinel  #523 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_match_temp_29  #523 (line in Coconut source)
                if _coconut_match_temp_30 is _coconut_sentinel:  #523 (line in Coconut source)
                    _coconut_match_temp_31 = _coconut.globals().copy()  #523 (line in Coconut source)
                    _coconut_match_temp_31.update(_coconut.locals())  #523 (line in Coconut source)
                    if not TYPE_CHECKING:  #523 (line in Coconut source)
                        try:  #523 (line in Coconut source)
                            _coconut_match_temp_31["str"] = str  #523 (line in Coconut source)
                        except _coconut.NameError:  #523 (line in Coconut source)
                            pass  #523 (line in Coconut source)

                    _coconut_match_temp_31["name"] = _coconut_match_set_name_name  #523 (line in Coconut source)
                    _coconut_exec('_coconut_match_temp_30 = str', _coconut_match_temp_31)  #523 (line in Coconut source)
                    _coconut_match_temp_30 = _coconut_match_temp_31["_coconut_match_temp_30"]  #523 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_30  #523 (line in Coconut source)
                if not _coconut_match_kwargs:  #523 (line in Coconut source)
                    _coconut_match_check_6 = True  #523 (line in Coconut source)
            if _coconut_match_check_6:  #523 (line in Coconut source)
                name = _coconut_match_set_name_name  #523 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #523 (line in Coconut source)

                return _coconut_tail_call_of(_param_maybe)(((lambda _coconut_obj: _coconut_obj.envPathParams) if TYPE_CHECKING else _coconut.operator.attrgetter("envPathParams")), name, tp)  #523 (line in Coconut source)



        if _coconut_match_check_6 is False:  #515 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def pathParamMaybe[A]:', _coconut_match_args)  #515 (line in Coconut source)




if TYPE_CHECKING:  #526 (line in Coconut source)
    _coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #526 (line in Coconut source)
    @_coconut.typing.overload  #526 (line in Coconut source)
    @_coconut_tco  #526 (line in Coconut source)
    def queryParamMaybe(name: str) -> ActionM[Maybe[str]]:  #526 (line in Coconut source)
        """
    queryParamMaybe :: Parsable a => Text -> ActionM (Maybe a)
    """  #526 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #526 (line in Coconut source)
    @_coconut.typing.overload  #526 (line in Coconut source)
    @_coconut_tco  #526 (line in Coconut source)
    def queryParamMaybe(name: str, tp: T.Type[_coconut_typevar_A_7]) -> ActionM[Maybe[_coconut_typevar_A_7]]:  #526 (line in Coconut source)
        """
    queryParamMaybe :: Parsable a => Text -> ActionM (Maybe a)
    """  #526 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #526 (line in Coconut source)
    @_coconut.typing.overload  #526 (line in Coconut source)
    @_coconut_tco  #526 (line in Coconut source)
    def queryParamMaybe(name: str, tp: T.Any) -> ActionM[Maybe[T.Any]]:  #526 (line in Coconut source)
        """
    queryParamMaybe :: Parsable a => Text -> ActionM (Maybe a)
    """  #526 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #526 (line in Coconut source)
    @_coconut_tco  #526 (line in Coconut source)
    def queryParamMaybe(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #526 (line in Coconut source)
        """
    queryParamMaybe :: Parsable a => Text -> ActionM (Maybe a)
    """  #526 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #526 (line in Coconut source)
else:  #526 (line in Coconut source)
    @_coconut_tco  #526 (line in Coconut source)
    @_coconut_match_params('0 name, tp=...')  #529 (line in Coconut source)
    def queryParamMaybe(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #526 (line in Coconut source)
        """
    queryParamMaybe :: Parsable a => Text -> ActionM (Maybe a)
    """  #526 (line in Coconut source)

        _coconut_match_check_7 = False  # type: _coconut.bool  #526 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #526 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #526 (line in Coconut source)
        if not _coconut_match_check_7:  #533 (line in Coconut source)
            if TYPE_CHECKING:  #533 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_sentinel  #533 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_sentinel  #533 (line in Coconut source)
                name = _coconut_sentinel  #533 (line in Coconut source)
                tp = _coconut_sentinel  #533 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("name" in _coconut_match_kwargs)) and (not (_coconut_match_args_len > 1 and "tp" in _coconut_match_kwargs)):  #533 (line in Coconut source)
                _coconut_match_temp_32 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("name")  #533 (line in Coconut source)
                _coconut_match_temp_33 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("tp") if "tp" in _coconut_match_kwargs else _coconut_sentinel  #533 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_match_temp_32  #533 (line in Coconut source)
                if _coconut_match_temp_33 is _coconut_sentinel:  #533 (line in Coconut source)
                    _coconut_match_temp_34 = _coconut.globals().copy()  #533 (line in Coconut source)
                    _coconut_match_temp_34.update(_coconut.locals())  #533 (line in Coconut source)
                    if not TYPE_CHECKING:  #533 (line in Coconut source)
                        try:  #533 (line in Coconut source)
                            _coconut_match_temp_34["str"] = str  #533 (line in Coconut source)
                        except _coconut.NameError:  #533 (line in Coconut source)
                            pass  #533 (line in Coconut source)

                    _coconut_match_temp_34["name"] = _coconut_match_set_name_name  #533 (line in Coconut source)
                    _coconut_exec('_coconut_match_temp_33 = str', _coconut_match_temp_34)  #533 (line in Coconut source)
                    _coconut_match_temp_33 = _coconut_match_temp_34["_coconut_match_temp_33"]  #533 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_33  #533 (line in Coconut source)
                if not _coconut_match_kwargs:  #533 (line in Coconut source)
                    _coconut_match_check_7 = True  #533 (line in Coconut source)
            if _coconut_match_check_7:  #533 (line in Coconut source)
                name = _coconut_match_set_name_name  #533 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #533 (line in Coconut source)

                return _coconut_tail_call_of(_param_maybe)(((lambda _coconut_obj: _coconut_obj.envQueryParams) if TYPE_CHECKING else _coconut.operator.attrgetter("envQueryParams")), name, tp)  #533 (line in Coconut source)



        if _coconut_match_check_7 is False:  #526 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def queryParamMaybe[A]:', _coconut_match_args)  #526 (line in Coconut source)




if TYPE_CHECKING:  #536 (line in Coconut source)
    _coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #536 (line in Coconut source)
    @_coconut.typing.overload  #536 (line in Coconut source)
    @_coconut_tco  #536 (line in Coconut source)
    def formParamMaybe(name: str) -> ActionM[Maybe[str]]:  #536 (line in Coconut source)
        """
    formParamMaybe :: Parsable a => Text -> ActionM (Maybe a)
    """  #536 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #536 (line in Coconut source)
    @_coconut.typing.overload  #536 (line in Coconut source)
    @_coconut_tco  #536 (line in Coconut source)
    def formParamMaybe(name: str, tp: T.Type[_coconut_typevar_A_8]) -> ActionM[Maybe[_coconut_typevar_A_8]]:  #536 (line in Coconut source)
        """
    formParamMaybe :: Parsable a => Text -> ActionM (Maybe a)
    """  #536 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #536 (line in Coconut source)
    @_coconut.typing.overload  #536 (line in Coconut source)
    @_coconut_tco  #536 (line in Coconut source)
    def formParamMaybe(name: str, tp: T.Any) -> ActionM[Maybe[T.Any]]:  #536 (line in Coconut source)
        """
    formParamMaybe :: Parsable a => Text -> ActionM (Maybe a)
    """  #536 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #536 (line in Coconut source)
    @_coconut_tco  #536 (line in Coconut source)
    def formParamMaybe(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #536 (line in Coconut source)
        """
    formParamMaybe :: Parsable a => Text -> ActionM (Maybe a)
    """  #536 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #536 (line in Coconut source)
else:  #536 (line in Coconut source)
    @_coconut_tco  #536 (line in Coconut source)
    @_coconut_match_params('0 name, tp=...')  #539 (line in Coconut source)
    def formParamMaybe(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #536 (line in Coconut source)
        """
    formParamMaybe :: Parsable a => Text -> ActionM (Maybe a)
    """  #536 (line in Coconut source)

        _coconut_match_check_8 = False  # type: _coconut.bool  #536 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #536 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #536 (line in Coconut source)
        if not _coconut_match_check_8:  #543 (line in Coconut source)
            if TYPE_CHECKING:  #543 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_sentinel  #543 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_sentinel  #543 (line in Coconut source)
                name = _coconut_sentinel  #543 (line in Coconut source)
                tp = _coconut_sentinel  #543 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("name" in _coconut_match_kwargs)) and (not (_coconut_match_args_len > 1 and "tp" in _coconut_match_kwargs)):  #543 (line in Coconut source)
                _coconut_match_temp_35 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("name")  #543 (line in Coconut source)
                _coconut_match_temp_36 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("tp") if "tp" in _coconut_match_kwargs else _coconut_sentinel  #543 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_match_temp_35  #543 (line in Coconut source)
                if _coconut_match_temp_36 is _coconut_sentinel:  #543 (line in Coconut source)
                    _coconut_match_temp_37 = _coconut.globals().copy()  #543 (line in Coconut source)
                    _coconut_match_temp_37.update(_coconut.locals())  #543 (line in Coconut source)
                    if not TYPE_CHECKING:  #543 (line in Coconut source)
                        try:  #543 (line in Coconut source)
                            _coconut_match_temp_37["str"] = str  #543 (line in Coconut source)
                        except _coconut.NameError:  #543 (line in Coconut source)
                            pass  #543 (line in Coconut source)

                    _coconut_match_temp_37["name"] = _coconut_match_set_name_name  #543 (line in Coconut source)
                    _coconut_exec('_coconut_match_temp_36 = str', _coconut_match_temp_37)  #543 (line in Coconut source)
                    _coconut_match_temp_36 = _coconut_match_temp_37["_coconut_match_temp_36"]  #543 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_36  #543 (line in Coconut source)
                if not _coconut_match_kwargs:  #543 (line in Coconut source)
                    _coconut_match_check_8 = True  #543 (line in Coconut source)
            if _coconut_match_check_8:  #543 (line in Coconut source)
                name = _coconut_match_set_name_name  #543 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #543 (line in Coconut source)

                return _coconut_tail_call_of((fmap))(_coconut_partial(_parse_maybe, tp, name), formParams)  #543 (line in Coconut source)



        if _coconut_match_check_8 is False:  #536 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def formParamMaybe[A]:', _coconut_match_args)  #536 (line in Coconut source)




captureParam = pathParam  #546 (line in Coconut source)
captureParamMaybe = pathParamMaybe  #547 (line in Coconut source)

#: pathParams :: ActionM [Param]
pathParams: ActionM[_coconut.typing.Sequence[Param]] = asks(((lambda _coconut_obj: _coconut_obj.envPathParams) if TYPE_CHECKING else _coconut.operator.attrgetter("envPathParams")))  #550 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #550 (line in Coconut source)
captureParams = pathParams  #551 (line in Coconut source)

#: queryParams :: ActionM [Param]
queryParams: ActionM[_coconut.typing.Sequence[Param]] = asks(((lambda _coconut_obj: _coconut_obj.envQueryParams) if TYPE_CHECKING else _coconut.operator.attrgetter("envQueryParams")))  #554 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #554 (line in Coconut source)


def _decode_param(param: (_coconut.typing.Tuple[bytes, bytes])) -> Param:  #557 (line in Coconut source)
    return (_decode(param[0]), _decode(param[1]))  #557 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_decode_param)  #557 (line in Coconut source)


_coconut_typevar_C_0 = _coconut.typing.TypeVar("_coconut_typevar_C_0", infer_variance=True)  #560 (line in Coconut source)

def _decode_file(found: (_coconut.typing.Tuple[bytes, FileInfo[_coconut_typevar_C_0]])) -> (_coconut.typing.Tuple[str, FileInfo[_coconut_typevar_C_0]]):  #560 (line in Coconut source)
    return (_decode(found[0]), found[1])  #560 (line in Coconut source)


#: ActionM's files, by the names of their fields
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_decode_file)  #560 (line in Coconut source)


_coconut_typevar_C_1 = _coconut.typing.TypeVar("_coconut_typevar_C_1", infer_variance=True)  #564 (line in Coconut source)
if TYPE_CHECKING:  #564 (line in Coconut source)
    _Files: _coconut.typing.TypeAlias = '_coconut.typing.Sequence[(_coconut.typing.Tuple[str, FileInfo[_coconut_typevar_C_1]])]'  #564 (line in Coconut source)
else:  #564 (line in Coconut source)
    _Files = _coconut_type_alias('_Files', '_coconut.typing.Sequence[(_coconut.typing.Tuple[str, FileInfo[_coconut_typevar_C_1]])]', _coconut.globals(), None, None, (_coconut_typevar_C_1,))  #564 (line in Coconut source)



def _parse_form(options: ParseRequestBodyOptions, back_end: T.Any, found: _Body) -> (_coconut.typing.Tuple[_coconut.typing.Sequence[Param], _Files[T.Any]]):  #567 (line in Coconut source)
    try:  #568 (line in Coconut source)
        fields, sent = unIO(parseRequestBodyEx(options, back_end, found.again()))  #569 (line in Coconut source)
        return ([_decode_param(field) for field in fields], [_decode_file(one) for one in sent])  #570 (line in Coconut source)
    except RequestParseException as err:  #571 (line in Coconut source)
        raise WaiRequestParseException(err) from err  #572 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parse_form)  #567 (line in Coconut source)


_form: ActionM[(_coconut.typing.Tuple[_coconut.typing.Sequence[Param], _Files[bytes]])] = _with_body(_coconut_partial(_parse_form, defaultParseRequestBodyOptions, lbsBackEnd))  #575 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #575 (line in Coconut source)

#: formParams :: ActionM [Param]
formParams: ActionM[_coconut.typing.Sequence[Param]] = (fmap)(_coconut.operator.itemgetter((0)), _form)  #578 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #578 (line in Coconut source)


@_coconut_tco  #581 (line in Coconut source)
def formData(tp: T.Any) -> ActionM[T.Any]:  #581 (line in Coconut source)
    """
    formData :: FromForm a => ActionM a
    -- the form that was sent, as a data type, or whatever else
    --  Web.FormUrlEncoded can make of one
    """  #586 (line in Coconut source)
    return _coconut_tail_call_of((bind))(formParams, (lambda params: liftIO(IO(lambda: (  #587 (line in Coconut source)
        either(lambda reason: _raise(MalformedForm(reason)), ident, fromForm(tp, Form.fromList(params))))))))  #588 (line in Coconut source)


#: files :: ActionM [File ByteString]
#: -- what was sent in the form's file fields: [(name, FileInfo), ...]
if not TYPE_CHECKING: _coconut_lazy_annotate_def(formData)  #581 (line in Coconut source)


files: ActionM[_Files[bytes]] = (fmap)(_coconut.operator.itemgetter((1)), _form)  #594 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #594 (line in Coconut source)


@_coconut_tco  #597 (line in Coconut source)
def filesOpts(options: ParseRequestBodyOptions, use: _coconut.typing.Callable[[_coconut.typing.Sequence[Param], _Files[str]], ActionM[T.Any]]) -> ActionM[T.Any]:  #597 (line in Coconut source)
    """
    filesOpts :: ParseRequestBodyOptions -> ([Param] -> [File FilePath] -> ActionM a) -> ActionM a
    -- with the files saved as temporary ones, which are deleted afterward
    """  #601 (line in Coconut source)
    def _coconut_lambda_builder_0(_coconut_lambda_locals_0, _coconut_lambda_refs_0):  #602 (line in Coconut source)
        if TYPE_CHECKING:  #602 (line in Coconut source)
            state = _coconut.typing.cast(_coconut.typing.Any, None)  #602 (line in Coconut source)
        else:  #602 (line in Coconut source)
            try: state = _coconut_lambda_locals_0['state'] if 'state' in _coconut_lambda_locals_0 else _coconut_lambda_refs_0()[0]()  #602 (line in Coconut source)
            except _coconut.NameError: pass  #602 (line in Coconut source)
        @_coconut_tco  #602 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #602 (line in Coconut source)
        def _coconut_lambda_2(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #602 (line in Coconut source)
            _coconut_match_check_9 = False  #602 (line in Coconut source)
            if TYPE_CHECKING:  #602 (line in Coconut source)
                _coconut_match_set_name_fields = _coconut_sentinel  #602 (line in Coconut source)
                _coconut_match_set_name_sent = _coconut_sentinel  #602 (line in Coconut source)
                fields = _coconut_sentinel  #602 (line in Coconut source)
                sent = _coconut_sentinel  #602 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #603 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #602 (line in Coconut source)
            if _coconut_match_args_len == 1:  #602 (line in Coconut source)
                _coconut_match_temp_38 = _coconut_match_args[0]  #602 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_38, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_38, _coconut.list) or _coconut.isinstance(_coconut_match_temp_38, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_38) == 2):  #602 (line in Coconut source)
                    _coconut_match_set_name_fields = _coconut_match_temp_38[0]  #602 (line in Coconut source)
                    _coconut_match_set_name_sent = _coconut_match_temp_38[1]  #602 (line in Coconut source)
                    if not _coconut_match_kwargs:  #602 (line in Coconut source)
                        _coconut_match_check_9 = True  #602 (line in Coconut source)
            if _coconut_match_check_9:  #602 (line in Coconut source)
                fields = _coconut_match_set_name_fields  #602 (line in Coconut source)
                sent = _coconut_match_set_name_sent  #602 (line in Coconut source)
            if _coconut_match_check_9 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_38, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_38, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_38, _coconut.str_like_types)):  #602 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'_with_body(_parse_form$(options, tempFileBackEnd$(state))) `bind` (def ((fields, sent)) => use(fields, sent))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #602 (line in Coconut source)
            if _coconut_match_check_9 is False:  #602 (line in Coconut source)
                raise _coconut_FunctionMatchError('_with_body(_parse_form$(options, tempFileBackEnd$(state))) `bind` (def ((fields, sent)) => use(fields, sent))', _coconut_match_args)  #602 (line in Coconut source)
            return _coconut_tail_call_of(use)(fields, sent)  #603 (line in Coconut source)

        return _coconut_lambda_2  #602 (line in Coconut source)
    return _coconut_tail_call_of(runResourceT)(withInternalState(lambda state:  #602 (line in Coconut source)
        ((bind)(_with_body(_coconut_partial(_parse_form, options, _coconut_partial(tempFileBackEnd, state))), (_coconut_lambda_builder_0(_coconut.locals(), TYPE_CHECKING or (lambda: (lambda: state, ))))))))  #603 (line in Coconut source)


# The response:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(filesOpts)  #597 (line in Coconut source)


@_coconut_tco  #610 (line in Coconut source)
def _modify_response(func: _coconut.typing.Callable[[_ScottyResponse], _ScottyResponse]) -> ActionM[Unit]:  #610 (line in Coconut source)
    def _coconut_lambda_3(env: ActionEnv):  #611 (line in Coconut source)
        return env.envResponse  #611 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_3, None, {"ActionEnv": lambda: ActionEnv})  #611 (line in Coconut source)



    return _coconut_tail_call_of((bind))(asks(_coconut_lambda_3), (lambda ref: liftIO(modifyIORef(ref, func))))  #611 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_modify_response)  #610 (line in Coconut source)


@_coconut_tco  #614 (line in Coconut source)
def _set_content(content: Content) -> ActionM[Unit]:  #614 (line in Coconut source)
    return _coconut_tail_call_of(_modify_response)(lambda res: res._replace(srContent=content))  #614 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_set_content)  #614 (line in Coconut source)


@_coconut_tco  #617 (line in Coconut source)
def status(code: Status) -> ActionM[Unit]:  #617 (line in Coconut source)
    """
    status :: Status -> ActionM ()
    -- it's status200 until then
    """  #621 (line in Coconut source)
    return _coconut_tail_call_of(_modify_response)(lambda res: res._replace(srStatus=code))  #622 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(status)  #617 (line in Coconut source)


@_coconut_tco  #625 (line in Coconut source)
def _change_headers(func: _coconut.typing.Callable[[ResponseHeaders], ResponseHeaders]) -> ActionM[Unit]:  #625 (line in Coconut source)
    return _coconut_tail_call_of(_modify_response)(lambda res: res._replace(srHeaders=func(res.srHeaders)))  #626 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_change_headers)  #625 (line in Coconut source)


@_coconut_tco  #629 (line in Coconut source)
def addHeader(name: str, value: str) -> ActionM[Unit]:  #629 (line in Coconut source)
    """
    addHeader :: Text -> Text -> ActionM ()
    -- as well as any others with the name
    """  #633 (line in Coconut source)
    return _coconut_tail_call_of(_change_headers)(lambda headers: [(_header_name(name), _to_bytes(value)), *headers])  #634 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(addHeader)  #629 (line in Coconut source)


@_coconut_tco  #637 (line in Coconut source)
def setHeader(name: str, value: str) -> ActionM[Unit]:  #637 (line in Coconut source)
    """
    setHeader :: Text -> Text -> ActionM ()
    -- in place of any others with the name
    """  #641 (line in Coconut source)
    return _coconut_tail_call_of(_change_headers)(lambda headers: [  #642 (line in Coconut source)
        (_header_name(name), _to_bytes(value)), *(header for header in headers if header[0] != _header_name(name))])  #643 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setHeader)  #637 (line in Coconut source)


@_coconut_tco  #647 (line in Coconut source)
def _with_type(content_type: bytes, contents: bytes) -> ActionM[Unit]:  #647 (line in Coconut source)
    """Set the body, and its type unless there's one already."""  #648 (line in Coconut source)
    return _coconut_tail_call_of(_modify_response)(lambda res: res._replace(  #649 (line in Coconut source)
        srContent=ContentBuilder(byteString(contents)),  #650 (line in Coconut source)
        srHeaders=(  #651 (line in Coconut source)
            res.srHeaders if any((name == hContentType for name, _value in res.srHeaders))  #652 (line in Coconut source)
            else [(hContentType, content_type), *res.srHeaders])))  #653 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_type)  #647 (line in Coconut source)


@_coconut_tco  #658 (line in Coconut source)
def text(contents: str) -> ActionM[Unit]:  #658 (line in Coconut source)
    """
    text :: Text -> ActionM ()
    """  #661 (line in Coconut source)
    return _coconut_tail_call_of(_with_type)(b"text/plain; charset=utf-8", contents.encode())  #662 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(text)  #658 (line in Coconut source)


@_coconut_tco  #665 (line in Coconut source)
def html(contents: str) -> ActionM[Unit]:  #665 (line in Coconut source)
    """
    html :: Text -> ActionM ()
    -- for making it, see Lucid: html(renderText(page))
    """  #669 (line in Coconut source)
    return _coconut_tail_call_of(_with_type)(b"text/html; charset=utf-8", contents.encode())  #670 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(html)  #665 (line in Coconut source)


@_coconut_tco  #673 (line in Coconut source)
def json(x: T.Any) -> ActionM[Unit]:  #673 (line in Coconut source)
    """
    json :: ToJSON a => a -> ActionM ()
    """  #676 (line in Coconut source)
    return _coconut_tail_call_of(_with_type)(b"application/json; charset=utf-8", encode(x))  #677 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(json)  #673 (line in Coconut source)


@_coconut_tco  #680 (line in Coconut source)
def file(path: str) -> ActionM[Unit]:  #680 (line in Coconut source)
    """
    file :: FilePath -> ActionM ()
    -- (this doesn't set its type)
    """  #684 (line in Coconut source)
    return _coconut_tail_call_of(_set_content)(ContentFile(path))  #685 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(file)  #680 (line in Coconut source)


@_coconut_tco  #688 (line in Coconut source)
def stream(contents: StreamingBody) -> ActionM[Unit]:  #688 (line in Coconut source)
    """
    stream :: StreamingBody -> ActionM ()
    """  #691 (line in Coconut source)
    return _coconut_tail_call_of(_set_content)(ContentStream(contents))  #692 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(stream)  #688 (line in Coconut source)


@_coconut_tco  #695 (line in Coconut source)
def raw(contents: bytes) -> ActionM[Unit]:  #695 (line in Coconut source)
    """
    raw :: ByteString -> ActionM ()
    """  #698 (line in Coconut source)
    return _coconut_tail_call_of(_set_content)(ContentBuilder(byteString(contents)))  #699 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(raw)  #695 (line in Coconut source)


@_coconut_tco  #702 (line in Coconut source)
def nested(app: Application) -> ActionM[Unit]:  #702 (line in Coconut source)
    """
    nested :: Application -> ActionM ()
    -- whatever another application would answer
    """  #706 (line in Coconut source)
    return _coconut_tail_call_of((bind))((bind)(request, (lambda req: liftIO((bind)(newIORef(nothing), (lambda ref: ((bind)(  #707 (line in Coconut source)
        app(req, lambda res: fmap(const(ResponseReceived()), modifyIORef(ref, const(res)))), (lambda _: readIORef(ref))))))))),  #708 (line in Coconut source)
        (_coconut_base_compose(ContentResponse, (_set_content, 0, False))))  #709 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(nested)  #702 (line in Coconut source)


def _coconut_lambda_4(env: ActionEnv):  #712 (line in Coconut source)
    return env.envResponse  #712 (line in Coconut source)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_4)  #712 (line in Coconut source)



_get_response: ActionM[_ScottyResponse] = (bind)(asks(_coconut_lambda_4), (lambda ref: liftIO(readIORef(ref))))  #715 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #712 (line in Coconut source)

#: getResponseStatus :: ActionM Status
getResponseStatus: ActionM[Status] = (fmap)(((lambda _coconut_obj: _coconut_obj.srStatus) if TYPE_CHECKING else _coconut.operator.attrgetter("srStatus")), _get_response)  #717 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #717 (line in Coconut source)
#: getResponseHeaders :: ActionM ResponseHeaders
getResponseHeaders: ActionM[ResponseHeaders] = (fmap)(((lambda _coconut_obj: _coconut_obj.srHeaders) if TYPE_CHECKING else _coconut.operator.attrgetter("srHeaders")), _get_response)  #719 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #719 (line in Coconut source)
#: getResponseContent :: ActionM Content
getResponseContent: ActionM[Content] = (fmap)(((lambda _coconut_obj: _coconut_obj.srContent) if TYPE_CHECKING else _coconut.operator.attrgetter("srContent")), _get_response)  #721 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #721 (line in Coconut source)


@_coconut_tco  #724 (line in Coconut source)
def _make_response(res: _ScottyResponse) -> Response:  #724 (line in Coconut source)
    _coconut_case_match_to_1 = res.srContent  #725 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #726 (line in Coconut source)
    if TYPE_CHECKING:  #726 (line in Coconut source)
        _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #726 (line in Coconut source)
        _coconut_match_set_name_builder = _coconut_sentinel  #726 (line in Coconut source)
        builder = _coconut_sentinel  #726 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_1, ContentBuilder):  #726 (line in Coconut source)
        _coconut_match_temp_39 = _coconut_case_match_to_1 if _coconut_type(_coconut_case_match_to_1) is ContentBuilder and _coconut.len(_coconut_case_match_to_1) == 1 else _coconut_match_data_fields(_coconut_case_match_to_1, ContentBuilder, 'ContentBuilder', 1)  #726 (line in Coconut source)
        if _coconut_match_temp_39 is not None:  #726 (line in Coconut source)
            _coconut_match_set_name_builder = _coconut_match_temp_39[0]  #726 (line in Coconut source)
            _coconut_case_match_check_1 = True  #726 (line in Coconut source)
    if _coconut_case_match_check_1:  #726 (line in Coconut source)
        builder = _coconut_match_set_name_builder  #726 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #726 (line in Coconut source)
        return _coconut_tail_call_of(responseBuilder)(res.srStatus, res.srHeaders, builder)  #726 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #727 (line in Coconut source)
        if TYPE_CHECKING:  #727 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #727 (line in Coconut source)
            _coconut_match_set_name_path = _coconut_sentinel  #727 (line in Coconut source)
            path = _coconut_sentinel  #727 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, ContentFile):  #727 (line in Coconut source)
            _coconut_match_temp_40 = _coconut_case_match_to_1 if _coconut_type(_coconut_case_match_to_1) is ContentFile and _coconut.len(_coconut_case_match_to_1) == 1 else _coconut_match_data_fields(_coconut_case_match_to_1, ContentFile, 'ContentFile', 1)  #727 (line in Coconut source)
            if _coconut_match_temp_40 is not None:  #727 (line in Coconut source)
                _coconut_match_set_name_path = _coconut_match_temp_40[0]  #727 (line in Coconut source)
                _coconut_case_match_check_1 = True  #727 (line in Coconut source)
        if _coconut_case_match_check_1:  #727 (line in Coconut source)
            path = _coconut_match_set_name_path  #727 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #727 (line in Coconut source)
            return _coconut_tail_call_of(responseFile)(res.srStatus, res.srHeaders, path)  #727 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #728 (line in Coconut source)
        if TYPE_CHECKING:  #728 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #728 (line in Coconut source)
            _coconut_match_set_name_contents = _coconut_sentinel  #728 (line in Coconut source)
            contents = _coconut_sentinel  #728 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, ContentStream):  #728 (line in Coconut source)
            _coconut_match_temp_41 = _coconut_case_match_to_1 if _coconut_type(_coconut_case_match_to_1) is ContentStream and _coconut.len(_coconut_case_match_to_1) == 1 else _coconut_match_data_fields(_coconut_case_match_to_1, ContentStream, 'ContentStream', 1)  #728 (line in Coconut source)
            if _coconut_match_temp_41 is not None:  #728 (line in Coconut source)
                _coconut_match_set_name_contents = _coconut_match_temp_41[0]  #728 (line in Coconut source)
                _coconut_case_match_check_1 = True  #728 (line in Coconut source)
        if _coconut_case_match_check_1:  #728 (line in Coconut source)
            contents = _coconut_match_set_name_contents  #728 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #728 (line in Coconut source)
            return _coconut_tail_call_of(responseStream)(res.srStatus, res.srHeaders, contents)  #728 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #729 (line in Coconut source)
        if TYPE_CHECKING:  #729 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #729 (line in Coconut source)
            _coconut_match_set_name_other = _coconut_sentinel  #729 (line in Coconut source)
            other = _coconut_sentinel  #729 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, ContentResponse):  #729 (line in Coconut source)
            _coconut_match_temp_42 = _coconut_case_match_to_1 if _coconut_type(_coconut_case_match_to_1) is ContentResponse and _coconut.len(_coconut_case_match_to_1) == 1 else _coconut_match_data_fields(_coconut_case_match_to_1, ContentResponse, 'ContentResponse', 1)  #729 (line in Coconut source)
            if _coconut_match_temp_42 is not None:  #729 (line in Coconut source)
                _coconut_match_set_name_other = _coconut_match_temp_42[0]  #729 (line in Coconut source)
                _coconut_case_match_check_1 = True  #729 (line in Coconut source)
        if _coconut_case_match_check_1:  #729 (line in Coconut source)
            other = _coconut_match_set_name_other  #729 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #729 (line in Coconut source)
            return other  #729 (line in Coconut source)


# Routes:


    if _coconut_case_match_check_1 is False:  #725 (line in Coconut source)
        if TYPE_CHECKING:  #725 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #725 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, ContentBuilder) or _coconut.isinstance(_coconut_case_match_to_1, ContentFile) or _coconut.isinstance(_coconut_case_match_to_1, ContentStream) or _coconut.isinstance(_coconut_case_match_to_1, ContentResponse):  #725 (line in Coconut source)
                _coconut.match_already_handled()  #725 (line in Coconut source)
            else:  #725 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_1)  #725 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_1)  #725 (line in Coconut source)

    raise _coconut_MatchError('match res.srContent:', _coconut_case_match_to_1)  #725 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_make_response)  #724 (line in Coconut source)


class _coconut_union_RoutePattern(_coconut.union_base):  #735 (line in Coconut source)
    """
    data RoutePattern = Capture Text | Literal Text | Function (Request -> Maybe [Param])
    -- a str is a Capture
    """  #739 (line in Coconut source)
    __slots__ = ()  #735 (line in Coconut source)
    if TYPE_CHECKING:  #735 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Capture], _coconut.typing.Type[Literal], _coconut.typing.Type[Function]], ...]]'  #735 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_RoutePattern]]'  #735 (line in Coconut source)
    else:  #735 (line in Coconut source)
        _coconut_union_variants = ('Capture', 'Literal', 'Function')  #735 (line in Coconut source)
_coconut.class_named(_coconut_py_str('RoutePattern'))(_coconut_union_RoutePattern)  #735 (line in Coconut source)
class Capture(_coconut_union_RoutePattern, _coconut.typing.NamedTuple("Capture", [("pattern", 'str')]), _coconut.union_variant):  #740 (line in Coconut source)
    __slots__ = ()  #740 (line in Coconut source)
    _coconut_is_data = True  #740 (line in Coconut source)
    __match_args__ = ('pattern',)  #740 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #740 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #740 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #740 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #740 (line in Coconut source)
    def __eq__(self, other):  #740 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #740 (line in Coconut source)
    def __hash__(self):  #740 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #740 (line in Coconut source)
    if not TYPE_CHECKING:  #740 (line in Coconut source)
        pattern: str  #740 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #740 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #740 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #740 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #740 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #740 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (pattern,) = _coconut.data_field_getters(1)  #740 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #740 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('pattern',))  #740 (line in Coconut source)
class Literal(_coconut_union_RoutePattern, _coconut.typing.NamedTuple("Literal", [("path", 'str')]), _coconut.union_variant):  #741 (line in Coconut source)
    __slots__ = ()  #741 (line in Coconut source)
    _coconut_is_data = True  #741 (line in Coconut source)
    __match_args__ = ('path',)  #741 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #741 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #741 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #741 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #741 (line in Coconut source)
    def __eq__(self, other):  #741 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #741 (line in Coconut source)
    def __hash__(self):  #741 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #741 (line in Coconut source)
    if not TYPE_CHECKING:  #741 (line in Coconut source)
        path: str  #741 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #741 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #741 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #741 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #741 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #741 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (path,) = _coconut.data_field_getters(1)  #741 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #741 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('path',))  #741 (line in Coconut source)
class Function(_coconut_union_RoutePattern, _coconut.typing.NamedTuple("Function", [("func", '_coconut.typing.Callable[[Request], Maybe[_coconut.typing.Sequence[Param]]]')]), _coconut.union_variant):  #742 (line in Coconut source)
    __slots__ = ()  #742 (line in Coconut source)
    _coconut_is_data = True  #742 (line in Coconut source)
    __match_args__ = ('func',)  #742 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #742 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #742 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #742 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #742 (line in Coconut source)
    def __eq__(self, other):  #742 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #742 (line in Coconut source)
    def __hash__(self):  #742 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #742 (line in Coconut source)
    if not TYPE_CHECKING:  #742 (line in Coconut source)
        func: _coconut.typing.Callable[[Request], Maybe[_coconut.typing.Sequence[Param]]]  #742 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #742 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #742 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #742 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #742 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #742 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (func,) = _coconut.data_field_getters(1)  #742 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #742 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('func',))  #742 (line in Coconut source)


#: capture :: String -> RoutePattern
#: -- a path in which anything after a colon can be anything (see pathParam)
if TYPE_CHECKING:  #735 (line in Coconut source)
    RoutePattern = Capture | Literal | Function  #735 (line in Coconut source)
else:  #735 (line in Coconut source)
    _coconut_union_RoutePattern.__union_variants__ = (Capture, Literal, Function)  #735 (line in Coconut source)
    _coconut_union_RoutePattern.__union__ = _coconut_union_RoutePattern  #735 (line in Coconut source)
    RoutePattern = _coconut_union_RoutePattern  #735 (line in Coconut source)

capture: _coconut.typing.Callable[[str], RoutePattern] = Capture  #747 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #747 (line in Coconut source)

#: literal :: String -> RoutePattern
#: -- a path in which a colon's only a colon
literal: _coconut.typing.Callable[[str], RoutePattern] = Literal  #751 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #751 (line in Coconut source)

#: function :: (Request -> Maybe [Param]) -> RoutePattern
#: -- Nothing for a request that isn't for this route, or what pathParam gets
function: _coconut.typing.Callable[[_coconut.typing.Callable[[Request], Maybe[_coconut.typing.Sequence[Param]]]], RoutePattern] = Function  #755 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #755 (line in Coconut source)


def regex(pattern: str) -> RoutePattern:  #758 (line in Coconut source)
    """
    regex :: String -> RoutePattern
    -- pathParam("0") is what it matched, and pathParam("1") and so on are its
    --  groups
    """  #763 (line in Coconut source)
    _coconut_where_compiled_0 = mkRegex(pattern)  #765 (line in Coconut source)


    return Function(lambda req: fmap(_groups, matchRegexAll(_coconut_where_compiled_0, _path(req))))  #764 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(regex)  #758 (line in Coconut source)


def _groups(match_: (_coconut.typing.Tuple[str, str, str, _coconut.typing.Sequence[str]])) -> _coconut.typing.Sequence[Param]:  #768 (line in Coconut source)
    return [(str(i), group) for i, group in enumerate([match_[1], *match_[3]])]  #769 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_groups)  #768 (line in Coconut source)


def _path(req: Request) -> str:  #772 (line in Coconut source)
    return "/" + "/".join(req.pathInfo)  #772 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_path)  #772 (line in Coconut source)


if TYPE_CHECKING:  #775 (line in Coconut source)
    @_coconut_tco  #775 (line in Coconut source)
    def _match_route(pattern: RoutePattern, req: Request) -> Maybe[_coconut.typing.Sequence[Param]]:  #775 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #775 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_1(pattern: RoutePattern, req: Request) -> None:  #775 (line in Coconut source)
        if _coconut.isinstance(pattern, Literal) or _coconut.isinstance(pattern, Function) or _coconut.isinstance(pattern, Capture):  #775 (line in Coconut source)
            pass  #775 (line in Coconut source)
        else:  #775 (line in Coconut source)
            _coconut.match_must_be_total(pattern)  #775 (line in Coconut source)

else:  #775 (line in Coconut source)
    @_coconut_tco  #775 (line in Coconut source)
    @_coconut_match_params('1 pattern, req', {"pattern": 'RoutePattern', "req": 'Request', "return": 'Maybe[_coconut.typing.Sequence[Param]]'})  #776 (line in Coconut source)
    def _match_route(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #775 (line in Coconut source)

        _coconut_match_check_10 = False  # type: _coconut.bool  #775 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #775 (line in Coconut source)

        if TYPE_CHECKING:  #775 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #775 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #775 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #775 (line in Coconut source)
        if not _coconut_match_check_10:  #777 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #777 (line in Coconut source)
            if TYPE_CHECKING:  #777 (line in Coconut source)
                _coconut_match_set_name_path = _coconut_sentinel  #777 (line in Coconut source)
                _coconut_match_set_name_req = _coconut_sentinel  #777 (line in Coconut source)
                path = _coconut_sentinel  #777 (line in Coconut source)
                req = _coconut_sentinel  #777 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("req" in _coconut_match_kwargs)):  #777 (line in Coconut source)
                _coconut_match_temp_43 = _coconut_match_args[0]  #777 (line in Coconut source)
                _coconut_match_temp_44 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("req")  #777 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_43, Literal):  #777 (line in Coconut source)
                    _coconut_match_temp_45 = _coconut_match_temp_43 if _coconut_type(_coconut_match_temp_43) is Literal and _coconut.len(_coconut_match_temp_43) == 1 else _coconut_match_data_fields(_coconut_match_temp_43, Literal, 'Literal', 1)  #777 (line in Coconut source)
                    _coconut_match_set_name_req = _coconut_match_temp_44  #777 (line in Coconut source)
                    if _coconut_match_temp_45 is not None:  #777 (line in Coconut source)
                        _coconut_match_set_name_path = _coconut_match_temp_45[0]  #777 (line in Coconut source)
                        if not _coconut_match_kwargs:  #777 (line in Coconut source)
                            _coconut_match_check_10 = True  #777 (line in Coconut source)
            if _coconut_match_check_10:  #777 (line in Coconut source)
                path = _coconut_match_set_name_path  #777 (line in Coconut source)
                req = _coconut_match_set_name_req  #777 (line in Coconut source)

                if path == _path(req):  #777 (line in Coconut source)
                    return _coconut_tail_call_of(Just)([])  #777 (line in Coconut source)
                return nothing  #777 (line in Coconut source)

        if not _coconut_match_check_10:  #778 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #778 (line in Coconut source)
            if TYPE_CHECKING:  #778 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #778 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #778 (line in Coconut source)
                _coconut_match_set_name_req = _coconut_sentinel  #778 (line in Coconut source)
                func = _coconut_sentinel  #778 (line in Coconut source)
                req = _coconut_sentinel  #778 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("req" in _coconut_match_kwargs)):  #778 (line in Coconut source)
                _coconut_match_temp_46 = _coconut_match_args[0]  #778 (line in Coconut source)
                _coconut_match_temp_47 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("req")  #778 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_46, Function):  #778 (line in Coconut source)
                    _coconut_match_temp_48 = _coconut_match_temp_46 if _coconut_type(_coconut_match_temp_46) is Function and _coconut.len(_coconut_match_temp_46) == 1 else _coconut_match_data_fields(_coconut_match_temp_46, Function, 'Function', 1)  #778 (line in Coconut source)
                    _coconut_match_set_name_req = _coconut_match_temp_47  #778 (line in Coconut source)
                    if _coconut_match_temp_48 is not None:  #778 (line in Coconut source)
                        _coconut_match_set_name_func = _coconut_match_temp_48[0]  #778 (line in Coconut source)
                        if not _coconut_match_kwargs:  #778 (line in Coconut source)
                            _coconut_match_check_10 = True  #778 (line in Coconut source)
            if _coconut_match_check_10:  #778 (line in Coconut source)
                func = _coconut_match_set_name_func  #778 (line in Coconut source)
                req = _coconut_match_set_name_req  #778 (line in Coconut source)

                return _coconut_tail_call_of(func)(req)  #778 (line in Coconut source)

        if not _coconut_match_check_10:  #779 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #779 (line in Coconut source)
            if TYPE_CHECKING:  #779 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #779 (line in Coconut source)
                _coconut_match_set_name_pattern = _coconut_sentinel  #779 (line in Coconut source)
                _coconut_match_set_name_req = _coconut_sentinel  #779 (line in Coconut source)
                pattern = _coconut_sentinel  #779 (line in Coconut source)
                req = _coconut_sentinel  #779 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("req" in _coconut_match_kwargs)):  #779 (line in Coconut source)
                _coconut_match_temp_49 = _coconut_match_args[0]  #779 (line in Coconut source)
                _coconut_match_temp_50 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("req")  #779 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_49, Capture):  #779 (line in Coconut source)
                    _coconut_match_temp_51 = _coconut_match_temp_49 if _coconut_type(_coconut_match_temp_49) is Capture and _coconut.len(_coconut_match_temp_49) == 1 else _coconut_match_data_fields(_coconut_match_temp_49, Capture, 'Capture', 1)  #779 (line in Coconut source)
                    _coconut_match_set_name_req = _coconut_match_temp_50  #779 (line in Coconut source)
                    if _coconut_match_temp_51 is not None:  #779 (line in Coconut source)
                        _coconut_match_set_name_pattern = _coconut_match_temp_51[0]  #779 (line in Coconut source)
                        if not _coconut_match_kwargs:  #779 (line in Coconut source)
                            _coconut_match_check_10 = True  #779 (line in Coconut source)
            if _coconut_match_check_10:  #779 (line in Coconut source)
                pattern = _coconut_match_set_name_pattern  #779 (line in Coconut source)
                req = _coconut_match_set_name_req  #779 (line in Coconut source)

                return _coconut_tail_call_of(_match_segments)(pattern.split("/"), _without_repeats(["", *req.pathInfo]))  #779 (line in Coconut source)



        if _coconut_match_check_10 is False:  #775 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _match_route:', _coconut_match_args)  #775 (line in Coconut source)




def _without_repeats(segments: _coconut.typing.Sequence[str]) -> _coconut.typing.Sequence[str]:  #782 (line in Coconut source)
    """Without the empty segments that are from having several slashes in a row."""  #783 (line in Coconut source)
    return [segment for segment, after in zip(segments, [*segments[1:], None]) if segment or after != ""]  #784 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_without_repeats)  #782 (line in Coconut source)


@_coconut_tco  #787 (line in Coconut source)
def _match_segments(pattern: _coconut.typing.Sequence[str], segments: _coconut.typing.Sequence[str]) -> Maybe[_coconut.typing.Sequence[Param]]:  #787 (line in Coconut source)
    pairs = list(zip(pattern, segments))  #788 (line in Coconut source)
# (either can have a slash at its end)
    left = [*pattern[len(pairs):], *segments[len(pairs):]]  #790 (line in Coconut source)
    if any(left) or not all((wanted.startswith(":") or wanted == segment for wanted, segment in pairs)):  #791 (line in Coconut source)
        return nothing  #792 (line in Coconut source)
    return _coconut_tail_call_of(Just)([(wanted[1:], segment) for wanted, segment in reversed(pairs) if wanted.startswith(":")])  #793 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_match_segments)  #787 (line in Coconut source)


class _Route(_coconut.typing.NamedTuple("_Route", [("method", '_coconut.typing.Optional[StdMethod]'), ("pattern", 'RoutePattern'), ("action", 'ActionM[T.Any]'), ("limit", 'float'), ("handler", 'Maybe[Handler[T.Any]]')])):  #796 (line in Coconut source)
    __slots__ = ()  #796 (line in Coconut source)
    _coconut_is_data = True  #796 (line in Coconut source)
    __match_args__ = ('method', 'pattern', 'action', 'limit', 'handler')  #796 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #796 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #796 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #796 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #796 (line in Coconut source)
    def __eq__(self, other):  #796 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #796 (line in Coconut source)
    def __hash__(self):  #796 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #796 (line in Coconut source)
    if not TYPE_CHECKING:  #796 (line in Coconut source)
        method: _coconut.typing.Optional[StdMethod]  #796 (line in Coconut source)
        pattern: RoutePattern  #796 (line in Coconut source)
        action: ActionM[T.Any]  #796 (line in Coconut source)
        limit: float  #796 (line in Coconut source)
        handler: Maybe[Handler[T.Any]]  #796 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #796 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #796 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #796 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #796 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #796 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (method, pattern, action, limit, handler,) = _coconut.data_field_getters(5)  #796 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #796 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('method', 'pattern', 'action', 'limit', 'handler'))  #796 (line in Coconut source)


class ScottyState(_coconut.typing.NamedTuple("ScottyState", [("middlewares", '_coconut.typing.Sequence[Middleware]'), ("routes", '_coconut.typing.Sequence[_Route]'), ("handler", 'Maybe[Handler[T.Any]]'), ("limit", 'float')])):  #805 (line in Coconut source)
    """
    data ScottyState
    -- what a ScottyM puts together
    """  #814 (line in Coconut source)


#: defaultScottyState :: ScottyState
    __slots__ = ()  #805 (line in Coconut source)
    _coconut_is_data = True  #805 (line in Coconut source)
    __match_args__ = ('middlewares', 'routes', 'handler', 'limit')  #805 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #805 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #805 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #805 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #805 (line in Coconut source)
    def __eq__(self, other):  #805 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #805 (line in Coconut source)
    def __hash__(self):  #805 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #805 (line in Coconut source)
    if not TYPE_CHECKING:  #805 (line in Coconut source)
        middlewares: _coconut.typing.Sequence[Middleware]  #805 (line in Coconut source)
        routes: _coconut.typing.Sequence[_Route]  #805 (line in Coconut source)
        handler: Maybe[Handler[T.Any]]  #805 (line in Coconut source)
        limit: float  #805 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #805 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #805 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #805 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #805 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #805 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (middlewares, routes, handler, limit,) = _coconut.data_field_getters(4)  #805 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #805 (line in Coconut source)
    def __new__(cls,  #805 (line in Coconut source)
        middlewares: _coconut.typing.Sequence[Middleware]=[],  #806 (line in Coconut source)
        routes: _coconut.typing.Sequence[_Route]=[],  #807 (line in Coconut source)
        handler: Maybe[Handler[T.Any]]=nothing,  #808 (line in Coconut source)
        limit: float=float("inf")):  #809 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (middlewares, routes, handler, limit))  #805 (line in Coconut source)
    if not TYPE_CHECKING:  #805 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2], 3: __new__.__defaults__[3]}  #805 (line in Coconut source)
        _field_defaults = {"middlewares": __new__.__defaults__[0], "routes": __new__.__defaults__[1], "handler": __new__.__defaults__[2], "limit": __new__.__defaults__[3]}  #805 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('middlewares', 'routes', 'handler', 'limit'))  #805 (line in Coconut source)

defaultScottyState: ScottyState = ScottyState()  #818 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #818 (line in Coconut source)

#: type ScottyM = ScottyT IO
_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #821 (line in Coconut source)
if TYPE_CHECKING:  #821 (line in Coconut source)
    ScottyM: _coconut.typing.TypeAlias = 'State[ScottyState, _coconut_typevar_A_9]'  #821 (line in Coconut source)
else:  #821 (line in Coconut source)
    ScottyM = _coconut_type_alias('ScottyM', 'State[ScottyState, _coconut_typevar_A_9]', _coconut.globals(), None, None, (_coconut_typevar_A_9,))  #821 (line in Coconut source)



@_coconut_tco  #824 (line in Coconut source)
def middleware(added: Middleware) -> ScottyM[Unit]:  #824 (line in Coconut source)
    """
    middleware :: Middleware -> ScottyM ()
    -- for all of the routes, wherever this is. The first is the outermost.
    """  #828 (line in Coconut source)
    return _coconut_tail_call_of(modify)(lambda state: state._replace(middlewares=[*state.middlewares, added]))  #829 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(middleware)  #824 (line in Coconut source)


@_coconut_tco  #832 (line in Coconut source)
def defaultHandler(handler: Handler[T.Any]) -> ScottyM[Unit]:  #832 (line in Coconut source)
    """
    defaultHandler :: ErrorHandler IO -> ScottyM ()
    -- what the routes after this do with exceptions of a type:
    --  defaultHandler(Handler(def (e: ValueError) => status(status400)))
    """  #837 (line in Coconut source)
    return _coconut_tail_call_of(modify)(lambda state: state._replace(handler=Just(handler)))  #838 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(defaultHandler)  #832 (line in Coconut source)


@_coconut_tco  #841 (line in Coconut source)
def setMaxRequestBodySize(kilobytes: int) -> ScottyM[Unit]:  #841 (line in Coconut source)
    """
    setMaxRequestBodySize :: Kilobytes -> ScottyM ()
    -- for the routes after this
    """  #845 (line in Coconut source)
    if kilobytes <= 0:  #846 (line in Coconut source)
        raise ValueError("Requires request body size to be greater than 0")  #847 (line in Coconut source)
    return _coconut_tail_call_of(modify)(lambda state: state._replace(limit=kilobytes * 1024))  #848 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setMaxRequestBodySize)  #841 (line in Coconut source)


@_coconut_tco  #851 (line in Coconut source)
def _add_route(method_: _coconut.typing.Optional[StdMethod], pattern: _coconut.typing.Union[RoutePattern, str], action: ActionM[T.Any]) -> ScottyM[Unit]:  #851 (line in Coconut source)
    return _coconut_tail_call_of(modify)(lambda state: state._replace(routes=[*state.routes, _Route(  #852 (line in Coconut source)
        method_, Capture(pattern) if (isinstance)(pattern, str) else pattern, action, state.limit, state.handler)]))  #853 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_add_route)  #851 (line in Coconut source)


@_coconut_tco  #857 (line in Coconut source)
def addroute(method_: StdMethod, pattern: _coconut.typing.Union[RoutePattern, str], action: ActionM[T.Any]) -> ScottyM[Unit]:  #857 (line in Coconut source)
    """
    addroute :: StdMethod -> RoutePattern -> ActionM () -> ScottyM ()
    """  #860 (line in Coconut source)
    return _coconut_tail_call_of(_add_route)(method_, pattern, action)  #861 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(addroute)  #857 (line in Coconut source)


@_coconut_tco  #864 (line in Coconut source)
def matchAny(pattern: _coconut.typing.Union[RoutePattern, str], action: ActionM[T.Any]) -> ScottyM[Unit]:  #864 (line in Coconut source)
    """
    matchAny :: RoutePattern -> ActionM () -> ScottyM ()
    -- a route for every method
    """  #868 (line in Coconut source)
    return _coconut_tail_call_of(_add_route)(None, pattern, action)  #869 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(matchAny)  #864 (line in Coconut source)


@_coconut_tco  #872 (line in Coconut source)
def notFound(action: ActionM[T.Any]) -> ScottyM[Unit]:  #872 (line in Coconut source)
    """
    notFound :: ActionM () -> ScottyM ()
    -- for whatever no route before this answered, with a status of 404 unless
    --  the action sets another
    """  #877 (line in Coconut source)
    return _coconut_tail_call_of(matchAny)(Function(lambda req: Just([("path", _path(req)),])), (bind)(status(status404), (lambda _: action)))  #878 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(notFound)  #872 (line in Coconut source)


if TYPE_CHECKING:  #881 (line in Coconut source)
    _AddRoute: _coconut.typing.TypeAlias = '_coconut.typing.Callable[[_coconut.typing.Union[RoutePattern, str], ActionM[T.Any]], ScottyM[Unit]]'  #881 (line in Coconut source)
else:  #881 (line in Coconut source)
    _AddRoute = _coconut_type_alias('_AddRoute', '_coconut.typing.Callable[[_coconut.typing.Union[RoutePattern, str], ActionM[T.Any]], ScottyM[Unit]]', _coconut.globals())  #881 (line in Coconut source)


#: get :: RoutePattern -> ActionM () -> ScottyM ()
get: _AddRoute = _coconut_partial(addroute, GET())  #884 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #884 (line in Coconut source)
#: post :: RoutePattern -> ActionM () -> ScottyM ()
post: _AddRoute = _coconut_partial(addroute, POST())  #886 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #886 (line in Coconut source)
#: put :: RoutePattern -> ActionM () -> ScottyM ()
put: _AddRoute = _coconut_partial(addroute, PUT())  #888 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #888 (line in Coconut source)
#: delete :: RoutePattern -> ActionM () -> ScottyM ()
delete: _AddRoute = _coconut_partial(addroute, DELETE())  #890 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #890 (line in Coconut source)
#: patch :: RoutePattern -> ActionM () -> ScottyM ()
patch: _AddRoute = _coconut_partial(addroute, PATCH())  #892 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #892 (line in Coconut source)
#: options :: RoutePattern -> ActionM () -> ScottyM ()
options: _AddRoute = _coconut_partial(addroute, OPTIONS())  #894 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #894 (line in Coconut source)


# Running it:


class Options(_coconut.typing.NamedTuple("Options", [("verbose", 'int'), ("settings", 'Settings')])):  #900 (line in Coconut source)
    """
    data Options = Options {verbose :: Int, settings :: Settings}
    -- whether to say when it starts, and when a route throws something, and
    --  Warp's settings
    """  #905 (line in Coconut source)


#: defaultOptions :: Options
    __slots__ = ()  #900 (line in Coconut source)
    _coconut_is_data = True  #900 (line in Coconut source)
    __match_args__ = ('verbose', 'settings')  #900 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #900 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #900 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #900 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #900 (line in Coconut source)
    def __eq__(self, other):  #900 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #900 (line in Coconut source)
    def __hash__(self):  #900 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #900 (line in Coconut source)
    if not TYPE_CHECKING:  #900 (line in Coconut source)
        verbose: int  #900 (line in Coconut source)
        settings: Settings  #900 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #900 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #900 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #900 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #900 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #900 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (verbose, settings,) = _coconut.data_field_getters(2)  #900 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #900 (line in Coconut source)
    def __new__(cls, verbose: int=1, settings: Settings=defaultSettings):  #900 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (verbose, settings))  #900 (line in Coconut source)
    if not TYPE_CHECKING:  #900 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1]}  #900 (line in Coconut source)
        _field_defaults = {"verbose": __new__.__defaults__[0], "settings": __new__.__defaults__[1]}  #900 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('verbose', 'settings'))  #900 (line in Coconut source)

defaultOptions: Options = Options()  #909 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #909 (line in Coconut source)

if TYPE_CHECKING:  #911 (line in Coconut source)
    _RunAction: _coconut.typing.TypeAlias = '_coconut.typing.Callable[[ActionM[T.Any]], T.Any]'  #911 (line in Coconut source)
else:  #911 (line in Coconut source)
    _RunAction = _coconut_type_alias('_RunAction', '_coconut.typing.Callable[[ActionM[T.Any]], T.Any]', _coconut.globals())  #911 (line in Coconut source)



@_coconut_tco  #914 (line in Coconut source)
def _is_answered(handler: Maybe[Handler[T.Any]], verbose: int, run: _RunAction, action: ActionM[T.Any]) -> bool:  #914 (line in Coconut source)
    """Run an action, returning whether there's a response, rather than the next route having to be tried."""  #915 (line in Coconut source)
    try:  #916 (line in Coconut source)
        run(action)  #917 (line in Coconut source)
        return True  #918 (line in Coconut source)
    except SomeAsyncException:  #919 (line in Coconut source)
        raise  #920 (line in Coconut source)
    except Exception as exc:  #921 (line in Coconut source)
        return _coconut_tail_call_of(_recover)(handler, verbose, run, exc)  #922 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_answered)  #914 (line in Coconut source)


if TYPE_CHECKING:  #925 (line in Coconut source)
    @_coconut_tco  #925 (line in Coconut source)
    def _recover(handler: Maybe[Handler[T.Any]], verbose: int, run: _RunAction, exc: Exception) -> bool:  #925 (line in Coconut source)
        """The response for an exception."""  #925 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #925 (line in Coconut source)
else:  #925 (line in Coconut source)
    @_coconut_tco  #925 (line in Coconut source)
    @_coconut_match_params('1 handler, verbose, run, exc', {"handler": 'Maybe[Handler[T.Any]]', "verbose": 'int', "run": '_RunAction', "exc": 'Exception', "return": 'bool'})  #926 (line in Coconut source)
    def _recover(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #925 (line in Coconut source)
        """The response for an exception."""  #925 (line in Coconut source)

        _coconut_match_check_11 = False  # type: _coconut.bool  #925 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #925 (line in Coconut source)

        if TYPE_CHECKING:  #925 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #925 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #925 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #925 (line in Coconut source)
        if not _coconut_match_check_11:  #928 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #928 (line in Coconut source)
            if TYPE_CHECKING:  #928 (line in Coconut source)
                _coconut_match_set_name_exc = _coconut_sentinel  #928 (line in Coconut source)
                exc = _coconut_sentinel  #928 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 3) != ("exc" in _coconut_match_kwargs)):  #928 (line in Coconut source)
                _coconut_match_temp_52 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("exc")  #928 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_52, _Next):  #928 (line in Coconut source)
                    _coconut_match_set_name_exc = _coconut_match_temp_52  #928 (line in Coconut source)
                    if not _coconut_match_kwargs:  #928 (line in Coconut source)
                        _coconut_match_check_11 = True  #928 (line in Coconut source)
            if _coconut_match_check_11:  #928 (line in Coconut source)
                exc = _coconut_match_set_name_exc  #928 (line in Coconut source)

                return False  #928 (line in Coconut source)

        if not _coconut_match_check_11:  #929 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #929 (line in Coconut source)
            if TYPE_CHECKING:  #929 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #929 (line in Coconut source)
                _coconut_match_set_name_exc = _coconut_sentinel  #929 (line in Coconut source)
                exc = _coconut_sentinel  #929 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 3) != ("exc" in _coconut_match_kwargs)):  #929 (line in Coconut source)
                _coconut_match_temp_53 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("exc")  #929 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_53, _Finish):  #929 (line in Coconut source)
                    _coconut_match_set_name_exc = _coconut_match_temp_53  #929 (line in Coconut source)
                    if not _coconut_match_kwargs:  #929 (line in Coconut source)
                        _coconut_match_check_11 = True  #929 (line in Coconut source)
            if _coconut_match_check_11:  #929 (line in Coconut source)
                exc = _coconut_match_set_name_exc  #929 (line in Coconut source)

                return True  #929 (line in Coconut source)

        if not _coconut_match_check_11:  #930 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #930 (line in Coconut source)
            if TYPE_CHECKING:  #930 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #930 (line in Coconut source)
                _coconut_match_set_name_run = _coconut_sentinel  #930 (line in Coconut source)
                _coconut_match_set_name_exc = _coconut_sentinel  #930 (line in Coconut source)
                run = _coconut_sentinel  #930 (line in Coconut source)
                exc = _coconut_sentinel  #930 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 2) != ("run" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("exc" in _coconut_match_kwargs)):  #930 (line in Coconut source)
                _coconut_match_temp_54 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("run")  #930 (line in Coconut source)
                _coconut_match_temp_55 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("exc")  #930 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_55, _Redirect):  #930 (line in Coconut source)
                    _coconut_match_set_name_run = _coconut_match_temp_54  #930 (line in Coconut source)
                    _coconut_match_set_name_exc = _coconut_match_temp_55  #930 (line in Coconut source)
                    if not _coconut_match_kwargs:  #930 (line in Coconut source)
                        _coconut_match_check_11 = True  #930 (line in Coconut source)
            if _coconut_match_check_11:  #930 (line in Coconut source)
                run = _coconut_match_set_name_run  #930 (line in Coconut source)
                exc = _coconut_match_set_name_exc  #930 (line in Coconut source)

                run((bind)(status(exc.args[0]), (lambda _: setHeader("Location", exc.args[1]))))  #931 (line in Coconut source)
                return True  #932 (line in Coconut source)

        if not _coconut_match_check_11:  #933 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #933 (line in Coconut source)
            if TYPE_CHECKING:  #933 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #933 (line in Coconut source)
                _coconut_match_set_name_handler = _coconut_sentinel  #933 (line in Coconut source)
                _coconut_match_set_name_verbose = _coconut_sentinel  #933 (line in Coconut source)
                _coconut_match_set_name_run = _coconut_sentinel  #933 (line in Coconut source)
                _coconut_match_set_name_exc = _coconut_sentinel  #933 (line in Coconut source)
                handler = _coconut_sentinel  #933 (line in Coconut source)
                verbose = _coconut_sentinel  #933 (line in Coconut source)
                run = _coconut_sentinel  #933 (line in Coconut source)
                exc = _coconut_sentinel  #933 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 1) != ("verbose" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("run" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("exc" in _coconut_match_kwargs)):  #933 (line in Coconut source)
                _coconut_match_temp_56 = _coconut_match_args[0]  #933 (line in Coconut source)
                _coconut_match_temp_57 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("verbose")  #933 (line in Coconut source)
                _coconut_match_temp_58 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("run")  #933 (line in Coconut source)
                _coconut_match_temp_59 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("exc")  #933 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_56, Just):  #933 (line in Coconut source)
                    _coconut_match_temp_60 = _coconut_match_fields(_coconut_match_temp_56, Just, 'Just', 1)  #933 (line in Coconut source)
                    _coconut_match_set_name_verbose = _coconut_match_temp_57  #933 (line in Coconut source)
                    _coconut_match_set_name_run = _coconut_match_temp_58  #933 (line in Coconut source)
                    _coconut_match_set_name_exc = _coconut_match_temp_59  #933 (line in Coconut source)
                    if _coconut_match_temp_60 is not None:  #933 (line in Coconut source)
                        _coconut_match_set_name_handler = _coconut_match_temp_60[0]  #933 (line in Coconut source)
                        if not _coconut_match_kwargs:  #933 (line in Coconut source)
                            _coconut_match_check_11 = True  #933 (line in Coconut source)
            if _coconut_match_check_11:  #933 (line in Coconut source)
                handler = _coconut_match_set_name_handler  #933 (line in Coconut source)
                verbose = _coconut_match_set_name_verbose  #933 (line in Coconut source)
                run = _coconut_match_set_name_run  #933 (line in Coconut source)
                exc = _coconut_match_set_name_exc  #933 (line in Coconut source)
                if (isinstance)(exc, _handled_type(handler.handler)):  #933 (line in Coconut source)

                    return _coconut_tail_call_of(_is_answered)(nothing, verbose, run, handler.handler(exc))  #934 (line in Coconut source)
                else:  #933 (line in Coconut source)
                    _coconut_match_check_11 = False  #933 (line in Coconut source)

        if not _coconut_match_check_11:  #935 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #935 (line in Coconut source)
            if TYPE_CHECKING:  #935 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #935 (line in Coconut source)
                _coconut_match_set_name_run = _coconut_sentinel  #935 (line in Coconut source)
                _coconut_match_set_name_exc = _coconut_sentinel  #935 (line in Coconut source)
                run = _coconut_sentinel  #935 (line in Coconut source)
                exc = _coconut_sentinel  #935 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 2) != ("run" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("exc" in _coconut_match_kwargs)):  #935 (line in Coconut source)
                _coconut_match_temp_61 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("run")  #935 (line in Coconut source)
                _coconut_match_temp_62 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("exc")  #935 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_62, StatusError):  #935 (line in Coconut source)
                    _coconut_match_set_name_run = _coconut_match_temp_61  #935 (line in Coconut source)
                    _coconut_match_set_name_exc = _coconut_match_temp_62  #935 (line in Coconut source)
                    if not _coconut_match_kwargs:  #935 (line in Coconut source)
                        _coconut_match_check_11 = True  #935 (line in Coconut source)
            if _coconut_match_check_11:  #935 (line in Coconut source)
                run = _coconut_match_set_name_run  #935 (line in Coconut source)
                exc = _coconut_match_set_name_exc  #935 (line in Coconut source)

                title = "{_coconut_format_0} {_coconut_format_1}".format(_coconut_format_0=(exc.status.statusCode), _coconut_format_1=(_decode(exc.status.statusMessage)))  #936 (line in Coconut source)
                run((bind)(status(exc.status), (lambda _: html("<h1>{_coconut_format_0}</h1>{_coconut_format_1}".format(_coconut_format_0=(title), _coconut_format_1=(exc.message))))))  #937 (line in Coconut source)
                return True  #938 (line in Coconut source)

        if not _coconut_match_check_11:  #939 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #939 (line in Coconut source)
            if TYPE_CHECKING:  #939 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #939 (line in Coconut source)
                _coconut_match_set_name_run = _coconut_sentinel  #939 (line in Coconut source)
                _coconut_match_set_name_exc = _coconut_sentinel  #939 (line in Coconut source)
                run = _coconut_sentinel  #939 (line in Coconut source)
                exc = _coconut_sentinel  #939 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 2) != ("run" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("exc" in _coconut_match_kwargs)):  #939 (line in Coconut source)
                _coconut_match_temp_63 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("run")  #939 (line in Coconut source)
                _coconut_match_temp_64 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("exc")  #939 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_64, ScottyException):  #939 (line in Coconut source)
                    _coconut_match_set_name_run = _coconut_match_temp_63  #939 (line in Coconut source)
                    _coconut_match_set_name_exc = _coconut_match_temp_64  #939 (line in Coconut source)
                    if not _coconut_match_kwargs:  #939 (line in Coconut source)
                        _coconut_match_check_11 = True  #939 (line in Coconut source)
            if _coconut_match_check_11:  #939 (line in Coconut source)
                run = _coconut_match_set_name_run  #939 (line in Coconut source)
                exc = _coconut_match_set_name_exc  #939 (line in Coconut source)

                code, message = exc._response()  #940 (line in Coconut source)
                run((bind)(status(code), (lambda _: text(_decode(message)))))  #941 (line in Coconut source)
                return True  #942 (line in Coconut source)

        if not _coconut_match_check_11:  #943 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #943 (line in Coconut source)
            if TYPE_CHECKING:  #943 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #943 (line in Coconut source)
                _coconut_match_set_name_verbose = _coconut_sentinel  #943 (line in Coconut source)
                _coconut_match_set_name_run = _coconut_sentinel  #943 (line in Coconut source)
                _coconut_match_set_name_exc = _coconut_sentinel  #943 (line in Coconut source)
                verbose = _coconut_sentinel  #943 (line in Coconut source)
                run = _coconut_sentinel  #943 (line in Coconut source)
                exc = _coconut_sentinel  #943 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 1) != ("verbose" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("run" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("exc" in _coconut_match_kwargs)):  #943 (line in Coconut source)
                _coconut_match_temp_65 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("verbose")  #943 (line in Coconut source)
                _coconut_match_temp_66 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("run")  #943 (line in Coconut source)
                _coconut_match_temp_67 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("exc")  #943 (line in Coconut source)
                _coconut_match_set_name_verbose = _coconut_match_temp_65  #943 (line in Coconut source)
                _coconut_match_set_name_run = _coconut_match_temp_66  #943 (line in Coconut source)
                _coconut_match_set_name_exc = _coconut_match_temp_67  #943 (line in Coconut source)
                if not _coconut_match_kwargs:  #943 (line in Coconut source)
                    _coconut_match_check_11 = True  #943 (line in Coconut source)
            if _coconut_match_check_11:  #943 (line in Coconut source)
                verbose = _coconut_match_set_name_verbose  #943 (line in Coconut source)
                run = _coconut_match_set_name_run  #943 (line in Coconut source)
                exc = _coconut_match_set_name_exc  #943 (line in Coconut source)

                if verbose > 0:  #944 (line in Coconut source)
                    print("".join(_traceback.format_exception(type(exc), exc, exc.__traceback__)), file=_sys.stderr, end="")  #945 (line in Coconut source)
                run(status(status500))  #946 (line in Coconut source)
                return True  #947 (line in Coconut source)



        if _coconut_match_check_11 is False:  #925 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _recover:', _coconut_match_args)  #925 (line in Coconut source)




@_coconut_tco  #950 (line in Coconut source)
def _try_route(verbose: int, req: Request, body_: _Body, route: _Route) -> _coconut.typing.Optional[Response]:  #950 (line in Coconut source)
    """What a route answers, if it's for this request, and doesn't leave it to the next."""  #951 (line in Coconut source)
    if route.method is not None and renderStdMethod(route.method) != req.requestMethod:  #952 (line in Coconut source)
        return None  #953 (line in Coconut source)
    _coconut_case_match_to_2 = _match_route(route.pattern, req)  #954 (line in Coconut source)
    _coconut_case_match_check_2 = False  # type: _coconut.bool  #955 (line in Coconut source)
    if TYPE_CHECKING:  #955 (line in Coconut source)
        _coconut_case_match_to_2_orig = _coconut_case_match_to_2  #955 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_2, Nothing):  #955 (line in Coconut source)
        _coconut_match_temp_68 = _coconut_match_fields(_coconut_case_match_to_2, Nothing, 'Nothing', 0)  #955 (line in Coconut source)
        if _coconut_match_temp_68 is not None:  #955 (line in Coconut source)
            _coconut_case_match_check_2 = True  #955 (line in Coconut source)
    if _coconut_case_match_check_2 is True:  #955 (line in Coconut source)
        return None  #956 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #957 (line in Coconut source)
        if TYPE_CHECKING:  #957 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #957 (line in Coconut source)
            _coconut_match_set_name_params = _coconut_sentinel  #957 (line in Coconut source)
            params = _coconut_sentinel  #957 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, Just):  #957 (line in Coconut source)
            _coconut_match_temp_69 = _coconut_match_fields(_coconut_case_match_to_2, Just, 'Just', 1)  #957 (line in Coconut source)
            if _coconut_match_temp_69 is not None:  #957 (line in Coconut source)
                _coconut_match_set_name_params = _coconut_match_temp_69[0]  #957 (line in Coconut source)
                _coconut_case_match_check_2 = True  #957 (line in Coconut source)
        if _coconut_case_match_check_2:  #957 (line in Coconut source)
            params = _coconut_match_set_name_params  #957 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #957 (line in Coconut source)
            body_.limit = route.limit  # NOQA (as each route can have its own)  #958 (line in Coconut source)
            query = [(_decode(name), maybe("", _decode, value)) for name, value in req.queryString]  #959 (line in Coconut source)
            ref = unIO(newIORef(_ScottyResponse()))  #960 (line in Coconut source)
            env = ActionEnv(req, params, query, body_, ref)  #961 (line in Coconut source)
            answered = _is_answered(route.handler, verbose, lambda action: unIO(runReaderT(action, env)), route.action)  #962 (line in Coconut source)
            if answered:  #963 (line in Coconut source)
                return _coconut_tail_call_of(_make_response)(unIO(readIORef(ref)))  #963 (line in Coconut source)
            return None  #963 (line in Coconut source)


    if _coconut_case_match_check_2 is False:  #954 (line in Coconut source)
        if TYPE_CHECKING:  #954 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #954 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_2, Nothing) or _coconut.isinstance(_coconut_case_match_to_2, Just):  #954 (line in Coconut source)
                _coconut.match_already_handled()  #954 (line in Coconut source)
            else:  #954 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_2)  #954 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_2)  #954 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_try_route)  #950 (line in Coconut source)


def _find_response(verbose: int, routes: _coconut.typing.Sequence[_Route], req: Request) -> Response:  #966 (line in Coconut source)
    return next((found for found in map(_coconut_partial(_try_route, verbose, req, _Body(req)), routes) if found is not None), _not_found)  #967 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_find_response)  #966 (line in Coconut source)


_not_found: Response = responseLBS(status404, [("Content-Type", "text/html"),], b"<h1>404: File Not Found!</h1>")  #970 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #970 (line in Coconut source)


def _application(verbose: int, state: ScottyState) -> Application:  #973 (line in Coconut source)
    return reduce(lambda app, added: added(app), reversed(state.middlewares), lambda req, respond:  #974 (line in Coconut source)
        ((bind)(IO(lambda: _find_response(verbose, state.routes, req)), respond)))  #975 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_application)  #973 (line in Coconut source)


@_coconut_tco  #979 (line in Coconut source)
def scottyApp(defs: ScottyM[T.Any]) -> IO[Application]:  #979 (line in Coconut source)
    """
    scottyApp :: ScottyM () -> IO Application
    -- to run some other way, or to test (see Test.Hspec.Wai)
    """  #983 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _application(1, execState(defs, defaultScottyState)))  #984 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(scottyApp)  #979 (line in Coconut source)


@_coconut_tco  #987 (line in Coconut source)
def _start(opts: Options, defs: ScottyM[T.Any], run: _coconut.typing.Callable[[Application], IO[Unit]]) -> IO[Unit]:  #987 (line in Coconut source)
    app = _application(opts.verbose, execState(defs, defaultScottyState))  #988 (line in Coconut source)
    banner = "Setting phasers to stun... (port {_coconut_format_0}) (ctrl-c to quit)".format(_coconut_format_0=(getPort(opts.settings)))  #989 (line in Coconut source)
    return _coconut_tail_call_of((bind))((putStrLn(banner) if opts.verbose > 0 else IO.__pure__(())), (lambda _: run(app)))  #990 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_start)  #987 (line in Coconut source)


@_coconut_tco  #993 (line in Coconut source)
def scottyOpts(opts: Options, defs: ScottyM[T.Any]) -> IO[Unit]:  #993 (line in Coconut source)
    """
    scottyOpts :: Options -> ScottyM () -> IO ()
    """  #996 (line in Coconut source)
    return _coconut_tail_call_of(_start)(opts, defs, _coconut_partial(runSettings, opts.settings))  #997 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(scottyOpts)  #993 (line in Coconut source)


@_coconut_tco  #1000 (line in Coconut source)
def scottySocket(opts: Options, sock: T.Any, defs: ScottyM[T.Any]) -> IO[Unit]:  #1000 (line in Coconut source)
    """
    scottySocket :: Options -> Socket -> ScottyM () -> IO ()
    """  #1003 (line in Coconut source)
    return _coconut_tail_call_of(_start)(opts, defs, _coconut_partial(runSettingsSocket, opts.settings, sock))  #1004 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(scottySocket)  #1000 (line in Coconut source)


@_coconut_tco  #1007 (line in Coconut source)
def scotty(port: Port, defs: ScottyM[T.Any]) -> IO[Unit]:  #1007 (line in Coconut source)
    """
    scotty :: Port -> ScottyM () -> IO ()
    """  #1010 (line in Coconut source)
    return _coconut_tail_call_of(scottyOpts)(defaultOptions._replace(settings=setPort(port, defaultSettings)), defs)  #1011 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(scotty)  #1007 (line in Coconut source)


__all__ = [  #1014 (line in Coconut source)
    "catch",  #1015 (line in Coconut source)
    "raise_",  #1016 (line in Coconut source)
    "Content",  #1017 (line in Coconut source)
    "ActionEnv",  #1018 (line in Coconut source)
    "StatusError",  #1019 (line in Coconut source)
    "ScottyException",  #1020 (line in Coconut source)
    "RequestTooLarge",  #1021 (line in Coconut source)
    "MalformedJSON",  #1022 (line in Coconut source)
    "MalformedForm",  #1023 (line in Coconut source)
    "FailedToParseJSON",  #1024 (line in Coconut source)
    "PathParameterNotFound",  #1025 (line in Coconut source)
    "QueryParameterNotFound",  #1026 (line in Coconut source)
    "FormFieldNotFound",  #1027 (line in Coconut source)
    "FailedToParseParameter",  #1028 (line in Coconut source)
    "WaiRequestParseException",  #1029 (line in Coconut source)
    "throw",  #1030 (line in Coconut source)
    "raiseStatus",  #1031 (line in Coconut source)
    "next_",  #1032 (line in Coconut source)
    "finish",  #1033 (line in Coconut source)
    "redirect",  #1034 (line in Coconut source)
    "redirect300",  #1035 (line in Coconut source)
    "redirect301",  #1036 (line in Coconut source)
    "redirect302",  #1037 (line in Coconut source)
    "redirect303",  #1038 (line in Coconut source)
    "redirect304",  #1039 (line in Coconut source)
    "redirect307",  #1040 (line in Coconut source)
    "redirect308",  #1041 (line in Coconut source)
    "rescue",  #1042 (line in Coconut source)
    "liftAndCatchIO",  #1043 (line in Coconut source)
    "request",  #1044 (line in Coconut source)
    "header",  #1045 (line in Coconut source)
    "headers",  #1046 (line in Coconut source)
    "body",  #1047 (line in Coconut source)
    "bodyReader",  #1048 (line in Coconut source)
    "jsonData",  #1049 (line in Coconut source)
    "formData",  #1050 (line in Coconut source)
    "parseParam",  #1051 (line in Coconut source)
    "parseParamList",  #1052 (line in Coconut source)
    "pathParam",  #1053 (line in Coconut source)
    "queryParam",  #1054 (line in Coconut source)
    "formParam",  #1055 (line in Coconut source)
    "pathParamMaybe",  #1056 (line in Coconut source)
    "queryParamMaybe",  #1057 (line in Coconut source)
    "formParamMaybe",  #1058 (line in Coconut source)
    "captureParam",  #1059 (line in Coconut source)
    "captureParamMaybe",  #1060 (line in Coconut source)
    "pathParams",  #1061 (line in Coconut source)
    "captureParams",  #1062 (line in Coconut source)
    "queryParams",  #1063 (line in Coconut source)
    "formParams",  #1064 (line in Coconut source)
    "files",  #1065 (line in Coconut source)
    "filesOpts",  #1066 (line in Coconut source)
    "status",  #1067 (line in Coconut source)
    "addHeader",  #1068 (line in Coconut source)
    "setHeader",  #1069 (line in Coconut source)
    "text",  #1070 (line in Coconut source)
    "html",  #1071 (line in Coconut source)
    "json",  #1072 (line in Coconut source)
    "file",  #1073 (line in Coconut source)
    "stream",  #1074 (line in Coconut source)
    "raw",  #1075 (line in Coconut source)
    "nested",  #1076 (line in Coconut source)
    "getResponseStatus",  #1077 (line in Coconut source)
    "getResponseHeaders",  #1078 (line in Coconut source)
    "getResponseContent",  #1079 (line in Coconut source)
    "RoutePattern",  #1080 (line in Coconut source)
    "capture",  #1081 (line in Coconut source)
    "literal",  #1082 (line in Coconut source)
    "function",  #1083 (line in Coconut source)
    "regex",  #1084 (line in Coconut source)
    "ScottyState",  #1085 (line in Coconut source)
    "defaultScottyState",  #1086 (line in Coconut source)
    "middleware",  #1087 (line in Coconut source)
    "defaultHandler",  #1088 (line in Coconut source)
    "setMaxRequestBodySize",  #1089 (line in Coconut source)
    "addroute",  #1090 (line in Coconut source)
    "matchAny",  #1091 (line in Coconut source)
    "notFound",  #1092 (line in Coconut source)
    "get",  #1093 (line in Coconut source)
    "post",  #1094 (line in Coconut source)
    "put",  #1095 (line in Coconut source)
    "delete",  #1096 (line in Coconut source)
    "patch",  #1097 (line in Coconut source)
    "options",  #1098 (line in Coconut source)
    "Options",  #1099 (line in Coconut source)
    "defaultOptions",  #1100 (line in Coconut source)
    "scottyApp",  #1101 (line in Coconut source)
    "scottyOpts",  #1102 (line in Coconut source)
    "scottySocket",  #1103 (line in Coconut source)
    "scotty",  #1104 (line in Coconut source)
    "Param",  #1105 (line in Coconut source)
    "ActionM",  #1106 (line in Coconut source)
    "ScottyM",  #1107 (line in Coconut source)
    "ContentBuilder",  #1108 (line in Coconut source)
    "ContentFile",  #1109 (line in Coconut source)
    "ContentStream",  #1110 (line in Coconut source)
    "ContentResponse",  #1111 (line in Coconut source)
    "Capture",  #1112 (line in Coconut source)
    "Literal",  #1113 (line in Coconut source)
    "Function",  #1114 (line in Coconut source)
    "liftIO",  #1115 (line in Coconut source)
    "Handler"]  #1116 (line in Coconut source)
