#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x9675a82e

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
from prelude.Network.HTTP.Types.Status import status302  #51 (line in Coconut source)
from prelude.Network.HTTP.Types.Status import status400  #51 (line in Coconut source)
from prelude.Network.HTTP.Types.Status import status404  #51 (line in Coconut source)
from prelude.Network.HTTP.Types.Status import status413  #51 (line in Coconut source)
from prelude.Network.HTTP.Types.Status import status422  #51 (line in Coconut source)
from prelude.Network.HTTP.Types.Status import status500  #51 (line in Coconut source)
from prelude.Network.Wai import Application  #61 (line in Coconut source)
from prelude.Network.Wai import Middleware  #61 (line in Coconut source)
from prelude.Network.Wai import Request  #61 (line in Coconut source)
from prelude.Network.Wai import Response  #61 (line in Coconut source)
from prelude.Network.Wai import ResponseReceived  #61 (line in Coconut source)
from prelude.Network.Wai import StreamingBody  #61 (line in Coconut source)
from prelude.Network.Wai import responseBuilder  #61 (line in Coconut source)
from prelude.Network.Wai import responseFile  #61 (line in Coconut source)
from prelude.Network.Wai import responseLBS  #61 (line in Coconut source)
from prelude.Network.Wai import responseStream  #61 (line in Coconut source)
from prelude.Network.Wai import setRequestBodyChunks  #61 (line in Coconut source)
from prelude.Network.Wai.Handler.Warp import Port  #62 (line in Coconut source)
from prelude.Network.Wai.Handler.Warp import Settings  #62 (line in Coconut source)
from prelude.Network.Wai.Handler.Warp import defaultSettings  #62 (line in Coconut source)
from prelude.Network.Wai.Handler.Warp import getPort  #62 (line in Coconut source)
from prelude.Network.Wai.Handler.Warp import runSettings  #62 (line in Coconut source)
from prelude.Network.Wai.Handler.Warp import runSettingsSocket  #62 (line in Coconut source)
from prelude.Network.Wai.Handler.Warp import setPort  #62 (line in Coconut source)
from prelude.Network.Wai.Parse import FileInfo  #63 (line in Coconut source)
from prelude.Network.Wai.Parse import ParseRequestBodyOptions  #63 (line in Coconut source)
from prelude.Network.Wai.Parse import RequestParseException  #63 (line in Coconut source)
from prelude.Network.Wai.Parse import defaultParseRequestBodyOptions  #63 (line in Coconut source)
from prelude.Network.Wai.Parse import lbsBackEnd  #63 (line in Coconut source)
from prelude.Network.Wai.Parse import parseRequestBodyEx  #63 (line in Coconut source)
from prelude.Network.Wai.Parse import tempFileBackEnd  #63 (line in Coconut source)
from prelude.Text.Read import readEither  #72 (line in Coconut source)
from prelude.Text.Regex import matchRegexAll  #73 (line in Coconut source)
from prelude.Text.Regex import mkRegex  #73 (line in Coconut source)
from prelude.util import unalias  #74 (line in Coconut source)
import prelude.Data.Aeson as _Aeson  #75 (line in Coconut source)


#: type Param = (Text, Text)
if TYPE_CHECKING:  #79 (line in Coconut source)
    Param: _coconut.typing.TypeAlias = '(_coconut.typing.Tuple[str, str])'  #79 (line in Coconut source)
else:  #79 (line in Coconut source)
    Param = _coconut_type_alias('Param', '(_coconut.typing.Tuple[str, str])', _coconut.globals())  #79 (line in Coconut source)



# What a route's action has to work with:

class _coconut_union_Content(_coconut.union_base):  #84 (line in Coconut source)
    """
    data Content
        = ContentBuilder Builder | ContentFile FilePath | ContentStream StreamingBody | ContentResponse Response
    -- the body of a response, so far
    """  #89 (line in Coconut source)
    __slots__ = ()  #84 (line in Coconut source)
    if TYPE_CHECKING:  #84 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[ContentBuilder], _coconut.typing.Type[ContentFile], _coconut.typing.Type[ContentStream], _coconut.typing.Type[ContentResponse]], ...]]'  #84 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Content]]'  #84 (line in Coconut source)
    else:  #84 (line in Coconut source)
        _coconut_union_variants = ('ContentBuilder', 'ContentFile', 'ContentStream', 'ContentResponse')  #84 (line in Coconut source)
_coconut.class_named(_coconut_py_str('Content'))(_coconut_union_Content)  #84 (line in Coconut source)
class ContentBuilder(_coconut_union_Content, _coconut.typing.NamedTuple("ContentBuilder", [("builder", 'Builder')]), _coconut.union_variant):  #90 (line in Coconut source)
    __slots__ = ()  #90 (line in Coconut source)
    _coconut_is_data = True  #90 (line in Coconut source)
    __match_args__ = ('builder',)  #90 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #90 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #90 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #90 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #90 (line in Coconut source)
    def __eq__(self, other):  #90 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #90 (line in Coconut source)
    def __hash__(self):  #90 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #90 (line in Coconut source)
    if not TYPE_CHECKING:  #90 (line in Coconut source)
        builder: Builder  #90 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #90 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #90 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #90 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #90 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #90 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (builder,) = _coconut.data_field_getters(1)  #90 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #90 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('builder',))  #90 (line in Coconut source)
class ContentFile(_coconut_union_Content, _coconut.typing.NamedTuple("ContentFile", [("path", 'str')]), _coconut.union_variant):  #91 (line in Coconut source)
    __slots__ = ()  #91 (line in Coconut source)
    _coconut_is_data = True  #91 (line in Coconut source)
    __match_args__ = ('path',)  #91 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #91 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #91 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #91 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #91 (line in Coconut source)
    def __eq__(self, other):  #91 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #91 (line in Coconut source)
    def __hash__(self):  #91 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #91 (line in Coconut source)
    if not TYPE_CHECKING:  #91 (line in Coconut source)
        path: str  #91 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #91 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #91 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #91 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #91 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #91 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (path,) = _coconut.data_field_getters(1)  #91 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #91 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('path',))  #91 (line in Coconut source)
class ContentStream(_coconut_union_Content, _coconut.typing.NamedTuple("ContentStream", [("body", 'StreamingBody')]), _coconut.union_variant):  #92 (line in Coconut source)
    __slots__ = ()  #92 (line in Coconut source)
    _coconut_is_data = True  #92 (line in Coconut source)
    __match_args__ = ('body',)  #92 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #92 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #92 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #92 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #92 (line in Coconut source)
    def __eq__(self, other):  #92 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #92 (line in Coconut source)
    def __hash__(self):  #92 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #92 (line in Coconut source)
    if not TYPE_CHECKING:  #92 (line in Coconut source)
        body: StreamingBody  #92 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #92 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #92 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #92 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #92 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #92 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (body,) = _coconut.data_field_getters(1)  #92 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #92 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('body',))  #92 (line in Coconut source)
class ContentResponse(_coconut_union_Content, _coconut.typing.NamedTuple("ContentResponse", [("res", 'Response')]), _coconut.union_variant):  #93 (line in Coconut source)
    __slots__ = ()  #93 (line in Coconut source)
    _coconut_is_data = True  #93 (line in Coconut source)
    __match_args__ = ('res',)  #93 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #93 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #93 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #93 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #93 (line in Coconut source)
    def __eq__(self, other):  #93 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #93 (line in Coconut source)
    def __hash__(self):  #93 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #93 (line in Coconut source)
    if not TYPE_CHECKING:  #93 (line in Coconut source)
        res: Response  #93 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #93 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #93 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #93 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #93 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #93 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (res,) = _coconut.data_field_getters(1)  #93 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #93 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('res',))  #93 (line in Coconut source)


if TYPE_CHECKING:  #84 (line in Coconut source)
    Content = ContentBuilder | ContentFile | ContentStream | ContentResponse  #84 (line in Coconut source)
else:  #84 (line in Coconut source)
    _coconut_union_Content.__union_variants__ = (ContentBuilder, ContentFile, ContentStream, ContentResponse)  #84 (line in Coconut source)
    _coconut_union_Content.__union__ = _coconut_union_Content  #84 (line in Coconut source)
    Content = _coconut_union_Content  #84 (line in Coconut source)

class _ScottyResponse(_coconut.typing.NamedTuple("_ScottyResponse", [("srStatus", 'Status'), ("srHeaders", 'ResponseHeaders'), ("srContent", 'Content')])):  #96 (line in Coconut source)
    __slots__ = ()  #96 (line in Coconut source)
    _coconut_is_data = True  #96 (line in Coconut source)
    __match_args__ = ('srStatus', 'srHeaders', 'srContent')  #96 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #96 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #96 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #96 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #96 (line in Coconut source)
    def __eq__(self, other):  #96 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #96 (line in Coconut source)
    def __hash__(self):  #96 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #96 (line in Coconut source)
    if not TYPE_CHECKING:  #96 (line in Coconut source)
        srStatus: Status  #96 (line in Coconut source)
        srHeaders: ResponseHeaders  #96 (line in Coconut source)
        srContent: Content  #96 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #96 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #96 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #96 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #96 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #96 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (srStatus, srHeaders, srContent,) = _coconut.data_field_getters(3)  #96 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #96 (line in Coconut source)
    def __new__(cls,  #96 (line in Coconut source)
        srStatus: Status=status200,  #97 (line in Coconut source)
        srHeaders: ResponseHeaders=[],  #98 (line in Coconut source)
        srContent: Content=ContentBuilder(byteString(b""))):  #99 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (srStatus, srHeaders, srContent))  #96 (line in Coconut source)
    if not TYPE_CHECKING:  #96 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2]}  #96 (line in Coconut source)
        _field_defaults = {"srStatus": __new__.__defaults__[0], "srHeaders": __new__.__defaults__[1], "srContent": __new__.__defaults__[2]}  #96 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('srStatus', 'srHeaders', 'srContent'))  #96 (line in Coconut source)


class _Body():  #103 (line in Coconut source)
    """A request's body, which any number of routes can read, as long as they read all of it."""  #104 (line in Coconut source)
    __slots__ = ("request", "limit", "whole", "size")  #105 (line in Coconut source)

    def __init__(self, req: Request) -> None:  #107 (line in Coconut source)
        self.request = req  # NOQA (a body's state)  #108 (line in Coconut source)
        self.whole: _coconut.typing.Optional[bytes] = None  # NOQA (all of it, once it's been read)  #109 (line in Coconut source)
        self.size = 0  # NOQA (how much of it has been read)  #110 (line in Coconut source)
        self.limit = float("inf")  # NOQA (how big it can be)  #111 (line in Coconut source)


    def chunk(self) -> bytes:  #113 (line in Coconut source)
        """The next piece of it."""  #114 (line in Coconut source)
        if self.whole is not None:  #115 (line in Coconut source)
            raise RuntimeError("bodyReader: the body was read already")  #116 (line in Coconut source)
        piece = unIO(self.request.requestBody)  #117 (line in Coconut source)
        self.size += len(piece)  # NOQA (a body's state)  #118 (line in Coconut source)
        if self.size > self.limit:  #119 (line in Coconut source)
            raise RequestTooLarge()  #120 (line in Coconut source)
        return piece  #121 (line in Coconut source)


    @_coconut_tco  #123 (line in Coconut source)
    def read(self) -> bytes:  #123 (line in Coconut source)
        if self.whole is None:  #124 (line in Coconut source)
            self.whole = b"".join(iter(self.chunk, b""))  # NOQA (as above)  #125 (line in Coconut source)
        return _coconut_tail_call_of(T.cast)(bytes, self.whole)  #126 (line in Coconut source)


    @_coconut_tco  #128 (line in Coconut source)
    def again(self) -> Request:  #128 (line in Coconut source)
        """The request, with the body to be read from the start."""  #129 (line in Coconut source)
        pieces = iter([self.read(),])  #130 (line in Coconut source)
        return _coconut_tail_call_of(setRequestBodyChunks)(IO(lambda: next(pieces, b"")), self.request)  #131 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #131 (line in Coconut source)

class ActionEnv(_coconut.typing.NamedTuple("ActionEnv", [("envReq", 'Request'), ("envPathParams", '_coconut.typing.Sequence[Param]'), ("envQueryParams", '_coconut.typing.Sequence[Param]'), ("envBody", '_Body'), ("envResponse", 'IORef[_ScottyResponse]')])):  #134 (line in Coconut source)
    """What an action works with."""  #141 (line in Coconut source)


#: type ActionM = ActionT IO
#: -- what a route does: reads the request, and puts together a response
    __slots__ = ()  #134 (line in Coconut source)
    _coconut_is_data = True  #134 (line in Coconut source)
    __match_args__ = ('envReq', 'envPathParams', 'envQueryParams', 'envBody', 'envResponse')  #134 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #134 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #134 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #134 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #134 (line in Coconut source)
    def __eq__(self, other):  #134 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #134 (line in Coconut source)
    def __hash__(self):  #134 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #134 (line in Coconut source)
    if not TYPE_CHECKING:  #134 (line in Coconut source)
        envReq: Request  #134 (line in Coconut source)
        envPathParams: _coconut.typing.Sequence[Param]  #134 (line in Coconut source)
        envQueryParams: _coconut.typing.Sequence[Param]  #134 (line in Coconut source)
        envBody: _Body  #134 (line in Coconut source)
        envResponse: IORef[_ScottyResponse]  #134 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #134 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #134 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #134 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #134 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #134 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (envReq, envPathParams, envQueryParams, envBody, envResponse,) = _coconut.data_field_getters(5)  #134 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #134 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('envReq', 'envPathParams', 'envQueryParams', 'envBody', 'envResponse'))  #134 (line in Coconut source)

_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #146 (line in Coconut source)
if TYPE_CHECKING:  #146 (line in Coconut source)
    ActionM: _coconut.typing.TypeAlias = 'ReaderT[ActionEnv, IO, _coconut_typevar_A_0]'  #146 (line in Coconut source)
else:  #146 (line in Coconut source)
    ActionM = _coconut_type_alias('ActionM', 'ReaderT[ActionEnv, IO, _coconut_typevar_A_0]', _coconut.globals(), None, None, (_coconut_typevar_A_0,))  #146 (line in Coconut source)



# Exceptions:

class _ActionError(Exception):  #151 (line in Coconut source)
    """What next_, finish, and redirect throw."""  #152 (line in Coconut source)


class _Next(_ActionError):  #155 (line in Coconut source)
    """Go on to the next route."""  #156 (line in Coconut source)


class _Finish(_ActionError):  #159 (line in Coconut source)
    """Leave the response as it is."""  #160 (line in Coconut source)


class _Redirect(_ActionError):  #163 (line in Coconut source)
    """Go somewhere else."""  #164 (line in Coconut source)


class StatusError(Exception):  #167 (line in Coconut source)
    """
    data StatusError = StatusError Status Text
    -- what raiseStatus throws
    """  #171 (line in Coconut source)

    def __init__(self, status: Status, message: str) -> None:  #173 (line in Coconut source)
        super().__init__(status, message)  #174 (line in Coconut source)
        self.status = status  # NOQA (an exception's fields)  #175 (line in Coconut source)
        self.message = message  # NOQA (an exception's fields)  #176 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  # NOQA (an exception's fields)  #176 (line in Coconut source)

class ScottyException(Exception):  #179 (line in Coconut source)
    """
    data ScottyException
        = RequestTooLarge
        | MalformedJSON ByteString Text
        | FailedToParseJSON ByteString Text
        | PathParameterNotFound Text
        | QueryParameterNotFound Text
        | FormFieldNotFound Text
        | FailedToParseParameter Text Text Text
        | WaiRequestParseException RequestParseException
    -- each of which is a subclass, and has a response to go with it
    """  #191 (line in Coconut source)

    def _response(self) -> (_coconut.typing.Tuple[Status, bytes]):  #193 (line in Coconut source)
        return (status400, str(self).encode())  #193 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #193 (line in Coconut source)

class RequestTooLarge(ScottyException):  #196 (line in Coconut source)
    """RequestTooLarge :: ScottyException"""  #197 (line in Coconut source)

    def __str__(self) -> str:  #199 (line in Coconut source)
        return "Request body is too large"  #199 (line in Coconut source)


    def _response(self) -> (_coconut.typing.Tuple[Status, bytes]):  #201 (line in Coconut source)
        return (status413, str(self).encode())  #201 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #201 (line in Coconut source)

class MalformedJSON(ScottyException):  #204 (line in Coconut source)
    """MalformedJSON :: ByteString -> Text -> ScottyException"""  #205 (line in Coconut source)

    def __str__(self) -> str:  #207 (line in Coconut source)
        return "jsonData: malformed\nBody: {_coconut_format_0}\nError: {_coconut_format_1}\n".format(_coconut_format_0=(self.args[0].decode('utf-8', 'replace')), _coconut_format_1=(self.args[1]))  #207 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #207 (line in Coconut source)

class FailedToParseJSON(ScottyException):  #210 (line in Coconut source)
    """FailedToParseJSON :: ByteString -> Text -> ScottyException"""  #211 (line in Coconut source)

    def __str__(self) -> str:  #213 (line in Coconut source)
        return "jsonData: failed to parse\nBody: {_coconut_format_0}\nError: {_coconut_format_1}\n".format(_coconut_format_0=(self.args[0].decode('utf-8', 'replace')), _coconut_format_1=(self.args[1]))  #213 (line in Coconut source)


    def _response(self) -> (_coconut.typing.Tuple[Status, bytes]):  #215 (line in Coconut source)
        return (status422, str(self).encode())  #215 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #215 (line in Coconut source)

class PathParameterNotFound(ScottyException):  #218 (line in Coconut source)
    """PathParameterNotFound :: Text -> ScottyException"""  #219 (line in Coconut source)

    def __str__(self) -> str:  #221 (line in Coconut source)
        return "Path parameter {_coconut_format_0} not found".format(_coconut_format_0=(self.args[0]))  #221 (line in Coconut source)


    def _response(self) -> (_coconut.typing.Tuple[Status, bytes]):  #223 (line in Coconut source)
        return (status500, str(self).encode())  #223 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #223 (line in Coconut source)

class QueryParameterNotFound(ScottyException):  #226 (line in Coconut source)
    """QueryParameterNotFound :: Text -> ScottyException"""  #227 (line in Coconut source)

    def __str__(self) -> str:  #229 (line in Coconut source)
        return "Query parameter {_coconut_format_0} not found".format(_coconut_format_0=(self.args[0]))  #229 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #229 (line in Coconut source)

