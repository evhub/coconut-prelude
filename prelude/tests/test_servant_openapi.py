#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x557dfad1

# Compiled with Coconut version 3.4.0-post_dev39
# This file was compiled from ../../prelude-source/tests/test_servant_openapi.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Tests for Servant.OpenApi (the servant-openapi3 package), with its tests' documents."""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev39', '39', True)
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



import json  #3 (line in Coconut source)
if TYPE_CHECKING:  #4 (line in Coconut source)
    import typing as T  #4 (line in Coconut source)
else:  #4 (line in Coconut source)
    try:  #4 (line in Coconut source)
        T = _coconut.typing  #4 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #4 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #4 (line in Coconut source)

from prelude import instance  #6 (line in Coconut source)
from prelude import Just  #6 (line in Coconut source)
from prelude import Maybe  #6 (line in Coconut source)
from prelude.base.io import unIO  #7 (line in Coconut source)
import prelude.Data.Aeson as A  #8 (line in Coconut source)
from prelude.Data.Int import Int64  #9 (line in Coconut source)
from prelude.Data.OpenApi import applyTagsFor  #10 (line in Coconut source)
from prelude.Data.OpenApi import fromAesonOptions  #10 (line in Coconut source)
from prelude.Data.OpenApi import genericDeclareNamedSchema  #10 (line in Coconut source)
from prelude.Data.OpenApi import Info  #10 (line in Coconut source)
from prelude.Data.OpenApi import OpenApi  #10 (line in Coconut source)
from prelude.Data.OpenApi import OpenApiObject  #10 (line in Coconut source)
from prelude.Data.OpenApi import Param  #10 (line in Coconut source)
from prelude.Data.OpenApi import ParamQuery  #10 (line in Coconut source)
from prelude.Data.OpenApi import Schema  #10 (line in Coconut source)
from prelude.Data.OpenApi import Server  #10 (line in Coconut source)
from prelude.Data.OpenApi import Tag  #10 (line in Coconut source)
from prelude.Data.OpenApi import toSchema  #10 (line in Coconut source)
from prelude.Data.OpenApi import validateJSON  #10 (line in Coconut source)
from prelude.Data.Time import UTCTime  #25 (line in Coconut source)
from prelude.Network.HTTP.Types.Method import DELETE  #26 (line in Coconut source)
from prelude.Network.HTTP.Types.Method import GET  #26 (line in Coconut source)
from prelude.Network.HTTP.Types.Method import POST  #26 (line in Coconut source)
from prelude.Servant import BasicAuth  #27 (line in Coconut source)
from prelude.Servant import Capture  #27 (line in Coconut source)
from prelude.Servant import Capture_  #27 (line in Coconut source)
from prelude.Servant import CaptureAll  #27 (line in Coconut source)
from prelude.Servant import Combinator  #27 (line in Coconut source)
from prelude.Servant import Description  #27 (line in Coconut source)
from prelude.Servant import Get  #27 (line in Coconut source)
from prelude.Servant import Header  #27 (line in Coconut source)
from prelude.Servant import HttpVersion  #27 (line in Coconut source)
from prelude.Servant import JSON  #27 (line in Coconut source)
from prelude.Servant import NoContent  #27 (line in Coconut source)
from prelude.Servant import NoContentVerb  #27 (line in Coconut source)
from prelude.Servant import OperationId  #27 (line in Coconut source)
from prelude.Servant import PlainText  #27 (line in Coconut source)
from prelude.Servant import Post  #27 (line in Coconut source)
from prelude.Servant import Put  #27 (line in Coconut source)
from prelude.Servant import QueryFlag  #27 (line in Coconut source)
from prelude.Servant import QueryParam  #27 (line in Coconut source)
from prelude.Servant import QueryParam_  #27 (line in Coconut source)
from prelude.Servant import QueryParams  #27 (line in Coconut source)
from prelude.Servant import Raw  #27 (line in Coconut source)
from prelude.Servant import ReqBody  #27 (line in Coconut source)
from prelude.Servant import Required  #27 (line in Coconut source)
from prelude.Servant import Summary  #27 (line in Coconut source)
from prelude.Servant import UVerb  #27 (line in Coconut source)
from prelude.Servant import WithHeaders  #27 (line in Coconut source)
from prelude.Servant.OpenApi import addParam  #55 (line in Coconut source)
from prelude.Servant.OpenApi import bodyTypes  #55 (line in Coconut source)
from prelude.Servant.OpenApi import subOperations  #55 (line in Coconut source)
from prelude.Servant.OpenApi import toOpenApi  #55 (line in Coconut source)
from prelude.Servant.OpenApi import validateEveryToJSON  #55 (line in Coconut source)
from prelude.Test.Hspec import Spec  #62 (line in Coconut source)
from prelude.Test.Hspec.Core.Runner import defaultConfig  #63 (line in Coconut source)
from prelude.Test.Hspec.Core.Runner import runSpec  #63 (line in Coconut source)
from prelude.tests.helpers import raised  #64 (line in Coconut source)


