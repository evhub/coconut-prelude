#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x385e5b78

# Compiled with Coconut version 3.4.0-post_dev137
# This file was compiled from ../../prelude-source/tests/test_servant_openapi.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Tests for Servant.OpenApi (the servant-openapi3 package), with its tests' documents."""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev137', '39', True)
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



import json  #3 (line in Coconut source)
if TYPE_CHECKING:  #4 (line in Coconut source)
    import typing as T  #4 (line in Coconut source)
else:  #4 (line in Coconut source)
    try:  #4 (line in Coconut source)
        T = _coconut.typing  #4 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #4 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #4 (line in Coconut source)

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


class Todo(_coconut.NamedTuple("Todo", [("created", 'UTCTime'), ("title", 'str'), ("summary", 'Maybe[str]')])):  #73 (line in Coconut source)
    __slots__ = ()  #73 (line in Coconut source)
    _coconut_is_data = True  #73 (line in Coconut source)
    __match_args__ = ('created', 'title', 'summary')  #73 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #73 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #73 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #73 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #73 (line in Coconut source)
    def __eq__(self, other):  #73 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #73 (line in Coconut source)
    def __hash__(self):  #73 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #73 (line in Coconut source)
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
class UserSummary(_coconut.NamedTuple("UserSummary", [("summaryUsername", 'str'), ("summaryUserid", 'Int64')])):  #135 (line in Coconut source)
    __slots__ = ()  #135 (line in Coconut source)
    _coconut_is_data = True  #135 (line in Coconut source)
    __match_args__ = ('summaryUsername', 'summaryUserid')  #135 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #135 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #135 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #135 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #135 (line in Coconut source)
    def __eq__(self, other):  #135 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #135 (line in Coconut source)
    def __hash__(self):  #135 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #135 (line in Coconut source)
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
    def __declareNamedSchema__(  #137 (line in Coconut source)
        cls  #138 (line in Coconut source)
        ) -> T.Any:  #139 (line in Coconut source)
        return (fmap)(  #139 (line in Coconut source)
            lambda named: named._replace(  #140 (line in Coconut source)
                schema=named.schema._replace(example=cls("JohnDoe", Int64(123)))),  #141 (line in Coconut source)
            genericDeclareNamedSchema(fromAesonOptions(lower), cls))  #139 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('summaryUsername', 'summaryUserid'))  #137 (line in Coconut source)

class UserDetailed(_coconut.NamedTuple("UserDetailed", [("username", 'str'), ("userid", 'Int64'), ("groups", '_coconut.typing.Sequence[str]')])):  #146 (line in Coconut source)
    __slots__ = ()  #146 (line in Coconut source)
    _coconut_is_data = True  #146 (line in Coconut source)
    __match_args__ = ('username', 'userid', 'groups')  #146 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #146 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #146 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #146 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #146 (line in Coconut source)
    def __eq__(self, other):  #146 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #146 (line in Coconut source)
    def __hash__(self):  #146 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #146 (line in Coconut source)
    if not TYPE_CHECKING:  #146 (line in Coconut source)
        username: str  #146 (line in Coconut source)
        userid: Int64  #146 (line in Coconut source)
        groups: _coconut.typing.Sequence[str]  #146 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #146 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #146 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #146 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #146 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #146 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (username, userid, groups,) = _coconut.data_field_getters(3)  #146 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #146 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('username', 'userid', 'groups'))  #146 (line in Coconut source)


class Package(_coconut.NamedTuple("Package", [("packageName", 'str')])):  #149 (line in Coconut source)
    __slots__ = ()  #149 (line in Coconut source)
    _coconut_is_data = True  #149 (line in Coconut source)
    __match_args__ = ('packageName',)  #149 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #149 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #149 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #149 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #149 (line in Coconut source)
    def __eq__(self, other):  #149 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #149 (line in Coconut source)
    def __hash__(self):  #149 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #149 (line in Coconut source)
    if not TYPE_CHECKING:  #149 (line in Coconut source)
        packageName: str  #149 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #149 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #149 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #149 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #149 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #149 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (packageName,) = _coconut.data_field_getters(1)  #149 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #149 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('packageName',))  #149 (line in Coconut source)