class FormFieldNotFound(ScottyException):  #232 (line in Coconut source)
    """FormFieldNotFound :: Text -> ScottyException"""  #233 (line in Coconut source)

    def __str__(self) -> str:  #235 (line in Coconut source)
        return "Form field {_coconut_format_0} not found".format(_coconut_format_0=(self.args[0]))  #235 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #235 (line in Coconut source)

class FailedToParseParameter(ScottyException):  #238 (line in Coconut source)
    """FailedToParseParameter :: Text -> Text -> Text -> ScottyException"""  #239 (line in Coconut source)

    def __str__(self) -> str:  #241 (line in Coconut source)
        return "Failed to parse parameter {_coconut_format_0} {_coconut_format_1} : {_coconut_format_2}".format(_coconut_format_0=(self.args[0]), _coconut_format_1=(self.args[1]), _coconut_format_2=(self.args[2]))  #241 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #241 (line in Coconut source)

class WaiRequestParseException(ScottyException):  #244 (line in Coconut source)
    """WaiRequestParseException :: RequestParseException -> ScottyException"""  #245 (line in Coconut source)

    def __str__(self) -> str:  #247 (line in Coconut source)
        return "wai-extra Exception: {_coconut_format_0}".format(_coconut_format_0=(self.args[0]))  #247 (line in Coconut source)


    def _response(self) -> (_coconut.typing.Tuple[Status, bytes]):  #249 (line in Coconut source)
        return (status413, str(self).encode())  #249 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #249 (line in Coconut source)

@_coconut_tco  #252 (line in Coconut source)
def throw(exc: BaseException) -> ActionM[T.Any]:  #252 (line in Coconut source)
    """
    throw :: Exception e => e -> ActionM a
    """  #255 (line in Coconut source)
    return _coconut_tail_call_of(liftIO)(throwIO(exc))  #256 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(throw)  #252 (line in Coconut source)


@_coconut_tco  #259 (line in Coconut source)
def raiseStatus(code: Status, message: str) -> ActionM[T.Any]:  #259 (line in Coconut source)
    """
    raiseStatus :: Status -> Text -> ActionM a
    """  #262 (line in Coconut source)
    return _coconut_tail_call_of(throw)(StatusError(code, message))  #263 (line in Coconut source)


#: raise :: Text -> ActionM a
#: -- raiseStatus(status500)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(raiseStatus)  #259 (line in Coconut source)


raise_: _coconut.typing.Callable[[str], ActionM[T.Any]] = _coconut_partial(raiseStatus, status500)  #268 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #268 (line in Coconut source)

#: next :: ActionM ()
#: -- gives up on this route, and goes on to the next one that matches
next_: ActionM[T.Any] = liftIO(IO(lambda: _raise(_Next())))  #272 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #272 (line in Coconut source)

#: finish :: ActionM a
#: -- stops here, with the response as it is
finish: ActionM[T.Any] = liftIO(IO(lambda: _raise(_Finish())))  #276 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #276 (line in Coconut source)


def _raise(exc: Exception) -> T.Any:  #279 (line in Coconut source)
    raise exc  #280 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_raise)  #279 (line in Coconut source)


@_coconut_tco  #283 (line in Coconut source)
def redirect(url: str) -> ActionM[T.Any]:  #283 (line in Coconut source)
    """
    redirect :: Text -> ActionM a
    """  #286 (line in Coconut source)
    return _coconut_tail_call_of(throw)(_Redirect(url))  #287 (line in Coconut source)


#: rescue :: Exception e => ActionM a -> (e -> ActionM a) -> ActionM a
if not TYPE_CHECKING: _coconut_lazy_annotate_def(redirect)  #283 (line in Coconut source)


rescue = catch  #291 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #294 (line in Coconut source)

@_coconut_tco  #294 (line in Coconut source)
def liftAndCatchIO(action: IO[_coconut_typevar_A_1]) -> ActionM[_coconut_typevar_A_1]:  #294 (line in Coconut source)
    """
    liftAndCatchIO :: IO a -> ActionM a
    """  #297 (line in Coconut source)
    return _coconut_tail_call_of(liftIO)(action)  #298 (line in Coconut source)


# The request:

#: request :: ActionM Request
if not TYPE_CHECKING: _coconut_lazy_annotate_def(liftAndCatchIO)  #294 (line in Coconut source)


request: ActionM[Request] = asks(((lambda _coconut_obj: _coconut_obj.envReq) if TYPE_CHECKING else _coconut.operator.attrgetter("envReq")))  #304 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #304 (line in Coconut source)


@_coconut_tco  #307 (line in Coconut source)
def header(name: str) -> ActionM[Maybe[str]]:  #307 (line in Coconut source)
    """
    header :: Text -> ActionM (Maybe Text)
    """  #310 (line in Coconut source)
    return _coconut_tail_call_of(asks)(lambda env: fmap(_decode, lookup(_header_name(name), env.envReq.requestHeaders)))  #311 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(header)  #307 (line in Coconut source)


@_coconut_tco  #314 (line in Coconut source)
def _decode(s: bytes) -> str:  #314 (line in Coconut source)
    return _coconut_tail_call_of(s.decode)("utf-8", "replace")  #314 (line in Coconut source)


#: headers :: ActionM [(Text, Text)]
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_decode)  #314 (line in Coconut source)


headers: ActionM[_coconut.typing.Sequence[(_coconut.typing.Tuple[str, str])]] = asks(lambda env: [  #318 (line in Coconut source)
    (_decode(name.original), _decode(value)) for name, value in env.envReq.requestHeaders])  #319 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #318 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #323 (line in Coconut source)

@_coconut_tco  #323 (line in Coconut source)
def _with_body(func: _coconut.typing.Callable[[_Body], _coconut_typevar_A_2]) -> ActionM[_coconut_typevar_A_2]:  #323 (line in Coconut source)
    def _coconut_lambda_0(env: ActionEnv):  #324 (line in Coconut source)
        return env.envBody  #324 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_0, None, {"ActionEnv": lambda: ActionEnv})  #324 (line in Coconut source)



    return _coconut_tail_call_of((bind))(asks(_coconut_lambda_0), (lambda found: liftIO(IO(lambda: func(found)))))  #324 (line in Coconut source)


#: body :: ActionM ByteString
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_body)  #323 (line in Coconut source)


body: ActionM[bytes] = _with_body(((lambda _coconut_obj: _coconut_obj.read()) if TYPE_CHECKING else _coconut.operator.methodcaller("read")))  #328 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #328 (line in Coconut source)

#: bodyReader :: ActionM (IO ByteString)
#: -- the body a piece at a time, with b"" at the end
bodyReader: ActionM[IO[bytes]] = asks(lambda env: IO(env.envBody.chunk))  #332 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #332 (line in Coconut source)


@_coconut_tco  #335 (line in Coconut source)
def jsonData(tp: T.Any=_Aeson.Value) -> ActionM[T.Any]:  #335 (line in Coconut source)
    """
    jsonData :: FromJSON a => ActionM a
    -- the body, as JSON for a type
    """  #339 (line in Coconut source)
    return _coconut_tail_call_of((bind))(body, (lambda contents: liftIO(IO(lambda: _parse_json(tp, contents)))))  #340 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(jsonData)  #335 (line in Coconut source)


def _parse_json(tp: T.Any, contents: bytes) -> T.Any:  #343 (line in Coconut source)
    if not contents:  #344 (line in Coconut source)
        raise MalformedJSON(contents, "no data")  #345 (line in Coconut source)
    value = either(lambda reason: _raise(MalformedJSON(contents, reason)), ident, eitherDecode(_Aeson.Value, contents))  #346 (line in Coconut source)
    _coconut_case_match_to_0 = fromJSON(tp, value)  #347 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #348 (line in Coconut source)
    if TYPE_CHECKING:  #348 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #348 (line in Coconut source)
        _coconut_match_set_name_x = _coconut_sentinel  #348 (line in Coconut source)
        x = _coconut_sentinel  #348 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Success):  #348 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, Success, 'Success', 1)  #348 (line in Coconut source)
        if _coconut_match_temp_0 is not None:  #348 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_match_temp_0[0]  #348 (line in Coconut source)
            _coconut_case_match_check_0 = True  #348 (line in Coconut source)
    if _coconut_case_match_check_0:  #348 (line in Coconut source)
        x = _coconut_match_set_name_x  #348 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #348 (line in Coconut source)
        return x  #349 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #350 (line in Coconut source)
        if TYPE_CHECKING:  #350 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #350 (line in Coconut source)
            _coconut_match_set_name_reason = _coconut_sentinel  #350 (line in Coconut source)
            reason = _coconut_sentinel  #350 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Error):  #350 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_match_fields(_coconut_case_match_to_0, Error, 'Error', 1)  #350 (line in Coconut source)
            if _coconut_match_temp_1 is not None:  #350 (line in Coconut source)
                _coconut_match_set_name_reason = _coconut_match_temp_1[0]  #350 (line in Coconut source)
                _coconut_case_match_check_0 = True  #350 (line in Coconut source)
        if _coconut_case_match_check_0:  #350 (line in Coconut source)
            reason = _coconut_match_set_name_reason  #350 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #350 (line in Coconut source)
            raise FailedToParseJSON(contents, reason)  #351 (line in Coconut source)


# Parameters:

    if _coconut_case_match_check_0 is False:  #347 (line in Coconut source)
        if TYPE_CHECKING:  #347 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #347 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, Success) or _coconut.isinstance(_coconut_case_match_to_0, Error):  #347 (line in Coconut source)
                _coconut.match_already_handled()  #347 (line in Coconut source)
            else:  #347 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_0)  #347 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #347 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parse_json)  #343 (line in Coconut source)


if TYPE_CHECKING:  #356 (line in Coconut source)
    @_coconut_tco  #356 (line in Coconut source)
    def parseParam(tp: T.Any, s: str) -> Either[str, T.Any]:  #356 (line in Coconut source)
        """
    parseParam :: Parsable a => Text -> Either Text a
    -- given the type. It's defined for your own types by a static method,
    --  __parseParam__, or else is what read does.
    """  #356 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #356 (line in Coconut source)