@_coconut_tco  #67 (line in Coconut source)
def as_json(x: T.Any) -> T.Any:  #67 (line in Coconut source)
    return _coconut_tail_call_of(json.loads)(A.encode(x))  #67 (line in Coconut source)


# The APIs of servant-openapi3's tests:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(as_json)  #67 (line in Coconut source)


class Todo(_coconut.typing.NamedTuple("Todo", [("created", 'UTCTime'), ("title", 'str'), ("summary", 'Maybe[str]')])):  #73 (line in Coconut source)
    __slots__ = ()  #73 (line in Coconut source)
    _coconut_is_data = True  #73 (line in Coconut source)
    __match_args__ = ('created', 'title', 'summary')  #73 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #73 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #73 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #73 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #73 (line in Coconut source)
    def __eq__(self, other):  #73 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #73 (line in Coconut source)
    def __hash__(self):  #73 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #73 (line in Coconut source)
    if not TYPE_CHECKING:  #73 (line in Coconut source)
        created: UTCTime  #73 (line in Coconut source)
        title: str  #73 (line in Coconut source)
        summary: Maybe[str]  #73 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #73 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #73 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #73 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #73 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #73 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (created, title, summary,) = _coconut.data_field_getters(3)  #73 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #73 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('created', 'title', 'summary'))  #73 (line in Coconut source)


todo = {  #76 (line in Coconut source)
    "openapi": "3.0.0",  #77 (line in Coconut source)
    "info": {"version": "", "title": ""},  #78 (line in Coconut source)
    "components": {  #79 (line in Coconut source)
        "schemas": {  #80 (line in Coconut source)
            "Todo": {  #81 (line in Coconut source)
                "required": ["created", "title"],  #82 (line in Coconut source)
                "type": "object",  #83 (line in Coconut source)
                "properties": {  #84 (line in Coconut source)
                    "summary": {"type": "string"},  #85 (line in Coconut source)
                    "created": {"$ref": "#/components/schemas/UTCTime"},  #86 (line in Coconut source)
                    "title": {"type": "string"}}},  #87 (line in Coconut source)
            "UTCTime": {  #90 (line in Coconut source)
                "example": "2016-07-22T00:00:00Z",  #91 (line in Coconut source)
                "format": "yyyy-mm-ddThh:MM:ssZ",  #92 (line in Coconut source)
                "type": "string"}}},  #93 (line in Coconut source)
    "paths": {  #97 (line in Coconut source)
        "/todo/{id}": {  #98 (line in Coconut source)
            "get": {  #99 (line in Coconut source)
                "responses": {  #100 (line in Coconut source)
                    "404": {"description": "`id` not found"},  #101 (line in Coconut source)
                    "200": {  #102 (line in Coconut source)
                        "content": {  #103 (line in Coconut source)
                            "application/json": {  #104 (line in Coconut source)
                                "schema": {"$ref": "#/components/schemas/Todo"}}},  #105 (line in Coconut source)
                        "description": ""}},  #108 (line in Coconut source)
                "parameters": [{  #111 (line in Coconut source)
                        "required": True,  #113 (line in Coconut source)
                        "schema": {"type": "string"},  #114 (line in Coconut source)
                        "in": "path",  #115 (line in Coconut source)
                        "name": "id"},]}}}}  #116 (line in Coconut source)


def test_todo() -> None:  #125 (line in Coconut source)
    assert as_json(toOpenApi("todo" / Capture("id", str) / Get([JSON,], Todo))) == todo  #126 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_todo)  #125 (line in Coconut source)


lower = A.defaultOptions._replace(  #129 (line in Coconut source)
    fieldLabelModifier=_coconut_base_compose(((lambda _coconut_obj: _coconut_obj.removeprefix("summary")) if TYPE_CHECKING else _coconut.operator.methodcaller("removeprefix", "summary")), (((lambda _coconut_obj: _coconut_obj.lower()) if TYPE_CHECKING else _coconut.operator.methodcaller("lower")), 0, False)))  #130 (line in Coconut source)


