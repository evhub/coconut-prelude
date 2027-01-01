#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xfd1fe4b3

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../../prelude-source/Data/Morpheus/Core.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Morpheus.Core (the morpheus-graphql-core package): reading and checking
GraphQL's requests and schemas.

    schema = parseSchema(b"type Query { hero(name: String!): Hero } type Hero { age: Int }")
    request = GQLRequest("{ hero(name: \"Ada\") { age } }")
    schema.__bind__(parseRequestWith$(defaultConfig, ?, request))  # an Operation, or errors

What's given is a Result: a Success, with any warnings, or a Failure, with all
of the errors that were found, which are GQLErrors. render gives back the text
of a schema or an operation.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev142', '39', True)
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



from prelude.Data.Morpheus.Internal.AST import ExecutableDocument  #14 (line in Coconut source)
from prelude.Data.Morpheus.Internal.AST import Operation  #14 (line in Coconut source)
from prelude.Data.Morpheus.Internal.AST import Schema  #14 (line in Coconut source)
from prelude.Data.Morpheus.Internal.AST import mergeSchema  #14 (line in Coconut source)
from prelude.Data.Morpheus.Internal.AST import render  #14 (line in Coconut source)
from prelude.Data.Morpheus.Internal.Document import parseSchema  #17 (line in Coconut source)
from prelude.Data.Morpheus.Internal.Document import validateSchema  #17 (line in Coconut source)
from prelude.Data.Morpheus.Internal.Error import GQLError  #18 (line in Coconut source)
from prelude.Data.Morpheus.Internal.Error import Position  #18 (line in Coconut source)
from prelude.Data.Morpheus.Internal.Error import renderGQLErrors  #18 (line in Coconut source)
from prelude.Data.Morpheus.Internal.Input import Config  #19 (line in Coconut source)
from prelude.Data.Morpheus.Internal.Input import FULL_VALIDATION  #19 (line in Coconut source)
from prelude.Data.Morpheus.Internal.Input import LIMITED_VALIDATION  #19 (line in Coconut source)
from prelude.Data.Morpheus.Internal.Input import VALIDATION_MODE  #19 (line in Coconut source)
from prelude.Data.Morpheus.Internal.Input import WITHOUT_VARIABLES  #19 (line in Coconut source)
from prelude.Data.Morpheus.Internal.Input import debugConfig  #19 (line in Coconut source)
from prelude.Data.Morpheus.Internal.Input import defaultConfig  #19 (line in Coconut source)
from prelude.Data.Morpheus.Internal.IO import Data  #28 (line in Coconut source)
from prelude.Data.Morpheus.Internal.IO import Errors  #28 (line in Coconut source)
from prelude.Data.Morpheus.Internal.IO import GQLRequest  #28 (line in Coconut source)
from prelude.Data.Morpheus.Internal.IO import GQLResponse  #28 (line in Coconut source)
from prelude.Data.Morpheus.Internal.IO import renderResponse  #28 (line in Coconut source)
from prelude.Data.Morpheus.Internal.Parser import parseDefinitions  #31 (line in Coconut source)
from prelude.Data.Morpheus.Internal.Parser import parseTypeDefinitions  #31 (line in Coconut source)
import prelude.Data.Morpheus.Internal.Parser as _Parser  #32 (line in Coconut source)
from prelude.Data.Morpheus.Internal.Query import validateRequest  #33 (line in Coconut source)
from prelude.Data.Morpheus.Internal.Result import Failure  #34 (line in Coconut source)
from prelude.Data.Morpheus.Internal.Result import GQLResult  #34 (line in Coconut source)
from prelude.Data.Morpheus.Internal.Result import Result  #34 (line in Coconut source)
from prelude.Data.Morpheus.Internal.Result import Success  #34 (line in Coconut source)
from prelude.Data.Morpheus.Internal.Result import resultOr  #34 (line in Coconut source)
from prelude.Data.Morpheus.Internal.Result import sortErrors  #34 (line in Coconut source)
from prelude.Data.Morpheus.Internal.Result import toEither  #34 (line in Coconut source)
from prelude.Data.Morpheus.Internal.System import internalSchema  #37 (line in Coconut source)


