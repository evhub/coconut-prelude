#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x9f026410

# Compiled with Coconut version 3.4.0-post_dev37
# This file was compiled from ../../prelude-source/tests/test_scotty.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Tests for Web.Scotty, by way of Test.Hspec.Wai."""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev37', '39', True)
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
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #3 (line in Coconut source)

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
from prelude.Control.Exception import Handler  #8 (line in Coconut source)
from prelude.Control.Concurrent.STM import readTVarIO  #9 (line in Coconut source)
from prelude.Data.IORef import modifyIORef  #10 (line in Coconut source)
from prelude.Data.IORef import newIORef  #10 (line in Coconut source)
from prelude.Data.IORef import readIORef  #10 (line in Coconut source)
from prelude.Network.HTTP.Types import hSetCookie  #11 (line in Coconut source)
from prelude.Network.HTTP.Types import status200  #11 (line in Coconut source)
from prelude.Network.HTTP.Types import status201  #11 (line in Coconut source)
from prelude.Network.HTTP.Types import status400  #11 (line in Coconut source)
from prelude.Network.HTTP.Types import status403  #11 (line in Coconut source)
from prelude.Network.Wai import defaultRequest  #12 (line in Coconut source)
from prelude.Network.Wai import responseLBS  #12 (line in Coconut source)
from prelude.Network.Wai.Middleware.AddHeaders import addHeaders  #13 (line in Coconut source)
from prelude.Network.Wai.Parse import defaultParseRequestBodyOptions  #14 (line in Coconut source)
from prelude.Network.Wai.Test import SResponse  #15 (line in Coconut source)
import prelude.Test.Hspec as H  #16 (line in Coconut source)
import prelude.Test.Hspec.Wai as W  #17 (line in Coconut source)
from prelude.Test.Hspec.Core.Formatters import silent  #18 (line in Coconut source)
from prelude.Test.Hspec.Core.Runner import defaultConfig  #19 (line in Coconut source)
from prelude.Test.Hspec.Core.Runner import runSpec  #19 (line in Coconut source)
from prelude.Test.Hspec.Wai import ResponseMatcher  #20 (line in Coconut source)
from prelude.Test.Hspec.Wai import WaiSession  #20 (line in Coconut source)
from prelude.Test.Hspec.Wai import runWaiSession  #20 (line in Coconut source)
from prelude.Test.Hspec.Wai import shouldRespondWith  #20 (line in Coconut source)
import prelude.Web.Scotty as S  #21 (line in Coconut source)
import prelude.Web.Scotty.Cookie as C  #22 (line in Coconut source)
from prelude.Web.Scotty import Session  #23 (line in Coconut source)
from prelude.Web.Scotty import ActionM  #24 (line in Coconut source)
from prelude.Web.Scotty import ScottyM  #24 (line in Coconut source)
from prelude.base.classes import liftIO  #25 (line in Coconut source)
from prelude.base.do_notation import do  #26 (line in Coconut source)
from prelude.tests.helpers import raised  #27 (line in Coconut source)


class Point(_coconut.typing.NamedTuple("Point", [("x", 'int'), ("y", 'int')])):  #30 (line in Coconut source)
    __slots__ = ()  #30 (line in Coconut source)
    _coconut_is_data = True  #30 (line in Coconut source)
    __match_args__ = ('x', 'y')  #30 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #30 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #30 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #30 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #30 (line in Coconut source)
    def __eq__(self, other):  #30 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #30 (line in Coconut source)
    def __hash__(self):  #30 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #30 (line in Coconut source)
    if not TYPE_CHECKING:  #30 (line in Coconut source)
        x: int  #30 (line in Coconut source)
        y: int  #30 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #30 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #30 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #30 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #30 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #30 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (x, y,) = _coconut.data_field_getters(2)  #30 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #30 (line in Coconut source)

    @staticmethod  #31 (line in Coconut source)
    @_coconut_tco  #32 (line in Coconut source)
    def __parseParam__(s: str) -> T.Any:  #32 (line in Coconut source)
        parts = s.split(",")  #33 (line in Coconut source)
        if len(parts) == 2:  #34 (line in Coconut source)
            return _coconut_tail_call_of(Right)(Point(*map(int, parts)))  #34 (line in Coconut source)
        return _coconut_tail_call_of(Left)("not a point")  #34 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('x', 'y'))  #34 (line in Coconut source)