hackage = {  #152 (line in Coconut source)
    "openapi": "3.0.0",  #153 (line in Coconut source)
    "servers": [{"url": "https://hackage.haskell.org"},],  #154 (line in Coconut source)
    "components": {  #155 (line in Coconut source)
        "schemas": {  #156 (line in Coconut source)
            "UserDetailed": {  #157 (line in Coconut source)
                "required": ["username", "userid", "groups"],  #158 (line in Coconut source)
                "type": "object",  #159 (line in Coconut source)
                "properties": {  #160 (line in Coconut source)
                    "groups": {"items": {"type": "string"}, "type": "array"},  #161 (line in Coconut source)
                    "username": {"type": "string"},  #162 (line in Coconut source)
                    "userid": {  #163 (line in Coconut source)
                        "maximum": 9223372036854775807,  #164 (line in Coconut source)
                        "format": "int64",  #165 (line in Coconut source)
                        "minimum": -9223372036854775808,  #166 (line in Coconut source)
                        "type": "integer"}}},  #167 (line in Coconut source)
            "Package": {  #171 (line in Coconut source)
                "required": ["packageName",],  #172 (line in Coconut source)
                "type": "object",  #173 (line in Coconut source)
                "properties": {"packageName": {"type": "string"}}},  #174 (line in Coconut source)
            "UserSummary": {  #176 (line in Coconut source)
                "example": {"username": "JohnDoe", "userid": 123},  #177 (line in Coconut source)
                "required": ["username", "userid"],  #178 (line in Coconut source)
                "type": "object",  #179 (line in Coconut source)
                "properties": {  #180 (line in Coconut source)
                    "username": {"type": "string"},  #181 (line in Coconut source)
                    "userid": {  #182 (line in Coconut source)
                        "maximum": 9223372036854775807,  #183 (line in Coconut source)
                        "format": "int64",  #184 (line in Coconut source)
                        "minimum": -9223372036854775808,  #185 (line in Coconut source)
                        "type": "integer"}}}}},  #186 (line in Coconut source)
    "info": {"version": "", "title": ""},  #192 (line in Coconut source)
    "paths": {  #193 (line in Coconut source)
        "/users": {  #194 (line in Coconut source)
            "get": {  #195 (line in Coconut source)
                "responses": {  #196 (line in Coconut source)
                    "200": {  #197 (line in Coconut source)
                        "content": {  #198 (line in Coconut source)
                            "application/json": {  #199 (line in Coconut source)
                                "schema": {  #200 (line in Coconut source)
                                    "items": {  #201 (line in Coconut source)
                                        "$ref": "#/components/schemas/UserSummary"},  #202 (line in Coconut source)
                                    "type": "array"}}},  #204 (line in Coconut source)
                        "description": ""}},  #208 (line in Coconut source)
                "tags": ["users",]}},  #211 (line in Coconut source)
        "/packages": {  #214 (line in Coconut source)
            "get": {  #215 (line in Coconut source)
                "responses": {  #216 (line in Coconut source)
                    "200": {  #217 (line in Coconut source)
                        "content": {  #218 (line in Coconut source)
                            "application/json": {  #219 (line in Coconut source)
                                "schema": {  #220 (line in Coconut source)
                                    "items": {"$ref": "#/components/schemas/Package"},  #221 (line in Coconut source)
                                    "type": "array"}}},  #222 (line in Coconut source)
                        "description": ""}},  #226 (line in Coconut source)
                "tags": ["packages",]}},  #229 (line in Coconut source)
        "/user/{username}": {  #232 (line in Coconut source)
            "get": {  #233 (line in Coconut source)
                "responses": {  #234 (line in Coconut source)
                    "404": {"description": "`username` not found"},  #235 (line in Coconut source)
                    "200": {  #236 (line in Coconut source)
                        "content": {  #237 (line in Coconut source)
                            "application/json": {  #238 (line in Coconut source)
                                "schema": {"$ref": "#/components/schemas/UserDetailed"}}},  #239 (line in Coconut source)
                        "description": ""}},  #242 (line in Coconut source)
                "parameters": [{  #245 (line in Coconut source)
                        "required": True,  #247 (line in Coconut source)
                        "schema": {"type": "string"},  #248 (line in Coconut source)
                        "in": "path",  #249 (line in Coconut source)
                        "name": "username"},],  #250 (line in Coconut source)
                "tags": ["users",]}}},  #253 (line in Coconut source)
    "tags": [  #257 (line in Coconut source)
        {"name": "users", "description": "Operations about user"},  #258 (line in Coconut source)
        {"name": "packages", "description": "Query packages"}]}  #259 (line in Coconut source)