@A.deriveJSON(lower)  #134 (line in Coconut source)
class UserSummary(_coconut.typing.NamedTuple("UserSummary", [("summaryUsername", 'str'), ("summaryUserid", 'Int64')])):  #135 (line in Coconut source)
    __slots__ = ()  #135 (line in Coconut source)
    _coconut_is_data = True  #135 (line in Coconut source)
    __match_args__ = ('summaryUsername', 'summaryUserid')  #135 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #135 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #135 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #135 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #135 (line in Coconut source)
    def __eq__(self, other):  #135 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #135 (line in Coconut source)
    def __hash__(self):  #135 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #135 (line in Coconut source)
    if not TYPE_CHECKING:  #135 (line in Coconut source)
        summaryUsername: str  #135 (line in Coconut source)
        summaryUserid: Int64  #135 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #135 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #135 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #135 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #135 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #135 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (summaryUsername, summaryUserid,) = _coconut.data_field_getters(2)  #135 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #135 (line in Coconut source)

    @classmethod  #136 (line in Coconut source)
    def __declareNamedSchema__(cls) -> T.Any:  #137 (line in Coconut source)
        return (fmap)(  #137 (line in Coconut source)
            lambda named: named._replace(  #138 (line in Coconut source)
                schema=named.schema._replace(example=cls("JohnDoe", Int64(123)))),  #139 (line in Coconut source)
            genericDeclareNamedSchema(fromAesonOptions(lower), cls))  #137 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('summaryUsername', 'summaryUserid'))  #137 (line in Coconut source)

class UserDetailed(_coconut.typing.NamedTuple("UserDetailed", [("username", 'str'), ("userid", 'Int64'), ("groups", '_coconut.typing.Sequence[str]')])):  #144 (line in Coconut source)
    __slots__ = ()  #144 (line in Coconut source)
    _coconut_is_data = True  #144 (line in Coconut source)
    __match_args__ = ('username', 'userid', 'groups')  #144 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #144 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #144 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #144 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #144 (line in Coconut source)
    def __eq__(self, other):  #144 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #144 (line in Coconut source)
    def __hash__(self):  #144 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #144 (line in Coconut source)
    if not TYPE_CHECKING:  #144 (line in Coconut source)
        username: str  #144 (line in Coconut source)
        userid: Int64  #144 (line in Coconut source)
        groups: _coconut.typing.Sequence[str]  #144 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #144 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #144 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #144 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #144 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #144 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (username, userid, groups,) = _coconut.data_field_getters(3)  #144 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #144 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('username', 'userid', 'groups'))  #144 (line in Coconut source)


class Package(_coconut.typing.NamedTuple("Package", [("packageName", 'str')])):  #147 (line in Coconut source)
    __slots__ = ()  #147 (line in Coconut source)
    _coconut_is_data = True  #147 (line in Coconut source)
    __match_args__ = ('packageName',)  #147 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #147 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #147 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #147 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #147 (line in Coconut source)
    def __eq__(self, other):  #147 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #147 (line in Coconut source)
    def __hash__(self):  #147 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #147 (line in Coconut source)
    if not TYPE_CHECKING:  #147 (line in Coconut source)
        packageName: str  #147 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #147 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #147 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #147 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #147 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #147 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (packageName,) = _coconut.data_field_getters(1)  #147 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #147 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('packageName',))  #147 (line in Coconut source)


