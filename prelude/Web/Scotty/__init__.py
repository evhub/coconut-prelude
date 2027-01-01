#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x89ffdb0

# Compiled with Coconut version 3.4.0-post_dev140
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
if TYPE_CHECKING:
    from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, count, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, starmap, reiterable, scan, groupsof, memoize, zip_longest, override, flatten, ident, call, safe_call, flip, const, lift, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, unfold, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, py_isinstance, py_issubclass, MatchError, CoconutWarning, MYPY, enumerate, filter, isinstance, issubclass, map, max, min, reversed, zip, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
else:
    from __coconut__ import *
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



import re as _re  #31 (line in Coconut source)
import sys as _sys  #32 (line in Coconut source)
import traceback as _traceback  #33 (line in Coconut source)
if TYPE_CHECKING:  #34 (line in Coconut source)
    import typing as T  #34 (line in Coconut source)
else:  #34 (line in Coconut source)
    try:  #34 (line in Coconut source)
        T = _coconut.typing  #34 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #34 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #34 (line in Coconut source)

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
from prelude.Control.Exception import Handler  #51 (line in Coconut source)
from prelude.Control.Exception import SomeAsyncException  #51 (line in Coconut source)
from prelude.Control.Exception import _handled_type  #51 (line in Coconut source)
from prelude.Control.Exception import throwIO  #51 (line in Coconut source)
from prelude.Control.Monad.Catch import catch  #52 (line in Coconut source)
from prelude.Control.Monad.State import State  #53 (line in Coconut source)
from prelude.Control.Monad.State import execState  #53 (line in Coconut source)
from prelude.Control.Monad.State import modify  #53 (line in Coconut source)
from prelude.Control.Monad.Trans.Reader import ReaderT  #54 (line in Coconut source)
from prelude.Control.Monad.Trans.Reader import asks  #54 (line in Coconut source)
from prelude.Control.Monad.Trans.Reader import runReaderT  #54 (line in Coconut source)
from prelude.Control.Monad.Trans.Resource import runResourceT  #55 (line in Coconut source)
from prelude.Control.Monad.Trans.Resource import withInternalState  #55 (line in Coconut source)
from prelude.Data.Aeson import Error  #56 (line in Coconut source)
from prelude.Data.Aeson import Success  #56 (line in Coconut source)
from prelude.Data.Aeson import eitherDecode  #56 (line in Coconut source)
from prelude.Data.Aeson import encode  #56 (line in Coconut source)
from prelude.Data.Aeson import fromJSON  #56 (line in Coconut source)
from prelude.Data.ByteString.Builder import Builder  #57 (line in Coconut source)
from prelude.Data.ByteString.Builder import byteString  #57 (line in Coconut source)
from prelude.Data.IORef import IORef  #58 (line in Coconut source)
from prelude.Data.IORef import modifyIORef  #58 (line in Coconut source)
from prelude.Data.IORef import newIORef  #58 (line in Coconut source)
from prelude.Data.IORef import readIORef  #58 (line in Coconut source)
from prelude.Data.List import lookup  #59 (line in Coconut source)
from prelude.Network.HTTP.Types.Header import ResponseHeaders  #60 (line in Coconut source)
from prelude.Network.HTTP.Types.Header import _header_name  #60 (line in Coconut source)
from prelude.Network.HTTP.Types.Header import _to_bytes  #60 (line in Coconut source)
from prelude.Network.HTTP.Types.Header import hContentType  #60 (line in Coconut source)
from prelude.Network.HTTP.Types.Method import DELETE  #66 (line in Coconut source)
from prelude.Network.HTTP.Types.Method import GET  #66 (line in Coconut source)
from prelude.Network.HTTP.Types.Method import OPTIONS  #66 (line in Coconut source)
from prelude.Network.HTTP.Types.Method import PATCH  #66 (line in Coconut source)
from prelude.Network.HTTP.Types.Method import POST  #66 (line in Coconut source)
from prelude.Network.HTTP.Types.Method import PUT  #66 (line in Coconut source)
from prelude.Network.HTTP.Types.Method import StdMethod  #66 (line in Coconut source)
from prelude.Network.HTTP.Types.Method import renderStdMethod  #66 (line in Coconut source)
from prelude.Network.HTTP.Types.Status import Status  #76 (line in Coconut source)
from prelude.Network.HTTP.Types.Status import status200  #76 (line in Coconut source)
from prelude.Network.HTTP.Types.Status import status300  #76 (line in Coconut source)
from prelude.Network.HTTP.Types.Status import status301  #76 (line in Coconut source)
from prelude.Network.HTTP.Types.Status import status302  #76 (line in Coconut source)
from prelude.Network.HTTP.Types.Status import status303  #76 (line in Coconut source)
from prelude.Network.HTTP.Types.Status import status304  #76 (line in Coconut source)
from prelude.Network.HTTP.Types.Status import status307  #76 (line in Coconut source)
from prelude.Network.HTTP.Types.Status import status308  #76 (line in Coconut source)
from prelude.Network.HTTP.Types.Status import status400  #76 (line in Coconut source)
from prelude.Network.HTTP.Types.Status import status404  #76 (line in Coconut source)
from prelude.Network.HTTP.Types.Status import status413  #76 (line in Coconut source)
from prelude.Network.HTTP.Types.Status import status422  #76 (line in Coconut source)
from prelude.Network.HTTP.Types.Status import status500  #76 (line in Coconut source)
from prelude.Web.FormUrlEncoded import Form  #92 (line in Coconut source)
from prelude.Web.FormUrlEncoded import fromForm  #92 (line in Coconut source)
from prelude.Network.Wai import Application  #93 (line in Coconut source)
from prelude.Network.Wai import Middleware  #93 (line in Coconut source)
from prelude.Network.Wai import Request  #93 (line in Coconut source)
from prelude.Network.Wai import Response  #93 (line in Coconut source)
from prelude.Network.Wai import ResponseReceived  #93 (line in Coconut source)
from prelude.Network.Wai import StreamingBody  #93 (line in Coconut source)
from prelude.Network.Wai import responseBuilder  #93 (line in Coconut source)
from prelude.Network.Wai import responseFile  #93 (line in Coconut source)
from prelude.Network.Wai import responseLBS  #93 (line in Coconut source)
from prelude.Network.Wai import responseStream  #93 (line in Coconut source)
from prelude.Network.Wai import setRequestBodyChunks  #93 (line in Coconut source)
from prelude.Network.Wai.Handler.Warp import Port  #106 (line in Coconut source)
from prelude.Network.Wai.Handler.Warp import Settings  #106 (line in Coconut source)
from prelude.Network.Wai.Handler.Warp import defaultSettings  #106 (line in Coconut source)
from prelude.Network.Wai.Handler.Warp import getPort  #106 (line in Coconut source)
from prelude.Network.Wai.Handler.Warp import runSettings  #106 (line in Coconut source)
from prelude.Network.Wai.Handler.Warp import runSettingsSocket  #106 (line in Coconut source)
from prelude.Network.Wai.Handler.Warp import setPort  #106 (line in Coconut source)
from prelude.Network.Wai.Parse import FileInfo  #115 (line in Coconut source)
from prelude.Network.Wai.Parse import ParseRequestBodyOptions  #115 (line in Coconut source)
from prelude.Network.Wai.Parse import RequestParseException  #115 (line in Coconut source)
from prelude.Network.Wai.Parse import defaultParseRequestBodyOptions  #115 (line in Coconut source)
from prelude.Network.Wai.Parse import lbsBackEnd  #115 (line in Coconut source)
from prelude.Network.Wai.Parse import parseRequestBodyEx  #115 (line in Coconut source)
from prelude.Network.Wai.Parse import tempFileBackEnd  #115 (line in Coconut source)
from prelude.Text.Read import readEither  #124 (line in Coconut source)
from prelude.Text.Regex import matchRegexAll  #125 (line in Coconut source)
from prelude.Text.Regex import mkRegex  #125 (line in Coconut source)
from prelude.typevars import TypeForm  #126 (line in Coconut source)
from prelude.util import unalias  #127 (line in Coconut source)
import prelude.Data.Aeson as _Aeson  #128 (line in Coconut source)


#: type Param = (Text, Text)
if TYPE_CHECKING:  #132 (line in Coconut source)
    Param = _coconut.TypeAliasType("Param", '(_coconut.typing.Tuple[str, str])')  # type: _coconut.typing.TypeAlias  #132 (line in Coconut source)
else:  #132 (line in Coconut source)
    Param = _coconut_type_alias('Param', '(_coconut.typing.Tuple[str, str])', _coconut.globals())  #132 (line in Coconut source)



# What a route's action has to work with:


class _coconut_union_Content(_coconut.union_base):  #138 (line in Coconut source)
    """
    data Content
        = ContentBuilder Builder | ContentFile FilePath | ContentStream StreamingBody | ContentResponse Response
    -- the body of a response, so far
    """  #143 (line in Coconut source)
    __slots__ = ()  #138 (line in Coconut source)
    if TYPE_CHECKING:  #138 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[ContentBuilder], _coconut.typing.Type[ContentFile], _coconut.typing.Type[ContentStream], _coconut.typing.Type[ContentResponse]], ...]]'  #138 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Content]]'  #138 (line in Coconut source)
    else:  #138 (line in Coconut source)
        _coconut_union_variants = ('ContentBuilder', 'ContentFile', 'ContentStream', 'ContentResponse')  #138 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_Content = _coconut.class_named(_coconut_py_str('Content'))(_coconut_union_Content)  #138 (line in Coconut source)
class ContentBuilder(_coconut_union_Content, _coconut.NamedTuple("ContentBuilder", [("builder", 'Builder')]), _coconut.union_variant):  #144 (line in Coconut source)
    __slots__ = ()  #144 (line in Coconut source)
    _coconut_is_data = True  #144 (line in Coconut source)
    __match_args__ = ('builder',)  #144 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #144 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #144 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #144 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #144 (line in Coconut source)
    def __eq__(self, other):  #144 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #144 (line in Coconut source)
    def __hash__(self):  #144 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #144 (line in Coconut source)
    if not TYPE_CHECKING:  #144 (line in Coconut source)
        builder: Builder  #144 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #144 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #144 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #144 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #144 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #144 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (builder,) = _coconut.data_field_getters(1)  #144 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #144 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('builder',))  #144 (line in Coconut source)
class ContentFile(_coconut_union_Content, _coconut.NamedTuple("ContentFile", [("path", 'str')]), _coconut.union_variant):  #145 (line in Coconut source)
    __slots__ = ()  #145 (line in Coconut source)
    _coconut_is_data = True  #145 (line in Coconut source)
    __match_args__ = ('path',)  #145 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #145 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #145 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #145 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #145 (line in Coconut source)
    def __eq__(self, other):  #145 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #145 (line in Coconut source)
    def __hash__(self):  #145 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #145 (line in Coconut source)
    if not TYPE_CHECKING:  #145 (line in Coconut source)
        path: str  #145 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #145 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #145 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #145 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #145 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #145 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (path,) = _coconut.data_field_getters(1)  #145 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #145 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('path',))  #145 (line in Coconut source)
class ContentStream(_coconut_union_Content, _coconut.NamedTuple("ContentStream", [("body", 'StreamingBody')]), _coconut.union_variant):  #146 (line in Coconut source)
    __slots__ = ()  #146 (line in Coconut source)
    _coconut_is_data = True  #146 (line in Coconut source)
    __match_args__ = ('body',)  #146 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #146 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #146 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #146 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #146 (line in Coconut source)
    def __eq__(self, other):  #146 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #146 (line in Coconut source)
    def __hash__(self):  #146 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #146 (line in Coconut source)
    if not TYPE_CHECKING:  #146 (line in Coconut source)
        body: StreamingBody  #146 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #146 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #146 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #146 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #146 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #146 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (body,) = _coconut.data_field_getters(1)  #146 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #146 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('body',))  #146 (line in Coconut source)
class ContentResponse(_coconut_union_Content, _coconut.NamedTuple("ContentResponse", [("res", 'Response')]), _coconut.union_variant):  #147 (line in Coconut source)
    __slots__ = ()  #147 (line in Coconut source)
    _coconut_is_data = True  #147 (line in Coconut source)
    __match_args__ = ('res',)  #147 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #147 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #147 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #147 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #147 (line in Coconut source)
    def __eq__(self, other):  #147 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #147 (line in Coconut source)
    def __hash__(self):  #147 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #147 (line in Coconut source)
    if not TYPE_CHECKING:  #147 (line in Coconut source)
        res: Response  #147 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #147 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #147 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #147 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #147 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #147 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (res,) = _coconut.data_field_getters(1)  #147 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #147 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('res',))  #147 (line in Coconut source)


if TYPE_CHECKING:  #138 (line in Coconut source)
    Content: _coconut.typing.TypeAlias = ContentBuilder | ContentFile | ContentStream | ContentResponse  #138 (line in Coconut source)
else:  #138 (line in Coconut source)
    _coconut_union_Content.__union_variants__ = (ContentBuilder, ContentFile, ContentStream, ContentResponse)  #138 (line in Coconut source)
    _coconut_union_Content.__union__ = _coconut_union_Content  #138 (line in Coconut source)
    Content = _coconut_union_Content  #138 (line in Coconut source)

class _ScottyResponse(_coconut.NamedTuple("_ScottyResponse", [("srStatus", 'Status'), ("srHeaders", 'ResponseHeaders'), ("srContent", 'Content')])):  #150 (line in Coconut source)
    __slots__ = ()  #150 (line in Coconut source)
    _coconut_is_data = True  #150 (line in Coconut source)
    __match_args__ = ('srStatus', 'srHeaders', 'srContent')  #150 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #150 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #150 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #150 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #150 (line in Coconut source)
    def __eq__(self, other):  #150 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #150 (line in Coconut source)
    def __hash__(self):  #150 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #150 (line in Coconut source)
    if not TYPE_CHECKING:  #150 (line in Coconut source)
        srStatus: Status  #150 (line in Coconut source)
        srHeaders: ResponseHeaders  #150 (line in Coconut source)
        srContent: Content  #150 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #150 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #150 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #150 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #150 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #150 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (srStatus, srHeaders, srContent,) = _coconut.data_field_getters(3)  #150 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #150 (line in Coconut source)
    def __new__(cls,  #150 (line in Coconut source)
        srStatus: Status=status200,  #151 (line in Coconut source)
        srHeaders: ResponseHeaders=[],  #152 (line in Coconut source)
        srContent: Content=ContentBuilder(byteString(b""))):  #153 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (srStatus, srHeaders, srContent))  #150 (line in Coconut source)
    if not TYPE_CHECKING:  #150 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2]}  #150 (line in Coconut source)
        _field_defaults = {"srStatus": __new__.__defaults__[0], "srHeaders": __new__.__defaults__[1], "srContent": __new__.__defaults__[2]}  #150 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('srStatus', 'srHeaders', 'srContent'))  #150 (line in Coconut source)


class _Body():  #157 (line in Coconut source)
    """A request's body, which any number of routes can read, as long as they read all of it."""  #158 (line in Coconut source)
    __slots__ = ("request", "limit", "whole", "size")  #159 (line in Coconut source)

    def __init__(self, req: Request) -> None:  #161 (line in Coconut source)
        self.request = req  # NOQA (a body's state)  #162 (line in Coconut source)
        self.whole: _coconut.typing.Optional[bytes] = None  # NOQA (all of it, once it's been read)  #163 (line in Coconut source)
        self.size = 0  # NOQA (how much of it has been read)  #164 (line in Coconut source)
        self.limit = float("inf")  # NOQA (how big it can be)  #165 (line in Coconut source)


    def chunk(self) -> bytes:  #167 (line in Coconut source)
        """The next piece of it."""  #168 (line in Coconut source)
        if self.whole is not None:  #169 (line in Coconut source)
            raise RuntimeError("bodyReader: the body was read already")  #170 (line in Coconut source)
        piece = unIO(self.request.requestBody)  #171 (line in Coconut source)
        self.size += len(piece)  # NOQA (a body's state)  #172 (line in Coconut source)
        if self.size > self.limit:  #173 (line in Coconut source)
            raise RequestTooLarge()  #174 (line in Coconut source)
        return piece  #175 (line in Coconut source)


    def read(self) -> bytes:  #177 (line in Coconut source)
        if self.whole is None:  #178 (line in Coconut source)
            self.whole = b"".join(iter(self.chunk, b""))  # NOQA (as above)  #179 (line in Coconut source)
        return T.cast(bytes, self.whole)  #180 (line in Coconut source)


    @_coconut_tco  #182 (line in Coconut source)
    def again(self) -> Request:  #182 (line in Coconut source)
        """The request, with the body to be read from the start."""  #183 (line in Coconut source)
        pieces = iter([self.read(),])  #184 (line in Coconut source)
        return _coconut_tail_call_of(setRequestBodyChunks)(IO(lambda: next(pieces, b"")), self.request)  #185 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #185 (line in Coconut source)

class ActionEnv(_coconut.NamedTuple("ActionEnv", [("envReq", 'Request'), ("envPathParams", '_coconut.typing.Sequence[Param]'), ("envQueryParams", '_coconut.typing.Sequence[Param]'), ("envBody", '_Body'), ("envResponse", 'IORef[_ScottyResponse]')])):  #188 (line in Coconut source)
    """What an action works with."""  #195 (line in Coconut source)


    #: type ActionM = ActionT IO
    #: -- what a route does: reads the request, and puts together a response
    __slots__ = ()  #188 (line in Coconut source)
    _coconut_is_data = True  #188 (line in Coconut source)
    __match_args__ = ('envReq', 'envPathParams', 'envQueryParams', 'envBody', 'envResponse')  #188 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #188 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #188 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #188 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #188 (line in Coconut source)
    def __eq__(self, other):  #188 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #188 (line in Coconut source)
    def __hash__(self):  #188 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #188 (line in Coconut source)
    if not TYPE_CHECKING:  #188 (line in Coconut source)
        envReq: Request  #188 (line in Coconut source)
        envPathParams: _coconut.typing.Sequence[Param]  #188 (line in Coconut source)
        envQueryParams: _coconut.typing.Sequence[Param]  #188 (line in Coconut source)
        envBody: _Body  #188 (line in Coconut source)
        envResponse: IORef[_ScottyResponse]  #188 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #188 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #188 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #188 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #188 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #188 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (envReq, envPathParams, envQueryParams, envBody, envResponse,) = _coconut.data_field_getters(5)  #188 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #188 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('envReq', 'envPathParams', 'envQueryParams', 'envBody', 'envResponse'))  #188 (line in Coconut source)

_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #200 (line in Coconut source)
if TYPE_CHECKING:  #200 (line in Coconut source)
    ActionM = _coconut.TypeAliasType("ActionM", 'ReaderT[ActionEnv, IO, _coconut_typevar_A_0]', type_params=(_coconut_typevar_A_0,))  # type: _coconut.typing.TypeAlias  #200 (line in Coconut source)
else:  #200 (line in Coconut source)
    ActionM = _coconut_type_alias('ActionM', 'ReaderT[ActionEnv, IO, _coconut_typevar_A_0]', _coconut.globals(), None, None, (_coconut_typevar_A_0,))  #200 (line in Coconut source)