else:  #356 (line in Coconut source)
    @_coconut_tco  #356 (line in Coconut source)
    @_coconut_match_params('0 tp, s', {"tp": 'T.Any', "s": 'str', "return": 'Either[str, T.Any]'})  #361 (line in Coconut source)
    def parseParam(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #356 (line in Coconut source)
        """
    parseParam :: Parsable a => Text -> Either Text a
    -- given the type. It's defined for your own types by a static method,
    --  __parseParam__, or else is what read does.
    """  #356 (line in Coconut source)
        def _coconut_mock_0(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #356 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #356 (line in Coconut source)
        while True:  #356 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  #356 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #356 (line in Coconut source)

            if TYPE_CHECKING:  #356 (line in Coconut source)
                _coconut_match_args_orig = _coconut_match_args  #356 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #356 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #356 (line in Coconut source)
            if not _coconut_match_check_0:  #363 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #363 (line in Coconut source)
                if TYPE_CHECKING:  #363 (line in Coconut source)
                    _coconut_match_set_name_tp = _coconut_sentinel  #363 (line in Coconut source)
                    _coconut_match_set_name_s = _coconut_sentinel  #363 (line in Coconut source)
                    tp = _coconut_sentinel  #363 (line in Coconut source)
                    s = _coconut_sentinel  #363 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("tp" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("s" in _coconut_match_kwargs)):  #363 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tp")  #363 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("s")  #363 (line in Coconut source)
                    _coconut_match_set_name_tp = _coconut_match_temp_2  #363 (line in Coconut source)
                    _coconut_match_set_name_s = _coconut_match_temp_3  #363 (line in Coconut source)
                    if not _coconut_match_kwargs:  #363 (line in Coconut source)
                        _coconut_match_check_0 = True  #363 (line in Coconut source)
                if _coconut_match_check_0:  #363 (line in Coconut source)
                    tp = _coconut_match_set_name_tp  #363 (line in Coconut source)
                    s = _coconut_match_set_name_s  #363 (line in Coconut source)
                    if unalias(tp) is not tp:  #363 (line in Coconut source)

                        try:  #363 (line in Coconut source)
                            _coconut_tre_check_0 = parseParam is _coconut_recursive_func_0  #363 (line in Coconut source)
                        except _coconut.NameError:  #363 (line in Coconut source)
                            _coconut_tre_check_0 = False  #363 (line in Coconut source)
                        if _coconut_tre_check_0:  #363 (line in Coconut source)
                            (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(unalias(tp), s)  #363 (line in Coconut source)
                            continue  #363 (line in Coconut source)
                        else:  #363 (line in Coconut source)
                            return _coconut_tail_call_of(parseParam)(unalias(tp), s)  #363 (line in Coconut source)

                    else:  #363 (line in Coconut source)
                        _coconut_match_check_0 = False  #363 (line in Coconut source)

            if not _coconut_match_check_0:  #364 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #364 (line in Coconut source)
                if TYPE_CHECKING:  #364 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #364 (line in Coconut source)
                    _coconut_match_set_name_tp = _coconut_sentinel  #364 (line in Coconut source)
                    _coconut_match_set_name_s = _coconut_sentinel  #364 (line in Coconut source)
                    tp = _coconut_sentinel  #364 (line in Coconut source)
                    s = _coconut_sentinel  #364 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("tp" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("s" in _coconut_match_kwargs)):  #364 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tp")  #364 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("s")  #364 (line in Coconut source)
                    if (defines)(_coconut_match_temp_4, "__parseParam__"):  #364 (line in Coconut source)
                        _coconut_match_set_name_tp = _coconut_match_temp_4  #364 (line in Coconut source)
                        _coconut_match_set_name_s = _coconut_match_temp_5  #364 (line in Coconut source)
                        if not _coconut_match_kwargs:  #364 (line in Coconut source)
                            _coconut_match_check_0 = True  #364 (line in Coconut source)
                if _coconut_match_check_0:  #364 (line in Coconut source)
                    tp = _coconut_match_set_name_tp  #364 (line in Coconut source)
                    s = _coconut_match_set_name_s  #364 (line in Coconut source)

                    return _coconut_tail_call_of(method(tp, "__parseParam__"))(s)  #364 (line in Coconut source)

            if not _coconut_match_check_0:  #365 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #365 (line in Coconut source)
                if TYPE_CHECKING:  #365 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #365 (line in Coconut source)
                    _coconut_match_set_name_s = _coconut_sentinel  #365 (line in Coconut source)
                    s = _coconut_sentinel  #365 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("s" in _coconut_match_kwargs)):  #365 (line in Coconut source)
                    if _coconut_match_args[0] == str:  #365 (line in Coconut source)
                        _coconut_match_temp_6 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("s")  #365 (line in Coconut source)
                        _coconut_match_set_name_s = _coconut_match_temp_6  #365 (line in Coconut source)
                        if not _coconut_match_kwargs:  #365 (line in Coconut source)
                            _coconut_match_check_0 = True  #365 (line in Coconut source)
                if _coconut_match_check_0:  #365 (line in Coconut source)
                    s = _coconut_match_set_name_s  #365 (line in Coconut source)

                    return _coconut_tail_call_of(Right)(s)  #365 (line in Coconut source)

            if not _coconut_match_check_0:  #366 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #366 (line in Coconut source)
                if TYPE_CHECKING:  #366 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #366 (line in Coconut source)
                    _coconut_match_set_name_s = _coconut_sentinel  #366 (line in Coconut source)
                    s = _coconut_sentinel  #366 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("s" in _coconut_match_kwargs)):  #366 (line in Coconut source)
                    if _coconut_match_args[0] == bytes:  #366 (line in Coconut source)
                        _coconut_match_temp_7 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("s")  #366 (line in Coconut source)
                        _coconut_match_set_name_s = _coconut_match_temp_7  #366 (line in Coconut source)
                        if not _coconut_match_kwargs:  #366 (line in Coconut source)
                            _coconut_match_check_0 = True  #366 (line in Coconut source)
                if _coconut_match_check_0:  #366 (line in Coconut source)
                    s = _coconut_match_set_name_s  #366 (line in Coconut source)

                    return _coconut_tail_call_of(Right)(s.encode())  #366 (line in Coconut source)

            if not _coconut_match_check_0:  #367 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #367 (line in Coconut source)
                if TYPE_CHECKING:  #367 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #367 (line in Coconut source)
                    _coconut_match_set_name_s = _coconut_sentinel  #367 (line in Coconut source)
                    s = _coconut_sentinel  #367 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("s" in _coconut_match_kwargs)):  #367 (line in Coconut source)
                    if _coconut_match_args[0] == bool:  #367 (line in Coconut source)
                        _coconut_match_temp_8 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("s")  #367 (line in Coconut source)
                        _coconut_match_set_name_s = _coconut_match_temp_8  #367 (line in Coconut source)
                        if not _coconut_match_kwargs:  #367 (line in Coconut source)
                            _coconut_match_check_0 = True  #367 (line in Coconut source)
                if _coconut_match_check_0:  #367 (line in Coconut source)
                    s = _coconut_match_set_name_s  #367 (line in Coconut source)

                    return _coconut_tail_call_of(_parse_bool)(s.lower())  #367 (line in Coconut source)

            if not _coconut_match_check_0:  #368 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #368 (line in Coconut source)
                if TYPE_CHECKING:  #368 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #368 (line in Coconut source)
                    _coconut_match_set_name_s = _coconut_sentinel  #368 (line in Coconut source)
                    s = _coconut_sentinel  #368 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("s" in _coconut_match_kwargs)):  #368 (line in Coconut source)
                    if _coconut_match_args[0] == int:  #368 (line in Coconut source)
                        _coconut_match_temp_9 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("s")  #368 (line in Coconut source)
                        _coconut_match_set_name_s = _coconut_match_temp_9  #368 (line in Coconut source)
                        if not _coconut_match_kwargs:  #368 (line in Coconut source)
                            _coconut_match_check_0 = True  #368 (line in Coconut source)
                if _coconut_match_check_0:  #368 (line in Coconut source)
                    s = _coconut_match_set_name_s  #368 (line in Coconut source)

                    if _INTEGER.fullmatch(s):  #368 (line in Coconut source)
                        return _coconut_tail_call_of(Right)(int(s))  #368 (line in Coconut source)
                    return _no_parse  #368 (line in Coconut source)

            if not _coconut_match_check_0:  #369 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #369 (line in Coconut source)
                if TYPE_CHECKING:  #369 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #369 (line in Coconut source)
                    _coconut_match_set_name_s = _coconut_sentinel  #369 (line in Coconut source)
                    s = _coconut_sentinel  #369 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("s" in _coconut_match_kwargs)):  #369 (line in Coconut source)
                    if _coconut_match_args[0] == float:  #369 (line in Coconut source)
                        _coconut_match_temp_10 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("s")  #369 (line in Coconut source)
                        _coconut_match_set_name_s = _coconut_match_temp_10  #369 (line in Coconut source)
                        if not _coconut_match_kwargs:  #369 (line in Coconut source)
                            _coconut_match_check_0 = True  #369 (line in Coconut source)
                if _coconut_match_check_0:  #369 (line in Coconut source)
                    s = _coconut_match_set_name_s  #369 (line in Coconut source)

                    if _NUMBER.fullmatch(s):  #369 (line in Coconut source)
                        return _coconut_tail_call_of(Right)(float(s))  #369 (line in Coconut source)
                    return _no_parse  #369 (line in Coconut source)

            if not _coconut_match_check_0:  #370 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #370 (line in Coconut source)
                if TYPE_CHECKING:  #370 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #370 (line in Coconut source)
                    _coconut_match_set_name_tp = _coconut_sentinel  #370 (line in Coconut source)
                    _coconut_match_set_name_s = _coconut_sentinel  #370 (line in Coconut source)
                    tp = _coconut_sentinel  #370 (line in Coconut source)
                    s = _coconut_sentinel  #370 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("tp" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("s" in _coconut_match_kwargs)):  #370 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tp")  #370 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("s")  #370 (line in Coconut source)
                    _coconut_match_set_name_tp = _coconut_match_temp_11  #370 (line in Coconut source)
                    _coconut_match_set_name_s = _coconut_match_temp_12  #370 (line in Coconut source)
                    if not _coconut_match_kwargs:  #370 (line in Coconut source)
                        _coconut_match_check_0 = True  #370 (line in Coconut source)
                if _coconut_match_check_0:  #370 (line in Coconut source)
                    tp = _coconut_match_set_name_tp  #370 (line in Coconut source)
                    s = _coconut_match_set_name_s  #370 (line in Coconut source)
                    if T.get_origin(tp) in _LISTS:  #370 (line in Coconut source)

                        return _coconut_tail_call_of(_parse_list)(T.get_args(tp)[0], s)  #370 (line in Coconut source)
                    else:  #370 (line in Coconut source)
                        _coconut_match_check_0 = False  #370 (line in Coconut source)

            if not _coconut_match_check_0:  #371 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #371 (line in Coconut source)
                if TYPE_CHECKING:  #371 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #371 (line in Coconut source)
                    _coconut_match_set_name_tp = _coconut_sentinel  #371 (line in Coconut source)
                    _coconut_match_set_name_s = _coconut_sentinel  #371 (line in Coconut source)
                    tp = _coconut_sentinel  #371 (line in Coconut source)
                    s = _coconut_sentinel  #371 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("tp" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("s" in _coconut_match_kwargs)):  #371 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tp")  #371 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("s")  #371 (line in Coconut source)
                    _coconut_match_set_name_tp = _coconut_match_temp_13  #371 (line in Coconut source)
                    _coconut_match_set_name_s = _coconut_match_temp_14  #371 (line in Coconut source)
                    if not _coconut_match_kwargs:  #371 (line in Coconut source)
                        _coconut_match_check_0 = True  #371 (line in Coconut source)
                if _coconut_match_check_0:  #371 (line in Coconut source)
                    tp = _coconut_match_set_name_tp  #371 (line in Coconut source)
                    s = _coconut_match_set_name_s  #371 (line in Coconut source)

                    return _coconut_tail_call_of(readEither)(s, tp)  #371 (line in Coconut source)



            if _coconut_match_check_0 is False:  #356 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def parseParam:', _coconut_match_args)  #356 (line in Coconut source)
            return None  #356 (line in Coconut source)

    _coconut_recursive_func_0 = parseParam  #356 (line in Coconut source)



_no_parse: Either[str, T.Any] = Left("readEither: no parse")  #374 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #374 (line in Coconut source)
_INTEGER = _re.compile("-?[0-9]+", _re.ASCII)  #375 (line in Coconut source)
_NUMBER = _re.compile(r"-?[0-9]+(\.[0-9]+)?([eE][-+]?[0-9]+)?", _re.ASCII)  #376 (line in Coconut source)
_LISTS = (T.get_origin(T.Sequence[int]), list)  #377 (line in Coconut source)


if TYPE_CHECKING:  #380 (line in Coconut source)
    @_coconut_tco  #380 (line in Coconut source)
    def _parse_bool(s: str) -> Either[str, bool]:  #380 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #380 (line in Coconut source)
else:  #380 (line in Coconut source)
    @_coconut_tco  #380 (line in Coconut source)
    @_coconut_match_params('1 s', {"s": 'str', "return": 'Either[str, bool]'})  #381 (line in Coconut source)
    def _parse_bool(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #380 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #380 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #380 (line in Coconut source)

        if TYPE_CHECKING:  #380 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #380 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #380 (line in Coconut source)
        if not _coconut_match_check_1:  #382 (line in Coconut source)
            if _coconut_match_args_len == 1:  #382 (line in Coconut source)
                if _coconut_match_args[0] == "true":  #382 (line in Coconut source)
                    if not _coconut_match_kwargs:  #382 (line in Coconut source)
                        _coconut_match_check_1 = True  #382 (line in Coconut source)
            if _coconut_match_check_1:  #382 (line in Coconut source)

                return _coconut_tail_call_of(Right)(True)  #382 (line in Coconut source)

        if not _coconut_match_check_1:  #383 (line in Coconut source)
            if TYPE_CHECKING:  #383 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #383 (line in Coconut source)
            if _coconut_match_args_len == 1:  #383 (line in Coconut source)
                if _coconut_match_args[0] == "false":  #383 (line in Coconut source)
                    if not _coconut_match_kwargs:  #383 (line in Coconut source)
                        _coconut_match_check_1 = True  #383 (line in Coconut source)
            if _coconut_match_check_1:  #383 (line in Coconut source)

                return _coconut_tail_call_of(Right)(False)  #383 (line in Coconut source)

        if not _coconut_match_check_1:  #384 (line in Coconut source)
            if TYPE_CHECKING:  #384 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #384 (line in Coconut source)
            if _coconut_match_args_len == 1:  #384 (line in Coconut source)
                if not _coconut_match_kwargs:  #384 (line in Coconut source)
                    _coconut_match_check_1 = True  #384 (line in Coconut source)
            if _coconut_match_check_1:  #384 (line in Coconut source)

                return _coconut_tail_call_of(Left)("parseParam Bool: no parse")  #384 (line in Coconut source)



        if _coconut_match_check_1 is False:  #380 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _parse_bool:', _coconut_match_args)  #380 (line in Coconut source)




@_coconut_tco  #387 (line in Coconut source)
def _parse_list(tp: T.Any, s: str) -> Either[str, T.Any]:  #387 (line in Coconut source)
    """Several of them, between commas."""  #388 (line in Coconut source)
    found = [parseParam(tp, piece) for piece in s.split(",")]  #389 (line in Coconut source)
    problems = [x for x in found if (isinstance)(x, Left)]  #390 (line in Coconut source)
    if problems:  #391 (line in Coconut source)
        return problems[0]  #391 (line in Coconut source)
    return _coconut_tail_call_of(Right)([either(ident, ident, x) for x in found])  #391 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parse_list)  #387 (line in Coconut source)


if TYPE_CHECKING:  #394 (line in Coconut source)
    @_coconut_tco  #394 (line in Coconut source)
    def _given(tp: T.Any, found: Maybe[str], missing: _coconut.typing.Callable[[], T.Any], invalid: _coconut.typing.Callable[[str, str], T.Any]) -> T.Any:  #394 (line in Coconut source)
        """A parameter's value, or what to do if it isn't there or can't be parsed."""  #394 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #394 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_0(tp: T.Any, found: Maybe[str], missing: _coconut.typing.Callable[[], T.Any], invalid: _coconut.typing.Callable[[str, str], T.Any]) -> None:  #394 (line in Coconut source)
        if _coconut.isinstance(found, Nothing) or _coconut.isinstance(found, Just):  #394 (line in Coconut source)
            pass  #394 (line in Coconut source)
        else:  #394 (line in Coconut source)
            _coconut.match_must_be_total(found)  #394 (line in Coconut source)

else:  #394 (line in Coconut source)
    @_coconut_tco  #394 (line in Coconut source)
    @_coconut_match_params('2 tp, found, missing, invalid', {"tp": 'T.Any', "found": 'Maybe[str]', "missing": '_coconut.typing.Callable[[], T.Any]', "invalid": '_coconut.typing.Callable[[str, str], T.Any]', "return": 'T.Any'})  #395 (line in Coconut source)
    def _given(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #394 (line in Coconut source)
        """A parameter's value, or what to do if it isn't there or can't be parsed."""  #394 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #394 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #394 (line in Coconut source)

        if TYPE_CHECKING:  #394 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #394 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #394 (line in Coconut source)
        if not _coconut_match_check_2:  #397 (line in Coconut source)
            if TYPE_CHECKING:  #397 (line in Coconut source)
                _coconut_match_set_name_missing = _coconut_sentinel  #397 (line in Coconut source)
                missing = _coconut_sentinel  #397 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("missing" not in _coconut_match_kwargs):  #397 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[1]  #397 (line in Coconut source)
                _coconut_match_set_name_missing = _coconut_match_args[2]  #397 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_15, Nothing):  #397 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_match_fields(_coconut_match_temp_15, Nothing, 'Nothing', 0)  #397 (line in Coconut source)
                    if _coconut_match_temp_16 is not None:  #397 (line in Coconut source)
                        if not _coconut_match_kwargs:  #397 (line in Coconut source)
                            _coconut_match_check_2 = True  #397 (line in Coconut source)
            if _coconut_match_check_2:  #397 (line in Coconut source)
                missing = _coconut_match_set_name_missing  #397 (line in Coconut source)

                return _coconut_tail_call_of(missing)()  #397 (line in Coconut source)

        if not _coconut_match_check_2:  #398 (line in Coconut source)
            if TYPE_CHECKING:  #398 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #398 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_sentinel  #398 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_sentinel  #398 (line in Coconut source)
                _coconut_match_set_name_invalid = _coconut_sentinel  #398 (line in Coconut source)
                tp = _coconut_sentinel  #398 (line in Coconut source)
                s = _coconut_sentinel  #398 (line in Coconut source)
                invalid = _coconut_sentinel  #398 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ("tp" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("invalid" in _coconut_match_kwargs)):  #398 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_args[0]  #398 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[1]  #398 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("invalid")  #398 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_17, Just):  #398 (line in Coconut source)
                    _coconut_match_temp_19 = _coconut_match_fields(_coconut_match_temp_17, Just, 'Just', 1)  #398 (line in Coconut source)
                    _coconut_match_set_name_invalid = _coconut_match_temp_18  #398 (line in Coconut source)
                    if _coconut_match_temp_19 is not None:  #398 (line in Coconut source)
                        _coconut_match_set_name_s = _coconut_match_temp_19[0]  #398 (line in Coconut source)
                        if not _coconut_match_kwargs:  #398 (line in Coconut source)
                            _coconut_match_check_2 = True  #398 (line in Coconut source)
            if _coconut_match_check_2:  #398 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #398 (line in Coconut source)
                s = _coconut_match_set_name_s  #398 (line in Coconut source)
                invalid = _coconut_match_set_name_invalid  #398 (line in Coconut source)

                return _coconut_tail_call_of(either)(_coconut_partial(invalid, s), ident, parseParam(tp, s))  #398 (line in Coconut source)



        if _coconut_match_check_2 is False:  #394 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _given:', _coconut_match_args)  #394 (line in Coconut source)




@_coconut_tco  #401 (line in Coconut source)
def _param(  #401 (line in Coconut source)
    params_of: _coconut.typing.Callable[[ActionEnv], _coconut.typing.Sequence[Param]],  #402 (line in Coconut source)
    missing: _coconut.typing.Callable[[str], Exception],  #403 (line in Coconut source)
    invalid: (_coconut.typing.Callable[[str, str, str], Exception]),  #404 (line in Coconut source)
    name: str,  #405 (line in Coconut source)
    tp: T.Any,  #406 (line in Coconut source)
    ) -> ActionM[T.Any]:  #407 (line in Coconut source)
    @_coconut_tco  #408 (line in Coconut source)
    def _coconut_lambda_1(env: ActionEnv):  #408 (line in Coconut source)
        return _coconut_tail_call_of(lookup)(name, params_of(env))  #408 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_1, None, {"ActionEnv": lambda: ActionEnv})  #408 (line in Coconut source)



    return _coconut_tail_call_of((bind))(asks(_coconut_lambda_1), (lambda found: liftIO(IO(lambda: (  #408 (line in Coconut source)
        _given(tp, found, lambda: _raise(missing(name)), lambda s, reason: _raise(invalid(name, s, reason))))))))  #409 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_param)  #401 (line in Coconut source)


@_coconut_tco  #413 (line in Coconut source)
def _param_maybe(params_of: _coconut.typing.Callable[[ActionEnv], _coconut.typing.Sequence[Param]], name: str, tp: T.Any) -> ActionM[Maybe[T.Any]]:  #413 (line in Coconut source)
    return _coconut_tail_call_of(asks)(lambda env: _parse_maybe(tp, name, params_of(env)))  #414 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_param_maybe)  #413 (line in Coconut source)


@_coconut_tco  #417 (line in Coconut source)
def _parse_maybe(tp: T.Any, name: str, found: _coconut.typing.Sequence[Param]) -> Maybe[T.Any]:  #417 (line in Coconut source)
    return _coconut_tail_call_of((bind))(lookup(name, found), (lambda s: either(const(nothing), Just, parseParam(tp, s))))  #418 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parse_maybe)  #417 (line in Coconut source)


if TYPE_CHECKING:  #421 (line in Coconut source)
    _coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #421 (line in Coconut source)
    @_coconut.typing.overload  #421 (line in Coconut source)
    @_coconut_tco  #421 (line in Coconut source)
    def pathParam(name: str) -> ActionM[str]:  #421 (line in Coconut source)
        """
    pathParam :: Parsable a => Text -> ActionM a
    -- what a :name in the route matched. If it isn't one of its type, this is
    --  next_.
    """  #421 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #421 (line in Coconut source)
    @_coconut.typing.overload  #421 (line in Coconut source)
    @_coconut_tco  #421 (line in Coconut source)
    def pathParam(name: str, tp: T.Type[_coconut_typevar_A_3]) -> ActionM[_coconut_typevar_A_3]:  #421 (line in Coconut source)
        """
    pathParam :: Parsable a => Text -> ActionM a
    -- what a :name in the route matched. If it isn't one of its type, this is
    --  next_.
    """  #421 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #421 (line in Coconut source)
    @_coconut.typing.overload  #421 (line in Coconut source)
    @_coconut_tco  #421 (line in Coconut source)
    def pathParam(name: str, tp: T.Any) -> ActionM[T.Any]:  #421 (line in Coconut source)
        """
    pathParam :: Parsable a => Text -> ActionM a
    -- what a :name in the route matched. If it isn't one of its type, this is
    --  next_.
    """  #421 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #421 (line in Coconut source)
    @_coconut_tco  #421 (line in Coconut source)
    def pathParam(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #421 (line in Coconut source)
        """
    pathParam :: Parsable a => Text -> ActionM a
    -- what a :name in the route matched. If it isn't one of its type, this is
    --  next_.
    """  #421 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #421 (line in Coconut source)
else:  #421 (line in Coconut source)
    @_coconut_tco  #421 (line in Coconut source)
    @_coconut_match_params('0 name, tp=...')  #426 (line in Coconut source)
    def pathParam(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #421 (line in Coconut source)
        """
    pathParam :: Parsable a => Text -> ActionM a
    -- what a :name in the route matched. If it isn't one of its type, this is
    --  next_.
    """  #421 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #421 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #421 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #421 (line in Coconut source)
        if not _coconut_match_check_3:  #430 (line in Coconut source)
            if TYPE_CHECKING:  #430 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_sentinel  #430 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_sentinel  #430 (line in Coconut source)
                name = _coconut_sentinel  #430 (line in Coconut source)
                tp = _coconut_sentinel  #430 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("name" in _coconut_match_kwargs)) and (not (_coconut_match_args_len > 1 and "tp" in _coconut_match_kwargs)):  #430 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("name")  #430 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("tp") if "tp" in _coconut_match_kwargs else _coconut_sentinel  #430 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_match_temp_20  #430 (line in Coconut source)
                if _coconut_match_temp_21 is _coconut_sentinel:  #430 (line in Coconut source)
                    _coconut_match_temp_22 = _coconut.globals().copy()  #430 (line in Coconut source)
                    _coconut_match_temp_22.update(_coconut.locals())  #430 (line in Coconut source)
                    if not TYPE_CHECKING:  #430 (line in Coconut source)
                        try:  #430 (line in Coconut source)
                            _coconut_match_temp_22["str"] = str  #430 (line in Coconut source)
                        except _coconut.NameError:  #430 (line in Coconut source)
                            pass  #430 (line in Coconut source)

                    _coconut_match_temp_22["name"] = _coconut_match_set_name_name  #430 (line in Coconut source)
                    _coconut_exec('_coconut_match_temp_21 = str', _coconut_match_temp_22)  #430 (line in Coconut source)
                    _coconut_match_temp_21 = _coconut_match_temp_22["_coconut_match_temp_21"]  #430 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_21  #430 (line in Coconut source)
                if not _coconut_match_kwargs:  #430 (line in Coconut source)
                    _coconut_match_check_3 = True  #430 (line in Coconut source)
            if _coconut_match_check_3:  #430 (line in Coconut source)
                name = _coconut_match_set_name_name  #430 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #430 (line in Coconut source)

                return _coconut_tail_call_of(_param)(((lambda _coconut_obj: _coconut_obj.envPathParams) if TYPE_CHECKING else _coconut.operator.attrgetter("envPathParams")), PathParameterNotFound, lambda _name, _s, _reason: _Next(), name, tp)  #430 (line in Coconut source)



        if _coconut_match_check_3 is False:  #421 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def pathParam[A]:', _coconut_match_args)  #421 (line in Coconut source)




if TYPE_CHECKING:  #433 (line in Coconut source)
    _coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #433 (line in Coconut source)
    @_coconut.typing.overload  #433 (line in Coconut source)
    @_coconut_tco  #433 (line in Coconut source)
    def queryParam(name: str) -> ActionM[str]:  #433 (line in Coconut source)
        """
    queryParam :: Parsable a => Text -> ActionM a
    -- what's after the question mark in the URL
    """  #433 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #433 (line in Coconut source)
    @_coconut.typing.overload  #433 (line in Coconut source)
    @_coconut_tco  #433 (line in Coconut source)
    def queryParam(name: str, tp: T.Type[_coconut_typevar_A_4]) -> ActionM[_coconut_typevar_A_4]:  #433 (line in Coconut source)
        """
    queryParam :: Parsable a => Text -> ActionM a
    -- what's after the question mark in the URL
    """  #433 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #433 (line in Coconut source)
    @_coconut.typing.overload  #433 (line in Coconut source)
    @_coconut_tco  #433 (line in Coconut source)
    def queryParam(name: str, tp: T.Any) -> ActionM[T.Any]:  #433 (line in Coconut source)
        """
    queryParam :: Parsable a => Text -> ActionM a
    -- what's after the question mark in the URL
    """  #433 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #433 (line in Coconut source)
    @_coconut_tco  #433 (line in Coconut source)
    def queryParam(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #433 (line in Coconut source)
        """
    queryParam :: Parsable a => Text -> ActionM a
    -- what's after the question mark in the URL
    """  #433 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #433 (line in Coconut source)
else:  #433 (line in Coconut source)
    @_coconut_tco  #433 (line in Coconut source)
    @_coconut_match_params('0 name, tp=...')  #437 (line in Coconut source)
    def queryParam(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #433 (line in Coconut source)
        """
    queryParam :: Parsable a => Text -> ActionM a
    -- what's after the question mark in the URL
    """  #433 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #433 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #433 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #433 (line in Coconut source)
        if not _coconut_match_check_4:  #441 (line in Coconut source)
            if TYPE_CHECKING:  #441 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_sentinel  #441 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_sentinel  #441 (line in Coconut source)
                name = _coconut_sentinel  #441 (line in Coconut source)
                tp = _coconut_sentinel  #441 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("name" in _coconut_match_kwargs)) and (not (_coconut_match_args_len > 1 and "tp" in _coconut_match_kwargs)):  #441 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("name")  #441 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("tp") if "tp" in _coconut_match_kwargs else _coconut_sentinel  #441 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_match_temp_23  #441 (line in Coconut source)
                if _coconut_match_temp_24 is _coconut_sentinel:  #441 (line in Coconut source)
                    _coconut_match_temp_25 = _coconut.globals().copy()  #441 (line in Coconut source)
                    _coconut_match_temp_25.update(_coconut.locals())  #441 (line in Coconut source)
                    if not TYPE_CHECKING:  #441 (line in Coconut source)
                        try:  #441 (line in Coconut source)
                            _coconut_match_temp_25["str"] = str  #441 (line in Coconut source)
                        except _coconut.NameError:  #441 (line in Coconut source)
                            pass  #441 (line in Coconut source)

                    _coconut_match_temp_25["name"] = _coconut_match_set_name_name  #441 (line in Coconut source)
                    _coconut_exec('_coconut_match_temp_24 = str', _coconut_match_temp_25)  #441 (line in Coconut source)
                    _coconut_match_temp_24 = _coconut_match_temp_25["_coconut_match_temp_24"]  #441 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_24  #441 (line in Coconut source)
                if not _coconut_match_kwargs:  #441 (line in Coconut source)
                    _coconut_match_check_4 = True  #441 (line in Coconut source)
            if _coconut_match_check_4:  #441 (line in Coconut source)
                name = _coconut_match_set_name_name  #441 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #441 (line in Coconut source)

                return _coconut_tail_call_of(_param)(((lambda _coconut_obj: _coconut_obj.envQueryParams) if TYPE_CHECKING else _coconut.operator.attrgetter("envQueryParams")), QueryParameterNotFound, FailedToParseParameter, name, tp)  #441 (line in Coconut source)



        if _coconut_match_check_4 is False:  #433 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def queryParam[A]:', _coconut_match_args)  #433 (line in Coconut source)




if TYPE_CHECKING:  #444 (line in Coconut source)
    _coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #444 (line in Coconut source)
    @_coconut.typing.overload  #444 (line in Coconut source)
    @_coconut_tco  #444 (line in Coconut source)
    def formParam(name: str) -> ActionM[str]:  #444 (line in Coconut source)
        """
    formParam :: Parsable a => Text -> ActionM a
    -- a field of the form in the request's body
    """  #444 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #444 (line in Coconut source)
    @_coconut.typing.overload  #444 (line in Coconut source)
    @_coconut_tco  #444 (line in Coconut source)
    def formParam(name: str, tp: T.Type[_coconut_typevar_A_5]) -> ActionM[_coconut_typevar_A_5]:  #444 (line in Coconut source)
        """
    formParam :: Parsable a => Text -> ActionM a
    -- a field of the form in the request's body
    """  #444 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #444 (line in Coconut source)
    @_coconut.typing.overload  #444 (line in Coconut source)
    @_coconut_tco  #444 (line in Coconut source)
    def formParam(name: str, tp: T.Any) -> ActionM[T.Any]:  #444 (line in Coconut source)
        """
    formParam :: Parsable a => Text -> ActionM a
    -- a field of the form in the request's body
    """  #444 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #444 (line in Coconut source)
    @_coconut_tco  #444 (line in Coconut source)
    def formParam(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #444 (line in Coconut source)
        """
    formParam :: Parsable a => Text -> ActionM a
    -- a field of the form in the request's body
    """  #444 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #444 (line in Coconut source)
else:  #444 (line in Coconut source)
    @_coconut_tco  #444 (line in Coconut source)
    @_coconut_match_params('0 name, tp=...')  #448 (line in Coconut source)
    def formParam(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #444 (line in Coconut source)
        """
    formParam :: Parsable a => Text -> ActionM a
    -- a field of the form in the request's body
    """  #444 (line in Coconut source)

        _coconut_match_check_5 = False  # type: _coconut.bool  #444 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #444 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #444 (line in Coconut source)
        if not _coconut_match_check_5:  #452 (line in Coconut source)
            if TYPE_CHECKING:  #452 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_sentinel  #452 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_sentinel  #452 (line in Coconut source)
                name = _coconut_sentinel  #452 (line in Coconut source)
                tp = _coconut_sentinel  #452 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("name" in _coconut_match_kwargs)) and (not (_coconut_match_args_len > 1 and "tp" in _coconut_match_kwargs)):  #452 (line in Coconut source)
                _coconut_match_temp_26 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("name")  #452 (line in Coconut source)
                _coconut_match_temp_27 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("tp") if "tp" in _coconut_match_kwargs else _coconut_sentinel  #452 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_match_temp_26  #452 (line in Coconut source)
                if _coconut_match_temp_27 is _coconut_sentinel:  #452 (line in Coconut source)
                    _coconut_match_temp_28 = _coconut.globals().copy()  #452 (line in Coconut source)
                    _coconut_match_temp_28.update(_coconut.locals())  #452 (line in Coconut source)
                    if not TYPE_CHECKING:  #452 (line in Coconut source)
                        try:  #452 (line in Coconut source)
                            _coconut_match_temp_28["str"] = str  #452 (line in Coconut source)
                        except _coconut.NameError:  #452 (line in Coconut source)
                            pass  #452 (line in Coconut source)

                    _coconut_match_temp_28["name"] = _coconut_match_set_name_name  #452 (line in Coconut source)
                    _coconut_exec('_coconut_match_temp_27 = str', _coconut_match_temp_28)  #452 (line in Coconut source)
                    _coconut_match_temp_27 = _coconut_match_temp_28["_coconut_match_temp_27"]  #452 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_27  #452 (line in Coconut source)
                if not _coconut_match_kwargs:  #452 (line in Coconut source)
                    _coconut_match_check_5 = True  #452 (line in Coconut source)
            if _coconut_match_check_5:  #452 (line in Coconut source)
                name = _coconut_match_set_name_name  #452 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #452 (line in Coconut source)

                return _coconut_tail_call_of((bind))(formParams,  #452 (line in Coconut source)
                    (lambda found: _param(const(found), FormFieldNotFound, FailedToParseParameter, name, tp)))  #453 (line in Coconut source)



        if _coconut_match_check_5 is False:  #444 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def formParam[A]:', _coconut_match_args)  #444 (line in Coconut source)




if TYPE_CHECKING:  #457 (line in Coconut source)
    _coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #457 (line in Coconut source)
    @_coconut.typing.overload  #457 (line in Coconut source)
    @_coconut_tco  #457 (line in Coconut source)
    def pathParamMaybe(name: str) -> ActionM[Maybe[str]]:  #457 (line in Coconut source)
        """
    pathParamMaybe :: Parsable a => Text -> ActionM (Maybe a)
    -- Nothing if it isn't there, or isn't one of its type
    """  #457 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #457 (line in Coconut source)
    @_coconut.typing.overload  #457 (line in Coconut source)
    @_coconut_tco  #457 (line in Coconut source)
    def pathParamMaybe(name: str, tp: T.Type[_coconut_typevar_A_6]) -> ActionM[Maybe[_coconut_typevar_A_6]]:  #457 (line in Coconut source)
        """
    pathParamMaybe :: Parsable a => Text -> ActionM (Maybe a)
    -- Nothing if it isn't there, or isn't one of its type
    """  #457 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #457 (line in Coconut source)
    @_coconut.typing.overload  #457 (line in Coconut source)
    @_coconut_tco  #457 (line in Coconut source)
    def pathParamMaybe(name: str, tp: T.Any) -> ActionM[Maybe[T.Any]]:  #457 (line in Coconut source)
        """
    pathParamMaybe :: Parsable a => Text -> ActionM (Maybe a)
    -- Nothing if it isn't there, or isn't one of its type
    """  #457 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #457 (line in Coconut source)
    @_coconut_tco  #457 (line in Coconut source)
    def pathParamMaybe(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #457 (line in Coconut source)
        """
    pathParamMaybe :: Parsable a => Text -> ActionM (Maybe a)
    -- Nothing if it isn't there, or isn't one of its type
    """  #457 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #457 (line in Coconut source)
else:  #457 (line in Coconut source)
    @_coconut_tco  #457 (line in Coconut source)
    @_coconut_match_params('0 name, tp=...')  #461 (line in Coconut source)
    def pathParamMaybe(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #457 (line in Coconut source)
        """
    pathParamMaybe :: Parsable a => Text -> ActionM (Maybe a)
    -- Nothing if it isn't there, or isn't one of its type
    """  #457 (line in Coconut source)

        _coconut_match_check_6 = False  # type: _coconut.bool  #457 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #457 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #457 (line in Coconut source)
        if not _coconut_match_check_6:  #465 (line in Coconut source)
            if TYPE_CHECKING:  #465 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_sentinel  #465 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_sentinel  #465 (line in Coconut source)
                name = _coconut_sentinel  #465 (line in Coconut source)
                tp = _coconut_sentinel  #465 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("name" in _coconut_match_kwargs)) and (not (_coconut_match_args_len > 1 and "tp" in _coconut_match_kwargs)):  #465 (line in Coconut source)
                _coconut_match_temp_29 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("name")  #465 (line in Coconut source)
                _coconut_match_temp_30 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("tp") if "tp" in _coconut_match_kwargs else _coconut_sentinel  #465 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_match_temp_29  #465 (line in Coconut source)
                if _coconut_match_temp_30 is _coconut_sentinel:  #465 (line in Coconut source)
                    _coconut_match_temp_31 = _coconut.globals().copy()  #465 (line in Coconut source)
                    _coconut_match_temp_31.update(_coconut.locals())  #465 (line in Coconut source)
                    if not TYPE_CHECKING:  #465 (line in Coconut source)
                        try:  #465 (line in Coconut source)
                            _coconut_match_temp_31["str"] = str  #465 (line in Coconut source)
                        except _coconut.NameError:  #465 (line in Coconut source)
                            pass  #465 (line in Coconut source)

                    _coconut_match_temp_31["name"] = _coconut_match_set_name_name  #465 (line in Coconut source)
                    _coconut_exec('_coconut_match_temp_30 = str', _coconut_match_temp_31)  #465 (line in Coconut source)
                    _coconut_match_temp_30 = _coconut_match_temp_31["_coconut_match_temp_30"]  #465 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_30  #465 (line in Coconut source)
                if not _coconut_match_kwargs:  #465 (line in Coconut source)
                    _coconut_match_check_6 = True  #465 (line in Coconut source)
            if _coconut_match_check_6:  #465 (line in Coconut source)
                name = _coconut_match_set_name_name  #465 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #465 (line in Coconut source)

                return _coconut_tail_call_of(_param_maybe)(((lambda _coconut_obj: _coconut_obj.envPathParams) if TYPE_CHECKING else _coconut.operator.attrgetter("envPathParams")), name, tp)  #465 (line in Coconut source)



        if _coconut_match_check_6 is False:  #457 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def pathParamMaybe[A]:', _coconut_match_args)  #457 (line in Coconut source)




if TYPE_CHECKING:  #468 (line in Coconut source)
    _coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #468 (line in Coconut source)
    @_coconut.typing.overload  #468 (line in Coconut source)
    @_coconut_tco  #468 (line in Coconut source)
    def queryParamMaybe(name: str) -> ActionM[Maybe[str]]:  #468 (line in Coconut source)
        """
    queryParamMaybe :: Parsable a => Text -> ActionM (Maybe a)
    """  #468 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #468 (line in Coconut source)
    @_coconut.typing.overload  #468 (line in Coconut source)
    @_coconut_tco  #468 (line in Coconut source)
    def queryParamMaybe(name: str, tp: T.Type[_coconut_typevar_A_7]) -> ActionM[Maybe[_coconut_typevar_A_7]]:  #468 (line in Coconut source)
        """
    queryParamMaybe :: Parsable a => Text -> ActionM (Maybe a)
    """  #468 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #468 (line in Coconut source)
    @_coconut.typing.overload  #468 (line in Coconut source)
    @_coconut_tco  #468 (line in Coconut source)
    def queryParamMaybe(name: str, tp: T.Any) -> ActionM[Maybe[T.Any]]:  #468 (line in Coconut source)
        """
    queryParamMaybe :: Parsable a => Text -> ActionM (Maybe a)
    """  #468 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #468 (line in Coconut source)
    @_coconut_tco  #468 (line in Coconut source)
    def queryParamMaybe(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #468 (line in Coconut source)
        """
    queryParamMaybe :: Parsable a => Text -> ActionM (Maybe a)
    """  #468 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #468 (line in Coconut source)
else:  #468 (line in Coconut source)
    @_coconut_tco  #468 (line in Coconut source)
    @_coconut_match_params('0 name, tp=...')  #471 (line in Coconut source)
    def queryParamMaybe(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #468 (line in Coconut source)
        """
    queryParamMaybe :: Parsable a => Text -> ActionM (Maybe a)
    """  #468 (line in Coconut source)

        _coconut_match_check_7 = False  # type: _coconut.bool  #468 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #468 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #468 (line in Coconut source)
        if not _coconut_match_check_7:  #475 (line in Coconut source)
            if TYPE_CHECKING:  #475 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_sentinel  #475 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_sentinel  #475 (line in Coconut source)
                name = _coconut_sentinel  #475 (line in Coconut source)
                tp = _coconut_sentinel  #475 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("name" in _coconut_match_kwargs)) and (not (_coconut_match_args_len > 1 and "tp" in _coconut_match_kwargs)):  #475 (line in Coconut source)
                _coconut_match_temp_32 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("name")  #475 (line in Coconut source)
                _coconut_match_temp_33 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("tp") if "tp" in _coconut_match_kwargs else _coconut_sentinel  #475 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_match_temp_32  #475 (line in Coconut source)
                if _coconut_match_temp_33 is _coconut_sentinel:  #475 (line in Coconut source)
                    _coconut_match_temp_34 = _coconut.globals().copy()  #475 (line in Coconut source)
                    _coconut_match_temp_34.update(_coconut.locals())  #475 (line in Coconut source)
                    if not TYPE_CHECKING:  #475 (line in Coconut source)
                        try:  #475 (line in Coconut source)
                            _coconut_match_temp_34["str"] = str  #475 (line in Coconut source)
                        except _coconut.NameError:  #475 (line in Coconut source)
                            pass  #475 (line in Coconut source)

                    _coconut_match_temp_34["name"] = _coconut_match_set_name_name  #475 (line in Coconut source)
                    _coconut_exec('_coconut_match_temp_33 = str', _coconut_match_temp_34)  #475 (line in Coconut source)
                    _coconut_match_temp_33 = _coconut_match_temp_34["_coconut_match_temp_33"]  #475 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_33  #475 (line in Coconut source)
                if not _coconut_match_kwargs:  #475 (line in Coconut source)
                    _coconut_match_check_7 = True  #475 (line in Coconut source)
            if _coconut_match_check_7:  #475 (line in Coconut source)
                name = _coconut_match_set_name_name  #475 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #475 (line in Coconut source)

                return _coconut_tail_call_of(_param_maybe)(((lambda _coconut_obj: _coconut_obj.envQueryParams) if TYPE_CHECKING else _coconut.operator.attrgetter("envQueryParams")), name, tp)  #475 (line in Coconut source)



        if _coconut_match_check_7 is False:  #468 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def queryParamMaybe[A]:', _coconut_match_args)  #468 (line in Coconut source)




if TYPE_CHECKING:  #478 (line in Coconut source)
    _coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #478 (line in Coconut source)
    @_coconut.typing.overload  #478 (line in Coconut source)
    @_coconut_tco  #478 (line in Coconut source)
    def formParamMaybe(name: str) -> ActionM[Maybe[str]]:  #478 (line in Coconut source)
        """
    formParamMaybe :: Parsable a => Text -> ActionM (Maybe a)
    """  #478 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #478 (line in Coconut source)
    @_coconut.typing.overload  #478 (line in Coconut source)
    @_coconut_tco  #478 (line in Coconut source)
    def formParamMaybe(name: str, tp: T.Type[_coconut_typevar_A_8]) -> ActionM[Maybe[_coconut_typevar_A_8]]:  #478 (line in Coconut source)
        """
    formParamMaybe :: Parsable a => Text -> ActionM (Maybe a)
    """  #478 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #478 (line in Coconut source)
    @_coconut.typing.overload  #478 (line in Coconut source)
    @_coconut_tco  #478 (line in Coconut source)
    def formParamMaybe(name: str, tp: T.Any) -> ActionM[Maybe[T.Any]]:  #478 (line in Coconut source)
        """
    formParamMaybe :: Parsable a => Text -> ActionM (Maybe a)
    """  #478 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #478 (line in Coconut source)
    @_coconut_tco  #478 (line in Coconut source)
    def formParamMaybe(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #478 (line in Coconut source)
        """
    formParamMaybe :: Parsable a => Text -> ActionM (Maybe a)
    """  #478 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #478 (line in Coconut source)
else:  #478 (line in Coconut source)
    @_coconut_tco  #478 (line in Coconut source)
    @_coconut_match_params('0 name, tp=...')  #481 (line in Coconut source)
    def formParamMaybe(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #478 (line in Coconut source)
        """
    formParamMaybe :: Parsable a => Text -> ActionM (Maybe a)
    """  #478 (line in Coconut source)

        _coconut_match_check_8 = False  # type: _coconut.bool  #478 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #478 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #478 (line in Coconut source)
        if not _coconut_match_check_8:  #485 (line in Coconut source)
            if TYPE_CHECKING:  #485 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_sentinel  #485 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_sentinel  #485 (line in Coconut source)
                name = _coconut_sentinel  #485 (line in Coconut source)
                tp = _coconut_sentinel  #485 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("name" in _coconut_match_kwargs)) and (not (_coconut_match_args_len > 1 and "tp" in _coconut_match_kwargs)):  #485 (line in Coconut source)
                _coconut_match_temp_35 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("name")  #485 (line in Coconut source)
                _coconut_match_temp_36 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("tp") if "tp" in _coconut_match_kwargs else _coconut_sentinel  #485 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_match_temp_35  #485 (line in Coconut source)
                if _coconut_match_temp_36 is _coconut_sentinel:  #485 (line in Coconut source)
                    _coconut_match_temp_37 = _coconut.globals().copy()  #485 (line in Coconut source)
                    _coconut_match_temp_37.update(_coconut.locals())  #485 (line in Coconut source)
                    if not TYPE_CHECKING:  #485 (line in Coconut source)
                        try:  #485 (line in Coconut source)
                            _coconut_match_temp_37["str"] = str  #485 (line in Coconut source)
                        except _coconut.NameError:  #485 (line in Coconut source)
                            pass  #485 (line in Coconut source)

                    _coconut_match_temp_37["name"] = _coconut_match_set_name_name  #485 (line in Coconut source)
                    _coconut_exec('_coconut_match_temp_36 = str', _coconut_match_temp_37)  #485 (line in Coconut source)
                    _coconut_match_temp_36 = _coconut_match_temp_37["_coconut_match_temp_36"]  #485 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_36  #485 (line in Coconut source)
                if not _coconut_match_kwargs:  #485 (line in Coconut source)
                    _coconut_match_check_8 = True  #485 (line in Coconut source)
            if _coconut_match_check_8:  #485 (line in Coconut source)
                name = _coconut_match_set_name_name  #485 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #485 (line in Coconut source)

                return _coconut_tail_call_of((fmap))(_coconut_partial(_parse_maybe, tp, name), formParams)  #485 (line in Coconut source)



        if _coconut_match_check_8 is False:  #478 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def formParamMaybe[A]:', _coconut_match_args)  #478 (line in Coconut source)




captureParam = pathParam  #488 (line in Coconut source)
captureParamMaybe = pathParamMaybe  #489 (line in Coconut source)

#: pathParams :: ActionM [Param]
pathParams: ActionM[_coconut.typing.Sequence[Param]] = asks(((lambda _coconut_obj: _coconut_obj.envPathParams) if TYPE_CHECKING else _coconut.operator.attrgetter("envPathParams")))  #492 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #492 (line in Coconut source)
captureParams = pathParams  #493 (line in Coconut source)

#: queryParams :: ActionM [Param]
queryParams: ActionM[_coconut.typing.Sequence[Param]] = asks(((lambda _coconut_obj: _coconut_obj.envQueryParams) if TYPE_CHECKING else _coconut.operator.attrgetter("envQueryParams")))  #496 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #496 (line in Coconut source)


def _decode_param(param: (_coconut.typing.Tuple[bytes, bytes])) -> Param:  #499 (line in Coconut source)
    return (_decode(param[0]), _decode(param[1]))  #499 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_decode_param)  #499 (line in Coconut source)


_coconut_typevar_C_0 = _coconut.typing.TypeVar("_coconut_typevar_C_0", infer_variance=True)  #502 (line in Coconut source)

def _decode_file(found: (_coconut.typing.Tuple[bytes, FileInfo[_coconut_typevar_C_0]])) -> (_coconut.typing.Tuple[str, FileInfo[_coconut_typevar_C_0]]):  #502 (line in Coconut source)
    return (_decode(found[0]), found[1])  #502 (line in Coconut source)


#: ActionM's files, by the names of their fields
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_decode_file)  #502 (line in Coconut source)


_coconut_typevar_C_1 = _coconut.typing.TypeVar("_coconut_typevar_C_1", infer_variance=True)  #506 (line in Coconut source)
if TYPE_CHECKING:  #506 (line in Coconut source)
    _Files: _coconut.typing.TypeAlias = '_coconut.typing.Sequence[(_coconut.typing.Tuple[str, FileInfo[_coconut_typevar_C_1]])]'  #506 (line in Coconut source)
else:  #506 (line in Coconut source)
    _Files = _coconut_type_alias('_Files', '_coconut.typing.Sequence[(_coconut.typing.Tuple[str, FileInfo[_coconut_typevar_C_1]])]', _coconut.globals(), None, None, (_coconut_typevar_C_1,))  #506 (line in Coconut source)



def _parse_form(options: ParseRequestBodyOptions, back_end: T.Any, found: _Body) -> (_coconut.typing.Tuple[_coconut.typing.Sequence[Param], _Files[T.Any]]):  #509 (line in Coconut source)
    try:  #510 (line in Coconut source)
        fields, sent = unIO(parseRequestBodyEx(options, back_end, found.again()))  #511 (line in Coconut source)
        return ([_decode_param(field) for field in fields], [_decode_file(one) for one in sent])  #512 (line in Coconut source)
    except RequestParseException as err:  #513 (line in Coconut source)
        raise WaiRequestParseException(err) from err  #514 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parse_form)  #509 (line in Coconut source)


_form: ActionM[(_coconut.typing.Tuple[_coconut.typing.Sequence[Param], _Files[bytes]])] = _with_body(_coconut_partial(_parse_form, defaultParseRequestBodyOptions, lbsBackEnd))  #517 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #517 (line in Coconut source)

#: formParams :: ActionM [Param]
formParams: ActionM[_coconut.typing.Sequence[Param]] = (fmap)(_coconut.operator.itemgetter((0)), _form)  #520 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #520 (line in Coconut source)

#: files :: ActionM [File ByteString]
#: -- what was sent in the form's file fields: [(name, FileInfo), ...]
files: ActionM[_Files[bytes]] = (fmap)(_coconut.operator.itemgetter((1)), _form)  #524 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #524 (line in Coconut source)


@_coconut_tco  #527 (line in Coconut source)
def filesOpts(options: ParseRequestBodyOptions, use: _coconut.typing.Callable[[_coconut.typing.Sequence[Param], _Files[str]], ActionM[T.Any]]) -> ActionM[T.Any]:  #527 (line in Coconut source)
    """
    filesOpts :: ParseRequestBodyOptions -> ([Param] -> [File FilePath] -> ActionM a) -> ActionM a
    -- with the files saved as temporary ones, which are deleted afterward
    """  #531 (line in Coconut source)
    def _coconut_lambda_builder_0(_coconut_lambda_locals_0, _coconut_lambda_refs_0):  #532 (line in Coconut source)
        if TYPE_CHECKING:  #532 (line in Coconut source)
            state = _coconut.typing.cast(_coconut.typing.Any, None)  #532 (line in Coconut source)
        else:  #532 (line in Coconut source)
            try: state = _coconut_lambda_locals_0['state'] if 'state' in _coconut_lambda_locals_0 else _coconut_lambda_refs_0()[0]()  #532 (line in Coconut source)
            except _coconut.NameError: pass  #532 (line in Coconut source)
        @_coconut_tco  #532 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #532 (line in Coconut source)
        def _coconut_lambda_2(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #532 (line in Coconut source)
            _coconut_match_check_9 = False  #532 (line in Coconut source)
            if TYPE_CHECKING:  #532 (line in Coconut source)
                _coconut_match_set_name_fields = _coconut_sentinel  #532 (line in Coconut source)
                _coconut_match_set_name_sent = _coconut_sentinel  #532 (line in Coconut source)
                fields = _coconut_sentinel  #532 (line in Coconut source)
                sent = _coconut_sentinel  #532 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #533 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #532 (line in Coconut source)
            if _coconut_match_args_len == 1:  #532 (line in Coconut source)
                _coconut_match_temp_38 = _coconut_match_args[0]  #532 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_38, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_38, _coconut.list) or _coconut.isinstance(_coconut_match_temp_38, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_38) == 2):  #532 (line in Coconut source)
                    _coconut_match_set_name_fields = _coconut_match_temp_38[0]  #532 (line in Coconut source)
                    _coconut_match_set_name_sent = _coconut_match_temp_38[1]  #532 (line in Coconut source)
                    if not _coconut_match_kwargs:  #532 (line in Coconut source)
                        _coconut_match_check_9 = True  #532 (line in Coconut source)
            if _coconut_match_check_9:  #532 (line in Coconut source)
                fields = _coconut_match_set_name_fields  #532 (line in Coconut source)
                sent = _coconut_match_set_name_sent  #532 (line in Coconut source)
            if _coconut_match_check_9 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_38, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_38, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_38, _coconut.str_like_types)):  #532 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'_with_body(_parse_form$(options, tempFileBackEnd$(state))) `bind` (def ((fields, sent)) => use(fields, sent))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #532 (line in Coconut source)
            if _coconut_match_check_9 is False:  #532 (line in Coconut source)
                raise _coconut_FunctionMatchError('_with_body(_parse_form$(options, tempFileBackEnd$(state))) `bind` (def ((fields, sent)) => use(fields, sent))', _coconut_match_args)  #532 (line in Coconut source)
            return _coconut_tail_call_of(use)(fields, sent)  #533 (line in Coconut source)

        return _coconut_lambda_2  #532 (line in Coconut source)
    return _coconut_tail_call_of(runResourceT)(withInternalState(lambda state:  #532 (line in Coconut source)
        ((bind)(_with_body(_coconut_partial(_parse_form, options, _coconut_partial(tempFileBackEnd, state))), (_coconut_lambda_builder_0(_coconut.locals(), TYPE_CHECKING or (lambda: (lambda: state, ))))))))  #533 (line in Coconut source)


# The response:

if not TYPE_CHECKING: _coconut_lazy_annotate_def(filesOpts)  #527 (line in Coconut source)


@_coconut_tco  #539 (line in Coconut source)
def _modify_response(func: _coconut.typing.Callable[[_ScottyResponse], _ScottyResponse]) -> ActionM[Unit]:  #539 (line in Coconut source)
    def _coconut_lambda_3(env: ActionEnv):  #540 (line in Coconut source)
        return env.envResponse  #540 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_3, None, {"ActionEnv": lambda: ActionEnv})  #540 (line in Coconut source)



    return _coconut_tail_call_of((bind))(asks(_coconut_lambda_3), (lambda ref: liftIO(modifyIORef(ref, func))))  #540 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_modify_response)  #539 (line in Coconut source)


@_coconut_tco  #543 (line in Coconut source)
def _set_content(content: Content) -> ActionM[Unit]:  #543 (line in Coconut source)
    return _coconut_tail_call_of(_modify_response)(lambda res: res._replace(srContent=content))  #543 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_set_content)  #543 (line in Coconut source)


@_coconut_tco  #546 (line in Coconut source)
def status(code: Status) -> ActionM[Unit]:  #546 (line in Coconut source)
    """
    status :: Status -> ActionM ()
    -- it's status200 until then
    """  #550 (line in Coconut source)
    return _coconut_tail_call_of(_modify_response)(lambda res: res._replace(srStatus=code))  #551 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(status)  #546 (line in Coconut source)


@_coconut_tco  #554 (line in Coconut source)
def _change_headers(func: _coconut.typing.Callable[[ResponseHeaders], ResponseHeaders]) -> ActionM[Unit]:  #554 (line in Coconut source)
    return _coconut_tail_call_of(_modify_response)(lambda res: res._replace(srHeaders=func(res.srHeaders)))  #555 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_change_headers)  #554 (line in Coconut source)


@_coconut_tco  #558 (line in Coconut source)
def addHeader(name: str, value: str) -> ActionM[Unit]:  #558 (line in Coconut source)
    """
    addHeader :: Text -> Text -> ActionM ()
    -- as well as any others with the name
    """  #562 (line in Coconut source)
    return _coconut_tail_call_of(_change_headers)(lambda headers: [(_header_name(name), _to_bytes(value)), *headers])  #563 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(addHeader)  #558 (line in Coconut source)


@_coconut_tco  #566 (line in Coconut source)
def setHeader(name: str, value: str) -> ActionM[Unit]:  #566 (line in Coconut source)
    """
    setHeader :: Text -> Text -> ActionM ()
    -- in place of any others with the name
    """  #570 (line in Coconut source)
    return _coconut_tail_call_of(_change_headers)(lambda headers: [  #571 (line in Coconut source)
        (_header_name(name), _to_bytes(value)), *(header for header in headers if header[0] != _header_name(name))])  #572 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setHeader)  #566 (line in Coconut source)


@_coconut_tco  #576 (line in Coconut source)
def _with_type(content_type: bytes, contents: bytes) -> ActionM[Unit]:  #576 (line in Coconut source)
    """Set the body, and its type unless there's one already."""  #577 (line in Coconut source)
    return _coconut_tail_call_of(_modify_response)(lambda res: res._replace(  #578 (line in Coconut source)
        srContent=ContentBuilder(byteString(contents)),  #579 (line in Coconut source)
        srHeaders=(  #580 (line in Coconut source)
            res.srHeaders if any((name == hContentType for name, _value in res.srHeaders))  #581 (line in Coconut source)
            else [(hContentType, content_type), *res.srHeaders])))  #582 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_type)  #576 (line in Coconut source)


@_coconut_tco  #587 (line in Coconut source)
def text(contents: str) -> ActionM[Unit]:  #587 (line in Coconut source)
    """
    text :: Text -> ActionM ()
    """  #590 (line in Coconut source)
    return _coconut_tail_call_of(_with_type)(b"text/plain; charset=utf-8", contents.encode())  #591 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(text)  #587 (line in Coconut source)


@_coconut_tco  #594 (line in Coconut source)
def html(contents: str) -> ActionM[Unit]:  #594 (line in Coconut source)
    """
    html :: Text -> ActionM ()
    -- for making it, see Lucid: html(renderText(page))
    """  #598 (line in Coconut source)
    return _coconut_tail_call_of(_with_type)(b"text/html; charset=utf-8", contents.encode())  #599 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(html)  #594 (line in Coconut source)


@_coconut_tco  #602 (line in Coconut source)
def json(x: T.Any) -> ActionM[Unit]:  #602 (line in Coconut source)
    """
    json :: ToJSON a => a -> ActionM ()
    """  #605 (line in Coconut source)
    return _coconut_tail_call_of(_with_type)(b"application/json; charset=utf-8", encode(x))  #606 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(json)  #602 (line in Coconut source)


@_coconut_tco  #609 (line in Coconut source)
def file(path: str) -> ActionM[Unit]:  #609 (line in Coconut source)
    """
    file :: FilePath -> ActionM ()
    -- (this doesn't set its type)
    """  #613 (line in Coconut source)
    return _coconut_tail_call_of(_set_content)(ContentFile(path))  #614 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(file)  #609 (line in Coconut source)


@_coconut_tco  #617 (line in Coconut source)
def stream(contents: StreamingBody) -> ActionM[Unit]:  #617 (line in Coconut source)
    """
    stream :: StreamingBody -> ActionM ()
    """  #620 (line in Coconut source)
    return _coconut_tail_call_of(_set_content)(ContentStream(contents))  #621 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(stream)  #617 (line in Coconut source)


@_coconut_tco  #624 (line in Coconut source)
def raw(contents: bytes) -> ActionM[Unit]:  #624 (line in Coconut source)
    """
    raw :: ByteString -> ActionM ()
    """  #627 (line in Coconut source)
    return _coconut_tail_call_of(_set_content)(ContentBuilder(byteString(contents)))  #628 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(raw)  #624 (line in Coconut source)


@_coconut_tco  #631 (line in Coconut source)
def nested(app: Application) -> ActionM[Unit]:  #631 (line in Coconut source)
    """
    nested :: Application -> ActionM ()
    -- whatever another application would answer
    """  #635 (line in Coconut source)
    return _coconut_tail_call_of((bind))((bind)(request, (lambda req: liftIO((bind)(newIORef(nothing), (lambda ref: ((bind)(  #636 (line in Coconut source)
        app(req, lambda res: fmap(const(ResponseReceived()), modifyIORef(ref, const(res)))), (lambda _: readIORef(ref))))))))),  #637 (line in Coconut source)
        (_coconut_base_compose(ContentResponse, (_set_content, 0, False))))  #638 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(nested)  #631 (line in Coconut source)


def _coconut_lambda_4(env: ActionEnv):  #641 (line in Coconut source)
    return env.envResponse  #641 (line in Coconut source)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_4)  #641 (line in Coconut source)



_get_response: ActionM[_ScottyResponse] = (bind)(asks(_coconut_lambda_4), (lambda ref: liftIO(readIORef(ref))))  #642 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #641 (line in Coconut source)

#: getResponseStatus :: ActionM Status
getResponseStatus: ActionM[Status] = (fmap)(((lambda _coconut_obj: _coconut_obj.srStatus) if TYPE_CHECKING else _coconut.operator.attrgetter("srStatus")), _get_response)  #644 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #644 (line in Coconut source)
#: getResponseHeaders :: ActionM ResponseHeaders
getResponseHeaders: ActionM[ResponseHeaders] = (fmap)(((lambda _coconut_obj: _coconut_obj.srHeaders) if TYPE_CHECKING else _coconut.operator.attrgetter("srHeaders")), _get_response)  #646 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #646 (line in Coconut source)
#: getResponseContent :: ActionM Content
getResponseContent: ActionM[Content] = (fmap)(((lambda _coconut_obj: _coconut_obj.srContent) if TYPE_CHECKING else _coconut.operator.attrgetter("srContent")), _get_response)  #648 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #648 (line in Coconut source)


@_coconut_tco  #651 (line in Coconut source)
def _make_response(res: _ScottyResponse) -> Response:  #651 (line in Coconut source)
    _coconut_case_match_to_1 = res.srContent  #652 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #653 (line in Coconut source)
    if TYPE_CHECKING:  #653 (line in Coconut source)
        _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #653 (line in Coconut source)
        _coconut_match_set_name_builder = _coconut_sentinel  #653 (line in Coconut source)
        builder = _coconut_sentinel  #653 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_1, ContentBuilder):  #653 (line in Coconut source)
        _coconut_match_temp_39 = _coconut_case_match_to_1 if _coconut_type(_coconut_case_match_to_1) is ContentBuilder and _coconut.len(_coconut_case_match_to_1) == 1 else _coconut_match_data_fields(_coconut_case_match_to_1, ContentBuilder, 'ContentBuilder', 1)  #653 (line in Coconut source)
        if _coconut_match_temp_39 is not None:  #653 (line in Coconut source)
            _coconut_match_set_name_builder = _coconut_match_temp_39[0]  #653 (line in Coconut source)
            _coconut_case_match_check_1 = True  #653 (line in Coconut source)
    if _coconut_case_match_check_1:  #653 (line in Coconut source)
        builder = _coconut_match_set_name_builder  #653 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #653 (line in Coconut source)
        return _coconut_tail_call_of(responseBuilder)(res.srStatus, res.srHeaders, builder)  #653 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #654 (line in Coconut source)
        if TYPE_CHECKING:  #654 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #654 (line in Coconut source)
            _coconut_match_set_name_path = _coconut_sentinel  #654 (line in Coconut source)
            path = _coconut_sentinel  #654 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, ContentFile):  #654 (line in Coconut source)
            _coconut_match_temp_40 = _coconut_case_match_to_1 if _coconut_type(_coconut_case_match_to_1) is ContentFile and _coconut.len(_coconut_case_match_to_1) == 1 else _coconut_match_data_fields(_coconut_case_match_to_1, ContentFile, 'ContentFile', 1)  #654 (line in Coconut source)
            if _coconut_match_temp_40 is not None:  #654 (line in Coconut source)
                _coconut_match_set_name_path = _coconut_match_temp_40[0]  #654 (line in Coconut source)
                _coconut_case_match_check_1 = True  #654 (line in Coconut source)
        if _coconut_case_match_check_1:  #654 (line in Coconut source)
            path = _coconut_match_set_name_path  #654 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #654 (line in Coconut source)
            return _coconut_tail_call_of(responseFile)(res.srStatus, res.srHeaders, path)  #654 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #655 (line in Coconut source)
        if TYPE_CHECKING:  #655 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #655 (line in Coconut source)
            _coconut_match_set_name_contents = _coconut_sentinel  #655 (line in Coconut source)
            contents = _coconut_sentinel  #655 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, ContentStream):  #655 (line in Coconut source)
            _coconut_match_temp_41 = _coconut_case_match_to_1 if _coconut_type(_coconut_case_match_to_1) is ContentStream and _coconut.len(_coconut_case_match_to_1) == 1 else _coconut_match_data_fields(_coconut_case_match_to_1, ContentStream, 'ContentStream', 1)  #655 (line in Coconut source)
            if _coconut_match_temp_41 is not None:  #655 (line in Coconut source)
                _coconut_match_set_name_contents = _coconut_match_temp_41[0]  #655 (line in Coconut source)
                _coconut_case_match_check_1 = True  #655 (line in Coconut source)
        if _coconut_case_match_check_1:  #655 (line in Coconut source)
            contents = _coconut_match_set_name_contents  #655 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #655 (line in Coconut source)
            return _coconut_tail_call_of(responseStream)(res.srStatus, res.srHeaders, contents)  #655 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #656 (line in Coconut source)
        if TYPE_CHECKING:  #656 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #656 (line in Coconut source)
            _coconut_match_set_name_other = _coconut_sentinel  #656 (line in Coconut source)
            other = _coconut_sentinel  #656 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, ContentResponse):  #656 (line in Coconut source)
            _coconut_match_temp_42 = _coconut_case_match_to_1 if _coconut_type(_coconut_case_match_to_1) is ContentResponse and _coconut.len(_coconut_case_match_to_1) == 1 else _coconut_match_data_fields(_coconut_case_match_to_1, ContentResponse, 'ContentResponse', 1)  #656 (line in Coconut source)
            if _coconut_match_temp_42 is not None:  #656 (line in Coconut source)
                _coconut_match_set_name_other = _coconut_match_temp_42[0]  #656 (line in Coconut source)
                _coconut_case_match_check_1 = True  #656 (line in Coconut source)
        if _coconut_case_match_check_1:  #656 (line in Coconut source)
            other = _coconut_match_set_name_other  #656 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #656 (line in Coconut source)
            return other  #656 (line in Coconut source)


# Routes:

    if _coconut_case_match_check_1 is False:  #652 (line in Coconut source)
        if TYPE_CHECKING:  #652 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #652 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, ContentBuilder) or _coconut.isinstance(_coconut_case_match_to_1, ContentFile) or _coconut.isinstance(_coconut_case_match_to_1, ContentStream) or _coconut.isinstance(_coconut_case_match_to_1, ContentResponse):  #652 (line in Coconut source)
                _coconut.match_already_handled()  #652 (line in Coconut source)
            else:  #652 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_1)  #652 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_1)  #652 (line in Coconut source)

    raise _coconut_MatchError('match res.srContent:', _coconut_case_match_to_1)  #652 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_make_response)  #651 (line in Coconut source)


class _coconut_union_RoutePattern(_coconut.union_base):  #661 (line in Coconut source)
    """
    data RoutePattern = Capture Text | Literal Text | Function (Request -> Maybe [Param])
    -- a str is a Capture
    """  #665 (line in Coconut source)
    __slots__ = ()  #661 (line in Coconut source)
    if TYPE_CHECKING:  #661 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Capture], _coconut.typing.Type[Literal], _coconut.typing.Type[Function]], ...]]'  #661 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_RoutePattern]]'  #661 (line in Coconut source)
    else:  #661 (line in Coconut source)
        _coconut_union_variants = ('Capture', 'Literal', 'Function')  #661 (line in Coconut source)
_coconut.class_named(_coconut_py_str('RoutePattern'))(_coconut_union_RoutePattern)  #661 (line in Coconut source)
class Capture(_coconut_union_RoutePattern, _coconut.typing.NamedTuple("Capture", [("pattern", 'str')]), _coconut.union_variant):  #666 (line in Coconut source)
    __slots__ = ()  #666 (line in Coconut source)
    _coconut_is_data = True  #666 (line in Coconut source)
    __match_args__ = ('pattern',)  #666 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #666 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #666 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #666 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #666 (line in Coconut source)
    def __eq__(self, other):  #666 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #666 (line in Coconut source)
    def __hash__(self):  #666 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #666 (line in Coconut source)
    if not TYPE_CHECKING:  #666 (line in Coconut source)
        pattern: str  #666 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #666 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #666 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #666 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #666 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #666 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (pattern,) = _coconut.data_field_getters(1)  #666 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #666 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('pattern',))  #666 (line in Coconut source)
class Literal(_coconut_union_RoutePattern, _coconut.typing.NamedTuple("Literal", [("path", 'str')]), _coconut.union_variant):  #667 (line in Coconut source)
    __slots__ = ()  #667 (line in Coconut source)
    _coconut_is_data = True  #667 (line in Coconut source)
    __match_args__ = ('path',)  #667 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #667 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #667 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #667 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #667 (line in Coconut source)
    def __eq__(self, other):  #667 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #667 (line in Coconut source)
    def __hash__(self):  #667 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #667 (line in Coconut source)
    if not TYPE_CHECKING:  #667 (line in Coconut source)
        path: str  #667 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #667 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #667 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #667 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #667 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #667 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (path,) = _coconut.data_field_getters(1)  #667 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #667 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('path',))  #667 (line in Coconut source)
class Function(_coconut_union_RoutePattern, _coconut.typing.NamedTuple("Function", [("func", '_coconut.typing.Callable[[Request], Maybe[_coconut.typing.Sequence[Param]]]')]), _coconut.union_variant):  #668 (line in Coconut source)
    __slots__ = ()  #668 (line in Coconut source)
    _coconut_is_data = True  #668 (line in Coconut source)
    __match_args__ = ('func',)  #668 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #668 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #668 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #668 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #668 (line in Coconut source)
    def __eq__(self, other):  #668 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #668 (line in Coconut source)
    def __hash__(self):  #668 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #668 (line in Coconut source)
    if not TYPE_CHECKING:  #668 (line in Coconut source)
        func: _coconut.typing.Callable[[Request], Maybe[_coconut.typing.Sequence[Param]]]  #668 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #668 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #668 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #668 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #668 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #668 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (func,) = _coconut.data_field_getters(1)  #668 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #668 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('func',))  #668 (line in Coconut source)


#: capture :: String -> RoutePattern
#: -- a path in which anything after a colon can be anything (see pathParam)
if TYPE_CHECKING:  #661 (line in Coconut source)
    RoutePattern = Capture | Literal | Function  #661 (line in Coconut source)
else:  #661 (line in Coconut source)
    _coconut_union_RoutePattern.__union_variants__ = (Capture, Literal, Function)  #661 (line in Coconut source)
    _coconut_union_RoutePattern.__union__ = _coconut_union_RoutePattern  #661 (line in Coconut source)
    RoutePattern = _coconut_union_RoutePattern  #661 (line in Coconut source)

capture: _coconut.typing.Callable[[str], RoutePattern] = Capture  #673 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #673 (line in Coconut source)

#: literal :: String -> RoutePattern
#: -- a path in which a colon's only a colon
literal: _coconut.typing.Callable[[str], RoutePattern] = Literal  #677 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #677 (line in Coconut source)

#: function :: (Request -> Maybe [Param]) -> RoutePattern
#: -- Nothing for a request that isn't for this route, or what pathParam gets
function: _coconut.typing.Callable[[_coconut.typing.Callable[[Request], Maybe[_coconut.typing.Sequence[Param]]]], RoutePattern] = Function  #681 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #681 (line in Coconut source)


def regex(pattern: str) -> RoutePattern:  #684 (line in Coconut source)
    """
    regex :: String -> RoutePattern
    -- pathParam("0") is what it matched, and pathParam("1") and so on are its
    --  groups
    """  #689 (line in Coconut source)
    _coconut_where_compiled_0 = mkRegex(pattern)  #691 (line in Coconut source)


    return Function(lambda req: fmap(_groups, matchRegexAll(_coconut_where_compiled_0, _path(req))))  #690 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(regex)  #684 (line in Coconut source)


def _groups(match_: (_coconut.typing.Tuple[str, str, str, _coconut.typing.Sequence[str]])) -> _coconut.typing.Sequence[Param]:  #694 (line in Coconut source)
    return [(str(i), group) for i, group in enumerate([match_[1], *match_[3]])]  #695 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_groups)  #694 (line in Coconut source)


def _path(req: Request) -> str:  #698 (line in Coconut source)
    return "/" + "/".join(req.pathInfo)  #698 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_path)  #698 (line in Coconut source)


if TYPE_CHECKING:  #701 (line in Coconut source)
    @_coconut_tco  #701 (line in Coconut source)
    def _match_route(pattern: RoutePattern, req: Request) -> Maybe[_coconut.typing.Sequence[Param]]:  #701 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #701 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_1(pattern: RoutePattern, req: Request) -> None:  #701 (line in Coconut source)
        if _coconut.isinstance(pattern, Literal) or _coconut.isinstance(pattern, Function) or _coconut.isinstance(pattern, Capture):  #701 (line in Coconut source)
            pass  #701 (line in Coconut source)
        else:  #701 (line in Coconut source)
            _coconut.match_must_be_total(pattern)  #701 (line in Coconut source)

else:  #701 (line in Coconut source)
    @_coconut_tco  #701 (line in Coconut source)
    @_coconut_match_params('1 pattern, req', {"pattern": 'RoutePattern', "req": 'Request', "return": 'Maybe[_coconut.typing.Sequence[Param]]'})  #702 (line in Coconut source)
    def _match_route(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #701 (line in Coconut source)

        _coconut_match_check_10 = False  # type: _coconut.bool  #701 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #701 (line in Coconut source)

        if TYPE_CHECKING:  #701 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #701 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #701 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #701 (line in Coconut source)
        if not _coconut_match_check_10:  #703 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #703 (line in Coconut source)
            if TYPE_CHECKING:  #703 (line in Coconut source)
                _coconut_match_set_name_path = _coconut_sentinel  #703 (line in Coconut source)
                _coconut_match_set_name_req = _coconut_sentinel  #703 (line in Coconut source)
                path = _coconut_sentinel  #703 (line in Coconut source)
                req = _coconut_sentinel  #703 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("req" in _coconut_match_kwargs)):  #703 (line in Coconut source)
                _coconut_match_temp_43 = _coconut_match_args[0]  #703 (line in Coconut source)
                _coconut_match_temp_44 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("req")  #703 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_43, Literal):  #703 (line in Coconut source)
                    _coconut_match_temp_45 = _coconut_match_temp_43 if _coconut_type(_coconut_match_temp_43) is Literal and _coconut.len(_coconut_match_temp_43) == 1 else _coconut_match_data_fields(_coconut_match_temp_43, Literal, 'Literal', 1)  #703 (line in Coconut source)
                    _coconut_match_set_name_req = _coconut_match_temp_44  #703 (line in Coconut source)
                    if _coconut_match_temp_45 is not None:  #703 (line in Coconut source)
                        _coconut_match_set_name_path = _coconut_match_temp_45[0]  #703 (line in Coconut source)
                        if not _coconut_match_kwargs:  #703 (line in Coconut source)
                            _coconut_match_check_10 = True  #703 (line in Coconut source)
            if _coconut_match_check_10:  #703 (line in Coconut source)
                path = _coconut_match_set_name_path  #703 (line in Coconut source)
                req = _coconut_match_set_name_req  #703 (line in Coconut source)

                if path == _path(req):  #703 (line in Coconut source)
                    return _coconut_tail_call_of(Just)([])  #703 (line in Coconut source)
                return nothing  #703 (line in Coconut source)

        if not _coconut_match_check_10:  #704 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #704 (line in Coconut source)
            if TYPE_CHECKING:  #704 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #704 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #704 (line in Coconut source)
                _coconut_match_set_name_req = _coconut_sentinel  #704 (line in Coconut source)
                func = _coconut_sentinel  #704 (line in Coconut source)
                req = _coconut_sentinel  #704 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("req" in _coconut_match_kwargs)):  #704 (line in Coconut source)
                _coconut_match_temp_46 = _coconut_match_args[0]  #704 (line in Coconut source)
                _coconut_match_temp_47 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("req")  #704 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_46, Function):  #704 (line in Coconut source)
                    _coconut_match_temp_48 = _coconut_match_temp_46 if _coconut_type(_coconut_match_temp_46) is Function and _coconut.len(_coconut_match_temp_46) == 1 else _coconut_match_data_fields(_coconut_match_temp_46, Function, 'Function', 1)  #704 (line in Coconut source)
                    _coconut_match_set_name_req = _coconut_match_temp_47  #704 (line in Coconut source)
                    if _coconut_match_temp_48 is not None:  #704 (line in Coconut source)
                        _coconut_match_set_name_func = _coconut_match_temp_48[0]  #704 (line in Coconut source)
                        if not _coconut_match_kwargs:  #704 (line in Coconut source)
                            _coconut_match_check_10 = True  #704 (line in Coconut source)
            if _coconut_match_check_10:  #704 (line in Coconut source)
                func = _coconut_match_set_name_func  #704 (line in Coconut source)
                req = _coconut_match_set_name_req  #704 (line in Coconut source)

                return _coconut_tail_call_of(func)(req)  #704 (line in Coconut source)

        if not _coconut_match_check_10:  #705 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #705 (line in Coconut source)
            if TYPE_CHECKING:  #705 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #705 (line in Coconut source)
                _coconut_match_set_name_pattern = _coconut_sentinel  #705 (line in Coconut source)
                _coconut_match_set_name_req = _coconut_sentinel  #705 (line in Coconut source)
                pattern = _coconut_sentinel  #705 (line in Coconut source)
                req = _coconut_sentinel  #705 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("req" in _coconut_match_kwargs)):  #705 (line in Coconut source)
                _coconut_match_temp_49 = _coconut_match_args[0]  #705 (line in Coconut source)
                _coconut_match_temp_50 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("req")  #705 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_49, Capture):  #705 (line in Coconut source)
                    _coconut_match_temp_51 = _coconut_match_temp_49 if _coconut_type(_coconut_match_temp_49) is Capture and _coconut.len(_coconut_match_temp_49) == 1 else _coconut_match_data_fields(_coconut_match_temp_49, Capture, 'Capture', 1)  #705 (line in Coconut source)
                    _coconut_match_set_name_req = _coconut_match_temp_50  #705 (line in Coconut source)
                    if _coconut_match_temp_51 is not None:  #705 (line in Coconut source)
                        _coconut_match_set_name_pattern = _coconut_match_temp_51[0]  #705 (line in Coconut source)
                        if not _coconut_match_kwargs:  #705 (line in Coconut source)
                            _coconut_match_check_10 = True  #705 (line in Coconut source)
            if _coconut_match_check_10:  #705 (line in Coconut source)
                pattern = _coconut_match_set_name_pattern  #705 (line in Coconut source)
                req = _coconut_match_set_name_req  #705 (line in Coconut source)

                return _coconut_tail_call_of(_match_segments)(pattern.split("/"), _without_repeats(["", *req.pathInfo]))  #705 (line in Coconut source)



        if _coconut_match_check_10 is False:  #701 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _match_route:', _coconut_match_args)  #701 (line in Coconut source)




def _without_repeats(segments: _coconut.typing.Sequence[str]) -> _coconut.typing.Sequence[str]:  #708 (line in Coconut source)
    """Without the empty segments that are from having several slashes in a row."""  #709 (line in Coconut source)
    return [segment for segment, after in zip(segments, [*segments[1:], None]) if segment or after != ""]  #710 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_without_repeats)  #708 (line in Coconut source)


@_coconut_tco  #713 (line in Coconut source)
def _match_segments(pattern: _coconut.typing.Sequence[str], segments: _coconut.typing.Sequence[str]) -> Maybe[_coconut.typing.Sequence[Param]]:  #713 (line in Coconut source)
    pairs = list(zip(pattern, segments))  #714 (line in Coconut source)
# (either can have a slash at its end)
    left = [*pattern[len(pairs):], *segments[len(pairs):]]  #716 (line in Coconut source)
    if any(left) or not all((wanted.startswith(":") or wanted == segment for wanted, segment in pairs)):  #717 (line in Coconut source)
        return nothing  #718 (line in Coconut source)
    return _coconut_tail_call_of(Just)([(wanted[1:], segment) for wanted, segment in reversed(pairs) if wanted.startswith(":")])  #719 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_match_segments)  #713 (line in Coconut source)


class _Route(_coconut.typing.NamedTuple("_Route", [("method", '_coconut.typing.Optional[StdMethod]'), ("pattern", 'RoutePattern'), ("action", 'ActionM[T.Any]'), ("limit", 'float'), ("handler", 'Maybe[Handler[T.Any]]')])):  #722 (line in Coconut source)
    __slots__ = ()  #722 (line in Coconut source)
    _coconut_is_data = True  #722 (line in Coconut source)
    __match_args__ = ('method', 'pattern', 'action', 'limit', 'handler')  #722 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #722 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #722 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #722 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #722 (line in Coconut source)
    def __eq__(self, other):  #722 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #722 (line in Coconut source)
    def __hash__(self):  #722 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #722 (line in Coconut source)
    if not TYPE_CHECKING:  #722 (line in Coconut source)
        method: _coconut.typing.Optional[StdMethod]  #722 (line in Coconut source)
        pattern: RoutePattern  #722 (line in Coconut source)
        action: ActionM[T.Any]  #722 (line in Coconut source)
        limit: float  #722 (line in Coconut source)
        handler: Maybe[Handler[T.Any]]  #722 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #722 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #722 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #722 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #722 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #722 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (method, pattern, action, limit, handler,) = _coconut.data_field_getters(5)  #722 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #722 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('method', 'pattern', 'action', 'limit', 'handler'))  #722 (line in Coconut source)


class ScottyState(_coconut.typing.NamedTuple("ScottyState", [("middlewares", '_coconut.typing.Sequence[Middleware]'), ("routes", '_coconut.typing.Sequence[_Route]'), ("handler", 'Maybe[Handler[T.Any]]'), ("limit", 'float')])):  #731 (line in Coconut source)
    """
    data ScottyState
    -- what a ScottyM puts together
    """  #740 (line in Coconut source)


#: defaultScottyState :: ScottyState
    __slots__ = ()  #731 (line in Coconut source)
    _coconut_is_data = True  #731 (line in Coconut source)
    __match_args__ = ('middlewares', 'routes', 'handler', 'limit')  #731 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #731 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #731 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #731 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #731 (line in Coconut source)
    def __eq__(self, other):  #731 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #731 (line in Coconut source)
    def __hash__(self):  #731 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #731 (line in Coconut source)
    if not TYPE_CHECKING:  #731 (line in Coconut source)
        middlewares: _coconut.typing.Sequence[Middleware]  #731 (line in Coconut source)
        routes: _coconut.typing.Sequence[_Route]  #731 (line in Coconut source)
        handler: Maybe[Handler[T.Any]]  #731 (line in Coconut source)
        limit: float  #731 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #731 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #731 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #731 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #731 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #731 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (middlewares, routes, handler, limit,) = _coconut.data_field_getters(4)  #731 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #731 (line in Coconut source)
    def __new__(cls,  #731 (line in Coconut source)
        middlewares: _coconut.typing.Sequence[Middleware]=[],  #732 (line in Coconut source)
        routes: _coconut.typing.Sequence[_Route]=[],  #733 (line in Coconut source)
        handler: Maybe[Handler[T.Any]]=nothing,  #734 (line in Coconut source)
        limit: float=float("inf")):  #735 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (middlewares, routes, handler, limit))  #731 (line in Coconut source)
    if not TYPE_CHECKING:  #731 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2], 3: __new__.__defaults__[3]}  #731 (line in Coconut source)
        _field_defaults = {"middlewares": __new__.__defaults__[0], "routes": __new__.__defaults__[1], "handler": __new__.__defaults__[2], "limit": __new__.__defaults__[3]}  #731 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('middlewares', 'routes', 'handler', 'limit'))  #731 (line in Coconut source)

defaultScottyState: ScottyState = ScottyState()  #744 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #744 (line in Coconut source)

#: type ScottyM = ScottyT IO
_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #747 (line in Coconut source)
if TYPE_CHECKING:  #747 (line in Coconut source)
    ScottyM: _coconut.typing.TypeAlias = 'State[ScottyState, _coconut_typevar_A_9]'  #747 (line in Coconut source)
else:  #747 (line in Coconut source)
    ScottyM = _coconut_type_alias('ScottyM', 'State[ScottyState, _coconut_typevar_A_9]', _coconut.globals(), None, None, (_coconut_typevar_A_9,))  #747 (line in Coconut source)



@_coconut_tco  #750 (line in Coconut source)
def middleware(added: Middleware) -> ScottyM[Unit]:  #750 (line in Coconut source)
    """
    middleware :: Middleware -> ScottyM ()
    -- for all of the routes, wherever this is. The first is the outermost.
    """  #754 (line in Coconut source)
    return _coconut_tail_call_of(modify)(lambda state: state._replace(middlewares=[*state.middlewares, added]))  #755 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(middleware)  #750 (line in Coconut source)


@_coconut_tco  #758 (line in Coconut source)
def defaultHandler(handler: Handler[T.Any]) -> ScottyM[Unit]:  #758 (line in Coconut source)
    """
    defaultHandler :: ErrorHandler IO -> ScottyM ()
    -- what the routes after this do with exceptions of a type:
    --  defaultHandler(Handler(def (e: ValueError) => status(status400)))
    """  #763 (line in Coconut source)
    return _coconut_tail_call_of(modify)(lambda state: state._replace(handler=Just(handler)))  #764 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(defaultHandler)  #758 (line in Coconut source)


@_coconut_tco  #767 (line in Coconut source)
def setMaxRequestBodySize(kilobytes: int) -> ScottyM[Unit]:  #767 (line in Coconut source)
    """
    setMaxRequestBodySize :: Kilobytes -> ScottyM ()
    -- for the routes after this
    """  #771 (line in Coconut source)
    if kilobytes <= 0:  #772 (line in Coconut source)
        raise ValueError("Requires request body size to be greater than 0")  #773 (line in Coconut source)
    return _coconut_tail_call_of(modify)(lambda state: state._replace(limit=kilobytes * 1024))  #774 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setMaxRequestBodySize)  #767 (line in Coconut source)


@_coconut_tco  #777 (line in Coconut source)
def _add_route(method_: _coconut.typing.Optional[StdMethod], pattern: _coconut.typing.Union[RoutePattern, str], action: ActionM[T.Any]) -> ScottyM[Unit]:  #777 (line in Coconut source)
    return _coconut_tail_call_of(modify)(lambda state: state._replace(routes=[*state.routes, _Route(  #778 (line in Coconut source)
        method_, Capture(pattern) if (isinstance)(pattern, str) else pattern, action, state.limit, state.handler)]))  #779 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_add_route)  #777 (line in Coconut source)


@_coconut_tco  #783 (line in Coconut source)
def addroute(method_: StdMethod, pattern: _coconut.typing.Union[RoutePattern, str], action: ActionM[T.Any]) -> ScottyM[Unit]:  #783 (line in Coconut source)
    """
    addroute :: StdMethod -> RoutePattern -> ActionM () -> ScottyM ()
    """  #786 (line in Coconut source)
    return _coconut_tail_call_of(_add_route)(method_, pattern, action)  #787 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(addroute)  #783 (line in Coconut source)


@_coconut_tco  #790 (line in Coconut source)
def matchAny(pattern: _coconut.typing.Union[RoutePattern, str], action: ActionM[T.Any]) -> ScottyM[Unit]:  #790 (line in Coconut source)
    """
    matchAny :: RoutePattern -> ActionM () -> ScottyM ()
    -- a route for every method
    """  #794 (line in Coconut source)
    return _coconut_tail_call_of(_add_route)(None, pattern, action)  #795 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(matchAny)  #790 (line in Coconut source)


@_coconut_tco  #798 (line in Coconut source)
def notFound(action: ActionM[T.Any]) -> ScottyM[Unit]:  #798 (line in Coconut source)
    """
    notFound :: ActionM () -> ScottyM ()
    -- for whatever no route before this answered, with a status of 404 unless
    --  the action sets another
    """  #803 (line in Coconut source)
    return _coconut_tail_call_of(matchAny)(Function(lambda req: Just([("path", _path(req)),])), (bind)(status(status404), (lambda _: action)))  #804 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(notFound)  #798 (line in Coconut source)


if TYPE_CHECKING:  #807 (line in Coconut source)
    _AddRoute: _coconut.typing.TypeAlias = '_coconut.typing.Callable[[_coconut.typing.Union[RoutePattern, str], ActionM[T.Any]], ScottyM[Unit]]'  #807 (line in Coconut source)
else:  #807 (line in Coconut source)
    _AddRoute = _coconut_type_alias('_AddRoute', '_coconut.typing.Callable[[_coconut.typing.Union[RoutePattern, str], ActionM[T.Any]], ScottyM[Unit]]', _coconut.globals())  #807 (line in Coconut source)


#: get :: RoutePattern -> ActionM () -> ScottyM ()
get: _AddRoute = _coconut_partial(addroute, GET())  #810 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #810 (line in Coconut source)
#: post :: RoutePattern -> ActionM () -> ScottyM ()
post: _AddRoute = _coconut_partial(addroute, POST())  #812 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #812 (line in Coconut source)
#: put :: RoutePattern -> ActionM () -> ScottyM ()
put: _AddRoute = _coconut_partial(addroute, PUT())  #814 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #814 (line in Coconut source)
#: delete :: RoutePattern -> ActionM () -> ScottyM ()
delete: _AddRoute = _coconut_partial(addroute, DELETE())  #816 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #816 (line in Coconut source)
#: patch :: RoutePattern -> ActionM () -> ScottyM ()
patch: _AddRoute = _coconut_partial(addroute, PATCH())  #818 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #818 (line in Coconut source)
#: options :: RoutePattern -> ActionM () -> ScottyM ()
options: _AddRoute = _coconut_partial(addroute, OPTIONS())  #820 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #820 (line in Coconut source)


# Running it:

class Options(_coconut.typing.NamedTuple("Options", [("verbose", 'int'), ("settings", 'Settings')])):  #825 (line in Coconut source)
    """
    data Options = Options {verbose :: Int, settings :: Settings}
    -- whether to say when it starts, and when a route throws something, and
    --  Warp's settings
    """  #830 (line in Coconut source)


#: defaultOptions :: Options
    __slots__ = ()  #825 (line in Coconut source)
    _coconut_is_data = True  #825 (line in Coconut source)
    __match_args__ = ('verbose', 'settings')  #825 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #825 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #825 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #825 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #825 (line in Coconut source)
    def __eq__(self, other):  #825 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #825 (line in Coconut source)
    def __hash__(self):  #825 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #825 (line in Coconut source)
    if not TYPE_CHECKING:  #825 (line in Coconut source)
        verbose: int  #825 (line in Coconut source)
        settings: Settings  #825 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #825 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #825 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #825 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #825 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #825 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (verbose, settings,) = _coconut.data_field_getters(2)  #825 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #825 (line in Coconut source)
    def __new__(cls, verbose: int=1, settings: Settings=defaultSettings):  #825 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (verbose, settings))  #825 (line in Coconut source)
    if not TYPE_CHECKING:  #825 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1]}  #825 (line in Coconut source)
        _field_defaults = {"verbose": __new__.__defaults__[0], "settings": __new__.__defaults__[1]}  #825 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('verbose', 'settings'))  #825 (line in Coconut source)

defaultOptions: Options = Options()  #834 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #834 (line in Coconut source)

if TYPE_CHECKING:  #836 (line in Coconut source)
    _RunAction: _coconut.typing.TypeAlias = '_coconut.typing.Callable[[ActionM[T.Any]], T.Any]'  #836 (line in Coconut source)
else:  #836 (line in Coconut source)
    _RunAction = _coconut_type_alias('_RunAction', '_coconut.typing.Callable[[ActionM[T.Any]], T.Any]', _coconut.globals())  #836 (line in Coconut source)



@_coconut_tco  #839 (line in Coconut source)
def _is_answered(handler: Maybe[Handler[T.Any]], verbose: int, run: _RunAction, action: ActionM[T.Any]) -> bool:  #839 (line in Coconut source)
    """Run an action, returning whether there's a response, rather than the next route having to be tried."""  #840 (line in Coconut source)
    try:  #841 (line in Coconut source)
        run(action)  #842 (line in Coconut source)
        return True  #843 (line in Coconut source)
    except SomeAsyncException:  #844 (line in Coconut source)
        raise  #845 (line in Coconut source)
    except Exception as exc:  #846 (line in Coconut source)
        return _coconut_tail_call_of(_recover)(handler, verbose, run, exc)  #847 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_answered)  #839 (line in Coconut source)


if TYPE_CHECKING:  #850 (line in Coconut source)
    @_coconut_tco  #850 (line in Coconut source)
    def _recover(handler: Maybe[Handler[T.Any]], verbose: int, run: _RunAction, exc: Exception) -> bool:  #850 (line in Coconut source)
        """The response for an exception."""  #850 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #850 (line in Coconut source)
else:  #850 (line in Coconut source)
    @_coconut_tco  #850 (line in Coconut source)
    @_coconut_match_params('1 handler, verbose, run, exc', {"handler": 'Maybe[Handler[T.Any]]', "verbose": 'int', "run": '_RunAction', "exc": 'Exception', "return": 'bool'})  #851 (line in Coconut source)
    def _recover(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #850 (line in Coconut source)
        """The response for an exception."""  #850 (line in Coconut source)

        _coconut_match_check_11 = False  # type: _coconut.bool  #850 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #850 (line in Coconut source)

        if TYPE_CHECKING:  #850 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #850 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #850 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #850 (line in Coconut source)
        if not _coconut_match_check_11:  #853 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #853 (line in Coconut source)
            if TYPE_CHECKING:  #853 (line in Coconut source)
                _coconut_match_set_name_exc = _coconut_sentinel  #853 (line in Coconut source)
                exc = _coconut_sentinel  #853 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 3) != ("exc" in _coconut_match_kwargs)):  #853 (line in Coconut source)
                _coconut_match_temp_52 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("exc")  #853 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_52, _Next):  #853 (line in Coconut source)
                    _coconut_match_set_name_exc = _coconut_match_temp_52  #853 (line in Coconut source)
                    if not _coconut_match_kwargs:  #853 (line in Coconut source)
                        _coconut_match_check_11 = True  #853 (line in Coconut source)
            if _coconut_match_check_11:  #853 (line in Coconut source)
                exc = _coconut_match_set_name_exc  #853 (line in Coconut source)

                return False  #853 (line in Coconut source)

        if not _coconut_match_check_11:  #854 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #854 (line in Coconut source)
            if TYPE_CHECKING:  #854 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #854 (line in Coconut source)
                _coconut_match_set_name_exc = _coconut_sentinel  #854 (line in Coconut source)
                exc = _coconut_sentinel  #854 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 3) != ("exc" in _coconut_match_kwargs)):  #854 (line in Coconut source)
                _coconut_match_temp_53 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("exc")  #854 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_53, _Finish):  #854 (line in Coconut source)
                    _coconut_match_set_name_exc = _coconut_match_temp_53  #854 (line in Coconut source)
                    if not _coconut_match_kwargs:  #854 (line in Coconut source)
                        _coconut_match_check_11 = True  #854 (line in Coconut source)
            if _coconut_match_check_11:  #854 (line in Coconut source)
                exc = _coconut_match_set_name_exc  #854 (line in Coconut source)

                return True  #854 (line in Coconut source)

        if not _coconut_match_check_11:  #855 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #855 (line in Coconut source)
            if TYPE_CHECKING:  #855 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #855 (line in Coconut source)
                _coconut_match_set_name_run = _coconut_sentinel  #855 (line in Coconut source)
                _coconut_match_set_name_exc = _coconut_sentinel  #855 (line in Coconut source)
                run = _coconut_sentinel  #855 (line in Coconut source)
                exc = _coconut_sentinel  #855 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 2) != ("run" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("exc" in _coconut_match_kwargs)):  #855 (line in Coconut source)
                _coconut_match_temp_54 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("run")  #855 (line in Coconut source)
                _coconut_match_temp_55 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("exc")  #855 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_55, _Redirect):  #855 (line in Coconut source)
                    _coconut_match_set_name_run = _coconut_match_temp_54  #855 (line in Coconut source)
                    _coconut_match_set_name_exc = _coconut_match_temp_55  #855 (line in Coconut source)
                    if not _coconut_match_kwargs:  #855 (line in Coconut source)
                        _coconut_match_check_11 = True  #855 (line in Coconut source)
            if _coconut_match_check_11:  #855 (line in Coconut source)
                run = _coconut_match_set_name_run  #855 (line in Coconut source)
                exc = _coconut_match_set_name_exc  #855 (line in Coconut source)

                run((bind)(status(status302), (lambda _: setHeader("Location", exc.args[0]))))  #856 (line in Coconut source)
                return True  #857 (line in Coconut source)

        if not _coconut_match_check_11:  #858 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #858 (line in Coconut source)
            if TYPE_CHECKING:  #858 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #858 (line in Coconut source)
                _coconut_match_set_name_handler = _coconut_sentinel  #858 (line in Coconut source)
                _coconut_match_set_name_verbose = _coconut_sentinel  #858 (line in Coconut source)
                _coconut_match_set_name_run = _coconut_sentinel  #858 (line in Coconut source)
                _coconut_match_set_name_exc = _coconut_sentinel  #858 (line in Coconut source)
                handler = _coconut_sentinel  #858 (line in Coconut source)
                verbose = _coconut_sentinel  #858 (line in Coconut source)
                run = _coconut_sentinel  #858 (line in Coconut source)
                exc = _coconut_sentinel  #858 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 1) != ("verbose" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("run" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("exc" in _coconut_match_kwargs)):  #858 (line in Coconut source)
                _coconut_match_temp_56 = _coconut_match_args[0]  #858 (line in Coconut source)
                _coconut_match_temp_57 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("verbose")  #858 (line in Coconut source)
                _coconut_match_temp_58 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("run")  #858 (line in Coconut source)
                _coconut_match_temp_59 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("exc")  #858 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_56, Just):  #858 (line in Coconut source)
                    _coconut_match_temp_60 = _coconut_match_fields(_coconut_match_temp_56, Just, 'Just', 1)  #858 (line in Coconut source)
                    _coconut_match_set_name_verbose = _coconut_match_temp_57  #858 (line in Coconut source)
                    _coconut_match_set_name_run = _coconut_match_temp_58  #858 (line in Coconut source)
                    _coconut_match_set_name_exc = _coconut_match_temp_59  #858 (line in Coconut source)
                    if _coconut_match_temp_60 is not None:  #858 (line in Coconut source)
                        _coconut_match_set_name_handler = _coconut_match_temp_60[0]  #858 (line in Coconut source)
                        if not _coconut_match_kwargs:  #858 (line in Coconut source)
                            _coconut_match_check_11 = True  #858 (line in Coconut source)
            if _coconut_match_check_11:  #858 (line in Coconut source)
                handler = _coconut_match_set_name_handler  #858 (line in Coconut source)
                verbose = _coconut_match_set_name_verbose  #858 (line in Coconut source)
                run = _coconut_match_set_name_run  #858 (line in Coconut source)
                exc = _coconut_match_set_name_exc  #858 (line in Coconut source)
                if (isinstance)(exc, _handled_type(handler.handler)):  #858 (line in Coconut source)

                    return _coconut_tail_call_of(_is_answered)(nothing, verbose, run, handler.handler(exc))  #859 (line in Coconut source)
                else:  #858 (line in Coconut source)
                    _coconut_match_check_11 = False  #858 (line in Coconut source)

        if not _coconut_match_check_11:  #860 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #860 (line in Coconut source)
            if TYPE_CHECKING:  #860 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #860 (line in Coconut source)
                _coconut_match_set_name_run = _coconut_sentinel  #860 (line in Coconut source)
                _coconut_match_set_name_exc = _coconut_sentinel  #860 (line in Coconut source)
                run = _coconut_sentinel  #860 (line in Coconut source)
                exc = _coconut_sentinel  #860 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 2) != ("run" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("exc" in _coconut_match_kwargs)):  #860 (line in Coconut source)
                _coconut_match_temp_61 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("run")  #860 (line in Coconut source)
                _coconut_match_temp_62 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("exc")  #860 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_62, StatusError):  #860 (line in Coconut source)
                    _coconut_match_set_name_run = _coconut_match_temp_61  #860 (line in Coconut source)
                    _coconut_match_set_name_exc = _coconut_match_temp_62  #860 (line in Coconut source)
                    if not _coconut_match_kwargs:  #860 (line in Coconut source)
                        _coconut_match_check_11 = True  #860 (line in Coconut source)
            if _coconut_match_check_11:  #860 (line in Coconut source)
                run = _coconut_match_set_name_run  #860 (line in Coconut source)
                exc = _coconut_match_set_name_exc  #860 (line in Coconut source)

                title = "{_coconut_format_0} {_coconut_format_1}".format(_coconut_format_0=(exc.status.statusCode), _coconut_format_1=(_decode(exc.status.statusMessage)))  #861 (line in Coconut source)
                run((bind)(status(exc.status), (lambda _: html("<h1>{_coconut_format_0}</h1>{_coconut_format_1}".format(_coconut_format_0=(title), _coconut_format_1=(exc.message))))))  #862 (line in Coconut source)
                return True  #863 (line in Coconut source)

        if not _coconut_match_check_11:  #864 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #864 (line in Coconut source)
            if TYPE_CHECKING:  #864 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #864 (line in Coconut source)
                _coconut_match_set_name_run = _coconut_sentinel  #864 (line in Coconut source)
                _coconut_match_set_name_exc = _coconut_sentinel  #864 (line in Coconut source)
                run = _coconut_sentinel  #864 (line in Coconut source)
                exc = _coconut_sentinel  #864 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 2) != ("run" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("exc" in _coconut_match_kwargs)):  #864 (line in Coconut source)
                _coconut_match_temp_63 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("run")  #864 (line in Coconut source)
                _coconut_match_temp_64 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("exc")  #864 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_64, ScottyException):  #864 (line in Coconut source)
                    _coconut_match_set_name_run = _coconut_match_temp_63  #864 (line in Coconut source)
                    _coconut_match_set_name_exc = _coconut_match_temp_64  #864 (line in Coconut source)
                    if not _coconut_match_kwargs:  #864 (line in Coconut source)
                        _coconut_match_check_11 = True  #864 (line in Coconut source)
            if _coconut_match_check_11:  #864 (line in Coconut source)
                run = _coconut_match_set_name_run  #864 (line in Coconut source)
                exc = _coconut_match_set_name_exc  #864 (line in Coconut source)

                code, message = exc._response()  #865 (line in Coconut source)
                run((bind)(status(code), (lambda _: text(_decode(message)))))  #866 (line in Coconut source)
                return True  #867 (line in Coconut source)

        if not _coconut_match_check_11:  #868 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #868 (line in Coconut source)
            if TYPE_CHECKING:  #868 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #868 (line in Coconut source)
                _coconut_match_set_name_verbose = _coconut_sentinel  #868 (line in Coconut source)
                _coconut_match_set_name_run = _coconut_sentinel  #868 (line in Coconut source)
                _coconut_match_set_name_exc = _coconut_sentinel  #868 (line in Coconut source)
                verbose = _coconut_sentinel  #868 (line in Coconut source)
                run = _coconut_sentinel  #868 (line in Coconut source)
                exc = _coconut_sentinel  #868 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 1) != ("verbose" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("run" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("exc" in _coconut_match_kwargs)):  #868 (line in Coconut source)
                _coconut_match_temp_65 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("verbose")  #868 (line in Coconut source)
                _coconut_match_temp_66 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("run")  #868 (line in Coconut source)
                _coconut_match_temp_67 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("exc")  #868 (line in Coconut source)
                _coconut_match_set_name_verbose = _coconut_match_temp_65  #868 (line in Coconut source)
                _coconut_match_set_name_run = _coconut_match_temp_66  #868 (line in Coconut source)
                _coconut_match_set_name_exc = _coconut_match_temp_67  #868 (line in Coconut source)
                if not _coconut_match_kwargs:  #868 (line in Coconut source)
                    _coconut_match_check_11 = True  #868 (line in Coconut source)
            if _coconut_match_check_11:  #868 (line in Coconut source)
                verbose = _coconut_match_set_name_verbose  #868 (line in Coconut source)
                run = _coconut_match_set_name_run  #868 (line in Coconut source)
                exc = _coconut_match_set_name_exc  #868 (line in Coconut source)

                if verbose > 0:  #869 (line in Coconut source)
                    print("".join(_traceback.format_exception(type(exc), exc, exc.__traceback__)), file=_sys.stderr, end="")  #870 (line in Coconut source)
                run(status(status500))  #871 (line in Coconut source)
                return True  #872 (line in Coconut source)



        if _coconut_match_check_11 is False:  #850 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _recover:', _coconut_match_args)  #850 (line in Coconut source)




@_coconut_tco  #875 (line in Coconut source)
def _try_route(verbose: int, req: Request, body_: _Body, route: _Route) -> _coconut.typing.Optional[Response]:  #875 (line in Coconut source)
    """What a route answers, if it's for this request, and doesn't leave it to the next."""  #876 (line in Coconut source)
    if route.method is not None and renderStdMethod(route.method) != req.requestMethod:  #877 (line in Coconut source)
        return None  #878 (line in Coconut source)
    _coconut_case_match_to_2 = _match_route(route.pattern, req)  #879 (line in Coconut source)
    _coconut_case_match_check_2 = False  # type: _coconut.bool  #880 (line in Coconut source)
    if TYPE_CHECKING:  #880 (line in Coconut source)
        _coconut_case_match_to_2_orig = _coconut_case_match_to_2  #880 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_2, Nothing):  #880 (line in Coconut source)
        _coconut_match_temp_68 = _coconut_match_fields(_coconut_case_match_to_2, Nothing, 'Nothing', 0)  #880 (line in Coconut source)
        if _coconut_match_temp_68 is not None:  #880 (line in Coconut source)
            _coconut_case_match_check_2 = True  #880 (line in Coconut source)
    if _coconut_case_match_check_2 is True:  #880 (line in Coconut source)
        return None  #881 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #882 (line in Coconut source)
        if TYPE_CHECKING:  #882 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #882 (line in Coconut source)
            _coconut_match_set_name_params = _coconut_sentinel  #882 (line in Coconut source)
            params = _coconut_sentinel  #882 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, Just):  #882 (line in Coconut source)
            _coconut_match_temp_69 = _coconut_match_fields(_coconut_case_match_to_2, Just, 'Just', 1)  #882 (line in Coconut source)
            if _coconut_match_temp_69 is not None:  #882 (line in Coconut source)
                _coconut_match_set_name_params = _coconut_match_temp_69[0]  #882 (line in Coconut source)
                _coconut_case_match_check_2 = True  #882 (line in Coconut source)
        if _coconut_case_match_check_2:  #882 (line in Coconut source)
            params = _coconut_match_set_name_params  #882 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #882 (line in Coconut source)
            body_.limit = route.limit  # NOQA (as each route can have its own)  #883 (line in Coconut source)
            query = [(_decode(name), maybe("", _decode, value)) for name, value in req.queryString]  #884 (line in Coconut source)
            ref = unIO(newIORef(_ScottyResponse()))  #885 (line in Coconut source)
            env = ActionEnv(req, params, query, body_, ref)  #886 (line in Coconut source)
            answered = _is_answered(route.handler, verbose, lambda action: unIO(runReaderT(action, env)), route.action)  #887 (line in Coconut source)
            if answered:  #888 (line in Coconut source)
                return _coconut_tail_call_of(_make_response)(unIO(readIORef(ref)))  #888 (line in Coconut source)
            return None  #888 (line in Coconut source)


    if _coconut_case_match_check_2 is False:  #879 (line in Coconut source)
        if TYPE_CHECKING:  #879 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #879 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_2, Nothing) or _coconut.isinstance(_coconut_case_match_to_2, Just):  #879 (line in Coconut source)
                _coconut.match_already_handled()  #879 (line in Coconut source)
            else:  #879 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_2)  #879 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_2)  #879 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_try_route)  #875 (line in Coconut source)


def _find_response(verbose: int, routes: _coconut.typing.Sequence[_Route], req: Request) -> Response:  #891 (line in Coconut source)
    return next((found for found in map(_coconut_partial(_try_route, verbose, req, _Body(req)), routes) if found is not None), _not_found)  #892 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_find_response)  #891 (line in Coconut source)


_not_found: Response = responseLBS(status404, [("Content-Type", "text/html"),], b"<h1>404: File Not Found!</h1>")  #895 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #895 (line in Coconut source)


def _application(verbose: int, state: ScottyState) -> Application:  #898 (line in Coconut source)
    return reduce(lambda app, added: added(app), reversed(state.middlewares), lambda req, respond:  #899 (line in Coconut source)
        ((bind)(IO(lambda: _find_response(verbose, state.routes, req)), respond)))  #900 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_application)  #898 (line in Coconut source)


@_coconut_tco  #904 (line in Coconut source)
def scottyApp(defs: ScottyM[T.Any]) -> IO[Application]:  #904 (line in Coconut source)
    """
    scottyApp :: ScottyM () -> IO Application
    -- to run some other way, or to test (see Test.Hspec.Wai)
    """  #908 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _application(1, execState(defs, defaultScottyState)))  #909 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(scottyApp)  #904 (line in Coconut source)


@_coconut_tco  #912 (line in Coconut source)
def _start(opts: Options, defs: ScottyM[T.Any], run: _coconut.typing.Callable[[Application], IO[Unit]]) -> IO[Unit]:  #912 (line in Coconut source)
    app = _application(opts.verbose, execState(defs, defaultScottyState))  #913 (line in Coconut source)
    banner = "Setting phasers to stun... (port {_coconut_format_0}) (ctrl-c to quit)".format(_coconut_format_0=(getPort(opts.settings)))  #914 (line in Coconut source)
    return _coconut_tail_call_of((bind))((putStrLn(banner) if opts.verbose > 0 else IO.__pure__(())), (lambda _: run(app)))  #915 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_start)  #912 (line in Coconut source)


@_coconut_tco  #918 (line in Coconut source)
def scottyOpts(opts: Options, defs: ScottyM[T.Any]) -> IO[Unit]:  #918 (line in Coconut source)
    """
    scottyOpts :: Options -> ScottyM () -> IO ()
    """  #921 (line in Coconut source)
    return _coconut_tail_call_of(_start)(opts, defs, _coconut_partial(runSettings, opts.settings))  #922 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(scottyOpts)  #918 (line in Coconut source)


@_coconut_tco  #925 (line in Coconut source)
def scottySocket(opts: Options, sock: T.Any, defs: ScottyM[T.Any]) -> IO[Unit]:  #925 (line in Coconut source)
    """
    scottySocket :: Options -> Socket -> ScottyM () -> IO ()
    """  #928 (line in Coconut source)
    return _coconut_tail_call_of(_start)(opts, defs, _coconut_partial(runSettingsSocket, opts.settings, sock))  #929 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(scottySocket)  #925 (line in Coconut source)


@_coconut_tco  #932 (line in Coconut source)
def scotty(port: Port, defs: ScottyM[T.Any]) -> IO[Unit]:  #932 (line in Coconut source)
    """
    scotty :: Port -> ScottyM () -> IO ()
    """  #935 (line in Coconut source)
    return _coconut_tail_call_of(scottyOpts)(defaultOptions._replace(settings=setPort(port, defaultSettings)), defs)  #936 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(scotty)  #932 (line in Coconut source)


__all__ = [  #939 (line in Coconut source)
    "catch",  #940 (line in Coconut source)
    "raise_",  #941 (line in Coconut source)
    "Content",  #942 (line in Coconut source)
    "ActionEnv",  #943 (line in Coconut source)
    "StatusError",  #944 (line in Coconut source)
    "ScottyException",  #945 (line in Coconut source)
    "RequestTooLarge",  #946 (line in Coconut source)
    "MalformedJSON",  #947 (line in Coconut source)
    "FailedToParseJSON",  #948 (line in Coconut source)
    "PathParameterNotFound",  #949 (line in Coconut source)
    "QueryParameterNotFound",  #950 (line in Coconut source)
    "FormFieldNotFound",  #951 (line in Coconut source)
    "FailedToParseParameter",  #952 (line in Coconut source)
    "WaiRequestParseException",  #953 (line in Coconut source)
    "throw",  #954 (line in Coconut source)
    "raiseStatus",  #955 (line in Coconut source)
    "next_",  #956 (line in Coconut source)
    "finish",  #957 (line in Coconut source)
    "redirect",  #958 (line in Coconut source)
    "rescue",  #959 (line in Coconut source)
    "liftAndCatchIO",  #960 (line in Coconut source)
    "request",  #961 (line in Coconut source)
    "header",  #962 (line in Coconut source)
    "headers",  #963 (line in Coconut source)
    "body",  #964 (line in Coconut source)
    "bodyReader",  #965 (line in Coconut source)
    "jsonData",  #966 (line in Coconut source)
    "parseParam",  #967 (line in Coconut source)
    "pathParam",  #968 (line in Coconut source)
    "queryParam",  #969 (line in Coconut source)
    "formParam",  #970 (line in Coconut source)
    "pathParamMaybe",  #971 (line in Coconut source)
    "queryParamMaybe",  #972 (line in Coconut source)
    "formParamMaybe",  #973 (line in Coconut source)
    "captureParam",  #974 (line in Coconut source)
    "captureParamMaybe",  #975 (line in Coconut source)
    "pathParams",  #976 (line in Coconut source)
    "captureParams",  #977 (line in Coconut source)
    "queryParams",  #978 (line in Coconut source)
    "formParams",  #979 (line in Coconut source)
    "files",  #980 (line in Coconut source)
    "filesOpts",  #981 (line in Coconut source)
    "status",  #982 (line in Coconut source)
    "addHeader",  #983 (line in Coconut source)
    "setHeader",  #984 (line in Coconut source)
    "text",  #985 (line in Coconut source)
    "html",  #986 (line in Coconut source)
    "json",  #987 (line in Coconut source)
    "file",  #988 (line in Coconut source)
    "stream",  #989 (line in Coconut source)
    "raw",  #990 (line in Coconut source)
    "nested",  #991 (line in Coconut source)
    "getResponseStatus",  #992 (line in Coconut source)
    "getResponseHeaders",  #993 (line in Coconut source)
    "getResponseContent",  #994 (line in Coconut source)
    "RoutePattern",  #995 (line in Coconut source)
    "capture",  #996 (line in Coconut source)
    "literal",  #997 (line in Coconut source)
    "function",  #998 (line in Coconut source)
    "regex",  #999 (line in Coconut source)
    "ScottyState",  #1000 (line in Coconut source)
    "defaultScottyState",  #1001 (line in Coconut source)
    "middleware",  #1002 (line in Coconut source)
    "defaultHandler",  #1003 (line in Coconut source)
    "setMaxRequestBodySize",  #1004 (line in Coconut source)
    "addroute",  #1005 (line in Coconut source)
    "matchAny",  #1006 (line in Coconut source)
    "notFound",  #1007 (line in Coconut source)
    "get",  #1008 (line in Coconut source)
    "post",  #1009 (line in Coconut source)
    "put",  #1010 (line in Coconut source)
    "delete",  #1011 (line in Coconut source)
    "patch",  #1012 (line in Coconut source)
    "options",  #1013 (line in Coconut source)
    "Options",  #1014 (line in Coconut source)
    "defaultOptions",  #1015 (line in Coconut source)
    "scottyApp",  #1016 (line in Coconut source)
    "scottyOpts",  #1017 (line in Coconut source)
    "scottySocket",  #1018 (line in Coconut source)
    "scotty",  #1019 (line in Coconut source)
    "Param",  #1020 (line in Coconut source)
    "ActionM",  #1021 (line in Coconut source)
    "ScottyM",  #1022 (line in Coconut source)
    "ContentBuilder",  #1023 (line in Coconut source)
    "ContentFile",  #1024 (line in Coconut source)
    "ContentStream",  #1025 (line in Coconut source)
    "ContentResponse",  #1026 (line in Coconut source)
    "Capture",  #1027 (line in Coconut source)
    "Literal",  #1028 (line in Coconut source)
    "Function",  #1029 (line in Coconut source)
    "liftIO",  #1030 (line in Coconut source)
    "Handler"]  #1031 (line in Coconut source)
