#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x2b620349

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../../../../prelude-source/Data/Morpheus/App/Internal/Introspection.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Morpheus.App.Internal.Introspection: the fields __schema and __type, with
which a schema describes itself.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev142', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__))))))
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
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-4])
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



if TYPE_CHECKING:  #6 (line in Coconut source)
    import typing as T  #6 (line in Coconut source)
else:  #6 (line in Coconut source)
    try:  #6 (line in Coconut source)
        T = _coconut.typing  #6 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #6 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #6 (line in Coconut source)

from prelude.Control.Monad.Except import throwError  #8 (line in Coconut source)
from prelude.base.types import Just  #9 (line in Coconut source)
from prelude.base.types import Maybe  #9 (line in Coconut source)
from prelude.base.types import maybe  #9 (line in Coconut source)
from prelude.base.types import nothing  #9 (line in Coconut source)
from prelude.Data.Maybe import fromMaybe  #10 (line in Coconut source)
from prelude.Data.Morpheus.App.Internal.Resolver import Resolver  #11 (line in Coconut source)
from prelude.Data.Morpheus.App.Internal.Resolver import asks  #11 (line in Coconut source)
from prelude.Data.Morpheus.App.Internal.Resolver import getArgument  #11 (line in Coconut source)
from prelude.Data.Morpheus.App.Internal.ResolverValue import ObjectTypeResolver  #12 (line in Coconut source)
from prelude.Data.Morpheus.App.Internal.ResolverValue import ResList  #12 (line in Coconut source)
from prelude.Data.Morpheus.App.Internal.ResolverValue import ResolverEntry  #12 (line in Coconut source)
from prelude.Data.Morpheus.App.Internal.ResolverValue import ResolverValue  #12 (line in Coconut source)
from prelude.Data.Morpheus.App.Internal.ResolverValue import asResolverValue  #12 (line in Coconut source)
from prelude.Data.Morpheus.App.Internal.ResolverValue import mkNull  #12 (line in Coconut source)
from prelude.Data.Morpheus.App.Internal.ResolverValue import mkObject  #12 (line in Coconut source)
from prelude.Data.Morpheus.Internal.AST import ArgumentsDefinition  #21 (line in Coconut source)
from prelude.Data.Morpheus.Internal.AST import BaseType  #21 (line in Coconut source)
from prelude.Data.Morpheus.Internal.AST import DataEnum  #21 (line in Coconut source)
from prelude.Data.Morpheus.Internal.AST import DataInputObject  #21 (line in Coconut source)
from prelude.Data.Morpheus.Internal.AST import DataInputUnion  #21 (line in Coconut source)
from prelude.Data.Morpheus.Internal.AST import DataInterface  #21 (line in Coconut source)
from prelude.Data.Morpheus.Internal.AST import DataObject  #21 (line in Coconut source)
from prelude.Data.Morpheus.Internal.AST import DataScalar  #21 (line in Coconut source)
from prelude.Data.Morpheus.Internal.AST import DataUnion  #21 (line in Coconut source)
from prelude.Data.Morpheus.Internal.AST import DefaultInputValue  #21 (line in Coconut source)
from prelude.Data.Morpheus.Internal.AST import DirectiveDefinition  #21 (line in Coconut source)
from prelude.Data.Morpheus.Internal.AST import Directives  #21 (line in Coconut source)
from prelude.Data.Morpheus.Internal.AST import EnumValue  #21 (line in Coconut source)
from prelude.Data.Morpheus.Internal.AST import FieldContent  #21 (line in Coconut source)
from prelude.Data.Morpheus.Internal.AST import FieldDefinition  #21 (line in Coconut source)
from prelude.Data.Morpheus.Internal.AST import FieldsDefinition  #21 (line in Coconut source)
from prelude.Data.Morpheus.Internal.AST import Null  #21 (line in Coconut source)
from prelude.Data.Morpheus.Internal.AST import Scalar  #21 (line in Coconut source)
from prelude.Data.Morpheus.Internal.AST import Schema  #21 (line in Coconut source)
from prelude.Data.Morpheus.Internal.AST import TypeList  #21 (line in Coconut source)
from prelude.Data.Morpheus.Internal.AST import TypeDefinition  #21 (line in Coconut source)
from prelude.Data.Morpheus.Internal.AST import TypeWrapper  #21 (line in Coconut source)
from prelude.Data.Morpheus.Internal.AST import fieldArguments  #21 (line in Coconut source)
from prelude.Data.Morpheus.Internal.AST import isNotSystemFieldName  #21 (line in Coconut source)
from prelude.Data.Morpheus.Internal.AST import kindOf  #21 (line in Coconut source)
from prelude.Data.Morpheus.Internal.AST import lookupDeprecated  #21 (line in Coconut source)
from prelude.Data.Morpheus.Internal.AST import lookupDeprecatedReason  #21 (line in Coconut source)
from prelude.Data.Morpheus.Internal.AST import mkInputUnionFields  #21 (line in Coconut source)
from prelude.Data.Morpheus.Internal.AST import render  #21 (line in Coconut source)
from prelude.Data.Morpheus.Internal.Error import internal  #52 (line in Coconut source)
from prelude.Data.Morpheus.Internal.Error import quoted  #52 (line in Coconut source)


@_coconut_tco  #55 (line in Coconut source)
def _later(make: _coconut.typing.Callable[[], T.Any]) -> Resolver:  #55 (line in Coconut source)
    """What's only made if it was asked for."""  #56 (line in Coconut source)
    if TYPE_CHECKING:  #57 (line in Coconut source)
        _coconut_lambda_0 = (lambda _: (make()))  #57 (line in Coconut source)
    else:  #57 (line in Coconut source)
        @_coconut_tco  #57 (line in Coconut source)
        def _coconut_lambda_0(_):  #57 (line in Coconut source)
            return _coconut_tail_call_of(make)()  #57 (line in Coconut source)

    return _coconut_tail_call_of(asks)(((lambda _: (make())) if TYPE_CHECKING else _coconut_lambda_0))  #57 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_later)  #55 (line in Coconut source)