hackage = {  #150 (line in Coconut source)
    "openapi": "3.0.0",  #151 (line in Coconut source)
    "servers": [{"url": "https://hackage.haskell.org"},],  #152 (line in Coconut source)
    "components": {  #153 (line in Coconut source)
        "schemas": {  #154 (line in Coconut source)
            "UserDetailed": {  #155 (line in Coconut source)
                "required": ["username", "userid", "groups"],  #156 (line in Coconut source)
                "type": "object",  #157 (line in Coconut source)
                "properties": {  #158 (line in Coconut source)
                    "groups": {"items": {"type": "string"}, "type": "array"},  #159 (line in Coconut source)
                    "username": {"type": "string"},  #160 (line in Coconut source)
                    "userid": {  #161 (line in Coconut source)
                        "maximum": 9223372036854775807,  #162 (line in Coconut source)
                        "format": "int64",  #163 (line in Coconut source)
                        "minimum": -9223372036854775808,  #164 (line in Coconut source)
                        "type": "integer"}}},  #165 (line in Coconut source)
            "Package": {  #169 (line in Coconut source)
                "required": ["packageName",],  #170 (line in Coconut source)
                "type": "object",  #171 (line in Coconut source)
                "properties": {"packageName": {"type": "string"}}},  #172 (line in Coconut source)
            "UserSummary": {  #174 (line in Coconut source)
                "example": {"username": "JohnDoe", "userid": 123},  #175 (line in Coconut source)
                "required": ["username", "userid"],  #176 (line in Coconut source)
                "type": "object",  #177 (line in Coconut source)
                "properties": {  #178 (line in Coconut source)
                    "username": {"type": "string"},  #179 (line in Coconut source)
                    "userid": {  #180 (line in Coconut source)
                        "maximum": 9223372036854775807,  #181 (line in Coconut source)
                        "format": "int64",  #182 (line in Coconut source)
                        "minimum": -9223372036854775808,  #183 (line in Coconut source)
                        "type": "integer"}}}}},  #184 (line in Coconut source)
    "info": {"version": "", "title": ""},  #190 (line in Coconut source)
    "paths": {  #191 (line in Coconut source)
        "/users": {  #192 (line in Coconut source)
            "get": {  #193 (line in Coconut source)
                "responses": {  #194 (line in Coconut source)
                    "200": {  #195 (line in Coconut source)
                        "content": {  #196 (line in Coconut source)
                            "application/json": {  #197 (line in Coconut source)
                                "schema": {  #198 (line in Coconut source)
                                    "items": {  #199 (line in Coconut source)
                                        "$ref": "#/components/schemas/UserSummary"},  #200 (line in Coconut source)
                                    "type": "array"}}},  #202 (line in Coconut source)
                        "description": ""}},  #206 (line in Coconut source)
                "tags": ["users",]}},  #209 (line in Coconut source)
        "/packages": {  #212 (line in Coconut source)
            "get": {  #213 (line in Coconut source)
                "responses": {  #214 (line in Coconut source)
                    "200": {  #215 (line in Coconut source)
                        "content": {  #216 (line in Coconut source)
                            "application/json": {  #217 (line in Coconut source)
                                "schema": {  #218 (line in Coconut source)
                                    "items": {"$ref": "#/components/schemas/Package"},  #219 (line in Coconut source)
                                    "type": "array"}}},  #220 (line in Coconut source)
                        "description": ""}},  #224 (line in Coconut source)
                "tags": ["packages",]}},  #227 (line in Coconut source)
        "/user/{username}": {  #230 (line in Coconut source)
            "get": {  #231 (line in Coconut source)
                "responses": {  #232 (line in Coconut source)
                    "404": {"description": "`username` not found"},  #233 (line in Coconut source)
                    "200": {  #234 (line in Coconut source)
                        "content": {  #235 (line in Coconut source)
                            "application/json": {  #236 (line in Coconut source)
                                "schema": {"$ref": "#/components/schemas/UserDetailed"}}},  #237 (line in Coconut source)
                        "description": ""}},  #240 (line in Coconut source)
                "parameters": [{  #243 (line in Coconut source)
                        "required": True,  #245 (line in Coconut source)
                        "schema": {"type": "string"},  #246 (line in Coconut source)
                        "in": "path",  #247 (line in Coconut source)
                        "name": "username"},],  #248 (line in Coconut source)
                "tags": ["users",]}}},  #251 (line in Coconut source)
    "tags": [  #255 (line in Coconut source)
        {"name": "users", "description": "Operations about user"},  #256 (line in Coconut source)
        {"name": "packages", "description": "Query packages"}]}  #257 (line in Coconut source)


def test_hackage() -> None:  #262 (line in Coconut source)
    _coconut_type_expr_0 = lambda: not TYPE_CHECKING and _coconut.typing.Sequence[UserSummary]  #263 (line in Coconut source)
    users = (  #263 (line in Coconut source)
        "users" / Get([JSON,], _coconut.Annotated['_coconut.typing.Sequence[UserSummary]', _coconut_type_expr_0])  #264 (line in Coconut source)
        | "user" / Capture("username", str) / Get([JSON,], UserDetailed))  #265 (line in Coconut source)
    _coconut_type_expr_1 = lambda: not TYPE_CHECKING and _coconut.typing.Sequence[Package]  #267 (line in Coconut source)
    packages = "packages" / Get([JSON,], _coconut.Annotated['_coconut.typing.Sequence[Package]', _coconut_type_expr_1])  #267 (line in Coconut source)
    both = users | packages  #268 (line in Coconut source)
    document = (  #269 (line in Coconut source)
        (applyTagsFor)(  #271 (line in Coconut source)
            subOperations(packages, both), [Tag("packages", "Query packages"),],  #275 (line in Coconut source)
        (applyTagsFor)(  #274 (line in Coconut source)
            subOperations(users, both), [Tag("users", "Operations about user"),],  #272 (line in Coconut source)
        toOpenApi(both)._replace(servers=[Server("https://hackage.haskell.org"),]))))  #270 (line in Coconut source)
    assert as_json(document) == hackage  #278 (line in Coconut source)
    assert "not a part" in str(  #279 (line in Coconut source)
        raised(lambda: subOperations("package" / Get([JSON,], Package), both)))  #280 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_hackage)  #262 (line in Coconut source)


