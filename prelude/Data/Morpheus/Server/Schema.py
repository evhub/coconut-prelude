#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xebc6d674

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../../prelude-source/Data/Morpheus/Server/Schema.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Morpheus.Server.Schema: a schema from the types of an API's operations.
Every type that they lead to is a _Node, which has a definition, and maybe
those of some constructors, which are types of their own for GraphQL.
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



if TYPE_CHECKING:  #7 (line in Coconut source)
    import typing as T  #7 (line in Coconut source)
else:  #7 (line in Coconut source)
    try:  #7 (line in Coconut source)
        T = _coconut.typing  #7 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #7 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #7 (line in Coconut source)

from prelude.base.types import Just  #9 (line in Coconut source)
from prelude.base.types import Maybe  #9 (line in Coconut source)
from prelude.base.types import nothing  #9 (line in Coconut source)
from prelude.Data.Morpheus.Internal.AST import Argument  #10 (line in Coconut source)
from prelude.Data.Morpheus.Internal.AST import ArgumentsDefinition  #10 (line in Coconut source)
from prelude.Data.Morpheus.Internal.AST import DataEnum  #10 (line in Coconut source)
from prelude.Data.Morpheus.Internal.AST import DataInputObject  #10 (line in Coconut source)
from prelude.Data.Morpheus.Internal.AST import DataInputUnion  #10 (line in Coconut source)
from prelude.Data.Morpheus.Internal.AST import DataInterface  #10 (line in Coconut source)
from prelude.Data.Morpheus.Internal.AST import DataObject  #10 (line in Coconut source)
from prelude.Data.Morpheus.Internal.AST import DataScalar  #10 (line in Coconut source)
from prelude.Data.Morpheus.Internal.AST import DataUnion  #10 (line in Coconut source)
from prelude.Data.Morpheus.Internal.AST import DefaultInputValue  #10 (line in Coconut source)
from prelude.Data.Morpheus.Internal.AST import Directive  #10 (line in Coconut source)
from prelude.Data.Morpheus.Internal.AST import DirectiveDefinition  #10 (line in Coconut source)
from prelude.Data.Morpheus.Internal.AST import Directives  #10 (line in Coconut source)
from prelude.Data.Morpheus.Internal.AST import EnumValue  #10 (line in Coconut source)
from prelude.Data.Morpheus.Internal.AST import FieldArgs  #10 (line in Coconut source)
from prelude.Data.Morpheus.Internal.AST import FieldDefinition  #10 (line in Coconut source)
from prelude.Data.Morpheus.Internal.AST import FieldsDefinition  #10 (line in Coconut source)
from prelude.Data.Morpheus.Internal.AST import ScalarDefinition  #10 (line in Coconut source)
from prelude.Data.Morpheus.Internal.AST import Schema  #10 (line in Coconut source)
from prelude.Data.Morpheus.Internal.AST import TypeContent  #10 (line in Coconut source)
from prelude.Data.Morpheus.Internal.AST import TypeDefinition  #10 (line in Coconut source)
from prelude.Data.Morpheus.Internal.AST import TypeRef  #10 (line in Coconut source)
from prelude.Data.Morpheus.Internal.AST import UnionMember  #10 (line in Coconut source)
from prelude.Data.Morpheus.Internal.AST import defineSchemaWith  #10 (line in Coconut source)
from prelude.Data.Morpheus.Internal.AST import toArgumentsDefinition  #10 (line in Coconut source)
from prelude.Data.Morpheus.Internal.AST import toDirectivesDefinition  #10 (line in Coconut source)
from prelude.Data.Morpheus.Internal.AST import toFields  #10 (line in Coconut source)
from prelude.Data.Morpheus.Internal.AST import toUnionMembers  #10 (line in Coconut source)
from prelude.Data.Morpheus.Internal.AST import unitFieldName  #10 (line in Coconut source)
from prelude.Data.Morpheus.Internal.AST import unitTypeName  #10 (line in Coconut source)
import prelude.Data.Morpheus.Internal.AST as _AST  #42 (line in Coconut source)
from prelude.Data.Morpheus.Internal.Error import Position  #43 (line in Coconut source)
from prelude.Data.Morpheus.Internal.Error import quoted  #43 (line in Coconut source)
from prelude.Data.Morpheus.Internal.Result import GQLResult  #44 (line in Coconut source)
from prelude.Data.Morpheus.Internal.Result import Success  #44 (line in Coconut source)
from prelude.Data.Morpheus.Internal.Result import each  #44 (line in Coconut source)
from prelude.Data.Morpheus.Internal.Result import failed  #44 (line in Coconut source)
from prelude.Data.Morpheus.Server.Internal import ActionKind  #45 (line in Coconut source)
from prelude.Data.Morpheus.Server.Internal import ArgKind  #45 (line in Coconut source)
from prelude.Data.Morpheus.Server.Internal import Constructor  #45 (line in Coconut source)
from prelude.Data.Morpheus.Server.Internal import FieldOf  #45 (line in Coconut source)
from prelude.Data.Morpheus.Server.Internal import FunctionKind  #45 (line in Coconut source)
from prelude.Data.Morpheus.Server.Internal import GuardKind  #45 (line in Coconut source)
from prelude.Data.Morpheus.Server.Internal import ListKind  #45 (line in Coconut source)
from prelude.Data.Morpheus.Server.Internal import MapKind  #45 (line in Coconut source)
from prelude.Data.Morpheus.Server.Internal import MaybeKind  #45 (line in Coconut source)
from prelude.Data.Morpheus.Server.Internal import ScalarKind  #45 (line in Coconut source)
from prelude.Data.Morpheus.Server.Internal import TypeKind  #45 (line in Coconut source)
from prelude.Data.Morpheus.Server.Internal import UndefinedKind  #45 (line in Coconut source)
from prelude.Data.Morpheus.Server.Internal import ValueKind  #45 (line in Coconut source)
from prelude.Data.Morpheus.Server.Internal import canonical  #45 (line in Coconut source)
from prelude.Data.Morpheus.Server.Internal import encodeValue  #45 (line in Coconut source)
from prelude.Data.Morpheus.Server.Internal import enumDescription  #45 (line in Coconut source)
from prelude.Data.Morpheus.Server.Internal import enumName  #45 (line in Coconut source)
from prelude.Data.Morpheus.Server.Internal import enumUsages  #45 (line in Coconut source)
from prelude.Data.Morpheus.Server.Internal import fieldDefault  #45 (line in Coconut source)
from prelude.Data.Morpheus.Server.Internal import fieldDescription  #45 (line in Coconut source)
from prelude.Data.Morpheus.Server.Internal import fieldName  #45 (line in Coconut source)
from prelude.Data.Morpheus.Server.Internal import fieldUsages  #45 (line in Coconut source)
from prelude.Data.Morpheus.Server.Internal import isUnionRef  #45 (line in Coconut source)
from prelude.Data.Morpheus.Server.Internal import kindOf  #45 (line in Coconut source)
from prelude.Data.Morpheus.Server.Internal import typeDescription  #45 (line in Coconut source)
from prelude.Data.Morpheus.Server.Internal import typeName  #45 (line in Coconut source)
from prelude.Data.Morpheus.Server.Internal import typeRef  #45 (line in Coconut source)
from prelude.Data.Morpheus.Server.Internal import usagesOf  #45 (line in Coconut source)
from prelude.Data.Morpheus.Server.Types import ID  #75 (line in Coconut source)
from prelude.Data.Morpheus.Server.Types import Deprecated  #75 (line in Coconut source)
from prelude.Data.Morpheus.Server.Types import GQLDirective  #75 (line in Coconut source)


#: what every schema has, so that the types of an API don't add it again
_standard: _coconut.typing.Sequence[T.Any] = (int, float, str, bool, ID, Deprecated)  #79 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #79 (line in Coconut source)


# Directives:


@_coconut_tco  #85 (line in Coconut source)
def _serialized(x: GQLDirective) -> GQLResult[Directive]:  #85 (line in Coconut source)
    """
    serializeDirective :: GDirectiveUsage gql args -> GQLResult (FieldName, Directive CONST)
    """  #88 (line in Coconut source)
    return _coconut_tail_call_of(encodeValue(type(x), x).__fmap__)(lambda v: Directive(  #89 (line in Coconut source)
        _nowhere,  #90 (line in Coconut source)
        typeName(type(x), True),  #91 (line in Coconut source)
        frozendict({  #92 (line in Coconut source)
            name: Argument(_nowhere, name, value)  #93 (line in Coconut source)
            for name, value in (v.fields if (isinstance)(v, _AST.Object) else {}).items()})))  #94 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_serialized)  #85 (line in Coconut source)


_nowhere: Position = Position(0, 0)  #99 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #99 (line in Coconut source)


@_coconut_tco  #102 (line in Coconut source)
def _directives(xs: _coconut.typing.Sequence[GQLDirective]) -> GQLResult[Directives]:  #102 (line in Coconut source)
    """
    serializeDirectives :: [GDirectiveUsage gql args] -> GQLResult (Directives CONST)
    """  #105 (line in Coconut source)
    return _coconut_tail_call_of(each(_serialized, [x for x in xs if not x.__excludeFromSchema__]).__fmap__)(  #106 (line in Coconut source)
        lambda found: frozendict({x.directiveName: x for x in found}))  #107 (line in Coconut source)


# Fields:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_directives)  #102 (line in Coconut source)


@_coconut_tco  #114 (line in Coconut source)
def _arguments(tp: T.Any) -> GQLResult[ArgumentsDefinition]:  #114 (line in Coconut source)
    """
    deriveFieldArguments :: ctx -> f a -> GQLResult (ArgumentsDefinition CONST)
    -- all of a field's arguments, if it's a function
    """  #118 (line in Coconut source)
    return _coconut_tail_call_of(each(ident, _argument_lists(tp)).__bind__)(  #119 (line in Coconut source)
        lambda found: toArgumentsDefinition((x for args in found for x in args.values())))  #120 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_arguments)  #114 (line in Coconut source)


def _argument_lists(tp: T.Any) -> _coconut.typing.Sequence[GQLResult[FieldsDefinition]]:  #124 (line in Coconut source)
    _coconut_case_match_to_0 = kindOf(tp)  #125 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #126 (line in Coconut source)
    if TYPE_CHECKING:  #126 (line in Coconut source)
        _coconut_match_set_name_params = _coconut.unmatched  #126 (line in Coconut source)
        _coconut_match_set_name_result = _coconut.unmatched  #126 (line in Coconut source)
        params = _coconut.unmatched  #126 (line in Coconut source)
        result = _coconut.unmatched  #126 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, FunctionKind if TYPE_CHECKING or _coconut_type(FunctionKind) is _coconut_type else _coconut_checkable(FunctionKind)):  #126 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, FunctionKind, 'FunctionKind', 2)  # type: _coconut_matched_fields  #126 (line in Coconut source)
        if _coconut_match_temp_0 is not None:  #126 (line in Coconut source)
            _coconut_match_set_name_params = _coconut_match_temp_0[0]  #126 (line in Coconut source)
            _coconut_match_set_name_result = _coconut_match_temp_0[1]  #126 (line in Coconut source)
            _coconut_case_match_check_0 = True  #126 (line in Coconut source)
    if _coconut_case_match_check_0:  #126 (line in Coconut source)
        params = _coconut_match_set_name_params  #126 (line in Coconut source)
        result = _coconut_match_set_name_result  #126 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #126 (line in Coconut source)
        return [*map(_fields_as_arguments, params), *_argument_lists(result)]  #127 (line in Coconut source)
    return []  #128 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_argument_lists)  #124 (line in Coconut source)