@_coconut_tco  #60 (line in Coconut source)
def _error(message: str) -> Resolver:  #60 (line in Coconut source)
    return _coconut_tail_call_of(throwError)(internal("INTROSPECTION" + message))  #60 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_error)  #60 (line in Coconut source)


@_coconut_tco  #63 (line in Coconut source)
def _find(schema: Schema, name: str, found: _coconut.typing.Callable[[TypeDefinition], T.Any]) -> T.Any:  #63 (line in Coconut source)
    return _coconut_tail_call_of(maybe)(_error(f'type "{quoted(name)}" not found!'), found, schema.lookupType(name))  #64 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_find)  #63 (line in Coconut source)


@_coconut_tco  #67 (line in Coconut source)
def _type(  #67 (line in Coconut source)
    kind: str,  #68 (line in Coconut source)
    name: Maybe[str],  #69 (line in Coconut source)
    description: Maybe[str],  #70 (line in Coconut source)
    *more: ResolverEntry  #71 (line in Coconut source)
    ) -> ResolverValue:  #72 (line in Coconut source)
    return _coconut_tail_call_of(mkObject)(  #72 (line in Coconut source)
        "__Type", [("kind", kind), ("name", name), ("description", description), *more])  #73 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_type)  #67 (line in Coconut source)


@_coconut_tco  #77 (line in Coconut source)
def _wrapped(kind: str, inner: T.Any) -> ResolverValue:  #77 (line in Coconut source)
    return _coconut_tail_call_of(mkObject)("__Type", [("kind", kind), ("ofType", inner)])  #78 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_wrapped)  #77 (line in Coconut source)