class User(_coconut.typing.NamedTuple("User", [("name", 'str'), ("age", 'int')])):  #37 (line in Coconut source)
    __slots__ = ()  #37 (line in Coconut source)
    _coconut_is_data = True  #37 (line in Coconut source)
    __match_args__ = ('name', 'age')  #37 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #37 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #37 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #37 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #37 (line in Coconut source)
    def __eq__(self, other):  #37 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #37 (line in Coconut source)
    def __hash__(self):  #37 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #37 (line in Coconut source)
    if not TYPE_CHECKING:  #37 (line in Coconut source)
        name: str  #37 (line in Coconut source)
        age: int  #37 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #37 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #37 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #37 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #37 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #37 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name, age,) = _coconut.data_field_getters(2)  #37 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #37 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name', 'age'))  #37 (line in Coconut source)


@do  #40 (line in Coconut source)
async def _add() -> ActionM[Unit]:  #41 (line in Coconut source)
    x = await S.pathParam("x", int)  #42 (line in Coconut source)
    y = await S.pathParam("y", int)  #43 (line in Coconut source)
    return S.json({"sum": x + y})  #44 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_add)  #40 (line in Coconut source)


@do  #47 (line in Coconut source)
async def _visits() -> ActionM[Unit]:  #48 (line in Coconut source)
    seen = await C.getCookie("visits")  #49 (line in Coconut source)
    n = maybe(0, int, seen) + 1  #50 (line in Coconut source)
    await C.setSimpleCookie("visits", str(n))  #51 (line in Coconut source)
    return S.text(str(n))  #52 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_visits)  #47 (line in Coconut source)


@do  #55 (line in Coconut source)
async def _create() -> ActionM[Unit]:  #56 (line in Coconut source)
    user: User = await S.jsonData(User)  #57 (line in Coconut source)
    await S.status(status201)  #58 (line in Coconut source)
    return S.json(user._replace(age=user.age + 1))  #59 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_create)  #55 (line in Coconut source)


@do  #62 (line in Coconut source)
async def _upload() -> ActionM[Unit]:  #63 (line in Coconut source)
    fields = await S.formParams  #64 (line in Coconut source)
    sent = await S.files  #65 (line in Coconut source)
    return S.text(show((fields, [(name, info.fileName, info.fileContent) for name, info in sent])))  #66 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_upload)  #62 (line in Coconut source)


@do  #69 (line in Coconut source)
async def _headers() -> ActionM[Unit]:  #70 (line in Coconut source)
    given = await S.header("X-Given")  #71 (line in Coconut source)
    await S.setHeader("X-A", "1")  #72 (line in Coconut source)
    await S.addHeader("X-B", "1")  #73 (line in Coconut source)
    await S.addHeader("X-B", "2")  #74 (line in Coconut source)
    await S.setHeader("X-A", "2")  #75 (line in Coconut source)
    await S.setHeader("Content-Type", "text/other")  #76 (line in Coconut source)
    await S.text(show(given))  #77 (line in Coconut source)
    code = await S.getResponseStatus  #78 (line in Coconut source)
    found = await S.getResponseHeaders  #79 (line in Coconut source)
    return S.setHeader("X-Count", f"{code.statusCode} {len(found)}")  #80 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_headers)  #69 (line in Coconut source)


