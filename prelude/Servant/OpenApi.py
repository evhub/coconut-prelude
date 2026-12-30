#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x8b0b4b54

# Compiled with Coconut version 3.4.0-post_dev113
# This file was compiled from ../../prelude-source/Servant/OpenApi.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Servant.OpenApi (the servant-openapi3 package): the OpenAPI document that
describes an API.

    data User(id: int, name: str)

    api = "users" / Capture("id", int) / Summary("One user") / Get([JSON], User)

    document = toOpenApi(api)._replace(info=Info("Users", "1.0"))

    # which the server can have too
    serve("openapi.json" / Get([JSON], OpenApi) | api, (() => pure(document), getUser))

What captures, parameters, and headers are of needs a schema from toParamSchema,
and what's in bodies one from declareNamedSchema, which data types have already:
see Data.OpenApi. Say more about some of an API's operations by way of
subOperations:

    applyTagsFor(subOperations(users, api), [Tag("users", "Who there is")], document)

For a part of a route that you've made, define
    def __openApiFor__(self, document: OpenApi) -> OpenApi
which is given the document of the routes under it (see addParam).
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev113', '39', True)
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
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _coconut_except_star, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_iterable_types, _coconut_match_take, _coconut_match_rest, _coconut_match_iterators, _coconut_pattern_iterators, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_fields_eq, _coconut_fields_hash, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias, _coconut_star_import, _coconut_header_vars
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



if TYPE_CHECKING:  #26 (line in Coconut source)
    import typing as T  #26 (line in Coconut source)
else:  #26 (line in Coconut source)
    try:  #26 (line in Coconut source)
        T = _coconut.typing  #26 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #26 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #26 (line in Coconut source)

from prelude.base.classes import mappend  #28 (line in Coconut source)
from prelude.base.classes import pure  #28 (line in Coconut source)
from prelude.base.instances import defines  #29 (line in Coconut source)
from prelude.base.instances import method  #29 (line in Coconut source)
from prelude.base.instances import noInstance  #29 (line in Coconut source)
from prelude.base.types import Maybe  #30 (line in Coconut source)
from prelude.base.types import maybe  #30 (line in Coconut source)
from prelude.Control.Lens import over  #31 (line in Coconut source)
from prelude.Control.Lens import Traversal  #31 (line in Coconut source)
from prelude.Data.CaseInsensitive import mk  #32 (line in Coconut source)
from prelude.Data.OpenApi import allOperations  #33 (line in Coconut source)
from prelude.Data.OpenApi import Components  #33 (line in Coconut source)
from prelude.Data.OpenApi import declareSchemaRef  #33 (line in Coconut source)
from prelude.Data.OpenApi import Definitions  #33 (line in Coconut source)
from prelude.Data.OpenApi import Header  #33 (line in Coconut source)
from prelude.Data.OpenApi import MediaTypeObject  #33 (line in Coconut source)
from prelude.Data.OpenApi import OpenApi  #33 (line in Coconut source)
from prelude.Data.OpenApi import OpenApiArray  #33 (line in Coconut source)
from prelude.Data.OpenApi import OpenApiBoolean  #33 (line in Coconut source)
from prelude.Data.OpenApi import Operation  #33 (line in Coconut source)
from prelude.Data.OpenApi import operationsOf  #33 (line in Coconut source)
from prelude.Data.OpenApi import Param  #33 (line in Coconut source)
from prelude.Data.OpenApi import ParamHeader  #33 (line in Coconut source)
from prelude.Data.OpenApi import ParamPath  #33 (line in Coconut source)
from prelude.Data.OpenApi import ParamQuery  #33 (line in Coconut source)
from prelude.Data.OpenApi import PathItem  #33 (line in Coconut source)
from prelude.Data.OpenApi import prependPath  #33 (line in Coconut source)
from prelude.Data.OpenApi import RequestBody  #33 (line in Coconut source)
from prelude.Data.OpenApi import Response  #33 (line in Coconut source)
from prelude.Data.OpenApi import Responses  #33 (line in Coconut source)
from prelude.Data.OpenApi import runDeclare  #33 (line in Coconut source)
from prelude.Data.OpenApi import Schema  #33 (line in Coconut source)
from prelude.Data.OpenApi import SecurityScheme  #33 (line in Coconut source)
from prelude.Data.OpenApi import SecuritySchemeHttp  #33 (line in Coconut source)
from prelude.Data.OpenApi import setResponseWith  #33 (line in Coconut source)
from prelude.Data.OpenApi import toParamSchema  #33 (line in Coconut source)
from prelude.Data.OpenApi import validatePrettyToJSON  #33 (line in Coconut source)
from prelude.Data.OpenApi import validateToJSONWithPatternChecker  #33 (line in Coconut source)
from prelude.Data.OpenApi import renderValidationErrors  #33 (line in Coconut source)
from prelude.Network.HTTP.Media import MediaType  #64 (line in Coconut source)
from prelude.Network.HTTP.Media import renderHeader  #64 (line in Coconut source)
from prelude.Network.HTTP.Types.Method import renderStdMethod  #65 (line in Coconut source)
from prelude.Network.HTTP.Types.Method import StdMethod  #65 (line in Coconut source)
import prelude.Servant.API.Internal as _A  #66 (line in Coconut source)
from prelude.Servant.API.ContentTypes import Accept  #67 (line in Coconut source)
from prelude.Servant.API.ContentTypes import JSON  #67 (line in Coconut source)
from prelude.Servant.API.ContentTypes import NoContent  #67 (line in Coconut source)
from prelude.Servant.API.Internal import Api  #68 (line in Coconut source)
from prelude.Servant.API.Internal import routesOf  #68 (line in Coconut source)
from prelude.Servant.API.Modifiers import isRequired  #69 (line in Coconut source)
from prelude.Servant.API.Modifiers import Modifiers  #69 (line in Coconut source)
from prelude.Servant.API.ResponseHeaders import HeadersOf  #70 (line in Coconut source)
from prelude.Test.Hspec import describe  #71 (line in Coconut source)
from prelude.Test.Hspec import Spec  #71 (line in Coconut source)
from prelude.Test.Hspec.QuickCheck import prop  #72 (line in Coconut source)
from prelude.Test.QuickCheck import arbitrary  #73 (line in Coconut source)
from prelude.Test.QuickCheck import counterexample  #73 (line in Coconut source)
from prelude.Test.QuickCheck import forAll  #73 (line in Coconut source)
from prelude.Test.QuickCheck import property as _property  #73 (line in Coconut source)
from prelude.Test.QuickCheck import Property  #73 (line in Coconut source)
from prelude.util import unalias  #80 (line in Coconut source)


def toOpenApi(api: Api[T.Any, T.Any]) -> OpenApi:  #83 (line in Coconut source)
    """
    toOpenApi :: HasOpenApi api => Proxy api -> OpenApi
    """  #86 (line in Coconut source)
    return reduce(mappend, map(_document, routesOf(api)), OpenApi())  #87 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toOpenApi)  #83 (line in Coconut source)


@_coconut_tco  #90 (line in Coconut source)
def subOperations(sub: Api[T.Any, T.Any], api: Api[T.Any, T.Any]) -> Traversal:  #90 (line in Coconut source)
    """
    subOperations :: (HasOpenApi sub, IsSubAPI sub api) => Proxy sub -> Proxy api -> Traversal' OpenApi Operation
    -- the operations of a part of an API
    """  #94 (line in Coconut source)
    whole = [(route.parts, route.endpoint) for route in routesOf(api)]  #95 (line in Coconut source)
    missing = [  #96 (line in Coconut source)
        route for route in routesOf(sub) if (route.parts, route.endpoint) not in whole]  #97 (line in Coconut source)
    if missing:  #99 (line in Coconut source)
        raise ValueError(  #100 (line in Coconut source)
            f"not a part of the API: {[*missing[0].parts, missing[0].endpoint]}")  #101 (line in Coconut source)
    return _coconut_tail_call_of(operationsOf)(toOpenApi(sub))  #103 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(subOperations)  #90 (line in Coconut source)


def _document(route: _A.Route) -> OpenApi:  #106 (line in Coconut source)
    return reduce(  #106 (line in Coconut source)
        lambda document, part: _under(part, document),  #107 (line in Coconut source)
        reversed(route.parts),  #108 (line in Coconut source)
        _endpoint(route.endpoint))  #109 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_document)  #106 (line in Coconut source)