@_coconut_tco  #40 (line in Coconut source)
def parseRequest(request: GQLRequest) -> GQLResult[ExecutableDocument]:  #40 (line in Coconut source)
    """
    parseRequest :: GQLRequest -> GQLResult ExecutableDocument
    -- what it says, whether or not it can be answered
    """  #44 (line in Coconut source)
    return _coconut_tail_call_of(_Parser.parseRequest)(request.query, request.variables)  #45 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseRequest)  #40 (line in Coconut source)


@_coconut_tco  #48 (line in Coconut source)
def parseRequestWith(  #48 (line in Coconut source)
    config: Config,  #49 (line in Coconut source)
    schema: Schema,  #50 (line in Coconut source)
    request: GQLRequest  #51 (line in Coconut source)
    ) -> GQLResult[Operation]:  #52 (line in Coconut source)
    """
    parseRequestWith :: Config -> Schema VALID -> GQLRequest -> GQLResult (Operation VALID)
    """  #55 (line in Coconut source)
    return _coconut_tail_call_of(parseRequest(request).__bind__)(  #56 (line in Coconut source)
        lambda document: mergeSchema(internalSchema(), schema).__bind__(  #57 (line in Coconut source)
            lambda whole: validateRequest(config, whole, document)))  #58 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseRequestWith)  #48 (line in Coconut source)


@_coconut_tco  #63 (line in Coconut source)
def parseFullSchema(text: bytes) -> GQLResult[Schema]:  #63 (line in Coconut source)
    """
    parseFullSchema :: ByteString -> GQLResult (Schema VALID)
    -- with what's in every schema
    """  #67 (line in Coconut source)
    return _coconut_tail_call_of(parseSchema(text).__bind__)(_coconut_partial(mergeSchema, internalSchema()))  #68 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseFullSchema)  #63 (line in Coconut source)


__all__ = [  #71 (line in Coconut source)
    "Config",  #72 (line in Coconut source)
    "Data",  #73 (line in Coconut source)
    "debugConfig",  #74 (line in Coconut source)
    "defaultConfig",  #75 (line in Coconut source)
    "Errors",  #76 (line in Coconut source)
    "ExecutableDocument",  #77 (line in Coconut source)
    "Failure",  #78 (line in Coconut source)
    "FULL_VALIDATION",  #79 (line in Coconut source)
    "GQLError",  #80 (line in Coconut source)
    "GQLRequest",  #81 (line in Coconut source)
    "GQLResponse",  #82 (line in Coconut source)
    "GQLResult",  #83 (line in Coconut source)
    "internalSchema",  #84 (line in Coconut source)
    "LIMITED_VALIDATION",  #85 (line in Coconut source)
    "mergeSchema",  #86 (line in Coconut source)
    "Operation",  #87 (line in Coconut source)
    "parseDefinitions",  #88 (line in Coconut source)
    "parseFullSchema",  #89 (line in Coconut source)
    "parseRequest",  #90 (line in Coconut source)
    "parseRequestWith",  #91 (line in Coconut source)
    "parseSchema",  #92 (line in Coconut source)
    "parseTypeDefinitions",  #93 (line in Coconut source)
    "Position",  #94 (line in Coconut source)
    "render",  #95 (line in Coconut source)
    "renderGQLErrors",  #96 (line in Coconut source)
    "renderResponse",  #97 (line in Coconut source)
    "Result",  #98 (line in Coconut source)
    "resultOr",  #99 (line in Coconut source)
    "Schema",  #100 (line in Coconut source)
    "sortErrors",  #101 (line in Coconut source)
    "Success",  #102 (line in Coconut source)
    "toEither",  #103 (line in Coconut source)
    "validateRequest",  #104 (line in Coconut source)
    "validateSchema",  #105 (line in Coconut source)
    "VALIDATION_MODE",  #106 (line in Coconut source)
    "WITHOUT_VARIABLES"]  #107 (line in Coconut source)
