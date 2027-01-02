#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x53c01592

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../../prelude-source/Data/OpenApi/Schema/Generator.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.OpenApi.Schema.Generator: arbitrary JSON that fits a schema, for checking
that a type can be parsed from whatever its schema allows.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev144', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__)))))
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
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-3])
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



if TYPE_CHECKING:  #6 (line in Coconut source)
    import typing as T  #6 (line in Coconut source)
else:  #6 (line in Coconut source)
    try:  #6 (line in Coconut source)
        T = _coconut.typing  #6 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #6 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #6 (line in Coconut source)

from prelude.base.classes import fmap  #8 (line in Coconut source)
from prelude.base.classes import pure  #8 (line in Coconut source)
from prelude.base.do_notation import do  #9 (line in Coconut source)
from prelude.base.foldable import mapM  #10 (line in Coconut source)
from prelude.base.foldable import traverse  #10 (line in Coconut source)
from prelude.base.types import Left  #11 (line in Coconut source)
from prelude.base.types import Right  #11 (line in Coconut source)
from prelude.Data.Aeson import Array  #12 (line in Coconut source)
from prelude.Data.Aeson import Bool  #12 (line in Coconut source)
from prelude.Data.Aeson import Null  #12 (line in Coconut source)
from prelude.Data.Aeson import Number  #12 (line in Coconut source)
from prelude.Data.Aeson import Object  #12 (line in Coconut source)
from prelude.Data.Aeson import parseJSON  #12 (line in Coconut source)
from prelude.Data.Aeson import String  #12 (line in Coconut source)
from prelude.Data.Aeson import toJSON  #12 (line in Coconut source)
from prelude.Data.Aeson import Value  #12 (line in Coconut source)
from prelude.Data.OpenApi.Declare import runDeclare  #23 (line in Coconut source)
from prelude.Data.OpenApi.Internal import Definitions  #24 (line in Coconut source)
from prelude.Data.OpenApi.Internal import OpenApiArray  #24 (line in Coconut source)
from prelude.Data.OpenApi.Internal import OpenApiBoolean  #24 (line in Coconut source)
from prelude.Data.OpenApi.Internal import OpenApiInteger  #24 (line in Coconut source)
from prelude.Data.OpenApi.Internal import OpenApiNull  #24 (line in Coconut source)
from prelude.Data.OpenApi.Internal import OpenApiNumber  #24 (line in Coconut source)
from prelude.Data.OpenApi.Internal import OpenApiObject  #24 (line in Coconut source)
from prelude.Data.OpenApi.Internal import OpenApiString  #24 (line in Coconut source)
from prelude.Data.OpenApi.Internal import OpenApiType  #24 (line in Coconut source)
from prelude.Data.OpenApi.Internal import Ref  #24 (line in Coconut source)
from prelude.Data.OpenApi.Internal import Referenced  #24 (line in Coconut source)
from prelude.Data.OpenApi.Internal import Schema  #24 (line in Coconut source)
from prelude.Data.OpenApi.Schema import declareSchema  #38 (line in Coconut source)
from prelude.Data.OpenApi.Schema.Validation import inferSchemaTypes  #39 (line in Coconut source)
from prelude.Test.QuickCheck import arbitrary  #40 (line in Coconut source)
from prelude.Test.QuickCheck import choose  #40 (line in Coconut source)
from prelude.Test.QuickCheck import counterexample  #40 (line in Coconut source)
from prelude.Test.QuickCheck import elements  #40 (line in Coconut source)
from prelude.Test.QuickCheck import forAll  #40 (line in Coconut source)
from prelude.Test.QuickCheck import Gen  #40 (line in Coconut source)
from prelude.Test.QuickCheck import oneof  #40 (line in Coconut source)
from prelude.Test.QuickCheck import property  #40 (line in Coconut source)
from prelude.Test.QuickCheck import Property  #40 (line in Coconut source)
from prelude.Test.QuickCheck import resize  #40 (line in Coconut source)
from prelude.Test.QuickCheck import shuffle  #40 (line in Coconut source)
from prelude.Test.QuickCheck import sized  #40 (line in Coconut source)
from prelude.Test.QuickCheck import vectorOf  #40 (line in Coconut source)