if TYPE_CHECKING:  #113 (line in Coconut source)
    @_coconut_tco  #113 (line in Coconut source)
    def _endpoint(end: T.Any) -> OpenApi:  #113 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, _A.Raw, '_A.Raw', 0)  # type: _coconut_matched_fields  #127 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(_A.Verb, _coconut.typing.cast(_A.Verb, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #115 (line in Coconut source)
        if _coconut.is_instance(end, _coconut_case_instance_0):  #115 (line in Coconut source)
            _coconut_case_end_0 = end  #115 (line in Coconut source)
            return _with_responses(  #115 (line in Coconut source)
                _coconut_case_end_0.method, _coconut_case_end_0.contentTypes, {_coconut_case_end_0.status: _coconut_case_end_0.result})  #116 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(_A.UVerb, _coconut.typing.cast(_A.UVerb, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #118 (line in Coconut source)
        if _coconut.is_instance(end, _coconut_case_instance_1):  #118 (line in Coconut source)
            _coconut_case_end_1 = end  #118 (line in Coconut source)
            return _with_responses(  #118 (line in Coconut source)
                _coconut_case_end_1.method, _coconut_case_end_1.contentTypes, _coconut_case_end_1.results)  #119 (line in Coconut source)
        _coconut_case_instance_2 = _coconut.instance_of(_A.StreamOf, _coconut.typing.cast(_A.StreamOf, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #121 (line in Coconut source)
        if _coconut.is_instance(end, _coconut_case_instance_2):  #121 (line in Coconut source)
            _coconut_case_end_2 = end  #121 (line in Coconut source)
            return _with_responses(  #121 (line in Coconut source)
                _coconut_case_end_2.method, [_coconut_case_end_2.contentType,], {_coconut_case_end_2.status: _coconut_case_end_2.result})  #122 (line in Coconut source)
        _coconut_case_instance_3 = _coconut.instance_of(_A.NoContentVerb, _coconut.typing.cast(_A.NoContentVerb, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #124 (line in Coconut source)
        if _coconut.is_instance(end, _coconut_case_instance_3):  #124 (line in Coconut source)
            _coconut_case_end_3 = end  #124 (line in Coconut source)
            return _operation(  #124 (line in Coconut source)
                _coconut_case_end_3.method, {204: Response()}, frozendict())  #125 (line in Coconut source)
        _coconut_case_instance_4 = _coconut.instance_of(_A.Raw, _coconut.typing.cast(_A.Raw, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #127 (line in Coconut source)
        if _coconut.is_instance(end, _coconut_case_instance_4):  #127 (line in Coconut source)
            return OpenApi(paths={"/": PathItem()})  #127 (line in Coconut source)
        _coconut_case_end_4 = end  #128 (line in Coconut source)
        if (defines)(_coconut_case_end_4, "__openApiFor__"):  #128 (line in Coconut source)
            return method(_coconut_case_end_4, "__openApiFor__")(  #128 (line in Coconut source)
                OpenApi())  #129 (line in Coconut source)
        _coconut_case_end_5 = _coconut_sentinel  #131 (line in Coconut source)
        return noInstance("HasOpenApi", _coconut_case_end_5)  #131 (line in Coconut source)


else:  #113 (line in Coconut source)
    @_coconut_tco  #113 (line in Coconut source)
    @_coconut_match_params('0 end', {"end": 'T.Any', "return": 'OpenApi'})  #113 (line in Coconut source)
    def _endpoint(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #113 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #113 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #113 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #113 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #113 (line in Coconut source)
        if not _coconut_match_check_0:  #115 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #115 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("end" in _coconut_match_kwargs)):  #115 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("end")  #115 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_0, _A.Verb):  #115 (line in Coconut source)
                    _coconut_match_set_name_end = _coconut_match_temp_0  #115 (line in Coconut source)
                    if not _coconut_match_kwargs:  #115 (line in Coconut source)
                        _coconut_match_check_0 = True  #115 (line in Coconut source)
            if _coconut_match_check_0:  #115 (line in Coconut source)
                end = _coconut_match_set_name_end  #115 (line in Coconut source)

                return _coconut_tail_call_of(_with_responses)(  #115 (line in Coconut source)
                    end.method, end.contentTypes, {end.status: end.result})  #116 (line in Coconut source)

        if not _coconut_match_check_0:  #118 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #118 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("end" in _coconut_match_kwargs)):  #118 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("end")  #118 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_1, _A.UVerb):  #118 (line in Coconut source)
                    _coconut_match_set_name_end = _coconut_match_temp_1  #118 (line in Coconut source)
                    if not _coconut_match_kwargs:  #118 (line in Coconut source)
                        _coconut_match_check_0 = True  #118 (line in Coconut source)
            if _coconut_match_check_0:  #118 (line in Coconut source)
                end = _coconut_match_set_name_end  #118 (line in Coconut source)

                return _coconut_tail_call_of(_with_responses)(  #118 (line in Coconut source)
                    end.method, end.contentTypes, end.results)  #119 (line in Coconut source)

        if not _coconut_match_check_0:  #121 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #121 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("end" in _coconut_match_kwargs)):  #121 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("end")  #121 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_2, _A.StreamOf):  #121 (line in Coconut source)
                    _coconut_match_set_name_end = _coconut_match_temp_2  #121 (line in Coconut source)
                    if not _coconut_match_kwargs:  #121 (line in Coconut source)
                        _coconut_match_check_0 = True  #121 (line in Coconut source)
            if _coconut_match_check_0:  #121 (line in Coconut source)
                end = _coconut_match_set_name_end  #121 (line in Coconut source)

                return _coconut_tail_call_of(_with_responses)(  #121 (line in Coconut source)
                    end.method, [end.contentType,], {end.status: end.result})  #122 (line in Coconut source)

        if not _coconut_match_check_0:  #124 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #124 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("end" in _coconut_match_kwargs)):  #124 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("end")  #124 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_3, _A.NoContentVerb):  #124 (line in Coconut source)
                    _coconut_match_set_name_end = _coconut_match_temp_3  #124 (line in Coconut source)
                    if not _coconut_match_kwargs:  #124 (line in Coconut source)
                        _coconut_match_check_0 = True  #124 (line in Coconut source)
            if _coconut_match_check_0:  #124 (line in Coconut source)
                end = _coconut_match_set_name_end  #124 (line in Coconut source)

                return _coconut_tail_call_of(_operation)(  #124 (line in Coconut source)
                    end.method, {204: Response()}, frozendict())  #125 (line in Coconut source)

        if not _coconut_match_check_0:  #127 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #127 (line in Coconut source)
            if _coconut_match_args_len == 1:  #127 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0]  #127 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_4, _A.Raw):  #127 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_fields(_coconut_match_temp_4, _A.Raw, '_A.Raw', 0)  # type: _coconut_matched_fields  #127 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #127 (line in Coconut source)
                        if not _coconut_match_kwargs:  #127 (line in Coconut source)
                            _coconut_match_check_0 = True  #127 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_5 is None:  #127 (line in Coconut source)
                        _coconut_match_check_0 = None  #127 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_4, _A.Raw, '_A.Raw', 0, ())  #127 (line in Coconut source)
            if _coconut_match_check_0:  #127 (line in Coconut source)

                return _coconut_tail_call_of(OpenApi)(paths={"/": PathItem()})  #127 (line in Coconut source)

        if not _coconut_match_check_0:  #128 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #128 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("end" in _coconut_match_kwargs)):  #128 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("end")  #128 (line in Coconut source)
                _coconut_match_set_name_end = _coconut_match_temp_6  #128 (line in Coconut source)
                if not _coconut_match_kwargs:  #128 (line in Coconut source)
                    _coconut_match_check_0 = True  #128 (line in Coconut source)
            if _coconut_match_check_0:  #128 (line in Coconut source)
                end = _coconut_match_set_name_end  #128 (line in Coconut source)
                if (defines)(end, "__openApiFor__"):  #128 (line in Coconut source)

                    return _coconut_tail_call_of(method(end, "__openApiFor__"))(  #128 (line in Coconut source)
                        OpenApi())  #129 (line in Coconut source)
                else:  #128 (line in Coconut source)
                    _coconut_match_check_0 = False  #128 (line in Coconut source)

        if not _coconut_match_check_0:  #131 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #131 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("end" in _coconut_match_kwargs)):  #131 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("end")  #131 (line in Coconut source)
                _coconut_match_set_name_end = _coconut_match_temp_7  #131 (line in Coconut source)
                if not _coconut_match_kwargs:  #131 (line in Coconut source)
                    _coconut_match_check_0 = True  #131 (line in Coconut source)
            if _coconut_match_check_0:  #131 (line in Coconut source)
                end = _coconut_match_set_name_end  #131 (line in Coconut source)

                return _coconut_tail_call_of(noInstance)("HasOpenApi", end)  #131 (line in Coconut source)



        if not _coconut_match_check_0:  #113 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _endpoint', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #113 (line in Coconut source)




@_coconut_tco  #134 (line in Coconut source)
def _operation(  #134 (line in Coconut source)
    verb: StdMethod,  #135 (line in Coconut source)
    responses: T.Mapping[int, Response],  #136 (line in Coconut source)
    definitions: Definitions[Schema]  #137 (line in Coconut source)
    ) -> OpenApi:  #138 (line in Coconut source)
    _coconut_where_name_0 = renderStdMethod(verb).decode().lower()  #147 (line in Coconut source)


    return _coconut_tail_call_of(OpenApi)(  #139 (line in Coconut source)
        paths={"/": T.cast(T.Any, PathItem)(**{  #140 (line in Coconut source)
            "head_"  #141 (line in Coconut source)
            if _coconut_where_name_0 == "head"  #142 (line in Coconut source)
            else _coconut_where_name_0: Operation(responses=Responses(responses))})},  #143 (line in Coconut source)
        components=Components(definitions))  #145 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_operation)  #134 (line in Coconut source)


@_coconut_tco  #150 (line in Coconut source)
def _with_responses(  #150 (line in Coconut source)
    verb: StdMethod,  #151 (line in Coconut source)
    ctypes: _coconut.typing.Sequence[T.Type[Accept]],  #152 (line in Coconut source)
    results: T.Mapping[int, T.Any]  #153 (line in Coconut source)
    ) -> OpenApi:  #154 (line in Coconut source)
    _coconut_where_found_0 = {status: _response(ctypes, tp) for status, tp in results.items()}  #166 (line in Coconut source)


    return _coconut_tail_call_of(_operation)(  #155 (line in Coconut source)
        verb,  #156 (line in Coconut source)
        {status: res for status, (_, res) in _coconut_where_found_0.items()},  #157 (line in Coconut source)
        frozendict({  #158 (line in Coconut source)
                name: schema  #160 (line in Coconut source)
                for definitions, _ in _coconut_where_found_0.values()  #161 (line in Coconut source)
                for name, schema in definitions.items()}))  #162 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_responses)  #150 (line in Coconut source)


if TYPE_CHECKING:  #169 (line in Coconut source)
    def _response(ctypes: _coconut.typing.Sequence[T.Type[Accept]], result: T.Any) -> (_coconut.typing.Tuple[Definitions[Schema], Response]):  #169 (line in Coconut source)

        _coconut_case_fields_1 = _coconut_match_fields(None, HeadersOf, 'HeadersOf', 2)  # type: _coconut_matched_fields  #171 (line in Coconut source)
        if _coconut.isinstance(result, HeadersOf):  #171 (line in Coconut source)
            headers = _coconut.data_fields_tuple(_coconut.fields_of(HeadersOf)(result))[0]  #171 (line in Coconut source)
            _coconut_case_result_0 = _coconut.data_fields_tuple(_coconut.fields_of(HeadersOf)(result))[1]  #171 (line in Coconut source)
            _coconut_where_definitions_0, _coconut_where_res_0 = _response(ctypes, _coconut_case_result_0)  #175 (line in Coconut source)
            return (_coconut_where_definitions_0, _coconut_where_res_0._replace(headers={  #171 (line in Coconut source)
                header.headerName: Header(schema=toParamSchema(header.headerType))  #172 (line in Coconut source)
                for header in headers}))  #173 (line in Coconut source)

        _coconut_where_definitions_1, _coconut_where_content_0 = _content(ctypes, result)  #177 (line in Coconut source)


        return (_coconut_where_definitions_1, Response(content=_coconut_where_content_0))  #176 (line in Coconut source)

else:  #169 (line in Coconut source)
    @_coconut_match_params('0 ctypes, result', {"ctypes": '_coconut.typing.Sequence[T.Type[Accept]]', "result": 'T.Any', "return": '(_coconut.typing.Tuple[Definitions[Schema], Response])'})  #169 (line in Coconut source)
    def _response(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #169 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #169 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #169 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #169 (line in Coconut source)
        if not _coconut_match_check_1:  #171 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("ctypes" not in _coconut_match_kwargs):  #171 (line in Coconut source)
                _coconut_match_set_name_ctypes = _coconut_match_args[0]  #171 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[1]  #171 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_8, HeadersOf):  #171 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_fields(_coconut_match_temp_8, HeadersOf, 'HeadersOf', 2)  # type: _coconut_matched_fields  #171 (line in Coconut source)
                    if _coconut_match_temp_9 is not None:  #171 (line in Coconut source)
                        _coconut_match_set_name_headers = _coconut_match_temp_9[0]  #171 (line in Coconut source)
                        _coconut_match_set_name_result = _coconut_match_temp_9[1]  #171 (line in Coconut source)
                        if not _coconut_match_kwargs:  #171 (line in Coconut source)
                            _coconut_match_check_1 = True  #171 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_9 is None:  #171 (line in Coconut source)
                        _coconut_match_check_1 = None  #171 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_8, HeadersOf, 'HeadersOf', 2, ())  #171 (line in Coconut source)
            if _coconut_match_check_1:  #171 (line in Coconut source)
                ctypes = _coconut_match_set_name_ctypes  #171 (line in Coconut source)
                headers = _coconut_match_set_name_headers  #171 (line in Coconut source)
                result = _coconut_match_set_name_result  #171 (line in Coconut source)

                _coconut_where_definitions_0, _coconut_where_res_0 = _response(ctypes, result)  #175 (line in Coconut source)
                return (_coconut_where_definitions_0, _coconut_where_res_0._replace(headers={  #171 (line in Coconut source)
                    header.headerName: Header(schema=toParamSchema(header.headerType))  #172 (line in Coconut source)
                    for header in headers}))  #173 (line in Coconut source)


        if not _coconut_match_check_1:  #176 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("ctypes" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("result" in _coconut_match_kwargs)):  #176 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("ctypes")  #176 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("result")  #176 (line in Coconut source)
                _coconut_match_set_name_ctypes = _coconut_match_temp_10  #176 (line in Coconut source)
                _coconut_match_set_name_result = _coconut_match_temp_11  #176 (line in Coconut source)
                if not _coconut_match_kwargs:  #176 (line in Coconut source)
                    _coconut_match_check_1 = True  #176 (line in Coconut source)
            if _coconut_match_check_1:  #176 (line in Coconut source)
                ctypes = _coconut_match_set_name_ctypes  #176 (line in Coconut source)
                result = _coconut_match_set_name_result  #176 (line in Coconut source)

                _coconut_where_definitions_1, _coconut_where_content_0 = _content(ctypes, result)  #177 (line in Coconut source)


                return (_coconut_where_definitions_1, Response(content=_coconut_where_content_0))  #176 (line in Coconut source)


        if not _coconut_match_check_1:  #169 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _response', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_1 is None and _coconut_match_left_out_1)  #169 (line in Coconut source)




if TYPE_CHECKING:  #180 (line in Coconut source)
    def _content(ctypes: _coconut.typing.Sequence[T.Type[Accept]], tp: T.Any) -> (_coconut.typing.Tuple[Definitions[Schema], T.Mapping[str, MediaTypeObject]]):  #180 (line in Coconut source)
        """A body, in each of the content types that it can have."""  #180 (line in Coconut source)

        _coconut_case_item_0 = tp  #186 (line in Coconut source)
        if _coconut.bool():  #187 (line in Coconut source)
            return (frozendict(), {name: MediaTypeObject() for name in map(_media_name, ctypes)})  #187 (line in Coconut source)
        _coconut_where_definitions_2, _coconut_where_ref_0 = runDeclare(declareSchemaRef(tp))  #192 (line in Coconut source)


        return (  #189 (line in Coconut source)
            _coconut_where_definitions_2, {name: MediaTypeObject(_coconut_where_ref_0) for name in map(_media_name, ctypes)})  #190 (line in Coconut source)

else:  #180 (line in Coconut source)
    @_coconut_match_params('0 ctypes, tp', {"ctypes": '_coconut.typing.Sequence[T.Type[Accept]]', "tp": 'T.Any', "return": '(_coconut.typing.Tuple[Definitions[Schema], T.Mapping[str, MediaTypeObject]])'})  #180 (line in Coconut source)
    def _content(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #180 (line in Coconut source)
        """A body, in each of the content types that it can have."""  #180 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #180 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #180 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #180 (line in Coconut source)
        if not _coconut_match_check_2:  #186 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("ctypes" not in _coconut_match_kwargs):  #186 (line in Coconut source)
                if _coconut_match_args[1] == NoContent:  #186 (line in Coconut source)
                    _coconut_match_set_name_ctypes = _coconut_match_args[0]  #186 (line in Coconut source)
                    if not _coconut_match_kwargs:  #186 (line in Coconut source)
                        _coconut_match_check_2 = True  #186 (line in Coconut source)
            if _coconut_match_check_2:  #186 (line in Coconut source)
                ctypes = _coconut_match_set_name_ctypes  #186 (line in Coconut source)

                return (frozendict(), {name: MediaTypeObject() for name in map(_media_name, ctypes)})  #187 (line in Coconut source)

        if not _coconut_match_check_2:  #189 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("ctypes" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("tp" in _coconut_match_kwargs)):  #189 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("ctypes")  #189 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("tp")  #189 (line in Coconut source)
                _coconut_match_set_name_ctypes = _coconut_match_temp_12  #189 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_13  #189 (line in Coconut source)
                if not _coconut_match_kwargs:  #189 (line in Coconut source)
                    _coconut_match_check_2 = True  #189 (line in Coconut source)
            if _coconut_match_check_2:  #189 (line in Coconut source)
                ctypes = _coconut_match_set_name_ctypes  #189 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #189 (line in Coconut source)

                _coconut_where_definitions_2, _coconut_where_ref_0 = runDeclare(declareSchemaRef(tp))  #192 (line in Coconut source)


                return (_coconut_where_definitions_2, {name: MediaTypeObject(_coconut_where_ref_0) for name in map(_media_name, ctypes)})  #190 (line in Coconut source)


        if _coconut_match_check_2 is False:  #180 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _content', _coconut_match_args, _coconut_match_kwargs)  #180 (line in Coconut source)




@_coconut_tco  #195 (line in Coconut source)
def _media_name(ctype: T.Type[Accept]) -> str:  #195 (line in Coconut source)
    """What a content type is sent as, without the charset, which isn't anything to choose."""  #196 (line in Coconut source)
    _coconut_where_first_0 = ctype.contentTypes()[0]  #200 (line in Coconut source)


    return _coconut_tail_call_of(renderHeader(MediaType(_coconut_where_first_0.mainType, _coconut_where_first_0.subType, {  #197 (line in Coconut source)
        name: x for name, x in _coconut_where_first_0.parameters.items() if name != mk(b"charset")  #198 (line in Coconut source)
        })).decode)()  #199 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_media_name)  #195 (line in Coconut source)


if TYPE_CHECKING:  #203 (line in Coconut source)
    @_coconut_tco  #203 (line in Coconut source)
    def _under(part: T.Any, document: OpenApi) -> OpenApi:  #203 (line in Coconut source)
        """The document of what's under a part of a path."""  #203 (line in Coconut source)

        _coconut_case_fields_2 = _coconut_match_fields(None, _A.Summary, '_A.Summary', 1)  # type: _coconut_matched_fields  #248 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, _A.Description, '_A.Description', 1)  # type: _coconut_matched_fields  #251 (line in Coconut source)
        _coconut_case_fields_4 = _coconut_match_fields(None, _A.OperationId, '_A.OperationId', 1)  # type: _coconut_matched_fields  #257 (line in Coconut source)
        _coconut_case_fields_5 = _coconut_match_fields(None, _A.BasicAuth, '_A.BasicAuth', 2)  # type: _coconut_matched_fields  #264 (line in Coconut source)
        if _coconut.isinstance(part, str):  #206 (line in Coconut source)
            _coconut_case_name_0 = part  #206 (line in Coconut source)
            return prependPath(_coconut_case_name_0, document)  #206 (line in Coconut source)
        _coconut_case_part_0 = part  #207 (line in Coconut source)
        if (defines)(_coconut_case_part_0, "__openApiFor__"):  #209 (line in Coconut source)
            return method(_coconut_case_part_0, "__openApiFor__")(document)  #210 (line in Coconut source)
        _coconut_case_item_1 = part  #211 (line in Coconut source)
        if _coconut.bool():  #211 (line in Coconut source)
            _coconut_case_part_1 = _coconut_sentinel  #211 (line in Coconut source)
            return (_not_found)(_coconut_case_part_1.captureName, (prependPath)("{" + _coconut_case_part_1.captureName + "}", (addParam)(Param(  #212 (line in Coconut source)
                _coconut_case_part_1.captureName,  #213 (line in Coconut source)
                ParamPath(),  #214 (line in Coconut source)
                toParamSchema(_coconut_case_part_1.captureType),  #215 (line in Coconut source)
                _description(getattr(_coconut_case_part_1, "mods", ())),  #216 (line in Coconut source)
                required=True), document)))  #217 (line in Coconut source)
        _coconut_case_instance_5 = _coconut.instance_of(_A.QueryParamOf, _coconut.typing.cast(_A.QueryParamOf, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #219 (line in Coconut source)
        if _coconut.is_instance(part, _coconut_case_instance_5):  #219 (line in Coconut source)
            _coconut_case_part_2 = _coconut_sentinel  #219 (line in Coconut source)
            return (_with_checked)(Param(  #219 (line in Coconut source)
                _coconut_case_part_2.paramName,  #220 (line in Coconut source)
                ParamQuery(),  #221 (line in Coconut source)
                toParamSchema(_coconut_case_part_2.paramType),  #222 (line in Coconut source)
                _description(_coconut_case_part_2.mods),  #223 (line in Coconut source)
                required=isRequired(_coconut_case_part_2.mods)), document)  #224 (line in Coconut source)
        _coconut_case_instance_6 = _coconut.instance_of(_A.QueryParams, _coconut.typing.cast(_A.QueryParams, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #226 (line in Coconut source)
        if _coconut.is_instance(part, _coconut_case_instance_6):  #226 (line in Coconut source)
            _coconut_case_part_3 = _coconut_sentinel  #226 (line in Coconut source)
            return (_with_checked)(Param(  #226 (line in Coconut source)
                _coconut_case_part_3.paramName,  #227 (line in Coconut source)
                ParamQuery(),  #228 (line in Coconut source)
                Schema(OpenApiArray(), items=toParamSchema(_coconut_case_part_3.paramType))), document)  #229 (line in Coconut source)
        _coconut_case_instance_7 = _coconut.instance_of(_A.QueryFlag, _coconut.typing.cast(_A.QueryFlag, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #231 (line in Coconut source)
        if _coconut.is_instance(part, _coconut_case_instance_7):  #231 (line in Coconut source)
            _coconut_case_part_4 = _coconut_sentinel  #231 (line in Coconut source)
            return (_with_checked)(Param(  #231 (line in Coconut source)
                _coconut_case_part_4.paramName,  #232 (line in Coconut source)
                ParamQuery(),  #233 (line in Coconut source)
                Schema(OpenApiBoolean(), default_=False),  #234 (line in Coconut source)
                allowEmptyValue=True), document)  #235 (line in Coconut source)
        _coconut_case_instance_8 = _coconut.instance_of(_A.HeaderOf, _coconut.typing.cast(_A.HeaderOf, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #237 (line in Coconut source)
        if _coconut.is_instance(part, _coconut_case_instance_8):  #237 (line in Coconut source)
            _coconut_case_part_5 = _coconut_sentinel  #237 (line in Coconut source)
            return (_with_checked)(Param(  #237 (line in Coconut source)
                _coconut_case_part_5.headerName,  #238 (line in Coconut source)
                ParamHeader(),  #239 (line in Coconut source)
                toParamSchema(_coconut_case_part_5.headerType),  #240 (line in Coconut source)
                _description(_coconut_case_part_5.mods),  #241 (line in Coconut source)
                required=isRequired(_coconut_case_part_5.mods)), document)  #242 (line in Coconut source)
        _coconut_case_instance_9 = _coconut.instance_of(_A.ReqBodyOf, _coconut.typing.cast(_A.ReqBodyOf, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #244 (line in Coconut source)
        if _coconut.is_instance(part, _coconut_case_instance_9):  #244 (line in Coconut source)
            _coconut_case_part_6 = _coconut_sentinel  #244 (line in Coconut source)
            return _with_body(_coconut_case_part_6.contentTypes, _coconut_case_part_6.bodyType, _description(_coconut_case_part_6.mods), document)  #245 (line in Coconut source)
        _coconut_case_instance_10 = _coconut.instance_of(_A.StreamBody, _coconut.typing.cast(_A.StreamBody, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #246 (line in Coconut source)
        if _coconut.is_instance(part, _coconut_case_instance_10):  #246 (line in Coconut source)
            _coconut_case_part_7 = _coconut_sentinel  #246 (line in Coconut source)
            return _with_body([_coconut_case_part_7.contentType,], _coconut_case_part_7.bodyType, None, document)  #247 (line in Coconut source)
        if _coconut.isinstance(part, _A.Summary):  #248 (line in Coconut source)
            _coconut_case_text_0 = _coconut_sentinel  #248 (line in Coconut source)
            return over(  #248 (line in Coconut source)
                allOperations, lambda op: op._replace(summary=_coconut_case_text_0 + (((__coconut_none_coalesce_0__ if (__coconut_none_coalesce_0__ := op.summary) else "" if __coconut_none_coalesce_0__ is None else __coconut_none_coalesce_0__) if TYPE_CHECKING else "" if (__coconut_none_coalesce_0__ := op.summary) is None else __coconut_none_coalesce_0__))), document)  #249 (line in Coconut source)
        if _coconut.isinstance(part, _A.Description):  #251 (line in Coconut source)
            _coconut_case_text_1 = _coconut_sentinel  #251 (line in Coconut source)
            return over(  #252 (line in Coconut source)
                allOperations,  #253 (line in Coconut source)
                lambda op: op._replace(description=_coconut_case_text_1 + (((__coconut_none_coalesce_1__ if (__coconut_none_coalesce_1__ := op.description) else "" if __coconut_none_coalesce_1__ is None else __coconut_none_coalesce_1__) if TYPE_CHECKING else "" if (__coconut_none_coalesce_1__ := op.description) is None else __coconut_none_coalesce_1__))),  #254 (line in Coconut source)
                document)  #255 (line in Coconut source)
        if _coconut.isinstance(part, _A.OperationId):  #257 (line in Coconut source)
            _coconut_case_name_1 = _coconut_sentinel  #257 (line in Coconut source)
            return over(  #258 (line in Coconut source)
                allOperations,  #259 (line in Coconut source)
                lambda op: op._replace(operationId=_coconut_case_name_1 + (((__coconut_none_coalesce_2__ if (__coconut_none_coalesce_2__ := op.operationId) else "" if __coconut_none_coalesce_2__ is None else __coconut_none_coalesce_2__) if TYPE_CHECKING else "" if (__coconut_none_coalesce_2__ := op.operationId) is None else __coconut_none_coalesce_2__))),  #260 (line in Coconut source)
                document)  #261 (line in Coconut source)
        # (which Haskell's doesn't have)
        if _coconut.isinstance(part, _A.BasicAuth):  #264 (line in Coconut source)
            realm = _coconut_sentinel  #264 (line in Coconut source)
            return (mappend)(OpenApi(components=Components(securitySchemes={  #266 (line in Coconut source)
                realm: SecurityScheme(SecuritySchemeHttp("basic"))})),  #267 (line in Coconut source)
                over(  #264 (line in Coconut source)
                allOperations, lambda op: op._replace(security=[*op.security, {realm: []}]), document))  #265 (line in Coconut source)
        # (what's left either doesn't change what a request is, or can't be described)
        return document  #270 (line in Coconut source)


else:  #203 (line in Coconut source)
    @_coconut_tco  #203 (line in Coconut source)
    @_coconut_match_params('0 part, document', {"part": 'T.Any', "document": 'OpenApi', "return": 'OpenApi'})  #203 (line in Coconut source)
    def _under(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #203 (line in Coconut source)
        """The document of what's under a part of a path."""  #203 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #203 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #203 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #203 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #203 (line in Coconut source)
        if not _coconut_match_check_3:  #206 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #206 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("name" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("document" in _coconut_match_kwargs)):  #206 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("name")  #206 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("document")  #206 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_14, str):  #206 (line in Coconut source)
                    _coconut_match_set_name_name = _coconut_match_temp_14  #206 (line in Coconut source)
                    _coconut_match_set_name_document = _coconut_match_temp_15  #206 (line in Coconut source)
                    if not _coconut_match_kwargs:  #206 (line in Coconut source)
                        _coconut_match_check_3 = True  #206 (line in Coconut source)
            if _coconut_match_check_3:  #206 (line in Coconut source)
                name = _coconut_match_set_name_name  #206 (line in Coconut source)
                document = _coconut_match_set_name_document  #206 (line in Coconut source)

                return _coconut_tail_call_of(prependPath)(name, document)  #206 (line in Coconut source)

        if not _coconut_match_check_3:  #207 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #207 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("part" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("document" in _coconut_match_kwargs)):  #207 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("part")  #207 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("document")  #207 (line in Coconut source)
                _coconut_match_set_name_part = _coconut_match_temp_16  #207 (line in Coconut source)
                _coconut_match_set_name_document = _coconut_match_temp_17  #207 (line in Coconut source)
                if not _coconut_match_kwargs:  #207 (line in Coconut source)
                    _coconut_match_check_3 = True  #207 (line in Coconut source)
            if _coconut_match_check_3:  #207 (line in Coconut source)
                part = _coconut_match_set_name_part  #207 (line in Coconut source)
                document = _coconut_match_set_name_document  #207 (line in Coconut source)
                if (defines)(part, "__openApiFor__"):  #209 (line in Coconut source)

                    return _coconut_tail_call_of(method(part, "__openApiFor__"))(document)  #210 (line in Coconut source)
                else:  #209 (line in Coconut source)
                    _coconut_match_check_3 = False  #207 (line in Coconut source)

        if not _coconut_match_check_3:  #211 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #211 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("part" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("document" in _coconut_match_kwargs)):  #211 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("part")  #211 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("document")  #211 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_18, (_A.CaptureOf, _A.CaptureAll)):  #211 (line in Coconut source)
                    _coconut_match_set_name_part = _coconut_match_temp_18  #211 (line in Coconut source)
                    _coconut_match_set_name_document = _coconut_match_temp_19  #211 (line in Coconut source)
                    if not _coconut_match_kwargs:  #211 (line in Coconut source)
                        _coconut_match_check_3 = True  #211 (line in Coconut source)
            if _coconut_match_check_3:  #211 (line in Coconut source)
                part = _coconut_match_set_name_part  #211 (line in Coconut source)
                document = _coconut_match_set_name_document  #211 (line in Coconut source)

                return _coconut_tail_call_of((_not_found))(part.captureName, (prependPath)("{" + part.captureName + "}",  #218 (line in Coconut source)
                    (addParam)(Param(  #212 (line in Coconut source)
                    part.captureName,  #213 (line in Coconut source)
                    ParamPath(),  #214 (line in Coconut source)
                    toParamSchema(part.captureType),  #215 (line in Coconut source)
                    _description(getattr(part, "mods", ())),  #216 (line in Coconut source)
                    required=True), document)))  #217 (line in Coconut source)

        if not _coconut_match_check_3:  #219 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #219 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("part" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("document" in _coconut_match_kwargs)):  #219 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("part")  #219 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("document")  #219 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_20, _A.QueryParamOf):  #219 (line in Coconut source)
                    _coconut_match_set_name_part = _coconut_match_temp_20  #219 (line in Coconut source)
                    _coconut_match_set_name_document = _coconut_match_temp_21  #219 (line in Coconut source)
                    if not _coconut_match_kwargs:  #219 (line in Coconut source)
                        _coconut_match_check_3 = True  #219 (line in Coconut source)
            if _coconut_match_check_3:  #219 (line in Coconut source)
                part = _coconut_match_set_name_part  #219 (line in Coconut source)
                document = _coconut_match_set_name_document  #219 (line in Coconut source)

                return _coconut_tail_call_of((_with_checked))(Param(  #219 (line in Coconut source)
                    part.paramName,  #220 (line in Coconut source)
                    ParamQuery(),  #221 (line in Coconut source)
                    toParamSchema(part.paramType),  #222 (line in Coconut source)
                    _description(part.mods),  #223 (line in Coconut source)
                    required=isRequired(part.mods)), document)  #224 (line in Coconut source)

        if not _coconut_match_check_3:  #226 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #226 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("part" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("document" in _coconut_match_kwargs)):  #226 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("part")  #226 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("document")  #226 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_22, _A.QueryParams):  #226 (line in Coconut source)
                    _coconut_match_set_name_part = _coconut_match_temp_22  #226 (line in Coconut source)
                    _coconut_match_set_name_document = _coconut_match_temp_23  #226 (line in Coconut source)
                    if not _coconut_match_kwargs:  #226 (line in Coconut source)
                        _coconut_match_check_3 = True  #226 (line in Coconut source)
            if _coconut_match_check_3:  #226 (line in Coconut source)
                part = _coconut_match_set_name_part  #226 (line in Coconut source)
                document = _coconut_match_set_name_document  #226 (line in Coconut source)

                return _coconut_tail_call_of((_with_checked))(Param(  #226 (line in Coconut source)
                    part.paramName,  #227 (line in Coconut source)
                    ParamQuery(),  #228 (line in Coconut source)
                    Schema(OpenApiArray(), items=toParamSchema(part.paramType))), document)  #229 (line in Coconut source)

        if not _coconut_match_check_3:  #231 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #231 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("part" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("document" in _coconut_match_kwargs)):  #231 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("part")  #231 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("document")  #231 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_24, _A.QueryFlag):  #231 (line in Coconut source)
                    _coconut_match_set_name_part = _coconut_match_temp_24  #231 (line in Coconut source)
                    _coconut_match_set_name_document = _coconut_match_temp_25  #231 (line in Coconut source)
                    if not _coconut_match_kwargs:  #231 (line in Coconut source)
                        _coconut_match_check_3 = True  #231 (line in Coconut source)
            if _coconut_match_check_3:  #231 (line in Coconut source)
                part = _coconut_match_set_name_part  #231 (line in Coconut source)
                document = _coconut_match_set_name_document  #231 (line in Coconut source)

                return _coconut_tail_call_of((_with_checked))(Param(  #231 (line in Coconut source)
                    part.paramName,  #232 (line in Coconut source)
                    ParamQuery(),  #233 (line in Coconut source)
                    Schema(OpenApiBoolean(), default_=False),  #234 (line in Coconut source)
                    allowEmptyValue=True), document)  #235 (line in Coconut source)

        if not _coconut_match_check_3:  #237 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #237 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("part" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("document" in _coconut_match_kwargs)):  #237 (line in Coconut source)
                _coconut_match_temp_26 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("part")  #237 (line in Coconut source)
                _coconut_match_temp_27 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("document")  #237 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_26, _A.HeaderOf):  #237 (line in Coconut source)
                    _coconut_match_set_name_part = _coconut_match_temp_26  #237 (line in Coconut source)
                    _coconut_match_set_name_document = _coconut_match_temp_27  #237 (line in Coconut source)
                    if not _coconut_match_kwargs:  #237 (line in Coconut source)
                        _coconut_match_check_3 = True  #237 (line in Coconut source)
            if _coconut_match_check_3:  #237 (line in Coconut source)
                part = _coconut_match_set_name_part  #237 (line in Coconut source)
                document = _coconut_match_set_name_document  #237 (line in Coconut source)

                return _coconut_tail_call_of((_with_checked))(Param(  #237 (line in Coconut source)
                    part.headerName,  #238 (line in Coconut source)
                    ParamHeader(),  #239 (line in Coconut source)
                    toParamSchema(part.headerType),  #240 (line in Coconut source)
                    _description(part.mods),  #241 (line in Coconut source)
                    required=isRequired(part.mods)), document)  #242 (line in Coconut source)

        if not _coconut_match_check_3:  #244 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #244 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("part" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("document" in _coconut_match_kwargs)):  #244 (line in Coconut source)
                _coconut_match_temp_28 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("part")  #244 (line in Coconut source)
                _coconut_match_temp_29 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("document")  #244 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_28, _A.ReqBodyOf):  #244 (line in Coconut source)
                    _coconut_match_set_name_part = _coconut_match_temp_28  #244 (line in Coconut source)
                    _coconut_match_set_name_document = _coconut_match_temp_29  #244 (line in Coconut source)
                    if not _coconut_match_kwargs:  #244 (line in Coconut source)
                        _coconut_match_check_3 = True  #244 (line in Coconut source)
            if _coconut_match_check_3:  #244 (line in Coconut source)
                part = _coconut_match_set_name_part  #244 (line in Coconut source)
                document = _coconut_match_set_name_document  #244 (line in Coconut source)

                return _coconut_tail_call_of(_with_body)(part.contentTypes, part.bodyType, _description(part.mods), document)  #245 (line in Coconut source)

        if not _coconut_match_check_3:  #246 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #246 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("part" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("document" in _coconut_match_kwargs)):  #246 (line in Coconut source)
                _coconut_match_temp_30 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("part")  #246 (line in Coconut source)
                _coconut_match_temp_31 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("document")  #246 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_30, _A.StreamBody):  #246 (line in Coconut source)
                    _coconut_match_set_name_part = _coconut_match_temp_30  #246 (line in Coconut source)
                    _coconut_match_set_name_document = _coconut_match_temp_31  #246 (line in Coconut source)
                    if not _coconut_match_kwargs:  #246 (line in Coconut source)
                        _coconut_match_check_3 = True  #246 (line in Coconut source)
            if _coconut_match_check_3:  #246 (line in Coconut source)
                part = _coconut_match_set_name_part  #246 (line in Coconut source)
                document = _coconut_match_set_name_document  #246 (line in Coconut source)

                return _coconut_tail_call_of(_with_body)([part.contentType,], part.bodyType, None, document)  #247 (line in Coconut source)

        if not _coconut_match_check_3:  #248 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #248 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("document" in _coconut_match_kwargs)):  #248 (line in Coconut source)
                _coconut_match_temp_32 = _coconut_match_args[0]  #248 (line in Coconut source)
                _coconut_match_temp_33 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("document")  #248 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_32, _A.Summary):  #248 (line in Coconut source)
                    _coconut_match_temp_34 = _coconut_match_fields(_coconut_match_temp_32, _A.Summary, '_A.Summary', 1)  # type: _coconut_matched_fields  #248 (line in Coconut source)
                    _coconut_match_set_name_document = _coconut_match_temp_33  #248 (line in Coconut source)
                    if _coconut_match_temp_34 is not None:  #248 (line in Coconut source)
                        _coconut_match_set_name_text = _coconut_match_temp_34[0]  #248 (line in Coconut source)
                        if not _coconut_match_kwargs:  #248 (line in Coconut source)
                            _coconut_match_check_3 = True  #248 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_34 is None:  #248 (line in Coconut source)
                        _coconut_match_check_3 = None  #248 (line in Coconut source)
                        _coconut_match_left_out_2 = (_coconut_match_temp_32, _A.Summary, '_A.Summary', 1, ())  #248 (line in Coconut source)
            if _coconut_match_check_3:  #248 (line in Coconut source)
                text = _coconut_match_set_name_text  #248 (line in Coconut source)
                document = _coconut_match_set_name_document  #248 (line in Coconut source)

                return _coconut_tail_call_of(over)(  #248 (line in Coconut source)
                    allOperations, lambda op: op._replace(summary=text + (((__coconut_none_coalesce_0__ if (__coconut_none_coalesce_0__ := op.summary) else "" if __coconut_none_coalesce_0__ is None else __coconut_none_coalesce_0__) if TYPE_CHECKING else "" if (__coconut_none_coalesce_0__ := op.summary) is None else __coconut_none_coalesce_0__))), document)  #249 (line in Coconut source)

        if not _coconut_match_check_3:  #251 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #251 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("document" in _coconut_match_kwargs)):  #251 (line in Coconut source)
                _coconut_match_temp_35 = _coconut_match_args[0]  #251 (line in Coconut source)
                _coconut_match_temp_36 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("document")  #251 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_35, _A.Description):  #251 (line in Coconut source)
                    _coconut_match_temp_37 = _coconut_match_fields(_coconut_match_temp_35, _A.Description, '_A.Description', 1)  # type: _coconut_matched_fields  #251 (line in Coconut source)
                    _coconut_match_set_name_document = _coconut_match_temp_36  #251 (line in Coconut source)
                    if _coconut_match_temp_37 is not None:  #251 (line in Coconut source)
                        _coconut_match_set_name_text = _coconut_match_temp_37[0]  #251 (line in Coconut source)
                        if not _coconut_match_kwargs:  #251 (line in Coconut source)
                            _coconut_match_check_3 = True  #251 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_37 is None:  #251 (line in Coconut source)
                        _coconut_match_check_3 = None  #251 (line in Coconut source)
                        _coconut_match_left_out_2 = (_coconut_match_temp_35, _A.Description, '_A.Description', 1, ())  #251 (line in Coconut source)
            if _coconut_match_check_3:  #251 (line in Coconut source)
                text = _coconut_match_set_name_text  #251 (line in Coconut source)
                document = _coconut_match_set_name_document  #251 (line in Coconut source)

                return _coconut_tail_call_of(over)(  #252 (line in Coconut source)
                    allOperations,  #253 (line in Coconut source)
                    lambda op: op._replace(description=text + (((__coconut_none_coalesce_1__ if (__coconut_none_coalesce_1__ := op.description) else "" if __coconut_none_coalesce_1__ is None else __coconut_none_coalesce_1__) if TYPE_CHECKING else "" if (__coconut_none_coalesce_1__ := op.description) is None else __coconut_none_coalesce_1__))),  #254 (line in Coconut source)
                    document)  #255 (line in Coconut source)

        if not _coconut_match_check_3:  #257 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #257 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("document" in _coconut_match_kwargs)):  #257 (line in Coconut source)
                _coconut_match_temp_38 = _coconut_match_args[0]  #257 (line in Coconut source)
                _coconut_match_temp_39 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("document")  #257 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_38, _A.OperationId):  #257 (line in Coconut source)
                    _coconut_match_temp_40 = _coconut_match_fields(_coconut_match_temp_38, _A.OperationId, '_A.OperationId', 1)  # type: _coconut_matched_fields  #257 (line in Coconut source)
                    _coconut_match_set_name_document = _coconut_match_temp_39  #257 (line in Coconut source)
                    if _coconut_match_temp_40 is not None:  #257 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_40[0]  #257 (line in Coconut source)
                        if not _coconut_match_kwargs:  #257 (line in Coconut source)
                            _coconut_match_check_3 = True  #257 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_40 is None:  #257 (line in Coconut source)
                        _coconut_match_check_3 = None  #257 (line in Coconut source)
                        _coconut_match_left_out_2 = (_coconut_match_temp_38, _A.OperationId, '_A.OperationId', 1, ())  #257 (line in Coconut source)
            if _coconut_match_check_3:  #257 (line in Coconut source)
                name = _coconut_match_set_name_name  #257 (line in Coconut source)
                document = _coconut_match_set_name_document  #257 (line in Coconut source)

                return _coconut_tail_call_of(over)(  #258 (line in Coconut source)
                    allOperations,  #259 (line in Coconut source)
                    lambda op: op._replace(operationId=name + (((__coconut_none_coalesce_2__ if (__coconut_none_coalesce_2__ := op.operationId) else "" if __coconut_none_coalesce_2__ is None else __coconut_none_coalesce_2__) if TYPE_CHECKING else "" if (__coconut_none_coalesce_2__ := op.operationId) is None else __coconut_none_coalesce_2__))),  #260 (line in Coconut source)
                    document)  #261 (line in Coconut source)


        if not _coconut_match_check_3:  #264 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #264 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("document" in _coconut_match_kwargs)):  #264 (line in Coconut source)
                _coconut_match_temp_41 = _coconut_match_args[0]  #264 (line in Coconut source)
                _coconut_match_temp_42 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("document")  #264 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_41, _A.BasicAuth):  #264 (line in Coconut source)
                    _coconut_match_temp_43 = _coconut_match_fields(_coconut_match_temp_41, _A.BasicAuth, '_A.BasicAuth', 2)  # type: _coconut_matched_fields  #264 (line in Coconut source)
                    _coconut_match_set_name_document = _coconut_match_temp_42  #264 (line in Coconut source)
                    if _coconut_match_temp_43 is not None:  #264 (line in Coconut source)
                        _coconut_match_set_name_realm = _coconut_match_temp_43[0]  #264 (line in Coconut source)
                        if not _coconut_match_kwargs:  #264 (line in Coconut source)
                            _coconut_match_check_3 = True  #264 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_43 is None:  #264 (line in Coconut source)
                        _coconut_match_check_3 = None  #264 (line in Coconut source)
                        _coconut_match_left_out_2 = (_coconut_match_temp_41, _A.BasicAuth, '_A.BasicAuth', 2, ())  #264 (line in Coconut source)
            if _coconut_match_check_3:  #264 (line in Coconut source)
                realm = _coconut_match_set_name_realm  #264 (line in Coconut source)
                document = _coconut_match_set_name_document  #264 (line in Coconut source)

                return _coconut_tail_call_of((mappend))(OpenApi(components=Components(securitySchemes={  #266 (line in Coconut source)
                    realm: SecurityScheme(SecuritySchemeHttp("basic"))})),  #267 (line in Coconut source)
                    over(  #264 (line in Coconut source)
                    allOperations, lambda op: op._replace(security=[*op.security, {realm: []}]), document))  #265 (line in Coconut source)


        if not _coconut_match_check_3:  #270 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #270 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("document" in _coconut_match_kwargs)):  #270 (line in Coconut source)
                _coconut_match_temp_44 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("document")  #270 (line in Coconut source)
                _coconut_match_set_name_document = _coconut_match_temp_44  #270 (line in Coconut source)
                if not _coconut_match_kwargs:  #270 (line in Coconut source)
                    _coconut_match_check_3 = True  #270 (line in Coconut source)
            if _coconut_match_check_3:  #270 (line in Coconut source)
                document = _coconut_match_set_name_document  #270 (line in Coconut source)

                return document  #270 (line in Coconut source)



        if not _coconut_match_check_3:  #203 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _under', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_3 is None and _coconut_match_left_out_2)  #203 (line in Coconut source)




def _description(mods: Modifiers) -> _coconut.typing.Optional[str]:  #273 (line in Coconut source)
    return "".join((mod.description for mod in mods if (isinstance)(mod, _A.Description))) or None  #274 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_description)  #273 (line in Coconut source)


@_coconut_tco  #277 (line in Coconut source)
def addParam(param: Param, document: OpenApi) -> OpenApi:  #277 (line in Coconut source)
    """
    addParam :: Param -> OpenApi -> OpenApi
    -- to every operation
    """  #281 (line in Coconut source)
    return _coconut_tail_call_of(over)(allOperations, lambda op: op._replace(parameters=[param, *op.parameters]), document)  #282 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(addParam)  #277 (line in Coconut source)


@_coconut_tco  #285 (line in Coconut source)
def addRequestBody(body: RequestBody, document: OpenApi) -> OpenApi:  #285 (line in Coconut source)
    """
    addRequestBody :: RequestBody -> OpenApi -> OpenApi
    -- to every operation
    """  #289 (line in Coconut source)
    return _coconut_tail_call_of(over)(allOperations, lambda op: op._replace(requestBody=body), document)  #290 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(addRequestBody)  #285 (line in Coconut source)


@_coconut_tco  #293 (line in Coconut source)
def _with_checked(param: Param, document: OpenApi) -> OpenApi:  #293 (line in Coconut source)
    return _coconut_tail_call_of((_invalid))(param.name,  #296 (line in Coconut source)
        (addParam)(param, document))  #295 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_checked)  #293 (line in Coconut source)


@_coconut_tco  #300 (line in Coconut source)
def _with_body(  #300 (line in Coconut source)
    ctypes: _coconut.typing.Sequence[T.Type[Accept]],  #301 (line in Coconut source)
    tp: T.Any,  #302 (line in Coconut source)
    about: _coconut.typing.Optional[str],  #303 (line in Coconut source)
    document: OpenApi  #304 (line in Coconut source)
    ) -> OpenApi:  #305 (line in Coconut source)
    _coconut_where_definitions_3, _coconut_where_content_1 = _content(ctypes, tp)  #310 (line in Coconut source)


    return _coconut_tail_call_of(mappend)(  #306 (line in Coconut source)
        (_invalid)("body", (addRequestBody)(RequestBody(_coconut_where_content_1, about), document)),  #307 (line in Coconut source)
        OpenApi(components=Components(_coconut_where_definitions_3)))  #308 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_body)  #300 (line in Coconut source)


@_coconut_tco  #313 (line in Coconut source)
def _not_found(name: str, document: OpenApi) -> OpenApi:  #313 (line in Coconut source)
    return _coconut_tail_call_of(setResponseWith)(  #313 (line in Coconut source)
        lambda old, _: old._replace(description=f"`{name}` or {old.description}"),  #314 (line in Coconut source)
        404,  #315 (line in Coconut source)
        pure(Response(f"`{name}` not found")),  #316 (line in Coconut source)
        document)  #317 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_not_found)  #313 (line in Coconut source)


@_coconut_tco  #321 (line in Coconut source)
def _invalid(name: str, document: OpenApi) -> OpenApi:  #321 (line in Coconut source)
    return _coconut_tail_call_of(setResponseWith)(  #321 (line in Coconut source)
        lambda old, _: old._replace(description=f"{old.description} or `{name}`"),  #322 (line in Coconut source)
        400,  #323 (line in Coconut source)
        pure(Response(f"Invalid `{name}`")),  #324 (line in Coconut source)
        document)  #325 (line in Coconut source)


# Tests:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_invalid)  #321 (line in Coconut source)


def bodyTypes(ctype: T.Type[Accept], api: Api[T.Any, T.Any]) -> T.List[T.Any]:  #332 (line in Coconut source)
    """
    type BodyTypes c api = Nub (BodyTypes' c api)
    -- of everything that's sent and received in a content type
    """  #336 (line in Coconut source)
    return list(dict.fromkeys(  #337 (line in Coconut source)
        (unalias(tp)  #338 (line in Coconut source)
        for route in routesOf(api)  #339 (line in Coconut source)
        for ctypes, tp in _coconut_flatten(_coconut.next(_coconut_reiterable(_coconut_func() for _coconut_func in (lambda: map(_body_of, route.parts), lambda: _results_of(route.endpoint))) for route in (route,)))  #340 (line in Coconut source)
        if ctype in ctypes and tp is not NoContent)))  #341 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bodyTypes)  #332 (line in Coconut source)


if TYPE_CHECKING:  #345 (line in Coconut source)
    def _body_of(part: T.Any) -> (_coconut.typing.Tuple[_coconut.typing.Sequence[T.Type[Accept]], T.Any]):  #345 (line in Coconut source)

        _coconut_case_instance_11 = _coconut.instance_of(_A.ReqBodyOf, _coconut.typing.cast(_A.ReqBodyOf, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #347 (line in Coconut source)
        if _coconut.is_instance(part, _coconut_case_instance_11):  #347 (line in Coconut source)
            _coconut_case_part_8 = part  #347 (line in Coconut source)
            return (_coconut_case_part_8.contentTypes, _coconut_case_part_8.bodyType)  #347 (line in Coconut source)
        return ((), None)  #348 (line in Coconut source)


else:  #345 (line in Coconut source)
    @_coconut_match_params('0 part', {"part": 'T.Any', "return": '(_coconut.typing.Tuple[_coconut.typing.Sequence[T.Type[Accept]], T.Any])'})  #345 (line in Coconut source)
    def _body_of(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #345 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #345 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #345 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #345 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #345 (line in Coconut source)
        if not _coconut_match_check_4:  #347 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #347 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("part" in _coconut_match_kwargs)):  #347 (line in Coconut source)
                _coconut_match_temp_45 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("part")  #347 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_45, _A.ReqBodyOf):  #347 (line in Coconut source)
                    _coconut_match_set_name_part = _coconut_match_temp_45  #347 (line in Coconut source)
                    if not _coconut_match_kwargs:  #347 (line in Coconut source)
                        _coconut_match_check_4 = True  #347 (line in Coconut source)
            if _coconut_match_check_4:  #347 (line in Coconut source)
                part = _coconut_match_set_name_part  #347 (line in Coconut source)

                return (part.contentTypes, part.bodyType)  #347 (line in Coconut source)

        if not _coconut_match_check_4:  #348 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #348 (line in Coconut source)
            if _coconut_match_args_len == 1:  #348 (line in Coconut source)
                if not _coconut_match_kwargs:  #348 (line in Coconut source)
                    _coconut_match_check_4 = True  #348 (line in Coconut source)
            if _coconut_match_check_4:  #348 (line in Coconut source)

                return ((), None)  #348 (line in Coconut source)



        if _coconut_match_check_4 is False:  #345 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _body_of', _coconut_match_args, _coconut_match_kwargs)  #345 (line in Coconut source)




if TYPE_CHECKING:  #351 (line in Coconut source)
    def _results_of(end: T.Any) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[_coconut.typing.Sequence[T.Type[Accept]], T.Any])]:  #351 (line in Coconut source)

        _coconut_case_instance_12 = _coconut.instance_of(_A.Verb, _coconut.typing.cast(_A.Verb, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #353 (line in Coconut source)
        if _coconut.is_instance(end, _coconut_case_instance_12):  #353 (line in Coconut source)
            _coconut_case_end_6 = end  #353 (line in Coconut source)
            return [(_coconut_case_end_6.contentTypes, _without_headers(_coconut_case_end_6.result)),]  #353 (line in Coconut source)
        _coconut_case_instance_13 = _coconut.instance_of(_A.UVerb, _coconut.typing.cast(_A.UVerb, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #354 (line in Coconut source)
        if _coconut.is_instance(end, _coconut_case_instance_13):  #355 (line in Coconut source)
            _coconut_case_end_7 = end  #355 (line in Coconut source)
            return [(_coconut_case_end_7.contentTypes, _without_headers(tp)) for tp in _coconut_case_end_7.results.values()]  #355 (line in Coconut source)
        return []  #357 (line in Coconut source)


else:  #351 (line in Coconut source)
    @_coconut_match_params('0 end', {"end": 'T.Any', "return": '_coconut.typing.Sequence[(_coconut.typing.Tuple[_coconut.typing.Sequence[T.Type[Accept]], T.Any])]'})  #351 (line in Coconut source)
    def _results_of(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #351 (line in Coconut source)

        _coconut_match_check_5 = False  # type: _coconut.bool  #351 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #351 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #351 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #351 (line in Coconut source)
        if not _coconut_match_check_5:  #353 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #353 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("end" in _coconut_match_kwargs)):  #353 (line in Coconut source)
                _coconut_match_temp_46 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("end")  #353 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_46, _A.Verb):  #353 (line in Coconut source)
                    _coconut_match_set_name_end = _coconut_match_temp_46  #353 (line in Coconut source)
                    if not _coconut_match_kwargs:  #353 (line in Coconut source)
                        _coconut_match_check_5 = True  #353 (line in Coconut source)
            if _coconut_match_check_5:  #353 (line in Coconut source)
                end = _coconut_match_set_name_end  #353 (line in Coconut source)

                return [(end.contentTypes, _without_headers(end.result)),]  #353 (line in Coconut source)

        if not _coconut_match_check_5:  #354 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #354 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("end" in _coconut_match_kwargs)):  #354 (line in Coconut source)
                _coconut_match_temp_47 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("end")  #354 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_47, _A.UVerb):  #354 (line in Coconut source)
                    _coconut_match_set_name_end = _coconut_match_temp_47  #354 (line in Coconut source)
                    if not _coconut_match_kwargs:  #354 (line in Coconut source)
                        _coconut_match_check_5 = True  #354 (line in Coconut source)
            if _coconut_match_check_5:  #354 (line in Coconut source)
                end = _coconut_match_set_name_end  #354 (line in Coconut source)

                return [(end.contentTypes, _without_headers(tp)) for tp in end.results.values()]  #355 (line in Coconut source)

        if not _coconut_match_check_5:  #357 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #357 (line in Coconut source)
            if _coconut_match_args_len == 1:  #357 (line in Coconut source)
                if not _coconut_match_kwargs:  #357 (line in Coconut source)
                    _coconut_match_check_5 = True  #357 (line in Coconut source)
            if _coconut_match_check_5:  #357 (line in Coconut source)

                return []  #357 (line in Coconut source)



        if _coconut_match_check_5 is False:  #351 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _results_of', _coconut_match_args, _coconut_match_kwargs)  #351 (line in Coconut source)




def _without_headers(result: T.Any) -> T.Any:  #360 (line in Coconut source)
    return (result.result if (isinstance)(result, HeadersOf) else result)  #361 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_without_headers)  #360 (line in Coconut source)


@_coconut_tco  #365 (line in Coconut source)
def validateEveryToJSON(api: Api[T.Any, T.Any]) -> Spec:  #365 (line in Coconut source)
    """
    validateEveryToJSON :: TMap (Every [Typeable, Show, Arbitrary, ToJSON, ToSchema]) (BodyTypes JSON api) => proxy api -> Spec
    -- that whatever is sent and received as JSON fits its schema:
    --  hspec(describe("JSON", validateEveryToJSON(api)))
    """  #370 (line in Coconut source)
    return _coconut_tail_call_of(_every)(api, lambda tp: _coconut_partial(validatePrettyToJSON, tp))  #371 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(validateEveryToJSON)  #365 (line in Coconut source)


@_coconut_tco  #374 (line in Coconut source)
def validateEveryToJSONWithPatternChecker(  #374 (line in Coconut source)
    checker: _coconut.typing.Callable[[str, str], bool],  #375 (line in Coconut source)
    api: Api[T.Any, T.Any]  #376 (line in Coconut source)
    ) -> Spec:  #377 (line in Coconut source)
    """
    validateEveryToJSONWithPatternChecker :: TMap (Every [Typeable, Show, Arbitrary, ToJSON, ToSchema]) (BodyTypes JSON api) => (Pattern -> Text -> Bool) -> proxy api -> Spec
    """  #380 (line in Coconut source)
    return _coconut_tail_call_of(_every)(  #381 (line in Coconut source)
        api,  #382 (line in Coconut source)
        lambda tp: _coconut_partial(renderValidationErrors,  #383 (line in Coconut source)
            _coconut_partial(validateToJSONWithPatternChecker, checker, tp), tp))  #384 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(validateEveryToJSONWithPatternChecker)  #374 (line in Coconut source)


@_coconut_tco  #389 (line in Coconut source)
def _every(api: Api[T.Any, T.Any], explain: _coconut.typing.Callable[[T.Any], _coconut.typing.Callable[[T.Any], Maybe[str]]]) -> Spec:  #389 (line in Coconut source)
    return _coconut_tail_call_of(describe)("ToJSON matches ToSchema", *(  #390 (line in Coconut source)
        prop(_name(tp), forAll(arbitrary(tp), _coconut_base_compose(explain(tp), (_none_wrong, 0, False))))  #391 (line in Coconut source)
        for tp in bodyTypes(JSON, api)))  #392 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_every)  #389 (line in Coconut source)


def _name(tp: T.Any) -> str:  #396 (line in Coconut source)
    return tp.__name__ if (isinstance)(tp, type) else str(tp)  #396 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_name)  #396 (line in Coconut source)


@_coconut_tco  #399 (line in Coconut source)
def _none_wrong(explanation: Maybe[str]) -> Property:  #399 (line in Coconut source)
    return _coconut_tail_call_of(maybe)(_property(True), lambda text: counterexample(text, False), explanation)  #400 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_none_wrong)  #399 (line in Coconut source)


__all__ = [  #403 (line in Coconut source)
    "toOpenApi",  #404 (line in Coconut source)
    "subOperations",  #405 (line in Coconut source)
    "addParam",  #406 (line in Coconut source)
    "addRequestBody",  #407 (line in Coconut source)
    "bodyTypes",  #408 (line in Coconut source)
    "validateEveryToJSON",  #409 (line in Coconut source)
    "validateEveryToJSONWithPatternChecker"]  #410 (line in Coconut source)