get_post = {  #284 (line in Coconut source)
    "components": {},  #285 (line in Coconut source)
    "openapi": "3.0.0",  #286 (line in Coconut source)
    "info": {"version": "", "title": ""},  #287 (line in Coconut source)
    "paths": {  #288 (line in Coconut source)
        "/": {  #289 (line in Coconut source)
            "post": {  #290 (line in Coconut source)
                "responses": {  #291 (line in Coconut source)
                    "200": {  #292 (line in Coconut source)
                        "content": {"application/json": {"schema": {"type": "string"}}},  #293 (line in Coconut source)
                        "description": ""}}},  #294 (line in Coconut source)
            "get": {  #298 (line in Coconut source)
                "responses": {  #299 (line in Coconut source)
                    "200": {  #300 (line in Coconut source)
                        "content": {"application/json": {"schema": {"type": "string"}}},  #301 (line in Coconut source)
                        "description": ""}},  #302 (line in Coconut source)
                "tags": ["get",]}}},  #305 (line in Coconut source)
    "tags": [{"name": "get", "description": "GET operations"},]}  #309 (line in Coconut source)


def test_get_and_post() -> None:  #313 (line in Coconut source)
    getting = Get([JSON,], str)  #314 (line in Coconut source)
    both = getting | Post([JSON,], str)  #315 (line in Coconut source)
    document = applyTagsFor(  #316 (line in Coconut source)
        subOperations(getting, both), [Tag("get", "GET operations"),], toOpenApi(both))  #317 (line in Coconut source)
    assert as_json(document) == get_post  #319 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_get_and_post)  #313 (line in Coconut source)


class FisxUser(_coconut.typing.NamedTuple("FisxUser", [("name", 'str')])):  #322 (line in Coconut source)
    __slots__ = ()  #322 (line in Coconut source)
    _coconut_is_data = True  #322 (line in Coconut source)
    __match_args__ = ('name',)  #322 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #322 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #322 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #322 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #322 (line in Coconut source)
    def __eq__(self, other):  #322 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #322 (line in Coconut source)
    def __hash__(self):  #322 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #322 (line in Coconut source)
    if not TYPE_CHECKING:  #322 (line in Coconut source)
        name: str  #322 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #322 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #322 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #322 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #322 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #322 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name,) = _coconut.data_field_getters(1)  #322 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #322 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name',))  #322 (line in Coconut source)

class ArianUser(_coconut.collections.namedtuple("ArianUser", ())):  #324 (line in Coconut source)
    __slots__ = ()  #324 (line in Coconut source)
    _coconut_is_data = True  #324 (line in Coconut source)
    __match_args__ = ()  #324 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #324 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #324 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #324 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #324 (line in Coconut source)
    def __eq__(self, other):  #324 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #324 (line in Coconut source)
    def __hash__(self):  #324 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #324 (line in Coconut source)
    if not TYPE_CHECKING:  #324 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #324 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #324 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #324 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #324 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #324 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #324 (line in Coconut source)



several = {  #327 (line in Coconut source)
    "openapi": "3.0.0",  #328 (line in Coconut source)
    "info": {"version": "", "title": ""},  #329 (line in Coconut source)
    "components": {  #330 (line in Coconut source)
        "schemas": {  #331 (line in Coconut source)
            "ArianUser": {"type": "string", "enum": ["ArianUser",]},  #332 (line in Coconut source)
            "FisxUser": {  #333 (line in Coconut source)
                "required": ["name",],  #334 (line in Coconut source)
                "type": "object",  #335 (line in Coconut source)
                "properties": {"name": {"type": "string"}}}}},  #336 (line in Coconut source)
    "paths": {  #340 (line in Coconut source)
        "/arian": {  #341 (line in Coconut source)
            "post": {  #342 (line in Coconut source)
                "responses": {  #343 (line in Coconut source)
                    "201": {  #344 (line in Coconut source)
                        "content": {  #345 (line in Coconut source)
                            "application/json": {  #346 (line in Coconut source)
                                "schema": {"$ref": "#/components/schemas/ArianUser"}}},  #347 (line in Coconut source)
                        "description": ""}}}},  #350 (line in Coconut source)
        "/fisx": {  #355 (line in Coconut source)
            "get": {  #356 (line in Coconut source)
                "responses": {  #357 (line in Coconut source)
                    "303": {  #358 (line in Coconut source)
                        "content": {"application/json": {"schema": {"type": "string"}}},  #359 (line in Coconut source)
                        "description": ""},  #360 (line in Coconut source)
                    "203": {  #362 (line in Coconut source)
                        "content": {  #363 (line in Coconut source)
                            "application/json": {  #364 (line in Coconut source)
                                "schema": {"$ref": "#/components/schemas/FisxUser"}}},  #365 (line in Coconut source)
                        "description": ""}}}}}}  #368 (line in Coconut source)