@do  #83 (line in Coconut source)
async def _routes() -> ScottyM[Unit]:  #84 (line in Coconut source)
    await S.middleware(addHeaders([("X-Outer", "1"),]))  #85 (line in Coconut source)
    await S.get("/", S.html("<h1>Hello!</h1>"))  #86 (line in Coconut source)
    await S.get("/hello/:name", (bind)(S.pathParam("name"), (lambda name: S.text(f"Hello, {name}!"))))  #87 (line in Coconut source)
    await S.get("/add/:x/:y", _add())  #88 (line in Coconut source)
    await S.get("/add/:x/:y", S.text("not numbers"))  #89 (line in Coconut source)
    await S.get("/visits", _visits())  #90 (line in Coconut source)
    await S.get("/forget", C.deleteCookie("visits"))  #91 (line in Coconut source)
    _coconut_type_expr_0 = lambda: not TYPE_CHECKING and _coconut.typing.Sequence[int]  #92 (line in Coconut source)
    await S.get("/ints", (bind)(S.queryParam("n", _coconut.Annotated['_coconut.typing.Sequence[int]', _coconut_type_expr_0]), S.json))  #92 (line in Coconut source)
    await S.get("/maybe", (bind)(S.queryParamMaybe("n", int), (lambda n: S.text(show(n)))))  #93 (line in Coconut source)
    await S.get("/point/:p", (bind)(S.pathParam("p", Point), (lambda p: S.text(show(p.x + p.y)))))  #94 (line in Coconut source)
    await S.post("/users", _create())  #95 (line in Coconut source)
    await S.post("/upload", _upload())  #96 (line in Coconut source)
    await S.post("/form", (bind)(S.formParam("a"), S.text))  #97 (line in Coconut source)
    await S.post("/user", (bind)(S.formData(User), (lambda user: S.text(show(user)))))  #98 (line in Coconut source)
    await S.post("/body", (bind)((bind)(S.body, (lambda _: S.body)), S.raw))  #99 (line in Coconut source)
    await S.get("/go", (bind)(S.redirect("/"), (lambda _: S.text("never"))))  #100 (line in Coconut source)
    await S.get("/moved", S.redirect301("/new"))  #101 (line in Coconut source)
    await S.get("/finish", (bind)((bind)(S.text("before"), (lambda _: S.finish)), (lambda _: S.text("after"))))  #102 (line in Coconut source)
    await S.get("/forbidden", S.raiseStatus(status403, "No."))  #103 (line in Coconut source)
    await S.get("/oops", S.raise_("oops"))  #104 (line in Coconut source)
    @_coconut_tco  #105 (line in Coconut source)
    def _coconut_lambda_0(e: ValueError):  #105 (line in Coconut source)
        return _coconut_tail_call_of(S.text)("caught")  #105 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_0, None, lambda: {"ValueError": lambda: ValueError})  #105 (line in Coconut source)



    await S.get("/caught", S.catch(liftIO(IO(lambda: int("x"))), _coconut_lambda_0))  #105 (line in Coconut source)
    await S.get("/unhandled", liftIO(IO(lambda: int("x"))))  #106 (line in Coconut source)
    await S.get("/headers", _headers())  #107 (line in Coconut source)
    await S.get(S.regex("^/f(.*)r$"), (bind)(S.pathParam("1"), S.text))  #108 (line in Coconut source)
    await S.get(S.literal("/:literal"), S.text("literal"))  #109 (line in Coconut source)
    await S.get(S.function(lambda req: Just([("method", req.requestMethod.decode()),]) if req.pathInfo == ["fn",] else nothing), (  #110 (line in Coconut source)
        (bind)(S.pathParam("method"), S.text)))  #111 (line in Coconut source)
    await S.get("/stream", S.stream(lambda write, _flush: mapM_(lambda n: write(b"%d" % n), range(3))))  #113 (line in Coconut source)
    await S.get("/nested", S.nested(lambda _req, respond: respond(responseLBS(status400, [], b"nested"))))  #114 (line in Coconut source)
    await S.matchAny("/any", (bind)(S.request, (lambda req: S.text(req.requestMethod.decode()))))  #115 (line in Coconut source)
    @_coconut_tco  #116 (line in Coconut source)
    def _coconut_lambda_1(e: ValueError):  #116 (line in Coconut source)
        return _coconut_tail_call_of(S.text)("handled")  #116 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_1, None, lambda: {"ValueError": lambda: ValueError})  #116 (line in Coconut source)



    await S.defaultHandler(Handler(_coconut_lambda_1))  #116 (line in Coconut source)
    await S.get("/handled", liftIO(IO(lambda: int("x"))))  #117 (line in Coconut source)
    await S.setMaxRequestBodySize(1)  #118 (line in Coconut source)
    await S.post("/small", (bind)(S.body, S.raw))  #119 (line in Coconut source)
    return S.notFound(S.text("nothing here"))  #120 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_routes)  #83 (line in Coconut source)