@_coconut_tco  #81 (line in Coconut source)
def renderType(schema: Schema, tp: TypeDefinition) -> ResolverValue:  #81 (line in Coconut source)
    """A type, as a __Type."""  #82 (line in Coconut source)
    _coconut_where_make_0 = _coconut_partial(_type, kindOf(tp.typeContent), Just(tp.typeName), tp.typeDescription)  #115 (line in Coconut source)

    @_coconut_tco  #117 (line in Coconut source)
    def _coconut_where_outputs_0(fields: FieldsDefinition) -> T.Any:  #117 (line in Coconut source)
        return _coconut_tail_call_of(_later)(  #117 (line in Coconut source)
            lambda: ResList([  #118 (line in Coconut source)
                _field(schema, x)  #119 (line in Coconut source)
                for x in fields.values()  #120 (line in Coconut source)
                if isNotSystemFieldName(x.fieldName)]))  #121 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_where_outputs_0, None, lambda: {"FieldsDefinition": lambda: FieldsDefinition, "T": lambda: T})  #117 (line in Coconut source)


    @_coconut_tco  #125 (line in Coconut source)
    def _coconut_where_inputs_0(fields: FieldsDefinition) -> T.Any:  #125 (line in Coconut source)
        return _coconut_tail_call_of(_later)(  #125 (line in Coconut source)
            lambda: ResList([  #126 (line in Coconut source)
                _input_value(schema, x)  #127 (line in Coconut source)
                for x in fields.values()  #128 (line in Coconut source)
                if isNotSystemFieldName(x.fieldName)]))  #129 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_where_inputs_0, None, lambda: {"FieldsDefinition": lambda: FieldsDefinition, "T": lambda: T})  #125 (line in Coconut source)


    _coconut_case_match_to_0 = tp.typeContent  #83 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #84 (line in Coconut source)
    if TYPE_CHECKING:  #84 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #84 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, DataScalar if TYPE_CHECKING or _coconut_type(DataScalar) is _coconut_type else _coconut_checkable(DataScalar)):  #84 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, DataScalar, 'DataScalar', 1)  # type: _coconut_matched_fields  #84 (line in Coconut source)
        if _coconut_match_temp_0 is not None:  #84 (line in Coconut source)
            _coconut_case_match_check_0 = True  #84 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #84 (line in Coconut source)
        return _coconut_tail_call_of(_coconut_where_make_0)()  #84 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #85 (line in Coconut source)
        if TYPE_CHECKING:  #85 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #85 (line in Coconut source)
            _coconut_match_set_name_tags = _coconut.unmatched  #85 (line in Coconut source)
            tags = _coconut.unmatched  #85 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, DataEnum if TYPE_CHECKING or _coconut_type(DataEnum) is _coconut_type else _coconut_checkable(DataEnum)):  #85 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_match_fields(_coconut_case_match_to_0, DataEnum, 'DataEnum', 1)  # type: _coconut_matched_fields  #85 (line in Coconut source)
            if _coconut_match_temp_1 is not None:  #85 (line in Coconut source)
                _coconut_match_set_name_tags = _coconut_match_temp_1[0]  #85 (line in Coconut source)
                _coconut_case_match_check_0 = True  #85 (line in Coconut source)
        if _coconut_case_match_check_0:  #85 (line in Coconut source)
            tags = _coconut_match_set_name_tags  #85 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #85 (line in Coconut source)
            return _coconut_tail_call_of(_coconut_where_make_0)(("enumValues", ResList(list(map(_enum_value, tags)))))  #85 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #86 (line in Coconut source)
        if TYPE_CHECKING:  #86 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #86 (line in Coconut source)
            _coconut_match_set_name_fields = _coconut.unmatched  #86 (line in Coconut source)
            _coconut_case_fields_0 = _coconut.unmatched  #86 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, DataInputObject if TYPE_CHECKING or _coconut_type(DataInputObject) is _coconut_type else _coconut_checkable(DataInputObject)):  #86 (line in Coconut source)
            _coconut_match_temp_2 = _coconut_match_fields(_coconut_case_match_to_0, DataInputObject, 'DataInputObject', 1)  # type: _coconut_matched_fields  #86 (line in Coconut source)
            if _coconut_match_temp_2 is not None:  #86 (line in Coconut source)
                _coconut_match_set_name_fields = _coconut_match_temp_2[0]  #86 (line in Coconut source)
                _coconut_case_match_check_0 = True  #86 (line in Coconut source)
        if _coconut_case_match_check_0:  #86 (line in Coconut source)
            _coconut_case_fields_0 = _coconut_match_set_name_fields  #86 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #86 (line in Coconut source)
            return _coconut_tail_call_of(_coconut_where_make_0)(("inputFields", _coconut_where_inputs_0(_coconut_case_fields_0)))  #86 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #87 (line in Coconut source)
        if TYPE_CHECKING:  #87 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #87 (line in Coconut source)
            _coconut_match_set_name_implements = _coconut.unmatched  #87 (line in Coconut source)
            _coconut_match_set_name_fields = _coconut.unmatched  #87 (line in Coconut source)
            implements = _coconut.unmatched  #87 (line in Coconut source)
            _coconut_case_fields_1 = _coconut.unmatched  #87 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, DataObject if TYPE_CHECKING or _coconut_type(DataObject) is _coconut_type else _coconut_checkable(DataObject)):  #87 (line in Coconut source)
            _coconut_match_temp_3 = _coconut_match_fields(_coconut_case_match_to_0, DataObject, 'DataObject', 2)  # type: _coconut_matched_fields  #87 (line in Coconut source)
            if _coconut_match_temp_3 is not None:  #87 (line in Coconut source)
                _coconut_match_set_name_implements = _coconut_match_temp_3[0]  #87 (line in Coconut source)
                _coconut_match_set_name_fields = _coconut_match_temp_3[1]  #87 (line in Coconut source)
                _coconut_case_match_check_0 = True  #87 (line in Coconut source)
        if _coconut_case_match_check_0:  #87 (line in Coconut source)
            implements = _coconut_match_set_name_implements  #87 (line in Coconut source)
            _coconut_case_fields_1 = _coconut_match_set_name_fields  #87 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #87 (line in Coconut source)
            return _coconut_tail_call_of(_coconut_where_make_0)(("fields", _coconut_where_outputs_0(_coconut_case_fields_1)),  #88 (line in Coconut source)
                ("interfaces", _later(  #89 (line in Coconut source)
                    lambda: ResList(  #90 (line in Coconut source)
                        [_find(schema, name, _coconut_partial(_interface, schema)) for name in implements]))))  #91 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #95 (line in Coconut source)
        if TYPE_CHECKING:  #95 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #95 (line in Coconut source)
            _coconut_match_set_name_members = _coconut.unmatched  #95 (line in Coconut source)
            members = _coconut.unmatched  #95 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, DataUnion if TYPE_CHECKING or _coconut_type(DataUnion) is _coconut_type else _coconut_checkable(DataUnion)):  #95 (line in Coconut source)
            _coconut_match_temp_4 = _coconut_match_fields(_coconut_case_match_to_0, DataUnion, 'DataUnion', 1)  # type: _coconut_matched_fields  #95 (line in Coconut source)
            if _coconut_match_temp_4 is not None:  #95 (line in Coconut source)
                _coconut_match_set_name_members = _coconut_match_temp_4[0]  #95 (line in Coconut source)
                _coconut_case_match_check_0 = True  #95 (line in Coconut source)
        if _coconut_case_match_check_0:  #95 (line in Coconut source)
            members = _coconut_match_set_name_members  #95 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #95 (line in Coconut source)
            return _coconut_tail_call_of(_coconut_where_make_0)(("possibleTypes", _later(  #95 (line in Coconut source)
                lambda: ResList([_find(schema, name, _coconut_partial(renderType, schema)) for name in members]))))  #96 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #98 (line in Coconut source)
        if TYPE_CHECKING:  #98 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #98 (line in Coconut source)
            _coconut_match_set_name_members = _coconut.unmatched  #98 (line in Coconut source)
            members = _coconut.unmatched  #98 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, DataInputUnion if TYPE_CHECKING or _coconut_type(DataInputUnion) is _coconut_type else _coconut_checkable(DataInputUnion)):  #98 (line in Coconut source)
            _coconut_match_temp_5 = _coconut_match_fields(_coconut_case_match_to_0, DataInputUnion, 'DataInputUnion', 1)  # type: _coconut_matched_fields  #98 (line in Coconut source)
            if _coconut_match_temp_5 is not None:  #98 (line in Coconut source)
                _coconut_match_set_name_members = _coconut_match_temp_5[0]  #98 (line in Coconut source)
                _coconut_case_match_check_0 = True  #98 (line in Coconut source)
        if _coconut_case_match_check_0:  #98 (line in Coconut source)
            members = _coconut_match_set_name_members  #98 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #98 (line in Coconut source)
            return _coconut_tail_call_of(_type)(  #98 (line in Coconut source)
                "INPUT_OBJECT",  #99 (line in Coconut source)
                Just(tp.typeName),  #100 (line in Coconut source)
                Just(  #101 (line in Coconut source)
                    "Note! This input is an exclusive object,\n"  #102 (line in Coconut source)
                    + "i.e., the customer can provide a value for only one field."  #103 (line in Coconut source)
                    + fromMaybe("", tp.typeDescription)),  #104 (line in Coconut source)
                ("inputFields", _coconut_where_inputs_0(mkInputUnionFields(members))))  #106 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #108 (line in Coconut source)
        if TYPE_CHECKING:  #108 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #108 (line in Coconut source)
            _coconut_match_set_name_fields = _coconut.unmatched  #108 (line in Coconut source)
            _coconut_case_fields_2 = _coconut.unmatched  #108 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, DataInterface if TYPE_CHECKING or _coconut_type(DataInterface) is _coconut_type else _coconut_checkable(DataInterface)):  #108 (line in Coconut source)
            _coconut_match_temp_6 = _coconut_match_fields(_coconut_case_match_to_0, DataInterface, 'DataInterface', 1)  # type: _coconut_matched_fields  #108 (line in Coconut source)
            if _coconut_match_temp_6 is not None:  #108 (line in Coconut source)
                _coconut_match_set_name_fields = _coconut_match_temp_6[0]  #108 (line in Coconut source)
                _coconut_case_match_check_0 = True  #108 (line in Coconut source)
        if _coconut_case_match_check_0:  #108 (line in Coconut source)
            _coconut_case_fields_2 = _coconut_match_set_name_fields  #108 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #108 (line in Coconut source)
            return _coconut_tail_call_of(_coconut_where_make_0)(("fields", _coconut_where_outputs_0(_coconut_case_fields_2)),  #109 (line in Coconut source)
                ("possibleTypes", _later(lambda: ResList([  #110 (line in Coconut source)
                    renderType(schema, x) for x in schema.possibleInterfaceTypes(tp.typeName)]))))  #111 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #83 (line in Coconut source)
        if TYPE_CHECKING:  #83 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #83 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(DataScalar, 1)[0] or DataScalar) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(DataEnum, 1)[0] or DataEnum) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(DataInputObject, 1)[0] or DataInputObject) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(DataObject, 2)[0] or DataObject) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(DataUnion, 1)[0] or DataUnion) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(DataInputUnion, 1)[0] or DataInputUnion) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(DataInterface, 1)[0] or DataInterface):  #83 (line in Coconut source)
                _coconut.match_already_handled()  #83 (line in Coconut source)
            else:  #83 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_0)  #83 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #83 (line in Coconut source)

    raise _coconut_MatchError('match tp.typeContent:', _coconut_case_match_to_0)  #83 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(renderType)  #81 (line in Coconut source)