@_coconut_tco  #131 (line in Coconut source)
def _fields_as_arguments(tp: T.Any) -> GQLResult[FieldsDefinition]:  #131 (line in Coconut source)
    """
    typeToArguments :: TypeDefinition IN CONST -> m (ArgumentsDefinition CONST)
    """  #134 (line in Coconut source)
    _coconut_case_match_to_1 = kindOf(tp)  #135 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #136 (line in Coconut source)
    if TYPE_CHECKING:  #136 (line in Coconut source)
        _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #136 (line in Coconut source)
        _coconut_match_set_name_name = _coconut.unmatched  #136 (line in Coconut source)
        _coconut_match_set_name_elem = _coconut.unmatched  #136 (line in Coconut source)
        name = _coconut.unmatched  #136 (line in Coconut source)
        elem = _coconut.unmatched  #136 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_1, ArgKind if TYPE_CHECKING or _coconut_type(ArgKind) is _coconut_type else _coconut_checkable(ArgKind)):  #136 (line in Coconut source)
        _coconut_match_temp_1 = _coconut_match_fields(_coconut_case_match_to_1, ArgKind, 'ArgKind', 2)  # type: _coconut_matched_fields  #136 (line in Coconut source)
        if _coconut_match_temp_1 is not None:  #136 (line in Coconut source)
            _coconut_match_set_name_name = _coconut_match_temp_1[0]  #136 (line in Coconut source)
            _coconut_match_set_name_elem = _coconut_match_temp_1[1]  #136 (line in Coconut source)
            _coconut_case_match_check_1 = True  #136 (line in Coconut source)
    if _coconut_case_match_check_1:  #136 (line in Coconut source)
        name = _coconut_match_set_name_name  #136 (line in Coconut source)
        elem = _coconut_match_set_name_elem  #136 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #136 (line in Coconut source)
        return _coconut_tail_call_of(Success)(frozendict({name: FieldDefinition(name, typeRef(elem, True))}))  #137 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #138 (line in Coconut source)
        if TYPE_CHECKING:  #138 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #138 (line in Coconut source)
            _coconut_match_set_name_con = _coconut.unmatched  #138 (line in Coconut source)
            con = _coconut.unmatched  #138 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, TypeKind if TYPE_CHECKING or _coconut_type(TypeKind) is _coconut_type else _coconut_checkable(TypeKind)):  #138 (line in Coconut source)
            _coconut_match_temp_2 = _coconut_match_fields(_coconut_case_match_to_1, TypeKind, 'TypeKind', 1)  # type: _coconut_matched_fields  #138 (line in Coconut source)
            if _coconut_match_temp_2 is not None:  #138 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_temp_2[0]  #138 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_3, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_3, _coconut.list) or _coconut.isinstance(_coconut_match_temp_3, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_3, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_3) == 1):  #138 (line in Coconut source)
                    _coconut_match_set_name_con = _coconut_match_temp_3[0]  #138 (line in Coconut source)
                    _coconut_case_match_check_1 = True  #138 (line in Coconut source)
        if _coconut_case_match_check_1:  #138 (line in Coconut source)
            con = _coconut_match_set_name_con  #138 (line in Coconut source)
        if _coconut_case_match_check_1 and not (con.fields):  #138 (line in Coconut source)
            _coconut_case_match_check_1 = False  #138 (line in Coconut source)

        if _coconut_case_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_3, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_3, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_3, _coconut.str_like_types)):  #138 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case TypeKind([con])\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #138 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #138 (line in Coconut source)
            if TYPE_CHECKING:  #138 (line in Coconut source)
                assert con.fields  #138 (line in Coconut source)
            return _coconut_tail_call_of(_fields)(tp, True, con)  #138 (line in Coconut source)
    return _coconut_tail_call_of(failed)(  #139 (line in Coconut source)
        f"{quoted(typeName(tp, True))} should have only one nonempty constructor")  #140 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_fields_as_arguments)  #131 (line in Coconut source)


@_coconut_tco  #144 (line in Coconut source)
def _fields(tp: T.Any, isInput: bool, con: Constructor) -> GQLResult[FieldsDefinition]:  #144 (line in Coconut source)
    return _coconut_tail_call_of(each(_coconut_partial(_field, tp, isInput), con.fields).__bind__)(toFields)  #145 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_fields)  #144 (line in Coconut source)