_app = S.scottyApp(_routes())  #123 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #126 (line in Coconut source)

@_coconut_tco  #126 (line in Coconut source)
def _run(session: WaiSession[Unit, _coconut_typevar_A_0]) -> _coconut_typevar_A_0:  #126 (line in Coconut source)
    return _coconut_tail_call_of(unIO)((bind)(_app, _coconut_partial(runWaiSession, session)))  #126 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_run)  #126 (line in Coconut source)


def _check(session: WaiSession[Unit, SResponse], matcher: T.Any) -> None:  #129 (line in Coconut source)
    assert _run((shouldRespondWith)(session, matcher)) == ()  #130 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_check)  #129 (line in Coconut source)


_text = ("Content-Type", "text/plain; charset=utf-8")  #133 (line in Coconut source)


@pytest.mark.parametrize("path, matcher", [  #136 (line in Coconut source)
    ("/", ResponseMatcher(200, [("Content-Type", "text/html; charset=utf-8"), ("X-Outer", "1")], "<h1>Hello!</h1>")),  #137 (line in Coconut source)
    ("/hello/Ann%20B", ResponseMatcher(200, [_text,], "Hello, Ann B!")),  #138 (line in Coconut source)
    ("//hello/Ann/", "Hello, Ann!"),  #139 (line in Coconut source)
    ("/hello", 404),  #140 (line in Coconut source)
    ("/hello/a/b", 404), (  #141 (line in Coconut source)
        "/add/1/-2",  #143 (line in Coconut source)
        ResponseMatcher(200, [("Content-Type", "application/json; charset=utf-8"),], W.jsonBody({"sum": -1}))),  #144 (line in Coconut source)
    ("/add/1/a", "not numbers"),  #146 (line in Coconut source)
    ("/ints?n=1,2", "[1,2]"),  #147 (line in Coconut source)
    ("/ints?n=1,a", ResponseMatcher(400, [], "Failed to parse parameter n 1,a : readEither: no parse")),  #148 (line in Coconut source)
    ("/ints", ResponseMatcher(400, [], "Query parameter n not found")),  #149 (line in Coconut source)
    ("/maybe?n=1", "Just 1"),  #150 (line in Coconut source)
    ("/maybe?n=a", "Nothing"),  #151 (line in Coconut source)
    ("/maybe", "Nothing"),  #152 (line in Coconut source)
    ("/point/1,2", "3"),  #153 (line in Coconut source)
    ("/point/1", 404),  #154 (line in Coconut source)
    ("/go", ResponseMatcher(302, [("Location", "/"),], "")),  #155 (line in Coconut source)
    ("/moved", ResponseMatcher(301, [("Location", "/new"),], "")),  #156 (line in Coconut source)
    ("/finish", "before"),  #157 (line in Coconut source)
    ("/forbidden", ResponseMatcher(403, [], "<h1>403 Forbidden</h1>No.")),  #158 (line in Coconut source)
    ("/oops", ResponseMatcher(500, [], "<h1>500 Internal Server Error</h1>oops")),  #159 (line in Coconut source)
    ("/caught", "caught"),  #160 (line in Coconut source)
    ("/unhandled", ResponseMatcher(500, [], "")),  #161 (line in Coconut source)
    ("/handled", "handled"),  #162 (line in Coconut source)
    ("/headers", ResponseMatcher(200, [  #163 (line in Coconut source)
        ("X-A", "2"), ("X-B", "1"), ("X-B", "2"), ("Content-Type", "text/other"), ("X-Count", "200 4")]  #164 (line in Coconut source)
    , "Nothing")),  #165 (line in Coconut source)
    ("/foo/bar", "oo/ba"),  #166 (line in Coconut source)
    ("/:literal", "literal"),  #167 (line in Coconut source)
    ("/fn", "GET"),  #168 (line in Coconut source)
    ("/stream", "012"),  #169 (line in Coconut source)
    ("/nested", ResponseMatcher(400, [], "nested")),  #170 (line in Coconut source)
    ("/any", "GET"),  #171 (line in Coconut source)
    ("/nope", ResponseMatcher(404, [_text,], "nothing here"))])  #172 (line in Coconut source)