def test_hackage() -> None:  #264 (line in Coconut source)
    _coconut_type_expr_0 = lambda: not TYPE_CHECKING and _coconut.typing.Sequence[UserSummary]  #265 (line in Coconut source)
    users = (  #265 (line in Coconut source)
        "users" / Get([JSON,], _coconut.Annotated['_coconut.typing.Sequence[UserSummary]', _coconut_type_expr_0])  #266 (line in Coconut source)
        | "user" / Capture("username", str) / Get([JSON,], UserDetailed))  #267 (line in Coconut source)
    _coconut_type_expr_1 = lambda: not TYPE_CHECKING and _coconut.typing.Sequence[Package]  #269 (line in Coconut source)
    packages = "packages" / Get([JSON,], _coconut.Annotated['_coconut.typing.Sequence[Package]', _coconut_type_expr_1])  #269 (line in Coconut source)
    both = users | packages  #270 (line in Coconut source)
    document = (  #271 (line in Coconut source)
        (applyTagsFor)(  #273 (line in Coconut source)
            subOperations(packages, both), [Tag("packages", "Query packages"),],  #277 (line in Coconut source)
        (applyTagsFor)(  #276 (line in Coconut source)
            subOperations(users, both), [Tag("users", "Operations about user"),],  #274 (line in Coconut source)
        toOpenApi(both)._replace(servers=[Server("https://hackage.haskell.org"),]))))  #272 (line in Coconut source)
    assert as_json(document) == hackage  #280 (line in Coconut source)
    assert "not a part" in str(  #281 (line in Coconut source)
        raised(lambda: subOperations("package" / Get([JSON,], Package), both)))  #282 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_hackage)  #264 (line in Coconut source)


get_post = {  #286 (line in Coconut source)
    "components": {},  #287 (line in Coconut source)
    "openapi": "3.0.0",  #288 (line in Coconut source)
    "info": {"version": "", "title": ""},  #289 (line in Coconut source)
    "paths": {  #290 (line in Coconut source)
        "/": {  #291 (line in Coconut source)
            "post": {  #292 (line in Coconut source)
                "responses": {  #293 (line in Coconut source)
                    "200": {  #294 (line in Coconut source)
                        "content": {"application/json": {"schema": {"type": "string"}}},  #295 (line in Coconut source)
                        "description": ""}}},  #296 (line in Coconut source)
            "get": {  #300 (line in Coconut source)
                "responses": {  #301 (line in Coconut source)
                    "200": {  #302 (line in Coconut source)
                        "content": {"application/json": {"schema": {"type": "string"}}},  #303 (line in Coconut source)
                        "description": ""}},  #304 (line in Coconut source)
                "tags": ["get",]}}},  #307 (line in Coconut source)
    "tags": [{"name": "get", "description": "GET operations"},]}  #311 (line in Coconut source)


def test_get_and_post() -> None:  #315 (line in Coconut source)
    getting = Get([JSON,], str)  #316 (line in Coconut source)
    both = getting | Post([JSON,], str)  #317 (line in Coconut source)
    document = applyTagsFor(  #318 (line in Coconut source)
        subOperations(getting, both), [Tag("get", "GET operations"),], toOpenApi(both))  #319 (line in Coconut source)
    assert as_json(document) == get_post  #321 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_get_and_post)  #315 (line in Coconut source)