@_coconut_tco  #134 (line in Coconut source)
def _interface(schema: Schema, tp: TypeDefinition) -> T.Any:  #134 (line in Coconut source)
    if (isinstance)(tp.typeContent, DataInterface):  #136 (line in Coconut source)
        return _coconut_tail_call_of(renderType)(schema, tp)  #135 (line in Coconut source)
    return _coconut_tail_call_of(_error)(f"Type {quoted(tp.typeName)} must be an Interface!")  #137 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_interface)  #134 (line in Coconut source)


if TYPE_CHECKING:  #141 (line in Coconut source)
    @_coconut_tco  #141 (line in Coconut source)
    def _type_ref(schema: Schema, name: str, wrapper: TypeWrapper) -> T.Any:  #141 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #141 (line in Coconut source)
            if _coconut.isinstance(wrapper, _coconut.unhandled_data_type(TypeList, 2)[0] or TypeList) or _coconut.isinstance(wrapper, _coconut.unhandled_data_type(BaseType, 1)[0] or BaseType):  #141 (line in Coconut source)
                pass  #141 (line in Coconut source)
            else:  #141 (line in Coconut source)
                _coconut.match_must_be_total(wrapper)  #141 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, TypeList, 'TypeList', 2)  # type: _coconut_matched_fields  #143 (line in Coconut source)
        _coconut_case_fields_4 = _coconut_match_fields(None, TypeList, 'TypeList', 2)  # type: _coconut_matched_fields  #145 (line in Coconut source)
        _coconut_case_fields_5 = _coconut_match_fields(None, BaseType, 'BaseType', 1)  # type: _coconut_matched_fields  #147 (line in Coconut source)
        _coconut_case_fields_6 = _coconut_match_fields(None, BaseType, 'BaseType', 1)  # type: _coconut_matched_fields  #149 (line in Coconut source)
        if _coconut.isinstance(wrapper, TypeList) and _coconut.bool():  #143 (line in Coconut source)
            _coconut_case_item_0 = _coconut.data_fields_tuple(_coconut.fields_of(TypeList)(wrapper))[1]  #143 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, _coconut.bool) and _coconut_case_item_0 is True  #143 (line in Coconut source)
            _coconut_case_elem_0 = _coconut.data_fields_tuple(_coconut.fields_of(TypeList)(wrapper))[0]  #143 (line in Coconut source)
            return _wrapped("NON_NULL", _type_ref(schema, name, TypeList(_coconut_case_elem_0, False)))  #144 (line in Coconut source)
        if _coconut.isinstance(wrapper, TypeList):  #145 (line in Coconut source)
            _coconut_case_elem_1 = _coconut.data_fields_tuple(_coconut.fields_of(TypeList)(wrapper))[0]  #145 (line in Coconut source)
            return _wrapped("LIST", _later(lambda: _type_ref(schema, name, _coconut_case_elem_1)))  #146 (line in Coconut source)
        if _coconut.isinstance(wrapper, BaseType) and _coconut.bool():  #147 (line in Coconut source)
            _coconut_case_item_1 = _coconut.data_fields_tuple(_coconut.fields_of(BaseType)(wrapper))[0]  #147 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_1, _coconut.bool) and _coconut_case_item_1 is True  #147 (line in Coconut source)
            return _wrapped("NON_NULL", _type_ref(schema, name, BaseType(False)))  #148 (line in Coconut source)
        if _coconut.isinstance(wrapper, BaseType):  #149 (line in Coconut source)
            return _find(schema, name, lambda tp: _type(kindOf(tp.typeContent), Just(name), nothing))  #150 (line in Coconut source)


        raise _coconut.NotImplementedError  #141 (line in Coconut source)