def dereference(definitions: Definitions[Schema], schema: Referenced[Schema]) -> Schema:  #57 (line in Coconut source)
    """
    dereference :: Definitions a -> Referenced a -> a
    """  #60 (line in Coconut source)
    return definitions[schema.name] if (isinstance)(schema, Ref) else T.cast(Schema, schema)  #61 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(dereference)  #57 (line in Coconut source)


@_coconut_tco  #64 (line in Coconut source)
def schemaGen(  #64 (line in Coconut source)
    definitions: Definitions[Schema],  #65 (line in Coconut source)
    schema: Referenced[Schema]  #66 (line in Coconut source)
    ) -> Gen[Value]:  #67 (line in Coconut source)
    """
    schemaGen :: Definitions Schema -> Schema -> Gen Value
    """  #70 (line in Coconut source)
    return _coconut_tail_call_of(_generate)(definitions, dereference(definitions, schema))  #71 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(schemaGen)  #64 (line in Coconut source)


@_coconut_tco  #74 (line in Coconut source)
def _generate(definitions: Definitions[Schema], schema: Schema) -> Gen[Value]:  #74 (line in Coconut source)
    if schema.enum_ is not None:  #75 (line in Coconut source)
        return _coconut_tail_call_of((elements))(  #76 (line in Coconut source)
            (list)(  #79 (line in Coconut source)
            (map)(toJSON,  #78 (line in Coconut source)
            schema.enum_)))  #77 (line in Coconut source)
    variants = (schema.anyOf if (__coconut_none_coalesce_0__ := schema.oneOf) is None else __coconut_none_coalesce_0__)  #82 (line in Coconut source)
    if variants is not None:  #83 (line in Coconut source)
        # (what's inside of itself has to end)
        return _coconut_tail_call_of(sized)(lambda n: elements(  #85 (line in Coconut source)
            variants  #86 (line in Coconut source)
            if n  #87 (line in Coconut source)
            else [variant for variant in variants if _is_simple(definitions, variant)]  #88 (line in Coconut source)
            or variants  #89 (line in Coconut source)
            ).__bind__(_coconut_partial(schemaGen, definitions)))  #90 (line in Coconut source)
    types = [schema.type_,] if schema.type_ is not None else inferSchemaTypes(schema)  #91 (line in Coconut source)
    # (anything fits a schema that doesn't say anything)
    if not types:  #95 (line in Coconut source)
        return _coconut_tail_call_of(arbitrary)(Value)  #94 (line in Coconut source)
    return _coconut_tail_call_of(oneof)([_of_type(definitions, schema, tp) for tp in types])  #96 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_generate)  #74 (line in Coconut source)


def _is_simple(definitions: Definitions[Schema], variant: Referenced[Schema]) -> bool:  #100 (line in Coconut source)
    return all(  #101 (line in Coconut source)
        (not (isinstance)(inner, Ref) and T.cast(Schema, inner).items is None  #102 (line in Coconut source)
        for inner in dereference(definitions, variant).properties.values()))  #103 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_simple)  #100 (line in Coconut source)


