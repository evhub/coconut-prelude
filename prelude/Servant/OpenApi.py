#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xa4508441

# Compiled with Coconut version 3.4.0-post_dev117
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
    _coconut_header_info = ('3.4.0-post_dev117', '39', True)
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
from prelude.Servant.Auth import Auth  #71 (line in Coconut source)
from prelude.Servant.Auth import BasicAuth  #71 (line in Coconut source)
from prelude.Servant.Auth import Cookie  #71 (line in Coconut source)
from prelude.Servant.Auth import JWT  #71 (line in Coconut source)
from prelude.Test.Hspec import describe  #72 (line in Coconut source)
from prelude.Test.Hspec import Spec  #72 (line in Coconut source)
from prelude.Test.Hspec.QuickCheck import prop  #73 (line in Coconut source)
from prelude.Test.QuickCheck import arbitrary  #74 (line in Coconut source)
from prelude.Test.QuickCheck import counterexample  #74 (line in Coconut source)
from prelude.Test.QuickCheck import forAll  #74 (line in Coconut source)
from prelude.Test.QuickCheck import property as _property  #74 (line in Coconut source)
from prelude.Test.QuickCheck import Property  #74 (line in Coconut source)
from prelude.util import unalias  #81 (line in Coconut source)


def toOpenApi(api: Api[T.Any, T.Any]) -> OpenApi:  #84 (line in Coconut source)
    """
    toOpenApi :: HasOpenApi api => Proxy api -> OpenApi
    """  #87 (line in Coconut source)
    return reduce(mappend, map(_document, routesOf(api)), OpenApi())  #88 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toOpenApi)  #84 (line in Coconut source)


@_coconut_tco  #91 (line in Coconut source)
def subOperations(sub: Api[T.Any, T.Any], api: Api[T.Any, T.Any]) -> Traversal:  #91 (line in Coconut source)
    """
    subOperations :: (HasOpenApi sub, IsSubAPI sub api) => Proxy sub -> Proxy api -> Traversal' OpenApi Operation
    -- the operations of a part of an API
    """  #95 (line in Coconut source)
    whole = [(route.parts, route.endpoint) for route in routesOf(api)]  #96 (line in Coconut source)
    missing = [  #97 (line in Coconut source)
        route for route in routesOf(sub) if (route.parts, route.endpoint) not in whole]  #98 (line in Coconut source)
    if missing:  #100 (line in Coconut source)
        raise ValueError(  #101 (line in Coconut source)
            f"not a part of the API: {[*missing[0].parts, missing[0].endpoint]}")  #102 (line in Coconut source)
    return _coconut_tail_call_of(operationsOf)(toOpenApi(sub))  #104 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(subOperations)  #91 (line in Coconut source)


def _document(route: _A.Route) -> OpenApi:  #107 (line in Coconut source)
    return reduce(  #107 (line in Coconut source)
        lambda document, part: _under(part, document),  #108 (line in Coconut source)
        reversed(route.parts),  #109 (line in Coconut source)
        _endpoint(route.endpoint))  #110 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_document)  #107 (line in Coconut source)