else:  #141 (line in Coconut source)
    @_coconut_tco  #141 (line in Coconut source)
    @_coconut_match_params('3 schema, name, wrapper', {"schema": 'Schema', "name": 'str', "wrapper": 'TypeWrapper', "return": 'T.Any'})  #141 (line in Coconut source)
    def _type_ref(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #141 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #141 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #141 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #141 (line in Coconut source)
        if not TYPE_CHECKING:  #141 (line in Coconut source)
            _coconut_match_temp_7 = _coconut_match_temp_8 = _coconut_sentinel  #141 (line in Coconut source)
        if not _coconut_match_check_0:  #143 (line in Coconut source)
            if not TYPE_CHECKING:  #143 (line in Coconut source)
                _coconut_case_fact_0 = (_coconut.isinstance(_coconut_match_args[2], TypeList if TYPE_CHECKING or _coconut_type(TypeList) is _coconut_type else _coconut_checkable(TypeList))) if _coconut_match_args_len == 3 else False  #143 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #143 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("schema" not in _coconut_match_kwargs) and ("name" not in _coconut_match_kwargs):  #143 (line in Coconut source)
                    _coconut_match_set_name_schema = _coconut_match_args[0]  #143 (line in Coconut source)
                    _coconut_match_set_name_name = _coconut_match_args[1]  #143 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_args[2]  #143 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_9, TypeList if TYPE_CHECKING or _coconut_type(TypeList) is _coconut_type else _coconut_checkable(TypeList))):  #143 (line in Coconut source)
                        _coconut_match_temp_7 = _coconut_match_fields(_coconut_match_temp_9, TypeList, 'TypeList', 2)  # type: _coconut_matched_fields  #143 (line in Coconut source)
                        if (_coconut_match_temp_7 is not None) and (_coconut_match_temp_7[1] is True):  #143 (line in Coconut source)
                            _coconut_match_set_name_elem = _coconut_match_temp_7[0]  #143 (line in Coconut source)
                            if not _coconut_match_kwargs:  #143 (line in Coconut source)
                                _coconut_match_check_0 = True  #143 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_7 is None:  #143 (line in Coconut source)
                            _coconut_match_check_0 = None  #143 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_9, TypeList, 'TypeList', 2, ())  #143 (line in Coconut source)
                if _coconut_match_check_0:  #143 (line in Coconut source)
                    schema = _coconut_match_set_name_schema  #143 (line in Coconut source)
                    name = _coconut_match_set_name_name  #143 (line in Coconut source)
                    elem = _coconut_match_set_name_elem  #143 (line in Coconut source)

                    return _coconut_tail_call_of(_wrapped)("NON_NULL", _type_ref(schema, name, TypeList(elem, False)))  #144 (line in Coconut source)

        if not _coconut_match_check_0:  #145 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #145 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("schema" not in _coconut_match_kwargs) and ("name" not in _coconut_match_kwargs):  #145 (line in Coconut source)
                    _coconut_match_set_name_schema = _coconut_match_args[0]  #145 (line in Coconut source)
                    _coconut_match_set_name_name = _coconut_match_args[1]  #145 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_args[2]  #145 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_10, TypeList if TYPE_CHECKING or _coconut_type(TypeList) is _coconut_type else _coconut_checkable(TypeList))):  #145 (line in Coconut source)
                        _coconut_match_temp_11 = _coconut_match_fields(_coconut_match_temp_10, TypeList, 'TypeList', 2) if TYPE_CHECKING or _coconut_match_temp_7 is not _coconut_match_temp_10 else _coconut_match_temp_10  # type: _coconut_matched_fields  #145 (line in Coconut source)
                        if _coconut_match_temp_11 is not None:  #145 (line in Coconut source)
                            _coconut_match_set_name_elem = _coconut_match_temp_11[0]  #145 (line in Coconut source)
                            if not _coconut_match_kwargs:  #145 (line in Coconut source)
                                _coconut_match_check_0 = True  #145 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_11 is None:  #145 (line in Coconut source)
                            _coconut_match_check_0 = None  #145 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_10, TypeList, 'TypeList', 2, ())  #145 (line in Coconut source)
                if _coconut_match_check_0:  #145 (line in Coconut source)
                    schema = _coconut_match_set_name_schema  #145 (line in Coconut source)
                    name = _coconut_match_set_name_name  #145 (line in Coconut source)
                    elem = _coconut_match_set_name_elem  #145 (line in Coconut source)

                    return _coconut_tail_call_of(_wrapped)("LIST", _later(lambda: _type_ref(schema, name, elem)))  #146 (line in Coconut source)

        if not _coconut_match_check_0:  #147 (line in Coconut source)
            if not TYPE_CHECKING:  #147 (line in Coconut source)
                _coconut_case_fact_1 = (_coconut.isinstance(_coconut_match_args[2], BaseType if TYPE_CHECKING or _coconut_type(BaseType) is _coconut_type else _coconut_checkable(BaseType))) if _coconut_match_args_len == 3 else False  #147 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_1:  #147 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("schema" not in _coconut_match_kwargs) and ("name" not in _coconut_match_kwargs):  #147 (line in Coconut source)
                    _coconut_match_set_name_schema = _coconut_match_args[0]  #147 (line in Coconut source)
                    _coconut_match_set_name_name = _coconut_match_args[1]  #147 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_args[2]  #147 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_12, BaseType if TYPE_CHECKING or _coconut_type(BaseType) is _coconut_type else _coconut_checkable(BaseType))):  #147 (line in Coconut source)
                        _coconut_match_temp_8 = _coconut_match_fields(_coconut_match_temp_12, BaseType, 'BaseType', 1)  # type: _coconut_matched_fields  #147 (line in Coconut source)
                        if (_coconut_match_temp_8 is not None) and (_coconut_match_temp_8[0] is True):  #147 (line in Coconut source)
                            if not _coconut_match_kwargs:  #147 (line in Coconut source)
                                _coconut_match_check_0 = True  #147 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_8 is None:  #147 (line in Coconut source)
                            _coconut_match_check_0 = None  #147 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_12, BaseType, 'BaseType', 1, ())  #147 (line in Coconut source)
                if _coconut_match_check_0:  #147 (line in Coconut source)
                    schema = _coconut_match_set_name_schema  #147 (line in Coconut source)
                    name = _coconut_match_set_name_name  #147 (line in Coconut source)

                    return _coconut_tail_call_of(_wrapped)("NON_NULL", _type_ref(schema, name, BaseType(False)))  #148 (line in Coconut source)

        if not _coconut_match_check_0:  #149 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_1:  #149 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("schema" not in _coconut_match_kwargs) and ("name" not in _coconut_match_kwargs):  #149 (line in Coconut source)
                    _coconut_match_set_name_schema = _coconut_match_args[0]  #149 (line in Coconut source)
                    _coconut_match_set_name_name = _coconut_match_args[1]  #149 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_args[2]  #149 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_13, BaseType if TYPE_CHECKING or _coconut_type(BaseType) is _coconut_type else _coconut_checkable(BaseType))):  #149 (line in Coconut source)
                        _coconut_match_temp_14 = _coconut_match_fields(_coconut_match_temp_13, BaseType, 'BaseType', 1) if TYPE_CHECKING or _coconut_match_temp_8 is not _coconut_match_temp_13 else _coconut_match_temp_13  # type: _coconut_matched_fields  #149 (line in Coconut source)
                        if _coconut_match_temp_14 is not None:  #149 (line in Coconut source)
                            if not _coconut_match_kwargs:  #149 (line in Coconut source)
                                _coconut_match_check_0 = True  #149 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_14 is None:  #149 (line in Coconut source)
                            _coconut_match_check_0 = None  #149 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_13, BaseType, 'BaseType', 1, ())  #149 (line in Coconut source)
                if _coconut_match_check_0:  #149 (line in Coconut source)
                    schema = _coconut_match_set_name_schema  #149 (line in Coconut source)
                    name = _coconut_match_set_name_name  #149 (line in Coconut source)

                    return _coconut_tail_call_of(_find)(schema, name, lambda tp: _type(kindOf(tp.typeContent), Just(name), nothing))  #150 (line in Coconut source)



        if not _coconut_match_check_0:  #141 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _type_ref', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #141 (line in Coconut source)




@_coconut_tco  #153 (line in Coconut source)
def _field(  #153 (line in Coconut source)
    schema: Schema,  #154 (line in Coconut source)
    field: FieldDefinition  #155 (line in Coconut source)
    ) -> ResolverValue:  #156 (line in Coconut source)
    return _coconut_tail_call_of(mkObject)("__Field", [  #156 (line in Coconut source)
        ("name", field.fieldName),  #157 (line in Coconut source)
        ("description", field.fieldDescription),  #158 (line in Coconut source)
        ("type", _type_ref(schema, *field.fieldType)),  #159 (line in Coconut source)
        ("args", _arguments(schema, fieldArguments(field))),  #160 (line in Coconut source)
        *_deprecated(field.fieldDirectives)])  #161 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_field)  #153 (line in Coconut source)


@_coconut_tco  #165 (line in Coconut source)
def _arguments(schema: Schema, args: ArgumentsDefinition) -> ResolverValue:  #165 (line in Coconut source)
    return _coconut_tail_call_of(ResList)([_input_value(schema, arg) for arg in args.values()])  #166 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_arguments)  #165 (line in Coconut source)


@_coconut_tco  #169 (line in Coconut source)
def _input_value(  #169 (line in Coconut source)
    schema: Schema,  #170 (line in Coconut source)
    field: FieldDefinition  #171 (line in Coconut source)
    ) -> ResolverValue:  #172 (line in Coconut source)
    return _coconut_tail_call_of(mkObject)("__InputValue", [  #172 (line in Coconut source)
        ("name", field.fieldName),  #173 (line in Coconut source)
        ("description", field.fieldDescription),  #174 (line in Coconut source)
        ("type", _type_ref(schema, *field.fieldType)),  #175 (line in Coconut source)
        ("defaultValue", _default(field.fieldContent))])  #176 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_input_value)  #169 (line in Coconut source)


if TYPE_CHECKING:  #180 (line in Coconut source)
    @_coconut_tco  #180 (line in Coconut source)
    def _default(content: Maybe[FieldContent]) -> ResolverValue:  #180 (line in Coconut source)

        _coconut_case_fields_7 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #182 (line in Coconut source)
        _coconut_case_fields_8 = _coconut_match_fields(None, DefaultInputValue, 'DefaultInputValue', 1)  # type: _coconut_matched_fields  #182 (line in Coconut source)
        _coconut_case_fields_9 = _coconut_match_fields(None, Null, 'Null', 0)  # type: _coconut_matched_fields  #182 (line in Coconut source)
        _coconut_case_fields_10 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #183 (line in Coconut source)
        _coconut_case_fields_11 = _coconut_match_fields(None, DefaultInputValue, 'DefaultInputValue', 1)  # type: _coconut_matched_fields  #183 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(Null, _coconut.typing.cast(Null, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #182 (line in Coconut source)
        if _coconut.isinstance(content, Just) and _coconut.bool():  #182 (line in Coconut source)
            _coconut_case_item_2 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(content))[0]  #182 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_2, DefaultInputValue)  #182 (line in Coconut source)
            _coconut_case_item_3 = _coconut.data_fields_tuple(_coconut.fields_of(DefaultInputValue)(_coconut_case_item_2))[0]  #182 (line in Coconut source)
            assert _coconut.is_instance(_coconut_case_item_3, _coconut_case_instance_0)  #182 (line in Coconut source)
            return mkNull  #182 (line in Coconut source)
        if _coconut.isinstance(content, Just) and _coconut.bool():  #183 (line in Coconut source)
            x = _coconut_sentinel  #183 (line in Coconut source)
            _coconut_case_item_4 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(content))[0]  #183 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_4, DefaultInputValue)  #183 (line in Coconut source)
            return asResolverValue(render(x))  #183 (line in Coconut source)
        return mkNull  #184 (line in Coconut source)