def test_get(path: str, matcher: T.Any, capsys: T.Any) -> None:  #174 (line in Coconut source)
    _check(W.get(path), matcher)  #175 (line in Coconut source)
# (what's unhandled is reported)
    assert ("ValueError" in capsys.readouterr().err) == (path == "/unhandled")  #177 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_get)  #136 (line in Coconut source)


def test_bodies() -> None:  #180 (line in Coconut source)
    _check(  #181 (line in Coconut source)
        W.post("/users", '{"name": "Ann", "age": 3}'), ResponseMatcher(201, [], W.jsonBody({"name": "Ann", "age": 4})))  #182 (line in Coconut source)
    _check(W.post("/users", '{"name": "Ann"}'), 422)  #184 (line in Coconut source)
    _check(W.post("/users", "{"), 400)  #185 (line in Coconut source)
    _check(W.post("/users", ""), ResponseMatcher(400, [], "jsonData: malformed\nBody: \nError: no data\n"))  #186 (line in Coconut source)
    _check(W.post("/body", "twice"), "twice")  #187 (line in Coconut source)
    _check(W.postHtmlForm("/user", [("age", "3"), ("name", "Ann")]), 'User "Ann" 3')  #188 (line in Coconut source)
    _check(W.postHtmlForm("/user", [("age", "3"),]), ResponseMatcher(  #189 (line in Coconut source)
        400, [], 'formData: malformed\nError: Could not find key "name"\n'))  #190 (line in Coconut source)
    _check(W.postHtmlForm("/form", [("a", "x y&\n"),]), "x y&\r\n")  #192 (line in Coconut source)
    _check(W.postHtmlForm("/form", []), ResponseMatcher(400, [], "Form field a not found"))  #193 (line in Coconut source)
    _check(W.post("/small", "a" * 1024), "a" * 1024)  #194 (line in Coconut source)
    _check(W.post("/small", "a" * 1025), ResponseMatcher(413, [], "Request body is too large"))  #195 (line in Coconut source)
    _check(W.put("/any", ""), "PUT")  #196 (line in Coconut source)
    _check(W.patch("/any", ""), "PATCH")  #197 (line in Coconut source)
    _check(W.delete("/any"), "DELETE")  #198 (line in Coconut source)
    _check(W.options("/any"), "OPTIONS")  #199 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_bodies)  #180 (line in Coconut source)


def test_upload() -> None:  #202 (line in Coconut source)
    form = "\r\n".join([  #203 (line in Coconut source)
        "--X", 'Content-Disposition: form-data; name="a"', "", "é", "--X",  #204 (line in Coconut source)
        'Content-Disposition: form-data; name="f"; filename="f.txt"', "", "contents", "--X--", ""])  #205 (line in Coconut source)
    sent = lambda path: W.request("POST", path, [("Content-Type", "multipart/form-data; boundary=X"),], form)  #207 (line in Coconut source)
    _check(sent("/upload"), ResponseMatcher(200, [], show(([("a", "é"),], [("f", b"f.txt", b"contents"),]))))  #208 (line in Coconut source)
    seen = unIO(newIORef([]))  #209 (line in Coconut source)
    use = lambda _fields, sent_files: liftIO(modifyIORef(seen, (_coconut_complex_partial(_coconut.operator.add, {1: [_read(info.fileContent) for _, info in sent_files]}, 2, ()))))  #210 (line in Coconut source)
    app = S.scottyApp(S.post("/", S.filesOpts(defaultParseRequestBodyOptions, use)))  #211 (line in Coconut source)
    assert unIO((bind)(app, _coconut_partial(runWaiSession, sent("/")))).simpleStatus == status200  #212 (line in Coconut source)
    assert unIO(readIORef(seen)) == ["contents",]  #213 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_upload)  #202 (line in Coconut source)


