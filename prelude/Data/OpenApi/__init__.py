#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x1466f479

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../../prelude-source/Data/OpenApi/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.OpenApi (the openapi3 package): documents that describe an HTTP API, as
OpenAPI 3.0 has them, and schemas for types.

    data User(name: str, age: Maybe[int])

    toSchema(User) == Schema(
        OpenApiObject(),
        properties={"name": Schema(OpenApiString()), "age": Schema(OpenApiInteger())},
        required=["name"],
    )

    definitions, res = runDeclare(declareResponse("application/json", User))
    api = OpenApi(
        Info("Users", "1.0"),
        {"/user": PathItem(get=Operation(responses=Responses({200: res})))},
        Components(definitions),
    )
    encode(api)                     # the document
    eitherDecode(OpenApi, document) # from one

Servant.OpenApi makes one from an API. Whatever can be left out of a part of a
document is None, or empty. To change one, use _replace, or field from
Control.Lens in place of Haskell's lenses:

    api |> over$(field("info") <.. field("title"), .upper())

Import this qualified, since it has a Header, a Response, and a Schema.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev75', '39', True)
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
from __coconut__ import *  # pyright: ignore[reportAssignmentType]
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



# (first, since importing them later would hide the types of the same names)
import prelude.Data.OpenApi.Operation  # NOQA  #32 (line in Coconut source)
import prelude.Data.OpenApi.Schema  # NOQA  #33 (line in Coconut source)
from prelude.Data.OpenApi.Internal import OpenApi  # NOQA (re-exported)  #34 (line in Coconut source)
from prelude.Data.OpenApi.Internal import Info  # NOQA (re-exported)  #34 (line in Coconut source)
from prelude.Data.OpenApi.Internal import Contact  # NOQA (re-exported)  #34 (line in Coconut source)
from prelude.Data.OpenApi.Internal import License  # NOQA (re-exported)  #34 (line in Coconut source)
from prelude.Data.OpenApi.Internal import Server  # NOQA (re-exported)  #34 (line in Coconut source)
from prelude.Data.OpenApi.Internal import ServerVariable  # NOQA (re-exported)  #34 (line in Coconut source)
from prelude.Data.OpenApi.Internal import Components  # NOQA (re-exported)  #34 (line in Coconut source)
from prelude.Data.OpenApi.Internal import Definitions  # NOQA (re-exported)  #34 (line in Coconut source)
from prelude.Data.OpenApi.Internal import PathItem  # NOQA (re-exported)  #34 (line in Coconut source)
from prelude.Data.OpenApi.Internal import Operation  # NOQA (re-exported)  #34 (line in Coconut source)
from prelude.Data.OpenApi.Internal import Tag  # NOQA (re-exported)  #34 (line in Coconut source)
from prelude.Data.OpenApi.Internal import ExternalDocs  # NOQA (re-exported)  #34 (line in Coconut source)
from prelude.Data.OpenApi.Internal import RequestBody  # NOQA (re-exported)  #34 (line in Coconut source)
from prelude.Data.OpenApi.Internal import MediaTypeObject  # NOQA (re-exported)  #34 (line in Coconut source)
from prelude.Data.OpenApi.Internal import Encoding  # NOQA (re-exported)  #34 (line in Coconut source)
from prelude.Data.OpenApi.Internal import Style  # NOQA (re-exported)  #34 (line in Coconut source)
from prelude.Data.OpenApi.Internal import StyleMatrix  # NOQA (re-exported)  #34 (line in Coconut source)
from prelude.Data.OpenApi.Internal import StyleLabel  # NOQA (re-exported)  #34 (line in Coconut source)
from prelude.Data.OpenApi.Internal import StyleForm  # NOQA (re-exported)  #34 (line in Coconut source)
from prelude.Data.OpenApi.Internal import StyleSimple  # NOQA (re-exported)  #34 (line in Coconut source)
from prelude.Data.OpenApi.Internal import StyleSpaceDelimited  # NOQA (re-exported)  #34 (line in Coconut source)
from prelude.Data.OpenApi.Internal import StylePipeDelimited  # NOQA (re-exported)  #34 (line in Coconut source)
from prelude.Data.OpenApi.Internal import StyleDeepObject  # NOQA (re-exported)  #34 (line in Coconut source)
from prelude.Data.OpenApi.Internal import Param  # NOQA (re-exported)  #34 (line in Coconut source)
from prelude.Data.OpenApi.Internal import ParamLocation  # NOQA (re-exported)  #34 (line in Coconut source)
from prelude.Data.OpenApi.Internal import ParamQuery  # NOQA (re-exported)  #34 (line in Coconut source)
from prelude.Data.OpenApi.Internal import ParamHeader  # NOQA (re-exported)  #34 (line in Coconut source)
from prelude.Data.OpenApi.Internal import ParamPath  # NOQA (re-exported)  #34 (line in Coconut source)
from prelude.Data.OpenApi.Internal import ParamCookie  # NOQA (re-exported)  #34 (line in Coconut source)
from prelude.Data.OpenApi.Internal import Header  # NOQA (re-exported)  #34 (line in Coconut source)
from prelude.Data.OpenApi.Internal import Example  # NOQA (re-exported)  #34 (line in Coconut source)
from prelude.Data.OpenApi.Internal import Link  # NOQA (re-exported)  #34 (line in Coconut source)
from prelude.Data.OpenApi.Internal import Schema  # NOQA (re-exported)  #34 (line in Coconut source)
from prelude.Data.OpenApi.Internal import NamedSchema  # NOQA (re-exported)  #34 (line in Coconut source)
from prelude.Data.OpenApi.Internal import OpenApiType  # NOQA (re-exported)  #34 (line in Coconut source)
from prelude.Data.OpenApi.Internal import OpenApiString  # NOQA (re-exported)  #34 (line in Coconut source)
from prelude.Data.OpenApi.Internal import OpenApiNumber  # NOQA (re-exported)  #34 (line in Coconut source)
from prelude.Data.OpenApi.Internal import OpenApiInteger  # NOQA (re-exported)  #34 (line in Coconut source)
from prelude.Data.OpenApi.Internal import OpenApiBoolean  # NOQA (re-exported)  #34 (line in Coconut source)
from prelude.Data.OpenApi.Internal import OpenApiArray  # NOQA (re-exported)  #34 (line in Coconut source)
from prelude.Data.OpenApi.Internal import OpenApiNull  # NOQA (re-exported)  #34 (line in Coconut source)
from prelude.Data.OpenApi.Internal import OpenApiObject  # NOQA (re-exported)  #34 (line in Coconut source)
from prelude.Data.OpenApi.Internal import Discriminator  # NOQA (re-exported)  #34 (line in Coconut source)
from prelude.Data.OpenApi.Internal import Xml  # NOQA (re-exported)  #34 (line in Coconut source)
from prelude.Data.OpenApi.Internal import Responses  # NOQA (re-exported)  #34 (line in Coconut source)
from prelude.Data.OpenApi.Internal import Response  # NOQA (re-exported)  #34 (line in Coconut source)
from prelude.Data.OpenApi.Internal import SecurityScheme  # NOQA (re-exported)  #34 (line in Coconut source)
from prelude.Data.OpenApi.Internal import SecuritySchemeType  # NOQA (re-exported)  #34 (line in Coconut source)
from prelude.Data.OpenApi.Internal import SecuritySchemeHttp  # NOQA (re-exported)  #34 (line in Coconut source)
from prelude.Data.OpenApi.Internal import SecuritySchemeApiKey  # NOQA (re-exported)  #34 (line in Coconut source)
from prelude.Data.OpenApi.Internal import SecuritySchemeOAuth2  # NOQA (re-exported)  #34 (line in Coconut source)
from prelude.Data.OpenApi.Internal import SecuritySchemeOpenIdConnect  # NOQA (re-exported)  #34 (line in Coconut source)
from prelude.Data.OpenApi.Internal import SecurityRequirement  # NOQA (re-exported)  #34 (line in Coconut source)
from prelude.Data.OpenApi.Internal import ApiKeyLocation  # NOQA (re-exported)  #34 (line in Coconut source)
from prelude.Data.OpenApi.Internal import ApiKeyQuery  # NOQA (re-exported)  #34 (line in Coconut source)
from prelude.Data.OpenApi.Internal import ApiKeyHeader  # NOQA (re-exported)  #34 (line in Coconut source)
from prelude.Data.OpenApi.Internal import ApiKeyCookie  # NOQA (re-exported)  #34 (line in Coconut source)
from prelude.Data.OpenApi.Internal import OAuth2Flow  # NOQA (re-exported)  #34 (line in Coconut source)
from prelude.Data.OpenApi.Internal import OAuth2Flows  # NOQA (re-exported)  #34 (line in Coconut source)
from prelude.Data.OpenApi.Internal import Ref  # NOQA (re-exported)  #34 (line in Coconut source)
from prelude.Data.OpenApi.Internal import Referenced  # NOQA (re-exported)  #34 (line in Coconut source)
from prelude.Data.OpenApi.Internal import lowerOpenApiSpecVersion  # NOQA (re-exported)  #34 (line in Coconut source)
from prelude.Data.OpenApi.Internal import upperOpenApiSpecVersion  # NOQA (re-exported)  #34 (line in Coconut source)
from prelude.Data.OpenApi.SchemaOptions import SchemaOptions  # NOQA (re-exported)  #99 (line in Coconut source)
from prelude.Data.OpenApi.SchemaOptions import defaultSchemaOptions  # NOQA (re-exported)  #99 (line in Coconut source)
from prelude.Data.OpenApi.SchemaOptions import fromAesonOptions  # NOQA (re-exported)  #99 (line in Coconut source)
from prelude.Data.OpenApi.SchemaOptions import deriveSchema  # NOQA (re-exported)  #99 (line in Coconut source)
from prelude.Data.OpenApi.ParamSchema import toParamSchema  # NOQA (re-exported)  #105 (line in Coconut source)
from prelude.Data.OpenApi.ParamSchema import genericToParamSchema  # NOQA (re-exported)  #105 (line in Coconut source)
from prelude.Data.OpenApi.ParamSchema import toParamSchemaBoundedIntegral  # NOQA (re-exported)  #105 (line in Coconut source)
from prelude.Data.OpenApi.ParamSchema import toSchemaBoundedIntegral  # NOQA (re-exported)  #105 (line in Coconut source)
from prelude.Data.OpenApi.ParamSchema import binarySchema  # NOQA (re-exported)  #105 (line in Coconut source)
from prelude.Data.OpenApi.ParamSchema import byteSchema  # NOQA (re-exported)  #105 (line in Coconut source)
from prelude.Data.OpenApi.ParamSchema import passwordSchema  # NOQA (re-exported)  #105 (line in Coconut source)
from prelude.Data.OpenApi.Schema import declareNamedSchema  # NOQA (re-exported)  #114 (line in Coconut source)
from prelude.Data.OpenApi.Schema import declareSchema  # NOQA (re-exported)  #114 (line in Coconut source)
from prelude.Data.OpenApi.Schema import declareSchemaRef  # NOQA (re-exported)  #114 (line in Coconut source)
from prelude.Data.OpenApi.Schema import toNamedSchema  # NOQA (re-exported)  #114 (line in Coconut source)
from prelude.Data.OpenApi.Schema import toSchema  # NOQA (re-exported)  #114 (line in Coconut source)
from prelude.Data.OpenApi.Schema import toSchemaRef  # NOQA (re-exported)  #114 (line in Coconut source)
from prelude.Data.OpenApi.Schema import schemaName  # NOQA (re-exported)  #114 (line in Coconut source)
from prelude.Data.OpenApi.Schema import toInlinedSchema  # NOQA (re-exported)  #114 (line in Coconut source)
from prelude.Data.OpenApi.Schema import genericDeclareNamedSchema  # NOQA (re-exported)  #114 (line in Coconut source)
from prelude.Data.OpenApi.Schema import genericDeclareSchema  # NOQA (re-exported)  #114 (line in Coconut source)
from prelude.Data.OpenApi.Schema import genericDeclareNamedSchemaNewtype  # NOQA (re-exported)  #114 (line in Coconut source)
from prelude.Data.OpenApi.Schema import genericNameSchema  # NOQA (re-exported)  #114 (line in Coconut source)
from prelude.Data.OpenApi.Schema import genericToNamedSchemaBoundedIntegral  # NOQA (re-exported)  #114 (line in Coconut source)
from prelude.Data.OpenApi.Schema import declareSchemaBoundedEnumKeyMapping  # NOQA (re-exported)  #114 (line in Coconut source)
from prelude.Data.OpenApi.Schema import toSchemaBoundedEnumKeyMapping  # NOQA (re-exported)  #114 (line in Coconut source)
from prelude.Data.OpenApi.Schema import paramSchemaToNamedSchema  # NOQA (re-exported)  #114 (line in Coconut source)
from prelude.Data.OpenApi.Schema import paramSchemaToSchema  # NOQA (re-exported)  #114 (line in Coconut source)
from prelude.Data.OpenApi.Schema import nullarySchema  # NOQA (re-exported)  #114 (line in Coconut source)
from prelude.Data.OpenApi.Schema import sketchSchema  # NOQA (re-exported)  #114 (line in Coconut source)
from prelude.Data.OpenApi.Schema import sketchStrictSchema  # NOQA (re-exported)  #114 (line in Coconut source)
from prelude.Data.OpenApi.Schema import inlineNonRecursiveSchemas  # NOQA (re-exported)  #114 (line in Coconut source)
from prelude.Data.OpenApi.Schema import inlineAllSchemas  # NOQA (re-exported)  #114 (line in Coconut source)
from prelude.Data.OpenApi.Schema import inlineSchemas  # NOQA (re-exported)  #114 (line in Coconut source)
from prelude.Data.OpenApi.Schema import inlineSchemasWhen  # NOQA (re-exported)  #114 (line in Coconut source)
from prelude.Data.OpenApi.Declare import Declare  # NOQA (re-exported)  #140 (line in Coconut source)
from prelude.Data.OpenApi.Declare import declare  # NOQA (re-exported)  #140 (line in Coconut source)
from prelude.Data.OpenApi.Declare import look  # NOQA (re-exported)  #140 (line in Coconut source)
from prelude.Data.OpenApi.Declare import looks  # NOQA (re-exported)  #140 (line in Coconut source)
from prelude.Data.OpenApi.Declare import runDeclare  # NOQA (re-exported)  #140 (line in Coconut source)
from prelude.Data.OpenApi.Declare import evalDeclare  # NOQA (re-exported)  #140 (line in Coconut source)
from prelude.Data.OpenApi.Declare import execDeclare  # NOQA (re-exported)  #140 (line in Coconut source)
from prelude.Data.OpenApi.Declare import undeclare  # NOQA (re-exported)  #140 (line in Coconut source)
from prelude.Data.OpenApi.Operation import allOperations  # NOQA (re-exported)  #150 (line in Coconut source)
from prelude.Data.OpenApi.Operation import operationsOf  # NOQA (re-exported)  #150 (line in Coconut source)
from prelude.Data.OpenApi.Operation import applyTags  # NOQA (re-exported)  #150 (line in Coconut source)
from prelude.Data.OpenApi.Operation import applyTagsFor  # NOQA (re-exported)  #150 (line in Coconut source)
from prelude.Data.OpenApi.Operation import setResponse  # NOQA (re-exported)  #150 (line in Coconut source)
from prelude.Data.OpenApi.Operation import setResponseWith  # NOQA (re-exported)  #150 (line in Coconut source)
from prelude.Data.OpenApi.Operation import setResponseFor  # NOQA (re-exported)  #150 (line in Coconut source)
from prelude.Data.OpenApi.Operation import setResponseForWith  # NOQA (re-exported)  #150 (line in Coconut source)
from prelude.Data.OpenApi.Operation import prependPath  # NOQA (re-exported)  #150 (line in Coconut source)
from prelude.Data.OpenApi.Operation import declareResponse  # NOQA (re-exported)  #150 (line in Coconut source)
from prelude.Data.OpenApi.Schema.Validation import ValidationError  # NOQA (re-exported)  #162 (line in Coconut source)
from prelude.Data.OpenApi.Schema.Validation import validateToJSON  # NOQA (re-exported)  #162 (line in Coconut source)
from prelude.Data.OpenApi.Schema.Validation import validateToJSONWithPatternChecker  # NOQA (re-exported)  #162 (line in Coconut source)
from prelude.Data.OpenApi.Schema.Validation import validatePrettyToJSON  # NOQA (re-exported)  #162 (line in Coconut source)
from prelude.Data.OpenApi.Schema.Validation import renderValidationErrors  # NOQA (re-exported)  #162 (line in Coconut source)
from prelude.Data.OpenApi.Schema.Validation import validateJSON  # NOQA (re-exported)  #162 (line in Coconut source)
from prelude.Data.OpenApi.Schema.Validation import validateJSONWithPatternChecker  # NOQA (re-exported)  #162 (line in Coconut source)