if TYPE_CHECKING:  #114 (line in Coconut source)
    @_coconut_tco  #114 (line in Coconut source)
    def _endpoint(end: T.Any) -> OpenApi:  #114 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, _A.Raw, '_A.Raw', 0)  # type: _coconut_matched_fields  #128 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(_A.Verb, _coconut.typing.cast(_A.Verb, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #116 (line in Coconut source)
        if _coconut.is_instance(end, _coconut_case_instance_0):  #116 (line in Coconut source)
            _coconut_case_end_0 = end  #116 (line in Coconut source)
            return _with_responses(  #116 (line in Coconut source)
                _coconut_case_end_0.method, _coconut_case_end_0.contentTypes, {_coconut_case_end_0.status: _coconut_case_end_0.result})  #117 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(_A.UVerb, _coconut.typing.cast(_A.UVerb, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #119 (line in Coconut source)
        if _coconut.is_instance(end, _coconut_case_instance_1):  #119 (line in Coconut source)
            _coconut_case_end_1 = end  #119 (line in Coconut source)
            return _with_responses(  #119 (line in Coconut source)
                _coconut_case_end_1.method, _coconut_case_end_1.contentTypes, _coconut_case_end_1.results)  #120 (line in Coconut source)
        _coconut_case_instance_2 = _coconut.instance_of(_A.StreamOf, _coconut.typing.cast(_A.StreamOf, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #122 (line in Coconut source)
        if _coconut.is_instance(end, _coconut_case_instance_2):  #122 (line in Coconut source)
            _coconut_case_end_2 = end  #122 (line in Coconut source)
            return _with_responses(  #122 (line in Coconut source)
                _coconut_case_end_2.method, [_coconut_case_end_2.contentType,], {_coconut_case_end_2.status: _coconut_case_end_2.result})  #123 (line in Coconut source)
        _coconut_case_instance_3 = _coconut.instance_of(_A.NoContentVerb, _coconut.typing.cast(_A.NoContentVerb, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #125 (line in Coconut source)
        if _coconut.is_instance(end, _coconut_case_instance_3):  #125 (line in Coconut source)
            _coconut_case_end_3 = end  #125 (line in Coconut source)
            return _operation(  #125 (line in Coconut source)
                _coconut_case_end_3.method, {204: Response()}, frozendict())  #126 (line in Coconut source)
        _coconut_case_instance_4 = _coconut.instance_of(_A.Raw, _coconut.typing.cast(_A.Raw, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #128 (line in Coconut source)
        if _coconut.is_instance(end, _coconut_case_instance_4):  #128 (line in Coconut source)
            return OpenApi(paths={"/": PathItem()})  #128 (line in Coconut source)
        _coconut_case_end_4 = end  #129 (line in Coconut source)
        if (defines)(_coconut_case_end_4, "__openApiFor__"):  #129 (line in Coconut source)
            return method(_coconut_case_end_4, "__openApiFor__")(  #129 (line in Coconut source)
                OpenApi())  #130 (line in Coconut source)
        _coconut_case_end_5 = _coconut_sentinel  #132 (line in Coconut source)
        return noInstance("HasOpenApi", _coconut_case_end_5)  #132 (line in Coconut source)


else:  #114 (line in Coconut source)
    @_coconut_tco  #114 (line in Coconut source)
    @_coconut_match_params('0 end', {"end": 'T.Any', "return": 'OpenApi'})  #114 (line in Coconut source)
    def _endpoint(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #114 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #114 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #114 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #114 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #114 (line in Coconut source)
        if not _coconut_match_check_0:  #116 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #116 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("end" in _coconut_match_kwargs)):  #116 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("end")  #116 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_0, _A.Verb):  #116 (line in Coconut source)
                    _coconut_match_set_name_end = _coconut_match_temp_0  #116 (line in Coconut source)
                    if not _coconut_match_kwargs:  #116 (line in Coconut source)
                        _coconut_match_check_0 = True  #116 (line in Coconut source)
            if _coconut_match_check_0:  #116 (line in Coconut source)
                end = _coconut_match_set_name_end  #116 (line in Coconut source)

                return _coconut_tail_call_of(_with_responses)(  #116 (line in Coconut source)
                    end.method, end.contentTypes, {end.status: end.result})  #117 (line in Coconut source)

        if not _coconut_match_check_0:  #119 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #119 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("end" in _coconut_match_kwargs)):  #119 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("end")  #119 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_1, _A.UVerb):  #119 (line in Coconut source)
                    _coconut_match_set_name_end = _coconut_match_temp_1  #119 (line in Coconut source)
                    if not _coconut_match_kwargs:  #119 (line in Coconut source)
                        _coconut_match_check_0 = True  #119 (line in Coconut source)
            if _coconut_match_check_0:  #119 (line in Coconut source)
                end = _coconut_match_set_name_end  #119 (line in Coconut source)

                return _coconut_tail_call_of(_with_responses)(  #119 (line in Coconut source)
                    end.method, end.contentTypes, end.results)  #120 (line in Coconut source)

        if not _coconut_match_check_0:  #122 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #122 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("end" in _coconut_match_kwargs)):  #122 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("end")  #122 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_2, _A.StreamOf):  #122 (line in Coconut source)
                    _coconut_match_set_name_end = _coconut_match_temp_2  #122 (line in Coconut source)
                    if not _coconut_match_kwargs:  #122 (line in Coconut source)
                        _coconut_match_check_0 = True  #122 (line in Coconut source)
            if _coconut_match_check_0:  #122 (line in Coconut source)
                end = _coconut_match_set_name_end  #122 (line in Coconut source)

                return _coconut_tail_call_of(_with_responses)(  #122 (line in Coconut source)
                    end.method, [end.contentType,], {end.status: end.result})  #123 (line in Coconut source)

        if not _coconut_match_check_0:  #125 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #125 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("end" in _coconut_match_kwargs)):  #125 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("end")  #125 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_3, _A.NoContentVerb):  #125 (line in Coconut source)
                    _coconut_match_set_name_end = _coconut_match_temp_3  #125 (line in Coconut source)
                    if not _coconut_match_kwargs:  #125 (line in Coconut source)
                        _coconut_match_check_0 = True  #125 (line in Coconut source)
            if _coconut_match_check_0:  #125 (line in Coconut source)
                end = _coconut_match_set_name_end  #125 (line in Coconut source)

                return _coconut_tail_call_of(_operation)(  #125 (line in Coconut source)
                    end.method, {204: Response()}, frozendict())  #126 (line in Coconut source)

        if not _coconut_match_check_0:  #128 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #128 (line in Coconut source)
            if _coconut_match_args_len == 1:  #128 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0]  #128 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_4, _A.Raw):  #128 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_fields(_coconut_match_temp_4, _A.Raw, '_A.Raw', 0)  # type: _coconut_matched_fields  #128 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #128 (line in Coconut source)
                        if not _coconut_match_kwargs:  #128 (line in Coconut source)
                            _coconut_match_check_0 = True  #128 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_5 is None:  #128 (line in Coconut source)
                        _coconut_match_check_0 = None  #128 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_4, _A.Raw, '_A.Raw', 0, ())  #128 (line in Coconut source)
            if _coconut_match_check_0:  #128 (line in Coconut source)

                return _coconut_tail_call_of(OpenApi)(paths={"/": PathItem()})  #128 (line in Coconut source)

        if not _coconut_match_check_0:  #129 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #129 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("end" in _coconut_match_kwargs)):  #129 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("end")  #129 (line in Coconut source)
                _coconut_match_set_name_end = _coconut_match_temp_6  #129 (line in Coconut source)
                if not _coconut_match_kwargs:  #129 (line in Coconut source)
                    _coconut_match_check_0 = True  #129 (line in Coconut source)
            if _coconut_match_check_0:  #129 (line in Coconut source)
                end = _coconut_match_set_name_end  #129 (line in Coconut source)
                if (defines)(end, "__openApiFor__"):  #129 (line in Coconut source)

                    return _coconut_tail_call_of(method(end, "__openApiFor__"))(  #129 (line in Coconut source)
                        OpenApi())  #130 (line in Coconut source)
                else:  #129 (line in Coconut source)
                    _coconut_match_check_0 = False  #129 (line in Coconut source)

        if not _coconut_match_check_0:  #132 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #132 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("end" in _coconut_match_kwargs)):  #132 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("end")  #132 (line in Coconut source)
                _coconut_match_set_name_end = _coconut_match_temp_7  #132 (line in Coconut source)
                if not _coconut_match_kwargs:  #132 (line in Coconut source)
                    _coconut_match_check_0 = True  #132 (line in Coconut source)
            if _coconut_match_check_0:  #132 (line in Coconut source)
                end = _coconut_match_set_name_end  #132 (line in Coconut source)

                return _coconut_tail_call_of(noInstance)("HasOpenApi", end)  #132 (line in Coconut source)



        if not _coconut_match_check_0:  #114 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _endpoint', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #114 (line in Coconut source)




@_coconut_tco  #135 (line in Coconut source)
def _operation(  #135 (line in Coconut source)
    verb: StdMethod,  #136 (line in Coconut source)
    responses: T.Mapping[int, Response],  #137 (line in Coconut source)
    definitions: Definitions[Schema]  #138 (line in Coconut source)
    ) -> OpenApi:  #139 (line in Coconut source)
    _coconut_where_name_0 = renderStdMethod(verb).decode().lower()  #148 (line in Coconut source)


    return _coconut_tail_call_of(OpenApi)(  #140 (line in Coconut source)
        paths={"/": T.cast(T.Any, PathItem)(**{  #141 (line in Coconut source)
            "head_"  #142 (line in Coconut source)
            if _coconut_where_name_0 == "head"  #143 (line in Coconut source)
            else _coconut_where_name_0: Operation(responses=Responses(responses))})},  #144 (line in Coconut source)
        components=Components(definitions))  #146 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_operation)  #135 (line in Coconut source)


@_coconut_tco  #151 (line in Coconut source)
def _with_responses(  #151 (line in Coconut source)
    verb: StdMethod,  #152 (line in Coconut source)
    ctypes: _coconut.typing.Sequence[T.Type[Accept]],  #153 (line in Coconut source)
    results: T.Mapping[int, T.Any]  #154 (line in Coconut source)
    ) -> OpenApi:  #155 (line in Coconut source)
    _coconut_where_found_0 = {status: _response(ctypes, tp) for status, tp in results.items()}  #167 (line in Coconut source)


    return _coconut_tail_call_of(_operation)(  #156 (line in Coconut source)
        verb,  #157 (line in Coconut source)
        {status: res for status, (_, res) in _coconut_where_found_0.items()},  #158 (line in Coconut source)
        frozendict({  #159 (line in Coconut source)
                name: schema  #161 (line in Coconut source)
                for definitions, _ in _coconut_where_found_0.values()  #162 (line in Coconut source)
                for name, schema in definitions.items()}))  #163 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_responses)  #151 (line in Coconut source)


if TYPE_CHECKING:  #170 (line in Coconut source)
    def _response(ctypes: _coconut.typing.Sequence[T.Type[Accept]], result: T.Any) -> (_coconut.typing.Tuple[Definitions[Schema], Response]):  #170 (line in Coconut source)

        _coconut_case_fields_1 = _coconut_match_fields(None, HeadersOf, 'HeadersOf', 2)  # type: _coconut_matched_fields  #172 (line in Coconut source)
        if _coconut.isinstance(result, HeadersOf):  #172 (line in Coconut source)
            headers = _coconut.data_fields_tuple(_coconut.fields_of(HeadersOf)(result))[0]  #172 (line in Coconut source)
            _coconut_case_result_0 = _coconut.data_fields_tuple(_coconut.fields_of(HeadersOf)(result))[1]  #172 (line in Coconut source)
            _coconut_where_definitions_0, _coconut_where_res_0 = _response(ctypes, _coconut_case_result_0)  #176 (line in Coconut source)
            return (_coconut_where_definitions_0, _coconut_where_res_0._replace(headers={  #172 (line in Coconut source)
                header.headerName: Header(schema=toParamSchema(header.headerType))  #173 (line in Coconut source)
                for header in headers}))  #174 (line in Coconut source)

        _coconut_where_definitions_1, _coconut_where_content_0 = _content(ctypes, result)  #178 (line in Coconut source)


        return (_coconut_where_definitions_1, Response(content=_coconut_where_content_0))  #177 (line in Coconut source)

else:  #170 (line in Coconut source)
    @_coconut_match_params('0 ctypes, result', {"ctypes": '_coconut.typing.Sequence[T.Type[Accept]]', "result": 'T.Any', "return": '(_coconut.typing.Tuple[Definitions[Schema], Response])'})  #170 (line in Coconut source)
    def _response(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #170 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #170 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #170 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #170 (line in Coconut source)
        if not _coconut_match_check_1:  #172 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("ctypes" not in _coconut_match_kwargs):  #172 (line in Coconut source)
                _coconut_match_set_name_ctypes = _coconut_match_args[0]  #172 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[1]  #172 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_8, HeadersOf):  #172 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_fields(_coconut_match_temp_8, HeadersOf, 'HeadersOf', 2)  # type: _coconut_matched_fields  #172 (line in Coconut source)
                    if _coconut_match_temp_9 is not None:  #172 (line in Coconut source)
                        _coconut_match_set_name_headers = _coconut_match_temp_9[0]  #172 (line in Coconut source)
                        _coconut_match_set_name_result = _coconut_match_temp_9[1]  #172 (line in Coconut source)
                        if not _coconut_match_kwargs:  #172 (line in Coconut source)
                            _coconut_match_check_1 = True  #172 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_9 is None:  #172 (line in Coconut source)
                        _coconut_match_check_1 = None  #172 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_8, HeadersOf, 'HeadersOf', 2, ())  #172 (line in Coconut source)
            if _coconut_match_check_1:  #172 (line in Coconut source)
                ctypes = _coconut_match_set_name_ctypes  #172 (line in Coconut source)
                headers = _coconut_match_set_name_headers  #172 (line in Coconut source)
                result = _coconut_match_set_name_result  #172 (line in Coconut source)

                _coconut_where_definitions_0, _coconut_where_res_0 = _response(ctypes, result)  #176 (line in Coconut source)
                return (_coconut_where_definitions_0, _coconut_where_res_0._replace(headers={  #172 (line in Coconut source)
                    header.headerName: Header(schema=toParamSchema(header.headerType))  #173 (line in Coconut source)
                    for header in headers}))  #174 (line in Coconut source)


        if not _coconut_match_check_1:  #177 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("ctypes" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("result" in _coconut_match_kwargs)):  #177 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("ctypes")  #177 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("result")  #177 (line in Coconut source)
                _coconut_match_set_name_ctypes = _coconut_match_temp_10  #177 (line in Coconut source)
                _coconut_match_set_name_result = _coconut_match_temp_11  #177 (line in Coconut source)
                if not _coconut_match_kwargs:  #177 (line in Coconut source)
                    _coconut_match_check_1 = True  #177 (line in Coconut source)
            if _coconut_match_check_1:  #177 (line in Coconut source)
                ctypes = _coconut_match_set_name_ctypes  #177 (line in Coconut source)
                result = _coconut_match_set_name_result  #177 (line in Coconut source)

                _coconut_where_definitions_1, _coconut_where_content_0 = _content(ctypes, result)  #178 (line in Coconut source)


                return (_coconut_where_definitions_1, Response(content=_coconut_where_content_0))  #177 (line in Coconut source)


        if not _coconut_match_check_1:  #170 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _response', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_1 is None and _coconut_match_left_out_1)  #170 (line in Coconut source)




if TYPE_CHECKING:  #181 (line in Coconut source)
    def _content(ctypes: _coconut.typing.Sequence[T.Type[Accept]], tp: T.Any) -> (_coconut.typing.Tuple[Definitions[Schema], T.Mapping[str, MediaTypeObject]]):  #181 (line in Coconut source)
        """A body, in each of the content types that it can have."""  #181 (line in Coconut source)

        _coconut_case_item_0 = tp  #187 (line in Coconut source)
        if _coconut.bool():  #188 (line in Coconut source)
            return (frozendict(), {name: MediaTypeObject() for name in map(_media_name, ctypes)})  #188 (line in Coconut source)
        _coconut_where_definitions_2, _coconut_where_ref_0 = runDeclare(declareSchemaRef(tp))  #193 (line in Coconut source)


        return (  #190 (line in Coconut source)
            _coconut_where_definitions_2, {name: MediaTypeObject(_coconut_where_ref_0) for name in map(_media_name, ctypes)})  #191 (line in Coconut source)

else:  #181 (line in Coconut source)
    @_coconut_match_params('0 ctypes, tp', {"ctypes": '_coconut.typing.Sequence[T.Type[Accept]]', "tp": 'T.Any', "return": '(_coconut.typing.Tuple[Definitions[Schema], T.Mapping[str, MediaTypeObject]])'})  #181 (line in Coconut source)
    def _content(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #181 (line in Coconut source)
        """A body, in each of the content types that it can have."""  #181 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #181 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #181 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #181 (line in Coconut source)
        if not _coconut_match_check_2:  #187 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("ctypes" not in _coconut_match_kwargs):  #187 (line in Coconut source)
                if _coconut_match_args[1] == NoContent:  #187 (line in Coconut source)
                    _coconut_match_set_name_ctypes = _coconut_match_args[0]  #187 (line in Coconut source)
                    if not _coconut_match_kwargs:  #187 (line in Coconut source)
                        _coconut_match_check_2 = True  #187 (line in Coconut source)
            if _coconut_match_check_2:  #187 (line in Coconut source)
                ctypes = _coconut_match_set_name_ctypes  #187 (line in Coconut source)

                return (frozendict(), {name: MediaTypeObject() for name in map(_media_name, ctypes)})  #188 (line in Coconut source)

        if not _coconut_match_check_2:  #190 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("ctypes" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("tp" in _coconut_match_kwargs)):  #190 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("ctypes")  #190 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("tp")  #190 (line in Coconut source)
                _coconut_match_set_name_ctypes = _coconut_match_temp_12  #190 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_13  #190 (line in Coconut source)
                if not _coconut_match_kwargs:  #190 (line in Coconut source)
                    _coconut_match_check_2 = True  #190 (line in Coconut source)
            if _coconut_match_check_2:  #190 (line in Coconut source)
                ctypes = _coconut_match_set_name_ctypes  #190 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #190 (line in Coconut source)

                _coconut_where_definitions_2, _coconut_where_ref_0 = runDeclare(declareSchemaRef(tp))  #193 (line in Coconut source)


                return (_coconut_where_definitions_2, {name: MediaTypeObject(_coconut_where_ref_0) for name in map(_media_name, ctypes)})  #191 (line in Coconut source)


        if _coconut_match_check_2 is False:  #181 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _content', _coconut_match_args, _coconut_match_kwargs)  #181 (line in Coconut source)




@_coconut_tco  #196 (line in Coconut source)
def _media_name(ctype: T.Type[Accept]) -> str:  #196 (line in Coconut source)
    """What a content type is sent as, without the charset, which isn't anything to choose."""  #197 (line in Coconut source)
    _coconut_where_first_0 = ctype.contentTypes()[0]  #201 (line in Coconut source)


    return _coconut_tail_call_of(renderHeader(MediaType(_coconut_where_first_0.mainType, _coconut_where_first_0.subType, {  #198 (line in Coconut source)
        name: x for name, x in _coconut_where_first_0.parameters.items() if name != mk(b"charset")  #199 (line in Coconut source)
        })).decode)()  #200 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_media_name)  #196 (line in Coconut source)


if TYPE_CHECKING:  #204 (line in Coconut source)
    @_coconut_tco  #204 (line in Coconut source)
    def _under(part: T.Any, document: OpenApi) -> OpenApi:  #204 (line in Coconut source)
        """The document of what's under a part of a path."""  #204 (line in Coconut source)

        _coconut_case_fields_2 = _coconut_match_fields(None, _A.Summary, '_A.Summary', 1)  # type: _coconut_matched_fields  #249 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, _A.Description, '_A.Description', 1)  # type: _coconut_matched_fields  #252 (line in Coconut source)
        _coconut_case_fields_4 = _coconut_match_fields(None, _A.OperationId, '_A.OperationId', 1)  # type: _coconut_matched_fields  #258 (line in Coconut source)
        _coconut_case_fields_5 = _coconut_match_fields(None, _A.BasicAuth, '_A.BasicAuth', 2)  # type: _coconut_matched_fields  #265 (line in Coconut source)
        if _coconut.isinstance(part, str):  #207 (line in Coconut source)
            _coconut_case_name_0 = part  #207 (line in Coconut source)
            return prependPath(_coconut_case_name_0, document)  #207 (line in Coconut source)
        _coconut_case_part_0 = part  #208 (line in Coconut source)
        if (defines)(_coconut_case_part_0, "__openApiFor__"):  #210 (line in Coconut source)
            return method(_coconut_case_part_0, "__openApiFor__")(document)  #211 (line in Coconut source)
        _coconut_case_item_1 = part  #212 (line in Coconut source)
        if _coconut.bool():  #212 (line in Coconut source)
            _coconut_case_part_1 = _coconut_sentinel  #212 (line in Coconut source)
            return (_not_found)(_coconut_case_part_1.captureName, (prependPath)("{" + _coconut_case_part_1.captureName + "}", (addParam)(Param(  #213 (line in Coconut source)
                _coconut_case_part_1.captureName,  #214 (line in Coconut source)
                ParamPath(),  #215 (line in Coconut source)
                toParamSchema(_coconut_case_part_1.captureType),  #216 (line in Coconut source)
                _description(getattr(_coconut_case_part_1, "mods", ())),  #217 (line in Coconut source)
                required=True), document)))  #218 (line in Coconut source)
        _coconut_case_instance_5 = _coconut.instance_of(_A.QueryParamOf, _coconut.typing.cast(_A.QueryParamOf, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #220 (line in Coconut source)
        if _coconut.is_instance(part, _coconut_case_instance_5):  #220 (line in Coconut source)
            _coconut_case_part_2 = _coconut_sentinel  #220 (line in Coconut source)
            return (_with_checked)(Param(  #220 (line in Coconut source)
                _coconut_case_part_2.paramName,  #221 (line in Coconut source)
                ParamQuery(),  #222 (line in Coconut source)
                toParamSchema(_coconut_case_part_2.paramType),  #223 (line in Coconut source)
                _description(_coconut_case_part_2.mods),  #224 (line in Coconut source)
                required=isRequired(_coconut_case_part_2.mods)), document)  #225 (line in Coconut source)
        _coconut_case_instance_6 = _coconut.instance_of(_A.QueryParams, _coconut.typing.cast(_A.QueryParams, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #227 (line in Coconut source)
        if _coconut.is_instance(part, _coconut_case_instance_6):  #227 (line in Coconut source)
            _coconut_case_part_3 = _coconut_sentinel  #227 (line in Coconut source)
            return (_with_checked)(Param(  #227 (line in Coconut source)
                _coconut_case_part_3.paramName,  #228 (line in Coconut source)
                ParamQuery(),  #229 (line in Coconut source)
                Schema(OpenApiArray(), items=toParamSchema(_coconut_case_part_3.paramType))), document)  #230 (line in Coconut source)
        _coconut_case_instance_7 = _coconut.instance_of(_A.QueryFlag, _coconut.typing.cast(_A.QueryFlag, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #232 (line in Coconut source)
        if _coconut.is_instance(part, _coconut_case_instance_7):  #232 (line in Coconut source)
            _coconut_case_part_4 = _coconut_sentinel  #232 (line in Coconut source)
            return (_with_checked)(Param(  #232 (line in Coconut source)
                _coconut_case_part_4.paramName,  #233 (line in Coconut source)
                ParamQuery(),  #234 (line in Coconut source)
                Schema(OpenApiBoolean(), default_=False),  #235 (line in Coconut source)
                allowEmptyValue=True), document)  #236 (line in Coconut source)
        _coconut_case_instance_8 = _coconut.instance_of(_A.HeaderOf, _coconut.typing.cast(_A.HeaderOf, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #238 (line in Coconut source)
        if _coconut.is_instance(part, _coconut_case_instance_8):  #238 (line in Coconut source)
            _coconut_case_part_5 = _coconut_sentinel  #238 (line in Coconut source)
            return (_with_checked)(Param(  #238 (line in Coconut source)
                _coconut_case_part_5.headerName,  #239 (line in Coconut source)
                ParamHeader(),  #240 (line in Coconut source)
                toParamSchema(_coconut_case_part_5.headerType),  #241 (line in Coconut source)
                _description(_coconut_case_part_5.mods),  #242 (line in Coconut source)
                required=isRequired(_coconut_case_part_5.mods)), document)  #243 (line in Coconut source)
        _coconut_case_instance_9 = _coconut.instance_of(_A.ReqBodyOf, _coconut.typing.cast(_A.ReqBodyOf, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #245 (line in Coconut source)
        if _coconut.is_instance(part, _coconut_case_instance_9):  #245 (line in Coconut source)
            _coconut_case_part_6 = _coconut_sentinel  #245 (line in Coconut source)
            return _with_body(_coconut_case_part_6.contentTypes, _coconut_case_part_6.bodyType, _description(_coconut_case_part_6.mods), document)  #246 (line in Coconut source)
        _coconut_case_instance_10 = _coconut.instance_of(_A.StreamBody, _coconut.typing.cast(_A.StreamBody, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #247 (line in Coconut source)
        if _coconut.is_instance(part, _coconut_case_instance_10):  #247 (line in Coconut source)
            _coconut_case_part_7 = _coconut_sentinel  #247 (line in Coconut source)
            return _with_body([_coconut_case_part_7.contentType,], _coconut_case_part_7.bodyType, None, document)  #248 (line in Coconut source)
        if _coconut.isinstance(part, _A.Summary):  #249 (line in Coconut source)
            _coconut_case_text_0 = _coconut_sentinel  #249 (line in Coconut source)
            return over(  #249 (line in Coconut source)
                allOperations, lambda op: op._replace(summary=_coconut_case_text_0 + (((__coconut_none_coalesce_0__ if (__coconut_none_coalesce_0__ := op.summary) else "" if __coconut_none_coalesce_0__ is None else __coconut_none_coalesce_0__) if TYPE_CHECKING else "" if (__coconut_none_coalesce_0__ := op.summary) is None else __coconut_none_coalesce_0__))), document)  #250 (line in Coconut source)
        if _coconut.isinstance(part, _A.Description):  #252 (line in Coconut source)
            _coconut_case_text_1 = _coconut_sentinel  #252 (line in Coconut source)
            return over(  #253 (line in Coconut source)
                allOperations,  #254 (line in Coconut source)
                lambda op: op._replace(description=_coconut_case_text_1 + (((__coconut_none_coalesce_1__ if (__coconut_none_coalesce_1__ := op.description) else "" if __coconut_none_coalesce_1__ is None else __coconut_none_coalesce_1__) if TYPE_CHECKING else "" if (__coconut_none_coalesce_1__ := op.description) is None else __coconut_none_coalesce_1__))),  #255 (line in Coconut source)
                document)  #256 (line in Coconut source)
        if _coconut.isinstance(part, _A.OperationId):  #258 (line in Coconut source)
            _coconut_case_name_1 = _coconut_sentinel  #258 (line in Coconut source)
            return over(  #259 (line in Coconut source)
                allOperations,  #260 (line in Coconut source)
                lambda op: op._replace(operationId=_coconut_case_name_1 + (((__coconut_none_coalesce_2__ if (__coconut_none_coalesce_2__ := op.operationId) else "" if __coconut_none_coalesce_2__ is None else __coconut_none_coalesce_2__) if TYPE_CHECKING else "" if (__coconut_none_coalesce_2__ := op.operationId) is None else __coconut_none_coalesce_2__))),  #261 (line in Coconut source)
                document)  #262 (line in Coconut source)
        # (which Haskell's doesn't have)
        if _coconut.isinstance(part, _A.BasicAuth):  #265 (line in Coconut source)
            realm = _coconut_sentinel  #265 (line in Coconut source)
            return (mappend)(OpenApi(components=Components(securitySchemes={  #267 (line in Coconut source)
                realm: SecurityScheme(SecuritySchemeHttp("basic"))})),  #268 (line in Coconut source)
                over(  #265 (line in Coconut source)
                allOperations, lambda op: op._replace(security=[*op.security, {realm: []}]), document))  #266 (line in Coconut source)
        _coconut_case_instance_11 = _coconut.instance_of(Auth, _coconut.typing.cast(Auth, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #270 (line in Coconut source)
        if _coconut.is_instance(part, _coconut_case_instance_11):  #270 (line in Coconut source)
            _coconut_case_part_8 = _coconut_sentinel  #270 (line in Coconut source)
            schemes = dict((scheme for way in _coconut_case_part_8.auths for scheme in _security(way)))  #271 (line in Coconut source)
            return (mappend)(OpenApi(components=Components(securitySchemes=schemes)), over(allOperations, lambda op: op._replace(  #272 (line in Coconut source)
                security=[*op.security, *({name: []} for name in schemes)])  #273 (line in Coconut source)
                , document))  #274 (line in Coconut source)
        # (what's left either doesn't change what a request is, or can't be described)
        return document  #276 (line in Coconut source)


else:  #204 (line in Coconut source)
    @_coconut_tco  #204 (line in Coconut source)
    @_coconut_match_params('0 part, document', {"part": 'T.Any', "document": 'OpenApi', "return": 'OpenApi'})  #204 (line in Coconut source)
    def _under(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #204 (line in Coconut source)
        """The document of what's under a part of a path."""  #204 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #204 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #204 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #204 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #204 (line in Coconut source)
        if not _coconut_match_check_3:  #207 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #207 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("name" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("document" in _coconut_match_kwargs)):  #207 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("name")  #207 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("document")  #207 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_14, str):  #207 (line in Coconut source)
                    _coconut_match_set_name_name = _coconut_match_temp_14  #207 (line in Coconut source)
                    _coconut_match_set_name_document = _coconut_match_temp_15  #207 (line in Coconut source)
                    if not _coconut_match_kwargs:  #207 (line in Coconut source)
                        _coconut_match_check_3 = True  #207 (line in Coconut source)
            if _coconut_match_check_3:  #207 (line in Coconut source)
                name = _coconut_match_set_name_name  #207 (line in Coconut source)
                document = _coconut_match_set_name_document  #207 (line in Coconut source)

                return _coconut_tail_call_of(prependPath)(name, document)  #207 (line in Coconut source)

        if not _coconut_match_check_3:  #208 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #208 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("part" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("document" in _coconut_match_kwargs)):  #208 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("part")  #208 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("document")  #208 (line in Coconut source)
                _coconut_match_set_name_part = _coconut_match_temp_16  #208 (line in Coconut source)
                _coconut_match_set_name_document = _coconut_match_temp_17  #208 (line in Coconut source)
                if not _coconut_match_kwargs:  #208 (line in Coconut source)
                    _coconut_match_check_3 = True  #208 (line in Coconut source)
            if _coconut_match_check_3:  #208 (line in Coconut source)
                part = _coconut_match_set_name_part  #208 (line in Coconut source)
                document = _coconut_match_set_name_document  #208 (line in Coconut source)
                if (defines)(part, "__openApiFor__"):  #210 (line in Coconut source)

                    return _coconut_tail_call_of(method(part, "__openApiFor__"))(document)  #211 (line in Coconut source)
                else:  #210 (line in Coconut source)
                    _coconut_match_check_3 = False  #208 (line in Coconut source)

        if not _coconut_match_check_3:  #212 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #212 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("part" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("document" in _coconut_match_kwargs)):  #212 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("part")  #212 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("document")  #212 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_18, (_A.CaptureOf, _A.CaptureAll)):  #212 (line in Coconut source)
                    _coconut_match_set_name_part = _coconut_match_temp_18  #212 (line in Coconut source)
                    _coconut_match_set_name_document = _coconut_match_temp_19  #212 (line in Coconut source)
                    if not _coconut_match_kwargs:  #212 (line in Coconut source)
                        _coconut_match_check_3 = True  #212 (line in Coconut source)
            if _coconut_match_check_3:  #212 (line in Coconut source)
                part = _coconut_match_set_name_part  #212 (line in Coconut source)
                document = _coconut_match_set_name_document  #212 (line in Coconut source)

                return _coconut_tail_call_of((_not_found))(part.captureName, (prependPath)("{" + part.captureName + "}",  #219 (line in Coconut source)
                    (addParam)(Param(  #213 (line in Coconut source)
                    part.captureName,  #214 (line in Coconut source)
                    ParamPath(),  #215 (line in Coconut source)
                    toParamSchema(part.captureType),  #216 (line in Coconut source)
                    _description(getattr(part, "mods", ())),  #217 (line in Coconut source)
                    required=True), document)))  #218 (line in Coconut source)

        if not _coconut_match_check_3:  #220 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #220 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("part" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("document" in _coconut_match_kwargs)):  #220 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("part")  #220 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("document")  #220 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_20, _A.QueryParamOf):  #220 (line in Coconut source)
                    _coconut_match_set_name_part = _coconut_match_temp_20  #220 (line in Coconut source)
                    _coconut_match_set_name_document = _coconut_match_temp_21  #220 (line in Coconut source)
                    if not _coconut_match_kwargs:  #220 (line in Coconut source)
                        _coconut_match_check_3 = True  #220 (line in Coconut source)
            if _coconut_match_check_3:  #220 (line in Coconut source)
                part = _coconut_match_set_name_part  #220 (line in Coconut source)
                document = _coconut_match_set_name_document  #220 (line in Coconut source)

                return _coconut_tail_call_of((_with_checked))(Param(  #220 (line in Coconut source)
                    part.paramName,  #221 (line in Coconut source)
                    ParamQuery(),  #222 (line in Coconut source)
                    toParamSchema(part.paramType),  #223 (line in Coconut source)
                    _description(part.mods),  #224 (line in Coconut source)
                    required=isRequired(part.mods)), document)  #225 (line in Coconut source)

        if not _coconut_match_check_3:  #227 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #227 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("part" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("document" in _coconut_match_kwargs)):  #227 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("part")  #227 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("document")  #227 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_22, _A.QueryParams):  #227 (line in Coconut source)
                    _coconut_match_set_name_part = _coconut_match_temp_22  #227 (line in Coconut source)
                    _coconut_match_set_name_document = _coconut_match_temp_23  #227 (line in Coconut source)
                    if not _coconut_match_kwargs:  #227 (line in Coconut source)
                        _coconut_match_check_3 = True  #227 (line in Coconut source)
            if _coconut_match_check_3:  #227 (line in Coconut source)
                part = _coconut_match_set_name_part  #227 (line in Coconut source)
                document = _coconut_match_set_name_document  #227 (line in Coconut source)

                return _coconut_tail_call_of((_with_checked))(Param(  #227 (line in Coconut source)
                    part.paramName,  #228 (line in Coconut source)
                    ParamQuery(),  #229 (line in Coconut source)
                    Schema(OpenApiArray(), items=toParamSchema(part.paramType))), document)  #230 (line in Coconut source)

        if not _coconut_match_check_3:  #232 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #232 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("part" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("document" in _coconut_match_kwargs)):  #232 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("part")  #232 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("document")  #232 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_24, _A.QueryFlag):  #232 (line in Coconut source)
                    _coconut_match_set_name_part = _coconut_match_temp_24  #232 (line in Coconut source)
                    _coconut_match_set_name_document = _coconut_match_temp_25  #232 (line in Coconut source)
                    if not _coconut_match_kwargs:  #232 (line in Coconut source)
                        _coconut_match_check_3 = True  #232 (line in Coconut source)
            if _coconut_match_check_3:  #232 (line in Coconut source)
                part = _coconut_match_set_name_part  #232 (line in Coconut source)
                document = _coconut_match_set_name_document  #232 (line in Coconut source)

                return _coconut_tail_call_of((_with_checked))(Param(  #232 (line in Coconut source)
                    part.paramName,  #233 (line in Coconut source)
                    ParamQuery(),  #234 (line in Coconut source)
                    Schema(OpenApiBoolean(), default_=False),  #235 (line in Coconut source)
                    allowEmptyValue=True), document)  #236 (line in Coconut source)

        if not _coconut_match_check_3:  #238 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #238 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("part" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("document" in _coconut_match_kwargs)):  #238 (line in Coconut source)
                _coconut_match_temp_26 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("part")  #238 (line in Coconut source)
                _coconut_match_temp_27 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("document")  #238 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_26, _A.HeaderOf):  #238 (line in Coconut source)
                    _coconut_match_set_name_part = _coconut_match_temp_26  #238 (line in Coconut source)
                    _coconut_match_set_name_document = _coconut_match_temp_27  #238 (line in Coconut source)
                    if not _coconut_match_kwargs:  #238 (line in Coconut source)
                        _coconut_match_check_3 = True  #238 (line in Coconut source)
            if _coconut_match_check_3:  #238 (line in Coconut source)
                part = _coconut_match_set_name_part  #238 (line in Coconut source)
                document = _coconut_match_set_name_document  #238 (line in Coconut source)

                return _coconut_tail_call_of((_with_checked))(Param(  #238 (line in Coconut source)
                    part.headerName,  #239 (line in Coconut source)
                    ParamHeader(),  #240 (line in Coconut source)
                    toParamSchema(part.headerType),  #241 (line in Coconut source)
                    _description(part.mods),  #242 (line in Coconut source)
                    required=isRequired(part.mods)), document)  #243 (line in Coconut source)

        if not _coconut_match_check_3:  #245 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #245 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("part" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("document" in _coconut_match_kwargs)):  #245 (line in Coconut source)
                _coconut_match_temp_28 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("part")  #245 (line in Coconut source)
                _coconut_match_temp_29 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("document")  #245 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_28, _A.ReqBodyOf):  #245 (line in Coconut source)
                    _coconut_match_set_name_part = _coconut_match_temp_28  #245 (line in Coconut source)
                    _coconut_match_set_name_document = _coconut_match_temp_29  #245 (line in Coconut source)
                    if not _coconut_match_kwargs:  #245 (line in Coconut source)
                        _coconut_match_check_3 = True  #245 (line in Coconut source)
            if _coconut_match_check_3:  #245 (line in Coconut source)
                part = _coconut_match_set_name_part  #245 (line in Coconut source)
                document = _coconut_match_set_name_document  #245 (line in Coconut source)

                return _coconut_tail_call_of(_with_body)(part.contentTypes, part.bodyType, _description(part.mods), document)  #246 (line in Coconut source)

        if not _coconut_match_check_3:  #247 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #247 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("part" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("document" in _coconut_match_kwargs)):  #247 (line in Coconut source)
                _coconut_match_temp_30 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("part")  #247 (line in Coconut source)
                _coconut_match_temp_31 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("document")  #247 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_30, _A.StreamBody):  #247 (line in Coconut source)
                    _coconut_match_set_name_part = _coconut_match_temp_30  #247 (line in Coconut source)
                    _coconut_match_set_name_document = _coconut_match_temp_31  #247 (line in Coconut source)
                    if not _coconut_match_kwargs:  #247 (line in Coconut source)
                        _coconut_match_check_3 = True  #247 (line in Coconut source)
            if _coconut_match_check_3:  #247 (line in Coconut source)
                part = _coconut_match_set_name_part  #247 (line in Coconut source)
                document = _coconut_match_set_name_document  #247 (line in Coconut source)

                return _coconut_tail_call_of(_with_body)([part.contentType,], part.bodyType, None, document)  #248 (line in Coconut source)

        if not _coconut_match_check_3:  #249 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #249 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("document" in _coconut_match_kwargs)):  #249 (line in Coconut source)
                _coconut_match_temp_32 = _coconut_match_args[0]  #249 (line in Coconut source)
                _coconut_match_temp_33 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("document")  #249 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_32, _A.Summary):  #249 (line in Coconut source)
                    _coconut_match_temp_34 = _coconut_match_fields(_coconut_match_temp_32, _A.Summary, '_A.Summary', 1)  # type: _coconut_matched_fields  #249 (line in Coconut source)
                    _coconut_match_set_name_document = _coconut_match_temp_33  #249 (line in Coconut source)
                    if _coconut_match_temp_34 is not None:  #249 (line in Coconut source)
                        _coconut_match_set_name_text = _coconut_match_temp_34[0]  #249 (line in Coconut source)
                        if not _coconut_match_kwargs:  #249 (line in Coconut source)
                            _coconut_match_check_3 = True  #249 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_34 is None:  #249 (line in Coconut source)
                        _coconut_match_check_3 = None  #249 (line in Coconut source)
                        _coconut_match_left_out_2 = (_coconut_match_temp_32, _A.Summary, '_A.Summary', 1, ())  #249 (line in Coconut source)
            if _coconut_match_check_3:  #249 (line in Coconut source)
                text = _coconut_match_set_name_text  #249 (line in Coconut source)
                document = _coconut_match_set_name_document  #249 (line in Coconut source)

                return _coconut_tail_call_of(over)(  #249 (line in Coconut source)
                    allOperations, lambda op: op._replace(summary=text + (((__coconut_none_coalesce_0__ if (__coconut_none_coalesce_0__ := op.summary) else "" if __coconut_none_coalesce_0__ is None else __coconut_none_coalesce_0__) if TYPE_CHECKING else "" if (__coconut_none_coalesce_0__ := op.summary) is None else __coconut_none_coalesce_0__))), document)  #250 (line in Coconut source)

        if not _coconut_match_check_3:  #252 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #252 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("document" in _coconut_match_kwargs)):  #252 (line in Coconut source)
                _coconut_match_temp_35 = _coconut_match_args[0]  #252 (line in Coconut source)
                _coconut_match_temp_36 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("document")  #252 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_35, _A.Description):  #252 (line in Coconut source)
                    _coconut_match_temp_37 = _coconut_match_fields(_coconut_match_temp_35, _A.Description, '_A.Description', 1)  # type: _coconut_matched_fields  #252 (line in Coconut source)
                    _coconut_match_set_name_document = _coconut_match_temp_36  #252 (line in Coconut source)
                    if _coconut_match_temp_37 is not None:  #252 (line in Coconut source)
                        _coconut_match_set_name_text = _coconut_match_temp_37[0]  #252 (line in Coconut source)
                        if not _coconut_match_kwargs:  #252 (line in Coconut source)
                            _coconut_match_check_3 = True  #252 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_37 is None:  #252 (line in Coconut source)
                        _coconut_match_check_3 = None  #252 (line in Coconut source)
                        _coconut_match_left_out_2 = (_coconut_match_temp_35, _A.Description, '_A.Description', 1, ())  #252 (line in Coconut source)
            if _coconut_match_check_3:  #252 (line in Coconut source)
                text = _coconut_match_set_name_text  #252 (line in Coconut source)
                document = _coconut_match_set_name_document  #252 (line in Coconut source)

                return _coconut_tail_call_of(over)(  #253 (line in Coconut source)
                    allOperations,  #254 (line in Coconut source)
                    lambda op: op._replace(description=text + (((__coconut_none_coalesce_1__ if (__coconut_none_coalesce_1__ := op.description) else "" if __coconut_none_coalesce_1__ is None else __coconut_none_coalesce_1__) if TYPE_CHECKING else "" if (__coconut_none_coalesce_1__ := op.description) is None else __coconut_none_coalesce_1__))),  #255 (line in Coconut source)
                    document)  #256 (line in Coconut source)

        if not _coconut_match_check_3:  #258 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #258 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("document" in _coconut_match_kwargs)):  #258 (line in Coconut source)
                _coconut_match_temp_38 = _coconut_match_args[0]  #258 (line in Coconut source)
                _coconut_match_temp_39 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("document")  #258 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_38, _A.OperationId):  #258 (line in Coconut source)
                    _coconut_match_temp_40 = _coconut_match_fields(_coconut_match_temp_38, _A.OperationId, '_A.OperationId', 1)  # type: _coconut_matched_fields  #258 (line in Coconut source)
                    _coconut_match_set_name_document = _coconut_match_temp_39  #258 (line in Coconut source)
                    if _coconut_match_temp_40 is not None:  #258 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_40[0]  #258 (line in Coconut source)
                        if not _coconut_match_kwargs:  #258 (line in Coconut source)
                            _coconut_match_check_3 = True  #258 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_40 is None:  #258 (line in Coconut source)
                        _coconut_match_check_3 = None  #258 (line in Coconut source)
                        _coconut_match_left_out_2 = (_coconut_match_temp_38, _A.OperationId, '_A.OperationId', 1, ())  #258 (line in Coconut source)
            if _coconut_match_check_3:  #258 (line in Coconut source)
                name = _coconut_match_set_name_name  #258 (line in Coconut source)
                document = _coconut_match_set_name_document  #258 (line in Coconut source)

                return _coconut_tail_call_of(over)(  #259 (line in Coconut source)
                    allOperations,  #260 (line in Coconut source)
                    lambda op: op._replace(operationId=name + (((__coconut_none_coalesce_2__ if (__coconut_none_coalesce_2__ := op.operationId) else "" if __coconut_none_coalesce_2__ is None else __coconut_none_coalesce_2__) if TYPE_CHECKING else "" if (__coconut_none_coalesce_2__ := op.operationId) is None else __coconut_none_coalesce_2__))),  #261 (line in Coconut source)
                    document)  #262 (line in Coconut source)


        if not _coconut_match_check_3:  #265 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #265 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("document" in _coconut_match_kwargs)):  #265 (line in Coconut source)
                _coconut_match_temp_41 = _coconut_match_args[0]  #265 (line in Coconut source)
                _coconut_match_temp_42 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("document")  #265 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_41, _A.BasicAuth):  #265 (line in Coconut source)
                    _coconut_match_temp_43 = _coconut_match_fields(_coconut_match_temp_41, _A.BasicAuth, '_A.BasicAuth', 2)  # type: _coconut_matched_fields  #265 (line in Coconut source)
                    _coconut_match_set_name_document = _coconut_match_temp_42  #265 (line in Coconut source)
                    if _coconut_match_temp_43 is not None:  #265 (line in Coconut source)
                        _coconut_match_set_name_realm = _coconut_match_temp_43[0]  #265 (line in Coconut source)
                        if not _coconut_match_kwargs:  #265 (line in Coconut source)
                            _coconut_match_check_3 = True  #265 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_43 is None:  #265 (line in Coconut source)
                        _coconut_match_check_3 = None  #265 (line in Coconut source)
                        _coconut_match_left_out_2 = (_coconut_match_temp_41, _A.BasicAuth, '_A.BasicAuth', 2, ())  #265 (line in Coconut source)
            if _coconut_match_check_3:  #265 (line in Coconut source)
                realm = _coconut_match_set_name_realm  #265 (line in Coconut source)
                document = _coconut_match_set_name_document  #265 (line in Coconut source)

                return _coconut_tail_call_of((mappend))(OpenApi(components=Components(securitySchemes={  #267 (line in Coconut source)
                    realm: SecurityScheme(SecuritySchemeHttp("basic"))})),  #268 (line in Coconut source)
                    over(  #265 (line in Coconut source)
                    allOperations, lambda op: op._replace(security=[*op.security, {realm: []}]), document))  #266 (line in Coconut source)

        if not _coconut_match_check_3:  #270 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #270 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("part" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("document" in _coconut_match_kwargs)):  #270 (line in Coconut source)
                _coconut_match_temp_44 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("part")  #270 (line in Coconut source)
                _coconut_match_temp_45 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("document")  #270 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_44, Auth):  #270 (line in Coconut source)
                    _coconut_match_set_name_part = _coconut_match_temp_44  #270 (line in Coconut source)
                    _coconut_match_set_name_document = _coconut_match_temp_45  #270 (line in Coconut source)
                    if not _coconut_match_kwargs:  #270 (line in Coconut source)
                        _coconut_match_check_3 = True  #270 (line in Coconut source)
            if _coconut_match_check_3:  #270 (line in Coconut source)
                part = _coconut_match_set_name_part  #270 (line in Coconut source)
                document = _coconut_match_set_name_document  #270 (line in Coconut source)

                schemes = dict((scheme for way in part.auths for scheme in _security(way)))  #271 (line in Coconut source)
                return _coconut_tail_call_of((mappend))(OpenApi(components=Components(securitySchemes=schemes)),  #274 (line in Coconut source)
                    over(allOperations, lambda op: op._replace(  #272 (line in Coconut source)
                    security=[*op.security, *({name: []} for name in schemes)])  #273 (line in Coconut source)
                    , document))  #274 (line in Coconut source)


        if not _coconut_match_check_3:  #276 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #276 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("document" in _coconut_match_kwargs)):  #276 (line in Coconut source)
                _coconut_match_temp_46 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("document")  #276 (line in Coconut source)
                _coconut_match_set_name_document = _coconut_match_temp_46  #276 (line in Coconut source)
                if not _coconut_match_kwargs:  #276 (line in Coconut source)
                    _coconut_match_check_3 = True  #276 (line in Coconut source)
            if _coconut_match_check_3:  #276 (line in Coconut source)
                document = _coconut_match_set_name_document  #276 (line in Coconut source)

                return document  #276 (line in Coconut source)



        if not _coconut_match_check_3:  #204 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _under', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_3 is None and _coconut_match_left_out_2)  #204 (line in Coconut source)




if TYPE_CHECKING:  #279 (line in Coconut source)
    @_coconut_tco  #279 (line in Coconut source)
    def _security(way: T.Any) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[str, SecurityScheme])]:  #279 (line in Coconut source)
        """
    The security schemes for one of an Auth's ways: none for a Cookie, which a
    browser looks after. For one of your own, define a static __security__()
    method that gives its name and SecurityScheme.
    """  #279 (line in Coconut source)

        _coconut_case_way_0 = way  #286 (line in Coconut source)
        if (defines)(_coconut_case_way_0, "__security__"):  #286 (line in Coconut source)
            return [method(_coconut_case_way_0, "__security__")(),]  #286 (line in Coconut source)
        _coconut_case_way_1 = _coconut_sentinel  #287 (line in Coconut source)
        if _coconut_case_way_1 is Cookie:  #287 (line in Coconut source)
            return []  #287 (line in Coconut source)
        _coconut_case_way_2 = _coconut_sentinel  #288 (line in Coconut source)
        if _coconut_case_way_2 is JWT:  #288 (line in Coconut source)
            return [("JwtSecurity", SecurityScheme(  #288 (line in Coconut source)
                SecuritySchemeHttp("bearer", "JWT"), "JSON Web Token-based API key")),]  #289 (line in Coconut source)
        _coconut_case_way_3 = _coconut_sentinel  #291 (line in Coconut source)
        if _coconut_case_way_3 is BasicAuth:  #291 (line in Coconut source)
            return [("BasicAuth", SecurityScheme(  #291 (line in Coconut source)
                SecuritySchemeHttp("basic"), "Basic access authentication")),]  #292 (line in Coconut source)
        _coconut_case_way_4 = _coconut_sentinel  #294 (line in Coconut source)
        return noInstance("HasSecurity", _coconut_case_way_4)  #294 (line in Coconut source)


else:  #279 (line in Coconut source)
    @_coconut_tco  #279 (line in Coconut source)
    @_coconut_match_params('0 way', {"way": 'T.Any', "return": '_coconut.typing.Sequence[(_coconut.typing.Tuple[str, SecurityScheme])]'})  #279 (line in Coconut source)
    def _security(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #279 (line in Coconut source)
        """
    The security schemes for one of an Auth's ways: none for a Cookie, which a
    browser looks after. For one of your own, define a static __security__()
    method that gives its name and SecurityScheme.
    """  #279 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #279 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #279 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #279 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #279 (line in Coconut source)
        if not _coconut_match_check_4:  #286 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #286 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("way" in _coconut_match_kwargs)):  #286 (line in Coconut source)
                _coconut_match_temp_47 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("way")  #286 (line in Coconut source)
                _coconut_match_set_name_way = _coconut_match_temp_47  #286 (line in Coconut source)
                if not _coconut_match_kwargs:  #286 (line in Coconut source)
                    _coconut_match_check_4 = True  #286 (line in Coconut source)
            if _coconut_match_check_4:  #286 (line in Coconut source)
                way = _coconut_match_set_name_way  #286 (line in Coconut source)
                if (defines)(way, "__security__"):  #286 (line in Coconut source)

                    return [method(way, "__security__")(),]  #286 (line in Coconut source)
                else:  #286 (line in Coconut source)
                    _coconut_match_check_4 = False  #286 (line in Coconut source)

        if not _coconut_match_check_4:  #287 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #287 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("way" in _coconut_match_kwargs)):  #287 (line in Coconut source)
                _coconut_match_temp_48 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("way")  #287 (line in Coconut source)
                _coconut_match_set_name_way = _coconut_match_temp_48  #287 (line in Coconut source)
                if not _coconut_match_kwargs:  #287 (line in Coconut source)
                    _coconut_match_check_4 = True  #287 (line in Coconut source)
            if _coconut_match_check_4:  #287 (line in Coconut source)
                way = _coconut_match_set_name_way  #287 (line in Coconut source)
                if way is Cookie:  #287 (line in Coconut source)

                    return []  #287 (line in Coconut source)
                else:  #287 (line in Coconut source)
                    _coconut_match_check_4 = False  #287 (line in Coconut source)

        if not _coconut_match_check_4:  #288 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #288 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("way" in _coconut_match_kwargs)):  #288 (line in Coconut source)
                _coconut_match_temp_49 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("way")  #288 (line in Coconut source)
                _coconut_match_set_name_way = _coconut_match_temp_49  #288 (line in Coconut source)
                if not _coconut_match_kwargs:  #288 (line in Coconut source)
                    _coconut_match_check_4 = True  #288 (line in Coconut source)
            if _coconut_match_check_4:  #288 (line in Coconut source)
                way = _coconut_match_set_name_way  #288 (line in Coconut source)
                if way is JWT:  #288 (line in Coconut source)

                    return [("JwtSecurity", SecurityScheme(  #288 (line in Coconut source)
                        SecuritySchemeHttp("bearer", "JWT"), "JSON Web Token-based API key")),]  #289 (line in Coconut source)
                else:  #288 (line in Coconut source)
                    _coconut_match_check_4 = False  #288 (line in Coconut source)

        if not _coconut_match_check_4:  #291 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #291 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("way" in _coconut_match_kwargs)):  #291 (line in Coconut source)
                _coconut_match_temp_50 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("way")  #291 (line in Coconut source)
                _coconut_match_set_name_way = _coconut_match_temp_50  #291 (line in Coconut source)
                if not _coconut_match_kwargs:  #291 (line in Coconut source)
                    _coconut_match_check_4 = True  #291 (line in Coconut source)
            if _coconut_match_check_4:  #291 (line in Coconut source)
                way = _coconut_match_set_name_way  #291 (line in Coconut source)
                if way is BasicAuth:  #291 (line in Coconut source)

                    return [("BasicAuth", SecurityScheme(  #291 (line in Coconut source)
                        SecuritySchemeHttp("basic"), "Basic access authentication")),]  #292 (line in Coconut source)
                else:  #291 (line in Coconut source)
                    _coconut_match_check_4 = False  #291 (line in Coconut source)

        if not _coconut_match_check_4:  #294 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #294 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("way" in _coconut_match_kwargs)):  #294 (line in Coconut source)
                _coconut_match_temp_51 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("way")  #294 (line in Coconut source)
                _coconut_match_set_name_way = _coconut_match_temp_51  #294 (line in Coconut source)
                if not _coconut_match_kwargs:  #294 (line in Coconut source)
                    _coconut_match_check_4 = True  #294 (line in Coconut source)
            if _coconut_match_check_4:  #294 (line in Coconut source)
                way = _coconut_match_set_name_way  #294 (line in Coconut source)

                return _coconut_tail_call_of(noInstance)("HasSecurity", way)  #294 (line in Coconut source)



        if _coconut_match_check_4 is False:  #279 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _security', _coconut_match_args, _coconut_match_kwargs)  #279 (line in Coconut source)




def _description(mods: Modifiers) -> _coconut.typing.Optional[str]:  #297 (line in Coconut source)
    return "".join((mod.description for mod in mods if (isinstance)(mod, _A.Description))) or None  #298 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_description)  #297 (line in Coconut source)


@_coconut_tco  #301 (line in Coconut source)
def addParam(param: Param, document: OpenApi) -> OpenApi:  #301 (line in Coconut source)
    """
    addParam :: Param -> OpenApi -> OpenApi
    -- to every operation
    """  #305 (line in Coconut source)
    return _coconut_tail_call_of(over)(allOperations, lambda op: op._replace(parameters=[param, *op.parameters]), document)  #306 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(addParam)  #301 (line in Coconut source)


@_coconut_tco  #309 (line in Coconut source)
def addRequestBody(body: RequestBody, document: OpenApi) -> OpenApi:  #309 (line in Coconut source)
    """
    addRequestBody :: RequestBody -> OpenApi -> OpenApi
    -- to every operation
    """  #313 (line in Coconut source)
    return _coconut_tail_call_of(over)(allOperations, lambda op: op._replace(requestBody=body), document)  #314 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(addRequestBody)  #309 (line in Coconut source)


@_coconut_tco  #317 (line in Coconut source)
def _with_checked(param: Param, document: OpenApi) -> OpenApi:  #317 (line in Coconut source)
    return _coconut_tail_call_of((_invalid))(param.name,  #320 (line in Coconut source)
        (addParam)(param, document))  #319 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_checked)  #317 (line in Coconut source)


@_coconut_tco  #324 (line in Coconut source)
def _with_body(  #324 (line in Coconut source)
    ctypes: _coconut.typing.Sequence[T.Type[Accept]],  #325 (line in Coconut source)
    tp: T.Any,  #326 (line in Coconut source)
    about: _coconut.typing.Optional[str],  #327 (line in Coconut source)
    document: OpenApi  #328 (line in Coconut source)
    ) -> OpenApi:  #329 (line in Coconut source)
    _coconut_where_definitions_3, _coconut_where_content_1 = _content(ctypes, tp)  #334 (line in Coconut source)


    return _coconut_tail_call_of(mappend)(  #330 (line in Coconut source)
        (_invalid)("body", (addRequestBody)(RequestBody(_coconut_where_content_1, about), document)),  #331 (line in Coconut source)
        OpenApi(components=Components(_coconut_where_definitions_3)))  #332 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_body)  #324 (line in Coconut source)


@_coconut_tco  #337 (line in Coconut source)
def _not_found(name: str, document: OpenApi) -> OpenApi:  #337 (line in Coconut source)
    return _coconut_tail_call_of(setResponseWith)(  #337 (line in Coconut source)
        lambda old, _: old._replace(description=f"`{name}` or {old.description}"),  #338 (line in Coconut source)
        404,  #339 (line in Coconut source)
        pure(Response(f"`{name}` not found")),  #340 (line in Coconut source)
        document)  #341 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_not_found)  #337 (line in Coconut source)


@_coconut_tco  #345 (line in Coconut source)
def _invalid(name: str, document: OpenApi) -> OpenApi:  #345 (line in Coconut source)
    return _coconut_tail_call_of(setResponseWith)(  #345 (line in Coconut source)
        lambda old, _: old._replace(description=f"{old.description} or `{name}`"),  #346 (line in Coconut source)
        400,  #347 (line in Coconut source)
        pure(Response(f"Invalid `{name}`")),  #348 (line in Coconut source)
        document)  #349 (line in Coconut source)


# Tests:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_invalid)  #345 (line in Coconut source)


def bodyTypes(ctype: T.Type[Accept], api: Api[T.Any, T.Any]) -> T.List[T.Any]:  #356 (line in Coconut source)
    """
    type BodyTypes c api = Nub (BodyTypes' c api)
    -- of everything that's sent and received in a content type
    """  #360 (line in Coconut source)
    return list(dict.fromkeys(  #361 (line in Coconut source)
        (unalias(tp)  #362 (line in Coconut source)
        for route in routesOf(api)  #363 (line in Coconut source)
        for ctypes, tp in _coconut_flatten(_coconut.next(_coconut_reiterable(_coconut_func() for _coconut_func in (lambda: map(_body_of, route.parts), lambda: _results_of(route.endpoint))) for route in (route,)))  #364 (line in Coconut source)
        if ctype in ctypes and tp is not NoContent)))  #365 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bodyTypes)  #356 (line in Coconut source)


if TYPE_CHECKING:  #369 (line in Coconut source)
    def _body_of(part: T.Any) -> (_coconut.typing.Tuple[_coconut.typing.Sequence[T.Type[Accept]], T.Any]):  #369 (line in Coconut source)

        _coconut_case_instance_12 = _coconut.instance_of(_A.ReqBodyOf, _coconut.typing.cast(_A.ReqBodyOf, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #371 (line in Coconut source)
        if _coconut.is_instance(part, _coconut_case_instance_12):  #371 (line in Coconut source)
            _coconut_case_part_9 = part  #371 (line in Coconut source)
            return (_coconut_case_part_9.contentTypes, _coconut_case_part_9.bodyType)  #371 (line in Coconut source)
        return ((), None)  #372 (line in Coconut source)


else:  #369 (line in Coconut source)
    @_coconut_match_params('0 part', {"part": 'T.Any', "return": '(_coconut.typing.Tuple[_coconut.typing.Sequence[T.Type[Accept]], T.Any])'})  #369 (line in Coconut source)
    def _body_of(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #369 (line in Coconut source)

        _coconut_match_check_5 = False  # type: _coconut.bool  #369 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #369 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #369 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #369 (line in Coconut source)
        if not _coconut_match_check_5:  #371 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #371 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("part" in _coconut_match_kwargs)):  #371 (line in Coconut source)
                _coconut_match_temp_52 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("part")  #371 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_52, _A.ReqBodyOf):  #371 (line in Coconut source)
                    _coconut_match_set_name_part = _coconut_match_temp_52  #371 (line in Coconut source)
                    if not _coconut_match_kwargs:  #371 (line in Coconut source)
                        _coconut_match_check_5 = True  #371 (line in Coconut source)
            if _coconut_match_check_5:  #371 (line in Coconut source)
                part = _coconut_match_set_name_part  #371 (line in Coconut source)

                return (part.contentTypes, part.bodyType)  #371 (line in Coconut source)

        if not _coconut_match_check_5:  #372 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #372 (line in Coconut source)
            if _coconut_match_args_len == 1:  #372 (line in Coconut source)
                if not _coconut_match_kwargs:  #372 (line in Coconut source)
                    _coconut_match_check_5 = True  #372 (line in Coconut source)
            if _coconut_match_check_5:  #372 (line in Coconut source)

                return ((), None)  #372 (line in Coconut source)



        if _coconut_match_check_5 is False:  #369 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _body_of', _coconut_match_args, _coconut_match_kwargs)  #369 (line in Coconut source)




if TYPE_CHECKING:  #375 (line in Coconut source)
    def _results_of(end: T.Any) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[_coconut.typing.Sequence[T.Type[Accept]], T.Any])]:  #375 (line in Coconut source)

        _coconut_case_instance_13 = _coconut.instance_of(_A.Verb, _coconut.typing.cast(_A.Verb, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #377 (line in Coconut source)
        if _coconut.is_instance(end, _coconut_case_instance_13):  #377 (line in Coconut source)
            _coconut_case_end_6 = end  #377 (line in Coconut source)
            return [(_coconut_case_end_6.contentTypes, _without_headers(_coconut_case_end_6.result)),]  #377 (line in Coconut source)
        _coconut_case_instance_14 = _coconut.instance_of(_A.UVerb, _coconut.typing.cast(_A.UVerb, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #378 (line in Coconut source)
        if _coconut.is_instance(end, _coconut_case_instance_14):  #379 (line in Coconut source)
            _coconut_case_end_7 = end  #379 (line in Coconut source)
            return [(_coconut_case_end_7.contentTypes, _without_headers(tp)) for tp in _coconut_case_end_7.results.values()]  #379 (line in Coconut source)
        return []  #381 (line in Coconut source)


else:  #375 (line in Coconut source)
    @_coconut_match_params('0 end', {"end": 'T.Any', "return": '_coconut.typing.Sequence[(_coconut.typing.Tuple[_coconut.typing.Sequence[T.Type[Accept]], T.Any])]'})  #375 (line in Coconut source)
    def _results_of(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #375 (line in Coconut source)

        _coconut_match_check_6 = False  # type: _coconut.bool  #375 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #375 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #375 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #375 (line in Coconut source)
        if not _coconut_match_check_6:  #377 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #377 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("end" in _coconut_match_kwargs)):  #377 (line in Coconut source)
                _coconut_match_temp_53 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("end")  #377 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_53, _A.Verb):  #377 (line in Coconut source)
                    _coconut_match_set_name_end = _coconut_match_temp_53  #377 (line in Coconut source)
                    if not _coconut_match_kwargs:  #377 (line in Coconut source)
                        _coconut_match_check_6 = True  #377 (line in Coconut source)
            if _coconut_match_check_6:  #377 (line in Coconut source)
                end = _coconut_match_set_name_end  #377 (line in Coconut source)

                return [(end.contentTypes, _without_headers(end.result)),]  #377 (line in Coconut source)

        if not _coconut_match_check_6:  #378 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #378 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("end" in _coconut_match_kwargs)):  #378 (line in Coconut source)
                _coconut_match_temp_54 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("end")  #378 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_54, _A.UVerb):  #378 (line in Coconut source)
                    _coconut_match_set_name_end = _coconut_match_temp_54  #378 (line in Coconut source)
                    if not _coconut_match_kwargs:  #378 (line in Coconut source)
                        _coconut_match_check_6 = True  #378 (line in Coconut source)
            if _coconut_match_check_6:  #378 (line in Coconut source)
                end = _coconut_match_set_name_end  #378 (line in Coconut source)

                return [(end.contentTypes, _without_headers(tp)) for tp in end.results.values()]  #379 (line in Coconut source)

        if not _coconut_match_check_6:  #381 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #381 (line in Coconut source)
            if _coconut_match_args_len == 1:  #381 (line in Coconut source)
                if not _coconut_match_kwargs:  #381 (line in Coconut source)
                    _coconut_match_check_6 = True  #381 (line in Coconut source)
            if _coconut_match_check_6:  #381 (line in Coconut source)

                return []  #381 (line in Coconut source)



        if _coconut_match_check_6 is False:  #375 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _results_of', _coconut_match_args, _coconut_match_kwargs)  #375 (line in Coconut source)




def _without_headers(result: T.Any) -> T.Any:  #384 (line in Coconut source)
    return (result.result if (isinstance)(result, HeadersOf) else result)  #385 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_without_headers)  #384 (line in Coconut source)


@_coconut_tco  #389 (line in Coconut source)
def validateEveryToJSON(api: Api[T.Any, T.Any]) -> Spec:  #389 (line in Coconut source)
    """
    validateEveryToJSON :: TMap (Every [Typeable, Show, Arbitrary, ToJSON, ToSchema]) (BodyTypes JSON api) => proxy api -> Spec
    -- that whatever is sent and received as JSON fits its schema:
    --  hspec(describe("JSON", validateEveryToJSON(api)))
    """  #394 (line in Coconut source)
    return _coconut_tail_call_of(_every)(api, lambda tp: _coconut_partial(validatePrettyToJSON, tp))  #395 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(validateEveryToJSON)  #389 (line in Coconut source)


@_coconut_tco  #398 (line in Coconut source)
def validateEveryToJSONWithPatternChecker(  #398 (line in Coconut source)
    checker: _coconut.typing.Callable[[str, str], bool],  #399 (line in Coconut source)
    api: Api[T.Any, T.Any]  #400 (line in Coconut source)
    ) -> Spec:  #401 (line in Coconut source)
    """
    validateEveryToJSONWithPatternChecker :: TMap (Every [Typeable, Show, Arbitrary, ToJSON, ToSchema]) (BodyTypes JSON api) => (Pattern -> Text -> Bool) -> proxy api -> Spec
    """  #404 (line in Coconut source)
    return _coconut_tail_call_of(_every)(  #405 (line in Coconut source)
        api,  #406 (line in Coconut source)
        lambda tp: _coconut_partial(renderValidationErrors,  #407 (line in Coconut source)
            _coconut_partial(validateToJSONWithPatternChecker, checker, tp), tp))  #408 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(validateEveryToJSONWithPatternChecker)  #398 (line in Coconut source)


@_coconut_tco  #413 (line in Coconut source)
def _every(api: Api[T.Any, T.Any], explain: _coconut.typing.Callable[[T.Any], _coconut.typing.Callable[[T.Any], Maybe[str]]]) -> Spec:  #413 (line in Coconut source)
    return _coconut_tail_call_of(describe)("ToJSON matches ToSchema", *(  #414 (line in Coconut source)
        prop(_name(tp), forAll(arbitrary(tp), _coconut_base_compose(explain(tp), (_none_wrong, 0, False))))  #415 (line in Coconut source)
        for tp in bodyTypes(JSON, api)))  #416 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_every)  #413 (line in Coconut source)


def _name(tp: T.Any) -> str:  #420 (line in Coconut source)
    return tp.__name__ if (isinstance)(tp, type) else str(tp)  #420 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_name)  #420 (line in Coconut source)


@_coconut_tco  #423 (line in Coconut source)
def _none_wrong(explanation: Maybe[str]) -> Property:  #423 (line in Coconut source)
    return _coconut_tail_call_of(maybe)(_property(True), lambda text: counterexample(text, False), explanation)  #424 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_none_wrong)  #423 (line in Coconut source)


__all__ = [  #427 (line in Coconut source)
    "toOpenApi",  #428 (line in Coconut source)
    "subOperations",  #429 (line in Coconut source)
    "addParam",  #430 (line in Coconut source)
    "addRequestBody",  #431 (line in Coconut source)
    "bodyTypes",  #432 (line in Coconut source)
    "validateEveryToJSON",  #433 (line in Coconut source)
    "validateEveryToJSONWithPatternChecker"]  #434 (line in Coconut source)