else:  #180 (line in Coconut source)
    @_coconut_tco  #180 (line in Coconut source)
    @_coconut_match_params('1 content', {"content": 'Maybe[FieldContent]', "return": 'ResolverValue'})  #180 (line in Coconut source)
    def _default(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #180 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #180 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #180 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #180 (line in Coconut source)
        if not TYPE_CHECKING:  #180 (line in Coconut source)
            _coconut_match_temp_15 = _coconut_match_temp_16 = _coconut_sentinel  #180 (line in Coconut source)
        if not _coconut_match_check_1:  #182 (line in Coconut source)
            if not TYPE_CHECKING:  #182 (line in Coconut source)
                _coconut_case_fact_2 = (_coconut.isinstance(_coconut_match_args[0], Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just))) if _coconut_match_args_len == 1 else False  #182 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_2:  #182 (line in Coconut source)
                if _coconut_match_args_len == 1:  #182 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_args[0]  #182 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_17, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just))):  #182 (line in Coconut source)
                        _coconut_match_temp_15 = _coconut_match_fields(_coconut_match_temp_17, Just, 'Just', 1)  # type: _coconut_matched_fields  #182 (line in Coconut source)
                        if _coconut_match_temp_15 is not None:  #182 (line in Coconut source)
                            _coconut_match_temp_18 = _coconut_match_temp_15[0]  #182 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_18, DefaultInputValue if TYPE_CHECKING or _coconut_type(DefaultInputValue) is _coconut_type else _coconut_checkable(DefaultInputValue)):  #182 (line in Coconut source)
                                _coconut_match_temp_16 = _coconut_match_fields(_coconut_match_temp_18, DefaultInputValue, 'DefaultInputValue', 1)  # type: _coconut_matched_fields  #182 (line in Coconut source)
                                if _coconut_match_temp_16 is not None:  #182 (line in Coconut source)
                                    _coconut_match_temp_19 = _coconut_match_temp_16[0]  #182 (line in Coconut source)
                                    if _coconut.isinstance(_coconut_match_temp_19, Null if TYPE_CHECKING or _coconut_type(Null) is _coconut_type else _coconut_checkable(Null)):  #182 (line in Coconut source)
                                        _coconut_match_temp_20 = _coconut_match_fields(_coconut_match_temp_19, Null, 'Null', 0)  # type: _coconut_matched_fields  #182 (line in Coconut source)
                                        if _coconut_match_temp_20 is not None:  #182 (line in Coconut source)
                                            if not _coconut_match_kwargs:  #182 (line in Coconut source)
                                                _coconut_match_check_1 = True  #182 (line in Coconut source)
                                        elif not TYPE_CHECKING and _coconut_match_temp_20 is None:  #182 (line in Coconut source)
                                            _coconut_match_check_1 = None  #182 (line in Coconut source)
                                            _coconut_match_left_out_1 = (_coconut_match_temp_19, Null, 'Null', 0, ())  #182 (line in Coconut source)
                                elif not TYPE_CHECKING and _coconut_match_temp_16 is None:  #182 (line in Coconut source)
                                    _coconut_match_check_1 = None  #182 (line in Coconut source)
                                    _coconut_match_left_out_1 = (_coconut_match_temp_18, DefaultInputValue, 'DefaultInputValue', 1, ())  #182 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_15 is None:  #182 (line in Coconut source)
                            _coconut_match_check_1 = None  #182 (line in Coconut source)
                            _coconut_match_left_out_1 = (_coconut_match_temp_17, Just, 'Just', 1, ())  #182 (line in Coconut source)
                if _coconut_match_check_1:  #182 (line in Coconut source)

                    return mkNull  #182 (line in Coconut source)

        if not _coconut_match_check_1:  #183 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_2:  #183 (line in Coconut source)
                if _coconut_match_args_len == 1:  #183 (line in Coconut source)
                    _coconut_match_temp_21 = _coconut_match_args[0]  #183 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_21, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just))):  #183 (line in Coconut source)
                        _coconut_match_temp_22 = _coconut_match_fields(_coconut_match_temp_21, Just, 'Just', 1) if TYPE_CHECKING or _coconut_match_temp_15 is not _coconut_match_temp_21 else _coconut_match_temp_21  # type: _coconut_matched_fields  #183 (line in Coconut source)
                        if _coconut_match_temp_22 is not None:  #183 (line in Coconut source)
                            _coconut_match_temp_23 = _coconut_match_temp_22[0]  #183 (line in Coconut source)
                            if (not TYPE_CHECKING and _coconut_match_temp_16 is _coconut_match_temp_23 or _coconut.isinstance(_coconut_match_temp_23, DefaultInputValue if TYPE_CHECKING or _coconut_type(DefaultInputValue) is _coconut_type else _coconut_checkable(DefaultInputValue))):  #183 (line in Coconut source)
                                _coconut_match_temp_24 = _coconut_match_fields(_coconut_match_temp_23, DefaultInputValue, 'DefaultInputValue', 1) if TYPE_CHECKING or _coconut_match_temp_16 is not _coconut_match_temp_23 else _coconut_match_temp_23  # type: _coconut_matched_fields  #183 (line in Coconut source)
                                if _coconut_match_temp_24 is not None:  #183 (line in Coconut source)
                                    _coconut_match_set_name_x = _coconut_match_temp_24[0]  #183 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #183 (line in Coconut source)
                                        _coconut_match_check_1 = True  #183 (line in Coconut source)
                                elif not TYPE_CHECKING and _coconut_match_temp_24 is None:  #183 (line in Coconut source)
                                    _coconut_match_check_1 = None  #183 (line in Coconut source)
                                    _coconut_match_left_out_1 = (_coconut_match_temp_23, DefaultInputValue, 'DefaultInputValue', 1, ())  #183 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_22 is None:  #183 (line in Coconut source)
                            _coconut_match_check_1 = None  #183 (line in Coconut source)
                            _coconut_match_left_out_1 = (_coconut_match_temp_21, Just, 'Just', 1, ())  #183 (line in Coconut source)
                if _coconut_match_check_1:  #183 (line in Coconut source)
                    x = _coconut_match_set_name_x  #183 (line in Coconut source)

                    return _coconut_tail_call_of(asResolverValue)(render(x))  #183 (line in Coconut source)

        if not _coconut_match_check_1:  #184 (line in Coconut source)
            if _coconut_match_args_len == 1:  #184 (line in Coconut source)
                if not _coconut_match_kwargs:  #184 (line in Coconut source)
                    _coconut_match_check_1 = True  #184 (line in Coconut source)
            if _coconut_match_check_1:  #184 (line in Coconut source)

                return mkNull  #184 (line in Coconut source)



        if not _coconut_match_check_1:  #180 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _default', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_1 is None and _coconut_match_left_out_1)  #180 (line in Coconut source)