def test_several_results() -> None:  #377 (line in Coconut source)
    api = "fisx" / UVerb(GET(), [JSON,], {203: FisxUser, 303: str}) | "arian" / UVerb(  #378 (line in Coconut source)
        POST(), [JSON,], {201: ArianUser})  #379 (line in Coconut source)
# (one that doesn't have fields is an object here, as it is in JSON)
    several["components"]["schemas"]["ArianUser"] = {"type": "object"}  # NOQA (only for this)  #382 (line in Coconut source)
    assert as_json(toOpenApi(api)) == several  #383 (line in Coconut source)


# The rest:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_several_results)  #377 (line in Coconut source)


def operation(document: OpenApi, path: str, verb: str="get") -> T.Dict[str, T.Any]:  #389 (line in Coconut source)
    return as_json(document)["paths"][path][verb]  #390 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(operation)  #389 (line in Coconut source)


def test_parts_of_requests() -> None:  #393 (line in Coconut source)
    api = (  #394 (line in Coconut source)
        "a" / Capture_([Description("Which one"),], "x", int) / CaptureAll("rest", str)  #395 (line in Coconut source)
        / QueryParam_([Required, Description("How many")], "n", int) / QueryParam(  #396 (line in Coconut source)
            "m", str  #397 (line in Coconut source)
        ) / QueryParams("ids", int)  #398 (line in Coconut source)
        / QueryFlag("all") / Header("X-Key", str) / ReqBody(  #399 (line in Coconut source)
            [JSON, PlainText], str  #400 (line in Coconut source)
        ) / HttpVersion()  #401 (line in Coconut source)
        / Put([JSON,], WithHeaders([Header("X-Next", int),], NoContent)))  #402 (line in Coconut source)
    found = operation(toOpenApi(api), "/a/{x}/{rest}", "put")  #404 (line in Coconut source)
    whole, text = {"type": "integer"}, {"type": "string"}  #405 (line in Coconut source)
    assert found["parameters"] == [{  #406 (line in Coconut source)
            "name": "x",  #408 (line in Coconut source)
            "in": "path",  #409 (line in Coconut source)
            "required": True,  #410 (line in Coconut source)
            "schema": whole,  #411 (line in Coconut source)
            "description": "Which one"},  #412 (line in Coconut source)
        {"name": "rest", "in": "path", "required": True, "schema": text}, {  #414 (line in Coconut source)
            "name": "n",  #416 (line in Coconut source)
            "in": "query",  #417 (line in Coconut source)
            "required": True,  #418 (line in Coconut source)
            "schema": whole,  #419 (line in Coconut source)
            "description": "How many"},  #420 (line in Coconut source)
        {"name": "m", "in": "query", "required": False, "schema": text},  #422 (line in Coconut source)
        {"name": "ids", "in": "query", "schema": {"type": "array", "items": whole}}, {  #423 (line in Coconut source)
            "name": "all",  #425 (line in Coconut source)
            "in": "query",  #426 (line in Coconut source)
            "allowEmptyValue": True,  #427 (line in Coconut source)
            "schema": {"type": "boolean", "default": False}},  #428 (line in Coconut source)
        {"name": "X-Key", "in": "header", "required": False, "schema": text}]  #430 (line in Coconut source)
    assert found["requestBody"] == {"content": {  #432 (line in Coconut source)
        "application/json": {"schema": text}, "text/plain": {"schema": text}}}  #433 (line in Coconut source)
    assert found["responses"] == {  #435 (line in Coconut source)
        "200": {  #436 (line in Coconut source)
            "description": "",  #437 (line in Coconut source)
            "content": {"application/json": {}},  #438 (line in Coconut source)
            "headers": {"X-Next": {"schema": whole}}},  #439 (line in Coconut source)
        "400": {  #441 (line in Coconut source)
            "description": "Invalid `body` or `X-Key` or `all` or `ids` or `m` or `n`"},  #442 (line in Coconut source)
        "404": {"description": "`x` or `rest` not found"}}  #444 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_parts_of_requests)  #393 (line in Coconut source)