__all__ = [  #173 (line in Coconut source)
    "OpenApi",  #174 (line in Coconut source)
    "Info",  #175 (line in Coconut source)
    "Contact",  #176 (line in Coconut source)
    "License",  #177 (line in Coconut source)
    "Server",  #178 (line in Coconut source)
    "ServerVariable",  #179 (line in Coconut source)
    "Components",  #180 (line in Coconut source)
    "Definitions",  #181 (line in Coconut source)
    "PathItem",  #182 (line in Coconut source)
    "Operation",  #183 (line in Coconut source)
    "Tag",  #184 (line in Coconut source)
    "ExternalDocs",  #185 (line in Coconut source)
    "RequestBody",  #186 (line in Coconut source)
    "MediaTypeObject",  #187 (line in Coconut source)
    "Encoding",  #188 (line in Coconut source)
    "Style",  #189 (line in Coconut source)
    "StyleMatrix",  #190 (line in Coconut source)
    "StyleLabel",  #191 (line in Coconut source)
    "StyleForm",  #192 (line in Coconut source)
    "StyleSimple",  #193 (line in Coconut source)
    "StyleSpaceDelimited",  #194 (line in Coconut source)
    "StylePipeDelimited",  #195 (line in Coconut source)
    "StyleDeepObject",  #196 (line in Coconut source)
    "Param",  #197 (line in Coconut source)
    "ParamLocation",  #198 (line in Coconut source)
    "ParamQuery",  #199 (line in Coconut source)
    "ParamHeader",  #200 (line in Coconut source)
    "ParamPath",  #201 (line in Coconut source)
    "ParamCookie",  #202 (line in Coconut source)
    "Header",  #203 (line in Coconut source)
    "Example",  #204 (line in Coconut source)
    "Link",  #205 (line in Coconut source)
    "Schema",  #206 (line in Coconut source)
    "NamedSchema",  #207 (line in Coconut source)
    "OpenApiType",  #208 (line in Coconut source)
    "OpenApiString",  #209 (line in Coconut source)
    "OpenApiNumber",  #210 (line in Coconut source)
    "OpenApiInteger",  #211 (line in Coconut source)
    "OpenApiBoolean",  #212 (line in Coconut source)
    "OpenApiArray",  #213 (line in Coconut source)
    "OpenApiNull",  #214 (line in Coconut source)
    "OpenApiObject",  #215 (line in Coconut source)
    "Discriminator",  #216 (line in Coconut source)
    "Xml",  #217 (line in Coconut source)
    "Responses",  #218 (line in Coconut source)
    "Response",  #219 (line in Coconut source)
    "SecurityScheme",  #220 (line in Coconut source)
    "SecuritySchemeType",  #221 (line in Coconut source)
    "SecuritySchemeHttp",  #222 (line in Coconut source)
    "SecuritySchemeApiKey",  #223 (line in Coconut source)
    "SecuritySchemeOAuth2",  #224 (line in Coconut source)
    "SecuritySchemeOpenIdConnect",  #225 (line in Coconut source)
    "SecurityRequirement",  #226 (line in Coconut source)
    "ApiKeyLocation",  #227 (line in Coconut source)
    "ApiKeyQuery",  #228 (line in Coconut source)
    "ApiKeyHeader",  #229 (line in Coconut source)
    "ApiKeyCookie",  #230 (line in Coconut source)
    "OAuth2Flow",  #231 (line in Coconut source)
    "OAuth2Flows",  #232 (line in Coconut source)
    "Ref",  #233 (line in Coconut source)
    "Referenced",  #234 (line in Coconut source)
    "lowerOpenApiSpecVersion",  #235 (line in Coconut source)
    "upperOpenApiSpecVersion",  #236 (line in Coconut source)
    "SchemaOptions",  #237 (line in Coconut source)
    "defaultSchemaOptions",  #238 (line in Coconut source)
    "fromAesonOptions",  #239 (line in Coconut source)
    "deriveSchema",  #240 (line in Coconut source)
    "toParamSchema",  #241 (line in Coconut source)
    "genericToParamSchema",  #242 (line in Coconut source)
    "toParamSchemaBoundedIntegral",  #243 (line in Coconut source)
    "toSchemaBoundedIntegral",  #244 (line in Coconut source)
    "binarySchema",  #245 (line in Coconut source)
    "byteSchema",  #246 (line in Coconut source)
    "passwordSchema",  #247 (line in Coconut source)
    "declareNamedSchema",  #248 (line in Coconut source)
    "declareSchema",  #249 (line in Coconut source)
    "declareSchemaRef",  #250 (line in Coconut source)
    "toNamedSchema",  #251 (line in Coconut source)
    "toSchema",  #252 (line in Coconut source)
    "toSchemaRef",  #253 (line in Coconut source)
    "schemaName",  #254 (line in Coconut source)
    "toInlinedSchema",  #255 (line in Coconut source)
    "genericDeclareNamedSchema",  #256 (line in Coconut source)
    "genericDeclareSchema",  #257 (line in Coconut source)
    "genericDeclareNamedSchemaNewtype",  #258 (line in Coconut source)
    "genericNameSchema",  #259 (line in Coconut source)
    "genericToNamedSchemaBoundedIntegral",  #260 (line in Coconut source)
    "declareSchemaBoundedEnumKeyMapping",  #261 (line in Coconut source)
    "toSchemaBoundedEnumKeyMapping",  #262 (line in Coconut source)
    "paramSchemaToNamedSchema",  #263 (line in Coconut source)
    "paramSchemaToSchema",  #264 (line in Coconut source)
    "nullarySchema",  #265 (line in Coconut source)
    "sketchSchema",  #266 (line in Coconut source)
    "sketchStrictSchema",  #267 (line in Coconut source)
    "inlineNonRecursiveSchemas",  #268 (line in Coconut source)
    "inlineAllSchemas",  #269 (line in Coconut source)
    "inlineSchemas",  #270 (line in Coconut source)
    "inlineSchemasWhen",  #271 (line in Coconut source)
    "Declare",  #272 (line in Coconut source)
    "declare",  #273 (line in Coconut source)
    "look",  #274 (line in Coconut source)
    "looks",  #275 (line in Coconut source)
    "runDeclare",  #276 (line in Coconut source)
    "evalDeclare",  #277 (line in Coconut source)
    "execDeclare",  #278 (line in Coconut source)
    "undeclare",  #279 (line in Coconut source)
    "allOperations",  #280 (line in Coconut source)
    "operationsOf",  #281 (line in Coconut source)
    "applyTags",  #282 (line in Coconut source)
    "applyTagsFor",  #283 (line in Coconut source)
    "setResponse",  #284 (line in Coconut source)
    "setResponseWith",  #285 (line in Coconut source)
    "setResponseFor",  #286 (line in Coconut source)
    "setResponseForWith",  #287 (line in Coconut source)
    "prependPath",  #288 (line in Coconut source)
    "declareResponse",  #289 (line in Coconut source)
    "ValidationError",  #290 (line in Coconut source)
    "validateToJSON",  #291 (line in Coconut source)
    "validateToJSONWithPatternChecker",  #292 (line in Coconut source)
    "validatePrettyToJSON",  #293 (line in Coconut source)
    "renderValidationErrors",  #294 (line in Coconut source)
    "validateJSON",  #295 (line in Coconut source)
    "validateJSONWithPatternChecker"]  #296 (line in Coconut source)