class FisxUser(_coconut.NamedTuple("FisxUser", [("name", 'str')])):  #324 (line in Coconut source)
    __slots__ = ()  #324 (line in Coconut source)
    _coconut_is_data = True  #324 (line in Coconut source)
    __match_args__ = ('name',)  #324 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #324 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #324 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #324 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #324 (line in Coconut source)
    def __eq__(self, other):  #324 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #324 (line in Coconut source)
    def __hash__(self):  #324 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #324 (line in Coconut source)
    if not TYPE_CHECKING:  #324 (line in Coconut source)
        name: str  #324 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #324 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #324 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #324 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #324 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #324 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name,) = _coconut.data_field_getters(1)  #324 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #324 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name',))  #324 (line in Coconut source)

class ArianUser(_coconut.collections.namedtuple("ArianUser", ())):  #326 (line in Coconut source)
    __slots__ = ()  #326 (line in Coconut source)
    _coconut_is_data = True  #326 (line in Coconut source)
    __match_args__ = ()  #326 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #326 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #326 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #326 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #326 (line in Coconut source)
    def __eq__(self, other):  #326 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #326 (line in Coconut source)
    def __hash__(self):  #326 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #326 (line in Coconut source)
    if not TYPE_CHECKING:  #326 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #326 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #326 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #326 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #326 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #326 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #326 (line in Coconut source)



several = {  #329 (line in Coconut source)
    "openapi": "3.0.0",  #330 (line in Coconut source)
    "info": {"version": "", "title": ""},  #331 (line in Coconut source)
    "components": {  #332 (line in Coconut source)
        "schemas": {  #333 (line in Coconut source)
            "ArianUser": {"type": "string", "enum": ["ArianUser",]},  #334 (line in Coconut source)
            "FisxUser": {  #335 (line in Coconut source)
                "required": ["name",],  #336 (line in Coconut source)
                "type": "object",  #337 (line in Coconut source)
                "properties": {"name": {"type": "string"}}}}},  #338 (line in Coconut source)
    "paths": {  #342 (line in Coconut source)
        "/arian": {  #343 (line in Coconut source)
            "post": {  #344 (line in Coconut source)
                "responses": {  #345 (line in Coconut source)
                    "201": {  #346 (line in Coconut source)
                        "content": {  #347 (line in Coconut source)
                            "application/json": {  #348 (line in Coconut source)
                                "schema": {"$ref": "#/components/schemas/ArianUser"}}},  #349 (line in Coconut source)
                        "description": ""}}}},  #352 (line in Coconut source)
        "/fisx": {  #357 (line in Coconut source)
            "get": {  #358 (line in Coconut source)
                "responses": {  #359 (line in Coconut source)
                    "303": {  #360 (line in Coconut source)
                        "content": {"application/json": {"schema": {"type": "string"}}},  #361 (line in Coconut source)
                        "description": ""},  #362 (line in Coconut source)
                    "203": {  #364 (line in Coconut source)
                        "content": {  #365 (line in Coconut source)
                            "application/json": {  #366 (line in Coconut source)
                                "schema": {"$ref": "#/components/schemas/FisxUser"}}},  #367 (line in Coconut source)
                        "description": ""}}}}}}  #370 (line in Coconut source)


def test_several_results() -> None:  #379 (line in Coconut source)
    api = "fisx" / UVerb(GET(), [JSON,], {203: FisxUser, 303: str}) | "arian" / UVerb(  #380 (line in Coconut source)
        POST(), [JSON,], {201: ArianUser})  #381 (line in Coconut source)
    # (one that doesn't have fields is an object here, as it is in JSON)
    several["components"]["schemas"]["ArianUser"] = {"type": "object"}  # NOQA (only for this)  #384 (line in Coconut source)
    assert as_json(toOpenApi(api)) == several  #385 (line in Coconut source)


# The rest:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_several_results)  #379 (line in Coconut source)


def operation(document: OpenApi, path: str, verb: str="get") -> T.Dict[str, T.Any]:  #391 (line in Coconut source)
    return as_json(document)["paths"][path][verb]  #392 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(operation)  #391 (line in Coconut source)