def test_words() -> None:  #448 (line in Coconut source)
    api = (  #449 (line in Coconut source)
        Summary("Hello")  #450 (line in Coconut source)
        / Description("Says so")  #451 (line in Coconut source)
        / OperationId("hello")  #452 (line in Coconut source)
        / Get([PlainText,], str))  #453 (line in Coconut source)
    found = operation(toOpenApi(api), "/")  #455 (line in Coconut source)
    assert (found["summary"], found["description"], found["operationId"]) == (  #456 (line in Coconut source)
        "Hello", "Says so", "hello")  #457 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_words)  #448 (line in Coconut source)


def test_authentication() -> None:  #461 (line in Coconut source)
    document = toOpenApi(  #462 (line in Coconut source)
        "secret" / BasicAuth("users", str) / Get([JSON,], str) | "open" / Get([JSON,], str))  #463 (line in Coconut source)
    assert (  #465 (line in Coconut source)
        operation(document, "/secret")["security"] == [{"users": []},]  #466 (line in Coconut source)
        and "security" not in operation(document, "/open"))  #467 (line in Coconut source)
    assert as_json(document)["components"]["securitySchemes"] == {  #469 (line in Coconut source)
        "users": {"type": "http", "scheme": "basic"}}  #470 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_authentication)  #461 (line in Coconut source)


def test_other_endpoints() -> None:  #474 (line in Coconut source)
    document = toOpenApi("raw" / Raw() | "gone" / NoContentVerb(DELETE()))  #475 (line in Coconut source)
    assert as_json(document)["paths"] == {  #476 (line in Coconut source)
        "/raw": {}, "/gone": {"delete": {"responses": {"204": {"description": ""}}}}}  #477 (line in Coconut source)
# (two ways to do the same thing)
    either_way = toOpenApi(  #480 (line in Coconut source)
        "a" / Capture("x", int) / ReqBody([JSON,], str) / Post([JSON,], str)  #481 (line in Coconut source)
        | "a" / Capture("x", int) / QueryFlag("all") / Post([JSON,], str))  #482 (line in Coconut source)
    assert ([  #484 (line in Coconut source)
            param["name"]  #486 (line in Coconut source)
            for param in operation(either_way, "/a/{x}", "post")["parameters"]]  #487 (line in Coconut source)
        == ["x", "all"])  #489 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_other_endpoints)  #474 (line in Coconut source)


def test_parts_of_ones_own() -> None:  #493 (line in Coconut source)
    class Token(_coconut.typing.NamedTuple("Token", [("name", 'str')]), Combinator[T.Any, T.Any]):  #494 (line in Coconut source)
        __slots__ = ()  #494 (line in Coconut source)
        _coconut_is_data = True  #494 (line in Coconut source)
        __match_args__ = ('name',)  #494 (line in Coconut source)
        __add__ = _coconut.data_add  # type: _coconut.typing.Any  #494 (line in Coconut source)
        __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #494 (line in Coconut source)
        __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #494 (line in Coconut source)
        __ne__ = _coconut.object.__ne__  #494 (line in Coconut source)
        def __eq__(self, other):  #494 (line in Coconut source)
            return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #494 (line in Coconut source)
        def __hash__(self):  #494 (line in Coconut source)
            return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #494 (line in Coconut source)
        if not TYPE_CHECKING:  #494 (line in Coconut source)
            name: str  #494 (line in Coconut source)
            _make = _coconut.classmethod(_coconut.data_fields_make)  #494 (line in Coconut source)
            _replace = _coconut.data_fields_replace  #494 (line in Coconut source)
            _asdict = _coconut.data_fields_asdict  #494 (line in Coconut source)
            __repr__ = _coconut.data_fields_repr  #494 (line in Coconut source)
            __replace__ = _coconut.data_copy_replace  #494 (line in Coconut source)
            if _coconut.namedtuple_fields_use_overrides: (name,) = _coconut.data_field_getters(1)  #494 (line in Coconut source)
            __reduce__ = _coconut_data_reduce  #494 (line in Coconut source)

        @_coconut_tco  #495 (line in Coconut source)
        def __openApiFor__(self, document: OpenApi) -> OpenApi:  #495 (line in Coconut source)
            return _coconut_tail_call_of(addParam)(  #495 (line in Coconut source)
                Param(self.name, ParamQuery()), document)  #496 (line in Coconut source)


        if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), {"OpenApi": lambda: OpenApi, "str": lambda: str}, data_fields=('name',))  #495 (line in Coconut source)

    found = operation(toOpenApi("x" / Token("key") / Get([JSON,], str)), "/x")  #499 (line in Coconut source)
    assert found["parameters"] == [{"name": "key", "in": "query"},]  #500 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_parts_of_ones_own)  #493 (line in Coconut source)