def _read(path: str) -> str:  #216 (line in Coconut source)
    with open(path) as f:  #217 (line in Coconut source)
        return f.read()  #218 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_read)  #216 (line in Coconut source)


def test_cookies() -> None:  #221 (line in Coconut source)
    @do  #222 (line in Coconut source)
    async def session() -> WaiSession[Unit, T.Any]:  #223 (line in Coconut source)
        first = await W.get("/visits")  #224 (line in Coconut source)
        second = await W.get("/visits")  #225 (line in Coconut source)
        await W.get("/forget")  #226 (line in Coconut source)
        third = await W.get("/visits")  #227 (line in Coconut source)
        return pure([res.simpleBody for res in [first, second, third]])  #228 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(session, None, lambda: {"WaiSession": lambda: WaiSession, "Unit": lambda: Unit, "T": lambda: T})  #222 (line in Coconut source)


    assert _run(session()) == [b"1", b"2", b"1"]  #230 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_cookies)  #221 (line in Coconut source)


def test_sessions() -> None:  #233 (line in Coconut source)
    jar: Session.SessionJar[str] = unIO(Session.createSessionJar())  #234 (line in Coconut source)
    shown = (bind)(Session.readUserSession(jar), (lambda found: S.text(show(found))))  #235 (line in Coconut source)
    app = S.scottyApp(  #236 (line in Coconut source)
        (seqM)(  #239 (line in Coconut source)
        (seqM)(  #238 (line in Coconut source)
        S.get("/in/:seconds", (bind)(S.pathParam("seconds", int), (lambda n: Session.createUserSession(jar, Just(n), "Ann")))),  #237 (line in Coconut source)
        S.get("/", shown)),  #238 (line in Coconut source)
        S.get(  #239 (line in Coconut source)
            "/out",  #240 (line in Coconut source)
            (bind)(Session.getUserSession(jar), _coconut_lambda_partial(either,  #241 (line in Coconut source)
                const(S.text("?")), lambda sess: Session.deleteSession(jar, sess.sessId))))))  #242 (line in Coconut source)

    @do  #247 (line in Coconut source)
    async def visit() -> WaiSession[Unit, T.Any]:  #248 (line in Coconut source)
        before = await W.get("/")  #249 (line in Coconut source)
        entered = await W.get("/in/100")  #250 (line in Coconut source)
        during = await W.get("/")  #251 (line in Coconut source)
        await W.get("/out")  #252 (line in Coconut source)
        after = await W.get("/")  #253 (line in Coconut source)
        await W.get("/in/0")  #254 (line in Coconut source)
        expired = await W.get("/")  #255 (line in Coconut source)
        cookie = dict(entered.simpleHeaders)[hSetCookie]  #256 (line in Coconut source)
        assert cookie.startswith(b"sess_id=") and cookie.endswith(b"; Path=/; HttpOnly; SameSite=Lax")  #257 (line in Coconut source)
        return pure([res.simpleBody for res in [before, during, after, expired]])  #258 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(visit, None, lambda: {"WaiSession": lambda: WaiSession, "Unit": lambda: Unit, "T": lambda: T})  #247 (line in Coconut source)


    seen = unIO((bind)(app, _coconut_partial(runWaiSession, visit())))  #260 (line in Coconut source)
    assert seen[:3] == [b"Left SessionNotFound", b'Right "Ann"', b"Left SessionNotFound"]  #261 (line in Coconut source)
    assert seen[3] == b"Left SessionExpired", _coconut_assert_msg('seen[3] == b"Left SessionExpired"', 'seen[3]', seen[3])  #262 (line in Coconut source)
# (others that have expired are dropped)
    first = unIO(Session.createSession(jar, Just(0), "Bo"))  #264 (line in Coconut source)
    second = unIO(Session.createSession(jar, nothing, "Cy"))  #265 (line in Coconut source)
    assert set(unIO(readTVarIO(jar))) == {second.sessId} != {first.sessId}  #266 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_sessions)  #233 (line in Coconut source)