def test_parts_of_requests() -> None:  #395 (line in Coconut source)
    api = (  #396 (line in Coconut source)
        "a" / Capture_([Description("Which one"),], "x", int) / CaptureAll("rest", str)  #397 (line in Coconut source)
        / QueryParam_([Required, Description("How many")], "n", int) / QueryParam(  #398 (line in Coconut source)
            "m", str  #399 (line in Coconut source)
        ) / QueryParams("ids", int)  #400 (line in Coconut source)
        / QueryFlag("all") / Header("X-Key", str) / ReqBody(  #401 (line in Coconut source)
            [JSON, PlainText], str  #402 (line in Coconut source)
        ) / HttpVersion()  #403 (line in Coconut source)
        / Put([JSON,], WithHeaders([Header("X-Next", int),], NoContent)))  #404 (line in Coconut source)
    found = operation(toOpenApi(api), "/a/{x}/{rest}", "put")  #406 (line in Coconut source)
    whole, text = {"type": "integer"}, {"type": "string"}  #407 (line in Coconut source)
    assert found["parameters"] == [{  #408 (line in Coconut source)
            "name": "x",  #410 (line in Coconut source)
            "in": "path",  #411 (line in Coconut source)
            "required": True,  #412 (line in Coconut source)
            "schema": whole,  #413 (line in Coconut source)
            "description": "Which one"},  #414 (line in Coconut source)
        {"name": "rest", "in": "path", "required": True, "schema": text}, {  #416 (line in Coconut source)
            "name": "n",  #418 (line in Coconut source)
            "in": "query",  #419 (line in Coconut source)
            "required": True,  #420 (line in Coconut source)
            "schema": whole,  #421 (line in Coconut source)
            "description": "How many"},  #422 (line in Coconut source)
        {"name": "m", "in": "query", "required": False, "schema": text},  #424 (line in Coconut source)
        {"name": "ids", "in": "query", "schema": {"type": "array", "items": whole}}, {  #425 (line in Coconut source)
            "name": "all",  #427 (line in Coconut source)
            "in": "query",  #428 (line in Coconut source)
            "allowEmptyValue": True,  #429 (line in Coconut source)
            "schema": {"type": "boolean", "default": False}},  #430 (line in Coconut source)
        {"name": "X-Key", "in": "header", "required": False, "schema": text}]  #432 (line in Coconut source)
    assert found["requestBody"] == {"content": {  #434 (line in Coconut source)
        "application/json": {"schema": text}, "text/plain": {"schema": text}}}  #435 (line in Coconut source)
    assert found["responses"] == {  #437 (line in Coconut source)
        "200": {  #438 (line in Coconut source)
            "description": "",  #439 (line in Coconut source)
            "content": {"application/json": {}},  #440 (line in Coconut source)
            "headers": {"X-Next": {"schema": whole}}},  #441 (line in Coconut source)
        "400": {  #443 (line in Coconut source)
            "description": "Invalid `body` or `X-Key` or `all` or `ids` or `m` or `n`"},  #444 (line in Coconut source)
        "404": {"description": "`x` or `rest` not found"}}  #446 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_parts_of_requests)  #395 (line in Coconut source)


def test_words() -> None:  #450 (line in Coconut source)
    api = (  #451 (line in Coconut source)
        Summary("Hello")  #452 (line in Coconut source)
        / Description("Says so")  #453 (line in Coconut source)
        / OperationId("hello")  #454 (line in Coconut source)
        / Get([PlainText,], str))  #455 (line in Coconut source)
    found = operation(toOpenApi(api), "/")  #457 (line in Coconut source)
    assert (found["summary"], found["description"], found["operationId"]) == (  #458 (line in Coconut source)
        "Hello", "Says so", "hello")  #459 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_words)  #450 (line in Coconut source)


def test_authentication() -> None:  #463 (line in Coconut source)
    document = toOpenApi(  #464 (line in Coconut source)
        "secret" / BasicAuth("users", str) / Get([JSON,], str) | "open" / Get([JSON,], str))  #465 (line in Coconut source)
    assert (  #467 (line in Coconut source)
        operation(document, "/secret")["security"] == [{"users": []},]  #468 (line in Coconut source)
        and "security" not in operation(document, "/open"))  #469 (line in Coconut source)
    assert as_json(document)["components"]["securitySchemes"] == {  #471 (line in Coconut source)
        "users": {"type": "http", "scheme": "basic"}}  #472 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_authentication)  #463 (line in Coconut source)