# Exceptions:


class _ActionError(Exception):  #206 (line in Coconut source)
    """What next_, finish, and redirect throw."""  #207 (line in Coconut source)


class _Next(_ActionError):  #210 (line in Coconut source)
    """Go on to the next route."""  #211 (line in Coconut source)


class _Finish(_ActionError):  #214 (line in Coconut source)
    """Leave the response as it is."""  #215 (line in Coconut source)


class _Redirect(_ActionError):  #218 (line in Coconut source)
    """Go somewhere else."""  #219 (line in Coconut source)


class StatusError(Exception):  #222 (line in Coconut source)
    """
    data StatusError = StatusError Status Text
    -- what raiseStatus throws
    """  #226 (line in Coconut source)

    def __init__(self, status: Status, message: str) -> None:  #228 (line in Coconut source)
        super().__init__(status, message)  #229 (line in Coconut source)
        self.status = status  # NOQA (an exception's fields)  #230 (line in Coconut source)
        self.message = message  # NOQA (an exception's fields)  #231 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  # NOQA (an exception's fields)  #231 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  # NOQA (an exception's fields)  #231 (line in Coconut source)

class ScottyException(Exception):  #234 (line in Coconut source)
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
    """  #247 (line in Coconut source)

    def _response(self) -> (_coconut.typing.Tuple[Status, bytes]):  #249 (line in Coconut source)
        return (status400, str(self).encode())  #249 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #249 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #249 (line in Coconut source)

class RequestTooLarge(ScottyException):  #252 (line in Coconut source)
    """RequestTooLarge :: ScottyException"""  #253 (line in Coconut source)

    def __str__(self) -> str:  #255 (line in Coconut source)
        return "Request body is too large"  #255 (line in Coconut source)


    def _response(self) -> (_coconut.typing.Tuple[Status, bytes]):  #257 (line in Coconut source)
        return (status413, str(self).encode())  #257 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #257 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #257 (line in Coconut source)

class MalformedJSON(ScottyException):  #260 (line in Coconut source)
    """MalformedJSON :: ByteString -> Text -> ScottyException"""  #261 (line in Coconut source)

    def __str__(self) -> str:  #263 (line in Coconut source)
        return (f"jsonData: malformed\nBody: {self.args[0].decode('utf-8', 'replace')}\nError: {self.args[1]}\n")  #264 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #263 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #263 (line in Coconut source)

class MalformedForm(ScottyException):  #268 (line in Coconut source)
    """MalformedForm :: Text -> ScottyException"""  #269 (line in Coconut source)

    def __str__(self) -> str:  #271 (line in Coconut source)
        return f"formData: malformed\nError: {self.args[0]}\n"  #271 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #271 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #271 (line in Coconut source)

class FailedToParseJSON(ScottyException):  #274 (line in Coconut source)
    """FailedToParseJSON :: ByteString -> Text -> ScottyException"""  #275 (line in Coconut source)

    def __str__(self) -> str:  #277 (line in Coconut source)
        return (f"jsonData: failed to parse\nBody: {self.args[0].decode('utf-8', 'replace')}\nError: {self.args[1]}\n")  #278 (line in Coconut source)


    def _response(self) -> (_coconut.typing.Tuple[Status, bytes]):  #281 (line in Coconut source)
        return (status422, str(self).encode())  #281 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #281 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #281 (line in Coconut source)

class PathParameterNotFound(ScottyException):  #284 (line in Coconut source)
    """PathParameterNotFound :: Text -> ScottyException"""  #285 (line in Coconut source)

    def __str__(self) -> str:  #287 (line in Coconut source)
        return f"Path parameter {self.args[0]} not found"  #287 (line in Coconut source)


    def _response(self) -> (_coconut.typing.Tuple[Status, bytes]):  #289 (line in Coconut source)
        return (status500, str(self).encode())  #289 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #289 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #289 (line in Coconut source)

class QueryParameterNotFound(ScottyException):  #292 (line in Coconut source)
    """QueryParameterNotFound :: Text -> ScottyException"""  #293 (line in Coconut source)

    def __str__(self) -> str:  #295 (line in Coconut source)
        return f"Query parameter {self.args[0]} not found"  #295 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #295 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #295 (line in Coconut source)

class FormFieldNotFound(ScottyException):  #298 (line in Coconut source)
    """FormFieldNotFound :: Text -> ScottyException"""  #299 (line in Coconut source)

    def __str__(self) -> str:  #301 (line in Coconut source)
        return f"Form field {self.args[0]} not found"  #301 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #301 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #301 (line in Coconut source)

class FailedToParseParameter(ScottyException):  #304 (line in Coconut source)
    """FailedToParseParameter :: Text -> Text -> Text -> ScottyException"""  #305 (line in Coconut source)

    def __str__(self) -> str:  #307 (line in Coconut source)
        return (f"Failed to parse parameter {self.args[0]} {self.args[1]} : {self.args[2]}")  #308 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #307 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #307 (line in Coconut source)

class WaiRequestParseException(ScottyException):  #312 (line in Coconut source)
    """WaiRequestParseException :: RequestParseException -> ScottyException"""  #313 (line in Coconut source)

    def __str__(self) -> str:  #315 (line in Coconut source)
        return f"wai-extra Exception: {self.args[0]}"  #315 (line in Coconut source)


    def _response(self) -> (_coconut.typing.Tuple[Status, bytes]):  #317 (line in Coconut source)
        return (status413, str(self).encode())  #317 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #317 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #317 (line in Coconut source)

@_coconut_tco  #320 (line in Coconut source)
def throw(exc: BaseException) -> ActionM[T.Any]:  #320 (line in Coconut source)
    """
    throw :: Exception e => e -> ActionM a
    """  #323 (line in Coconut source)
    return _coconut_tail_call_of(liftIO)(throwIO(exc))  #324 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(throw)  #320 (line in Coconut source)


@_coconut_tco  #327 (line in Coconut source)
def raiseStatus(code: Status, message: str) -> ActionM[T.Any]:  #327 (line in Coconut source)
    """
    raiseStatus :: Status -> Text -> ActionM a
    """  #330 (line in Coconut source)
    return _coconut_tail_call_of(throw)(StatusError(code, message))  #331 (line in Coconut source)


#: raise :: Text -> ActionM a
#: -- raiseStatus(status500)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(raiseStatus)  #327 (line in Coconut source)


raise_: _coconut.typing.Callable[[str], ActionM[T.Any]] = _coconut_partial(raiseStatus, status500)  #336 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #336 (line in Coconut source)

#: next :: ActionM ()
#: -- gives up on this route, and goes on to the next one that matches
next_: ActionM[T.Any] = liftIO(IO(lambda: _raise(_Next())))  #340 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #340 (line in Coconut source)

#: finish :: ActionM a
#: -- stops here, with the response as it is
finish: ActionM[T.Any] = liftIO(IO(lambda: _raise(_Finish())))  #344 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #344 (line in Coconut source)


def _raise(exc: Exception) -> T.Any:  #347 (line in Coconut source)
    raise exc  #348 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_raise)  #347 (line in Coconut source)


@_coconut_tco  #351 (line in Coconut source)
def redirect(url: str) -> ActionM[T.Any]:  #351 (line in Coconut source)
    """
    redirect :: Text -> ActionM a
    -- redirect302
    """  #355 (line in Coconut source)
    return _coconut_tail_call_of(redirect302)(url)  #356 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(redirect)  #351 (line in Coconut source)


def _redirecting(status: Status) -> _coconut.typing.Callable[[str], ActionM[T.Any]]:  #359 (line in Coconut source)
    return lambda url: throw(  #359 (line in Coconut source)
        _Redirect(status, url))  #360 (line in Coconut source)


#: redirect300, redirect301, redirect302, redirect303, redirect304, redirect307, redirect308 :: Text -> ActionM a
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_redirecting)  #359 (line in Coconut source)


redirect300 = _redirecting(status300)  #365 (line in Coconut source)
redirect301 = _redirecting(status301)  #366 (line in Coconut source)
redirect302 = _redirecting(status302)  #367 (line in Coconut source)
redirect303 = _redirecting(status303)  #368 (line in Coconut source)
redirect304 = _redirecting(status304)  #369 (line in Coconut source)
redirect307 = _redirecting(status307)  #370 (line in Coconut source)
redirect308 = _redirecting(status308)  #371 (line in Coconut source)


#: rescue :: Exception e => ActionM a -> (e -> ActionM a) -> ActionM a
rescue = catch  #375 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #378 (line in Coconut source)

@_coconut_tco  #381 (line in Coconut source)
def liftAndCatchIO(action: IO[_coconut_typevar_A_1]) -> ActionM[_coconut_typevar_A_1]:  #378 (line in Coconut source)
    """
    liftAndCatchIO :: IO a -> ActionM a
    """  #381 (line in Coconut source)
    return _coconut_tail_call_of(liftIO)(action)  #382 (line in Coconut source)


# The request:

#: request :: ActionM Request
if not TYPE_CHECKING: _coconut_lazy_annotate_def(liftAndCatchIO)  #378 (line in Coconut source)


request: ActionM[Request] = asks(((lambda _coconut_obj: _coconut_obj.envReq) if TYPE_CHECKING else _coconut.operator.attrgetter("envReq")))  #388 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #388 (line in Coconut source)


@_coconut_tco  #391 (line in Coconut source)
def header(name: str) -> ActionM[Maybe[str]]:  #391 (line in Coconut source)
    """
    header :: Text -> ActionM (Maybe Text)
    """  #394 (line in Coconut source)
    return _coconut_tail_call_of(asks)(lambda env: fmap(_decode, lookup(_header_name(name), env.envReq.requestHeaders)))  #395 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(header)  #391 (line in Coconut source)


@_coconut_tco  #398 (line in Coconut source)
def _decode(s: bytes) -> str:  #398 (line in Coconut source)
    return _coconut_tail_call_of(s.decode)("utf-8", "replace")  #398 (line in Coconut source)


#: headers :: ActionM [(Text, Text)]
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_decode)  #398 (line in Coconut source)


headers: ActionM[_coconut.typing.Sequence[(_coconut.typing.Tuple[str, str])]] = asks(lambda env: [  #402 (line in Coconut source)
    (_decode(name.original), _decode(value)) for name, value in env.envReq.requestHeaders])  #403 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #402 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #407 (line in Coconut source)

@_coconut_tco  #408 (line in Coconut source)
def _with_body(func: _coconut.typing.Callable[[_Body], _coconut_typevar_A_2]) -> ActionM[_coconut_typevar_A_2]:  #407 (line in Coconut source)
    def _coconut_lambda_0(env: ActionEnv):  #408 (line in Coconut source)
        return env.envBody  #408 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_0, None, lambda: {"ActionEnv": lambda: ActionEnv})  #408 (line in Coconut source)



    return _coconut_tail_call_of((bind))(asks(_coconut_lambda_0),  #408 (line in Coconut source)
        (lambda found: liftIO(IO(lambda: func(found)))))  #409 (line in Coconut source)


#: body :: ActionM ByteString
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_body)  #407 (line in Coconut source)


body: ActionM[bytes] = _with_body(((lambda _coconut_obj: _coconut_obj.read()) if TYPE_CHECKING else _coconut.operator.methodcaller("read")))  #414 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #414 (line in Coconut source)

#: bodyReader :: ActionM (IO ByteString)
#: -- the body a piece at a time, with b"" at the end
bodyReader: ActionM[IO[bytes]] = asks(lambda env: IO(env.envBody.chunk))  #418 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #418 (line in Coconut source)


@_coconut_tco  #421 (line in Coconut source)
def jsonData(tp: T.Any=_Aeson.Value) -> ActionM[T.Any]:  #421 (line in Coconut source)
    """
    jsonData :: FromJSON a => ActionM a
    -- the body, as JSON for a type
    """  #425 (line in Coconut source)
    return _coconut_tail_call_of((bind))(body, (lambda contents: liftIO(IO(lambda: _parse_json(tp, contents)))))  #426 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(jsonData)  #421 (line in Coconut source)


def _parse_json(tp: T.Any, contents: bytes) -> T.Any:  #429 (line in Coconut source)
    if not contents:  #430 (line in Coconut source)
        raise MalformedJSON(contents, "no data")  #431 (line in Coconut source)
    value = either(  #432 (line in Coconut source)
        lambda reason: _raise(MalformedJSON(contents, reason)),  #433 (line in Coconut source)
        ident,  #434 (line in Coconut source)
        eitherDecode(_Aeson.Value, contents))  #435 (line in Coconut source)
    _coconut_case_match_to_0 = fromJSON(tp, value)  #437 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #438 (line in Coconut source)
    if TYPE_CHECKING:  #438 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #438 (line in Coconut source)
        _coconut_match_set_name_x = _coconut_sentinel  #438 (line in Coconut source)
        x = _coconut_sentinel  #438 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Success if TYPE_CHECKING or _coconut_type(Success) is _coconut_type else _coconut_checkable(Success)):  #438 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, Success, 'Success', 1)  # type: _coconut_matched_fields  #438 (line in Coconut source)
        if _coconut_match_temp_0 is not None:  #438 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_match_temp_0[0]  #438 (line in Coconut source)
            _coconut_case_match_check_0 = True  #438 (line in Coconut source)
    if _coconut_case_match_check_0:  #438 (line in Coconut source)
        x = _coconut_match_set_name_x  #438 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #438 (line in Coconut source)
        return x  #439 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #440 (line in Coconut source)
        if TYPE_CHECKING:  #440 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #440 (line in Coconut source)
            _coconut_match_set_name_reason = _coconut_sentinel  #440 (line in Coconut source)
            reason = _coconut_sentinel  #440 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Error if TYPE_CHECKING or _coconut_type(Error) is _coconut_type else _coconut_checkable(Error)):  #440 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_match_fields(_coconut_case_match_to_0, Error, 'Error', 1)  # type: _coconut_matched_fields  #440 (line in Coconut source)
            if _coconut_match_temp_1 is not None:  #440 (line in Coconut source)
                _coconut_match_set_name_reason = _coconut_match_temp_1[0]  #440 (line in Coconut source)
                _coconut_case_match_check_0 = True  #440 (line in Coconut source)
        if _coconut_case_match_check_0:  #440 (line in Coconut source)
            reason = _coconut_match_set_name_reason  #440 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #440 (line in Coconut source)
            raise FailedToParseJSON(contents, reason)  #441 (line in Coconut source)


    # Parameters:


    if _coconut_case_match_check_0 is False:  #437 (line in Coconut source)
        if TYPE_CHECKING:  #437 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #437 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Success, 1)[0] or Success) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Error, 1)[0] or Error):  #437 (line in Coconut source)
                _coconut.match_already_handled()  #437 (line in Coconut source)
            else:  #437 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_0)  #437 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #437 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parse_json)  #429 (line in Coconut source)


if TYPE_CHECKING:  #447 (line in Coconut source)
    @_coconut_tco  #447 (line in Coconut source)
    def parseParam(tp: T.Any, s: str) -> Either[str, T.Any]:  #447 (line in Coconut source)
        """
    parseParam :: Parsable a => Text -> Either Text a
    -- given the type. It's defined for your own types by a static method,
    --  __parseParam__, or else is what read does.
    """  #447 (line in Coconut source)

        _coconut_case_tp_0 = tp  #454 (line in Coconut source)
        if unalias(_coconut_case_tp_0) is not _coconut_case_tp_0:  #454 (line in Coconut source)
            return parseParam(unalias(_coconut_case_tp_0), s)  #454 (line in Coconut source)
        _coconut_case_item_0 = tp  #455 (line in Coconut source)
        if _coconut.bool():  #455 (line in Coconut source)
            _coconut_case_tp_1 = _coconut_sentinel  #455 (line in Coconut source)
            return method(_coconut_case_tp_1, "__parseParam__")(s)  #455 (line in Coconut source)
        _coconut_case_item_1 = tp  #456 (line in Coconut source)
        if _coconut.bool():  #456 (line in Coconut source)
            return Right(s)  #456 (line in Coconut source)
        _coconut_case_item_2 = tp  #457 (line in Coconut source)
        if _coconut.bool():  #457 (line in Coconut source)
            return Right(s.encode())  #457 (line in Coconut source)
        _coconut_case_item_3 = tp  #458 (line in Coconut source)
        if _coconut.bool():  #458 (line in Coconut source)
            return _parse_bool(s.lower())  #458 (line in Coconut source)
        _coconut_case_item_4 = tp  #459 (line in Coconut source)
        if _coconut.bool():  #459 (line in Coconut source)
            return Right(int(s)) if _INTEGER.fullmatch(s) else _no_parse  #459 (line in Coconut source)
        _coconut_case_item_5 = tp  #460 (line in Coconut source)
        if _coconut.bool():  #460 (line in Coconut source)
            return Right(float(s)) if _NUMBER.fullmatch(s) else _no_parse  #460 (line in Coconut source)
        _coconut_case_tp_2 = _coconut_sentinel  #461 (line in Coconut source)
        if T.get_origin(_coconut_case_tp_2) in _LISTS:  #461 (line in Coconut source)
            return parseParamList(T.get_args(_coconut_case_tp_2)[0], s)  #461 (line in Coconut source)
        _coconut_case_tp_3 = _coconut_sentinel  #462 (line in Coconut source)
        return readEither(s, _coconut_case_tp_3)  #462 (line in Coconut source)


else:  #447 (line in Coconut source)
    @_coconut_tco  #447 (line in Coconut source)
    @_coconut_match_params('0 tp, s', {"tp": 'T.Any', "s": 'str', "return": 'Either[str, T.Any]'})  #447 (line in Coconut source)
    def parseParam(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #447 (line in Coconut source)
        """
    parseParam :: Parsable a => Text -> Either Text a
    -- given the type. It's defined for your own types by a static method,
    --  __parseParam__, or else is what read does.
    """  #447 (line in Coconut source)
        def _coconut_mock_0(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #447 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #447 (line in Coconut source)
        while True:  #447 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  #447 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #447 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #447 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #447 (line in Coconut source)
            if not _coconut_match_check_0:  #454 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #454 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("tp" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("s" in _coconut_match_kwargs)):  #454 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tp")  #454 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("s")  #454 (line in Coconut source)
                    _coconut_match_set_name_tp = _coconut_match_temp_2  #454 (line in Coconut source)
                    _coconut_match_set_name_s = _coconut_match_temp_3  #454 (line in Coconut source)
                    if not _coconut_match_kwargs:  #454 (line in Coconut source)
                        _coconut_match_check_0 = True  #454 (line in Coconut source)
                if _coconut_match_check_0:  #454 (line in Coconut source)
                    tp = _coconut_match_set_name_tp  #454 (line in Coconut source)
                    s = _coconut_match_set_name_s  #454 (line in Coconut source)
                    if unalias(tp) is not tp:  #454 (line in Coconut source)

                        try:  #454 (line in Coconut source)
                            _coconut_tre_check_0 = parseParam is _coconut_recursive_func_0  #454 (line in Coconut source)
                        except _coconut.NameError:  #454 (line in Coconut source)
                            _coconut_tre_check_0 = False  #454 (line in Coconut source)
                        if not TYPE_CHECKING and _coconut_tre_check_0:  #454 (line in Coconut source)
                            (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(unalias(tp), s)  #454 (line in Coconut source)
                            continue  #454 (line in Coconut source)
                        else:  #454 (line in Coconut source)
                            return _coconut_tail_call_of(parseParam)(unalias(tp), s)  #454 (line in Coconut source)

                    else:  #454 (line in Coconut source)
                        _coconut_match_check_0 = False  #454 (line in Coconut source)

            if not _coconut_match_check_0:  #455 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #455 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("tp" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("s" in _coconut_match_kwargs)):  #455 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tp")  #455 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("s")  #455 (line in Coconut source)
                    if (defines)(_coconut_match_temp_4, "__parseParam__"):  #455 (line in Coconut source)
                        _coconut_match_set_name_tp = _coconut_match_temp_4  #455 (line in Coconut source)
                        _coconut_match_set_name_s = _coconut_match_temp_5  #455 (line in Coconut source)
                        if not _coconut_match_kwargs:  #455 (line in Coconut source)
                            _coconut_match_check_0 = True  #455 (line in Coconut source)
                if _coconut_match_check_0:  #455 (line in Coconut source)
                    tp = _coconut_match_set_name_tp  #455 (line in Coconut source)
                    s = _coconut_match_set_name_s  #455 (line in Coconut source)

                    return _coconut_tail_call_of(method(tp, "__parseParam__"))(s)  #455 (line in Coconut source)

            if not _coconut_match_check_0:  #456 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #456 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("s" in _coconut_match_kwargs)):  #456 (line in Coconut source)
                    if _coconut_match_args[0] == str:  #456 (line in Coconut source)
                        _coconut_match_temp_6 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("s")  #456 (line in Coconut source)
                        _coconut_match_set_name_s = _coconut_match_temp_6  #456 (line in Coconut source)
                        if not _coconut_match_kwargs:  #456 (line in Coconut source)
                            _coconut_match_check_0 = True  #456 (line in Coconut source)
                if _coconut_match_check_0:  #456 (line in Coconut source)
                    s = _coconut_match_set_name_s  #456 (line in Coconut source)

                    return _coconut_tail_call_of(Right)(s)  #456 (line in Coconut source)

            if not _coconut_match_check_0:  #457 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #457 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("s" in _coconut_match_kwargs)):  #457 (line in Coconut source)
                    if _coconut_match_args[0] == bytes:  #457 (line in Coconut source)
                        _coconut_match_temp_7 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("s")  #457 (line in Coconut source)
                        _coconut_match_set_name_s = _coconut_match_temp_7  #457 (line in Coconut source)
                        if not _coconut_match_kwargs:  #457 (line in Coconut source)
                            _coconut_match_check_0 = True  #457 (line in Coconut source)
                if _coconut_match_check_0:  #457 (line in Coconut source)
                    s = _coconut_match_set_name_s  #457 (line in Coconut source)

                    return _coconut_tail_call_of(Right)(s.encode())  #457 (line in Coconut source)

            if not _coconut_match_check_0:  #458 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #458 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("s" in _coconut_match_kwargs)):  #458 (line in Coconut source)
                    if _coconut_match_args[0] == bool:  #458 (line in Coconut source)
                        _coconut_match_temp_8 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("s")  #458 (line in Coconut source)
                        _coconut_match_set_name_s = _coconut_match_temp_8  #458 (line in Coconut source)
                        if not _coconut_match_kwargs:  #458 (line in Coconut source)
                            _coconut_match_check_0 = True  #458 (line in Coconut source)
                if _coconut_match_check_0:  #458 (line in Coconut source)
                    s = _coconut_match_set_name_s  #458 (line in Coconut source)

                    return _coconut_tail_call_of(_parse_bool)(s.lower())  #458 (line in Coconut source)

            if not _coconut_match_check_0:  #459 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #459 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("s" in _coconut_match_kwargs)):  #459 (line in Coconut source)
                    if _coconut_match_args[0] == int:  #459 (line in Coconut source)
                        _coconut_match_temp_9 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("s")  #459 (line in Coconut source)
                        _coconut_match_set_name_s = _coconut_match_temp_9  #459 (line in Coconut source)
                        if not _coconut_match_kwargs:  #459 (line in Coconut source)
                            _coconut_match_check_0 = True  #459 (line in Coconut source)
                if _coconut_match_check_0:  #459 (line in Coconut source)
                    s = _coconut_match_set_name_s  #459 (line in Coconut source)

                    if _INTEGER.fullmatch(s):  #459 (line in Coconut source)
                        return _coconut_tail_call_of(Right)(int(s))  #459 (line in Coconut source)
                    return _no_parse  #459 (line in Coconut source)

            if not _coconut_match_check_0:  #460 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #460 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("s" in _coconut_match_kwargs)):  #460 (line in Coconut source)
                    if _coconut_match_args[0] == float:  #460 (line in Coconut source)
                        _coconut_match_temp_10 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("s")  #460 (line in Coconut source)
                        _coconut_match_set_name_s = _coconut_match_temp_10  #460 (line in Coconut source)
                        if not _coconut_match_kwargs:  #460 (line in Coconut source)
                            _coconut_match_check_0 = True  #460 (line in Coconut source)
                if _coconut_match_check_0:  #460 (line in Coconut source)
                    s = _coconut_match_set_name_s  #460 (line in Coconut source)

                    if _NUMBER.fullmatch(s):  #460 (line in Coconut source)
                        return _coconut_tail_call_of(Right)(float(s))  #460 (line in Coconut source)
                    return _no_parse  #460 (line in Coconut source)

            if not _coconut_match_check_0:  #461 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #461 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("tp" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("s" in _coconut_match_kwargs)):  #461 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tp")  #461 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("s")  #461 (line in Coconut source)
                    _coconut_match_set_name_tp = _coconut_match_temp_11  #461 (line in Coconut source)
                    _coconut_match_set_name_s = _coconut_match_temp_12  #461 (line in Coconut source)
                    if not _coconut_match_kwargs:  #461 (line in Coconut source)
                        _coconut_match_check_0 = True  #461 (line in Coconut source)
                if _coconut_match_check_0:  #461 (line in Coconut source)
                    tp = _coconut_match_set_name_tp  #461 (line in Coconut source)
                    s = _coconut_match_set_name_s  #461 (line in Coconut source)
                    if T.get_origin(tp) in _LISTS:  #461 (line in Coconut source)

                        return _coconut_tail_call_of(parseParamList)(T.get_args(tp)[0], s)  #461 (line in Coconut source)
                    else:  #461 (line in Coconut source)
                        _coconut_match_check_0 = False  #461 (line in Coconut source)

            if not _coconut_match_check_0:  #462 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #462 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("tp" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("s" in _coconut_match_kwargs)):  #462 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tp")  #462 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("s")  #462 (line in Coconut source)
                    _coconut_match_set_name_tp = _coconut_match_temp_13  #462 (line in Coconut source)
                    _coconut_match_set_name_s = _coconut_match_temp_14  #462 (line in Coconut source)
                    if not _coconut_match_kwargs:  #462 (line in Coconut source)
                        _coconut_match_check_0 = True  #462 (line in Coconut source)
                if _coconut_match_check_0:  #462 (line in Coconut source)
                    tp = _coconut_match_set_name_tp  #462 (line in Coconut source)
                    s = _coconut_match_set_name_s  #462 (line in Coconut source)

                    return _coconut_tail_call_of(readEither)(s, tp)  #462 (line in Coconut source)



            if _coconut_match_check_0 is False:  #447 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def parseParam', _coconut_match_args, _coconut_match_kwargs)  #447 (line in Coconut source)
            return None  #447 (line in Coconut source)

    _coconut_recursive_func_0 = parseParam  #447 (line in Coconut source)



_no_parse: Either[str, T.Any] = Left("readEither: no parse")  #465 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #465 (line in Coconut source)
_INTEGER = _re.compile("-?[0-9]+", _re.ASCII)  #466 (line in Coconut source)
_NUMBER = _re.compile(r"-?[0-9]+(\.[0-9]+)?([eE][-+]?[0-9]+)?", _re.ASCII)  #467 (line in Coconut source)
_LISTS = (T.get_origin(T.Sequence[int]), list)  #468 (line in Coconut source)


if TYPE_CHECKING:  #471 (line in Coconut source)
    @_coconut_tco  #471 (line in Coconut source)
    def _parse_bool(s: str) -> Either[str, bool]:  #471 (line in Coconut source)

        if s == "true":  #473 (line in Coconut source)
            return Right(True)  #473 (line in Coconut source)
        if s == "false":  #474 (line in Coconut source)
            return Right(False)  #474 (line in Coconut source)
        return Left("parseParam Bool: no parse")  #475 (line in Coconut source)


else:  #471 (line in Coconut source)
    @_coconut_tco  #471 (line in Coconut source)
    @_coconut_match_params('1 s', {"s": 'str', "return": 'Either[str, bool]'})  #471 (line in Coconut source)
    def _parse_bool(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #471 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #471 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #471 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #471 (line in Coconut source)
        if not _coconut_match_check_1:  #473 (line in Coconut source)
            if _coconut_match_args_len == 1:  #473 (line in Coconut source)
                if _coconut_match_args[0] == "true":  #473 (line in Coconut source)
                    if not _coconut_match_kwargs:  #473 (line in Coconut source)
                        _coconut_match_check_1 = True  #473 (line in Coconut source)
            if _coconut_match_check_1:  #473 (line in Coconut source)

                return _coconut_tail_call_of(Right)(True)  #473 (line in Coconut source)

        if not _coconut_match_check_1:  #474 (line in Coconut source)
            if _coconut_match_args_len == 1:  #474 (line in Coconut source)
                if _coconut_match_args[0] == "false":  #474 (line in Coconut source)
                    if not _coconut_match_kwargs:  #474 (line in Coconut source)
                        _coconut_match_check_1 = True  #474 (line in Coconut source)
            if _coconut_match_check_1:  #474 (line in Coconut source)

                return _coconut_tail_call_of(Right)(False)  #474 (line in Coconut source)

        if not _coconut_match_check_1:  #475 (line in Coconut source)
            if _coconut_match_args_len == 1:  #475 (line in Coconut source)
                if not _coconut_match_kwargs:  #475 (line in Coconut source)
                    _coconut_match_check_1 = True  #475 (line in Coconut source)
            if _coconut_match_check_1:  #475 (line in Coconut source)

                return _coconut_tail_call_of(Left)("parseParam Bool: no parse")  #475 (line in Coconut source)



        if _coconut_match_check_1 is False:  #471 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _parse_bool', _coconut_match_args, _coconut_match_kwargs)  #471 (line in Coconut source)




_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #478 (line in Coconut source)

@_coconut_tco  #482 (line in Coconut source)
def parseParamList(tp: TypeForm[_coconut_typevar_A_3], s: str) -> Either[str, T.List[_coconut_typevar_A_3]]:  #478 (line in Coconut source)
    """
    parseParamList :: Parsable a => Text -> Either Text [a]
    -- several of them, between commas
    """  #482 (line in Coconut source)
    found = [parseParam(tp, piece) for piece in s.split(",")]  #483 (line in Coconut source)
    problems = [x for x in found if (isinstance)(x, Left)]  #484 (line in Coconut source)
    if problems:  #487 (line in Coconut source)
        return _coconut_tail_call_of(Left)(problems[0].x)  #486 (line in Coconut source)
    return _coconut_tail_call_of(Right)([x.x for x in found if (isinstance)(x, Right)])  #488 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseParamList)  #478 (line in Coconut source)


if TYPE_CHECKING:  #492 (line in Coconut source)
    @_coconut_tco  #492 (line in Coconut source)
    def _given(tp: T.Any, found: Maybe[str], missing: _coconut.typing.Callable[[], T.Any], invalid: _coconut.typing.Callable[[str, str], T.Any]) -> T.Any:  #492 (line in Coconut source)
        """A parameter's value, or what to do if it isn't there or can't be parsed."""  #492 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #492 (line in Coconut source)
            if _coconut.isinstance(found, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing) or _coconut.isinstance(found, _coconut.unhandled_data_type(Just, 1)[0] or Just):  #492 (line in Coconut source)
                pass  #492 (line in Coconut source)
            else:  #492 (line in Coconut source)
                _coconut.match_must_be_total(found)  #492 (line in Coconut source)
        _coconut_case_fields_0 = _coconut_match_fields(None, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #500 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #501 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #500 (line in Coconut source)
        if _coconut.is_instance(found, _coconut_case_instance_0):  #500 (line in Coconut source)
            return missing()  #500 (line in Coconut source)
        if _coconut.isinstance(found, Just):  #501 (line in Coconut source)
            s = _coconut.data_fields_tuple(_coconut.fields_of(Just)(found))[0]  #501 (line in Coconut source)
            return either(_coconut_partial(invalid, s), ident, parseParam(tp, s))  #501 (line in Coconut source)


        raise _coconut.NotImplementedError  #492 (line in Coconut source)
else:  #492 (line in Coconut source)
    @_coconut_tco  #492 (line in Coconut source)
    @_coconut_match_params('2 tp, found, missing, invalid', {"tp": 'T.Any', "found": 'Maybe[str]', "missing": '_coconut.typing.Callable[[], T.Any]', "invalid": '_coconut.typing.Callable[[str, str], T.Any]', "return": 'T.Any'})  #492 (line in Coconut source)
    def _given(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #492 (line in Coconut source)
        """A parameter's value, or what to do if it isn't there or can't be parsed."""  #492 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #492 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #492 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #492 (line in Coconut source)
        if not _coconut_match_check_2:  #500 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("missing" not in _coconut_match_kwargs):  #500 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[1]  #500 (line in Coconut source)
                _coconut_match_set_name_missing = _coconut_match_args[2]  #500 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_15, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #500 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_match_fields(_coconut_match_temp_15, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #500 (line in Coconut source)
                    if _coconut_match_temp_16 is not None:  #500 (line in Coconut source)
                        if not _coconut_match_kwargs:  #500 (line in Coconut source)
                            _coconut_match_check_2 = True  #500 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_16 is None:  #500 (line in Coconut source)
                        _coconut_match_check_2 = None  #500 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_15, Nothing, 'Nothing', 0, ())  #500 (line in Coconut source)
            if _coconut_match_check_2:  #500 (line in Coconut source)
                missing = _coconut_match_set_name_missing  #500 (line in Coconut source)

                return _coconut_tail_call_of(missing)()  #500 (line in Coconut source)

        if not _coconut_match_check_2:  #501 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ("tp" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("invalid" in _coconut_match_kwargs)):  #501 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_args[0]  #501 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[1]  #501 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("invalid")  #501 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_17, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #501 (line in Coconut source)
                    _coconut_match_temp_19 = _coconut_match_fields(_coconut_match_temp_17, Just, 'Just', 1)  # type: _coconut_matched_fields  #501 (line in Coconut source)
                    _coconut_match_set_name_invalid = _coconut_match_temp_18  #501 (line in Coconut source)
                    if _coconut_match_temp_19 is not None:  #501 (line in Coconut source)
                        _coconut_match_set_name_s = _coconut_match_temp_19[0]  #501 (line in Coconut source)
                        if not _coconut_match_kwargs:  #501 (line in Coconut source)
                            _coconut_match_check_2 = True  #501 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_19 is None:  #501 (line in Coconut source)
                        _coconut_match_check_2 = None  #501 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_17, Just, 'Just', 1, ())  #501 (line in Coconut source)
            if _coconut_match_check_2:  #501 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #501 (line in Coconut source)
                s = _coconut_match_set_name_s  #501 (line in Coconut source)
                invalid = _coconut_match_set_name_invalid  #501 (line in Coconut source)

                return _coconut_tail_call_of(either)(_coconut_partial(invalid, s), ident, parseParam(tp, s))  #501 (line in Coconut source)



        if not _coconut_match_check_2:  #492 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _given', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_2 is None and _coconut_match_left_out_0)  #492 (line in Coconut source)




@_coconut_tco  #504 (line in Coconut source)
def _param(  #504 (line in Coconut source)
    params_of: _coconut.typing.Callable[[ActionEnv], _coconut.typing.Sequence[Param]],  #505 (line in Coconut source)
    missing: _coconut.typing.Callable[[str], Exception],  #506 (line in Coconut source)
    invalid: (_coconut.typing.Callable[[str, str, str], Exception]),  #507 (line in Coconut source)
    name: str,  #508 (line in Coconut source)
    tp: T.Any  #509 (line in Coconut source)
    ) -> ActionM[T.Any]:  #510 (line in Coconut source)
    @_coconut_tco  #511 (line in Coconut source)
    def _coconut_lambda_1(env: ActionEnv):  #511 (line in Coconut source)
        return _coconut_tail_call_of(lookup)(name, params_of(env))  #511 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_1, None, lambda: {"ActionEnv": lambda: ActionEnv})  #511 (line in Coconut source)



    return _coconut_tail_call_of((bind))(asks(_coconut_lambda_1), (lambda found: liftIO(IO(lambda: (  #511 (line in Coconut source)
        _given(  #512 (line in Coconut source)
            tp,  #513 (line in Coconut source)
            found,  #514 (line in Coconut source)
            lambda: _raise(missing(name)),  #515 (line in Coconut source)
            lambda s, reason: _raise(invalid(name, s, reason))))))))  #516 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_param)  #504 (line in Coconut source)


@_coconut_tco  #521 (line in Coconut source)
def _param_maybe(  #521 (line in Coconut source)
    params_of: _coconut.typing.Callable[[ActionEnv], _coconut.typing.Sequence[Param]],  #522 (line in Coconut source)
    name: str,  #523 (line in Coconut source)
    tp: T.Any  #524 (line in Coconut source)
    ) -> ActionM[Maybe[T.Any]]:  #525 (line in Coconut source)
    return _coconut_tail_call_of(asks)(lambda env: _parse_maybe(tp, name, params_of(env)))  #526 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_param_maybe)  #521 (line in Coconut source)


@_coconut_tco  #529 (line in Coconut source)
def _parse_maybe(tp: T.Any, name: str, found: _coconut.typing.Sequence[Param]) -> Maybe[T.Any]:  #529 (line in Coconut source)
    return _coconut_tail_call_of((bind))(lookup(name, found), (lambda s: either(const(nothing), Just, parseParam(tp, s))))  #530 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parse_maybe)  #529 (line in Coconut source)


if not TYPE_CHECKING:  #541 (line in Coconut source)
    def _coconut_match_default_0():  #541 (line in Coconut source)
        return str  #541 (line in Coconut source)
if TYPE_CHECKING:  #533 (line in Coconut source)
    _coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #533 (line in Coconut source)
    @_coconut.typing.overload  #533 (line in Coconut source)
    @_coconut_tco  #533 (line in Coconut source)
    def pathParam(name: str) -> ActionM[str]:  #533 (line in Coconut source)
        """
    pathParam :: Parsable a => Text -> ActionM a
    -- what a :name in the route matched. If it isn't one of its type, this is
    --  next_.
    """  #533 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #533 (line in Coconut source)
    @_coconut.typing.overload  #533 (line in Coconut source)
    @_coconut_tco  #533 (line in Coconut source)
    def pathParam(name: str, tp: TypeForm[_coconut_typevar_A_4]) -> ActionM[_coconut_typevar_A_4]:  #533 (line in Coconut source)
        """
    pathParam :: Parsable a => Text -> ActionM a
    -- what a :name in the route matched. If it isn't one of its type, this is
    --  next_.
    """  #533 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #533 (line in Coconut source)
    @_coconut_tco  #533 (line in Coconut source)
    def pathParam(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #533 (line in Coconut source)
        """
    pathParam :: Parsable a => Text -> ActionM a
    -- what a :name in the route matched. If it isn't one of its type, this is
    --  next_.
    """  #533 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #533 (line in Coconut source)
else:  #533 (line in Coconut source)
    @_coconut_tco  #533 (line in Coconut source)
    @_coconut_match_params('0 name, tp=...')  #533 (line in Coconut source)
    def pathParam(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #533 (line in Coconut source)
        """
    pathParam :: Parsable a => Text -> ActionM a
    -- what a :name in the route matched. If it isn't one of its type, this is
    --  next_.
    """  #533 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #533 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #533 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #533 (line in Coconut source)
        if not _coconut_match_check_3:  #541 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("name" in _coconut_match_kwargs)) and (not (_coconut_match_args_len > 1 and "tp" in _coconut_match_kwargs)):  #541 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("name")  #541 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("tp") if "tp" in _coconut_match_kwargs else _coconut_sentinel  #541 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_match_temp_20  #541 (line in Coconut source)
                if not TYPE_CHECKING and _coconut_match_temp_21 is _coconut_sentinel:  #541 (line in Coconut source)
                    _coconut_match_temp_21 = _coconut_match_default_0()  #541 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_21  #541 (line in Coconut source)
                if not _coconut_match_kwargs:  #541 (line in Coconut source)
                    _coconut_match_check_3 = True  #541 (line in Coconut source)
            if _coconut_match_check_3:  #541 (line in Coconut source)
                name = _coconut_match_set_name_name  #541 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #541 (line in Coconut source)

                return _coconut_tail_call_of(_param)(  #541 (line in Coconut source)
                    ((lambda _coconut_obj: _coconut_obj.envPathParams) if TYPE_CHECKING else _coconut.operator.attrgetter("envPathParams")), PathParameterNotFound, lambda _name, _s, _reason: _Next(), name, tp)  #542 (line in Coconut source)



        if _coconut_match_check_3 is False:  #533 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def pathParam[A]', _coconut_match_args, _coconut_match_kwargs)  #533 (line in Coconut source)




if not TYPE_CHECKING:  #553 (line in Coconut source)
    def _coconut_match_default_1():  #553 (line in Coconut source)
        return str  #553 (line in Coconut source)
if TYPE_CHECKING:  #546 (line in Coconut source)
    _coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #546 (line in Coconut source)
    @_coconut.typing.overload  #546 (line in Coconut source)
    @_coconut_tco  #546 (line in Coconut source)
    def queryParam(name: str) -> ActionM[str]:  #546 (line in Coconut source)
        """
    queryParam :: Parsable a => Text -> ActionM a
    -- what's after the question mark in the URL
    """  #546 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #546 (line in Coconut source)
    @_coconut.typing.overload  #546 (line in Coconut source)
    @_coconut_tco  #546 (line in Coconut source)
    def queryParam(name: str, tp: TypeForm[_coconut_typevar_A_5]) -> ActionM[_coconut_typevar_A_5]:  #546 (line in Coconut source)
        """
    queryParam :: Parsable a => Text -> ActionM a
    -- what's after the question mark in the URL
    """  #546 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #546 (line in Coconut source)
    @_coconut_tco  #546 (line in Coconut source)
    def queryParam(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #546 (line in Coconut source)
        """
    queryParam :: Parsable a => Text -> ActionM a
    -- what's after the question mark in the URL
    """  #546 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #546 (line in Coconut source)
else:  #546 (line in Coconut source)
    @_coconut_tco  #546 (line in Coconut source)
    @_coconut_match_params('0 name, tp=...')  #546 (line in Coconut source)
    def queryParam(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #546 (line in Coconut source)
        """
    queryParam :: Parsable a => Text -> ActionM a
    -- what's after the question mark in the URL
    """  #546 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #546 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #546 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #546 (line in Coconut source)
        if not _coconut_match_check_4:  #553 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("name" in _coconut_match_kwargs)) and (not (_coconut_match_args_len > 1 and "tp" in _coconut_match_kwargs)):  #553 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("name")  #553 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("tp") if "tp" in _coconut_match_kwargs else _coconut_sentinel  #553 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_match_temp_22  #553 (line in Coconut source)
                if not TYPE_CHECKING and _coconut_match_temp_23 is _coconut_sentinel:  #553 (line in Coconut source)
                    _coconut_match_temp_23 = _coconut_match_default_1()  #553 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_23  #553 (line in Coconut source)
                if not _coconut_match_kwargs:  #553 (line in Coconut source)
                    _coconut_match_check_4 = True  #553 (line in Coconut source)
            if _coconut_match_check_4:  #553 (line in Coconut source)
                name = _coconut_match_set_name_name  #553 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #553 (line in Coconut source)

                return _coconut_tail_call_of(_param)(  #553 (line in Coconut source)
                    ((lambda _coconut_obj: _coconut_obj.envQueryParams) if TYPE_CHECKING else _coconut.operator.attrgetter("envQueryParams")), QueryParameterNotFound, FailedToParseParameter, name, tp)  #554 (line in Coconut source)



        if _coconut_match_check_4 is False:  #546 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def queryParam[A]', _coconut_match_args, _coconut_match_kwargs)  #546 (line in Coconut source)




if not TYPE_CHECKING:  #565 (line in Coconut source)
    def _coconut_match_default_2():  #565 (line in Coconut source)
        return str  #565 (line in Coconut source)
if TYPE_CHECKING:  #558 (line in Coconut source)
    _coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #558 (line in Coconut source)
    @_coconut.typing.overload  #558 (line in Coconut source)
    @_coconut_tco  #558 (line in Coconut source)
    def formParam(name: str) -> ActionM[str]:  #558 (line in Coconut source)
        """
    formParam :: Parsable a => Text -> ActionM a
    -- a field of the form in the request's body
    """  #558 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #558 (line in Coconut source)
    @_coconut.typing.overload  #558 (line in Coconut source)
    @_coconut_tco  #558 (line in Coconut source)
    def formParam(name: str, tp: TypeForm[_coconut_typevar_A_6]) -> ActionM[_coconut_typevar_A_6]:  #558 (line in Coconut source)
        """
    formParam :: Parsable a => Text -> ActionM a
    -- a field of the form in the request's body
    """  #558 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #558 (line in Coconut source)
    @_coconut_tco  #558 (line in Coconut source)
    def formParam(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #558 (line in Coconut source)
        """
    formParam :: Parsable a => Text -> ActionM a
    -- a field of the form in the request's body
    """  #558 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #558 (line in Coconut source)
else:  #558 (line in Coconut source)
    @_coconut_tco  #558 (line in Coconut source)
    @_coconut_match_params('0 name, tp=...')  #558 (line in Coconut source)
    def formParam(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #558 (line in Coconut source)
        """
    formParam :: Parsable a => Text -> ActionM a
    -- a field of the form in the request's body
    """  #558 (line in Coconut source)

        _coconut_match_check_5 = False  # type: _coconut.bool  #558 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #558 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #558 (line in Coconut source)
        if not _coconut_match_check_5:  #565 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("name" in _coconut_match_kwargs)) and (not (_coconut_match_args_len > 1 and "tp" in _coconut_match_kwargs)):  #565 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("name")  #565 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("tp") if "tp" in _coconut_match_kwargs else _coconut_sentinel  #565 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_match_temp_24  #565 (line in Coconut source)
                if not TYPE_CHECKING and _coconut_match_temp_25 is _coconut_sentinel:  #565 (line in Coconut source)
                    _coconut_match_temp_25 = _coconut_match_default_2()  #565 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_25  #565 (line in Coconut source)
                if not _coconut_match_kwargs:  #565 (line in Coconut source)
                    _coconut_match_check_5 = True  #565 (line in Coconut source)
            if _coconut_match_check_5:  #565 (line in Coconut source)
                name = _coconut_match_set_name_name  #565 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #565 (line in Coconut source)

                return _coconut_tail_call_of((bind))(formParams,  #565 (line in Coconut source)
                    (lambda found: _param(  #566 (line in Coconut source)
                        const(found), FormFieldNotFound, FailedToParseParameter, name, tp)))  #567 (line in Coconut source)



        if _coconut_match_check_5 is False:  #558 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def formParam[A]', _coconut_match_args, _coconut_match_kwargs)  #558 (line in Coconut source)




if not TYPE_CHECKING:  #579 (line in Coconut source)
    def _coconut_match_default_3():  #579 (line in Coconut source)
        return str  #579 (line in Coconut source)
if TYPE_CHECKING:  #572 (line in Coconut source)
    _coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #572 (line in Coconut source)
    @_coconut.typing.overload  #572 (line in Coconut source)
    @_coconut_tco  #572 (line in Coconut source)
    def pathParamMaybe(name: str) -> ActionM[Maybe[str]]:  #572 (line in Coconut source)
        """
    pathParamMaybe :: Parsable a => Text -> ActionM (Maybe a)
    -- Nothing if it isn't there, or isn't one of its type
    """  #572 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #572 (line in Coconut source)
    @_coconut.typing.overload  #572 (line in Coconut source)
    @_coconut_tco  #572 (line in Coconut source)
    def pathParamMaybe(name: str, tp: TypeForm[_coconut_typevar_A_7]) -> ActionM[Maybe[_coconut_typevar_A_7]]:  #572 (line in Coconut source)
        """
    pathParamMaybe :: Parsable a => Text -> ActionM (Maybe a)
    -- Nothing if it isn't there, or isn't one of its type
    """  #572 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #572 (line in Coconut source)
    @_coconut_tco  #572 (line in Coconut source)
    def pathParamMaybe(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #572 (line in Coconut source)
        """
    pathParamMaybe :: Parsable a => Text -> ActionM (Maybe a)
    -- Nothing if it isn't there, or isn't one of its type
    """  #572 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #572 (line in Coconut source)
else:  #572 (line in Coconut source)
    @_coconut_tco  #572 (line in Coconut source)
    @_coconut_match_params('0 name, tp=...')  #572 (line in Coconut source)
    def pathParamMaybe(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #572 (line in Coconut source)
        """
    pathParamMaybe :: Parsable a => Text -> ActionM (Maybe a)
    -- Nothing if it isn't there, or isn't one of its type
    """  #572 (line in Coconut source)

        _coconut_match_check_6 = False  # type: _coconut.bool  #572 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #572 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #572 (line in Coconut source)
        if not _coconut_match_check_6:  #579 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("name" in _coconut_match_kwargs)) and (not (_coconut_match_args_len > 1 and "tp" in _coconut_match_kwargs)):  #579 (line in Coconut source)
                _coconut_match_temp_26 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("name")  #579 (line in Coconut source)
                _coconut_match_temp_27 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("tp") if "tp" in _coconut_match_kwargs else _coconut_sentinel  #579 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_match_temp_26  #579 (line in Coconut source)
                if not TYPE_CHECKING and _coconut_match_temp_27 is _coconut_sentinel:  #579 (line in Coconut source)
                    _coconut_match_temp_27 = _coconut_match_default_3()  #579 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_27  #579 (line in Coconut source)
                if not _coconut_match_kwargs:  #579 (line in Coconut source)
                    _coconut_match_check_6 = True  #579 (line in Coconut source)
            if _coconut_match_check_6:  #579 (line in Coconut source)
                name = _coconut_match_set_name_name  #579 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #579 (line in Coconut source)

                return _coconut_tail_call_of(_param_maybe)(((lambda _coconut_obj: _coconut_obj.envPathParams) if TYPE_CHECKING else _coconut.operator.attrgetter("envPathParams")), name, tp)  #579 (line in Coconut source)



        if _coconut_match_check_6 is False:  #572 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def pathParamMaybe[A]', _coconut_match_args, _coconut_match_kwargs)  #572 (line in Coconut source)




if not TYPE_CHECKING:  #588 (line in Coconut source)
    def _coconut_match_default_4():  #588 (line in Coconut source)
        return str  #588 (line in Coconut source)
if TYPE_CHECKING:  #582 (line in Coconut source)
    _coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #582 (line in Coconut source)
    @_coconut.typing.overload  #582 (line in Coconut source)
    @_coconut_tco  #582 (line in Coconut source)
    def queryParamMaybe(name: str) -> ActionM[Maybe[str]]:  #582 (line in Coconut source)
        """
    queryParamMaybe :: Parsable a => Text -> ActionM (Maybe a)
    """  #582 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #582 (line in Coconut source)
    @_coconut.typing.overload  #582 (line in Coconut source)
    @_coconut_tco  #582 (line in Coconut source)
    def queryParamMaybe(name: str, tp: TypeForm[_coconut_typevar_A_8]) -> ActionM[Maybe[_coconut_typevar_A_8]]:  #582 (line in Coconut source)
        """
    queryParamMaybe :: Parsable a => Text -> ActionM (Maybe a)
    """  #582 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #582 (line in Coconut source)
    @_coconut_tco  #582 (line in Coconut source)
    def queryParamMaybe(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #582 (line in Coconut source)
        """
    queryParamMaybe :: Parsable a => Text -> ActionM (Maybe a)
    """  #582 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #582 (line in Coconut source)
else:  #582 (line in Coconut source)
    @_coconut_tco  #582 (line in Coconut source)
    @_coconut_match_params('0 name, tp=...')  #582 (line in Coconut source)
    def queryParamMaybe(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #582 (line in Coconut source)
        """
    queryParamMaybe :: Parsable a => Text -> ActionM (Maybe a)
    """  #582 (line in Coconut source)

        _coconut_match_check_7 = False  # type: _coconut.bool  #582 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #582 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #582 (line in Coconut source)
        if not _coconut_match_check_7:  #588 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("name" in _coconut_match_kwargs)) and (not (_coconut_match_args_len > 1 and "tp" in _coconut_match_kwargs)):  #588 (line in Coconut source)
                _coconut_match_temp_28 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("name")  #588 (line in Coconut source)
                _coconut_match_temp_29 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("tp") if "tp" in _coconut_match_kwargs else _coconut_sentinel  #588 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_match_temp_28  #588 (line in Coconut source)
                if not TYPE_CHECKING and _coconut_match_temp_29 is _coconut_sentinel:  #588 (line in Coconut source)
                    _coconut_match_temp_29 = _coconut_match_default_4()  #588 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_29  #588 (line in Coconut source)
                if not _coconut_match_kwargs:  #588 (line in Coconut source)
                    _coconut_match_check_7 = True  #588 (line in Coconut source)
            if _coconut_match_check_7:  #588 (line in Coconut source)
                name = _coconut_match_set_name_name  #588 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #588 (line in Coconut source)

                return _coconut_tail_call_of(_param_maybe)(((lambda _coconut_obj: _coconut_obj.envQueryParams) if TYPE_CHECKING else _coconut.operator.attrgetter("envQueryParams")), name, tp)  #588 (line in Coconut source)



        if _coconut_match_check_7 is False:  #582 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def queryParamMaybe[A]', _coconut_match_args, _coconut_match_kwargs)  #582 (line in Coconut source)




if not TYPE_CHECKING:  #597 (line in Coconut source)
    def _coconut_match_default_5():  #597 (line in Coconut source)
        return str  #597 (line in Coconut source)
if TYPE_CHECKING:  #591 (line in Coconut source)
    _coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #591 (line in Coconut source)
    @_coconut.typing.overload  #591 (line in Coconut source)
    @_coconut_tco  #591 (line in Coconut source)
    def formParamMaybe(name: str) -> ActionM[Maybe[str]]:  #591 (line in Coconut source)
        """
    formParamMaybe :: Parsable a => Text -> ActionM (Maybe a)
    """  #591 (line in Coconut source)

        _coconut_case_tp_4 = _coconut_sentinel  #597 (line in Coconut source)
        return (fmap)(_coconut_partial(_parse_maybe, _coconut_case_tp_4, name), formParams)  #597 (line in Coconut source)


    @_coconut.typing.overload  #591 (line in Coconut source)
    @_coconut_tco  #591 (line in Coconut source)
    def formParamMaybe(name: str, tp: TypeForm[_coconut_typevar_A_9]) -> ActionM[Maybe[_coconut_typevar_A_9]]:  #591 (line in Coconut source)
        """
    formParamMaybe :: Parsable a => Text -> ActionM (Maybe a)
    """  #591 (line in Coconut source)

        _coconut_case_tp_4 = tp  #597 (line in Coconut source)
        return (fmap)(_coconut_partial(_parse_maybe, _coconut_case_tp_4, name), formParams)  #597 (line in Coconut source)


    @_coconut_tco  #591 (line in Coconut source)
    def formParamMaybe(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #591 (line in Coconut source)
        """
    formParamMaybe :: Parsable a => Text -> ActionM (Maybe a)
    """  #591 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #591 (line in Coconut source)
else:  #591 (line in Coconut source)
    @_coconut_tco  #591 (line in Coconut source)
    @_coconut_match_params('0 name, tp=...')  #591 (line in Coconut source)
    def formParamMaybe(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #591 (line in Coconut source)
        """
    formParamMaybe :: Parsable a => Text -> ActionM (Maybe a)
    """  #591 (line in Coconut source)

        _coconut_match_check_8 = False  # type: _coconut.bool  #591 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #591 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #591 (line in Coconut source)
        if not _coconut_match_check_8:  #597 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("name" in _coconut_match_kwargs)) and (not (_coconut_match_args_len > 1 and "tp" in _coconut_match_kwargs)):  #597 (line in Coconut source)
                _coconut_match_temp_30 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("name")  #597 (line in Coconut source)
                _coconut_match_temp_31 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("tp") if "tp" in _coconut_match_kwargs else _coconut_sentinel  #597 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_match_temp_30  #597 (line in Coconut source)
                if not TYPE_CHECKING and _coconut_match_temp_31 is _coconut_sentinel:  #597 (line in Coconut source)
                    _coconut_match_temp_31 = _coconut_match_default_5()  #597 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_31  #597 (line in Coconut source)
                if not _coconut_match_kwargs:  #597 (line in Coconut source)
                    _coconut_match_check_8 = True  #597 (line in Coconut source)
            if _coconut_match_check_8:  #597 (line in Coconut source)
                name = _coconut_match_set_name_name  #597 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #597 (line in Coconut source)

                return _coconut_tail_call_of((fmap))(_coconut_partial(_parse_maybe, tp, name), formParams)  #597 (line in Coconut source)



        if _coconut_match_check_8 is False:  #591 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def formParamMaybe[A]', _coconut_match_args, _coconut_match_kwargs)  #591 (line in Coconut source)




captureParam = pathParam  #600 (line in Coconut source)
captureParamMaybe = pathParamMaybe  #601 (line in Coconut source)

#: pathParams :: ActionM [Param]
pathParams: ActionM[_coconut.typing.Sequence[Param]] = asks(((lambda _coconut_obj: _coconut_obj.envPathParams) if TYPE_CHECKING else _coconut.operator.attrgetter("envPathParams")))  #604 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #604 (line in Coconut source)
captureParams = pathParams  #605 (line in Coconut source)

#: queryParams :: ActionM [Param]
queryParams: ActionM[_coconut.typing.Sequence[Param]] = asks(((lambda _coconut_obj: _coconut_obj.envQueryParams) if TYPE_CHECKING else _coconut.operator.attrgetter("envQueryParams")))  #608 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #608 (line in Coconut source)


def _decode_param(param: (_coconut.typing.Tuple[bytes, bytes])) -> Param:  #611 (line in Coconut source)
    return (_decode(param[0]), _decode(param[1]))  #612 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_decode_param)  #611 (line in Coconut source)


_coconut_typevar_C_0 = _coconut.typing.TypeVar("_coconut_typevar_C_0", infer_variance=True)  #616 (line in Coconut source)

def _decode_file(found: (_coconut.typing.Tuple[bytes, FileInfo[_coconut_typevar_C_0]])) -> (_coconut.typing.Tuple[str, FileInfo[_coconut_typevar_C_0]]):  #616 (line in Coconut source)
    return (_decode(found[0]), found[1])  #617 (line in Coconut source)


#: ActionM's files, by the names of their fields
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_decode_file)  #616 (line in Coconut source)


_coconut_typevar_C_1 = _coconut.typing.TypeVar("_coconut_typevar_C_1", infer_variance=True)  #622 (line in Coconut source)
if TYPE_CHECKING:  #622 (line in Coconut source)
    _Files = _coconut.TypeAliasType("_Files", '_coconut.typing.Sequence[(_coconut.typing.Tuple[str, FileInfo[_coconut_typevar_C_1]])]', type_params=(_coconut_typevar_C_1,))  # type: _coconut.typing.TypeAlias  #622 (line in Coconut source)
else:  #622 (line in Coconut source)
    _Files = _coconut_type_alias('_Files', '_coconut.typing.Sequence[(_coconut.typing.Tuple[str, FileInfo[_coconut_typevar_C_1]])]', _coconut.globals(), None, None, (_coconut_typevar_C_1,))  #622 (line in Coconut source)



def _parse_form(  #625 (line in Coconut source)
    options: ParseRequestBodyOptions,  #626 (line in Coconut source)
    back_end: T.Any,  #627 (line in Coconut source)
    found: _Body) -> (  #628 (line in Coconut source)
    _coconut.typing.Tuple[_coconut.typing.Sequence[Param], _Files[T.Any]]):  #629 (line in Coconut source)
    try:  #630 (line in Coconut source)
        fields, sent = unIO(parseRequestBodyEx(options, back_end, found.again()))  #631 (line in Coconut source)
        return (  #632 (line in Coconut source)
            [_decode_param(field) for field in fields],  #633 (line in Coconut source)
            [_decode_file(one) for one in sent])  #634 (line in Coconut source)
    except RequestParseException as err:  #636 (line in Coconut source)
        raise WaiRequestParseException(err) from err  #637 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parse_form)  #625 (line in Coconut source)


_form: ActionM[(_coconut.typing.Tuple[_coconut.typing.Sequence[Param], _Files[bytes]])] = _with_body(  #640 (line in Coconut source)
    _coconut_partial(_parse_form, defaultParseRequestBodyOptions, lbsBackEnd))  #641 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #640 (line in Coconut source)

#: formParams :: ActionM [Param]
formParams: ActionM[_coconut.typing.Sequence[Param]] = (fmap)(_coconut.operator.itemgetter((0)), _form)  #645 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #645 (line in Coconut source)


_coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", infer_variance=True)  #648 (line in Coconut source)

@_coconut_tco  #653 (line in Coconut source)
def formData(tp: TypeForm[_coconut_typevar_A_10]) -> ActionM[_coconut_typevar_A_10]:  #648 (line in Coconut source)
    """
    formData :: FromForm a => ActionM a
    -- the form that was sent, as a data type, or whatever else
    --  Web.FormUrlEncoded can make of one
    """  #653 (line in Coconut source)
    return _coconut_tail_call_of((bind))(formParams, (lambda params: liftIO(IO(lambda: (  #654 (line in Coconut source)
        either(  #655 (line in Coconut source)
            lambda reason: _raise(MalformedForm(reason)),  #656 (line in Coconut source)
            ident,  #657 (line in Coconut source)
            fromForm(tp, Form.fromList(params))))))))  #658 (line in Coconut source)


#: files :: ActionM [File ByteString]
#: -- what was sent in the form's file fields: [(name, FileInfo), ...]
if not TYPE_CHECKING: _coconut_lazy_annotate_def(formData)  #648 (line in Coconut source)


files: ActionM[_Files[bytes]] = (fmap)(_coconut.operator.itemgetter((1)), _form)  #665 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #665 (line in Coconut source)


@_coconut_tco  #668 (line in Coconut source)
def filesOpts(  #668 (line in Coconut source)
    options: ParseRequestBodyOptions,  #669 (line in Coconut source)
    use: _coconut.typing.Callable[[_coconut.typing.Sequence[Param], _Files[str]], ActionM[T.Any]]  #670 (line in Coconut source)
    ) -> ActionM[T.Any]:  #671 (line in Coconut source)
    """
    filesOpts :: ParseRequestBodyOptions -> ([Param] -> [File FilePath] -> ActionM a) -> ActionM a
    -- with the files saved as temporary ones, which are deleted afterward
    """  #675 (line in Coconut source)
    def _coconut_lambda_builder_0(_coconut_lambda_locals_0, _coconut_lambda_refs_0):  #676 (line in Coconut source)
        if TYPE_CHECKING:  #676 (line in Coconut source)
            state = _coconut.typing.cast(_coconut.typing.Any, None)  #676 (line in Coconut source)
        else:  #676 (line in Coconut source)
            try: state = _coconut_lambda_locals_0['state'] if 'state' in _coconut_lambda_locals_0 else _coconut_lambda_refs_0()[0]()  #676 (line in Coconut source)
            except _coconut.NameError: pass  #676 (line in Coconut source)
        @_coconut_tco  #676 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #676 (line in Coconut source)
        def _coconut_lambda_2(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #676 (line in Coconut source)
            if TYPE_CHECKING:  #676 (line in Coconut source)
                _coconut_match_set_name_fields = _coconut_sentinel  #676 (line in Coconut source)
                _coconut_match_set_name_sent = _coconut_sentinel  #676 (line in Coconut source)
                fields = _coconut_sentinel  #676 (line in Coconut source)
                sent = _coconut_sentinel  #676 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #678 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #676 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #676 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((fields, sent))', _coconut_match_args, _coconut_match_kwargs)  #676 (line in Coconut source)
            _coconut_match_temp_32 = _coconut_match_args[0]  #676 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_32, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_32, _coconut.list) or _coconut.isinstance(_coconut_match_temp_32, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_32, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_32) == 2)):  #676 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((fields, sent))', _coconut_match_args, _coconut_match_kwargs)  #676 (line in Coconut source)
            _coconut_match_set_name_fields = _coconut_match_temp_32[0]  #676 (line in Coconut source)
            _coconut_match_set_name_sent = _coconut_match_temp_32[1]  #676 (line in Coconut source)
            if _coconut_match_kwargs:  #676 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((fields, sent))', _coconut_match_args, _coconut_match_kwargs)  #676 (line in Coconut source)
            fields = _coconut_match_set_name_fields  #676 (line in Coconut source)
            sent = _coconut_match_set_name_sent  #676 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_32, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_32, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_32, _coconut.str_like_types)):  #676 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((fields, sent))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #676 (line in Coconut source)
            return _coconut_tail_call_of(use)(fields, sent)  #678 (line in Coconut source)

        return _coconut_lambda_2  #676 (line in Coconut source)
    return _coconut_tail_call_of(runResourceT)(withInternalState(lambda state:  #676 (line in Coconut source)
        ((bind)(  #678 (line in Coconut source)
        _with_body(_coconut_partial(_parse_form, options, _coconut_partial(tempFileBackEnd, state))), (_coconut_lambda_builder_0(_coconut.locals(), TYPE_CHECKING or (lambda: (lambda: state, ))))))))  #677 (line in Coconut source)


# The response:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(filesOpts)  #668 (line in Coconut source)


@_coconut_tco  #685 (line in Coconut source)
def _modify_response(func: _coconut.typing.Callable[[_ScottyResponse], _ScottyResponse]) -> ActionM[Unit]:  #685 (line in Coconut source)
    def _coconut_lambda_3(env: ActionEnv):  #686 (line in Coconut source)
        return env.envResponse  #686 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_3, None, lambda: {"ActionEnv": lambda: ActionEnv})  #686 (line in Coconut source)



    return _coconut_tail_call_of((bind))(asks(_coconut_lambda_3),  #686 (line in Coconut source)
        (lambda ref: liftIO(modifyIORef(ref, func))))  #687 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_modify_response)  #685 (line in Coconut source)


@_coconut_tco  #691 (line in Coconut source)
def _set_content(content: Content) -> ActionM[Unit]:  #691 (line in Coconut source)
    return _coconut_tail_call_of(_modify_response)(  #691 (line in Coconut source)
        lambda res: res._replace(srContent=content))  #692 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_set_content)  #691 (line in Coconut source)


@_coconut_tco  #696 (line in Coconut source)
def status(code: Status) -> ActionM[Unit]:  #696 (line in Coconut source)
    """
    status :: Status -> ActionM ()
    -- it's status200 until then
    """  #700 (line in Coconut source)
    return _coconut_tail_call_of(_modify_response)(lambda res: res._replace(srStatus=code))  #701 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(status)  #696 (line in Coconut source)


@_coconut_tco  #704 (line in Coconut source)
def _change_headers(func: _coconut.typing.Callable[[ResponseHeaders], ResponseHeaders]) -> ActionM[Unit]:  #704 (line in Coconut source)
    return _coconut_tail_call_of(_modify_response)(lambda res: res._replace(srHeaders=func(res.srHeaders)))  #705 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_change_headers)  #704 (line in Coconut source)


@_coconut_tco  #708 (line in Coconut source)
def addHeader(name: str, value: str) -> ActionM[Unit]:  #708 (line in Coconut source)
    """
    addHeader :: Text -> Text -> ActionM ()
    -- as well as any others with the name
    """  #712 (line in Coconut source)
    return _coconut_tail_call_of(_change_headers)(lambda headers: [(_header_name(name), _to_bytes(value)), *headers])  #713 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(addHeader)  #708 (line in Coconut source)


@_coconut_tco  #716 (line in Coconut source)
def setHeader(name: str, value: str) -> ActionM[Unit]:  #716 (line in Coconut source)
    """
    setHeader :: Text -> Text -> ActionM ()
    -- in place of any others with the name
    """  #720 (line in Coconut source)
    return _coconut_tail_call_of(_change_headers)(lambda headers: [  #721 (line in Coconut source)
        (_header_name(name), _to_bytes(value)),  #722 (line in Coconut source)
        *(header for header in headers if header[0] != _header_name(name))])  #723 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setHeader)  #716 (line in Coconut source)


@_coconut_tco  #727 (line in Coconut source)
def _with_type(content_type: bytes, contents: bytes) -> ActionM[Unit]:  #727 (line in Coconut source)
    """Set the body, and its type unless there's one already."""  #728 (line in Coconut source)
    return _coconut_tail_call_of(_modify_response)(lambda res: res._replace(  #729 (line in Coconut source)
        srContent=ContentBuilder(byteString(contents)),  #730 (line in Coconut source)
        srHeaders=(  #731 (line in Coconut source)
            res.srHeaders if any((name == hContentType for name, _value in res.srHeaders))  #732 (line in Coconut source)
            else [(hContentType, content_type), *res.srHeaders])))  #733 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_type)  #727 (line in Coconut source)


@_coconut_tco  #738 (line in Coconut source)
def text(contents: str) -> ActionM[Unit]:  #738 (line in Coconut source)
    """
    text :: Text -> ActionM ()
    """  #741 (line in Coconut source)
    return _coconut_tail_call_of(_with_type)(b"text/plain; charset=utf-8", contents.encode())  #742 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(text)  #738 (line in Coconut source)


@_coconut_tco  #745 (line in Coconut source)
def html(contents: str) -> ActionM[Unit]:  #745 (line in Coconut source)
    """
    html :: Text -> ActionM ()
    -- for making it, see Lucid: html(renderText(page))
    """  #749 (line in Coconut source)
    return _coconut_tail_call_of(_with_type)(b"text/html; charset=utf-8", contents.encode())  #750 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(html)  #745 (line in Coconut source)


@_coconut_tco  #753 (line in Coconut source)
def json(x: T.Any) -> ActionM[Unit]:  #753 (line in Coconut source)
    """
    json :: ToJSON a => a -> ActionM ()
    """  #756 (line in Coconut source)
    return _coconut_tail_call_of(_with_type)(b"application/json; charset=utf-8", encode(x))  #757 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(json)  #753 (line in Coconut source)


@_coconut_tco  #760 (line in Coconut source)
def file(path: str) -> ActionM[Unit]:  #760 (line in Coconut source)
    """
    file :: FilePath -> ActionM ()
    -- (this doesn't set its type)
    """  #764 (line in Coconut source)
    return _coconut_tail_call_of(_set_content)(ContentFile(path))  #765 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(file)  #760 (line in Coconut source)


@_coconut_tco  #768 (line in Coconut source)
def stream(contents: StreamingBody) -> ActionM[Unit]:  #768 (line in Coconut source)
    """
    stream :: StreamingBody -> ActionM ()
    """  #771 (line in Coconut source)
    return _coconut_tail_call_of(_set_content)(ContentStream(contents))  #772 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(stream)  #768 (line in Coconut source)


@_coconut_tco  #775 (line in Coconut source)
def raw(contents: bytes) -> ActionM[Unit]:  #775 (line in Coconut source)
    """
    raw :: ByteString -> ActionM ()
    """  #778 (line in Coconut source)
    return _coconut_tail_call_of(_set_content)(ContentBuilder(byteString(contents)))  #779 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(raw)  #775 (line in Coconut source)


@_coconut_tco  #782 (line in Coconut source)
def nested(app: Application) -> ActionM[Unit]:  #782 (line in Coconut source)
    """
    nested :: Application -> ActionM ()
    -- whatever another application would answer
    """  #786 (line in Coconut source)
    return _coconut_tail_call_of((bind))(  #787 (line in Coconut source)
        (bind)(  #789 (line in Coconut source)
        request, (lambda req: liftIO((bind)(newIORef(nothing), (lambda ref: ((bind)(  #787 (line in Coconut source)
        app(req, lambda res: fmap(const(ResponseReceived()), modifyIORef(ref, const(res)))),  #788 (line in Coconut source)
        (lambda _: readIORef(ref))))))))),  #789 (line in Coconut source)
        (_coconut_base_compose(ContentResponse, (_set_content, 0, False))))  #790 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(nested)  #782 (line in Coconut source)


def _coconut_lambda_4(env: ActionEnv):  #793 (line in Coconut source)
    return env.envResponse  #793 (line in Coconut source)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_4)  #793 (line in Coconut source)




_get_response: ActionM[_ScottyResponse] = (bind)(asks(_coconut_lambda_4),  #793 (line in Coconut source)
    (lambda ref: liftIO(readIORef(ref))))  #794 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #793 (line in Coconut source)

#: getResponseStatus :: ActionM Status
getResponseStatus: ActionM[Status] = (fmap)(((lambda _coconut_obj: _coconut_obj.srStatus) if TYPE_CHECKING else _coconut.operator.attrgetter("srStatus")), _get_response)  #798 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #798 (line in Coconut source)
#: getResponseHeaders :: ActionM ResponseHeaders
getResponseHeaders: ActionM[ResponseHeaders] = (fmap)(((lambda _coconut_obj: _coconut_obj.srHeaders) if TYPE_CHECKING else _coconut.operator.attrgetter("srHeaders")), _get_response)  #800 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #800 (line in Coconut source)
#: getResponseContent :: ActionM Content
getResponseContent: ActionM[Content] = (fmap)(((lambda _coconut_obj: _coconut_obj.srContent) if TYPE_CHECKING else _coconut.operator.attrgetter("srContent")), _get_response)  #802 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #802 (line in Coconut source)


@_coconut_tco  #805 (line in Coconut source)
def _make_response(res: _ScottyResponse) -> Response:  #805 (line in Coconut source)
    _coconut_case_match_to_1 = res.srContent  #806 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #807 (line in Coconut source)
    if TYPE_CHECKING:  #807 (line in Coconut source)
        _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #807 (line in Coconut source)
        _coconut_match_set_name_builder = _coconut_sentinel  #807 (line in Coconut source)
        builder = _coconut_sentinel  #807 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_1, ContentBuilder):  #807 (line in Coconut source)
        _coconut_match_temp_33 = _coconut_case_match_to_1 if _coconut_type(_coconut_case_match_to_1) is ContentBuilder and _coconut.len(_coconut_case_match_to_1) == 1 else _coconut_match_data_fields(_coconut_case_match_to_1, ContentBuilder, 'ContentBuilder', 1)  #807 (line in Coconut source)
        if _coconut_match_temp_33 is not None:  #807 (line in Coconut source)
            _coconut_match_set_name_builder = _coconut_match_temp_33[0]  #807 (line in Coconut source)
            _coconut_case_match_check_1 = True  #807 (line in Coconut source)
    if _coconut_case_match_check_1:  #807 (line in Coconut source)
        builder = _coconut_match_set_name_builder  #807 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #807 (line in Coconut source)
        return _coconut_tail_call_of(responseBuilder)(  #807 (line in Coconut source)
            res.srStatus, res.srHeaders, builder)  #808 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #810 (line in Coconut source)
        if TYPE_CHECKING:  #810 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #810 (line in Coconut source)
            _coconut_match_set_name_path = _coconut_sentinel  #810 (line in Coconut source)
            path = _coconut_sentinel  #810 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, ContentFile):  #810 (line in Coconut source)
            _coconut_match_temp_34 = _coconut_case_match_to_1 if _coconut_type(_coconut_case_match_to_1) is ContentFile and _coconut.len(_coconut_case_match_to_1) == 1 else _coconut_match_data_fields(_coconut_case_match_to_1, ContentFile, 'ContentFile', 1)  #810 (line in Coconut source)
            if _coconut_match_temp_34 is not None:  #810 (line in Coconut source)
                _coconut_match_set_name_path = _coconut_match_temp_34[0]  #810 (line in Coconut source)
                _coconut_case_match_check_1 = True  #810 (line in Coconut source)
        if _coconut_case_match_check_1:  #810 (line in Coconut source)
            path = _coconut_match_set_name_path  #810 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #810 (line in Coconut source)
            return _coconut_tail_call_of(responseFile)(res.srStatus, res.srHeaders, path)  #810 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #811 (line in Coconut source)
        if TYPE_CHECKING:  #811 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #811 (line in Coconut source)
            _coconut_match_set_name_contents = _coconut_sentinel  #811 (line in Coconut source)
            contents = _coconut_sentinel  #811 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, ContentStream):  #811 (line in Coconut source)
            _coconut_match_temp_35 = _coconut_case_match_to_1 if _coconut_type(_coconut_case_match_to_1) is ContentStream and _coconut.len(_coconut_case_match_to_1) == 1 else _coconut_match_data_fields(_coconut_case_match_to_1, ContentStream, 'ContentStream', 1)  #811 (line in Coconut source)
            if _coconut_match_temp_35 is not None:  #811 (line in Coconut source)
                _coconut_match_set_name_contents = _coconut_match_temp_35[0]  #811 (line in Coconut source)
                _coconut_case_match_check_1 = True  #811 (line in Coconut source)
        if _coconut_case_match_check_1:  #811 (line in Coconut source)
            contents = _coconut_match_set_name_contents  #811 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #811 (line in Coconut source)
            return _coconut_tail_call_of(responseStream)(  #811 (line in Coconut source)
                res.srStatus, res.srHeaders, contents)  #812 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #814 (line in Coconut source)
        if TYPE_CHECKING:  #814 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #814 (line in Coconut source)
            _coconut_match_set_name_other = _coconut_sentinel  #814 (line in Coconut source)
            other = _coconut_sentinel  #814 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, ContentResponse):  #814 (line in Coconut source)
            _coconut_match_temp_36 = _coconut_case_match_to_1 if _coconut_type(_coconut_case_match_to_1) is ContentResponse and _coconut.len(_coconut_case_match_to_1) == 1 else _coconut_match_data_fields(_coconut_case_match_to_1, ContentResponse, 'ContentResponse', 1)  #814 (line in Coconut source)
            if _coconut_match_temp_36 is not None:  #814 (line in Coconut source)
                _coconut_match_set_name_other = _coconut_match_temp_36[0]  #814 (line in Coconut source)
                _coconut_case_match_check_1 = True  #814 (line in Coconut source)
        if _coconut_case_match_check_1:  #814 (line in Coconut source)
            other = _coconut_match_set_name_other  #814 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #814 (line in Coconut source)
            return other  #814 (line in Coconut source)


    # Routes:


    if _coconut_case_match_check_1 is False:  #806 (line in Coconut source)
        if TYPE_CHECKING:  #806 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #806 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, ContentBuilder) or _coconut.isinstance(_coconut_case_match_to_1, ContentFile) or _coconut.isinstance(_coconut_case_match_to_1, ContentStream) or _coconut.isinstance(_coconut_case_match_to_1, ContentResponse):  #806 (line in Coconut source)
                _coconut.match_already_handled()  #806 (line in Coconut source)
            else:  #806 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_1)  #806 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_1)  #806 (line in Coconut source)

    raise _coconut_MatchError('match res.srContent:', _coconut_case_match_to_1)  #806 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_make_response)  #805 (line in Coconut source)


class _coconut_union_RoutePattern(_coconut.union_base):  #820 (line in Coconut source)
    """
    data RoutePattern = Capture Text | Literal Text | Function (Request -> Maybe [Param])
    -- a str is a Capture
    """  #824 (line in Coconut source)
    __slots__ = ()  #820 (line in Coconut source)
    if TYPE_CHECKING:  #820 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Capture], _coconut.typing.Type[Literal], _coconut.typing.Type[Function]], ...]]'  #820 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_RoutePattern]]'  #820 (line in Coconut source)
    else:  #820 (line in Coconut source)
        _coconut_union_variants = ('Capture', 'Literal', 'Function')  #820 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_RoutePattern = _coconut.class_named(_coconut_py_str('RoutePattern'))(_coconut_union_RoutePattern)  #820 (line in Coconut source)
class Capture(_coconut_union_RoutePattern, _coconut.NamedTuple("Capture", [("pattern", 'str')]), _coconut.union_variant):  #825 (line in Coconut source)
    __slots__ = ()  #825 (line in Coconut source)
    _coconut_is_data = True  #825 (line in Coconut source)
    __match_args__ = ('pattern',)  #825 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #825 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #825 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #825 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #825 (line in Coconut source)
    def __eq__(self, other):  #825 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #825 (line in Coconut source)
    def __hash__(self):  #825 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #825 (line in Coconut source)
    if not TYPE_CHECKING:  #825 (line in Coconut source)
        pattern: str  #825 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #825 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #825 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #825 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #825 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #825 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (pattern,) = _coconut.data_field_getters(1)  #825 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #825 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('pattern',))  #825 (line in Coconut source)
class Literal(_coconut_union_RoutePattern, _coconut.NamedTuple("Literal", [("path", 'str')]), _coconut.union_variant):  #826 (line in Coconut source)
    __slots__ = ()  #826 (line in Coconut source)
    _coconut_is_data = True  #826 (line in Coconut source)
    __match_args__ = ('path',)  #826 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #826 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #826 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #826 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #826 (line in Coconut source)
    def __eq__(self, other):  #826 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #826 (line in Coconut source)
    def __hash__(self):  #826 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #826 (line in Coconut source)
    if not TYPE_CHECKING:  #826 (line in Coconut source)
        path: str  #826 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #826 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #826 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #826 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #826 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #826 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (path,) = _coconut.data_field_getters(1)  #826 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #826 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('path',))  #826 (line in Coconut source)
class Function(_coconut_union_RoutePattern, _coconut.NamedTuple("Function", [("func", '_coconut.typing.Callable[[Request], Maybe[_coconut.typing.Sequence[Param]]]')]), _coconut.union_variant):  #827 (line in Coconut source)
    __slots__ = ()  #827 (line in Coconut source)
    _coconut_is_data = True  #827 (line in Coconut source)
    __match_args__ = ('func',)  #827 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #827 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #827 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #827 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #827 (line in Coconut source)
    def __eq__(self, other):  #827 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #827 (line in Coconut source)
    def __hash__(self):  #827 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #827 (line in Coconut source)
    if not TYPE_CHECKING:  #827 (line in Coconut source)
        func: _coconut.typing.Callable[[Request], Maybe[_coconut.typing.Sequence[Param]]]  #827 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #827 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #827 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #827 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #827 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #827 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (func,) = _coconut.data_field_getters(1)  #827 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #827 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('func',))  #827 (line in Coconut source)


#: capture :: String -> RoutePattern
#: -- a path in which anything after a colon can be anything (see pathParam)
if TYPE_CHECKING:  #820 (line in Coconut source)
    RoutePattern: _coconut.typing.TypeAlias = Capture | Literal | Function  #820 (line in Coconut source)
else:  #820 (line in Coconut source)
    _coconut_union_RoutePattern.__union_variants__ = (Capture, Literal, Function)  #820 (line in Coconut source)
    _coconut_union_RoutePattern.__union__ = _coconut_union_RoutePattern  #820 (line in Coconut source)
    RoutePattern = _coconut_union_RoutePattern  #820 (line in Coconut source)

capture: _coconut.typing.Callable[[str], RoutePattern] = Capture  #832 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #832 (line in Coconut source)

#: literal :: String -> RoutePattern
#: -- a path in which a colon's only a colon
literal: _coconut.typing.Callable[[str], RoutePattern] = Literal  #836 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #836 (line in Coconut source)

#: function :: (Request -> Maybe [Param]) -> RoutePattern
#: -- Nothing for a request that isn't for this route, or what pathParam gets
function: _coconut.typing.Callable[[_coconut.typing.Callable[[Request], Maybe[_coconut.typing.Sequence[Param]]]], RoutePattern] = Function  #840 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #840 (line in Coconut source)


def regex(pattern: str) -> RoutePattern:  #843 (line in Coconut source)
    """
    regex :: String -> RoutePattern
    -- pathParam("0") is what it matched, and pathParam("1") and so on are its
    --  groups
    """  #848 (line in Coconut source)
    _coconut_where_compiled_0 = mkRegex(pattern)  #850 (line in Coconut source)


    return Function(lambda req: fmap(_groups, matchRegexAll(_coconut_where_compiled_0, _path(req))))  #849 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(regex)  #843 (line in Coconut source)


def _groups(match_: (_coconut.typing.Tuple[str, str, str, _coconut.typing.Sequence[str]])) -> _coconut.typing.Sequence[Param]:  #853 (line in Coconut source)
    return [(str(i), group) for i, group in enumerate([match_[1], *match_[3]])]  #854 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_groups)  #853 (line in Coconut source)


def _path(req: Request) -> str:  #857 (line in Coconut source)
    return "/" + "/".join(req.pathInfo)  #857 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_path)  #857 (line in Coconut source)


if TYPE_CHECKING:  #860 (line in Coconut source)
    @_coconut_tco  #860 (line in Coconut source)
    def _match_route(pattern: RoutePattern, req: Request) -> Maybe[_coconut.typing.Sequence[Param]]:  #860 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #860 (line in Coconut source)
            if _coconut.isinstance(pattern, Literal) or _coconut.isinstance(pattern, Function) or _coconut.isinstance(pattern, Capture):  #860 (line in Coconut source)
                pass  #860 (line in Coconut source)
            else:  #860 (line in Coconut source)
                _coconut.match_must_be_total(pattern)  #860 (line in Coconut source)
        if _coconut.isinstance(pattern, Literal):  #862 (line in Coconut source)
            path = pattern.path  #862 (line in Coconut source)
            return Just([]) if path == _path(req) else nothing  #862 (line in Coconut source)
        if _coconut.isinstance(pattern, Function):  #863 (line in Coconut source)
            func = pattern.func  #863 (line in Coconut source)
            return func(req)  #863 (line in Coconut source)
        if _coconut.isinstance(pattern, Capture):  #864 (line in Coconut source)
            _coconut_case_pattern_0 = pattern.pattern  #864 (line in Coconut source)
            return _match_segments(  #864 (line in Coconut source)
                _coconut_case_pattern_0.split("/"), _without_repeats(["", *req.pathInfo]))  #865 (line in Coconut source)


        raise _coconut.NotImplementedError  #860 (line in Coconut source)
else:  #860 (line in Coconut source)
    @_coconut_tco  #860 (line in Coconut source)
    @_coconut_match_params('1 pattern, req', {"pattern": 'RoutePattern', "req": 'Request', "return": 'Maybe[_coconut.typing.Sequence[Param]]'})  #860 (line in Coconut source)
    def _match_route(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #860 (line in Coconut source)

        _coconut_match_check_9 = False  # type: _coconut.bool  #860 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #860 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #860 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #860 (line in Coconut source)
        if not _coconut_match_check_9:  #862 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #862 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("req" in _coconut_match_kwargs)):  #862 (line in Coconut source)
                _coconut_match_temp_37 = _coconut_match_args[0]  #862 (line in Coconut source)
                _coconut_match_temp_38 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("req")  #862 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_37, Literal):  #862 (line in Coconut source)
                    _coconut_match_temp_39 = _coconut_match_temp_37 if _coconut_type(_coconut_match_temp_37) is Literal and _coconut.len(_coconut_match_temp_37) == 1 else _coconut_match_data_fields(_coconut_match_temp_37, Literal, 'Literal', 1)  #862 (line in Coconut source)
                    _coconut_match_set_name_req = _coconut_match_temp_38  #862 (line in Coconut source)
                    if _coconut_match_temp_39 is not None:  #862 (line in Coconut source)
                        _coconut_match_set_name_path = _coconut_match_temp_39[0]  #862 (line in Coconut source)
                        if not _coconut_match_kwargs:  #862 (line in Coconut source)
                            _coconut_match_check_9 = True  #862 (line in Coconut source)
            if _coconut_match_check_9:  #862 (line in Coconut source)
                path = _coconut_match_set_name_path  #862 (line in Coconut source)
                req = _coconut_match_set_name_req  #862 (line in Coconut source)

                if path == _path(req):  #862 (line in Coconut source)
                    return _coconut_tail_call_of(Just)([])  #862 (line in Coconut source)
                return nothing  #862 (line in Coconut source)

        if not _coconut_match_check_9:  #863 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #863 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("req" in _coconut_match_kwargs)):  #863 (line in Coconut source)
                _coconut_match_temp_40 = _coconut_match_args[0]  #863 (line in Coconut source)
                _coconut_match_temp_41 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("req")  #863 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_40, Function):  #863 (line in Coconut source)
                    _coconut_match_temp_42 = _coconut_match_temp_40 if _coconut_type(_coconut_match_temp_40) is Function and _coconut.len(_coconut_match_temp_40) == 1 else _coconut_match_data_fields(_coconut_match_temp_40, Function, 'Function', 1)  #863 (line in Coconut source)
                    _coconut_match_set_name_req = _coconut_match_temp_41  #863 (line in Coconut source)
                    if _coconut_match_temp_42 is not None:  #863 (line in Coconut source)
                        _coconut_match_set_name_func = _coconut_match_temp_42[0]  #863 (line in Coconut source)
                        if not _coconut_match_kwargs:  #863 (line in Coconut source)
                            _coconut_match_check_9 = True  #863 (line in Coconut source)
            if _coconut_match_check_9:  #863 (line in Coconut source)
                func = _coconut_match_set_name_func  #863 (line in Coconut source)
                req = _coconut_match_set_name_req  #863 (line in Coconut source)

                return _coconut_tail_call_of(func)(req)  #863 (line in Coconut source)

        if not _coconut_match_check_9:  #864 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #864 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("req" in _coconut_match_kwargs)):  #864 (line in Coconut source)
                _coconut_match_temp_43 = _coconut_match_args[0]  #864 (line in Coconut source)
                _coconut_match_temp_44 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("req")  #864 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_43, Capture):  #864 (line in Coconut source)
                    _coconut_match_temp_45 = _coconut_match_temp_43 if _coconut_type(_coconut_match_temp_43) is Capture and _coconut.len(_coconut_match_temp_43) == 1 else _coconut_match_data_fields(_coconut_match_temp_43, Capture, 'Capture', 1)  #864 (line in Coconut source)
                    _coconut_match_set_name_req = _coconut_match_temp_44  #864 (line in Coconut source)
                    if _coconut_match_temp_45 is not None:  #864 (line in Coconut source)
                        _coconut_match_set_name_pattern = _coconut_match_temp_45[0]  #864 (line in Coconut source)
                        if not _coconut_match_kwargs:  #864 (line in Coconut source)
                            _coconut_match_check_9 = True  #864 (line in Coconut source)
            if _coconut_match_check_9:  #864 (line in Coconut source)
                pattern = _coconut_match_set_name_pattern  #864 (line in Coconut source)
                req = _coconut_match_set_name_req  #864 (line in Coconut source)

                return _coconut_tail_call_of(_match_segments)(  #864 (line in Coconut source)
                    pattern.split("/"), _without_repeats(["", *req.pathInfo]))  #865 (line in Coconut source)



        if _coconut_match_check_9 is False:  #860 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _match_route', _coconut_match_args, _coconut_match_kwargs)  #860 (line in Coconut source)




def _without_repeats(segments: _coconut.typing.Sequence[str]) -> _coconut.typing.Sequence[str]:  #869 (line in Coconut source)
    """Without the empty segments that are from having several slashes in a row."""  #870 (line in Coconut source)
    return [  #871 (line in Coconut source)
        segment  #872 (line in Coconut source)
        for segment, after in zip(segments, [*segments[1:], None])  #873 (line in Coconut source)
        if segment or after != ""]  #874 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_without_repeats)  #869 (line in Coconut source)


@_coconut_tco  #878 (line in Coconut source)
def _match_segments(pattern: _coconut.typing.Sequence[str], segments: _coconut.typing.Sequence[str]) -> Maybe[_coconut.typing.Sequence[Param]]:  #878 (line in Coconut source)
    pairs = list(zip(pattern, segments))  #879 (line in Coconut source)
    # (either can have a slash at its end)
    left = [*pattern[len(pairs):], *segments[len(pairs):]]  #881 (line in Coconut source)
    if any(left) or not all(  #882 (line in Coconut source)
        (wanted.startswith(":") or wanted == segment for wanted, segment in pairs)):  #883 (line in Coconut source)
        return nothing  #885 (line in Coconut source)
    return _coconut_tail_call_of(Just)([  #886 (line in Coconut source)
            (wanted[1:], segment)  #888 (line in Coconut source)
            for wanted, segment in reversed(pairs)  #889 (line in Coconut source)
            if wanted.startswith(":")])  #890 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_match_segments)  #878 (line in Coconut source)


class _Route(_coconut.NamedTuple("_Route", [("method", '_coconut.typing.Optional[StdMethod]'), ("pattern", 'RoutePattern'), ("action", 'ActionM[T.Any]'), ("limit", 'float'), ("handler", 'Maybe[Handler[T.Any]]')])):  #895 (line in Coconut source)
    __slots__ = ()  #895 (line in Coconut source)
    _coconut_is_data = True  #895 (line in Coconut source)
    __match_args__ = ('method', 'pattern', 'action', 'limit', 'handler')  #895 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #895 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #895 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #895 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #895 (line in Coconut source)
    def __eq__(self, other):  #895 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #895 (line in Coconut source)
    def __hash__(self):  #895 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #895 (line in Coconut source)
    if not TYPE_CHECKING:  #895 (line in Coconut source)
        method: _coconut.typing.Optional[StdMethod]  #895 (line in Coconut source)
        pattern: RoutePattern  #895 (line in Coconut source)
        action: ActionM[T.Any]  #895 (line in Coconut source)
        limit: float  #895 (line in Coconut source)
        handler: Maybe[Handler[T.Any]]  #895 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #895 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #895 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #895 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #895 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #895 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (method, pattern, action, limit, handler,) = _coconut.data_field_getters(5)  #895 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #895 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('method', 'pattern', 'action', 'limit', 'handler'))  #895 (line in Coconut source)


class ScottyState(_coconut.NamedTuple("ScottyState", [("middlewares", '_coconut.typing.Sequence[Middleware]'), ("routes", '_coconut.typing.Sequence[_Route]'), ("handler", 'Maybe[Handler[T.Any]]'), ("limit", 'float')])):  #904 (line in Coconut source)
    """
    data ScottyState
    -- what a ScottyM puts together
    """  #913 (line in Coconut source)


    #: defaultScottyState :: ScottyState
    __slots__ = ()  #904 (line in Coconut source)
    _coconut_is_data = True  #904 (line in Coconut source)
    __match_args__ = ('middlewares', 'routes', 'handler', 'limit')  #904 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #904 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #904 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #904 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #904 (line in Coconut source)
    def __eq__(self, other):  #904 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #904 (line in Coconut source)
    def __hash__(self):  #904 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #904 (line in Coconut source)
    if not TYPE_CHECKING:  #904 (line in Coconut source)
        middlewares: _coconut.typing.Sequence[Middleware]  #904 (line in Coconut source)
        routes: _coconut.typing.Sequence[_Route]  #904 (line in Coconut source)
        handler: Maybe[Handler[T.Any]]  #904 (line in Coconut source)
        limit: float  #904 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #904 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #904 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #904 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #904 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #904 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (middlewares, routes, handler, limit,) = _coconut.data_field_getters(4)  #904 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #904 (line in Coconut source)
    def __new__(cls,  #904 (line in Coconut source)
        middlewares: _coconut.typing.Sequence[Middleware]=[],  #905 (line in Coconut source)
        routes: _coconut.typing.Sequence[_Route]=[],  #906 (line in Coconut source)
        handler: Maybe[Handler[T.Any]]=nothing,  #907 (line in Coconut source)
        limit: float=float("inf")):  #908 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (middlewares, routes, handler, limit))  #904 (line in Coconut source)
    if not TYPE_CHECKING:  #904 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2], 3: __new__.__defaults__[3]}  #904 (line in Coconut source)
        _field_defaults = {"middlewares": __new__.__defaults__[0], "routes": __new__.__defaults__[1], "handler": __new__.__defaults__[2], "limit": __new__.__defaults__[3]}  #904 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('middlewares', 'routes', 'handler', 'limit'))  #904 (line in Coconut source)

defaultScottyState: ScottyState = ScottyState()  #917 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #917 (line in Coconut source)

#: type ScottyM = ScottyT IO
_coconut_typevar_A_11 = _coconut.typing.TypeVar("_coconut_typevar_A_11", infer_variance=True)  #920 (line in Coconut source)
if TYPE_CHECKING:  #920 (line in Coconut source)
    ScottyM = _coconut.TypeAliasType("ScottyM", 'State[ScottyState, _coconut_typevar_A_11]', type_params=(_coconut_typevar_A_11,))  # type: _coconut.typing.TypeAlias  #920 (line in Coconut source)
else:  #920 (line in Coconut source)
    ScottyM = _coconut_type_alias('ScottyM', 'State[ScottyState, _coconut_typevar_A_11]', _coconut.globals(), None, None, (_coconut_typevar_A_11,))  #920 (line in Coconut source)



@_coconut_tco  #923 (line in Coconut source)
def middleware(added: Middleware) -> ScottyM[Unit]:  #923 (line in Coconut source)
    """
    middleware :: Middleware -> ScottyM ()
    -- for all of the routes, wherever this is. The first is the outermost.
    """  #927 (line in Coconut source)
    return _coconut_tail_call_of(modify)(lambda state: state._replace(middlewares=[*state.middlewares, added]))  #928 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(middleware)  #923 (line in Coconut source)


@_coconut_tco  #931 (line in Coconut source)
def defaultHandler(handler: Handler[T.Any]) -> ScottyM[Unit]:  #931 (line in Coconut source)
    """
    defaultHandler :: ErrorHandler IO -> ScottyM ()
    -- what the routes after this do with exceptions of a type:
    --  defaultHandler(Handler(def (e: ValueError) => status(status400)))
    """  #936 (line in Coconut source)
    return _coconut_tail_call_of(modify)(lambda state: state._replace(handler=Just(handler)))  #937 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(defaultHandler)  #931 (line in Coconut source)


@_coconut_tco  #940 (line in Coconut source)
def setMaxRequestBodySize(kilobytes: int) -> ScottyM[Unit]:  #940 (line in Coconut source)
    """
    setMaxRequestBodySize :: Kilobytes -> ScottyM ()
    -- for the routes after this
    """  #944 (line in Coconut source)
    if kilobytes <= 0:  #945 (line in Coconut source)
        raise ValueError("Requires request body size to be greater than 0")  #946 (line in Coconut source)
    return _coconut_tail_call_of(modify)(lambda state: state._replace(limit=kilobytes * 1024))  #947 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setMaxRequestBodySize)  #940 (line in Coconut source)


@_coconut_tco  #950 (line in Coconut source)
def _add_route(  #950 (line in Coconut source)
    method_: _coconut.typing.Optional[StdMethod],  #951 (line in Coconut source)
    pattern: _coconut.typing.Union[RoutePattern, str],  #952 (line in Coconut source)
    action: ActionM[T.Any]  #953 (line in Coconut source)
    ) -> ScottyM[Unit]:  #954 (line in Coconut source)
    return _coconut_tail_call_of(modify)(lambda state: state._replace(routes=[*state.routes, _Route(  #955 (line in Coconut source)
        method_,  #956 (line in Coconut source)
        Capture(pattern) if (_coconut.isinstance)(pattern, str) else pattern,  #957 (line in Coconut source)
        action,  #958 (line in Coconut source)
        state.limit,  #959 (line in Coconut source)
        state.handler)]))  #960 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_add_route)  #950 (line in Coconut source)


@_coconut_tco  #964 (line in Coconut source)
def addroute(  #964 (line in Coconut source)
    method_: StdMethod,  #965 (line in Coconut source)
    pattern: _coconut.typing.Union[RoutePattern, str],  #966 (line in Coconut source)
    action: ActionM[T.Any]  #967 (line in Coconut source)
    ) -> ScottyM[Unit]:  #968 (line in Coconut source)
    """
    addroute :: StdMethod -> RoutePattern -> ActionM () -> ScottyM ()
    """  #971 (line in Coconut source)
    return _coconut_tail_call_of(_add_route)(method_, pattern, action)  #972 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(addroute)  #964 (line in Coconut source)


@_coconut_tco  #975 (line in Coconut source)
def matchAny(pattern: _coconut.typing.Union[RoutePattern, str], action: ActionM[T.Any]) -> ScottyM[Unit]:  #975 (line in Coconut source)
    """
    matchAny :: RoutePattern -> ActionM () -> ScottyM ()
    -- a route for every method
    """  #979 (line in Coconut source)
    return _coconut_tail_call_of(_add_route)(None, pattern, action)  #980 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(matchAny)  #975 (line in Coconut source)


@_coconut_tco  #983 (line in Coconut source)
def notFound(action: ActionM[T.Any]) -> ScottyM[Unit]:  #983 (line in Coconut source)
    """
    notFound :: ActionM () -> ScottyM ()
    -- for whatever no route before this answered, with a status of 404 unless
    --  the action sets another
    """  #988 (line in Coconut source)
    return _coconut_tail_call_of(matchAny)(  #989 (line in Coconut source)
        Function(lambda req: Just([("path", _path(req)),])),  #990 (line in Coconut source)
        (bind)(status(status404), (lambda _: action)))  #991 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(notFound)  #983 (line in Coconut source)


if TYPE_CHECKING:  #995 (line in Coconut source)
    _AddRoute = _coconut.TypeAliasType("_AddRoute", '_coconut.typing.Callable[[_coconut.Union[RoutePattern, str], ActionM[T.Any]], ScottyM[Unit]]')  # type: _coconut.typing.TypeAlias  #995 (line in Coconut source)
else:  #995 (line in Coconut source)
    _AddRoute = _coconut_type_alias('_AddRoute', '_coconut.typing.Callable[[_coconut.Union[RoutePattern, str], ActionM[T.Any]], ScottyM[Unit]]', _coconut.globals())  #995 (line in Coconut source)


#: get :: RoutePattern -> ActionM () -> ScottyM ()
get: _AddRoute = _coconut_partial(addroute, GET())  #998 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #998 (line in Coconut source)
#: post :: RoutePattern -> ActionM () -> ScottyM ()
post: _AddRoute = _coconut_partial(addroute, POST())  #1000 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #1000 (line in Coconut source)
#: put :: RoutePattern -> ActionM () -> ScottyM ()
put: _AddRoute = _coconut_partial(addroute, PUT())  #1002 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #1002 (line in Coconut source)
#: delete :: RoutePattern -> ActionM () -> ScottyM ()
delete: _AddRoute = _coconut_partial(addroute, DELETE())  #1004 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #1004 (line in Coconut source)
#: patch :: RoutePattern -> ActionM () -> ScottyM ()
patch: _AddRoute = _coconut_partial(addroute, PATCH())  #1006 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #1006 (line in Coconut source)
#: options :: RoutePattern -> ActionM () -> ScottyM ()
options: _AddRoute = _coconut_partial(addroute, OPTIONS())  #1008 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #1008 (line in Coconut source)


# Running it:


class Options(_coconut.NamedTuple("Options", [("verbose", 'int'), ("settings", 'Settings')])):  #1014 (line in Coconut source)
    """
    data Options = Options {verbose :: Int, settings :: Settings}
    -- whether to say when it starts, and when a route throws something, and
    --  Warp's settings
    """  #1019 (line in Coconut source)


    #: defaultOptions :: Options
    __slots__ = ()  #1014 (line in Coconut source)
    _coconut_is_data = True  #1014 (line in Coconut source)
    __match_args__ = ('verbose', 'settings')  #1014 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #1014 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #1014 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #1014 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #1014 (line in Coconut source)
    def __eq__(self, other):  #1014 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #1014 (line in Coconut source)
    def __hash__(self):  #1014 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #1014 (line in Coconut source)
    if not TYPE_CHECKING:  #1014 (line in Coconut source)
        verbose: int  #1014 (line in Coconut source)
        settings: Settings  #1014 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #1014 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #1014 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #1014 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #1014 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #1014 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (verbose, settings,) = _coconut.data_field_getters(2)  #1014 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #1014 (line in Coconut source)
    def __new__(cls, verbose: int=1, settings: Settings=defaultSettings):  #1014 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (verbose, settings))  #1014 (line in Coconut source)
    if not TYPE_CHECKING:  #1014 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1]}  #1014 (line in Coconut source)
        _field_defaults = {"verbose": __new__.__defaults__[0], "settings": __new__.__defaults__[1]}  #1014 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('verbose', 'settings'))  #1014 (line in Coconut source)

defaultOptions: Options = Options()  #1023 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #1023 (line in Coconut source)

if TYPE_CHECKING:  #1025 (line in Coconut source)
    _RunAction = _coconut.TypeAliasType("_RunAction", '_coconut.typing.Callable[[ActionM[T.Any]], T.Any]')  # type: _coconut.typing.TypeAlias  #1025 (line in Coconut source)
else:  #1025 (line in Coconut source)
    _RunAction = _coconut_type_alias('_RunAction', '_coconut.typing.Callable[[ActionM[T.Any]], T.Any]', _coconut.globals())  #1025 (line in Coconut source)



@_coconut_tco  #1028 (line in Coconut source)
def _is_answered(  #1028 (line in Coconut source)
    handler: Maybe[Handler[T.Any]],  #1029 (line in Coconut source)
    verbose: int,  #1030 (line in Coconut source)
    run: _RunAction,  #1031 (line in Coconut source)
    action: ActionM[T.Any]  #1032 (line in Coconut source)
    ) -> bool:  #1033 (line in Coconut source)
    """Run an action, returning whether there's a response, rather than the next route having to be tried."""  #1034 (line in Coconut source)
    try:  #1035 (line in Coconut source)
        run(action)  #1036 (line in Coconut source)
        return True  #1037 (line in Coconut source)
    except SomeAsyncException:  #1038 (line in Coconut source)
        raise  #1039 (line in Coconut source)
    except Exception as exc:  #1040 (line in Coconut source)
        return _coconut_tail_call_of(_recover)(handler, verbose, run, exc)  #1041 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_answered)  #1028 (line in Coconut source)


if TYPE_CHECKING:  #1044 (line in Coconut source)
    @_coconut_tco  #1044 (line in Coconut source)
    def _recover(handler: Maybe[Handler[T.Any]], verbose: int, run: _RunAction, exc: Exception) -> bool:  #1044 (line in Coconut source)
        """The response for an exception."""  #1044 (line in Coconut source)

        _coconut_case_fields_2 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #1057 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(_Next, _coconut.typing.cast(_Next, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #1052 (line in Coconut source)
        if _coconut.is_instance(exc, _coconut_case_instance_1):  #1052 (line in Coconut source)
            _coconut_case_exc_0 = exc  #1052 (line in Coconut source)
            return False  #1052 (line in Coconut source)
        _coconut_case_instance_2 = _coconut.instance_of(_Finish, _coconut.typing.cast(_Finish, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #1053 (line in Coconut source)
        if _coconut.is_instance(exc, _coconut_case_instance_2):  #1053 (line in Coconut source)
            _coconut_case_exc_1 = exc  #1053 (line in Coconut source)
            return True  #1053 (line in Coconut source)
        _coconut_case_instance_3 = _coconut.instance_of(_Redirect, _coconut.typing.cast(_Redirect, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #1054 (line in Coconut source)
        if _coconut.is_instance(exc, _coconut_case_instance_3):  #1054 (line in Coconut source)
            _coconut_case_exc_2 = exc  #1054 (line in Coconut source)
            run((bind)(status(_coconut_case_exc_2.args[0]), (lambda _: setHeader("Location", _coconut_case_exc_2.args[1]))))  #1055 (line in Coconut source)
            return True  #1056 (line in Coconut source)
        _coconut_case_item_6 = handler  #1057 (line in Coconut source)
        if _coconut.bool():  #1058 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_6, Just)  #1058 (line in Coconut source)
            _coconut_case_handler_0 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(_coconut_case_item_6))[0]  #1058 (line in Coconut source)
            if (isinstance)(exc, _handled_type(_coconut_case_handler_0.handler)):  #1062 (line in Coconut source)
                return _is_answered(nothing, verbose, run, _coconut_case_handler_0.handler(exc))  # type: ignore  #1064 (line in Coconut source)
        _coconut_case_instance_4 = _coconut.instance_of(StatusError, _coconut.typing.cast(StatusError, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #1065 (line in Coconut source)
        if _coconut.is_instance(exc, _coconut_case_instance_4):  #1065 (line in Coconut source)
            _coconut_case_exc_3 = _coconut_sentinel  #1065 (line in Coconut source)
            title = f"{_coconut_case_exc_3.status.statusCode} {_decode(_coconut_case_exc_3.status.statusMessage)}"  #1066 (line in Coconut source)
            run((bind)(status(_coconut_case_exc_3.status), (lambda _: html(f"<h1>{title}</h1>{_coconut_case_exc_3.message}"))))  #1067 (line in Coconut source)
            return True  #1068 (line in Coconut source)
        _coconut_case_instance_5 = _coconut.instance_of(ScottyException, _coconut.typing.cast(ScottyException, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #1069 (line in Coconut source)
        if _coconut.is_instance(exc, _coconut_case_instance_5):  #1069 (line in Coconut source)
            _coconut_case_exc_4 = _coconut_sentinel  #1069 (line in Coconut source)
            code, message = _coconut_case_exc_4._response()  #1070 (line in Coconut source)
            run((bind)(status(code), (lambda _: text(_decode(message)))))  #1071 (line in Coconut source)
            return True  #1072 (line in Coconut source)
        _coconut_case_exc_5 = _coconut_sentinel  #1073 (line in Coconut source)
        if verbose > 0:  #1074 (line in Coconut source)
            print(  #1075 (line in Coconut source)
                "".join(_traceback.format_exception(type(_coconut_case_exc_5), _coconut_case_exc_5, _coconut_case_exc_5.__traceback__)),  #1076 (line in Coconut source)
                file=_sys.stderr,  #1077 (line in Coconut source)
                end="")  #1078 (line in Coconut source)
        run(status(status500))  #1080 (line in Coconut source)
        return True  #1081 (line in Coconut source)


else:  #1044 (line in Coconut source)
    @_coconut_tco  #1044 (line in Coconut source)
    @_coconut_match_params('1 handler, verbose, run, exc', {"handler": 'Maybe[Handler[T.Any]]', "verbose": 'int', "run": '_RunAction', "exc": 'Exception', "return": 'bool'})  #1044 (line in Coconut source)
    def _recover(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #1044 (line in Coconut source)
        """The response for an exception."""  #1044 (line in Coconut source)

        _coconut_match_check_10 = False  # type: _coconut.bool  #1044 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #1044 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #1044 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #1044 (line in Coconut source)
        if not _coconut_match_check_10:  #1052 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #1052 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 3) != ("exc" in _coconut_match_kwargs)):  #1052 (line in Coconut source)
                _coconut_match_temp_46 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("exc")  #1052 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_temp_46, _Next):  #1052 (line in Coconut source)
                    _coconut_match_set_name_exc = _coconut_match_temp_46  #1052 (line in Coconut source)
                    if not _coconut_match_kwargs:  #1052 (line in Coconut source)
                        _coconut_match_check_10 = True  #1052 (line in Coconut source)
            if _coconut_match_check_10:  #1052 (line in Coconut source)
                exc = _coconut_match_set_name_exc  #1052 (line in Coconut source)

                return False  #1052 (line in Coconut source)

        if not _coconut_match_check_10:  #1053 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #1053 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 3) != ("exc" in _coconut_match_kwargs)):  #1053 (line in Coconut source)
                _coconut_match_temp_47 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("exc")  #1053 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_temp_47, _Finish):  #1053 (line in Coconut source)
                    _coconut_match_set_name_exc = _coconut_match_temp_47  #1053 (line in Coconut source)
                    if not _coconut_match_kwargs:  #1053 (line in Coconut source)
                        _coconut_match_check_10 = True  #1053 (line in Coconut source)
            if _coconut_match_check_10:  #1053 (line in Coconut source)
                exc = _coconut_match_set_name_exc  #1053 (line in Coconut source)

                return True  #1053 (line in Coconut source)

        if not _coconut_match_check_10:  #1054 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #1054 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 2) != ("run" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("exc" in _coconut_match_kwargs)):  #1054 (line in Coconut source)
                _coconut_match_temp_48 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("run")  #1054 (line in Coconut source)
                _coconut_match_temp_49 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("exc")  #1054 (line in Coconut source)
                _coconut_match_set_name_run = _coconut_match_temp_48  #1054 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_temp_49, _Redirect):  #1054 (line in Coconut source)
                    _coconut_match_set_name_exc = _coconut_match_temp_49  #1054 (line in Coconut source)
                    if not _coconut_match_kwargs:  #1054 (line in Coconut source)
                        _coconut_match_check_10 = True  #1054 (line in Coconut source)
            if _coconut_match_check_10:  #1054 (line in Coconut source)
                run = _coconut_match_set_name_run  #1054 (line in Coconut source)
                exc = _coconut_match_set_name_exc  #1054 (line in Coconut source)

                run((bind)(status(exc.args[0]), (lambda _: setHeader("Location", exc.args[1]))))  #1055 (line in Coconut source)
                return True  #1056 (line in Coconut source)

        if not _coconut_match_check_10:  #1057 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #1057 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 1) != ("verbose" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("run" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("exc" in _coconut_match_kwargs)):  #1057 (line in Coconut source)
                _coconut_match_temp_50 = _coconut_match_args[0]  #1057 (line in Coconut source)
                _coconut_match_temp_51 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("verbose")  #1057 (line in Coconut source)
                _coconut_match_temp_52 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("run")  #1057 (line in Coconut source)
                _coconut_match_temp_53 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("exc")  #1057 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_50, Just if TYPE_CHECKING or _coconut_type(  #1057 (line in Coconut source)
                    Just) is _coconut_type else _coconut_checkable(Just)):  #1058 (line in Coconut source)
                    _coconut_match_temp_54 = _coconut_match_fields(_coconut_match_temp_50, Just, 'Just', 1)  # type: _coconut_matched_fields  #1057 (line in Coconut source)
                    _coconut_match_set_name_verbose = _coconut_match_temp_51  #1057 (line in Coconut source)
                    _coconut_match_set_name_run = _coconut_match_temp_52  #1057 (line in Coconut source)
                    _coconut_match_set_name_exc = _coconut_match_temp_53  #1057 (line in Coconut source)
                    if _coconut_match_temp_54 is not None:  #1057 (line in Coconut source)
                        _coconut_match_set_name_handler = _coconut_match_temp_54[0]  #1057 (line in Coconut source)
                        if not _coconut_match_kwargs:  #1057 (line in Coconut source)
                            _coconut_match_check_10 = True  #1057 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_54 is None:  #1057 (line in Coconut source)
                        _coconut_match_check_10 = None  #1057 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_50, Just, 'Just', 1, ())  #1057 (line in Coconut source)
            if _coconut_match_check_10:  #1057 (line in Coconut source)
                handler = _coconut_match_set_name_handler  #1057 (line in Coconut source)
                verbose = _coconut_match_set_name_verbose  #1057 (line in Coconut source)
                run = _coconut_match_set_name_run  #1057 (line in Coconut source)
                exc = _coconut_match_set_name_exc  #1057 (line in Coconut source)
                if (isinstance)(exc, _handled_type(handler.handler)):  #1062 (line in Coconut source)

                    return _coconut_tail_call_of(_is_answered)(nothing, verbose, run, handler.handler(exc))  # type: ignore  #1064 (line in Coconut source)
                else:  #1062 (line in Coconut source)
                    _coconut_match_check_10 = False  #1057 (line in Coconut source)

        if not _coconut_match_check_10:  #1065 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #1065 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 2) != ("run" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("exc" in _coconut_match_kwargs)):  #1065 (line in Coconut source)
                _coconut_match_temp_55 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("run")  #1065 (line in Coconut source)
                _coconut_match_temp_56 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("exc")  #1065 (line in Coconut source)
                _coconut_match_set_name_run = _coconut_match_temp_55  #1065 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_temp_56, StatusError):  #1065 (line in Coconut source)
                    _coconut_match_set_name_exc = _coconut_match_temp_56  #1065 (line in Coconut source)
                    if not _coconut_match_kwargs:  #1065 (line in Coconut source)
                        _coconut_match_check_10 = True  #1065 (line in Coconut source)
            if _coconut_match_check_10:  #1065 (line in Coconut source)
                run = _coconut_match_set_name_run  #1065 (line in Coconut source)
                exc = _coconut_match_set_name_exc  #1065 (line in Coconut source)

                title = f"{exc.status.statusCode} {_decode(exc.status.statusMessage)}"  #1066 (line in Coconut source)
                run((bind)(status(exc.status), (lambda _: html(f"<h1>{title}</h1>{exc.message}"))))  #1067 (line in Coconut source)
                return True  #1068 (line in Coconut source)

        if not _coconut_match_check_10:  #1069 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #1069 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 2) != ("run" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("exc" in _coconut_match_kwargs)):  #1069 (line in Coconut source)
                _coconut_match_temp_57 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("run")  #1069 (line in Coconut source)
                _coconut_match_temp_58 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("exc")  #1069 (line in Coconut source)
                _coconut_match_set_name_run = _coconut_match_temp_57  #1069 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_temp_58, ScottyException):  #1069 (line in Coconut source)
                    _coconut_match_set_name_exc = _coconut_match_temp_58  #1069 (line in Coconut source)
                    if not _coconut_match_kwargs:  #1069 (line in Coconut source)
                        _coconut_match_check_10 = True  #1069 (line in Coconut source)
            if _coconut_match_check_10:  #1069 (line in Coconut source)
                run = _coconut_match_set_name_run  #1069 (line in Coconut source)
                exc = _coconut_match_set_name_exc  #1069 (line in Coconut source)

                code, message = exc._response()  #1070 (line in Coconut source)
                run((bind)(status(code), (lambda _: text(_decode(message)))))  #1071 (line in Coconut source)
                return True  #1072 (line in Coconut source)

        if not _coconut_match_check_10:  #1073 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #1073 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 1) != ("verbose" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("run" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("exc" in _coconut_match_kwargs)):  #1073 (line in Coconut source)
                _coconut_match_temp_59 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("verbose")  #1073 (line in Coconut source)
                _coconut_match_temp_60 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("run")  #1073 (line in Coconut source)
                _coconut_match_temp_61 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("exc")  #1073 (line in Coconut source)
                _coconut_match_set_name_verbose = _coconut_match_temp_59  #1073 (line in Coconut source)
                _coconut_match_set_name_run = _coconut_match_temp_60  #1073 (line in Coconut source)
                _coconut_match_set_name_exc = _coconut_match_temp_61  #1073 (line in Coconut source)
                if not _coconut_match_kwargs:  #1073 (line in Coconut source)
                    _coconut_match_check_10 = True  #1073 (line in Coconut source)
            if _coconut_match_check_10:  #1073 (line in Coconut source)
                verbose = _coconut_match_set_name_verbose  #1073 (line in Coconut source)
                run = _coconut_match_set_name_run  #1073 (line in Coconut source)
                exc = _coconut_match_set_name_exc  #1073 (line in Coconut source)

                if verbose > 0:  #1074 (line in Coconut source)
                    print(  #1075 (line in Coconut source)
                        "".join(_traceback.format_exception(type(exc), exc, exc.__traceback__)),  #1076 (line in Coconut source)
                        file=_sys.stderr,  #1077 (line in Coconut source)
                        end="")  #1078 (line in Coconut source)
                run(status(status500))  #1080 (line in Coconut source)
                return True  #1081 (line in Coconut source)



        if not _coconut_match_check_10:  #1044 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _recover', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_10 is None and _coconut_match_left_out_1)  #1044 (line in Coconut source)




@_coconut_tco  #1084 (line in Coconut source)
def _try_route(verbose: int, req: Request, body_: _Body, route: _Route) -> _coconut.typing.Optional[Response]:  #1084 (line in Coconut source)
    """What a route answers, if it's for this request, and doesn't leave it to the next."""  #1085 (line in Coconut source)
    if route.method is not None and renderStdMethod(route.method) != req.requestMethod:  #1086 (line in Coconut source)
        return None  #1087 (line in Coconut source)
    _coconut_case_match_to_2 = _match_route(route.pattern, req)  #1088 (line in Coconut source)
    _coconut_case_match_check_2 = False  # type: _coconut.bool  #1089 (line in Coconut source)
    if TYPE_CHECKING:  #1089 (line in Coconut source)
        _coconut_case_match_to_2_orig = _coconut_case_match_to_2  #1089 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_2, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #1089 (line in Coconut source)
        _coconut_match_temp_62 = _coconut_match_fields(_coconut_case_match_to_2, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #1089 (line in Coconut source)
        if _coconut_match_temp_62 is not None:  #1089 (line in Coconut source)
            _coconut_case_match_check_2 = True  #1089 (line in Coconut source)
    if _coconut_case_match_check_2 is True:  #1089 (line in Coconut source)
        return None  #1090 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #1091 (line in Coconut source)
        if TYPE_CHECKING:  #1091 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #1091 (line in Coconut source)
            _coconut_match_set_name_params = _coconut_sentinel  #1091 (line in Coconut source)
            params = _coconut_sentinel  #1091 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #1091 (line in Coconut source)
            _coconut_match_temp_63 = _coconut_match_fields(_coconut_case_match_to_2, Just, 'Just', 1)  # type: _coconut_matched_fields  #1091 (line in Coconut source)
            if _coconut_match_temp_63 is not None:  #1091 (line in Coconut source)
                _coconut_match_set_name_params = _coconut_match_temp_63[0]  #1091 (line in Coconut source)
                _coconut_case_match_check_2 = True  #1091 (line in Coconut source)
        if _coconut_case_match_check_2:  #1091 (line in Coconut source)
            params = _coconut_match_set_name_params  #1091 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #1091 (line in Coconut source)
            body_.limit = route.limit  # NOQA (as each route can have its own)  #1092 (line in Coconut source)
            query = [  #1093 (line in Coconut source)
                (_decode(name), maybe("", _decode, value))  #1094 (line in Coconut source)
                for name, value in req.queryString]  #1095 (line in Coconut source)
            ref = unIO(newIORef(_ScottyResponse()))  #1097 (line in Coconut source)
            env = ActionEnv(req, params, query, body_, ref)  #1098 (line in Coconut source)
            answered = _is_answered(  #1099 (line in Coconut source)
                route.handler,  #1100 (line in Coconut source)
                verbose,  #1101 (line in Coconut source)
                lambda action: unIO(runReaderT(action, env)),  #1102 (line in Coconut source)
                route.action)  #1103 (line in Coconut source)
            if answered:  #1105 (line in Coconut source)
                return _coconut_tail_call_of(_make_response)(unIO(readIORef(ref)))  #1105 (line in Coconut source)
            return None  #1105 (line in Coconut source)


    if _coconut_case_match_check_2 is False:  #1088 (line in Coconut source)
        if TYPE_CHECKING:  #1088 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #1088 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_2, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing) or _coconut.isinstance(_coconut_case_match_to_2, _coconut.unhandled_data_type(Just, 1)[0] or Just):  #1088 (line in Coconut source)
                _coconut.match_already_handled()  #1088 (line in Coconut source)
            else:  #1088 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_2)  #1088 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_2)  #1088 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_try_route)  #1084 (line in Coconut source)


def _find_response(verbose: int, routes: _coconut.typing.Sequence[_Route], req: Request) -> Response:  #1108 (line in Coconut source)
    return next((  #1109 (line in Coconut source)
            found  #1111 (line in Coconut source)
            for found in map(_coconut_partial(_try_route, verbose, req, _Body(req)), routes)  #1112 (line in Coconut source)
            if found is not None),  #1113 (line in Coconut source)
        _not_found)  #1115 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_find_response)  #1108 (line in Coconut source)


_not_found: Response = responseLBS(  #1119 (line in Coconut source)
    status404, [("Content-Type", "text/html"),], b"<h1>404: File Not Found!</h1>")  #1120 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #1119 (line in Coconut source)


def _application(verbose: int, state: ScottyState) -> Application:  #1124 (line in Coconut source)
    return reduce(lambda app, added: added(app), reversed(state.middlewares), lambda req, respond:  #1125 (line in Coconut source)
        ((bind)(IO(lambda: _find_response(verbose, state.routes, req)), respond)))  #1126 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_application)  #1124 (line in Coconut source)


@_coconut_tco  #1130 (line in Coconut source)
def scottyApp(defs: ScottyM[T.Any]) -> IO[Application]:  #1130 (line in Coconut source)
    """
    scottyApp :: ScottyM () -> IO Application
    -- to run some other way, or to test (see Test.Hspec.Wai)
    """  #1134 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _application(1, execState(defs, defaultScottyState)))  #1135 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(scottyApp)  #1130 (line in Coconut source)


@_coconut_tco  #1138 (line in Coconut source)
def _start(  #1138 (line in Coconut source)
    opts: Options,  #1139 (line in Coconut source)
    defs: ScottyM[T.Any],  #1140 (line in Coconut source)
    run: _coconut.typing.Callable[[Application], IO[Unit]]  #1141 (line in Coconut source)
    ) -> IO[Unit]:  #1142 (line in Coconut source)
    app = _application(opts.verbose, execState(defs, defaultScottyState))  #1143 (line in Coconut source)
    banner = (  #1144 (line in Coconut source)
        f"Setting phasers to stun... (port {getPort(opts.settings)}) (ctrl-c to quit)")  #1145 (line in Coconut source)
    return _coconut_tail_call_of((bind))((putStrLn(banner) if opts.verbose > 0 else IO.__pure__(())),  #1147 (line in Coconut source)
        (lambda _: run(app)))  #1148 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_start)  #1138 (line in Coconut source)


@_coconut_tco  #1152 (line in Coconut source)
def scottyOpts(opts: Options, defs: ScottyM[T.Any]) -> IO[Unit]:  #1152 (line in Coconut source)
    """
    scottyOpts :: Options -> ScottyM () -> IO ()
    """  #1155 (line in Coconut source)
    return _coconut_tail_call_of(_start)(opts, defs, _coconut_partial(runSettings, opts.settings))  #1156 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(scottyOpts)  #1152 (line in Coconut source)


@_coconut_tco  #1159 (line in Coconut source)
def scottySocket(opts: Options, sock: T.Any, defs: ScottyM[T.Any]) -> IO[Unit]:  #1159 (line in Coconut source)
    """
    scottySocket :: Options -> Socket -> ScottyM () -> IO ()
    """  #1162 (line in Coconut source)
    return _coconut_tail_call_of(_start)(opts, defs, _coconut_partial(runSettingsSocket, opts.settings, sock))  #1163 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(scottySocket)  #1159 (line in Coconut source)


@_coconut_tco  #1166 (line in Coconut source)
def scotty(port: Port, defs: ScottyM[T.Any]) -> IO[Unit]:  #1166 (line in Coconut source)
    """
    scotty :: Port -> ScottyM () -> IO ()
    """  #1169 (line in Coconut source)
    return _coconut_tail_call_of(scottyOpts)(defaultOptions._replace(settings=setPort(port, defaultSettings)), defs)  #1170 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(scotty)  #1166 (line in Coconut source)


__all__ = [  #1173 (line in Coconut source)
    "catch",  #1174 (line in Coconut source)
    "raise_",  #1175 (line in Coconut source)
    "Content",  #1176 (line in Coconut source)
    "ActionEnv",  #1177 (line in Coconut source)
    "StatusError",  #1178 (line in Coconut source)
    "ScottyException",  #1179 (line in Coconut source)
    "RequestTooLarge",  #1180 (line in Coconut source)
    "MalformedJSON",  #1181 (line in Coconut source)
    "MalformedForm",  #1182 (line in Coconut source)
    "FailedToParseJSON",  #1183 (line in Coconut source)
    "PathParameterNotFound",  #1184 (line in Coconut source)
    "QueryParameterNotFound",  #1185 (line in Coconut source)
    "FormFieldNotFound",  #1186 (line in Coconut source)
    "FailedToParseParameter",  #1187 (line in Coconut source)
    "WaiRequestParseException",  #1188 (line in Coconut source)
    "throw",  #1189 (line in Coconut source)
    "raiseStatus",  #1190 (line in Coconut source)
    "next_",  #1191 (line in Coconut source)
    "finish",  #1192 (line in Coconut source)
    "redirect",  #1193 (line in Coconut source)
    "redirect300",  #1194 (line in Coconut source)
    "redirect301",  #1195 (line in Coconut source)
    "redirect302",  #1196 (line in Coconut source)
    "redirect303",  #1197 (line in Coconut source)
    "redirect304",  #1198 (line in Coconut source)
    "redirect307",  #1199 (line in Coconut source)
    "redirect308",  #1200 (line in Coconut source)
    "rescue",  #1201 (line in Coconut source)
    "liftAndCatchIO",  #1202 (line in Coconut source)
    "request",  #1203 (line in Coconut source)
    "header",  #1204 (line in Coconut source)
    "headers",  #1205 (line in Coconut source)
    "body",  #1206 (line in Coconut source)
    "bodyReader",  #1207 (line in Coconut source)
    "jsonData",  #1208 (line in Coconut source)
    "formData",  #1209 (line in Coconut source)
    "parseParam",  #1210 (line in Coconut source)
    "parseParamList",  #1211 (line in Coconut source)
    "pathParam",  #1212 (line in Coconut source)
    "queryParam",  #1213 (line in Coconut source)
    "formParam",  #1214 (line in Coconut source)
    "pathParamMaybe",  #1215 (line in Coconut source)
    "queryParamMaybe",  #1216 (line in Coconut source)
    "formParamMaybe",  #1217 (line in Coconut source)
    "captureParam",  #1218 (line in Coconut source)
    "captureParamMaybe",  #1219 (line in Coconut source)
    "pathParams",  #1220 (line in Coconut source)
    "captureParams",  #1221 (line in Coconut source)
    "queryParams",  #1222 (line in Coconut source)
    "formParams",  #1223 (line in Coconut source)
    "files",  #1224 (line in Coconut source)
    "filesOpts",  #1225 (line in Coconut source)
    "status",  #1226 (line in Coconut source)
    "addHeader",  #1227 (line in Coconut source)
    "setHeader",  #1228 (line in Coconut source)
    "text",  #1229 (line in Coconut source)
    "html",  #1230 (line in Coconut source)
    "json",  #1231 (line in Coconut source)
    "file",  #1232 (line in Coconut source)
    "stream",  #1233 (line in Coconut source)
    "raw",  #1234 (line in Coconut source)
    "nested",  #1235 (line in Coconut source)
    "getResponseStatus",  #1236 (line in Coconut source)
    "getResponseHeaders",  #1237 (line in Coconut source)
    "getResponseContent",  #1238 (line in Coconut source)
    "RoutePattern",  #1239 (line in Coconut source)
    "capture",  #1240 (line in Coconut source)
    "literal",  #1241 (line in Coconut source)
    "function",  #1242 (line in Coconut source)
    "regex",  #1243 (line in Coconut source)
    "ScottyState",  #1244 (line in Coconut source)
    "defaultScottyState",  #1245 (line in Coconut source)
    "middleware",  #1246 (line in Coconut source)
    "defaultHandler",  #1247 (line in Coconut source)
    "setMaxRequestBodySize",  #1248 (line in Coconut source)
    "addroute",  #1249 (line in Coconut source)
    "matchAny",  #1250 (line in Coconut source)
    "notFound",  #1251 (line in Coconut source)
    "get",  #1252 (line in Coconut source)
    "post",  #1253 (line in Coconut source)
    "put",  #1254 (line in Coconut source)
    "delete",  #1255 (line in Coconut source)
    "patch",  #1256 (line in Coconut source)
    "options",  #1257 (line in Coconut source)
    "Options",  #1258 (line in Coconut source)
    "defaultOptions",  #1259 (line in Coconut source)
    "scottyApp",  #1260 (line in Coconut source)
    "scottyOpts",  #1261 (line in Coconut source)
    "scottySocket",  #1262 (line in Coconut source)
    "scotty",  #1263 (line in Coconut source)
    "Param",  #1264 (line in Coconut source)
    "ActionM",  #1265 (line in Coconut source)
    "ScottyM",  #1266 (line in Coconut source)
    "ContentBuilder",  #1267 (line in Coconut source)
    "ContentFile",  #1268 (line in Coconut source)
    "ContentStream",  #1269 (line in Coconut source)
    "ContentResponse",  #1270 (line in Coconut source)
    "Capture",  #1271 (line in Coconut source)
    "Literal",  #1272 (line in Coconut source)
    "Function",  #1273 (line in Coconut source)
    "liftIO",  #1274 (line in Coconut source)
    "Handler"]  #1275 (line in Coconut source)