def test_annotate() -> None:  #269 (line in Coconut source)
    failure = raised(lambda: _run(W.annotate("at home", (shouldRespondWith)(W.get("/"), 404))))  #270 (line in Coconut source)
    assert str(failure).startswith("at home\nstatus mismatch:")  #271 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_annotate)  #269 (line in Coconut source)


def test_header_param() -> None:  #274 (line in Coconut source)
    _check(W.request("GET", "/headers", [("X-Given", "x"),], ""), 'Just "x"')  #275 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_header_param)  #274 (line in Coconut source)


def test_parse_param() -> None:  #278 (line in Coconut source)
    parse = lambda tp, s: either(const(None), ident, S.parseParam(tp, s))  #279 (line in Coconut source)
    _coconut_type_expr_1 = lambda: not TYPE_CHECKING and _coconut.typing.Sequence[int]  #280 (line in Coconut source)
    assert [parse(tp, s) for tp, s in [  #280 (line in Coconut source)
        (str, "a"),  #281 (line in Coconut source)
        (bytes, "é"),  #282 (line in Coconut source)
        (bool, "True"),  #283 (line in Coconut source)
        (bool, "x"),  #284 (line in Coconut source)
        (int, "1_0"),  #285 (line in Coconut source)
        (int, " 1"),  #286 (line in Coconut source)
        (float, "1.5"),  #287 (line in Coconut source)
        (float, "nan"),  #288 (line in Coconut source)
        (_coconut.Annotated['_coconut.typing.Sequence[int]', _coconut_type_expr_1], "1,2")  #289 (line in Coconut source)
        ]] == ["a", "é".encode(), True, None, None, None, 1.5, None, [1, 2]]  #290 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_parse_param)  #278 (line in Coconut source)


def test_mismatch_and_errors() -> None:  #293 (line in Coconut source)
    failure = raised(lambda: _run((shouldRespondWith)(W.get("/"), ResponseMatcher(201, [("X-A", "b"),], "no"))))  #294 (line in Coconut source)
    assert str(failure) == "\n".join([  #295 (line in Coconut source)
        "status mismatch:",  #296 (line in Coconut source)
        "  expected: 201",  #297 (line in Coconut source)
        "  but got:  200",  #298 (line in Coconut source)
        "missing header:",  #299 (line in Coconut source)
        "  X-A: b",  #300 (line in Coconut source)
        "the actual headers were:",  #301 (line in Coconut source)
        "  X-Outer: 1",  #302 (line in Coconut source)
        "  Content-Type: text/html; charset=utf-8",  #303 (line in Coconut source)
        "body mismatch:",  #304 (line in Coconut source)
        "  expected: no",  #305 (line in Coconut source)
        "  but got:  <h1>Hello!</h1>",  #306 (line in Coconut source)
        ""])  #307 (line in Coconut source)
    assert (isinstance)(raised(lambda: S.setMaxRequestBodySize(0)), ValueError)  #309 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_mismatch_and_errors)  #293 (line in Coconut source)


def test_in_a_spec() -> None:  #312 (line in Coconut source)
    spec = W.withState(fmap(lambda app: ("state", app), _app),  #313 (line in Coconut source)
        H.it("works", (shouldRespondWith)(W.get("/"), 200)),  #314 (line in Coconut source)
        H.it("has a state", (bind)(W.getState, (lambda state: liftIO(H.shouldBe(state, "state"))))),  #315 (line in Coconut source)
        H.it("fails", (shouldRespondWith)(W.get("/"), 404)),  #316 (line in Coconut source)
        H.it("isn't done", W.pending))  #317 (line in Coconut source)
    summary = unIO(runSpec(spec, defaultConfig._replace(configFormatter=Just(silent))))  #319 (line in Coconut source)
    assert (summary.summaryExamples, summary.summaryFailures) == (4, 1)  #320 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_in_a_spec)  #312 (line in Coconut source)


def test_wai_app() -> None:  #323 (line in Coconut source)
    assert _run(W.getApp) is not None and defaultRequest.pathInfo == []  #324 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_wai_app)  #323 (line in Coconut source)