@_coconut_tco  #187 (line in Coconut source)
def _enum_value(tag: EnumValue) -> ResolverValue:  #187 (line in Coconut source)
    return _coconut_tail_call_of(mkObject)("__EnumValue", [  #187 (line in Coconut source)
        ("name", tag.enumName),  #188 (line in Coconut source)
        ("description", tag.enumDescription),  #189 (line in Coconut source)
        *_deprecated(tag.enumDirectives)])  #190 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_enum_value)  #187 (line in Coconut source)


def _deprecated(directives: Directives) -> _coconut.typing.Sequence[ResolverEntry]:  #194 (line in Coconut source)
    _coconut_where_found_0 = lookupDeprecated(directives)  #198 (line in Coconut source)


    return [("isDeprecated", (isinstance)(_coconut_where_found_0, Just)),  #195 (line in Coconut source)
        ("deprecationReason", _coconut_where_found_0.__bind__(lookupDeprecatedReason))]  #196 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_deprecated)  #194 (line in Coconut source)


@_coconut_tco  #201 (line in Coconut source)
def _directive(  #201 (line in Coconut source)
    schema: Schema,  #202 (line in Coconut source)
    directive: DirectiveDefinition  #203 (line in Coconut source)
    ) -> ResolverValue:  #204 (line in Coconut source)
    return _coconut_tail_call_of(mkObject)("__Directive", [  #204 (line in Coconut source)
        ("name", directive.directiveDefinitionName),  #205 (line in Coconut source)
        ("description", directive.directiveDefinitionDescription),  #206 (line in Coconut source)
        ("locations", list(directive.directiveDefinitionLocations)),  #207 (line in Coconut source)
        ("args", _arguments(schema, directive.directiveDefinitionArgs))])  #208 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_directive)  #201 (line in Coconut source)