if TYPE_CHECKING:  #107 (line in Coconut source)
    @_coconut_tco  #107 (line in Coconut source)
    def _of_type(definitions: Definitions[Schema], schema: Schema, tp: OpenApiType) -> Gen[Value]:  #107 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #107 (line in Coconut source)
            if _coconut.isinstance(tp, _coconut.unhandled_data_type(OpenApiBoolean, 0)[0] or OpenApiBoolean) or _coconut.isinstance(tp, _coconut.unhandled_data_type(OpenApiNull, 0)[0] or OpenApiNull) or _coconut.isinstance(tp, _coconut.unhandled_data_type(OpenApiNumber, 0)[0] or OpenApiNumber) or _coconut.isinstance(tp, _coconut.unhandled_data_type(OpenApiInteger, 0)[0] or OpenApiInteger) or _coconut.isinstance(tp, _coconut.unhandled_data_type(OpenApiArray, 0)[0] or OpenApiArray) or _coconut.isinstance(tp, _coconut.unhandled_data_type(OpenApiString, 0)[0] or OpenApiString) or _coconut.isinstance(tp, _coconut.unhandled_data_type(OpenApiObject, 0)[0] or OpenApiObject):  #107 (line in Coconut source)
                pass  #107 (line in Coconut source)
            else:  #107 (line in Coconut source)
                _coconut.match_must_be_total(tp)  #107 (line in Coconut source)
        _coconut_case_fields_0 = _coconut_match_fields(None, OpenApiBoolean, 'OpenApiBoolean', 0)  # type: _coconut_matched_fields  #109 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, OpenApiNull, 'OpenApiNull', 0)  # type: _coconut_matched_fields  #110 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, OpenApiNumber, 'OpenApiNumber', 0)  # type: _coconut_matched_fields  #111 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, OpenApiInteger, 'OpenApiInteger', 0)  # type: _coconut_matched_fields  #112 (line in Coconut source)
        _coconut_case_fields_4 = _coconut_match_fields(None, OpenApiArray, 'OpenApiArray', 0)  # type: _coconut_matched_fields  #115 (line in Coconut source)
        _coconut_case_fields_5 = _coconut_match_fields(None, OpenApiString, 'OpenApiString', 0)  # type: _coconut_matched_fields  #118 (line in Coconut source)
        _coconut_case_fields_6 = _coconut_match_fields(None, OpenApiObject, 'OpenApiObject', 0)  # type: _coconut_matched_fields  #125 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(OpenApiBoolean, _coconut.typing.cast(OpenApiBoolean, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #109 (line in Coconut source)
        if _coconut.is_instance(tp, _coconut_case_instance_0):  #109 (line in Coconut source)
            return (fmap)(Bool, arbitrary(bool))  #109 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(OpenApiNull, _coconut.typing.cast(OpenApiNull, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #110 (line in Coconut source)
        if _coconut.is_instance(tp, _coconut_case_instance_1):  #110 (line in Coconut source)
            return pure(Null())  #110 (line in Coconut source)
        _coconut_case_instance_2 = _coconut.instance_of(OpenApiNumber, _coconut.typing.cast(OpenApiNumber, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #111 (line in Coconut source)
        if _coconut.is_instance(tp, _coconut_case_instance_2):  #111 (line in Coconut source)
            return (fmap)(Number, _number(schema, arbitrary(float)))  #111 (line in Coconut source)
        _coconut_case_instance_3 = _coconut.instance_of(OpenApiInteger, _coconut.typing.cast(OpenApiInteger, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #112 (line in Coconut source)
        if _coconut.is_instance(tp, _coconut_case_instance_3):  #112 (line in Coconut source)
            return (fmap)(  #112 (line in Coconut source)
                _coconut_base_compose(int, (Number, 0, False)),  #113 (line in Coconut source)
                _number(schema, arbitrary(int)))  #112 (line in Coconut source)
        _coconut_case_instance_4 = _coconut.instance_of(OpenApiArray, _coconut.typing.cast(OpenApiArray, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #115 (line in Coconut source)
        if _coconut.is_instance(tp, _coconut_case_instance_4):  #116 (line in Coconut source)
            return ((fmap)(_coconut_base_compose(tuple, (Array, 0, False)), _array(definitions, schema, schema.items)))  #116 (line in Coconut source)
        _coconut_case_instance_5 = _coconut.instance_of(OpenApiString, _coconut.typing.cast(OpenApiString, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #118 (line in Coconut source)
        if _coconut.is_instance(tp, _coconut_case_instance_5):  #124 (line in Coconut source)
            return (fmap)(_coconut_base_compose("".join, (String, 0, False)),  #124 (line in Coconut source)
                _length(schema.minLength, schema.maxLength).__bind__(  #122 (line in Coconut source)
                lambda n: vectorOf(n, _character)))  #123 (line in Coconut source)
        _coconut_case_instance_6 = _coconut.instance_of(OpenApiObject, _coconut.typing.cast(OpenApiObject, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #125 (line in Coconut source)
        if _coconut.is_instance(tp, _coconut_case_instance_6):  #125 (line in Coconut source)
            return _object(definitions, schema)  #125 (line in Coconut source)


        raise _coconut.NotImplementedError  #107 (line in Coconut source)
else:  #107 (line in Coconut source)
    @_coconut_tco  #107 (line in Coconut source)
    @_coconut_match_params('3 definitions, schema, tp', {"definitions": 'Definitions[Schema]', "schema": 'Schema', "tp": 'OpenApiType', "return": 'Gen[Value]'})  #107 (line in Coconut source)
    def _of_type(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #107 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #107 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #107 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #107 (line in Coconut source)
        if not _coconut_match_check_0:  #109 (line in Coconut source)
            if _coconut_match_args_len == 3:  #109 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[2]  #109 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, OpenApiBoolean if TYPE_CHECKING or _coconut_type(OpenApiBoolean) is _coconut_type else _coconut_checkable(OpenApiBoolean)):  #109 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_fields(_coconut_match_temp_0, OpenApiBoolean, 'OpenApiBoolean', 0)  # type: _coconut_matched_fields  #109 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #109 (line in Coconut source)
                        if not _coconut_match_kwargs:  #109 (line in Coconut source)
                            _coconut_match_check_0 = True  #109 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_1 is None:  #109 (line in Coconut source)
                        _coconut_match_check_0 = None  #109 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_0, OpenApiBoolean, 'OpenApiBoolean', 0, ())  #109 (line in Coconut source)
            if _coconut_match_check_0:  #109 (line in Coconut source)

                return _coconut_tail_call_of((fmap))(Bool, arbitrary(bool))  #109 (line in Coconut source)

        if not _coconut_match_check_0:  #110 (line in Coconut source)
            if _coconut_match_args_len == 3:  #110 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[2]  #110 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, OpenApiNull if TYPE_CHECKING or _coconut_type(OpenApiNull) is _coconut_type else _coconut_checkable(OpenApiNull)):  #110 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_2, OpenApiNull, 'OpenApiNull', 0)  # type: _coconut_matched_fields  #110 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #110 (line in Coconut source)
                        if not _coconut_match_kwargs:  #110 (line in Coconut source)
                            _coconut_match_check_0 = True  #110 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_3 is None:  #110 (line in Coconut source)
                        _coconut_match_check_0 = None  #110 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_2, OpenApiNull, 'OpenApiNull', 0, ())  #110 (line in Coconut source)
            if _coconut_match_check_0:  #110 (line in Coconut source)

                return _coconut_tail_call_of(pure)(Null())  #110 (line in Coconut source)

        if not _coconut_match_check_0:  #111 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("schema" not in _coconut_match_kwargs):  #111 (line in Coconut source)
                _coconut_match_set_name_schema = _coconut_match_args[1]  #111 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[2]  #111 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_4, OpenApiNumber if TYPE_CHECKING or _coconut_type(OpenApiNumber) is _coconut_type else _coconut_checkable(OpenApiNumber)):  #111 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_fields(_coconut_match_temp_4, OpenApiNumber, 'OpenApiNumber', 0)  # type: _coconut_matched_fields  #111 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #111 (line in Coconut source)
                        if not _coconut_match_kwargs:  #111 (line in Coconut source)
                            _coconut_match_check_0 = True  #111 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_5 is None:  #111 (line in Coconut source)
                        _coconut_match_check_0 = None  #111 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_4, OpenApiNumber, 'OpenApiNumber', 0, ())  #111 (line in Coconut source)
            if _coconut_match_check_0:  #111 (line in Coconut source)
                schema = _coconut_match_set_name_schema  #111 (line in Coconut source)

                return _coconut_tail_call_of((fmap))(Number, _number(schema, arbitrary(float)))  #111 (line in Coconut source)

        if not _coconut_match_check_0:  #112 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("schema" not in _coconut_match_kwargs):  #112 (line in Coconut source)
                _coconut_match_set_name_schema = _coconut_match_args[1]  #112 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[2]  #112 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_6, OpenApiInteger if TYPE_CHECKING or _coconut_type(OpenApiInteger) is _coconut_type else _coconut_checkable(OpenApiInteger)):  #112 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_fields(_coconut_match_temp_6, OpenApiInteger, 'OpenApiInteger', 0)  # type: _coconut_matched_fields  #112 (line in Coconut source)
                    if _coconut_match_temp_7 is not None:  #112 (line in Coconut source)
                        if not _coconut_match_kwargs:  #112 (line in Coconut source)
                            _coconut_match_check_0 = True  #112 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_7 is None:  #112 (line in Coconut source)
                        _coconut_match_check_0 = None  #112 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_6, OpenApiInteger, 'OpenApiInteger', 0, ())  #112 (line in Coconut source)
            if _coconut_match_check_0:  #112 (line in Coconut source)
                schema = _coconut_match_set_name_schema  #112 (line in Coconut source)

                return _coconut_tail_call_of((fmap))(  #112 (line in Coconut source)
                    _coconut_base_compose(int, (Number, 0, False)),  #113 (line in Coconut source)
                    _number(schema, arbitrary(int)))  #112 (line in Coconut source)

        if not _coconut_match_check_0:  #115 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("definitions" not in _coconut_match_kwargs) and ("schema" not in _coconut_match_kwargs):  #115 (line in Coconut source)
                _coconut_match_set_name_definitions = _coconut_match_args[0]  #115 (line in Coconut source)
                _coconut_match_set_name_schema = _coconut_match_args[1]  #115 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[2]  #115 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_8, OpenApiArray if TYPE_CHECKING or _coconut_type(OpenApiArray) is _coconut_type else _coconut_checkable(OpenApiArray)):  #115 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_fields(_coconut_match_temp_8, OpenApiArray, 'OpenApiArray', 0)  # type: _coconut_matched_fields  #115 (line in Coconut source)
                    if _coconut_match_temp_9 is not None:  #115 (line in Coconut source)
                        if not _coconut_match_kwargs:  #115 (line in Coconut source)
                            _coconut_match_check_0 = True  #115 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_9 is None:  #115 (line in Coconut source)
                        _coconut_match_check_0 = None  #115 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_8, OpenApiArray, 'OpenApiArray', 0, ())  #115 (line in Coconut source)
            if _coconut_match_check_0:  #115 (line in Coconut source)
                definitions = _coconut_match_set_name_definitions  #115 (line in Coconut source)
                schema = _coconut_match_set_name_schema  #115 (line in Coconut source)

                return _coconut_tail_call_of((fmap))(_coconut_base_compose(tuple, (Array, 0, False)), _array(definitions, schema, schema.items))  #116 (line in Coconut source)

        if not _coconut_match_check_0:  #118 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("schema" not in _coconut_match_kwargs):  #118 (line in Coconut source)
                _coconut_match_set_name_schema = _coconut_match_args[1]  #118 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[2]  #118 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_10,  #118 (line in Coconut source)
                    OpenApiString if TYPE_CHECKING or _coconut_type(OpenApiString) is _coconut_type else _coconut_checkable(OpenApiString)):  #121 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_fields(_coconut_match_temp_10, OpenApiString, 'OpenApiString', 0)  # type: _coconut_matched_fields  #118 (line in Coconut source)
                    if _coconut_match_temp_11 is not None:  #118 (line in Coconut source)
                        if not _coconut_match_kwargs:  #118 (line in Coconut source)
                            _coconut_match_check_0 = True  #118 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_11 is None:  #118 (line in Coconut source)
                        _coconut_match_check_0 = None  #118 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_10, OpenApiString, 'OpenApiString', 0, ())  #118 (line in Coconut source)
            if _coconut_match_check_0:  #118 (line in Coconut source)
                schema = _coconut_match_set_name_schema  #118 (line in Coconut source)

                return _coconut_tail_call_of((fmap))(_coconut_base_compose("".join, (String, 0, False)),  #124 (line in Coconut source)
                    _length(schema.minLength, schema.maxLength).__bind__(  #122 (line in Coconut source)
                    lambda n: vectorOf(n, _character)))  #123 (line in Coconut source)

        if not _coconut_match_check_0:  #125 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("definitions" not in _coconut_match_kwargs) and ("schema" not in _coconut_match_kwargs):  #125 (line in Coconut source)
                _coconut_match_set_name_definitions = _coconut_match_args[0]  #125 (line in Coconut source)
                _coconut_match_set_name_schema = _coconut_match_args[1]  #125 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[2]  #125 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_12, OpenApiObject if TYPE_CHECKING or _coconut_type(OpenApiObject) is _coconut_type else _coconut_checkable(OpenApiObject)):  #125 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_fields(_coconut_match_temp_12, OpenApiObject, 'OpenApiObject', 0)  # type: _coconut_matched_fields  #125 (line in Coconut source)
                    if _coconut_match_temp_13 is not None:  #125 (line in Coconut source)
                        if not _coconut_match_kwargs:  #125 (line in Coconut source)
                            _coconut_match_check_0 = True  #125 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_13 is None:  #125 (line in Coconut source)
                        _coconut_match_check_0 = None  #125 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_12, OpenApiObject, 'OpenApiObject', 0, ())  #125 (line in Coconut source)
            if _coconut_match_check_0:  #125 (line in Coconut source)
                definitions = _coconut_match_set_name_definitions  #125 (line in Coconut source)
                schema = _coconut_match_set_name_schema  #125 (line in Coconut source)

                return _coconut_tail_call_of(_object)(definitions, schema)  #125 (line in Coconut source)



        if not _coconut_match_check_0:  #107 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _of_type', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #107 (line in Coconut source)




_character = (fmap)(lambda s: s[:1] or "a", arbitrary(str))  #128 (line in Coconut source)


@_coconut_tco  #131 (line in Coconut source)
def _number(schema: Schema, unlimited: Gen[T.Any]) -> Gen[T.Any]:  #131 (line in Coconut source)
    if schema.minimum_ is None and schema.maximum_ is None:  #132 (line in Coconut source)
        return unlimited  #132 (line in Coconut source)
    return _coconut_tail_call_of(unlimited.__bind__)(lambda x: (  #132 (line in Coconut source)
        choose((schema.minimum_, schema.maximum_))  #133 (line in Coconut source)
        if schema.minimum_ is not None and schema.maximum_ is not None  #134 (line in Coconut source)
        else pure(  #135 (line in Coconut source)
            schema.minimum_ + abs(x)  #136 (line in Coconut source)
            if schema.maximum_ is None  #137 (line in Coconut source)
            else schema.maximum_ - abs(x))))  #138 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_number)  #131 (line in Coconut source)


@_coconut_tco  #143 (line in Coconut source)
def _length(least: _coconut.typing.Optional[int], most: _coconut.typing.Optional[int]) -> Gen[int]:  #143 (line in Coconut source)
    return _coconut_tail_call_of(sized)(lambda n: choose(((0 if least is None else least), max((0 if least is None else least), (n if most is None else most)))))  #144 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_length)  #143 (line in Coconut source)


if TYPE_CHECKING:  #147 (line in Coconut source)
    @_coconut_tco  #147 (line in Coconut source)
    def _array(definitions: Definitions[Schema], schema: Schema, items: T.Any) -> Gen[_coconut.typing.Sequence[Value]]:  #147 (line in Coconut source)

        if items is None:  #149 (line in Coconut source)
            return pure([])  #149 (line in Coconut source)
        _coconut_case_item_0 = items  #150 (line in Coconut source)
        if _coconut.bool():  #154 (line in Coconut source)
            _coconut_case_items_0 = _coconut_sentinel  #150 (line in Coconut source)
            return _length(schema.minItems, schema.maxItems).__bind__(  #154 (line in Coconut source)
                lambda n: _smaller(vectorOf(n, schemaGen(definitions, _coconut_case_items_0))))  #155 (line in Coconut source)
        _coconut_case_items_1 = _coconut_sentinel  #157 (line in Coconut source)
        return mapM(_coconut_partial(schemaGen, definitions), _coconut_case_items_1)  #157 (line in Coconut source)


else:  #147 (line in Coconut source)
    @_coconut_tco  #147 (line in Coconut source)
    @_coconut_match_params('0 definitions, schema, items', {"definitions": 'Definitions[Schema]', "schema": 'Schema', "items": 'T.Any', "return": 'Gen[_coconut.typing.Sequence[Value]]'})  #147 (line in Coconut source)
    def _array(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #147 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #147 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #147 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #147 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #147 (line in Coconut source)
        if not _coconut_match_check_1:  #149 (line in Coconut source)
            if _coconut_match_args_len == 3:  #149 (line in Coconut source)
                if _coconut_match_args[2] is None:  #149 (line in Coconut source)
                    if not _coconut_match_kwargs:  #149 (line in Coconut source)
                        _coconut_match_check_1 = True  #149 (line in Coconut source)
            if _coconut_match_check_1:  #149 (line in Coconut source)

                return _coconut_tail_call_of(pure)([])  #149 (line in Coconut source)

        if not _coconut_match_check_1:  #150 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #150 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("definitions" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("schema" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("items" in _coconut_match_kwargs)):  #150 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("definitions")  #150 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("schema")  #150 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("items")  #150 (line in Coconut source)
                _coconut_match_set_name_definitions = _coconut_match_temp_14  #150 (line in Coconut source)
                _coconut_match_set_name_schema = _coconut_match_temp_15  #150 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_16, (Schema, Ref)):  #150 (line in Coconut source)
                    _coconut_match_set_name_items = _coconut_match_temp_16  #150 (line in Coconut source)
                    if not _coconut_match_kwargs:  #150 (line in Coconut source)
                        _coconut_match_check_1 = True  #150 (line in Coconut source)
            if _coconut_match_check_1:  #150 (line in Coconut source)
                definitions = _coconut_match_set_name_definitions  #150 (line in Coconut source)
                schema = _coconut_match_set_name_schema  #150 (line in Coconut source)
                items = _coconut_match_set_name_items  #150 (line in Coconut source)

                return _coconut_tail_call_of(_length(schema.minItems, schema.maxItems).__bind__)(  #154 (line in Coconut source)
                    lambda n: _smaller(vectorOf(n, schemaGen(definitions, items))))  #155 (line in Coconut source)

        if not _coconut_match_check_1:  #157 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #157 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("definitions" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("items" in _coconut_match_kwargs)):  #157 (line in Coconut source)
                _coconut_match_set_name_definitions = _coconut_match_args[0]  #157 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("items")  #157 (line in Coconut source)
                _coconut_match_set_name_items = _coconut_match_temp_17  #157 (line in Coconut source)
                if not _coconut_match_kwargs:  #157 (line in Coconut source)
                    _coconut_match_check_1 = True  #157 (line in Coconut source)
            if _coconut_match_check_1:  #157 (line in Coconut source)
                definitions = _coconut_match_set_name_definitions  #157 (line in Coconut source)
                items = _coconut_match_set_name_items  #157 (line in Coconut source)

                return _coconut_tail_call_of(mapM)(_coconut_partial(schemaGen, definitions), items)  #157 (line in Coconut source)



        if _coconut_match_check_1 is False:  #147 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _array', _coconut_match_args, _coconut_match_kwargs)  #147 (line in Coconut source)




_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #160 (line in Coconut source)

@_coconut_tco  #160 (line in Coconut source)
def _smaller(gen: Gen[_coconut_typevar_A_0]) -> Gen[_coconut_typevar_A_0]:  #160 (line in Coconut source)
    return _coconut_tail_call_of(sized)(lambda n: resize(n // 2, gen))  #160 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_smaller)  #160 (line in Coconut source)


@do  #163 (line in Coconut source)
@_coconut_lazy_annotated  #164 (line in Coconut source)
async def _object(definitions: Definitions[Schema], schema: Schema) -> Gen[Value]:  #164 (line in Coconut source)
    optional = await shuffle(  #165 (line in Coconut source)
        [name for name in schema.properties if name not in schema.required])  #166 (line in Coconut source)
    n = await _length((len(schema.required) if (__coconut_none_coalesce_1__ := schema.minProperties) is None else __coconut_none_coalesce_1__), schema.maxProperties)  #168 (line in Coconut source)
    names = {*schema.required, *optional[:max(0, n - len(schema.required))]}  #169 (line in Coconut source)
    known = {name: inner for name, inner in schema.properties.items() if name in names}  #170 (line in Coconut source)
    others = {} if not (isinstance)(schema.additionalProperties, (Schema, Ref)) else {  #171 (line in Coconut source)
        name: schema.additionalProperties  #172 (line in Coconut source)
        for name in await vectorOf(max(0, n - len(known)), arbitrary(str))  #173 (line in Coconut source)
        if name not in schema.properties}  #174 (line in Coconut source)
    return (fmap)(  #176 (line in Coconut source)
        Object,  #177 (line in Coconut source)
        _smaller(traverse(_coconut_partial(schemaGen, definitions), {**known, **others})))  #176 (line in Coconut source)



@_coconut_tco  #181 (line in Coconut source)
def genValue(tp: T.Any) -> Gen[Value]:  #181 (line in Coconut source)
    """
    genValue :: ToSchema a => Proxy a -> Gen Value
    """  #184 (line in Coconut source)
    return _coconut_tail_call_of(schemaGen)(*runDeclare(declareSchema(tp)))  #185 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(genValue)  #181 (line in Coconut source)


@_coconut_tco  #188 (line in Coconut source)
def validateFromJSON(tp: T.Any) -> Property:  #188 (line in Coconut source)
    """
    validateFromJSON :: (ToSchema a, FromJSON a) => Proxy a -> Property
    -- that a type can be parsed from any JSON that fits its schema
    """  #192 (line in Coconut source)
    return _coconut_tail_call_of(forAll)(genValue(tp), _coconut_partial(_parses, tp))  #193 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(validateFromJSON)  #188 (line in Coconut source)


@_coconut_tco  #196 (line in Coconut source)
def _parses(tp: T.Any, value: Value) -> Property:  #196 (line in Coconut source)
    _coconut_case_match_to_0 = parseJSON(tp, value)  #197 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #198 (line in Coconut source)
    if TYPE_CHECKING:  #198 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #198 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #198 (line in Coconut source)
        _coconut_match_temp_18 = _coconut_match_fields(_coconut_case_match_to_0, Right, 'Right', 1)  # type: _coconut_matched_fields  #198 (line in Coconut source)
        if _coconut_match_temp_18 is not None:  #198 (line in Coconut source)
            _coconut_case_match_check_0 = True  #198 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #198 (line in Coconut source)
        return _coconut_tail_call_of(property)(True)  #198 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #199 (line in Coconut source)
        if TYPE_CHECKING:  #199 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #199 (line in Coconut source)
            _coconut_match_set_name_error = _coconut.unmatched  #199 (line in Coconut source)
            error = _coconut.unmatched  #199 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #199 (line in Coconut source)
            _coconut_match_temp_19 = _coconut_match_fields(_coconut_case_match_to_0, Left, 'Left', 1)  # type: _coconut_matched_fields  #199 (line in Coconut source)
            if _coconut_match_temp_19 is not None:  #199 (line in Coconut source)
                _coconut_match_set_name_error = _coconut_match_temp_19[0]  #199 (line in Coconut source)
                _coconut_case_match_check_0 = True  #199 (line in Coconut source)
        if _coconut_case_match_check_0:  #199 (line in Coconut source)
            error = _coconut_match_set_name_error  #199 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #199 (line in Coconut source)
            return _coconut_tail_call_of(counterexample)(error, False)  #199 (line in Coconut source)


    if _coconut_case_match_check_0 is False:  #197 (line in Coconut source)
        if TYPE_CHECKING:  #197 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #197 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Right, 1)[0] or Right) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Left, 1)[0] or Left):  #197 (line in Coconut source)
                _coconut.match_already_handled()  #197 (line in Coconut source)
            else:  #197 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_0)  #197 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #197 (line in Coconut source)

    raise _coconut_MatchError('match parseJSON(tp, value):', _coconut_case_match_to_0)  #197 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parses)  #196 (line in Coconut source)


__all__ = ["schemaGen", "genValue", "validateFromJSON", "dereference"]  #202 (line in Coconut source)