def test_other_endpoints() -> None:  #476 (line in Coconut source)
    document = toOpenApi("raw" / Raw() | "gone" / NoContentVerb(DELETE()))  #477 (line in Coconut source)
    assert as_json(document)["paths"] == {  #478 (line in Coconut source)
        "/raw": {}, "/gone": {"delete": {"responses": {"204": {"description": ""}}}}}  #479 (line in Coconut source)
    # (two ways to do the same thing)
    either_way = toOpenApi(  #482 (line in Coconut source)
        "a" / Capture("x", int) / ReqBody([JSON,], str) / Post([JSON,], str)  #483 (line in Coconut source)
        | "a" / Capture("x", int) / QueryFlag("all") / Post([JSON,], str))  #484 (line in Coconut source)
    assert ([  #486 (line in Coconut source)
            param["name"]  #488 (line in Coconut source)
            for param in operation(either_way, "/a/{x}", "post")["parameters"]]  #489 (line in Coconut source)
        == ["x", "all"])  #491 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_other_endpoints)  #476 (line in Coconut source)


def test_parts_of_ones_own() -> None:  #495 (line in Coconut source)
    class Token(_coconut.NamedTuple("Token", [("name", 'str')]), Combinator[T.Any, T.Any]):  #496 (line in Coconut source)
        __slots__ = ()  #496 (line in Coconut source)
        _coconut_is_data = True  #496 (line in Coconut source)
        __match_args__ = ('name',)  #496 (line in Coconut source)
        __add__ = _coconut.data_add  # type: _coconut.typing.Any  #496 (line in Coconut source)
        __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #496 (line in Coconut source)
        __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #496 (line in Coconut source)
        __ne__ = _coconut.object.__ne__  #496 (line in Coconut source)
        def __eq__(self, other):  #496 (line in Coconut source)
            return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #496 (line in Coconut source)
        def __hash__(self):  #496 (line in Coconut source)
            return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #496 (line in Coconut source)
        if not TYPE_CHECKING:  #496 (line in Coconut source)
            name: str  #496 (line in Coconut source)
            _make = _coconut.classmethod(_coconut.data_fields_make)  #496 (line in Coconut source)
            _replace = _coconut.data_fields_replace  #496 (line in Coconut source)
            _asdict = _coconut.data_fields_asdict  #496 (line in Coconut source)
            __repr__ = _coconut.data_fields_repr  #496 (line in Coconut source)
            __replace__ = _coconut.data_copy_replace  #496 (line in Coconut source)
            if _coconut.namedtuple_fields_use_overrides: (name,) = _coconut.data_field_getters(1)  #496 (line in Coconut source)
            __reduce__ = _coconut_data_reduce  #496 (line in Coconut source)
            __reduce_ex__ = _coconut.object.__reduce_ex__  #496 (line in Coconut source)
            __reversed__ = _coconut.data_reversed  #496 (line in Coconut source)
            __iter_getitem__ = None  #496 (line in Coconut source)

        @_coconut_tco  #497 (line in Coconut source)
        def __openApiFor__(self, document: OpenApi) -> OpenApi:  #497 (line in Coconut source)
            return _coconut_tail_call_of(addParam)(  #497 (line in Coconut source)
                Param(self.name, ParamQuery()), document)  #498 (line in Coconut source)


        if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), {"OpenApi": lambda: OpenApi, "str": lambda: str}, data_fields=('name',))  #497 (line in Coconut source)

    found = operation(toOpenApi("x" / Token("key") / Get([JSON,], str)), "/x")  #501 (line in Coconut source)
    assert found["parameters"] == [{"name": "key", "in": "query"},]  #502 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_parts_of_ones_own)  #495 (line in Coconut source)