@_coconut_tco  #148 (line in Coconut source)
def _field(tp: T.Any, isInput: bool, field: FieldOf) -> GQLResult[FieldDefinition]:  #148 (line in Coconut source)
    """
    visitField :: GQLType a => CatType kind a -> FieldDefinition kind CONST -> GQLResult (FieldDefinition kind CONST)
    """  #151 (line in Coconut source)
    _coconut_where__parts_0: _coconut.typing.Sequence[T.Any] = [  #159 (line in Coconut source)
        fieldDefault(tp, field).__fmap__(((lambda _coconut_obj: _coconut_obj.__fmap__(DefaultInputValue))  #160 (line in Coconut source)
        if TYPE_CHECKING else  #161 (line in Coconut source)
        _coconut.operator.methodcaller("__fmap__", DefaultInputValue)))  #160 (line in Coconut source)
        if isInput  #161 (line in Coconut source)
        else _arguments(field.type_).__fmap__(  #162 (line in Coconut source)
            lambda args: Just(FieldArgs(args)) if args else nothing),  #163 (line in Coconut source)
        _directives(fieldUsages(tp, field))]  #165 (line in Coconut source)


    # Types:


    if TYPE_CHECKING:  #152 (line in Coconut source)
        _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([(FieldDefinition(  #152 (line in Coconut source)
            fieldName(tp, field),  #153 (line in Coconut source)
            typeRef(field.type_, isInput),  #154 (line in Coconut source)
            content,  #155 (line in Coconut source)
            fieldDescription(tp, field),  #156 (line in Coconut source)
            used)) for  #157 (line in Coconut source)
            [content, used] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #152 (line in Coconut source)
    else:  #152 (line in Coconut source)
        @_coconut_tco  #152 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #152 (line in Coconut source)
        def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #152 (line in Coconut source)
            if TYPE_CHECKING:  #152 (line in Coconut source)
                _coconut_match_set_name_content = _coconut.unmatched  #152 (line in Coconut source)
                _coconut_match_set_name_used = _coconut.unmatched  #152 (line in Coconut source)
                content = _coconut.unmatched  #152 (line in Coconut source)
                used = _coconut.unmatched  #152 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #152 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #152 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #152 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((content, used))', _coconut_match_args, _coconut_match_kwargs)  #152 (line in Coconut source)
            _coconut_match_temp_4 = _coconut_match_args[0]  #152 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_4, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_4, _coconut.list) or _coconut.isinstance(_coconut_match_temp_4, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_4, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_4) == 2)):  #152 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((content, used))', _coconut_match_args, _coconut_match_kwargs)  #152 (line in Coconut source)
            _coconut_match_set_name_content = _coconut_match_temp_4[0]  #152 (line in Coconut source)
            _coconut_match_set_name_used = _coconut_match_temp_4[1]  #152 (line in Coconut source)
            if _coconut_match_kwargs:  #152 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((content, used))', _coconut_match_args, _coconut_match_kwargs)  #152 (line in Coconut source)
            content = _coconut_match_set_name_content  #152 (line in Coconut source)
            used = _coconut_match_set_name_used  #152 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_4, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_4, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_4, _coconut.str_like_types)):  #152 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((content, used))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #152 (line in Coconut source)
            return _coconut_tail_call_of(FieldDefinition)(  #152 (line in Coconut source)
                fieldName(tp, field),  #153 (line in Coconut source)
                typeRef(field.type_, isInput),  #154 (line in Coconut source)
                content,  #155 (line in Coconut source)
                fieldDescription(tp, field),  #156 (line in Coconut source)
                used)  #157 (line in Coconut source)

    return _coconut_tail_call_of(each(ident, _coconut_where__parts_0).__fmap__)((((lambda _coconut_lambda_arg_0: ([(FieldDefinition(  #152 (line in Coconut source)
        fieldName(tp, field),  #153 (line in Coconut source)
        typeRef(field.type_, isInput),  #154 (line in Coconut source)
        content,  #155 (line in Coconut source)
        fieldDescription(tp, field),  #156 (line in Coconut source)
        used)) for  #157 (line in Coconut source)
        [content, used] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0)))  #152 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_field)  #148 (line in Coconut source)


class _Node(_coconut.NamedTuple("_Node", [("key", 'T.Any'), ("isInput", 'bool'), ("definition", 'TypeDefinition'), ("variants", '_coconut.typing.Sequence[TypeDefinition]'), ("interfaceOf", '_coconut.typing.Sequence[str]')])):  #172 (line in Coconut source)
    """
    A type, by its origin and arguments, with the types that its constructors
    are, and the names of the types that implement it.
    """  #182 (line in Coconut source)


    #: the definition of (), which constructors without fields have too
    __slots__ = ()  #172 (line in Coconut source)
    _coconut_is_data = True  #172 (line in Coconut source)
    __match_args__ = ('key', 'isInput', 'definition', 'variants', 'interfaceOf')  #172 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #172 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #172 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #172 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #172 (line in Coconut source)
    def __eq__(self, other):  #172 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #172 (line in Coconut source)
    def __hash__(self):  #172 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #172 (line in Coconut source)
    if not TYPE_CHECKING:  #172 (line in Coconut source)
        key: T.Any  #172 (line in Coconut source)
        isInput: bool  #172 (line in Coconut source)
        definition: TypeDefinition  #172 (line in Coconut source)
        variants: _coconut.typing.Sequence[TypeDefinition]  #172 (line in Coconut source)
        interfaceOf: _coconut.typing.Sequence[str]  #172 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #172 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #172 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #172 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #172 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #172 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (key, isInput, definition, variants, interfaceOf,) = _coconut.data_field_getters(5)  #172 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #172 (line in Coconut source)
    def __new__(cls,  #172 (line in Coconut source)
        key: T.Any,  #173 (line in Coconut source)
        isInput: bool,  #174 (line in Coconut source)
        definition: TypeDefinition,  #175 (line in Coconut source)
        variants: _coconut.typing.Sequence[TypeDefinition]=(),  #176 (line in Coconut source)
        interfaceOf: _coconut.typing.Sequence[str]=()):  #177 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (key, isInput, definition, variants, interfaceOf))  #172 (line in Coconut source)
    if not TYPE_CHECKING:  #172 (line in Coconut source)
        _coconut_data_defaults = {3: __new__.__defaults__[0], 4: __new__.__defaults__[1]}  #172 (line in Coconut source)
        _field_defaults = {"variants": __new__.__defaults__[0], "interfaceOf": __new__.__defaults__[1]}  #172 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('key', 'isInput', 'definition', 'variants', 'interfaceOf'))  #172 (line in Coconut source)

_unit: TypeDefinition = TypeDefinition(unitTypeName, DataEnum([EnumValue(unitTypeName),]))  #186 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #186 (line in Coconut source)


@_coconut_tco  #189 (line in Coconut source)
def _variant(tp: T.Any, isInput: bool, con: Constructor) -> GQLResult[_coconut.typing.Sequence[TypeDefinition]]:  #189 (line in Coconut source)
    """
    toTypeVariants :: CatType kind a -> GRepCons (ArgumentsDefinition CONST) -> [NodeTypeVariant]
    """  #192 (line in Coconut source)
    if con.fields:  #197 (line in Coconut source)
        return _coconut_tail_call_of(_fields(tp, isInput, con).__fmap__)(  #194 (line in Coconut source)
                lambda fields: [_object(con.name(), isInput, fields),])  #195 (line in Coconut source)
    return _coconut_tail_call_of(Success)([  #198 (line in Coconut source)
            _object(con.name(), isInput, frozendict({  #199 (line in Coconut source)
                unitFieldName: FieldDefinition(unitFieldName, TypeRef(unitTypeName))})),  #200 (line in Coconut source)
            _unit])  #202 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_variant)  #189 (line in Coconut source)


@_coconut_tco  #207 (line in Coconut source)
def _object(name: str, isInput: bool, fields: FieldsDefinition) -> TypeDefinition:  #207 (line in Coconut source)
    return _coconut_tail_call_of(TypeDefinition)(name, DataInputObject(fields) if isInput else DataObject([], fields))  #208 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_object)  #207 (line in Coconut source)


if TYPE_CHECKING:  #211 (line in Coconut source)
    @_coconut_tco  #211 (line in Coconut source)
    def _content(tp: T.Any, isInput: bool, cons: _coconut.typing.Sequence[Constructor]) -> GQLResult[(_coconut.typing.Tuple[TypeContent, _coconut.typing.Sequence[TypeDefinition]])]:  #211 (line in Coconut source)
        """
    toTypeContent ::
      GQLType a => CatType kind a -> GRepType (ArgumentsDefinition CONST)
      -> GQLResult (TypeContent TRUE kind CONST, [GQLTypeNodeExtension])
    """  #211 (line in Coconut source)

        _coconut_case_tp_0 = tp  #222 (line in Coconut source)
        if all((not con.fields for con in cons)):  #222 (line in Coconut source)
            return each(lambda con: _directives(enumUsages(_coconut_case_tp_0, con)).__fmap__(_coconut_partial(  #223 (line in Coconut source)
                EnumValue, enumName(_coconut_case_tp_0, con), enumDescription(_coconut_case_tp_0, con)))  #224 (line in Coconut source)
                , cons).__fmap__(lambda values: (DataEnum(values), []))  #225 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((cons,)))  #226 (line in Coconut source)
        if _coconut.isinstance(cons, _coconut.abc.Sequence) and not _coconut.isinstance(cons, (_coconut.str, _coconut.bytes)) and _coconut.len(cons) == 1:  #226 (line in Coconut source)
            _coconut_case_con_0 = _coconut_sentinel  #226 (line in Coconut source)
            return _fields(tp, isInput, _coconut_case_con_0).__fmap__(lambda fields: (  #226 (line in Coconut source)
                DataInputObject(fields) if isInput else DataObject([], fields), []))  #227 (line in Coconut source)
        _coconut_where_refs_0 = [con for con in cons if isUnionRef(tp, isInput, con)]  #237 (line in Coconut source)
        _coconut_where_nullary_0 = [con for con in cons if isInput and not con.fields]  #238 (line in Coconut source)
        _coconut_where_others_0 = [con for con in cons if con not in _coconut_where_refs_0 and con not in _coconut_where_nullary_0]  #239 (line in Coconut source)
        _coconut_where__parts_1: _coconut.typing.Sequence[T.Any] = [  #240 (line in Coconut source)
            toUnionMembers([  #241 (line in Coconut source)
                *(UnionMember(typeName(con.fields[0].type_, isInput)) for con in _coconut_where_refs_0),  #242 (line in Coconut source)
                *(UnionMember(con.name()) for con in _coconut_where_others_0),  #243 (line in Coconut source)
                *(UnionMember(con.name(), True) for con in _coconut_where_nullary_0)]),  #244 (line in Coconut source)
            each(_coconut_partial(_variant, tp, isInput), _coconut_where_others_0)]  #246 (line in Coconut source)


        if TYPE_CHECKING:  #229 (line in Coconut source)
            _coconut_lambda_1 = (  #234 (line in Coconut source)
                lambda _coconut_lambda_arg_0: ([((  #233 (line in Coconut source)
                DataInputUnion(members) if isInput else DataUnion(members),  #234 (line in Coconut source)
                list(flatten(variants)) + ([_unit,] if _coconut_where_nullary_0 else []))) for  #235 (line in Coconut source)
                [members, variants] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #233 (line in Coconut source)
        else:  #229 (line in Coconut source)
            @_coconut_match_params('1 _coconut_match_arg_0')  #229 (line in Coconut source)
            def _coconut_lambda_1(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #229 (line in Coconut source)
                if TYPE_CHECKING:  #229 (line in Coconut source)
                    _coconut_match_set_name_members = _coconut.unmatched  #229 (line in Coconut source)
                    _coconut_match_set_name_variants = _coconut.unmatched  #229 (line in Coconut source)
                    members = _coconut.unmatched  #229 (line in Coconut source)
                    variants = _coconut.unmatched  #229 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #234 (line in Coconut source)

                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #229 (line in Coconut source)
                if not (_coconut_match_args_len == 1):  #229 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((members, variants))', _coconut_match_args, _coconut_match_kwargs)  #229 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[0]  #229 (line in Coconut source)
                if not (((_coconut.isinstance(_coconut_match_temp_5, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_5, _coconut.list) or _coconut.isinstance(_coconut_match_temp_5, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_5, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_5) == 2)):  #229 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((members, variants))', _coconut_match_args, _coconut_match_kwargs)  #229 (line in Coconut source)
                _coconut_match_set_name_members = _coconut_match_temp_5[0]  #229 (line in Coconut source)
                _coconut_match_set_name_variants = _coconut_match_temp_5[1]  #229 (line in Coconut source)
                if _coconut_match_kwargs:  #229 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((members, variants))', _coconut_match_args, _coconut_match_kwargs)  #229 (line in Coconut source)
                members = _coconut_match_set_name_members  #229 (line in Coconut source)
                variants = _coconut_match_set_name_variants  #229 (line in Coconut source)
                if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_5, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_5, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_5, _coconut.str_like_types)):  #229 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((members, variants))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #229 (line in Coconut source)
                return (DataInputUnion(members) if isInput else DataUnion(members),  #234 (line in Coconut source)
                    list(flatten(variants)) + ([_unit,] if _coconut_where_nullary_0 else []))  #235 (line in Coconut source)

        return each(ident, _coconut_where__parts_1).__fmap__((((lambda _coconut_lambda_arg_0: ([((  #233 (line in Coconut source)
            DataInputUnion(members) if isInput else DataUnion(members),  #234 (line in Coconut source)
            list(flatten(variants)) + ([_unit,] if _coconut_where_nullary_0 else []))) for  #235 (line in Coconut source)
            [members, variants] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_1)))  #233 (line in Coconut source)

else:  #211 (line in Coconut source)
    @_coconut_tco  #211 (line in Coconut source)
    @_coconut_match_params('0 tp, isInput, cons', {"tp": 'T.Any', "isInput": 'bool', "cons": '_coconut.typing.Sequence[Constructor]', "return": 'GQLResult[(_coconut.typing.Tuple[TypeContent, _coconut.typing.Sequence[TypeDefinition]])]'})  #211 (line in Coconut source)
    def _content(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #211 (line in Coconut source)
        """
    toTypeContent ::
      GQLType a => CatType kind a -> GRepType (ArgumentsDefinition CONST)
      -> GQLResult (TypeContent TRUE kind CONST, [GQLTypeNodeExtension])
    """  #211 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #211 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #211 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #211 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #211 (line in Coconut source)
        if not _coconut_match_check_0:  #222 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #222 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("tp" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("cons" in _coconut_match_kwargs)):  #222 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_args[0]  #222 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("cons")  #222 (line in Coconut source)
                _coconut_match_set_name_cons = _coconut_match_temp_6  #222 (line in Coconut source)
                if not _coconut_match_kwargs:  #222 (line in Coconut source)
                    _coconut_match_check_0 = True  #222 (line in Coconut source)
            if _coconut_match_check_0:  #222 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #222 (line in Coconut source)
                cons = _coconut_match_set_name_cons  #222 (line in Coconut source)
                if all((not con.fields for con in cons)):  #222 (line in Coconut source)

                    return _coconut_tail_call_of(each(lambda con: _directives(enumUsages(tp, con)).__fmap__(  #223 (line in Coconut source)
                        _coconut_partial(EnumValue, enumName(tp, con), enumDescription(tp, con)))  #224 (line in Coconut source)
                        , cons).__fmap__)(lambda values: (DataEnum(values), []))  #225 (line in Coconut source)
                else:  #222 (line in Coconut source)
                    _coconut_match_check_0 = False  #222 (line in Coconut source)

        if not _coconut_match_check_0:  #226 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #226 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("tp" not in _coconut_match_kwargs) and ("isInput" not in _coconut_match_kwargs):  #226 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_args[0]  #226 (line in Coconut source)
                _coconut_match_set_name_isInput = _coconut_match_args[1]  #226 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[2]  #226 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_7, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_7, _coconut.list) or _coconut.isinstance(_coconut_match_temp_7, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_7, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_7) == 1):  #226 (line in Coconut source)
                    _coconut_match_set_name_con = _coconut_match_temp_7[0]  #226 (line in Coconut source)
                    if not _coconut_match_kwargs:  #226 (line in Coconut source)
                        _coconut_match_check_0 = True  #226 (line in Coconut source)
            if _coconut_match_check_0:  #226 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #226 (line in Coconut source)
                isInput = _coconut_match_set_name_isInput  #226 (line in Coconut source)
                con = _coconut_match_set_name_con  #226 (line in Coconut source)
                if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_7, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_7, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_7, _coconut.str_like_types)):  #226 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(tp, isInput, [con])\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #226 (line in Coconut source)

                return _coconut_tail_call_of(_fields(tp, isInput, con).__fmap__)(lambda fields: (  #226 (line in Coconut source)
                    DataInputObject(fields) if isInput else DataObject([], fields), []))  #227 (line in Coconut source)

        if not _coconut_match_check_0:  #229 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #229 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("tp" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("isInput" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("cons" in _coconut_match_kwargs)):  #229 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tp")  #229 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("isInput")  #229 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("cons")  #229 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_8  #229 (line in Coconut source)
                _coconut_match_set_name_isInput = _coconut_match_temp_9  #229 (line in Coconut source)
                _coconut_match_set_name_cons = _coconut_match_temp_10  #229 (line in Coconut source)
                if not _coconut_match_kwargs:  #229 (line in Coconut source)
                    _coconut_match_check_0 = True  #229 (line in Coconut source)
            if _coconut_match_check_0:  #229 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #229 (line in Coconut source)
                isInput = _coconut_match_set_name_isInput  #229 (line in Coconut source)
                cons = _coconut_match_set_name_cons  #229 (line in Coconut source)

                _coconut_where_refs_0 = [con for con in cons if isUnionRef(tp, isInput, con)]  #237 (line in Coconut source)
                _coconut_where_nullary_0 = [con for con in cons if isInput and not con.fields]  #238 (line in Coconut source)
                _coconut_where_others_0 = [con for con in cons if con not in _coconut_where_refs_0 and con not in _coconut_where_nullary_0]  #239 (line in Coconut source)
                _coconut_where__parts_1: _coconut.typing.Sequence[T.Any] = [  #240 (line in Coconut source)
                    toUnionMembers([  #241 (line in Coconut source)
                        *(UnionMember(typeName(con.fields[0].type_, isInput)) for con in _coconut_where_refs_0),  #242 (line in Coconut source)
                        *(UnionMember(con.name()) for con in _coconut_where_others_0),  #243 (line in Coconut source)
                        *(UnionMember(con.name(), True) for con in _coconut_where_nullary_0)]),  #244 (line in Coconut source)
                    each(_coconut_partial(_variant, tp, isInput), _coconut_where_others_0)]  #246 (line in Coconut source)


                if TYPE_CHECKING:  #229 (line in Coconut source)
                    _coconut_lambda_1 = (  #234 (line in Coconut source)
                        lambda _coconut_lambda_arg_0: ([((  #233 (line in Coconut source)
                        DataInputUnion(members) if isInput else DataUnion(members),  #234 (line in Coconut source)
                        list(flatten(variants)) + ([_unit,] if _coconut_where_nullary_0 else []))) for  #235 (line in Coconut source)
                        [members, variants] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #233 (line in Coconut source)
                else:  #229 (line in Coconut source)
                    @_coconut_match_params('1 _coconut_match_arg_0')  #229 (line in Coconut source)
                    def _coconut_lambda_1(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #229 (line in Coconut source)
                        if TYPE_CHECKING:  #229 (line in Coconut source)
                            _coconut_match_set_name_members = _coconut.unmatched  #229 (line in Coconut source)
                            _coconut_match_set_name_variants = _coconut.unmatched  #229 (line in Coconut source)
                            members = _coconut.unmatched  #229 (line in Coconut source)
                            variants = _coconut.unmatched  #229 (line in Coconut source)
                        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #234 (line in Coconut source)

                        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #229 (line in Coconut source)
                        if not (_coconut_match_args_len == 1):  #229 (line in Coconut source)
                            raise _coconut_FunctionMatchError('def ((members, variants))', _coconut_match_args, _coconut_match_kwargs)  #229 (line in Coconut source)
                        _coconut_match_temp_5 = _coconut_match_args[0]  #229 (line in Coconut source)
                        if not (((_coconut.isinstance(_coconut_match_temp_5, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_5, _coconut.list) or _coconut.isinstance(_coconut_match_temp_5, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_5, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_5) == 2)):  #229 (line in Coconut source)
                            raise _coconut_FunctionMatchError('def ((members, variants))', _coconut_match_args, _coconut_match_kwargs)  #229 (line in Coconut source)
                        _coconut_match_set_name_members = _coconut_match_temp_5[0]  #229 (line in Coconut source)
                        _coconut_match_set_name_variants = _coconut_match_temp_5[1]  #229 (line in Coconut source)
                        if _coconut_match_kwargs:  #229 (line in Coconut source)
                            raise _coconut_FunctionMatchError('def ((members, variants))', _coconut_match_args, _coconut_match_kwargs)  #229 (line in Coconut source)
                        members = _coconut_match_set_name_members  #229 (line in Coconut source)
                        variants = _coconut_match_set_name_variants  #229 (line in Coconut source)
                        if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_5, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_5, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_5, _coconut.str_like_types)):  #229 (line in Coconut source)
                            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((members, variants))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #229 (line in Coconut source)
                        return (DataInputUnion(members) if isInput else DataUnion(members),  #234 (line in Coconut source)
                            list(flatten(variants)) + ([_unit,] if _coconut_where_nullary_0 else []))  #235 (line in Coconut source)

                return _coconut_tail_call_of(each(ident, _coconut_where__parts_1).__fmap__)((((lambda _coconut_lambda_arg_0: ([((  #233 (line in Coconut source)
                    DataInputUnion(members) if isInput else DataUnion(members),  #234 (line in Coconut source)
                    list(flatten(variants)) + ([_unit,] if _coconut_where_nullary_0 else []))) for  #235 (line in Coconut source)
                    [members, variants] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_1)))  #233 (line in Coconut source)


        if _coconut_match_check_0 is False:  #211 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _content', _coconut_match_args, _coconut_match_kwargs)  #211 (line in Coconut source)




@_coconut_tco  #250 (line in Coconut source)
def _defined(  #250 (line in Coconut source)
    tp: T.Any,  #251 (line in Coconut source)
    isInput: bool,  #252 (line in Coconut source)
    content: TypeContent  #253 (line in Coconut source)
    ) -> GQLResult[TypeDefinition]:  #254 (line in Coconut source)
    """
    toTypeDefinition :: GQLType a => CatType c a -> TypeContent TRUE cat CONST -> GQLResult (TypeDefinition cat CONST)
    """  #257 (line in Coconut source)
    return _coconut_tail_call_of(_directives(usagesOf(tp).typeDirectives).__fmap__)(_coconut_partial(  #258 (line in Coconut source)
        TypeDefinition, typeName(tp, isInput), content, typeDescription(tp)))  #259 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_defined)  #250 (line in Coconut source)


@_coconut_tco  #263 (line in Coconut source)
def _node(tp: T.Any, isInput: bool) -> GQLResult[_coconut.typing.Sequence[_Node]]:  #263 (line in Coconut source)
    """
    __deriveType :: GQLType a => CatType c a -> GQLResult (GQLTypeNode c)
    """  #266 (line in Coconut source)
    _coconut_case_match_to_2 = kindOf(tp)  #267 (line in Coconut source)
    _coconut_case_match_check_2 = False  # type: _coconut.bool  #268 (line in Coconut source)
    if TYPE_CHECKING:  #268 (line in Coconut source)
        _coconut_case_match_to_2_orig = _coconut_case_match_to_2  #268 (line in Coconut source)
    _coconut_case_match_check_2 = True  #268 (line in Coconut source)
    if _coconut_case_match_check_2 and not (tp in _standard):  #268 (line in Coconut source)
        _coconut_case_match_check_2 = False  #268 (line in Coconut source)

    if _coconut_case_match_check_2 is True:  #268 (line in Coconut source)
        if TYPE_CHECKING:  #268 (line in Coconut source)
            assert tp in _standard  #268 (line in Coconut source)
        return _coconut_tail_call_of(Success)([])  #268 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #269 (line in Coconut source)
        if TYPE_CHECKING:  #269 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #269 (line in Coconut source)
            _coconut_match_set_name_decode = _coconut.unmatched  #269 (line in Coconut source)
            decode = _coconut.unmatched  #269 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, ScalarKind if TYPE_CHECKING or _coconut_type(ScalarKind) is _coconut_type else _coconut_checkable(ScalarKind)):  #269 (line in Coconut source)
            _coconut_match_temp_11 = _coconut_match_fields(_coconut_case_match_to_2, ScalarKind, 'ScalarKind', 3)  # type: _coconut_matched_fields  #269 (line in Coconut source)
            if _coconut_match_temp_11 is not None:  #269 (line in Coconut source)
                _coconut_match_set_name_decode = _coconut_match_temp_11[2]  #269 (line in Coconut source)
                _coconut_case_match_check_2 = True  #269 (line in Coconut source)
        if _coconut_case_match_check_2:  #269 (line in Coconut source)
            decode = _coconut_match_set_name_decode  #269 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #269 (line in Coconut source)
            return _coconut_tail_call_of(_defined(tp, isInput, DataScalar(ScalarDefinition(  #269 (line in Coconut source)
                _coconut_base_compose(((lambda _coconut_obj: _coconut_obj.value) if TYPE_CHECKING else _coconut.operator.attrgetter("value")), (decode, 0, False))  #270 (line in Coconut source)
                ))).__fmap__)(lambda found: [_Node(canonical(tp), isInput, found),])  #271 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #272 (line in Coconut source)
        if TYPE_CHECKING:  #272 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #272 (line in Coconut source)
            _coconut_match_set_name_cons = _coconut.unmatched  #272 (line in Coconut source)
            cons = _coconut.unmatched  #272 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, TypeKind if TYPE_CHECKING or _coconut_type(TypeKind) is _coconut_type else _coconut_checkable(TypeKind)):  #272 (line in Coconut source)
            _coconut_match_temp_12 = _coconut_match_fields(_coconut_case_match_to_2, TypeKind, 'TypeKind', 1)  # type: _coconut_matched_fields  #272 (line in Coconut source)
            if _coconut_match_temp_12 is not None:  #272 (line in Coconut source)
                _coconut_match_set_name_cons = _coconut_match_temp_12[0]  #272 (line in Coconut source)
                _coconut_case_match_check_2 = True  #272 (line in Coconut source)
        if _coconut_case_match_check_2:  #272 (line in Coconut source)
            cons = _coconut_match_set_name_cons  #272 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #272 (line in Coconut source)
            if TYPE_CHECKING:  #272 (line in Coconut source)
                _coconut_lambda_2 = (lambda _coconut_lambda_arg_0: ([(_defined(tp, isInput, content).__fmap__(  #273 (line in Coconut source)
                        lambda found: [_Node(canonical(tp), isInput, found, variants),])) for  #274 (line in Coconut source)
                    [content, variants] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #273 (line in Coconut source)
            else:  #272 (line in Coconut source)
                @_coconut_tco  #272 (line in Coconut source)
                @_coconut_match_params('1 _coconut_match_arg_0')  #272 (line in Coconut source)
                def _coconut_lambda_2(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #272 (line in Coconut source)
                    if TYPE_CHECKING:  #272 (line in Coconut source)
                        _coconut_match_set_name_content = _coconut.unmatched  #272 (line in Coconut source)
                        _coconut_match_set_name_variants = _coconut.unmatched  #272 (line in Coconut source)
                        content = _coconut.unmatched  #273 (line in Coconut source)
                        variants = _coconut.unmatched  #273 (line in Coconut source)
                    _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #273 (line in Coconut source)

                    _coconut_match_args_len = _coconut.len(_coconut_match_args)  #272 (line in Coconut source)
                    if not (_coconut_match_args_len == 1):  #272 (line in Coconut source)
                        raise _coconut_FunctionMatchError('def ((content, variants))', _coconut_match_args, _coconut_match_kwargs)  #272 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_args[0]  #272 (line in Coconut source)
                    if not (((_coconut.isinstance(_coconut_match_temp_13, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_13, _coconut.list) or _coconut.isinstance(_coconut_match_temp_13, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_13, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_13) == 2)):  #272 (line in Coconut source)
                        raise _coconut_FunctionMatchError('def ((content, variants))', _coconut_match_args, _coconut_match_kwargs)  #272 (line in Coconut source)
                    _coconut_match_set_name_content = _coconut_match_temp_13[0]  #272 (line in Coconut source)
                    _coconut_match_set_name_variants = _coconut_match_temp_13[1]  #272 (line in Coconut source)
                    if _coconut_match_kwargs:  #272 (line in Coconut source)
                        raise _coconut_FunctionMatchError('def ((content, variants))', _coconut_match_args, _coconut_match_kwargs)  #272 (line in Coconut source)
                    content = _coconut_match_set_name_content  #272 (line in Coconut source)
                    variants = _coconut_match_set_name_variants  #272 (line in Coconut source)
                    if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_13, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_13, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_13, _coconut.str_like_types)):  #272 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((content, variants))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #272 (line in Coconut source)
                    return _coconut_tail_call_of(_defined(tp, isInput, content).__fmap__)(  #273 (line in Coconut source)
                            lambda found: [_Node(canonical(tp), isInput, found, variants),])  #274 (line in Coconut source)

            return _coconut_tail_call_of(_content(tp, isInput, cons).__bind__)(  #272 (line in Coconut source)
                (((lambda _coconut_lambda_arg_0: ([(_defined(tp, isInput, content).__fmap__(  #273 (line in Coconut source)
                    lambda found: [_Node(canonical(tp), isInput, found, variants),])) for  #274 (line in Coconut source)
                [content, variants] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_2)))  #273 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #277 (line in Coconut source)
        if TYPE_CHECKING:  #277 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #277 (line in Coconut source)
            _coconut_match_set_name_interface = _coconut.unmatched  #277 (line in Coconut source)
            _coconut_match_set_name_possible = _coconut.unmatched  #277 (line in Coconut source)
            interface = _coconut.unmatched  #277 (line in Coconut source)
            possible = _coconut.unmatched  #277 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, GuardKind if TYPE_CHECKING or _coconut_type(GuardKind) is _coconut_type else _coconut_checkable(GuardKind)):  #277 (line in Coconut source)
            _coconut_match_temp_14 = _coconut_match_fields(_coconut_case_match_to_2, GuardKind, 'GuardKind', 2)  # type: _coconut_matched_fields  #277 (line in Coconut source)
            if _coconut_match_temp_14 is not None:  #277 (line in Coconut source)
                _coconut_match_set_name_interface = _coconut_match_temp_14[0]  #277 (line in Coconut source)
                _coconut_match_set_name_possible = _coconut_match_temp_14[1]  #277 (line in Coconut source)
                _coconut_case_match_check_2 = True  #277 (line in Coconut source)
        if _coconut_case_match_check_2:  #277 (line in Coconut source)
            interface = _coconut_match_set_name_interface  #277 (line in Coconut source)
            possible = _coconut_match_set_name_possible  #277 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #277 (line in Coconut source)
            return _coconut_tail_call_of(_guarded)(interface, possible)  #277 (line in Coconut source)
    return _coconut_tail_call_of(Success)([])  #278 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_node)  #263 (line in Coconut source)


@_coconut_tco  #281 (line in Coconut source)
def _guarded(interface: T.Any, possible: T.Any) -> GQLResult[_coconut.typing.Sequence[_Node]]:  #281 (line in Coconut source)
    """
    deriveInterfaceDefinition ::
      DERIVE_TYPE gql a => CatType OUT a -> GQLResult (TypeDefinition OUT CONST, [GQLTypeNodeExtension])
    """  #285 (line in Coconut source)
    _coconut_where__parts_2: _coconut.typing.Sequence[T.Any] = [_possible_types(possible), _interface_fields(interface)]  #291 (line in Coconut source)


    if TYPE_CHECKING:  #286 (line in Coconut source)
        _coconut_lambda_3 = (  #287 (line in Coconut source)
            lambda _coconut_lambda_arg_0: ([((  #286 (line in Coconut source)
            _defined(interface, False, DataInterface(fields)).__fmap__(  #287 (line in Coconut source)
                lambda found: [_Node(canonical(interface), False, found, [], names),]))) for  #288 (line in Coconut source)
            [names, fields] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #286 (line in Coconut source)
    else:  #286 (line in Coconut source)
        @_coconut_tco  #286 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #286 (line in Coconut source)
        def _coconut_lambda_3(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #286 (line in Coconut source)
            if TYPE_CHECKING:  #286 (line in Coconut source)
                _coconut_match_set_name_names = _coconut.unmatched  #286 (line in Coconut source)
                _coconut_match_set_name_fields = _coconut.unmatched  #286 (line in Coconut source)
                names = _coconut.unmatched  #286 (line in Coconut source)
                fields = _coconut.unmatched  #286 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #287 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #286 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #286 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((names, fields))', _coconut_match_args, _coconut_match_kwargs)  #286 (line in Coconut source)
            _coconut_match_temp_15 = _coconut_match_args[0]  #286 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_15, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_15, _coconut.list) or _coconut.isinstance(_coconut_match_temp_15, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_15, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_15) == 2)):  #286 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((names, fields))', _coconut_match_args, _coconut_match_kwargs)  #286 (line in Coconut source)
            _coconut_match_set_name_names = _coconut_match_temp_15[0]  #286 (line in Coconut source)
            _coconut_match_set_name_fields = _coconut_match_temp_15[1]  #286 (line in Coconut source)
            if _coconut_match_kwargs:  #286 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((names, fields))', _coconut_match_args, _coconut_match_kwargs)  #286 (line in Coconut source)
            names = _coconut_match_set_name_names  #286 (line in Coconut source)
            fields = _coconut_match_set_name_fields  #286 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_15, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_15, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_15, _coconut.str_like_types)):  #286 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((names, fields))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #286 (line in Coconut source)
            return _coconut_tail_call_of(_defined(interface, False, DataInterface(fields)).__fmap__)(  #287 (line in Coconut source)
                    lambda found: [_Node(canonical(interface), False, found, [], names),])  #288 (line in Coconut source)

    return _coconut_tail_call_of(each(ident, _coconut_where__parts_2).__bind__)((((lambda _coconut_lambda_arg_0: ([((  #286 (line in Coconut source)
        _defined(interface, False, DataInterface(fields)).__fmap__(  #287 (line in Coconut source)
            lambda found: [_Node(canonical(interface), False, found, [], names),]))) for  #288 (line in Coconut source)
        [names, fields] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_3)))  #286 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_guarded)  #281 (line in Coconut source)


@_coconut_tco  #294 (line in Coconut source)
def _interface_fields(tp: T.Any) -> GQLResult[FieldsDefinition]:  #294 (line in Coconut source)
    _coconut_case_match_to_3 = kindOf(tp)  #295 (line in Coconut source)
    _coconut_case_match_check_3 = False  # type: _coconut.bool  #296 (line in Coconut source)
    if TYPE_CHECKING:  #296 (line in Coconut source)
        _coconut_match_set_name_con = _coconut.unmatched  #296 (line in Coconut source)
        con = _coconut.unmatched  #296 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_3, TypeKind if TYPE_CHECKING or _coconut_type(TypeKind) is _coconut_type else _coconut_checkable(TypeKind)):  #296 (line in Coconut source)
        _coconut_match_temp_16 = _coconut_match_fields(_coconut_case_match_to_3, TypeKind, 'TypeKind', 1)  # type: _coconut_matched_fields  #296 (line in Coconut source)
        if _coconut_match_temp_16 is not None:  #296 (line in Coconut source)
            _coconut_match_temp_17 = _coconut_match_temp_16[0]  #296 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_match_temp_17, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_17, _coconut.list) or _coconut.isinstance(_coconut_match_temp_17, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_17, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_17) == 1):  #296 (line in Coconut source)
                _coconut_match_set_name_con = _coconut_match_temp_17[0]  #296 (line in Coconut source)
                _coconut_case_match_check_3 = True  #296 (line in Coconut source)
    if _coconut_case_match_check_3:  #296 (line in Coconut source)
        con = _coconut_match_set_name_con  #296 (line in Coconut source)
    if _coconut_case_match_check_3 and not (con.fields):  #296 (line in Coconut source)
        _coconut_case_match_check_3 = False  #296 (line in Coconut source)

    if _coconut_case_match_check_3 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_17, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_17, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_17, _coconut.str_like_types)):  #296 (line in Coconut source)
        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case TypeKind([con])\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #296 (line in Coconut source)
    if _coconut_case_match_check_3 is True:  #296 (line in Coconut source)
        if TYPE_CHECKING:  #296 (line in Coconut source)
            assert con.fields  #296 (line in Coconut source)
        return _coconut_tail_call_of(_fields)(tp, False, con)  #296 (line in Coconut source)
    return _coconut_tail_call_of(failed)(  #297 (line in Coconut source)
        f"Type {quoted(typeName(tp, False))} must be an Object, to be an interface")  #298 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_interface_fields)  #294 (line in Coconut source)


@_coconut_tco  #302 (line in Coconut source)
def _possible_types(tp: T.Any) -> GQLResult[_coconut.typing.Sequence[str]]:  #302 (line in Coconut source)
    """
    deriveTypeGuardUnions :: DERIVE_TYPE gql a => TypeProxy gql args OUT a -> GQLResult [TypeName]
    """  #305 (line in Coconut source)
    _coconut_case_match_to_4 = kindOf(tp)  #306 (line in Coconut source)
    if not TYPE_CHECKING:  #307 (line in Coconut source)
        _coconut_match_temp_18 = _coconut_sentinel  #307 (line in Coconut source)
    _coconut_case_match_check_4 = False  # type: _coconut.bool  #307 (line in Coconut source)
    if TYPE_CHECKING:  #307 (line in Coconut source)
        _coconut_case_match_to_4_orig = _coconut_case_match_to_4  #307 (line in Coconut source)
        _coconut_match_set_name_con = _coconut.unmatched  #307 (line in Coconut source)
        con = _coconut.unmatched  #307 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_4, TypeKind if TYPE_CHECKING or _coconut_type(TypeKind) is _coconut_type else _coconut_checkable(TypeKind)):  #307 (line in Coconut source)
        _coconut_match_temp_18 = _coconut_match_fields(_coconut_case_match_to_4, TypeKind, 'TypeKind', 1)  # type: _coconut_matched_fields  #307 (line in Coconut source)
        if _coconut_match_temp_18 is not None:  #307 (line in Coconut source)
            _coconut_match_temp_19 = _coconut_match_temp_18[0]  #307 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_match_temp_19, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_19, _coconut.list) or _coconut.isinstance(_coconut_match_temp_19, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_19, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_19) == 1):  #307 (line in Coconut source)
                _coconut_match_set_name_con = _coconut_match_temp_19[0]  #307 (line in Coconut source)
                _coconut_case_match_check_4 = True  #307 (line in Coconut source)
    if _coconut_case_match_check_4:  #307 (line in Coconut source)
        con = _coconut_match_set_name_con  #307 (line in Coconut source)
    if _coconut_case_match_check_4 and not (con.fields):  #307 (line in Coconut source)
        _coconut_case_match_check_4 = False  #307 (line in Coconut source)

    if _coconut_case_match_check_4 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_19, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_19, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_19, _coconut.str_like_types)):  #307 (line in Coconut source)
        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case TypeKind([con])\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #307 (line in Coconut source)
    if _coconut_case_match_check_4 is True:  #307 (line in Coconut source)
        if TYPE_CHECKING:  #307 (line in Coconut source)
            assert con.fields  #307 (line in Coconut source)
        return _coconut_tail_call_of(Success)([typeName(tp, False),])  #307 (line in Coconut source)
    if _coconut_case_match_check_4 is False:  #308 (line in Coconut source)
        if TYPE_CHECKING:  #308 (line in Coconut source)
            _coconut_case_match_to_4 = _coconut_case_match_to_4_orig  #308 (line in Coconut source)
            _coconut_match_set_name_cons = _coconut.unmatched  #308 (line in Coconut source)
            cons = _coconut.unmatched  #308 (line in Coconut source)
        if (not TYPE_CHECKING and _coconut_match_temp_18 is _coconut_case_match_to_4 or _coconut.isinstance(_coconut_case_match_to_4, TypeKind if TYPE_CHECKING or _coconut_type(TypeKind) is _coconut_type else _coconut_checkable(TypeKind))):  #308 (line in Coconut source)
            _coconut_match_temp_20 = _coconut_match_fields(_coconut_case_match_to_4, TypeKind, 'TypeKind', 1) if TYPE_CHECKING or _coconut_match_temp_18 is not _coconut_case_match_to_4 else _coconut_case_match_to_4  # type: _coconut_matched_fields  #308 (line in Coconut source)
            if _coconut_match_temp_20 is not None:  #308 (line in Coconut source)
                _coconut_match_set_name_cons = _coconut_match_temp_20[0]  #308 (line in Coconut source)
                _coconut_case_match_check_4 = True  #308 (line in Coconut source)
        if _coconut_case_match_check_4:  #308 (line in Coconut source)
            cons = _coconut_match_set_name_cons  #308 (line in Coconut source)
        if _coconut_case_match_check_4 and not (any((con.fields for con in cons))):  #308 (line in Coconut source)
            _coconut_case_match_check_4 = False  #308 (line in Coconut source)

        if _coconut_case_match_check_4 is True:  #308 (line in Coconut source)
            if TYPE_CHECKING:  #308 (line in Coconut source)
                assert any((con.fields for con in cons))  #308 (line in Coconut source)
            if TYPE_CHECKING:  #309 (line in Coconut source)
                _coconut_lambda_4 = (  #311 (line in Coconut source)
                    lambda _coconut_lambda_arg_0: ([((  #310 (line in Coconut source)
                        list(content.unionMembers) if (isinstance)(content, DataUnion) else [])) for  #311 (line in Coconut source)
                    [content, _coconut_wildcard] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #310 (line in Coconut source)
            else:  #309 (line in Coconut source)
                @_coconut_match_params('1 _coconut_match_arg_0')  #309 (line in Coconut source)
                def _coconut_lambda_4(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #309 (line in Coconut source)
                    if TYPE_CHECKING:  #309 (line in Coconut source)
                        _coconut_match_set_name_content = _coconut.unmatched  #309 (line in Coconut source)
                        content = _coconut.unmatched  #309 (line in Coconut source)
                    _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #311 (line in Coconut source)

                    _coconut_match_args_len = _coconut.len(_coconut_match_args)  #309 (line in Coconut source)
                    if not (_coconut_match_args_len == 1):  #309 (line in Coconut source)
                        raise _coconut_FunctionMatchError('def ((content, _))', _coconut_match_args, _coconut_match_kwargs)  #309 (line in Coconut source)
                    _coconut_match_temp_21 = _coconut_match_args[0]  #309 (line in Coconut source)
                    if not (((_coconut.isinstance(_coconut_match_temp_21, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_21, _coconut.list) or _coconut.isinstance(_coconut_match_temp_21, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_21, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_21) == 2)):  #309 (line in Coconut source)
                        raise _coconut_FunctionMatchError('def ((content, _))', _coconut_match_args, _coconut_match_kwargs)  #309 (line in Coconut source)
                    _coconut_match_set_name_content = _coconut_match_temp_21[0]  #309 (line in Coconut source)
                    if _coconut_match_kwargs:  #309 (line in Coconut source)
                        raise _coconut_FunctionMatchError('def ((content, _))', _coconut_match_args, _coconut_match_kwargs)  #309 (line in Coconut source)
                    content = _coconut_match_set_name_content  #309 (line in Coconut source)
                    if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_21, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_21, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_21, _coconut.str_like_types)):  #309 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((content, _))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #309 (line in Coconut source)
                    return (list(content.unionMembers) if (isinstance)(content, DataUnion) else [])  #311 (line in Coconut source)

            return _coconut_tail_call_of(_content(tp, False, cons).__fmap__)(  #309 (line in Coconut source)
                (((lambda _coconut_lambda_arg_0: ([((  #310 (line in Coconut source)
                    list(content.unionMembers) if (isinstance)(content, DataUnion) else [])) for  #311 (line in Coconut source)
                [content, _coconut_wildcard] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_4)))  #310 (line in Coconut source)
    return _coconut_tail_call_of(failed)("guarded type must be an union or object")  #314 (line in Coconut source)


# Finding them all:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_possible_types)  #302 (line in Coconut source)


if TYPE_CHECKING:  #320 (line in Coconut source)
    _Place = _coconut.TypeAliasType("_Place", '(_coconut.typing.Tuple[T.Any, bool])')  # type: _coconut.typing.TypeAlias  #320 (line in Coconut source)
else:  #320 (line in Coconut source)
    _Place = _coconut_type_alias('_Place', '(_coconut.typing.Tuple[T.Any, bool])', _coconut.globals())  #320 (line in Coconut source)



def _next_places(tp: T.Any, isInput: bool) -> _coconut.typing.Sequence[_Place]:  #323 (line in Coconut source)
    """
    __exploreRef :: GQLType a => CatType c a -> [ScanRef FreeCatType GQLType]
    """  #326 (line in Coconut source)
    _coconut_case_match_to_5 = kindOf(tp)  #327 (line in Coconut source)
    _coconut_case_match_check_5 = False  # type: _coconut.bool  #328 (line in Coconut source)
    if TYPE_CHECKING:  #328 (line in Coconut source)
        _coconut_case_match_to_5_orig = _coconut_case_match_to_5  #328 (line in Coconut source)
        _coconut_match_set_name_elem = _coconut.unmatched  #328 (line in Coconut source)
        elem = _coconut.unmatched  #328 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_5, MaybeKind if TYPE_CHECKING or _coconut_type(MaybeKind) is _coconut_type else _coconut_checkable(MaybeKind)):  #328 (line in Coconut source)
        _coconut_match_temp_22 = _coconut_match_fields(_coconut_case_match_to_5, MaybeKind, 'MaybeKind', 3)  # type: _coconut_matched_fields  #328 (line in Coconut source)
        if _coconut_match_temp_22 is not None:  #328 (line in Coconut source)
            _coconut_match_set_name_elem = _coconut_match_temp_22[0]  #328 (line in Coconut source)
            _coconut_case_match_check_5 = True  #328 (line in Coconut source)
    if _coconut_case_match_check_5:  #328 (line in Coconut source)
        elem = _coconut_match_set_name_elem  #328 (line in Coconut source)
    if _coconut_case_match_check_5 is True:  #328 (line in Coconut source)
        return [(elem, isInput),]  #328 (line in Coconut source)
    if _coconut_case_match_check_5 is False:  #329 (line in Coconut source)
        if TYPE_CHECKING:  #329 (line in Coconut source)
            _coconut_case_match_to_5 = _coconut_case_match_to_5_orig  #329 (line in Coconut source)
            _coconut_match_set_name_elem = _coconut.unmatched  #329 (line in Coconut source)
            elem = _coconut.unmatched  #329 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_5, ListKind if TYPE_CHECKING or _coconut_type(ListKind) is _coconut_type else _coconut_checkable(ListKind)):  #329 (line in Coconut source)
            _coconut_match_temp_23 = _coconut_match_fields(_coconut_case_match_to_5, ListKind, 'ListKind', 2)  # type: _coconut_matched_fields  #329 (line in Coconut source)
            if _coconut_match_temp_23 is not None:  #329 (line in Coconut source)
                _coconut_match_set_name_elem = _coconut_match_temp_23[0]  #329 (line in Coconut source)
                _coconut_case_match_check_5 = True  #329 (line in Coconut source)
        if _coconut_case_match_check_5:  #329 (line in Coconut source)
            elem = _coconut_match_set_name_elem  #329 (line in Coconut source)
        if _coconut_case_match_check_5 is True:  #329 (line in Coconut source)
            return [(elem, isInput),]  #329 (line in Coconut source)
    if _coconut_case_match_check_5 is False:  #330 (line in Coconut source)
        if TYPE_CHECKING:  #330 (line in Coconut source)
            _coconut_case_match_to_5 = _coconut_case_match_to_5_orig  #330 (line in Coconut source)
            _coconut_match_set_name_pair = _coconut.unmatched  #330 (line in Coconut source)
            pair = _coconut.unmatched  #330 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_5, MapKind if TYPE_CHECKING or _coconut_type(MapKind) is _coconut_type else _coconut_checkable(MapKind)):  #330 (line in Coconut source)
            _coconut_match_temp_24 = _coconut_match_fields(_coconut_case_match_to_5, MapKind, 'MapKind', 1)  # type: _coconut_matched_fields  #330 (line in Coconut source)
            if _coconut_match_temp_24 is not None:  #330 (line in Coconut source)
                _coconut_match_set_name_pair = _coconut_match_temp_24[0]  #330 (line in Coconut source)
                _coconut_case_match_check_5 = True  #330 (line in Coconut source)
        if _coconut_case_match_check_5:  #330 (line in Coconut source)
            pair = _coconut_match_set_name_pair  #330 (line in Coconut source)
        if _coconut_case_match_check_5 is True:  #330 (line in Coconut source)
            return [(pair, isInput),]  #330 (line in Coconut source)
    if _coconut_case_match_check_5 is False:  #331 (line in Coconut source)
        if TYPE_CHECKING:  #331 (line in Coconut source)
            _coconut_case_match_to_5 = _coconut_case_match_to_5_orig  #331 (line in Coconut source)
            _coconut_match_set_name_elem = _coconut.unmatched  #331 (line in Coconut source)
            elem = _coconut.unmatched  #331 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_5, ActionKind if TYPE_CHECKING or _coconut_type(ActionKind) is _coconut_type else _coconut_checkable(ActionKind)):  #331 (line in Coconut source)
            _coconut_match_temp_25 = _coconut_match_fields(_coconut_case_match_to_5, ActionKind, 'ActionKind', 1)  # type: _coconut_matched_fields  #331 (line in Coconut source)
            if _coconut_match_temp_25 is not None:  #331 (line in Coconut source)
                _coconut_match_set_name_elem = _coconut_match_temp_25[0]  #331 (line in Coconut source)
                _coconut_case_match_check_5 = True  #331 (line in Coconut source)
        if _coconut_case_match_check_5:  #331 (line in Coconut source)
            elem = _coconut_match_set_name_elem  #331 (line in Coconut source)
        if _coconut_case_match_check_5 is True:  #331 (line in Coconut source)
            return [(elem, isInput),]  #331 (line in Coconut source)
    if _coconut_case_match_check_5 is False:  #332 (line in Coconut source)
        if TYPE_CHECKING:  #332 (line in Coconut source)
            _coconut_case_match_to_5 = _coconut_case_match_to_5_orig  #332 (line in Coconut source)
            _coconut_match_set_name_elem = _coconut.unmatched  #332 (line in Coconut source)
            elem = _coconut.unmatched  #332 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_5, ArgKind if TYPE_CHECKING or _coconut_type(ArgKind) is _coconut_type else _coconut_checkable(ArgKind)):  #332 (line in Coconut source)
            _coconut_match_temp_26 = _coconut_match_fields(_coconut_case_match_to_5, ArgKind, 'ArgKind', 2)  # type: _coconut_matched_fields  #332 (line in Coconut source)
            if _coconut_match_temp_26 is not None:  #332 (line in Coconut source)
                _coconut_match_set_name_elem = _coconut_match_temp_26[1]  #332 (line in Coconut source)
                _coconut_case_match_check_5 = True  #332 (line in Coconut source)
        if _coconut_case_match_check_5:  #332 (line in Coconut source)
            elem = _coconut_match_set_name_elem  #332 (line in Coconut source)
        if _coconut_case_match_check_5 is True:  #332 (line in Coconut source)
            return [(elem, True),] if isInput else []  #332 (line in Coconut source)
    if _coconut_case_match_check_5 is False:  #333 (line in Coconut source)
        if TYPE_CHECKING:  #333 (line in Coconut source)
            _coconut_case_match_to_5 = _coconut_case_match_to_5_orig  #333 (line in Coconut source)
            _coconut_match_set_name_interface = _coconut.unmatched  #333 (line in Coconut source)
            _coconut_match_set_name_possible = _coconut.unmatched  #333 (line in Coconut source)
            interface = _coconut.unmatched  #333 (line in Coconut source)
            possible = _coconut.unmatched  #333 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_5, GuardKind if TYPE_CHECKING or _coconut_type(GuardKind) is _coconut_type else _coconut_checkable(GuardKind)):  #333 (line in Coconut source)
            _coconut_match_temp_27 = _coconut_match_fields(_coconut_case_match_to_5, GuardKind, 'GuardKind', 2)  # type: _coconut_matched_fields  #333 (line in Coconut source)
            if _coconut_match_temp_27 is not None:  #333 (line in Coconut source)
                _coconut_match_set_name_interface = _coconut_match_temp_27[0]  #333 (line in Coconut source)
                _coconut_match_set_name_possible = _coconut_match_temp_27[1]  #333 (line in Coconut source)
                _coconut_case_match_check_5 = True  #333 (line in Coconut source)
        if _coconut_case_match_check_5:  #333 (line in Coconut source)
            interface = _coconut_match_set_name_interface  #333 (line in Coconut source)
            possible = _coconut_match_set_name_possible  #333 (line in Coconut source)
        if _coconut_case_match_check_5 is True:  #333 (line in Coconut source)
            return [(possible, False), *_next_places(interface, False)]  #334 (line in Coconut source)
    if _coconut_case_match_check_5 is False:  #336 (line in Coconut source)
        if TYPE_CHECKING:  #336 (line in Coconut source)
            _coconut_case_match_to_5 = _coconut_case_match_to_5_orig  #336 (line in Coconut source)
            _coconut_match_set_name_params = _coconut.unmatched  #336 (line in Coconut source)
            _coconut_match_set_name_result = _coconut.unmatched  #336 (line in Coconut source)
            params = _coconut.unmatched  #336 (line in Coconut source)
            result = _coconut.unmatched  #336 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_5, FunctionKind if TYPE_CHECKING or _coconut_type(FunctionKind) is _coconut_type else _coconut_checkable(FunctionKind)):  #336 (line in Coconut source)
            _coconut_match_temp_28 = _coconut_match_fields(_coconut_case_match_to_5, FunctionKind, 'FunctionKind', 2)  # type: _coconut_matched_fields  #336 (line in Coconut source)
            if _coconut_match_temp_28 is not None:  #336 (line in Coconut source)
                _coconut_match_set_name_params = _coconut_match_temp_28[0]  #336 (line in Coconut source)
                _coconut_match_set_name_result = _coconut_match_temp_28[1]  #336 (line in Coconut source)
                _coconut_case_match_check_5 = True  #336 (line in Coconut source)
        if _coconut_case_match_check_5:  #336 (line in Coconut source)
            params = _coconut_match_set_name_params  #336 (line in Coconut source)
            result = _coconut_match_set_name_result  #336 (line in Coconut source)
        if _coconut_case_match_check_5 is True:  #336 (line in Coconut source)
            return [*(place for param in params for place in _next_places(param, True)),  #337 (line in Coconut source)
                (result, isInput)]  #338 (line in Coconut source)
    if _coconut_case_match_check_5 is False:  #340 (line in Coconut source)
        if TYPE_CHECKING:  #340 (line in Coconut source)
            _coconut_case_match_to_5 = _coconut_case_match_to_5_orig  #340 (line in Coconut source)
            _coconut_match_set_name_cons = _coconut.unmatched  #340 (line in Coconut source)
            cons = _coconut.unmatched  #340 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_5, TypeKind if TYPE_CHECKING or _coconut_type(TypeKind) is _coconut_type else _coconut_checkable(TypeKind)):  #340 (line in Coconut source)
            _coconut_match_temp_29 = _coconut_match_fields(_coconut_case_match_to_5, TypeKind, 'TypeKind', 1)  # type: _coconut_matched_fields  #340 (line in Coconut source)
            if _coconut_match_temp_29 is not None:  #340 (line in Coconut source)
                _coconut_match_set_name_cons = _coconut_match_temp_29[0]  #340 (line in Coconut source)
                _coconut_case_match_check_5 = True  #340 (line in Coconut source)
        if _coconut_case_match_check_5:  #340 (line in Coconut source)
            cons = _coconut_match_set_name_cons  #340 (line in Coconut source)
        if _coconut_case_match_check_5 is True:  #340 (line in Coconut source)
            return [(field.type_, isInput) for con in cons for field in con.fields]  #341 (line in Coconut source)
    if _coconut_case_match_check_5 is False:  #343 (line in Coconut source)
        if TYPE_CHECKING:  #343 (line in Coconut source)
            _coconut_case_match_to_5 = _coconut_case_match_to_5_orig  #343 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_5, ScalarKind if TYPE_CHECKING or _coconut_type(ScalarKind) is _coconut_type else _coconut_checkable(ScalarKind)):  #343 (line in Coconut source)
            _coconut_match_temp_30 = _coconut_match_fields(_coconut_case_match_to_5, ScalarKind, 'ScalarKind', 3)  # type: _coconut_matched_fields  #343 (line in Coconut source)
            if _coconut_match_temp_30 is not None:  #343 (line in Coconut source)
                _coconut_case_match_check_5 = True  #343 (line in Coconut source)
        if _coconut_case_match_check_5 is True:  #343 (line in Coconut source)
            return []  #343 (line in Coconut source)
    if _coconut_case_match_check_5 is False:  #344 (line in Coconut source)
        if TYPE_CHECKING:  #344 (line in Coconut source)
            _coconut_case_match_to_5 = _coconut_case_match_to_5_orig  #344 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_5, ValueKind if TYPE_CHECKING or _coconut_type(ValueKind) is _coconut_type else _coconut_checkable(ValueKind)):  #344 (line in Coconut source)
            _coconut_match_temp_31 = _coconut_match_fields(_coconut_case_match_to_5, ValueKind, 'ValueKind', 0)  # type: _coconut_matched_fields  #344 (line in Coconut source)
            if _coconut_match_temp_31 is not None:  #344 (line in Coconut source)
                _coconut_case_match_check_5 = True  #344 (line in Coconut source)
        if _coconut_case_match_check_5 is True:  #344 (line in Coconut source)
            return []  #344 (line in Coconut source)
    if _coconut_case_match_check_5 is False:  #345 (line in Coconut source)
        if TYPE_CHECKING:  #345 (line in Coconut source)
            _coconut_case_match_to_5 = _coconut_case_match_to_5_orig  #345 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_5, UndefinedKind if TYPE_CHECKING or _coconut_type(UndefinedKind) is _coconut_type else _coconut_checkable(UndefinedKind)):  #345 (line in Coconut source)
            _coconut_match_temp_32 = _coconut_match_fields(_coconut_case_match_to_5, UndefinedKind, 'UndefinedKind', 0)  # type: _coconut_matched_fields  #345 (line in Coconut source)
            if _coconut_match_temp_32 is not None:  #345 (line in Coconut source)
                _coconut_case_match_check_5 = True  #345 (line in Coconut source)
        if _coconut_case_match_check_5 is True:  #345 (line in Coconut source)
            return []  #345 (line in Coconut source)


    if _coconut_case_match_check_5 is False:  #327 (line in Coconut source)
        if TYPE_CHECKING:  #327 (line in Coconut source)
            _coconut_case_match_to_5 = _coconut_case_match_to_5_orig  #327 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_5, _coconut.unhandled_data_type(MaybeKind, 3)[0] or MaybeKind) or _coconut.isinstance(_coconut_case_match_to_5, _coconut.unhandled_data_type(ListKind, 2)[0] or ListKind) or _coconut.isinstance(_coconut_case_match_to_5, _coconut.unhandled_data_type(MapKind, 1)[0] or MapKind) or _coconut.isinstance(_coconut_case_match_to_5, _coconut.unhandled_data_type(ActionKind, 1)[0] or ActionKind) or _coconut.isinstance(_coconut_case_match_to_5, _coconut.unhandled_data_type(ArgKind, 2)[0] or ArgKind) or _coconut.isinstance(_coconut_case_match_to_5, _coconut.unhandled_data_type(GuardKind, 2)[0] or GuardKind) or _coconut.isinstance(_coconut_case_match_to_5, _coconut.unhandled_data_type(FunctionKind, 2)[0] or FunctionKind) or _coconut.isinstance(_coconut_case_match_to_5, _coconut.unhandled_data_type(TypeKind, 1)[0] or TypeKind) or _coconut.isinstance(_coconut_case_match_to_5, _coconut.unhandled_data_type(ScalarKind, 3)[0] or ScalarKind) or _coconut.isinstance(_coconut_case_match_to_5, _coconut.unhandled_data_type(ValueKind, 0)[0] or ValueKind) or _coconut.isinstance(_coconut_case_match_to_5, _coconut.unhandled_data_type(UndefinedKind, 0)[0] or UndefinedKind):  #327 (line in Coconut source)
                _coconut.match_already_handled()  #327 (line in Coconut source)
            else:  #327 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_5)  #327 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_5)  #327 (line in Coconut source)

    raise _coconut_MatchError('match kindOf(tp):', _coconut_case_match_to_5)  #327 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_next_places)  #323 (line in Coconut source)


@_coconut_tco  #348 (line in Coconut source)
def _key(tp: T.Any) -> T.Any:  #348 (line in Coconut source)
    """What a type is known by: one that's guarded by an interface is that interface."""  #349 (line in Coconut source)
    _coconut_case_match_to_6 = kindOf(tp)  #350 (line in Coconut source)
    _coconut_case_match_check_6 = False  # type: _coconut.bool  #351 (line in Coconut source)
    if TYPE_CHECKING:  #351 (line in Coconut source)
        _coconut_case_match_to_6_orig = _coconut_case_match_to_6  #351 (line in Coconut source)
        _coconut_match_set_name_interface = _coconut.unmatched  #351 (line in Coconut source)
        interface = _coconut.unmatched  #351 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_6, GuardKind if TYPE_CHECKING or _coconut_type(GuardKind) is _coconut_type else _coconut_checkable(GuardKind)):  #351 (line in Coconut source)
        _coconut_match_temp_33 = _coconut_match_fields(_coconut_case_match_to_6, GuardKind, 'GuardKind', 2)  # type: _coconut_matched_fields  #351 (line in Coconut source)
        if _coconut_match_temp_33 is not None:  #351 (line in Coconut source)
            _coconut_match_set_name_interface = _coconut_match_temp_33[0]  #351 (line in Coconut source)
            _coconut_case_match_check_6 = True  #351 (line in Coconut source)
    if _coconut_case_match_check_6:  #351 (line in Coconut source)
        interface = _coconut_match_set_name_interface  #351 (line in Coconut source)
    if _coconut_case_match_check_6 is True:  #351 (line in Coconut source)
        return _coconut_tail_call_of(canonical)(interface)  #351 (line in Coconut source)
    if _coconut_case_match_check_6 is False:  #352 (line in Coconut source)
        if TYPE_CHECKING:  #352 (line in Coconut source)
            _coconut_case_match_to_6 = _coconut_case_match_to_6_orig  #352 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_6, TypeKind if TYPE_CHECKING or _coconut_type(TypeKind) is _coconut_type else _coconut_checkable(TypeKind)):  #352 (line in Coconut source)
            _coconut_match_temp_34 = _coconut_match_fields(_coconut_case_match_to_6, TypeKind, 'TypeKind', 1)  # type: _coconut_matched_fields  #352 (line in Coconut source)
            if _coconut_match_temp_34 is not None:  #352 (line in Coconut source)
                _coconut_case_match_check_6 = True  #352 (line in Coconut source)
        if _coconut_case_match_check_6 is True:  #352 (line in Coconut source)
            return _coconut_tail_call_of(canonical)(tp)  #352 (line in Coconut source)
    return tp  #353 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_key)  #348 (line in Coconut source)


@_coconut_tco  #356 (line in Coconut source)
def _explore(places: _coconut.typing.Sequence[_Place], seen: T.AbstractSet[T.Any], found: _coconut.typing.Sequence[_Place]) -> _coconut.typing.Sequence[_Place]:  #356 (line in Coconut source)
    """
    scanFree :: (forall a. …) -> … -> [CBox FreeCatType GQLType]
    -- every type, once
    """  #360 (line in Coconut source)
    while True:  #356 (line in Coconut source)
        _coconut_case_match_to_7 = places  #360 (line in Coconut source)
        _coconut_match_iterators_0 = _coconut_match_iterators()  #362 (line in Coconut source)
        _coconut_case_match_check_7 = False  # type: _coconut.bool  #362 (line in Coconut source)
        if TYPE_CHECKING:  #362 (line in Coconut source)
            _coconut_case_match_to_7_orig = _coconut_case_match_to_7  #362 (line in Coconut source)
            _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_7,)))  #362 (line in Coconut source)
        if ((_coconut.isinstance(_coconut_case_match_to_7, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_7, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_7, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_7, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_7) == 0):  #362 (line in Coconut source)
            _coconut_case_match_check_7 = True  #362 (line in Coconut source)
        if _coconut_case_match_check_7 and _coconut_match_iterators_0 and not TYPE_CHECKING:  #362 (line in Coconut source)
            _coconut_match_iterators_0.clear()  #362 (line in Coconut source)
        if _coconut_case_match_check_7 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_7, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_7, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_7, _coconut.str_like_types)):  #362 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case []\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #362 (line in Coconut source)
        if _coconut_case_match_check_7 is True:  #362 (line in Coconut source)
            return found  #362 (line in Coconut source)
        if _coconut_case_match_check_7 is False:  #363 (line in Coconut source)
            if TYPE_CHECKING:  #363 (line in Coconut source)
                _coconut_case_match_to_7 = _coconut_case_match_to_7_orig  #363 (line in Coconut source)
                _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_7,)))  #363 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut.unmatched  #363 (line in Coconut source)
                _coconut_match_set_name_isInput = _coconut.unmatched  #363 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut.unmatched  #363 (line in Coconut source)
                tp = _coconut.unmatched  #363 (line in Coconut source)
                isInput = _coconut.unmatched  #363 (line in Coconut source)
                rest = _coconut.unmatched  #363 (line in Coconut source)
            if (not TYPE_CHECKING and _coconut_type(_coconut_case_match_to_7) in _coconut_iterable_types or _coconut.isinstance(_coconut_case_match_to_7, _coconut.abc.Iterable) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_7, "ndim", 1) != 0)):  #363 (line in Coconut source)
                _coconut_match_temp_35 = _coconut.list(_coconut_match_iterators_0.take(_coconut.iter(_coconut_case_match_to_7), _coconut_case_match_to_7)) if TYPE_CHECKING or _coconut_type(_coconut_case_match_to_7) is not _coconut.list else _coconut_case_match_to_7  #363 (line in Coconut source)
                if _coconut.len(_coconut_match_temp_35) >= 1:  #363 (line in Coconut source)
                    _coconut_match_temp_36 = _coconut_match_temp_35[0]  #363 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_36, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_36, _coconut.list) or _coconut.isinstance(_coconut_match_temp_36, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_36, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_36) == 2):  #363 (line in Coconut source)
                        _coconut_match_set_name_tp = _coconut_match_temp_36[0]  #363 (line in Coconut source)
                        _coconut_match_set_name_isInput = _coconut_match_temp_36[1]  #363 (line in Coconut source)
                        _coconut_match_temp_37 = _coconut_match_temp_35[1:]  #363 (line in Coconut source)
                        _coconut_match_set_name_rest = _coconut_match_temp_37  #363 (line in Coconut source)
                        _coconut_case_match_check_7 = True  #363 (line in Coconut source)
            if _coconut_case_match_check_7:  #363 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #363 (line in Coconut source)
                isInput = _coconut_match_set_name_isInput  #363 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #363 (line in Coconut source)
            if _coconut_case_match_check_7 and not ((_key(tp), isInput) in seen):  #363 (line in Coconut source)
                _coconut_case_match_check_7 = False  #363 (line in Coconut source)

            if _coconut_case_match_check_7 and _coconut_match_iterators_0 and not TYPE_CHECKING:  #363 (line in Coconut source)
                _coconut_match_iterators_0.clear()  #363 (line in Coconut source)
            if _coconut_case_match_check_7 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_7, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_7, _coconut.list)) and (not _coconut.isinstance(_coconut_case_match_to_7, _coconut.abc.Sequence) or _coconut.isinstance(_coconut_case_match_to_7, _coconut.str_like_types)) or not (_coconut.isinstance(_coconut_match_temp_36, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_36, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_36, _coconut.str_like_types)):  #363 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case [(tp, isInput), *rest]\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #363 (line in Coconut source)
            if _coconut_case_match_check_7 is True:  #363 (line in Coconut source)
                if TYPE_CHECKING:  #363 (line in Coconut source)
                    assert (_key(tp), isInput) in seen  #363 (line in Coconut source)
                try:  #364 (line in Coconut source)
                    _coconut_tre_check_0 = _explore is _coconut_recursive_func_0  #364 (line in Coconut source)
                except _coconut.NameError:  #364 (line in Coconut source)
                    _coconut_tre_check_0 = False  #364 (line in Coconut source)
                if not TYPE_CHECKING and _coconut_tre_check_0:  #364 (line in Coconut source)
                    (places, seen, found,) = (rest, seen, found,)  #364 (line in Coconut source)
                    continue  #364 (line in Coconut source)
                else:  #364 (line in Coconut source)
                    return _coconut_tail_call_of(_explore)(rest, seen, found)  #364 (line in Coconut source)

        if _coconut_case_match_check_7 is False:  #365 (line in Coconut source)
            if TYPE_CHECKING:  #365 (line in Coconut source)
                _coconut_case_match_to_7 = _coconut_case_match_to_7_orig  #365 (line in Coconut source)
                _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_7,)))  #365 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut.unmatched  #365 (line in Coconut source)
                _coconut_match_set_name_isInput = _coconut.unmatched  #365 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut.unmatched  #365 (line in Coconut source)
                tp = _coconut.unmatched  #365 (line in Coconut source)
                isInput = _coconut.unmatched  #365 (line in Coconut source)
                rest = _coconut.unmatched  #365 (line in Coconut source)
            if (not TYPE_CHECKING and _coconut_type(_coconut_case_match_to_7) in _coconut_iterable_types or _coconut.isinstance(_coconut_case_match_to_7, _coconut.abc.Iterable) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_7, "ndim", 1) != 0)):  #365 (line in Coconut source)
                _coconut_match_temp_38 = _coconut.list(_coconut_match_iterators_0.take(_coconut.iter(_coconut_case_match_to_7), _coconut_case_match_to_7)) if TYPE_CHECKING or _coconut_type(_coconut_case_match_to_7) is not _coconut.list else _coconut_case_match_to_7  #365 (line in Coconut source)
                if _coconut.len(_coconut_match_temp_38) >= 1:  #365 (line in Coconut source)
                    _coconut_match_temp_39 = _coconut_match_temp_38[0]  #365 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_39, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_39, _coconut.list) or _coconut.isinstance(_coconut_match_temp_39, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_39, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_39) == 2):  #365 (line in Coconut source)
                        _coconut_match_set_name_tp = _coconut_match_temp_39[0]  #365 (line in Coconut source)
                        _coconut_match_set_name_isInput = _coconut_match_temp_39[1]  #365 (line in Coconut source)
                        _coconut_match_temp_40 = _coconut_match_temp_38[1:]  #365 (line in Coconut source)
                        _coconut_match_set_name_rest = _coconut_match_temp_40  #365 (line in Coconut source)
                        _coconut_case_match_check_7 = True  #365 (line in Coconut source)
            if _coconut_case_match_check_7:  #365 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #365 (line in Coconut source)
                isInput = _coconut_match_set_name_isInput  #365 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #365 (line in Coconut source)
            if _coconut_case_match_check_7 and _coconut_match_iterators_0 and not TYPE_CHECKING:  #365 (line in Coconut source)
                _coconut_match_iterators_0.clear()  #365 (line in Coconut source)
            if _coconut_case_match_check_7 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_7, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_7, _coconut.list)) and (not _coconut.isinstance(_coconut_case_match_to_7, _coconut.abc.Sequence) or _coconut.isinstance(_coconut_case_match_to_7, _coconut.str_like_types)) or not (_coconut.isinstance(_coconut_match_temp_39, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_39, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_39, _coconut.str_like_types)):  #365 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case [(tp, isInput), *rest]\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #365 (line in Coconut source)
            if _coconut_case_match_check_7 is True:  #365 (line in Coconut source)
                try:  #365 (line in Coconut source)
                    _coconut_tre_check_0 = _explore is _coconut_recursive_func_0  #365 (line in Coconut source)
                except _coconut.NameError:  #365 (line in Coconut source)
                    _coconut_tre_check_0 = False  #365 (line in Coconut source)
                if not TYPE_CHECKING and _coconut_tre_check_0:  #365 (line in Coconut source)
                    (places, seen, found,) = (  #365 (line in Coconut source)
                        [*_next_places(tp, isInput), *_directive_places(tp), *rest],  #366 (line in Coconut source)
                        seen | {(_key(tp), isInput)},  #367 (line in Coconut source)
                        [*found, (tp, isInput)],)  #368 (line in Coconut source)
                    continue  #365 (line in Coconut source)
                else:  #365 (line in Coconut source)
                    return _coconut_tail_call_of(_explore)(  #365 (line in Coconut source)
                        [*_next_places(tp, isInput), *_directive_places(tp), *rest],  #366 (line in Coconut source)
                        seen | {(_key(tp), isInput)},  #367 (line in Coconut source)
                        [*found, (tp, isInput)])  #368 (line in Coconut source)



        if TYPE_CHECKING:  #372 (line in Coconut source)
            tp = isInput = rest = _coconut_sentinel  #372 (line in Coconut source)
        if _coconut_match_iterators_0 and not TYPE_CHECKING:  #372 (line in Coconut source)
            _coconut_match_iterators_0.clear()  #372 (line in Coconut source)
        raise _coconut_MatchError('match places:', _coconut_case_match_to_7)  #361 (line in Coconut source)
        return None  #356 (line in Coconut source)

_coconut_recursive_func_0 = _explore  #356 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_explore)  #356 (line in Coconut source)


def reachable(tp: T.Any) -> _coconut.typing.Sequence[T.Any]:  #372 (line in Coconut source)
    """All of the types that an operation's leads to, other than arguments'."""  #373 (line in Coconut source)
    return [found for found, isInput in _explore([(tp, False),], frozenset(), []) if not isInput]  #374 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(reachable)  #372 (line in Coconut source)


def _directive_places(tp: T.Any) -> _coconut.typing.Sequence[_Place]:  #377 (line in Coconut source)
    """The types of the arguments of a type's directives."""  #378 (line in Coconut source)
    return [  #379 (line in Coconut source)
        place  #380 (line in Coconut source)
        for x in usagesOf(tp).all()  #381 (line in Coconut source)
        if not x.__excludeFromSchema__  #382 (line in Coconut source)
        for place in _next_places(type(x), True)]  #383 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_directive_places)  #377 (line in Coconut source)


def _directive_types(tp: T.Any) -> _coconut.typing.Sequence[T.Any]:  #387 (line in Coconut source)
    return [type(x) for x in usagesOf(tp).all() if not x.__excludeFromSchema__]  #388 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_directive_types)  #387 (line in Coconut source)


@_coconut_tco  #391 (line in Coconut source)
def _directive_definition(tp: T.Any) -> GQLResult[DirectiveDefinition]:  #391 (line in Coconut source)
    """
    deriveDirectiveDefinition ::
      (MonadError GQLError m, GQLType a, GQLDirective a) => f a -> TypeDefinition IN CONST -> m (DirectiveDefinition CONST)
    """  #395 (line in Coconut source)
    return _coconut_tail_call_of(_fields_as_arguments(tp).__fmap__)(_coconut_complex_partial(  #396 (line in Coconut source)
        DirectiveDefinition, {0:  #397 (line in Coconut source)
            typeName(tp, True), 1: typeDescription(tp), 3: tp.__locations__}, 4, ()))  #398 (line in Coconut source)


# Putting them together:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_directive_definition)  #391 (line in Coconut source)


@_coconut_tco  #406 (line in Coconut source)
def _without_collisions(nodes: _coconut.typing.Sequence[_Node]) -> GQLResult[_coconut.typing.Sequence[TypeDefinition]]:  #406 (line in Coconut source)
    """
    checkTypeCollisions :: [(TypeFingerprint, TypeDefinition k a)] -> GQLResult [TypeDefinition k a]
    -- a type can only be both an input and an output if it's the same as both
    """  #410 (line in Coconut source)
    @_coconut_tco  #411 (line in Coconut source)
    def _coconut_lambda_5(same: _coconut.typing.Sequence[_Node]):  #412 (line in Coconut source)
        if len(same) == 1 or (isinstance)(same[0].definition.typeContent, (DataEnum, DataScalar)):  #414 (line in Coconut source)
            return _coconut_tail_call_of(Success)(same[0].definition)  #413 (line in Coconut source)
        return _coconut_tail_call_of(_both)(same[0].definition.typeName)  #416 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_5, None,  #411 (line in Coconut source)
        lambda: {"_coconut": lambda: _coconut, "_Node": lambda: _Node})  #412 (line in Coconut source)



    return _coconut_tail_call_of(each)((_coconut_lambda_5),  #411 (line in Coconut source)
        collectby(lambda node: (node.key, node.definition.typeName), nodes).values())  #418 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_without_collisions)  #406 (line in Coconut source)


@_coconut_tco  #422 (line in Coconut source)
def _both(name: str) -> GQLResult[T.Any]:  #422 (line in Coconut source)
    """
    failureRequirePrefix :: TypeName -> GQLResult b
    """  #425 (line in Coconut source)
    return _coconut_tail_call_of(failed)(  #426 (line in Coconut source)
        f"It appears that the type {quoted(name)} was used as both input and output type, which is "  #427 (line in Coconut source)
        + "not allowed by GraphQL specifications.\n\n If you use \"InputTypeNamespace\" directive, "  #428 (line in Coconut source)
        + f"you can override the default type names for {quoted(name)} to solve this problem.")  #429 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_both)  #422 (line in Coconut source)


@_coconut_tco  #433 (line in Coconut source)
def _implementing(nodes: _coconut.typing.Sequence[_Node], tp: TypeDefinition) -> TypeDefinition:  #433 (line in Coconut source)
    """
    insertImplements :: Map TypeName [TypeName] -> TypeDefinition c CONST -> TypeDefinition c CONST
    """  #436 (line in Coconut source)
    _coconut_case_match_to_8 = tp.typeContent  #437 (line in Coconut source)
    _coconut_case_match_check_8 = False  # type: _coconut.bool  #438 (line in Coconut source)
    if TYPE_CHECKING:  #438 (line in Coconut source)
        _coconut_match_set_name_implements = _coconut.unmatched  #438 (line in Coconut source)
        _coconut_match_set_name_fields = _coconut.unmatched  #438 (line in Coconut source)
        implements = _coconut.unmatched  #438 (line in Coconut source)
        fields = _coconut.unmatched  #438 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_8, DataObject if TYPE_CHECKING or _coconut_type(DataObject) is _coconut_type else _coconut_checkable(DataObject)):  #438 (line in Coconut source)
        _coconut_match_temp_41 = _coconut_match_fields(_coconut_case_match_to_8, DataObject, 'DataObject', 2)  # type: _coconut_matched_fields  #438 (line in Coconut source)
        if _coconut_match_temp_41 is not None:  #438 (line in Coconut source)
            _coconut_match_set_name_implements = _coconut_match_temp_41[0]  #438 (line in Coconut source)
            _coconut_match_set_name_fields = _coconut_match_temp_41[1]  #438 (line in Coconut source)
            _coconut_case_match_check_8 = True  #438 (line in Coconut source)
    if _coconut_case_match_check_8:  #438 (line in Coconut source)
        implements = _coconut_match_set_name_implements  #438 (line in Coconut source)
        fields = _coconut_match_set_name_fields  #438 (line in Coconut source)
    if _coconut_case_match_check_8 is True:  #438 (line in Coconut source)
        return _coconut_tail_call_of(tp._replace)(typeContent=DataObject([  #438 (line in Coconut source)
            *implements, *(  #439 (line in Coconut source)
                node.definition.typeName  #441 (line in Coconut source)
                for node in nodes  #442 (line in Coconut source)
                if tp.typeName in node.interfaceOf)]  #443 (line in Coconut source)
            , fields))  #445 (line in Coconut source)
    return tp  #446 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_implementing)  #433 (line in Coconut source)


@_coconut_tco  #449 (line in Coconut source)
def deriveSchema(  #449 (line in Coconut source)
    query: T.Any,  #450 (line in Coconut source)
    mutation: T.Any,  #451 (line in Coconut source)
    subscription: T.Any  #452 (line in Coconut source)
    ) -> GQLResult[Schema]:  #453 (line in Coconut source)
    """
    deriveSchema :: SCHEMA qu mu su => f (root m e qu mu su) -> GQLResult (Schema CONST)
    -- from the types of the operations, or Undefined
    """  #457 (line in Coconut source)
    _coconut_where_roots_0: _coconut.typing.Sequence[T.Any] = [query, mutation, subscription]  #467 (line in Coconut source)
    _coconut_where_places_0 = _explore([(tp, False) for tp in _coconut_where_roots_0], frozenset(), [])  #468 (line in Coconut source)
    _coconut_where_used_0 = list(  #469 (line in Coconut source)
        dict.fromkeys(  #470 (line in Coconut source)
            (x for tp, _ in _coconut_where_places_0 for x in _directive_types(tp) if x not in _standard)))  #471 (line in Coconut source)


    if TYPE_CHECKING:  #458 (line in Coconut source)
        _coconut_lambda_6 = (lambda _coconut_lambda_arg_0: ([(_node(tp, isInput)) for [tp, isInput] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #459 (line in Coconut source)
    else:  #458 (line in Coconut source)
        @_coconut_tco  #458 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #458 (line in Coconut source)
        def _coconut_lambda_6(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #458 (line in Coconut source)
            if TYPE_CHECKING:  #458 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut.unmatched  #458 (line in Coconut source)
                _coconut_match_set_name_isInput = _coconut.unmatched  #458 (line in Coconut source)
                tp = _coconut.unmatched  #459 (line in Coconut source)
                isInput = _coconut.unmatched  #459 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #459 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #458 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #458 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((tp, isInput))', _coconut_match_args, _coconut_match_kwargs)  #458 (line in Coconut source)
            _coconut_match_temp_42 = _coconut_match_args[0]  #458 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_42, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_42, _coconut.list) or _coconut.isinstance(_coconut_match_temp_42, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_42, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_42) == 2)):  #458 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((tp, isInput))', _coconut_match_args, _coconut_match_kwargs)  #458 (line in Coconut source)
            _coconut_match_set_name_tp = _coconut_match_temp_42[0]  #458 (line in Coconut source)
            _coconut_match_set_name_isInput = _coconut_match_temp_42[1]  #458 (line in Coconut source)
            if _coconut_match_kwargs:  #458 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((tp, isInput))', _coconut_match_args, _coconut_match_kwargs)  #458 (line in Coconut source)
            tp = _coconut_match_set_name_tp  #458 (line in Coconut source)
            isInput = _coconut_match_set_name_isInput  #458 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_42, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_42, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_42, _coconut.str_like_types)):  #458 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((tp, isInput))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #458 (line in Coconut source)
            return _coconut_tail_call_of(_node)(tp, isInput)  #459 (line in Coconut source)

    return _coconut_tail_call_of(each((((lambda _coconut_lambda_arg_0: ([(_node(tp, isInput)) for [tp, isInput] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_6)), _coconut_where_places_0)  #459 (line in Coconut source)
        .__bind__(lambda nodes: _schema(_coconut_where_roots_0, list(flatten(nodes))))  #460 (line in Coconut source)
        .__bind__)(lambda schema: (  #461 (line in Coconut source)
            each(_directive_definition, _coconut_where_used_0)  #462 (line in Coconut source)
            .__bind__(toDirectivesDefinition)  #463 (line in Coconut source)
            .__fmap__(lambda found: schema._replace(directiveDefinitions=found))))  #464 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(deriveSchema)  #449 (line in Coconut source)


@_coconut_tco  #476 (line in Coconut source)
def _schema(roots: _coconut.typing.Sequence[T.Any], nodes: _coconut.typing.Sequence[_Node]) -> GQLResult[Schema]:  #476 (line in Coconut source)
    return _coconut_tail_call_of(_without_collisions(nodes).__bind__)(lambda types: each(_coconut_partial(_root, nodes), roots).__bind__(  #477 (line in Coconut source)
        lambda operations: defineSchemaWith([  #478 (line in Coconut source)
            _implementing(nodes, tp) for tp in [*types, *_variants(types, nodes)]]  #479 (line in Coconut source)
        , *operations)))  #480 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_schema)  #476 (line in Coconut source)


def _variants(types: _coconut.typing.Sequence[TypeDefinition], nodes: _coconut.typing.Sequence[_Node]) -> _coconut.typing.Sequence[TypeDefinition]:  #484 (line in Coconut source)
    """The types that constructors are, once each."""  #485 (line in Coconut source)
    return list({  #486 (line in Coconut source)
            tp.typeName: tp for node in nodes for tp in node.variants if tp not in types  #488 (line in Coconut source)
        }.values())  #489 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_variants)  #484 (line in Coconut source)


@_coconut_tco  #493 (line in Coconut source)
def _root(nodes: _coconut.typing.Sequence[_Node], tp: T.Any) -> GQLResult[Maybe[TypeDefinition]]:  #493 (line in Coconut source)
    """
    deriveRoot :: GQLType a => f a -> GQLResult (TypeDefinition OBJECT CONST)
    """  #496 (line in Coconut source)
    _coconut_case_match_to_9 = next((node.definition for node in nodes if node.key == canonical(tp)), None)  #497 (line in Coconut source)
    _coconut_case_match_check_9 = False  # type: _coconut.bool  #498 (line in Coconut source)
    if TYPE_CHECKING:  #498 (line in Coconut source)
        _coconut_case_match_to_9_orig = _coconut_case_match_to_9  #498 (line in Coconut source)
    if _coconut_case_match_to_9 is None:  #498 (line in Coconut source)
        _coconut_case_match_check_9 = True  #498 (line in Coconut source)
    if _coconut_case_match_check_9 is True:  #498 (line in Coconut source)
        return _coconut_tail_call_of(Success)(nothing)  #498 (line in Coconut source)
    if _coconut_case_match_check_9 is False:  #499 (line in Coconut source)
        if TYPE_CHECKING:  #499 (line in Coconut source)
            _coconut_case_match_to_9 = _coconut_case_match_to_9_orig  #503 (line in Coconut source)
            _coconut_match_set_name_found = _coconut.unmatched  #499 (line in Coconut source)
            _coconut_match_set_name_content = _coconut.unmatched  #499 (line in Coconut source)
            found = _coconut.unmatched  #503 (line in Coconut source)
            content = _coconut.unmatched  #503 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_9, TypeDefinition if TYPE_CHECKING or _coconut_type(TypeDefinition) is _coconut_type else _coconut_checkable(TypeDefinition)):  #499 (line in Coconut source)
            _coconut_match_set_name_found = _coconut_case_match_to_9  #499 (line in Coconut source)
            _coconut_match_temp_43 = _coconut_match_fields(_coconut_case_match_to_9, TypeDefinition, 'TypeDefinition', 2, star=True)  #499 (line in Coconut source)
            if _coconut_match_temp_43 is not None:  #499 (line in Coconut source)
                _coconut_match_set_name_content = _coconut_match_temp_43[1]  #499 (line in Coconut source)
                _coconut_match_temp_44 = _coconut_match_temp_43[1]  #499 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_44, DataObject if TYPE_CHECKING or _coconut_type(DataObject) is _coconut_type else _coconut_checkable(DataObject)):  #499 (line in Coconut source)
                    _coconut_case_match_check_9 = True  #499 (line in Coconut source)
        if _coconut_case_match_check_9:  #499 (line in Coconut source)
            found = _coconut_match_set_name_found  #499 (line in Coconut source)
            content = _coconut_match_set_name_content  #499 (line in Coconut source)
        if _coconut_case_match_check_9 and not (  #499 (line in Coconut source)
            content.objectFields):  #503 (line in Coconut source)
            _coconut_case_match_check_9 = False  #499 (line in Coconut source)

        if _coconut_case_match_check_9 is True:  #499 (line in Coconut source)
            if TYPE_CHECKING:  #499 (line in Coconut source)
                assert _coconut.isinstance(content, DataObject)  #501 (line in Coconut source)
                assert content.objectFields  #503 (line in Coconut source)
            return _coconut_tail_call_of(Success)(Just(found))  #504 (line in Coconut source)
    if TYPE_CHECKING:  #505 (line in Coconut source)
        _coconut_case_match_to_9 = _coconut_case_match_to_9_orig  #505 (line in Coconut source)
        assert _coconut_case_match_to_9 is not None  #505 (line in Coconut source)
    found = _coconut_case_match_to_9  #505 (line in Coconut source)
    return _coconut_tail_call_of(failed)(f"Type {quoted(found.typeName)} must be an Object")  #505 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_root)  #493 (line in Coconut source)


__all__ = [  #508 (line in Coconut source)
    "deriveSchema",  #509 (line in Coconut source)
    "reachable"]  #510 (line in Coconut source)
