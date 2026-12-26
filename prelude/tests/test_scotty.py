#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x2ea3c715

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../prelude-source/tests/test_scotty.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Tests for Web.Scotty, by way of Test.Hspec.Wai."""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev75', '39', True)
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
if TYPE_CHECKING:
    from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, count, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, starmap, reiterable, scan, groupsof, memoize, zip_longest, override, flatten, ident, call, safe_call, flip, const, lift, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, unfold, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, MatchError, CoconutWarning, MYPY, enumerate, filter, map, max, min, reversed, zip, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType]
else:
    from __coconut__ import *
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _coconut_except_star, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_SupportsLt, _coconut_SupportsLe, _coconut_SupportsGt, _coconut_SupportsGe, _coconut_StdlibProtocol, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_iterable_types, _coconut_match_take, _coconut_match_rest, _coconut_match_iterators, _coconut_pattern_iterators, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_fields_eq, _coconut_fields_hash, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias, _coconut_star_import, _coconut_header_vars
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

from prelude import fmap  #7 (line in Coconut source)
from prelude import Just  #7 (line in Coconut source)
from prelude import IO  #7 (line in Coconut source)
from prelude import Left  #7 (line in Coconut source)
from prelude import Right  #7 (line in Coconut source)
from prelude import Unit  #7 (line in Coconut source)
from prelude import bind  #7 (line in Coconut source)
from prelude import either  #7 (line in Coconut source)
from prelude import mapM_  #7 (line in Coconut source)
from prelude import maybe  #7 (line in Coconut source)
from prelude import nothing  #7 (line in Coconut source)
from prelude import pure  #7 (line in Coconut source)
from prelude import seqM  #7 (line in Coconut source)
from prelude import show  #7 (line in Coconut source)
from prelude import unIO  #7 (line in Coconut source)
from prelude.Control.Exception import Handler  #24 (line in Coconut source)
from prelude.Control.Concurrent.STM import readTVarIO  #25 (line in Coconut source)
from prelude.Data.IORef import modifyIORef  #26 (line in Coconut source)
from prelude.Data.IORef import newIORef  #26 (line in Coconut source)
from prelude.Data.IORef import readIORef  #26 (line in Coconut source)
from prelude.Network.HTTP.Types import hSetCookie  #27 (line in Coconut source)
from prelude.Network.HTTP.Types import status200  #27 (line in Coconut source)
from prelude.Network.HTTP.Types import status201  #27 (line in Coconut source)
from prelude.Network.HTTP.Types import status400  #27 (line in Coconut source)
from prelude.Network.HTTP.Types import status403  #27 (line in Coconut source)
from prelude.Network.Wai import defaultRequest  #34 (line in Coconut source)
from prelude.Network.Wai import responseLBS  #34 (line in Coconut source)
from prelude.Network.Wai.Middleware.AddHeaders import addHeaders  #35 (line in Coconut source)
from prelude.Network.Wai.Parse import defaultParseRequestBodyOptions  #36 (line in Coconut source)
from prelude.Network.Wai.Test import SResponse  #37 (line in Coconut source)
import prelude.Test.Hspec as H  #38 (line in Coconut source)
import prelude.Test.Hspec.Wai as W  #39 (line in Coconut source)
from prelude.Test.Hspec.Core.Formatters import silent  #40 (line in Coconut source)
from prelude.Test.Hspec.Core.Runner import defaultConfig  #41 (line in Coconut source)
from prelude.Test.Hspec.Core.Runner import runSpec  #41 (line in Coconut source)
from prelude.Test.Hspec.Wai import ResponseMatcher  #42 (line in Coconut source)
from prelude.Test.Hspec.Wai import WaiSession  #42 (line in Coconut source)
from prelude.Test.Hspec.Wai import runWaiSession  #42 (line in Coconut source)
from prelude.Test.Hspec.Wai import shouldRespondWith  #42 (line in Coconut source)
import prelude.Web.Scotty as S  #48 (line in Coconut source)
import prelude.Web.Scotty.Cookie as C  #49 (line in Coconut source)
import prelude.Web.Scotty.Session as Session  #50 (line in Coconut source)
from prelude.Web.Scotty import ActionM  #51 (line in Coconut source)
from prelude.Web.Scotty import ScottyM  #51 (line in Coconut source)
from prelude.base.classes import liftIO  #52 (line in Coconut source)
from prelude.base.do_notation import do  #53 (line in Coconut source)
from prelude.tests.helpers import raised  #54 (line in Coconut source)


class Point(_coconut.NamedTuple("Point", [("x", 'int'), ("y", 'int')])):  #57 (line in Coconut source)
    __slots__ = ()  #57 (line in Coconut source)
    _coconut_is_data = True  #57 (line in Coconut source)
    __match_args__ = ('x', 'y')  #57 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #57 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #57 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #57 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #57 (line in Coconut source)
    def __eq__(self, other):  #57 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #57 (line in Coconut source)
    def __hash__(self):  #57 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #57 (line in Coconut source)
    if not TYPE_CHECKING:  #57 (line in Coconut source)
        x: int  #57 (line in Coconut source)
        y: int  #57 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #57 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #57 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #57 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #57 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #57 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (x, y,) = _coconut.data_field_getters(2)  #57 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #57 (line in Coconut source)

    @staticmethod  #58 (line in Coconut source)
    @_coconut_tco  #59 (line in Coconut source)
    def __parseParam__(s: str) -> T.Any:  #59 (line in Coconut source)
        parts = s.split(",")  #60 (line in Coconut source)
        if len(parts) == 2:  #61 (line in Coconut source)
            return _coconut_tail_call_of(Right)(Point(*map(int, parts)))  #61 (line in Coconut source)
        return _coconut_tail_call_of(Left)("not a point")  #61 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('x', 'y'))  #61 (line in Coconut source)

class User(_coconut.NamedTuple("User", [("name", 'str'), ("age", 'int')])):  #64 (line in Coconut source)
    __slots__ = ()  #64 (line in Coconut source)
    _coconut_is_data = True  #64 (line in Coconut source)
    __match_args__ = ('name', 'age')  #64 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #64 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #64 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #64 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #64 (line in Coconut source)
    def __eq__(self, other):  #64 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #64 (line in Coconut source)
    def __hash__(self):  #64 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #64 (line in Coconut source)
    if not TYPE_CHECKING:  #64 (line in Coconut source)
        name: str  #64 (line in Coconut source)
        age: int  #64 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #64 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #64 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #64 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #64 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #64 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name, age,) = _coconut.data_field_getters(2)  #64 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #64 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name', 'age'))  #64 (line in Coconut source)


@do  #67 (line in Coconut source)
async def _add() -> ActionM[Unit]:  #68 (line in Coconut source)
    x = await S.pathParam("x", int)  #69 (line in Coconut source)
    y = await S.pathParam("y", int)  #70 (line in Coconut source)
    return S.json({"sum": x + y})  #71 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_add)  #67 (line in Coconut source)


@do  #74 (line in Coconut source)
async def _visits() -> ActionM[Unit]:  #75 (line in Coconut source)
    seen = await C.getCookie("visits")  #76 (line in Coconut source)
    n = maybe(0, int, seen) + 1  #77 (line in Coconut source)
    await C.setSimpleCookie("visits", str(n))  #78 (line in Coconut source)
    return S.text(str(n))  #79 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_visits)  #74 (line in Coconut source)


@do  #82 (line in Coconut source)
async def _create() -> ActionM[Unit]:  #83 (line in Coconut source)
    user: User = await S.jsonData(User)  #84 (line in Coconut source)
    await S.status(status201)  #85 (line in Coconut source)
    return S.json(user._replace(age=user.age + 1))  #86 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_create)  #82 (line in Coconut source)


@do  #89 (line in Coconut source)
async def _upload() -> ActionM[Unit]:  #90 (line in Coconut source)
    fields = await S.formParams  #91 (line in Coconut source)
    sent = await S.files  #92 (line in Coconut source)
    return S.text(  #93 (line in Coconut source)
        show((fields, [(name, info.fileName, info.fileContent) for name, info in sent])))  #94 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_upload)  #89 (line in Coconut source)


@do  #98 (line in Coconut source)
async def _headers() -> ActionM[Unit]:  #99 (line in Coconut source)
    given = await S.header("X-Given")  #100 (line in Coconut source)
    await S.setHeader("X-A", "1")  #101 (line in Coconut source)
    await S.addHeader("X-B", "1")  #102 (line in Coconut source)
    await S.addHeader("X-B", "2")  #103 (line in Coconut source)
    await S.setHeader("X-A", "2")  #104 (line in Coconut source)
    await S.setHeader("Content-Type", "text/other")  #105 (line in Coconut source)
    await S.text(show(given))  #106 (line in Coconut source)
    code = await S.getResponseStatus  #107 (line in Coconut source)
    found = await S.getResponseHeaders  #108 (line in Coconut source)
    return S.setHeader("X-Count", f"{code.statusCode} {len(found)}")  #109 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_headers)  #98 (line in Coconut source)


@do  #112 (line in Coconut source)
async def _routes() -> ScottyM[Unit]:  #113 (line in Coconut source)
    await S.middleware(addHeaders([("X-Outer", "1"),]))  #114 (line in Coconut source)
    await S.get("/", S.html("<h1>Hello!</h1>"))  #115 (line in Coconut source)
    await S.get(  #116 (line in Coconut source)
        "/hello/:name", (bind)(S.pathParam("name"), (lambda name: S.text(f"Hello, {name}!"))))  #117 (line in Coconut source)
    await S.get("/add/:x/:y", _add())  #119 (line in Coconut source)
    await S.get("/add/:x/:y", S.text("not numbers"))  #120 (line in Coconut source)
    await S.get("/visits", _visits())  #121 (line in Coconut source)
    await S.get("/forget", C.deleteCookie("visits"))  #122 (line in Coconut source)
    _coconut_type_expr_0 = lambda: not TYPE_CHECKING and _coconut.typing.Sequence[int]  #123 (line in Coconut source)
    await S.get("/ints", (bind)(S.queryParam("n", _coconut.Annotated['_coconut.typing.Sequence[int]', _coconut_type_expr_0]), S.json))  #123 (line in Coconut source)
    await S.get("/maybe", (bind)(S.queryParamMaybe("n", int), (lambda n: S.text(show(n)))))  #124 (line in Coconut source)
    await S.get(  #125 (line in Coconut source)
        "/point/:p", (bind)(S.pathParam("p", Point), (lambda p: S.text(show(p.x + p.y)))))  #126 (line in Coconut source)
    await S.post("/users", _create())  #128 (line in Coconut source)
    await S.post("/upload", _upload())  #129 (line in Coconut source)
    await S.post("/form", (bind)(S.formParam("a"), S.text))  #130 (line in Coconut source)
    await S.post("/user", (bind)(S.formData(User), (lambda user: S.text(show(user)))))  #131 (line in Coconut source)
    await S.post("/body", (bind)((bind)(S.body, (lambda _: S.body)), S.raw))  #132 (line in Coconut source)
    await S.get("/go", (bind)(S.redirect("/"), (lambda _: S.text("never"))))  #133 (line in Coconut source)
    await S.get("/moved", S.redirect301("/new"))  #134 (line in Coconut source)
    await S.get(  #135 (line in Coconut source)
        "/finish", (bind)((bind)(S.text("before"), (lambda _: S.finish)), (lambda _: S.text("after"))))  #136 (line in Coconut source)
    await S.get("/forbidden", S.raiseStatus(status403, "No."))  #138 (line in Coconut source)
    await S.get("/oops", S.raise_("oops"))  #139 (line in Coconut source)
    @_coconut_tco  #140 (line in Coconut source)
    def _coconut_lambda_0(e: ValueError):  #142 (line in Coconut source)
        return _coconut_tail_call_of(S.text)("caught")  #142 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_0, None,  #140 (line in Coconut source)
        lambda: {"ValueError": lambda: ValueError})  #142 (line in Coconut source)



    await S.get(  #140 (line in Coconut source)
        "/caught",  #141 (line in Coconut source)
        S.catch(liftIO(IO(lambda: int("x"))), _coconut_lambda_0))  #142 (line in Coconut source)
    await S.get("/unhandled", liftIO(IO(lambda: int("x"))))  #144 (line in Coconut source)
    await S.get("/headers", _headers())  #145 (line in Coconut source)
    await S.get(S.regex("^/f(.*)r$"), (bind)(S.pathParam("1"), S.text))  #146 (line in Coconut source)
    await S.get(S.literal("/:literal"), S.text("literal"))  #147 (line in Coconut source)
    await S.get(S.function(lambda req: Just([("method", req.requestMethod.decode()),]) if req.pathInfo == ["fn",] else nothing), (  #148 (line in Coconut source)
        (bind)(S.pathParam("method"), S.text)))  #149 (line in Coconut source)
    await S.get(  #151 (line in Coconut source)
        "/stream", S.stream(lambda write, _flush: mapM_(lambda n: write(b"%d" % n), range(3))))  #152 (line in Coconut source)
    await S.get(  #154 (line in Coconut source)
        "/nested",  #155 (line in Coconut source)
        S.nested(lambda _req, respond: respond(responseLBS(status400, [], b"nested"))))  #156 (line in Coconut source)
    await S.matchAny(  #158 (line in Coconut source)
        "/any", (bind)(S.request, (lambda req: S.text(req.requestMethod.decode()))))  #159 (line in Coconut source)
    @_coconut_tco  #161 (line in Coconut source)
    def _coconut_lambda_1(e: ValueError):  #161 (line in Coconut source)
        return _coconut_tail_call_of(S.text)("handled")  #161 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_1, None, lambda: {"ValueError": lambda: ValueError})  #161 (line in Coconut source)



    await S.defaultHandler(Handler(_coconut_lambda_1))  #161 (line in Coconut source)
    await S.get("/handled", liftIO(IO(lambda: int("x"))))  #162 (line in Coconut source)
    await S.setMaxRequestBodySize(1)  #163 (line in Coconut source)
    await S.post("/small", (bind)(S.body, S.raw))  #164 (line in Coconut source)
    return S.notFound(S.text("nothing here"))  #165 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_routes)  #112 (line in Coconut source)


_app = S.scottyApp(_routes())  #168 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #171 (line in Coconut source)

@_coconut_tco  #171 (line in Coconut source)
def _run(session: WaiSession[Unit, _coconut_typevar_A_0]) -> _coconut_typevar_A_0:  #171 (line in Coconut source)
    return _coconut_tail_call_of(unIO)(  #171 (line in Coconut source)
        (bind)  #172 (line in Coconut source)
        (  #171 (line in Coconut source)
        _app, _coconut_partial(runWaiSession, session)))  #172 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_run)  #171 (line in Coconut source)


def _check(session: WaiSession[Unit, SResponse], matcher: T.Any) -> None:  #176 (line in Coconut source)
    assert _run((shouldRespondWith)(session, matcher)) == ()  #177 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_check)  #176 (line in Coconut source)


_text = ("Content-Type", "text/plain; charset=utf-8")  #180 (line in Coconut source)


@pytest.mark.parametrize("path, matcher", [(  #183 (line in Coconut source)
        "/",  #185 (line in Coconut source)
        ResponseMatcher(  #186 (line in Coconut source)
            200,  #187 (line in Coconut source)
            [("Content-Type", "text/html; charset=utf-8"), ("X-Outer", "1")],  #188 (line in Coconut source)
            "<h1>Hello!</h1>")),  #189 (line in Coconut source)
    ("/hello/Ann%20B", ResponseMatcher(200, [_text,], "Hello, Ann B!")),  #192 (line in Coconut source)
    ("//hello/Ann/", "Hello, Ann!"),  #193 (line in Coconut source)
    ("/hello", 404),  #194 (line in Coconut source)
    ("/hello/a/b", 404), (  #195 (line in Coconut source)
        "/add/1/-2",  #197 (line in Coconut source)
        ResponseMatcher(  #198 (line in Coconut source)
            200,  #199 (line in Coconut source)
            [("Content-Type", "application/json; charset=utf-8"),],  #200 (line in Coconut source)
            W.jsonBody({"sum": -1}))),  #201 (line in Coconut source)
    ("/add/1/a", "not numbers"),  #204 (line in Coconut source)
    ("/ints?n=1,2", "[1,2]"), (  #205 (line in Coconut source)
        "/ints?n=1,a",  #207 (line in Coconut source)
        ResponseMatcher(  #208 (line in Coconut source)
            400, [], "Failed to parse parameter n 1,a : readEither: no parse")),  #209 (line in Coconut source)
    ("/ints", ResponseMatcher(400, [], "Query parameter n not found")),  #212 (line in Coconut source)
    ("/maybe?n=1", "Just 1"),  #213 (line in Coconut source)
    ("/maybe?n=a", "Nothing"),  #214 (line in Coconut source)
    ("/maybe", "Nothing"),  #215 (line in Coconut source)
    ("/point/1,2", "3"),  #216 (line in Coconut source)
    ("/point/1", 404),  #217 (line in Coconut source)
    ("/go", ResponseMatcher(302, [("Location", "/"),], "")),  #218 (line in Coconut source)
    ("/moved", ResponseMatcher(301, [("Location", "/new"),], "")),  #219 (line in Coconut source)
    ("/finish", "before"),  #220 (line in Coconut source)
    ("/forbidden", ResponseMatcher(403, [], "<h1>403 Forbidden</h1>No.")),  #221 (line in Coconut source)
    ("/oops", ResponseMatcher(500, [], "<h1>500 Internal Server Error</h1>oops")),  #222 (line in Coconut source)
    ("/caught", "caught"),  #223 (line in Coconut source)
    ("/unhandled", ResponseMatcher(500, [], "")),  #224 (line in Coconut source)
    ("/handled", "handled"),  #225 (line in Coconut source)
    ("/headers", ResponseMatcher(200, [  #226 (line in Coconut source)
        ("X-A", "2"),  #227 (line in Coconut source)
        ("X-B", "1"),  #228 (line in Coconut source)
        ("X-B", "2"),  #229 (line in Coconut source)
        ("Content-Type", "text/other"),  #230 (line in Coconut source)
        ("X-Count", "200 4")],  #231 (line in Coconut source)
    "Nothing")),  #232 (line in Coconut source)
    ("/foo/bar", "oo/ba"),  #233 (line in Coconut source)
    ("/:literal", "literal"),  #234 (line in Coconut source)
    ("/fn", "GET"),  #235 (line in Coconut source)
    ("/stream", "012"),  #236 (line in Coconut source)
    ("/nested", ResponseMatcher(400, [], "nested")),  #237 (line in Coconut source)
    ("/any", "GET"),  #238 (line in Coconut source)
    ("/nope", ResponseMatcher(404, [_text,], "nothing here"))])  #239 (line in Coconut source)
def test_get(path: str, matcher: T.Any, capsys: T.Any) -> None:  #241 (line in Coconut source)
    _check(W.get(path), matcher)  #242 (line in Coconut source)
    # (what's unhandled is reported)
    assert ("ValueError" in capsys.readouterr().err) == (path == "/unhandled")  #244 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_get)  #183 (line in Coconut source)


def test_bodies() -> None:  #247 (line in Coconut source)
    _check(  #248 (line in Coconut source)
        W.post("/users", '{"name": "Ann", "age": 3}'),  #249 (line in Coconut source)
        ResponseMatcher(201, [], W.jsonBody({"name": "Ann", "age": 4})))  #250 (line in Coconut source)
    _check(W.post("/users", '{"name": "Ann"}'), 422)  #252 (line in Coconut source)
    _check(W.post("/users", "{"), 400)  #253 (line in Coconut source)
    _check(  #254 (line in Coconut source)
        W.post("/users", ""),  #255 (line in Coconut source)
        ResponseMatcher(400, [], "jsonData: malformed\nBody: \nError: no data\n"))  #256 (line in Coconut source)
    _check(W.post("/body", "twice"), "twice")  #258 (line in Coconut source)
    _check(W.postHtmlForm("/user", [("age", "3"), ("name", "Ann")]), 'User "Ann" 3')  #259 (line in Coconut source)
    _check(W.postHtmlForm("/user", [("age", "3"),]), ResponseMatcher(  #260 (line in Coconut source)
        400, [], 'formData: malformed\nError: Could not find key "name"\n'))  #261 (line in Coconut source)
    _check(W.postHtmlForm("/form", [("a", "x y&\n"),]), "x y&\r\n")  #263 (line in Coconut source)
    _check(  #264 (line in Coconut source)
        W.postHtmlForm("/form", []), ResponseMatcher(400, [], "Form field a not found"))  #265 (line in Coconut source)
    _check(W.post("/small", "a" * 1024), "a" * 1024)  #267 (line in Coconut source)
    _check(  #268 (line in Coconut source)
        W.post("/small", "a" * 1025),  #269 (line in Coconut source)
        ResponseMatcher(413, [], "Request body is too large"))  #270 (line in Coconut source)
    _check(W.put("/any", ""), "PUT")  #272 (line in Coconut source)
    _check(W.patch("/any", ""), "PATCH")  #273 (line in Coconut source)
    _check(W.delete("/any"), "DELETE")  #274 (line in Coconut source)
    _check(W.options("/any"), "OPTIONS")  #275 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_bodies)  #247 (line in Coconut source)


def test_upload() -> None:  #278 (line in Coconut source)
    form = "\r\n".join([  #279 (line in Coconut source)
        "--X", 'Content-Disposition: form-data; name="a"', "", "é", "--X",  #280 (line in Coconut source)
        'Content-Disposition: form-data; name="f"; filename="f.txt"',  #281 (line in Coconut source)
        "",  #282 (line in Coconut source)
        "contents",  #283 (line in Coconut source)
        "--X--",  #284 (line in Coconut source)
        ""])  #285 (line in Coconut source)
    sent = lambda path: W.request(  #287 (line in Coconut source)
        "POST", path, [("Content-Type", "multipart/form-data; boundary=X"),], form)  #288 (line in Coconut source)
    _check(  #290 (line in Coconut source)
        sent("/upload"),  #291 (line in Coconut source)
        ResponseMatcher(200, [], show(([("a", "é"),], [("f", b"f.txt", b"contents"),]))))  #292 (line in Coconut source)
    seen = unIO(newIORef([]))  #294 (line in Coconut source)
    use = lambda _fields, sent_files: liftIO(  #295 (line in Coconut source)
        modifyIORef(seen, (_coconut_complex_partial(_coconut.operator.add, {1: [_read(info.fileContent) for _, info in sent_files]}, 2, ()))))  #296 (line in Coconut source)
    app = S.scottyApp(S.post("/", S.filesOpts(defaultParseRequestBodyOptions, use)))  #298 (line in Coconut source)
    assert unIO((bind)(app, _coconut_partial(runWaiSession, sent("/")))).simpleStatus == status200  #299 (line in Coconut source)
    assert unIO(readIORef(seen)) == ["contents",]  #300 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_upload)  #278 (line in Coconut source)


def _read(path: str) -> str:  #303 (line in Coconut source)
    with open(path) as f:  #304 (line in Coconut source)
        return f.read()  #305 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_read)  #303 (line in Coconut source)


def test_cookies() -> None:  #308 (line in Coconut source)
    @do  #309 (line in Coconut source)
    async def session() -> WaiSession[Unit, T.Any]:  #310 (line in Coconut source)
        first = await W.get("/visits")  #311 (line in Coconut source)
        second = await W.get("/visits")  #312 (line in Coconut source)
        await W.get("/forget")  #313 (line in Coconut source)
        third = await W.get("/visits")  #314 (line in Coconut source)
        return pure([res.simpleBody for res in [first, second, third]])  #315 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(session, None, lambda: {"WaiSession": lambda: WaiSession, "Unit": lambda: Unit, "T": lambda: T})  #309 (line in Coconut source)


    assert _run(session()) == [b"1", b"2", b"1"]  #317 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_cookies)  #308 (line in Coconut source)


def test_sessions() -> None:  #320 (line in Coconut source)
    jar: Session.SessionJar[str] = unIO(Session.createSessionJar())  #321 (line in Coconut source)
    shown = (bind)(Session.readUserSession(jar), (lambda found: S.text(show(found))))  #322 (line in Coconut source)
    app = S.scottyApp(  #323 (line in Coconut source)
        (seqM)(  #331 (line in Coconut source)
        (seqM)(  #330 (line in Coconut source)
        S.get(  #324 (line in Coconut source)
            "/in/:seconds",  #325 (line in Coconut source)
            (bind)(S.pathParam("seconds", int),  #326 (line in Coconut source)
                (lambda n: Session.createUserSession(jar, Just(n), "Ann")))),  #327 (line in Coconut source)
        S.get("/", shown)),  #330 (line in Coconut source)
        S.get(  #331 (line in Coconut source)
            "/out",  #332 (line in Coconut source)
            (bind)(Session.getUserSession(jar), _coconut_lambda_partial(either,  #333 (line in Coconut source)
                const(S.text("?")), lambda sess: Session.deleteSession(jar, sess.sessId))))))  #334 (line in Coconut source)

    @do  #339 (line in Coconut source)
    async def visit() -> WaiSession[Unit, T.Any]:  #340 (line in Coconut source)
        before = await W.get("/")  #341 (line in Coconut source)
        entered = await W.get("/in/100")  #342 (line in Coconut source)
        during = await W.get("/")  #343 (line in Coconut source)
        await W.get("/out")  #344 (line in Coconut source)
        after = await W.get("/")  #345 (line in Coconut source)
        await W.get("/in/0")  #346 (line in Coconut source)
        expired = await W.get("/")  #347 (line in Coconut source)
        cookie = dict(entered.simpleHeaders)[hSetCookie]  #348 (line in Coconut source)
        assert cookie.startswith(b"sess_id=") and cookie.endswith(  #349 (line in Coconut source)
            b"; Path=/; HttpOnly; SameSite=Lax")  #350 (line in Coconut source)
        return pure([res.simpleBody for res in [before, during, after, expired]])  #352 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(visit, None, lambda: {"WaiSession": lambda: WaiSession, "Unit": lambda: Unit, "T": lambda: T})  #339 (line in Coconut source)


    seen = unIO((bind)(app, _coconut_partial(runWaiSession, visit())))  #354 (line in Coconut source)
    assert seen[:3] == [b"Left SessionNotFound", b'Right "Ann"', b"Left SessionNotFound"]  #355 (line in Coconut source)
    assert seen[3] == b"Left SessionExpired", TYPE_CHECKING or _coconut_assert_msg('seen[3] == b"Left SessionExpired"', 'seen[3]', seen[3])  #356 (line in Coconut source)
    # (others that have expired are dropped)
    first = unIO(Session.createSession(jar, Just(0), "Bo"))  #358 (line in Coconut source)
    second = unIO(Session.createSession(jar, nothing, "Cy"))  #359 (line in Coconut source)
    assert set(unIO(readTVarIO(jar))) == {second.sessId} != {first.sessId}  #360 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_sessions)  #320 (line in Coconut source)


def test_annotate() -> None:  #363 (line in Coconut source)
    failure = raised(  #364 (line in Coconut source)
        lambda: _run(W.annotate("at home", (shouldRespondWith)(W.get("/"), 404))))  #365 (line in Coconut source)
    assert str(failure).startswith("at home\nstatus mismatch:")  #367 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_annotate)  #363 (line in Coconut source)


def test_header_param() -> None:  #370 (line in Coconut source)
    _check(W.request("GET", "/headers", [("X-Given", "x"),], ""), 'Just "x"')  #371 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_header_param)  #370 (line in Coconut source)


def test_parse_param() -> None:  #374 (line in Coconut source)
    parse = lambda tp, s: either(const(None), ident, S.parseParam(tp, s))  #375 (line in Coconut source)
    _coconut_type_expr_1 = lambda: not TYPE_CHECKING and _coconut.typing.Sequence[int]  #376 (line in Coconut source)
    assert [parse(tp, s) for tp, s in [  #376 (line in Coconut source)
        (str, "a"),  #377 (line in Coconut source)
        (bytes, "é"),  #378 (line in Coconut source)
        (bool, "True"),  #379 (line in Coconut source)
        (bool, "x"),  #380 (line in Coconut source)
        (int, "1_0"),  #381 (line in Coconut source)
        (int, " 1"),  #382 (line in Coconut source)
        (float, "1.5"),  #383 (line in Coconut source)
        (float, "nan"),  #384 (line in Coconut source)
        (_coconut.Annotated['_coconut.typing.Sequence[int]', _coconut_type_expr_1], "1,2")  #385 (line in Coconut source)
        ]] == ["a", "é".encode(), True, None, None, None, 1.5, None, [1, 2]]  #386 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_parse_param)  #374 (line in Coconut source)


def test_mismatch_and_errors() -> None:  #389 (line in Coconut source)
    failure = raised(  #390 (line in Coconut source)
        lambda: _run(  #391 (line in Coconut source)
            (shouldRespondWith)(W.get("/"), ResponseMatcher(201, [("X-A", "b"),], "no"))))  #392 (line in Coconut source)
    assert str(failure) == "\n".join([  #395 (line in Coconut source)
        "status mismatch:",  #396 (line in Coconut source)
        "  expected: 201",  #397 (line in Coconut source)
        "  but got:  200",  #398 (line in Coconut source)
        "missing header:",  #399 (line in Coconut source)
        "  X-A: b",  #400 (line in Coconut source)
        "the actual headers were:",  #401 (line in Coconut source)
        "  X-Outer: 1",  #402 (line in Coconut source)
        "  Content-Type: text/html; charset=utf-8",  #403 (line in Coconut source)
        "body mismatch:",  #404 (line in Coconut source)
        "  expected: no",  #405 (line in Coconut source)
        "  but got:  <h1>Hello!</h1>",  #406 (line in Coconut source)
        ""])  #407 (line in Coconut source)
    assert (isinstance)(raised(lambda: S.setMaxRequestBodySize(0)), ValueError)  #409 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_mismatch_and_errors)  #389 (line in Coconut source)


def test_in_a_spec() -> None:  #412 (line in Coconut source)
    spec = W.withState(fmap(lambda app: ("state", app), _app),  #413 (line in Coconut source)
        H.it("works", (shouldRespondWith)(W.get("/"), 200)),  #414 (line in Coconut source)
        H.it(  #415 (line in Coconut source)
            "has a state",  #416 (line in Coconut source)
            (bind)(W.getState, (lambda state: liftIO(H.shouldBe(state, "state"))))),  #417 (line in Coconut source)
        H.it("fails", (shouldRespondWith)(W.get("/"), 404)),  #419 (line in Coconut source)
        H.it("isn't done", W.pending))  #420 (line in Coconut source)
    summary = unIO(runSpec(spec, defaultConfig._replace(configFormatter=Just(silent))))  #422 (line in Coconut source)
    assert (summary.summaryExamples, summary.summaryFailures) == (4, 1)  #423 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_in_a_spec)  #412 (line in Coconut source)


def test_wai_app() -> None:  #426 (line in Coconut source)
    assert _run(W.getApp) is not None and defaultRequest.pathInfo == []  #427 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_wai_app)  #426 (line in Coconut source)