@_coconut_tco  #212 (line in Coconut source)
def renderSchema(schema: Schema) -> ResolverValue:  #212 (line in Coconut source)
    """
    resolveSchema :: MonadResolver m => Schema VALID -> m (ResolverValue m)
    """  #215 (line in Coconut source)
    return _coconut_tail_call_of(mkObject)("__Schema", [  #216 (line in Coconut source)
        ("types", _later(  #217 (line in Coconut source)
            lambda: ResList([renderType(schema, tp) for tp in schema.allTypes().values()]))),  #218 (line in Coconut source)
        ("queryType", renderType(schema, schema.query)),  #220 (line in Coconut source)
        ("mutationType", schema.mutation.__fmap__(_coconut_partial(renderType, schema))),  #221 (line in Coconut source)
        ("subscriptionType", schema.subscription.__fmap__(_coconut_partial(renderType, schema))),  #222 (line in Coconut source)
        ("directives", ResList([  #223 (line in Coconut source)
            _directive(schema, x)  #224 (line in Coconut source)
            for x in sorted(  #225 (line in Coconut source)
                schema.directiveDefinitions.values(), key=((lambda _coconut_obj: _coconut_obj.directiveDefinitionName) if TYPE_CHECKING else _coconut.operator.attrgetter("directiveDefinitionName")))]))])  #226 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(renderSchema)  #212 (line in Coconut source)


@_coconut_tco  #232 (line in Coconut source)
def _named(name: T.Any) -> Resolver:  #232 (line in Coconut source)
    _coconut_case_match_to_1 = name  #233 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #234 (line in Coconut source)
    if TYPE_CHECKING:  #234 (line in Coconut source)
        _coconut_match_set_name_text = _coconut.unmatched  #234 (line in Coconut source)
        text = _coconut.unmatched  #234 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_1, Scalar if TYPE_CHECKING or _coconut_type(Scalar) is _coconut_type else _coconut_checkable(Scalar)):  #234 (line in Coconut source)
        _coconut_match_temp_25 = _coconut_match_fields(_coconut_case_match_to_1, Scalar, 'Scalar', 1)  # type: _coconut_matched_fields  #234 (line in Coconut source)
        if _coconut_match_temp_25 is not None:  #234 (line in Coconut source)
            _coconut_match_set_name_text = _coconut_match_temp_25[0]  #234 (line in Coconut source)
            _coconut_case_match_check_1 = True  #234 (line in Coconut source)
    if _coconut_case_match_check_1:  #234 (line in Coconut source)
        text = _coconut_match_set_name_text  #234 (line in Coconut source)
    if _coconut_case_match_check_1 and not ((_coconut.isinstance)(text, str)):  #234 (line in Coconut source)
        _coconut_case_match_check_1 = False  #234 (line in Coconut source)

    if _coconut_case_match_check_1 is True:  #234 (line in Coconut source)
        if TYPE_CHECKING:  #234 (line in Coconut source)
            assert (_coconut.isinstance)(text, str)  #234 (line in Coconut source)
        return _coconut_tail_call_of(asks)(  #234 (line in Coconut source)
            lambda ctx: maybe(mkNull, _coconut_partial(renderType, ctx.schema), ctx.schema.lookupType(text)))  #235 (line in Coconut source)
    return _coconut_tail_call_of(asks)(const(mkNull))  #237 (line in Coconut source)


#: schemaAPI :: MonadResolver m => ObjectTypeResolver m
#: -- what every query can have, unless it's turned off by disableIntrospection
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_named)  #232 (line in Coconut source)


schemaAPI: ObjectTypeResolver = frozendict({  #242 (line in Coconut source)
    "__type": getArgument("name").__bind__(_named),  #243 (line in Coconut source)
    "__schema": asks(_coconut_base_compose(((lambda _coconut_obj: _coconut_obj.schema) if TYPE_CHECKING else _coconut.operator.attrgetter("schema")), (renderSchema, 0, False)))})  #244 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #242 (line in Coconut source)


__all__ = [  #248 (line in Coconut source)
    "renderSchema",  #249 (line in Coconut source)
    "renderType",  #250 (line in Coconut source)
    "schemaAPI"]  #251 (line in Coconut source)