def test_served_documents() -> None:  #503 (line in Coconut source)
    document = toOpenApi(Get([JSON,], Todo))._replace(info=Info("Todos", "1"))  #504 (line in Coconut source)
    assert toOpenApi("openapi.json" / Get([JSON,], OpenApi)).components.schemas == {  #505 (line in Coconut source)
        "OpenApi": Schema(  #506 (line in Coconut source)
            OpenApiObject(), description="An OpenAPI document", additionalProperties=True)}  #507 (line in Coconut source)
    assert A.decode(OpenApi, A.encode(document)) == Just(document)  #510 (line in Coconut source)
    assert validateJSON({}, toSchema(OpenApi), A.toJSON(document)) == []  #511 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_served_documents)  #503 (line in Coconut source)


class Fine(_coconut.typing.NamedTuple("Fine", [("x", 'int')])):  #514 (line in Coconut source)
    __slots__ = ()  #514 (line in Coconut source)
    _coconut_is_data = True  #514 (line in Coconut source)
    __match_args__ = ('x',)  #514 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #514 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #514 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #514 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #514 (line in Coconut source)
    def __eq__(self, other):  #514 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #514 (line in Coconut source)
    def __hash__(self):  #514 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #514 (line in Coconut source)
    if not TYPE_CHECKING:  #514 (line in Coconut source)
        x: int  #514 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #514 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #514 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #514 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #514 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #514 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (x,) = _coconut.data_field_getters(1)  #514 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #514 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('x',))  #514 (line in Coconut source)


class Wrong(_coconut.typing.NamedTuple("Wrong", [("x", 'int')])):  #517 (line in Coconut source)
    __slots__ = ()  #517 (line in Coconut source)
    _coconut_is_data = True  #517 (line in Coconut source)
    __match_args__ = ('x',)  #517 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #517 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #517 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #517 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #517 (line in Coconut source)
    def __eq__(self, other):  #517 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #517 (line in Coconut source)
    def __hash__(self):  #517 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #517 (line in Coconut source)
    if not TYPE_CHECKING:  #517 (line in Coconut source)
        x: int  #517 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #517 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #517 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #517 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #517 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #517 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (x,) = _coconut.data_field_getters(1)  #517 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #517 (line in Coconut source)

    def __toJSON__(self) -> T.Any:  #518 (line in Coconut source)
        return {"y": self.x}  #518 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('x',))  #518 (line in Coconut source)

@instance(Wrong)  #521 (line in Coconut source)
class _Schema():  #522 (line in Coconut source)
    @staticmethod  #523 (line in Coconut source)
    @_coconut_tco  #524 (line in Coconut source)
    def __declareNamedSchema__() -> T.Any:  #524 (line in Coconut source)
        return _coconut_tail_call_of(toSchema)(Fine)  #524 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #524 (line in Coconut source)

def failures(spec: Spec) -> (_coconut.typing.Tuple[int, int]):  #527 (line in Coconut source)
    _coconut_where_found_0 = unIO(runSpec(spec, defaultConfig))  #529 (line in Coconut source)


    return (_coconut_where_found_0.summaryExamples, _coconut_where_found_0.summaryFailures)  #528 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(failures)  #527 (line in Coconut source)


def test_checking_that_values_fit() -> None:  #532 (line in Coconut source)
    _coconut_type_expr_2 = lambda: not TYPE_CHECKING and _coconut.typing.Sequence[Fine]  #533 (line in Coconut source)
    api = (  #533 (line in Coconut source)
        "a" / ReqBody([JSON,], Fine) / Post([JSON,], _coconut.Annotated['_coconut.typing.Sequence[Fine]', _coconut_type_expr_2])  #534 (line in Coconut source)
        | Get([JSON,], NoContent)  #535 (line in Coconut source)
        | Get([PlainText,], str))  #536 (line in Coconut source)
    assert bodyTypes(JSON, api) == [Fine, T.Sequence[Fine]]  #538 (line in Coconut source)
    assert failures(validateEveryToJSON(api)) == (2, 0)  #539 (line in Coconut source)
    assert (  #540 (line in Coconut source)
        failures(  #541 (line in Coconut source)
            validateEveryToJSON(  #542 (line in Coconut source)
                api | "b" / Get([JSON,], WithHeaders([Header("X", str),], Wrong))))  #543 (line in Coconut source)
        == (3, 1))  #546 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_checking_that_values_fit)  #532 (line in Coconut source)