def test_served_documents() -> None:  #505 (line in Coconut source)
    document = toOpenApi(Get([JSON,], Todo))._replace(info=Info("Todos", "1"))  #506 (line in Coconut source)
    assert toOpenApi("openapi.json" / Get([JSON,], OpenApi)).components.schemas == {  #507 (line in Coconut source)
        "OpenApi": Schema(  #508 (line in Coconut source)
            OpenApiObject(), description="An OpenAPI document", additionalProperties=True)}  #509 (line in Coconut source)
    assert A.decode(OpenApi, A.encode(document)) == Just(document)  #512 (line in Coconut source)
    assert validateJSON({}, toSchema(OpenApi), A.toJSON(document)) == []  #513 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_served_documents)  #505 (line in Coconut source)


class Fine(_coconut.NamedTuple("Fine", [("x", 'int')])):  #516 (line in Coconut source)
    __slots__ = ()  #516 (line in Coconut source)
    _coconut_is_data = True  #516 (line in Coconut source)
    __match_args__ = ('x',)  #516 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #516 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #516 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #516 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #516 (line in Coconut source)
    def __eq__(self, other):  #516 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #516 (line in Coconut source)
    def __hash__(self):  #516 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #516 (line in Coconut source)
    if not TYPE_CHECKING:  #516 (line in Coconut source)
        x: int  #516 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #516 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #516 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #516 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #516 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #516 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (x,) = _coconut.data_field_getters(1)  #516 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #516 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('x',))  #516 (line in Coconut source)


class Wrong(_coconut.NamedTuple("Wrong", [("x", 'int')])):  #519 (line in Coconut source)
    __slots__ = ()  #519 (line in Coconut source)
    _coconut_is_data = True  #519 (line in Coconut source)
    __match_args__ = ('x',)  #519 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #519 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #519 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #519 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #519 (line in Coconut source)
    def __eq__(self, other):  #519 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #519 (line in Coconut source)
    def __hash__(self):  #519 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #519 (line in Coconut source)
    if not TYPE_CHECKING:  #519 (line in Coconut source)
        x: int  #519 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #519 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #519 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #519 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #519 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #519 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (x,) = _coconut.data_field_getters(1)  #519 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #519 (line in Coconut source)

    def __toJSON__(self) -> T.Any:  #520 (line in Coconut source)
        return {"y": self.x}  #520 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('x',))  #520 (line in Coconut source)

@instance(Wrong)  #523 (line in Coconut source)
class _Schema():  #524 (line in Coconut source)
    @staticmethod  #525 (line in Coconut source)
    @_coconut_tco  #526 (line in Coconut source)
    def __declareNamedSchema__() -> T.Any:  #526 (line in Coconut source)
        return _coconut_tail_call_of(toSchema)(Fine)  #526 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #526 (line in Coconut source)

def failures(spec: Spec) -> (_coconut.typing.Tuple[int, int]):  #529 (line in Coconut source)
    _coconut_where_found_0 = unIO(runSpec(spec, defaultConfig))  #531 (line in Coconut source)


    return (_coconut_where_found_0.summaryExamples, _coconut_where_found_0.summaryFailures)  #530 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(failures)  #529 (line in Coconut source)


def test_checking_that_values_fit() -> None:  #534 (line in Coconut source)
    _coconut_type_expr_2 = lambda: not TYPE_CHECKING and _coconut.typing.Sequence[Fine]  #535 (line in Coconut source)
    api = (  #535 (line in Coconut source)
        "a" / ReqBody([JSON,], Fine) / Post([JSON,], _coconut.Annotated['_coconut.typing.Sequence[Fine]', _coconut_type_expr_2])  #536 (line in Coconut source)
        | Get([JSON,], NoContent)  #537 (line in Coconut source)
        | Get([PlainText,], str))  #538 (line in Coconut source)
    assert bodyTypes(JSON, api) == [Fine, T.Sequence[Fine]]  #540 (line in Coconut source)
    assert failures(validateEveryToJSON(api)) == (2, 0)  #541 (line in Coconut source)
    assert (  #542 (line in Coconut source)
        failures(  #543 (line in Coconut source)
            validateEveryToJSON(  #544 (line in Coconut source)
                api | "b" / Get([JSON,], WithHeaders([Header("X", str),], Wrong))))  #545 (line in Coconut source)
        == (3, 1))  #548 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_checking_that_values_fit)  #534 (line in Coconut source)
