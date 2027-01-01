#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x171132e1

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../../../../prelude-source/Data/Morpheus/App/Internal/Resolving.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Morpheus.App.Internal.Resolving: answering an operation with resolvers.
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



if TYPE_CHECKING:  #5 (line in Coconut source)
    import typing as T  #5 (line in Coconut source)
else:  #5 (line in Coconut source)
    try:  #5 (line in Coconut source)
        T = _coconut.typing  #5 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #5 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #5 (line in Coconut source)

from prelude.base.classes import pure  #7 (line in Coconut source)
from prelude.Control.Monad.Except import throwError  #8 (line in Coconut source)
from prelude.base.types import Just  #9 (line in Coconut source)
from prelude.base.types import Maybe  #9 (line in Coconut source)
from prelude.base.types import Nothing  #9 (line in Coconut source)
from prelude.base.types import nothing  #9 (line in Coconut source)
from prelude.Data.List import nub  #10 (line in Coconut source)
from prelude.Data.Maybe import fromMaybe  #11 (line in Coconut source)
from prelude.Data.Morpheus.App.Internal.Introspection import schemaAPI  #12 (line in Coconut source)
from prelude.Data.Morpheus.App.Internal.Resolver import Resolver  #13 (line in Coconut source)
from prelude.Data.Morpheus.App.Internal.Resolver import ResolverContext  #13 (line in Coconut source)
from prelude.Data.Morpheus.App.Internal.Resolver import asResolver  #13 (line in Coconut source)
from prelude.Data.Morpheus.App.Internal.Resolver import asks  #13 (line in Coconut source)
from prelude.Data.Morpheus.App.Internal.Resolver import given  #13 (line in Coconut source)
from prelude.Data.Morpheus.App.Internal.Resolver import inSelectionField  #13 (line in Coconut source)
from prelude.Data.Morpheus.App.Internal.Resolver import liftResult  #13 (line in Coconut source)
from prelude.Data.Morpheus.App.Internal.Resolver import resolveAll  #13 (line in Coconut source)
from prelude.Data.Morpheus.App.Internal.Resolver import rootFields  #13 (line in Coconut source)
from prelude.Data.Morpheus.App.Internal.Resolver import runResolver  #13 (line in Coconut source)
from prelude.Data.Morpheus.App.Internal.Resolver import updateCurrentType  #13 (line in Coconut source)
from prelude.Data.Morpheus.App.Internal.Resolver import useCache  #13 (line in Coconut source)
from prelude.Data.Morpheus.App.Internal.ResolverValue import NamedEnumResolver  #27 (line in Coconut source)
from prelude.Data.Morpheus.App.Internal.ResolverValue import NamedNullResolver  #27 (line in Coconut source)
from prelude.Data.Morpheus.App.Internal.ResolverValue import NamedObjectResolver  #27 (line in Coconut source)
from prelude.Data.Morpheus.App.Internal.ResolverValue import NamedResolver  #27 (line in Coconut source)
from prelude.Data.Morpheus.App.Internal.ResolverValue import NamedResolverRef  #27 (line in Coconut source)
from prelude.Data.Morpheus.App.Internal.ResolverValue import NamedResolverResult  #27 (line in Coconut source)
from prelude.Data.Morpheus.App.Internal.ResolverValue import NamedResolversValue  #27 (line in Coconut source)
from prelude.Data.Morpheus.App.Internal.ResolverValue import NamedScalarResolver  #27 (line in Coconut source)
from prelude.Data.Morpheus.App.Internal.ResolverValue import NamedUnionResolver  #27 (line in Coconut source)
from prelude.Data.Morpheus.App.Internal.ResolverValue import ObjectTypeResolver  #27 (line in Coconut source)
from prelude.Data.Morpheus.App.Internal.ResolverValue import OperationResolvers  #27 (line in Coconut source)
from prelude.Data.Morpheus.App.Internal.ResolverValue import ResEnum  #27 (line in Coconut source)
from prelude.Data.Morpheus.App.Internal.ResolverValue import ResLazy  #27 (line in Coconut source)
from prelude.Data.Morpheus.App.Internal.ResolverValue import ResList  #27 (line in Coconut source)
from prelude.Data.Morpheus.App.Internal.ResolverValue import ResNull  #27 (line in Coconut source)
from prelude.Data.Morpheus.App.Internal.ResolverValue import ResObject  #27 (line in Coconut source)
from prelude.Data.Morpheus.App.Internal.ResolverValue import ResRef  #27 (line in Coconut source)
from prelude.Data.Morpheus.App.Internal.ResolverValue import ResScalar  #27 (line in Coconut source)
from prelude.Data.Morpheus.App.Internal.ResolverValue import ResolverMap  #27 (line in Coconut source)
from prelude.Data.Morpheus.App.Internal.ResolverValue import ResolverValue  #27 (line in Coconut source)
from prelude.Data.Morpheus.App.Internal.ResolverValue import RootResolverValue  #27 (line in Coconut source)
from prelude.Data.Morpheus.App.Internal.ResolverValue import asResolverValue  #27 (line in Coconut source)
from prelude.Data.Morpheus.App.Internal.ResolverValue import mkUnion  #27 (line in Coconut source)
from prelude.Data.Morpheus.Internal.AST import OPERATION_MUTATION  #52 (line in Coconut source)
from prelude.Data.Morpheus.Internal.AST import OPERATION_QUERY  #52 (line in Coconut source)
from prelude.Data.Morpheus.Internal.AST import Field  #52 (line in Coconut source)
from prelude.Data.Morpheus.Internal.AST import Null  #52 (line in Coconut source)
from prelude.Data.Morpheus.Internal.AST import Object  #52 (line in Coconut source)
from prelude.Data.Morpheus.Internal.AST import Scalar  #52 (line in Coconut source)
from prelude.Data.Morpheus.Internal.AST import SelectionContent  #52 (line in Coconut source)
from prelude.Data.Morpheus.Internal.AST import SelectionField  #52 (line in Coconut source)
from prelude.Data.Morpheus.Internal.AST import SelectionSet  #52 (line in Coconut source)
from prelude.Data.Morpheus.Internal.AST import Selections  #52 (line in Coconut source)
from prelude.Data.Morpheus.Internal.AST import UnionSelection  #52 (line in Coconut source)
from prelude.Data.Morpheus.Internal.AST import Value  #52 (line in Coconut source)
from prelude.Data.Morpheus.Internal.AST import render  #52 (line in Coconut source)
from prelude.Data.Morpheus.Internal.AST import unitFieldName  #52 (line in Coconut source)
from prelude.Data.Morpheus.Internal.AST import unitTypeName  #52 (line in Coconut source)
import prelude.Data.Morpheus.Internal.AST as _AST  #57 (line in Coconut source)
from prelude.Data.Morpheus.Internal.Error import at  #58 (line in Coconut source)
from prelude.Data.Morpheus.Internal.Error import internal  #58 (line in Coconut source)
from prelude.Data.Morpheus.Internal.Error import quoted  #58 (line in Coconut source)
from prelude.Data.Morpheus.Internal.Input import Config  #59 (line in Coconut source)
from prelude.Data.Morpheus.Internal.Merging import mergeSets  #60 (line in Coconut source)
from prelude.Data.Morpheus.Internal.Result import Success  #61 (line in Coconut source)
from prelude.Data.Morpheus.Internal.Result import failed  #61 (line in Coconut source)


@_coconut_tco  #64 (line in Coconut source)
def _internal(message: str) -> Resolver:  #64 (line in Coconut source)
    return _coconut_tail_call_of(throwError)(internal(message))  #64 (line in Coconut source)


# Plain resolvers:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_internal)  #64 (line in Coconut source)


if TYPE_CHECKING:  #70 (line in Coconut source)
    @_coconut_tco  #70 (line in Coconut source)
    def resolveSelection(selection: SelectionContent, value: ResolverValue) -> Resolver:  #70 (line in Coconut source)
        """
    resolveSelection :: SelectionContent VALID -> ResolverValue m -> t m ValidValue
    -- what was asked for, of what a field was resolved to
    """  #70 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #70 (line in Coconut source)
            if _coconut.isinstance(value, _coconut.unhandled_data_type(ResLazy, 1)[0] or ResLazy) or _coconut.isinstance(value, _coconut.unhandled_data_type(ResList, 1)[0] or ResList) or _coconut.isinstance(value, _coconut.unhandled_data_type(ResEnum, 1)[0] or ResEnum) or _coconut.isinstance(value, _coconut.unhandled_data_type(ResNull, 0)[0] or ResNull) or _coconut.isinstance(value, _coconut.unhandled_data_type(ResScalar, 1)[0] or ResScalar) or _coconut.isinstance(value, _coconut.unhandled_data_type(ResObject, 2)[0] or ResObject) or _coconut.isinstance(value, _coconut.unhandled_data_type(ResRef, 1)[0] or ResRef):  #70 (line in Coconut source)
                pass  #70 (line in Coconut source)
            else:  #70 (line in Coconut source)
                _coconut.match_must_be_total(value)  #70 (line in Coconut source)
        _coconut_case_fields_0 = _coconut_match_fields(None, ResLazy, 'ResLazy', 1)  # type: _coconut_matched_fields  #76 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, ResList, 'ResList', 1)  # type: _coconut_matched_fields  #77 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, SelectionField, 'SelectionField', 0)  # type: _coconut_matched_fields  #81 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, ResEnum, 'ResEnum', 1)  # type: _coconut_matched_fields  #81 (line in Coconut source)
        _coconut_case_fields_4 = _coconut_match_fields(None, ResEnum, 'ResEnum', 1)  # type: _coconut_matched_fields  #82 (line in Coconut source)
        _coconut_case_fields_5 = _coconut_match_fields(None, ResEnum, 'ResEnum', 1)  # type: _coconut_matched_fields  #85 (line in Coconut source)
        _coconut_case_fields_6 = _coconut_match_fields(None, ResNull, 'ResNull', 0)  # type: _coconut_matched_fields  #86 (line in Coconut source)
        _coconut_case_fields_7 = _coconut_match_fields(None, SelectionField, 'SelectionField', 0)  # type: _coconut_matched_fields  #87 (line in Coconut source)
        _coconut_case_fields_8 = _coconut_match_fields(None, ResScalar, 'ResScalar', 1)  # type: _coconut_matched_fields  #87 (line in Coconut source)
        _coconut_case_fields_9 = _coconut_match_fields(None, ResScalar, 'ResScalar', 1)  # type: _coconut_matched_fields  #88 (line in Coconut source)
        _coconut_case_fields_10 = _coconut_match_fields(None, ResObject, 'ResObject', 2)  # type: _coconut_matched_fields  #91 (line in Coconut source)
        _coconut_case_fields_11 = _coconut_match_fields(None, ResRef, 'ResRef', 1)  # type: _coconut_matched_fields  #93 (line in Coconut source)
        if _coconut.isinstance(value, ResLazy):  #76 (line in Coconut source)
            m = _coconut.data_fields_tuple(_coconut.fields_of(ResLazy)(value))[0]  #76 (line in Coconut source)
            return _resolved(selection, m)  #76 (line in Coconut source)
        if _coconut.isinstance(value, ResList):  #77 (line in Coconut source)
            xs = _coconut.data_fields_tuple(_coconut.fields_of(ResList)(value))[0]  #77 (line in Coconut source)
            return (resolveAll([resolveSelection(selection, asResolverValue(x)) for x in xs])  #78 (line in Coconut source)
                .__fmap__(_AST.List))  #79 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(SelectionField, _coconut.typing.cast(SelectionField, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #81 (line in Coconut source)
        if _coconut.is_instance(selection, _coconut_case_instance_0) and _coconut.isinstance(value, ResEnum):  #81 (line in Coconut source)
            _coconut_case_name_0 = _coconut.data_fields_tuple(_coconut.fields_of(ResEnum)(value))[0]  #81 (line in Coconut source)
            return given(Scalar(_coconut_case_name_0))  #81 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(UnionSelection, _coconut.typing.cast(UnionSelection, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #82 (line in Coconut source)
        if _coconut.is_instance(selection, _coconut_case_instance_1) and _coconut.isinstance(value, ResEnum):  #82 (line in Coconut source)
            _coconut_case_selection_0 = _coconut_sentinel  #82 (line in Coconut source)
            _coconut_case_name_1 = _coconut.data_fields_tuple(_coconut.fields_of(ResEnum)(value))[0]  #82 (line in Coconut source)
            return resolveSelection(  #82 (line in Coconut source)
                _coconut_case_selection_0, mkUnion(_coconut_case_name_1, [(unitFieldName, ResEnum(unitTypeName)),]))  #83 (line in Coconut source)
        if _coconut.isinstance(value, ResEnum):  #85 (line in Coconut source)
            return _internal("wrong selection on enum value")  #85 (line in Coconut source)
        _coconut_case_instance_2 = _coconut.instance_of(ResNull, _coconut.typing.cast(ResNull, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #86 (line in Coconut source)
        if _coconut.is_instance(value, _coconut_case_instance_2):  #86 (line in Coconut source)
            return given(Null())  #86 (line in Coconut source)
        _coconut_case_instance_3 = _coconut.instance_of(SelectionField, _coconut.typing.cast(SelectionField, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #87 (line in Coconut source)
        if _coconut.is_instance(selection, _coconut_case_instance_3) and _coconut.isinstance(value, ResScalar):  #87 (line in Coconut source)
            _coconut_case_x_0 = _coconut.data_fields_tuple(_coconut.fields_of(ResScalar)(value))[0]  #87 (line in Coconut source)
            return given(Scalar(_coconut_case_x_0))  #87 (line in Coconut source)
        if _coconut.isinstance(value, ResScalar):  #88 (line in Coconut source)
            return _internal(  #88 (line in Coconut source)
                "scalar resolver should only receive SelectionField")  #89 (line in Coconut source)
        if _coconut.isinstance(value, ResObject):  #91 (line in Coconut source)
            _coconut_case_selection_1 = _coconut_sentinel  #91 (line in Coconut source)
            _coconut_case_name_2 = _coconut.data_fields_tuple(_coconut.fields_of(ResObject)(value))[0]  #91 (line in Coconut source)
            fields = _coconut.data_fields_tuple(_coconut.fields_of(ResObject)(value))[1]  #91 (line in Coconut source)
            return withObject(_coconut_case_name_2, _coconut_partial(_object, fields), _coconut_case_selection_1)  #92 (line in Coconut source)
        if _coconut.isinstance(value, ResRef):  #93 (line in Coconut source)
            _coconut_case_selection_2 = _coconut_sentinel  #93 (line in Coconut source)
            ref = _coconut.data_fields_tuple(_coconut.fields_of(ResRef)(value))[0]  #93 (line in Coconut source)
            return asResolver(ref).__bind__(_coconut_partial(_resolve_ref, _coconut_case_selection_2))  #93 (line in Coconut source)


        raise _coconut.NotImplementedError  #70 (line in Coconut source)
else:  #70 (line in Coconut source)
    @_coconut_tco  #70 (line in Coconut source)
    @_coconut_match_params('2 selection, value', {"selection": 'SelectionContent', "value": 'ResolverValue', "return": 'Resolver'})  #70 (line in Coconut source)
    def resolveSelection(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #70 (line in Coconut source)
        """
    resolveSelection :: SelectionContent VALID -> ResolverValue m -> t m ValidValue
    -- what was asked for, of what a field was resolved to
    """  #70 (line in Coconut source)
        while True:  #70 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  #70 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #70 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #70 (line in Coconut source)
            if not TYPE_CHECKING:  #70 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_temp_1 = _coconut_match_temp_2 = _coconut_sentinel  #70 (line in Coconut source)
            if not _coconut_match_check_0:  #76 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("selection" not in _coconut_match_kwargs):  #76 (line in Coconut source)
                    _coconut_match_set_name_selection = _coconut_match_args[0]  #76 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_args[1]  #76 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_3, ResLazy if TYPE_CHECKING or _coconut_type(ResLazy) is _coconut_type else _coconut_checkable(ResLazy)):  #76 (line in Coconut source)
                        _coconut_match_temp_4 = _coconut_match_fields(_coconut_match_temp_3, ResLazy, 'ResLazy', 1)  # type: _coconut_matched_fields  #76 (line in Coconut source)
                        if _coconut_match_temp_4 is not None:  #76 (line in Coconut source)
                            _coconut_match_set_name_m = _coconut_match_temp_4[0]  #76 (line in Coconut source)
                            if not _coconut_match_kwargs:  #76 (line in Coconut source)
                                _coconut_match_check_0 = True  #76 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_4 is None:  #76 (line in Coconut source)
                            _coconut_match_check_0 = None  #76 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_3, ResLazy, 'ResLazy', 1, ())  #76 (line in Coconut source)
                if _coconut_match_check_0:  #76 (line in Coconut source)
                    selection = _coconut_match_set_name_selection  #76 (line in Coconut source)
                    m = _coconut_match_set_name_m  #76 (line in Coconut source)

                    return _coconut_tail_call_of(_resolved)(selection, m)  #76 (line in Coconut source)

            if not _coconut_match_check_0:  #77 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("selection" not in _coconut_match_kwargs):  #77 (line in Coconut source)
                    _coconut_match_set_name_selection = _coconut_match_args[0]  #77 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_args[1]  #77 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_5, ResList if TYPE_CHECKING or _coconut_type(ResList) is _coconut_type else _coconut_checkable(ResList)):  #77 (line in Coconut source)
                        _coconut_match_temp_6 = _coconut_match_fields(_coconut_match_temp_5, ResList, 'ResList', 1)  # type: _coconut_matched_fields  #77 (line in Coconut source)
                        if _coconut_match_temp_6 is not None:  #77 (line in Coconut source)
                            _coconut_match_set_name_xs = _coconut_match_temp_6[0]  #77 (line in Coconut source)
                            if not _coconut_match_kwargs:  #77 (line in Coconut source)
                                _coconut_match_check_0 = True  #77 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_6 is None:  #77 (line in Coconut source)
                            _coconut_match_check_0 = None  #77 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_5, ResList, 'ResList', 1, ())  #77 (line in Coconut source)
                if _coconut_match_check_0:  #77 (line in Coconut source)
                    selection = _coconut_match_set_name_selection  #77 (line in Coconut source)
                    xs = _coconut_match_set_name_xs  #77 (line in Coconut source)

                    return _coconut_tail_call_of(resolveAll([resolveSelection(selection, asResolverValue(x)) for x in xs])  #78 (line in Coconut source)
                        .__fmap__)(_AST.List)  #79 (line in Coconut source)

            if not _coconut_match_check_0:  #81 (line in Coconut source)
                if not TYPE_CHECKING:  #81 (line in Coconut source)
                    _coconut_case_fact_0 = (_coconut.isinstance(_coconut_match_args[0], SelectionField if TYPE_CHECKING or _coconut_type(SelectionField) is _coconut_type else _coconut_checkable(SelectionField))) if _coconut_match_args_len == 2 else False  #81 (line in Coconut source)
                if TYPE_CHECKING or _coconut_case_fact_0:  #81 (line in Coconut source)
                    if _coconut_match_args_len == 2:  #81 (line in Coconut source)
                        _coconut_match_temp_7 = _coconut_match_args[0]  #81 (line in Coconut source)
                        _coconut_match_temp_8 = _coconut_match_args[1]  #81 (line in Coconut source)
                        if ((not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_7, SelectionField if TYPE_CHECKING or _coconut_type(SelectionField) is _coconut_type else _coconut_checkable(SelectionField)))) and (_coconut.isinstance(_coconut_match_temp_8, ResEnum if TYPE_CHECKING or _coconut_type(ResEnum) is _coconut_type else _coconut_checkable(ResEnum))):  #81 (line in Coconut source)
                            _coconut_match_temp_1 = _coconut_match_fields(_coconut_match_temp_7, SelectionField, 'SelectionField', 0)  # type: _coconut_matched_fields  #81 (line in Coconut source)
                            _coconut_match_temp_0 = _coconut_match_fields(_coconut_match_temp_8, ResEnum, 'ResEnum', 1)  # type: _coconut_matched_fields  #81 (line in Coconut source)
                            if (_coconut_match_temp_1 is not None) and (_coconut_match_temp_0 is not None):  #81 (line in Coconut source)
                                _coconut_match_set_name_name = _coconut_match_temp_0[0]  #81 (line in Coconut source)
                                if not _coconut_match_kwargs:  #81 (line in Coconut source)
                                    _coconut_match_check_0 = True  #81 (line in Coconut source)
                            elif not TYPE_CHECKING and _coconut_match_temp_1 is None:  #81 (line in Coconut source)
                                _coconut_match_check_0 = None  #81 (line in Coconut source)
                                _coconut_match_left_out_0 = (_coconut_match_temp_7, SelectionField, 'SelectionField', 0, ())  #81 (line in Coconut source)
                    if _coconut_match_check_0:  #81 (line in Coconut source)
                        name = _coconut_match_set_name_name  #81 (line in Coconut source)

                        return _coconut_tail_call_of(given)(Scalar(name))  #81 (line in Coconut source)

            if not _coconut_match_check_0:  #82 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("selection" not in _coconut_match_kwargs):  #82 (line in Coconut source)
                    _coconut_match_set_name_selection = _coconut_match_args[0]  #82 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_args[0]  #82 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_args[1]  #82 (line in Coconut source)
                    if (_coconut.isinstance(_coconut_match_temp_9, UnionSelection if TYPE_CHECKING or _coconut_type(UnionSelection) is _coconut_type else _coconut_checkable(UnionSelection))) and ((not TYPE_CHECKING and _coconut_match_temp_0 is _coconut_match_temp_10 or _coconut.isinstance(_coconut_match_temp_10, ResEnum if TYPE_CHECKING or _coconut_type(ResEnum) is _coconut_type else _coconut_checkable(ResEnum)))):  #82 (line in Coconut source)
                        _coconut_match_temp_11 = _coconut_match_fields(_coconut_match_temp_10, ResEnum, 'ResEnum', 1) if TYPE_CHECKING or _coconut_match_temp_0 is not _coconut_match_temp_10 else _coconut_match_temp_10  # type: _coconut_matched_fields  #82 (line in Coconut source)
                        if _coconut_match_temp_11 is not None:  #82 (line in Coconut source)
                            _coconut_match_set_name_name = _coconut_match_temp_11[0]  #82 (line in Coconut source)
                            if not _coconut_match_kwargs:  #82 (line in Coconut source)
                                _coconut_match_check_0 = True  #82 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_11 is None:  #82 (line in Coconut source)
                            _coconut_match_check_0 = None  #82 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_10, ResEnum, 'ResEnum', 1, ())  #82 (line in Coconut source)
                if _coconut_match_check_0:  #82 (line in Coconut source)
                    selection = _coconut_match_set_name_selection  #82 (line in Coconut source)
                    name = _coconut_match_set_name_name  #82 (line in Coconut source)

                    try:  #82 (line in Coconut source)
                        _coconut_tre_check_0 = resolveSelection is _coconut_recursive_func_0  #82 (line in Coconut source)
                    except _coconut.NameError:  #82 (line in Coconut source)
                        _coconut_tre_check_0 = False  #82 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #82 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = (  #82 (line in Coconut source)
                            selection, mkUnion(name, [(unitFieldName, ResEnum(unitTypeName)),]),), {}  #83 (line in Coconut source)
                        continue  #82 (line in Coconut source)
                    else:  #82 (line in Coconut source)
                        return _coconut_tail_call_of(resolveSelection)(  #82 (line in Coconut source)
                            selection, mkUnion(name, [(unitFieldName, ResEnum(unitTypeName)),]))  #83 (line in Coconut source)


            if not _coconut_match_check_0:  #85 (line in Coconut source)
                if _coconut_match_args_len == 2:  #85 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_args[1]  #85 (line in Coconut source)
                    if (not TYPE_CHECKING and _coconut_match_temp_0 is _coconut_match_temp_12 or _coconut.isinstance(_coconut_match_temp_12, ResEnum if TYPE_CHECKING or _coconut_type(ResEnum) is _coconut_type else _coconut_checkable(ResEnum))):  #85 (line in Coconut source)
                        _coconut_match_temp_13 = _coconut_match_fields(_coconut_match_temp_12, ResEnum, 'ResEnum', 1) if TYPE_CHECKING or _coconut_match_temp_0 is not _coconut_match_temp_12 else _coconut_match_temp_12  # type: _coconut_matched_fields  #85 (line in Coconut source)
                        if _coconut_match_temp_13 is not None:  #85 (line in Coconut source)
                            if not _coconut_match_kwargs:  #85 (line in Coconut source)
                                _coconut_match_check_0 = True  #85 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_13 is None:  #85 (line in Coconut source)
                            _coconut_match_check_0 = None  #85 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_12, ResEnum, 'ResEnum', 1, ())  #85 (line in Coconut source)
                if _coconut_match_check_0:  #85 (line in Coconut source)

                    return _coconut_tail_call_of(_internal)("wrong selection on enum value")  #85 (line in Coconut source)

            if not _coconut_match_check_0:  #86 (line in Coconut source)
                if _coconut_match_args_len == 2:  #86 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_args[1]  #86 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_14, ResNull if TYPE_CHECKING or _coconut_type(ResNull) is _coconut_type else _coconut_checkable(ResNull)):  #86 (line in Coconut source)
                        _coconut_match_temp_15 = _coconut_match_fields(_coconut_match_temp_14, ResNull, 'ResNull', 0)  # type: _coconut_matched_fields  #86 (line in Coconut source)
                        if _coconut_match_temp_15 is not None:  #86 (line in Coconut source)
                            if not _coconut_match_kwargs:  #86 (line in Coconut source)
                                _coconut_match_check_0 = True  #86 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_15 is None:  #86 (line in Coconut source)
                            _coconut_match_check_0 = None  #86 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_14, ResNull, 'ResNull', 0, ())  #86 (line in Coconut source)
                if _coconut_match_check_0:  #86 (line in Coconut source)

                    return _coconut_tail_call_of(given)(Null())  #86 (line in Coconut source)

            if not _coconut_match_check_0:  #87 (line in Coconut source)
                if TYPE_CHECKING or _coconut_case_fact_0:  #87 (line in Coconut source)
                    if _coconut_match_args_len == 2:  #87 (line in Coconut source)
                        _coconut_match_temp_16 = _coconut_match_args[0]  #87 (line in Coconut source)
                        _coconut_match_temp_17 = _coconut_match_args[1]  #87 (line in Coconut source)
                        if ((not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_16, SelectionField if TYPE_CHECKING or _coconut_type(SelectionField) is _coconut_type else _coconut_checkable(SelectionField)))) and (_coconut.isinstance(_coconut_match_temp_17, ResScalar if TYPE_CHECKING or _coconut_type(ResScalar) is _coconut_type else _coconut_checkable(ResScalar))):  #87 (line in Coconut source)
                            _coconut_match_temp_18 = _coconut_match_fields(_coconut_match_temp_16, SelectionField, 'SelectionField', 0) if TYPE_CHECKING or _coconut_match_temp_1 is not _coconut_match_temp_16 else _coconut_match_temp_16  # type: _coconut_matched_fields  #87 (line in Coconut source)
                            _coconut_match_temp_2 = _coconut_match_fields(_coconut_match_temp_17, ResScalar, 'ResScalar', 1)  # type: _coconut_matched_fields  #87 (line in Coconut source)
                            if (_coconut_match_temp_18 is not None) and (_coconut_match_temp_2 is not None):  #87 (line in Coconut source)
                                _coconut_match_set_name_x = _coconut_match_temp_2[0]  #87 (line in Coconut source)
                                if not _coconut_match_kwargs:  #87 (line in Coconut source)
                                    _coconut_match_check_0 = True  #87 (line in Coconut source)
                            elif not TYPE_CHECKING and _coconut_match_temp_18 is None:  #87 (line in Coconut source)
                                _coconut_match_check_0 = None  #87 (line in Coconut source)
                                _coconut_match_left_out_0 = (_coconut_match_temp_16, SelectionField, 'SelectionField', 0, ())  #87 (line in Coconut source)
                    if _coconut_match_check_0:  #87 (line in Coconut source)
                        x = _coconut_match_set_name_x  #87 (line in Coconut source)

                        return _coconut_tail_call_of(given)(Scalar(x))  #87 (line in Coconut source)

            if not _coconut_match_check_0:  #88 (line in Coconut source)
                if _coconut_match_args_len == 2:  #88 (line in Coconut source)
                    _coconut_match_temp_19 = _coconut_match_args[1]  #88 (line in Coconut source)
                    if (not TYPE_CHECKING and _coconut_match_temp_2 is _coconut_match_temp_19 or _coconut.isinstance(_coconut_match_temp_19, ResScalar if TYPE_CHECKING or _coconut_type(ResScalar) is _coconut_type else _coconut_checkable(ResScalar))):  #88 (line in Coconut source)
                        _coconut_match_temp_20 = _coconut_match_fields(_coconut_match_temp_19, ResScalar, 'ResScalar', 1) if TYPE_CHECKING or _coconut_match_temp_2 is not _coconut_match_temp_19 else _coconut_match_temp_19  # type: _coconut_matched_fields  #88 (line in Coconut source)
                        if _coconut_match_temp_20 is not None:  #88 (line in Coconut source)
                            if not _coconut_match_kwargs:  #88 (line in Coconut source)
                                _coconut_match_check_0 = True  #88 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_20 is None:  #88 (line in Coconut source)
                            _coconut_match_check_0 = None  #88 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_19, ResScalar, 'ResScalar', 1, ())  #88 (line in Coconut source)
                if _coconut_match_check_0:  #88 (line in Coconut source)

                    return _coconut_tail_call_of(_internal)(  #88 (line in Coconut source)
                        "scalar resolver should only receive SelectionField")  #89 (line in Coconut source)

            if not _coconut_match_check_0:  #91 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("selection" not in _coconut_match_kwargs):  #91 (line in Coconut source)
                    _coconut_match_set_name_selection = _coconut_match_args[0]  #91 (line in Coconut source)
                    _coconut_match_temp_21 = _coconut_match_args[1]  #91 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_21, ResObject if TYPE_CHECKING or _coconut_type(ResObject) is _coconut_type else _coconut_checkable(ResObject)):  #91 (line in Coconut source)
                        _coconut_match_temp_22 = _coconut_match_fields(_coconut_match_temp_21, ResObject, 'ResObject', 2)  # type: _coconut_matched_fields  #91 (line in Coconut source)
                        if _coconut_match_temp_22 is not None:  #91 (line in Coconut source)
                            _coconut_match_set_name_name = _coconut_match_temp_22[0]  #91 (line in Coconut source)
                            _coconut_match_set_name_fields = _coconut_match_temp_22[1]  #91 (line in Coconut source)
                            if not _coconut_match_kwargs:  #91 (line in Coconut source)
                                _coconut_match_check_0 = True  #91 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_22 is None:  #91 (line in Coconut source)
                            _coconut_match_check_0 = None  #91 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_21, ResObject, 'ResObject', 2, ())  #91 (line in Coconut source)
                if _coconut_match_check_0:  #91 (line in Coconut source)
                    selection = _coconut_match_set_name_selection  #91 (line in Coconut source)
                    name = _coconut_match_set_name_name  #91 (line in Coconut source)
                    fields = _coconut_match_set_name_fields  #91 (line in Coconut source)

                    return _coconut_tail_call_of(withObject)(name, _coconut_partial(_object, fields), selection)  #92 (line in Coconut source)

            if not _coconut_match_check_0:  #93 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("selection" not in _coconut_match_kwargs):  #93 (line in Coconut source)
                    _coconut_match_set_name_selection = _coconut_match_args[0]  #93 (line in Coconut source)
                    _coconut_match_temp_23 = _coconut_match_args[1]  #93 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_23, ResRef if TYPE_CHECKING or _coconut_type(ResRef) is _coconut_type else _coconut_checkable(ResRef)):  #93 (line in Coconut source)
                        _coconut_match_temp_24 = _coconut_match_fields(_coconut_match_temp_23, ResRef, 'ResRef', 1)  # type: _coconut_matched_fields  #93 (line in Coconut source)
                        if _coconut_match_temp_24 is not None:  #93 (line in Coconut source)
                            _coconut_match_set_name_ref = _coconut_match_temp_24[0]  #93 (line in Coconut source)
                            if not _coconut_match_kwargs:  #93 (line in Coconut source)
                                _coconut_match_check_0 = True  #93 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_24 is None:  #93 (line in Coconut source)
                            _coconut_match_check_0 = None  #93 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_23, ResRef, 'ResRef', 1, ())  #93 (line in Coconut source)
                if _coconut_match_check_0:  #93 (line in Coconut source)
                    selection = _coconut_match_set_name_selection  #93 (line in Coconut source)
                    ref = _coconut_match_set_name_ref  #93 (line in Coconut source)

                    return _coconut_tail_call_of(asResolver(ref).__bind__)(_coconut_partial(_resolve_ref, selection))  #93 (line in Coconut source)



            if not _coconut_match_check_0:  #70 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def resolveSelection', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #70 (line in Coconut source)
            return None  #70 (line in Coconut source)

    _coconut_recursive_func_0 = resolveSelection  #70 (line in Coconut source)



@_coconut_tco  #96 (line in Coconut source)
def _resolved(selection: SelectionContent, m: T.Any) -> Resolver:  #96 (line in Coconut source)
    return _coconut_tail_call_of(asResolver(m).__bind__)(_coconut_base_compose(asResolverValue, (_coconut_partial(resolveSelection, selection), 0, False)))  #97 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_resolved)  #96 (line in Coconut source)


@_coconut_tco  #100 (line in Coconut source)
def withObject(  #100 (line in Coconut source)
    name: Maybe[str],  #101 (line in Coconut source)
    func: _coconut.typing.Callable[[Maybe[T.Any]], T.Any],  #102 (line in Coconut source)
    selection: SelectionContent  #103 (line in Coconut source)
    ) -> Resolver:  #104 (line in Coconut source)
    """
    withObject ::
      Maybe TypeName -> (Maybe (SelectionSet VALID) -> m value) -> SelectionContent VALID -> m value
    -- with what was asked for of an object, in which that's known to be
    """  #109 (line in Coconut source)
    return _coconut_tail_call_of(updateCurrentType)(name, _check_content(func, selection))  #110 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withObject)  #100 (line in Coconut source)


if TYPE_CHECKING:  #113 (line in Coconut source)
    @_coconut_tco  #113 (line in Coconut source)
    def _check_content(func: _coconut.typing.Callable[[Maybe[T.Any]], T.Any], selection: SelectionContent) -> T.Any:  #113 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #113 (line in Coconut source)
            if _coconut.isinstance(selection, _coconut.unhandled_data_type(SelectionSet, 1)[0] or SelectionSet) or _coconut.isinstance(selection, _coconut.unhandled_data_type(UnionSelection, 2)[0] or UnionSelection) or _coconut.isinstance(selection, _coconut.unhandled_data_type(SelectionField, 0)[0] or SelectionField):  #113 (line in Coconut source)
                pass  #113 (line in Coconut source)
            else:  #113 (line in Coconut source)
                _coconut.match_must_be_total(selection)  #113 (line in Coconut source)
        _coconut_case_fields_12 = _coconut_match_fields(None, SelectionSet, 'SelectionSet', 1)  # type: _coconut_matched_fields  #115 (line in Coconut source)
        _coconut_case_fields_13 = _coconut_match_fields(None, UnionSelection, 'UnionSelection', 2)  # type: _coconut_matched_fields  #116 (line in Coconut source)
        _coconut_case_fields_14 = _coconut_match_fields(None, SelectionField, 'SelectionField', 0)  # type: _coconut_matched_fields  #121 (line in Coconut source)
        if _coconut.isinstance(selection, SelectionSet):  #115 (line in Coconut source)
            selections = _coconut.data_fields_tuple(_coconut.fields_of(SelectionSet)(selection))[0]  #115 (line in Coconut source)
            return func(Just(selections))  #115 (line in Coconut source)
        if _coconut.isinstance(selection, UnionSelection):  #116 (line in Coconut source)
            default = _coconut.data_fields_tuple(_coconut.fields_of(UnionSelection)(selection))[0]  #116 (line in Coconut source)
            tags = _coconut.data_fields_tuple(_coconut.fields_of(UnionSelection)(selection))[1]  #116 (line in Coconut source)
            return (asks(((lambda _coconut_obj: _coconut_obj.currentType.typeName) if TYPE_CHECKING else _coconut.operator.attrgetter("currentType.typeName")))  #117 (line in Coconut source)
                .__bind__(lambda name: liftResult(_selected(default, tags.get(name))))  #118 (line in Coconut source)
                .__bind__(func))  #119 (line in Coconut source)
        _coconut_case_instance_4 = _coconut.instance_of(SelectionField, _coconut.typing.cast(SelectionField, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #121 (line in Coconut source)
        if _coconut.is_instance(selection, _coconut_case_instance_4):  #121 (line in Coconut source)
            return asks(((lambda _coconut_obj: _coconut_obj.currentSelection) if TYPE_CHECKING else _coconut.operator.attrgetter("currentSelection"))).__bind__(lambda sel: throwError(at(  #121 (line in Coconut source)
                f"Field {quoted(sel.selectionName)} of type \"\" must have a selection of subfields",  #122 (line in Coconut source)
                sel.selectionPosition)))  #123 (line in Coconut source)


        raise _coconut.NotImplementedError  #113 (line in Coconut source)
else:  #113 (line in Coconut source)
    @_coconut_tco  #113 (line in Coconut source)
    @_coconut_match_params('2 func, selection', {"func": '_coconut.typing.Callable[[Maybe[T.Any]], T.Any]', "selection": 'SelectionContent', "return": 'T.Any'})  #113 (line in Coconut source)
    def _check_content(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #113 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #113 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #113 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #113 (line in Coconut source)
        if not _coconut_match_check_1:  #115 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("func" not in _coconut_match_kwargs):  #115 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_args[0]  #115 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_args[1]  #115 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_25, SelectionSet if TYPE_CHECKING or _coconut_type(SelectionSet) is _coconut_type else _coconut_checkable(SelectionSet)):  #115 (line in Coconut source)
                    _coconut_match_temp_26 = _coconut_match_fields(_coconut_match_temp_25, SelectionSet, 'SelectionSet', 1)  # type: _coconut_matched_fields  #115 (line in Coconut source)
                    if _coconut_match_temp_26 is not None:  #115 (line in Coconut source)
                        _coconut_match_set_name_selections = _coconut_match_temp_26[0]  #115 (line in Coconut source)
                        if not _coconut_match_kwargs:  #115 (line in Coconut source)
                            _coconut_match_check_1 = True  #115 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_26 is None:  #115 (line in Coconut source)
                        _coconut_match_check_1 = None  #115 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_25, SelectionSet, 'SelectionSet', 1, ())  #115 (line in Coconut source)
            if _coconut_match_check_1:  #115 (line in Coconut source)
                func = _coconut_match_set_name_func  #115 (line in Coconut source)
                selections = _coconut_match_set_name_selections  #115 (line in Coconut source)

                return _coconut_tail_call_of(func)(Just(selections))  #115 (line in Coconut source)

        if not _coconut_match_check_1:  #116 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("func" not in _coconut_match_kwargs):  #116 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_args[0]  #116 (line in Coconut source)
                _coconut_match_temp_27 = _coconut_match_args[1]  #116 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_27, UnionSelection if TYPE_CHECKING or _coconut_type(UnionSelection) is _coconut_type else _coconut_checkable(UnionSelection)):  #116 (line in Coconut source)
                    _coconut_match_temp_28 = _coconut_match_fields(_coconut_match_temp_27, UnionSelection, 'UnionSelection', 2)  # type: _coconut_matched_fields  #116 (line in Coconut source)
                    if _coconut_match_temp_28 is not None:  #116 (line in Coconut source)
                        _coconut_match_set_name_default = _coconut_match_temp_28[0]  #116 (line in Coconut source)
                        _coconut_match_set_name_tags = _coconut_match_temp_28[1]  #116 (line in Coconut source)
                        if not _coconut_match_kwargs:  #116 (line in Coconut source)
                            _coconut_match_check_1 = True  #116 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_28 is None:  #116 (line in Coconut source)
                        _coconut_match_check_1 = None  #116 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_27, UnionSelection, 'UnionSelection', 2, ())  #116 (line in Coconut source)
            if _coconut_match_check_1:  #116 (line in Coconut source)
                func = _coconut_match_set_name_func  #116 (line in Coconut source)
                default = _coconut_match_set_name_default  #116 (line in Coconut source)
                tags = _coconut_match_set_name_tags  #116 (line in Coconut source)

                return _coconut_tail_call_of(asks(((lambda _coconut_obj: _coconut_obj.currentType.typeName) if TYPE_CHECKING else _coconut.operator.attrgetter("currentType.typeName")))  #117 (line in Coconut source)
                    .__bind__(lambda name: liftResult(_selected(default, tags.get(name))))  #118 (line in Coconut source)
                    .__bind__)(func)  #119 (line in Coconut source)

        if not _coconut_match_check_1:  #121 (line in Coconut source)
            if _coconut_match_args_len == 2:  #121 (line in Coconut source)
                _coconut_match_temp_29 = _coconut_match_args[1]  #121 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_29, SelectionField if TYPE_CHECKING or _coconut_type(SelectionField) is _coconut_type else _coconut_checkable(SelectionField)):  #121 (line in Coconut source)
                    _coconut_match_temp_30 = _coconut_match_fields(_coconut_match_temp_29, SelectionField, 'SelectionField', 0)  # type: _coconut_matched_fields  #121 (line in Coconut source)
                    if _coconut_match_temp_30 is not None:  #121 (line in Coconut source)
                        if not _coconut_match_kwargs:  #121 (line in Coconut source)
                            _coconut_match_check_1 = True  #121 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_30 is None:  #121 (line in Coconut source)
                        _coconut_match_check_1 = None  #121 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_29, SelectionField, 'SelectionField', 0, ())  #121 (line in Coconut source)
            if _coconut_match_check_1:  #121 (line in Coconut source)

                return _coconut_tail_call_of(asks(((lambda _coconut_obj: _coconut_obj.currentSelection) if TYPE_CHECKING else _coconut.operator.attrgetter("currentSelection"))).__bind__)(lambda sel: throwError(at(  #121 (line in Coconut source)
                    f"Field {quoted(sel.selectionName)} of type \"\" must have a selection of subfields",  #122 (line in Coconut source)
                    sel.selectionPosition)))  #123 (line in Coconut source)



        if not _coconut_match_check_1:  #113 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _check_content', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_1 is None and _coconut_match_left_out_1)  #113 (line in Coconut source)




if TYPE_CHECKING:  #127 (line in Coconut source)
    @_coconut_tco  #127 (line in Coconut source)
    def _selected(default: Maybe[Selections], tag: _coconut.typing.Optional[_AST.UnionTag]) -> T.Any:  #127 (line in Coconut source)
        """What a union's or an interface's fragments ask for, of an object of one type."""  #127 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_2() -> None:  #127 (line in Coconut source)
            if tag is None:  #127 (line in Coconut source)
                pass  #127 (line in Coconut source)
            else:  #127 (line in Coconut source)
                _coconut.match_unhandled(tag)  #127 (line in Coconut source)
                if _coconut.isinstance(default, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(default, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #127 (line in Coconut source)
                    pass  #127 (line in Coconut source)
                else:  #127 (line in Coconut source)
                    _coconut.match_must_be_total(default)  #127 (line in Coconut source)
        _coconut_case_fields_15 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #131 (line in Coconut source)
        _coconut_case_fields_16 = _coconut_match_fields(None, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #132 (line in Coconut source)
        if tag is None:  #130 (line in Coconut source)
            return Success(default)  #130 (line in Coconut source)
        if _coconut.isinstance(default, Just):  #131 (line in Coconut source)
            xs = _coconut.data_fields_tuple(_coconut.fields_of(Just)(default))[0]  #131 (line in Coconut source)
            return mergeSets([xs, tag.unionTagSelection]).__fmap__(Just)  #131 (line in Coconut source)
        _coconut_case_instance_5 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #132 (line in Coconut source)
        if _coconut.is_instance(default, _coconut_case_instance_5):  #132 (line in Coconut source)
            return Success(Just(tag.unionTagSelection))  #132 (line in Coconut source)


        raise _coconut.NotImplementedError  #127 (line in Coconut source)
else:  #127 (line in Coconut source)
    @_coconut_tco  #127 (line in Coconut source)
    @_coconut_match_params('0 default, tag', {"default": 'Maybe[Selections]', "tag": '_coconut.typing.Optional[_AST.UnionTag]', "return": 'T.Any'})  #127 (line in Coconut source)
    def _selected(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #127 (line in Coconut source)
        """What a union's or an interface's fragments ask for, of an object of one type."""  #127 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #127 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #127 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #127 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #127 (line in Coconut source)
        if not _coconut_match_check_2:  #130 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("default" not in _coconut_match_kwargs):  #130 (line in Coconut source)
                if _coconut_match_args[1] is None:  #130 (line in Coconut source)
                    _coconut_match_set_name_default = _coconut_match_args[0]  #130 (line in Coconut source)
                    if not _coconut_match_kwargs:  #130 (line in Coconut source)
                        _coconut_match_check_2 = True  #130 (line in Coconut source)
            if _coconut_match_check_2:  #130 (line in Coconut source)
                default = _coconut_match_set_name_default  #130 (line in Coconut source)

                return _coconut_tail_call_of(Success)(default)  #130 (line in Coconut source)

        if not _coconut_match_check_2:  #131 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #131 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("tag" in _coconut_match_kwargs)):  #131 (line in Coconut source)
                _coconut_match_temp_31 = _coconut_match_args[0]  #131 (line in Coconut source)
                _coconut_match_temp_32 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("tag")  #131 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_31, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #131 (line in Coconut source)
                    _coconut_match_temp_33 = _coconut_match_fields(_coconut_match_temp_31, Just, 'Just', 1)  # type: _coconut_matched_fields  #131 (line in Coconut source)
                    _coconut_match_set_name_tag = _coconut_match_temp_32  #131 (line in Coconut source)
                    if _coconut_match_temp_33 is not None:  #131 (line in Coconut source)
                        _coconut_match_set_name_xs = _coconut_match_temp_33[0]  #131 (line in Coconut source)
                        if not _coconut_match_kwargs:  #131 (line in Coconut source)
                            _coconut_match_check_2 = True  #131 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_33 is None:  #131 (line in Coconut source)
                        _coconut_match_check_2 = None  #131 (line in Coconut source)
                        _coconut_match_left_out_2 = (_coconut_match_temp_31, Just, 'Just', 1, ())  #131 (line in Coconut source)
            if _coconut_match_check_2:  #131 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #131 (line in Coconut source)
                tag = _coconut_match_set_name_tag  #131 (line in Coconut source)

                return _coconut_tail_call_of(mergeSets([xs, tag.unionTagSelection]).__fmap__)(Just)  #131 (line in Coconut source)

        if not _coconut_match_check_2:  #132 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #132 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("tag" in _coconut_match_kwargs)):  #132 (line in Coconut source)
                _coconut_match_temp_34 = _coconut_match_args[0]  #132 (line in Coconut source)
                _coconut_match_temp_35 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("tag")  #132 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_34, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #132 (line in Coconut source)
                    _coconut_match_temp_36 = _coconut_match_fields(_coconut_match_temp_34, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #132 (line in Coconut source)
                    _coconut_match_set_name_tag = _coconut_match_temp_35  #132 (line in Coconut source)
                    if _coconut_match_temp_36 is not None:  #132 (line in Coconut source)
                        if not _coconut_match_kwargs:  #132 (line in Coconut source)
                            _coconut_match_check_2 = True  #132 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_36 is None:  #132 (line in Coconut source)
                        _coconut_match_check_2 = None  #132 (line in Coconut source)
                        _coconut_match_left_out_2 = (_coconut_match_temp_34, Nothing, 'Nothing', 0, ())  #132 (line in Coconut source)
            if _coconut_match_check_2:  #132 (line in Coconut source)
                tag = _coconut_match_set_name_tag  #132 (line in Coconut source)

                return _coconut_tail_call_of(Success)(Just(tag.unionTagSelection))  #132 (line in Coconut source)



        if not _coconut_match_check_2:  #127 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _selected', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_2 is None and _coconut_match_left_out_2)  #127 (line in Coconut source)




if TYPE_CHECKING:  #135 (line in Coconut source)
    @_coconut_tco  #135 (line in Coconut source)
    def _object(fields: ObjectTypeResolver, selections: Maybe[_coconut.typing.Sequence[Field]]) -> Resolver:  #135 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_3() -> None:  #135 (line in Coconut source)
            if _coconut.isinstance(selections, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing) or _coconut.isinstance(selections, _coconut.unhandled_data_type(Just, 1)[0] or Just):  #135 (line in Coconut source)
                pass  #135 (line in Coconut source)
            else:  #135 (line in Coconut source)
                _coconut.match_must_be_total(selections)  #135 (line in Coconut source)
        _coconut_case_fields_17 = _coconut_match_fields(None, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #137 (line in Coconut source)
        _coconut_case_fields_18 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #138 (line in Coconut source)
        _coconut_case_instance_6 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #137 (line in Coconut source)
        if _coconut.is_instance(selections, _coconut_case_instance_6):  #137 (line in Coconut source)
            return given(Object(frozendict()))  #137 (line in Coconut source)
        if _coconut.isinstance(selections, Just):  #138 (line in Coconut source)
            _coconut_case_selections_0 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(selections))[0]  #138 (line in Coconut source)
            return resolveAll([  #138 (line in Coconut source)
                inSelectionField(sel, _field(fields, sel)) for sel in  #139 (line in Coconut source)
                _coconut_case_selections_0]).__fmap__(lambda values: Object(frozendict(zip(map(((lambda _coconut_obj: _coconut_obj.key()) if TYPE_CHECKING else _coconut.operator.methodcaller("key")), _coconut_case_selections_0), values))))  #140 (line in Coconut source)


        raise _coconut.NotImplementedError  #135 (line in Coconut source)
else:  #135 (line in Coconut source)
    @_coconut_tco  #135 (line in Coconut source)
    @_coconut_match_params('2 fields, selections', {"fields": 'ObjectTypeResolver', "selections": 'Maybe[_coconut.typing.Sequence[Field]]', "return": 'Resolver'})  #135 (line in Coconut source)
    def _object(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #135 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #135 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #135 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #135 (line in Coconut source)
        if not _coconut_match_check_3:  #137 (line in Coconut source)
            if _coconut_match_args_len == 2:  #137 (line in Coconut source)
                _coconut_match_temp_37 = _coconut_match_args[1]  #137 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_37, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #137 (line in Coconut source)
                    _coconut_match_temp_38 = _coconut_match_fields(_coconut_match_temp_37, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #137 (line in Coconut source)
                    if _coconut_match_temp_38 is not None:  #137 (line in Coconut source)
                        if not _coconut_match_kwargs:  #137 (line in Coconut source)
                            _coconut_match_check_3 = True  #137 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_38 is None:  #137 (line in Coconut source)
                        _coconut_match_check_3 = None  #137 (line in Coconut source)
                        _coconut_match_left_out_3 = (_coconut_match_temp_37, Nothing, 'Nothing', 0, ())  #137 (line in Coconut source)
            if _coconut_match_check_3:  #137 (line in Coconut source)

                return _coconut_tail_call_of(given)(Object(frozendict()))  #137 (line in Coconut source)

        if not _coconut_match_check_3:  #138 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("fields" not in _coconut_match_kwargs):  #138 (line in Coconut source)
                _coconut_match_set_name_fields = _coconut_match_args[0]  #138 (line in Coconut source)
                _coconut_match_temp_39 = _coconut_match_args[1]  #138 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_39, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #138 (line in Coconut source)
                    _coconut_match_temp_40 = _coconut_match_fields(_coconut_match_temp_39, Just, 'Just', 1)  # type: _coconut_matched_fields  #138 (line in Coconut source)
                    if _coconut_match_temp_40 is not None:  #138 (line in Coconut source)
                        _coconut_match_set_name_selections = _coconut_match_temp_40[0]  #138 (line in Coconut source)
                        if not _coconut_match_kwargs:  #138 (line in Coconut source)
                            _coconut_match_check_3 = True  #138 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_40 is None:  #138 (line in Coconut source)
                        _coconut_match_check_3 = None  #138 (line in Coconut source)
                        _coconut_match_left_out_3 = (_coconut_match_temp_39, Just, 'Just', 1, ())  #138 (line in Coconut source)
            if _coconut_match_check_3:  #138 (line in Coconut source)
                fields = _coconut_match_set_name_fields  #138 (line in Coconut source)
                selections = _coconut_match_set_name_selections  #138 (line in Coconut source)

                return _coconut_tail_call_of(resolveAll([  #138 (line in Coconut source)
                    inSelectionField(sel, _field(fields, sel)) for sel in selections  #139 (line in Coconut source)
                    ]).__fmap__)(lambda values: Object(frozendict(zip(map(((lambda _coconut_obj: _coconut_obj.key()) if TYPE_CHECKING else _coconut.operator.methodcaller("key")), selections), values))))  #140 (line in Coconut source)



        if not _coconut_match_check_3:  #135 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _object', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_3 is None and _coconut_match_left_out_3)  #135 (line in Coconut source)




@_coconut_tco  #143 (line in Coconut source)
def _field(fields: ObjectTypeResolver, sel: Field) -> Resolver:  #143 (line in Coconut source)
    if sel.selectionName == "__typename":  #145 (line in Coconut source)
        return _coconut_tail_call_of(asks)(lambda ctx: Scalar(ctx.currentType.typeName))  #144 (line in Coconut source)
    return _coconut_tail_call_of(resolveSelection)(  #146 (line in Coconut source)
            sel.selectionContent, asResolverValue(fields.get(sel.selectionName)))  #147 (line in Coconut source)


# Named resolvers: a ref is found in the cache, or else with everything that
# it refers to, so that each type's resolver is called once for all of them.


#: type SelectionRef = (SelectionContent VALID, NamedResolverRef)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_field)  #143 (line in Coconut source)


if TYPE_CHECKING:  #157 (line in Coconut source)
    _SelectionRef = _coconut.TypeAliasType("_SelectionRef", '(_coconut.typing.Tuple[SelectionContent, NamedResolverRef])')  # type: _coconut.typing.TypeAlias  #157 (line in Coconut source)
else:  #157 (line in Coconut source)
    _SelectionRef = _coconut_type_alias('_SelectionRef', '(_coconut.typing.Tuple[SelectionContent, NamedResolverRef])', _coconut.globals())  #157 (line in Coconut source)



class _Batch(_coconut.NamedTuple("_Batch", [("selection", 'SelectionContent'), ("name", 'str'), ("arguments", '_coconut.typing.Sequence[Value]')])):  #160 (line in Coconut source)
    __slots__ = ()  #160 (line in Coconut source)
    _coconut_is_data = True  #160 (line in Coconut source)
    __match_args__ = ('selection', 'name', 'arguments')  #160 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #160 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #160 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #160 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #160 (line in Coconut source)
    def __eq__(self, other):  #160 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #160 (line in Coconut source)
    def __hash__(self):  #160 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #160 (line in Coconut source)
    if not TYPE_CHECKING:  #160 (line in Coconut source)
        selection: SelectionContent  #160 (line in Coconut source)
        name: str  #160 (line in Coconut source)
        arguments: _coconut.typing.Sequence[Value]  #160 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #160 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #160 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #160 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #160 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #160 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (selection, name, arguments,) = _coconut.data_field_getters(3)  #160 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #160 (line in Coconut source)

    def keys(self) -> _coconut.typing.Sequence[T.Any]:  #161 (line in Coconut source)
        return [(render(self.selection), self.name, render(arg)) for arg in self.arguments]  #162 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('selection', 'name', 'arguments'))  #162 (line in Coconut source)

if TYPE_CHECKING:  #165 (line in Coconut source)
    @_coconut_tco  #165 (line in Coconut source)
    def _resolve_ref(selection: SelectionContent, ref: NamedResolverRef) -> Resolver:  #165 (line in Coconut source)
        """
    resolveRef, and storeValue: with the value in the cache afterwards
    """  #165 (line in Coconut source)

        _coconut_case_fields_19 = _coconut_match_fields(None, NamedResolverRef, 'NamedResolverRef', 2)  # type: _coconut_matched_fields  #170 (line in Coconut source)
        if _coconut.isinstance(ref, NamedResolverRef) and _coconut.bool():  #170 (line in Coconut source)
            _coconut_case_item_0 = _coconut.data_fields_tuple(_coconut.fields_of(NamedResolverRef)(ref))[1]  #170 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_0, (_coconut.str, _coconut.bytes))  #170 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_0) == 1  #170 (line in Coconut source)
            name = _coconut.data_fields_tuple(_coconut.fields_of(NamedResolverRef)(ref))[0]  #170 (line in Coconut source)
            arg = _coconut_case_item_0[0]  # pyright: ignore[reportGeneralTypeIssues]  #170 (line in Coconut source)
            _coconut_where_batch_0 = _Batch(selection, name, [arg,])  #181 (line in Coconut source)
            _coconut_where_key_0, = _coconut_where_batch_0.keys()  #182 (line in Coconut source)
            return (useCache(lambda cache: (cache.get(_coconut_where_key_0), cache))  #171 (line in Coconut source)
                .__bind__(lambda found: _prefetch(_coconut_where_batch_0).__bind__(lambda _: _cached(_coconut_where_key_0)) if found is None else (  #172 (line in Coconut source)
                    given(found)))  #173 (line in Coconut source)
                .__bind__(lambda found: given(found) if (isinstance)(found, Value) else (  #175 (line in Coconut source)
                    resolveSelection(selection, found).__bind__(  #176 (line in Coconut source)
                        lambda value: useCache(lambda cache: (value, _with(cache, {_coconut_where_key_0: value})))))))  #177 (line in Coconut source)

        return _internal(f"expected only one resolved value for {ref!r}")  #183 (line in Coconut source)


else:  #165 (line in Coconut source)
    @_coconut_tco  #165 (line in Coconut source)
    @_coconut_match_params('0 selection, ref', {"selection": 'SelectionContent', "ref": 'NamedResolverRef', "return": 'Resolver'})  #165 (line in Coconut source)
    def _resolve_ref(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #165 (line in Coconut source)
        """
    resolveRef, and storeValue: with the value in the cache afterwards
    """  #165 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #165 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #165 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #165 (line in Coconut source)
        if not _coconut_match_check_4:  #170 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("selection" not in _coconut_match_kwargs):  #170 (line in Coconut source)
                _coconut_match_set_name_selection = _coconut_match_args[0]  #170 (line in Coconut source)
                _coconut_match_temp_41 = _coconut_match_args[1]  #170 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_41, NamedResolverRef if TYPE_CHECKING or _coconut_type(NamedResolverRef) is _coconut_type else _coconut_checkable(NamedResolverRef)):  #170 (line in Coconut source)
                    _coconut_match_temp_42 = _coconut_match_fields(_coconut_match_temp_41, NamedResolverRef, 'NamedResolverRef', 2)  # type: _coconut_matched_fields  #170 (line in Coconut source)
                    if _coconut_match_temp_42 is not None:  #170 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_42[0]  #170 (line in Coconut source)
                        _coconut_match_temp_43 = _coconut_match_temp_42[1]  #170 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_43, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_43, _coconut.list) or _coconut.isinstance(_coconut_match_temp_43, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_43, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_43) == 1):  #170 (line in Coconut source)
                            _coconut_match_set_name_arg = _coconut_match_temp_43[0]  #170 (line in Coconut source)
                            if not _coconut_match_kwargs:  #170 (line in Coconut source)
                                _coconut_match_check_4 = True  #170 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_42 is None:  #170 (line in Coconut source)
                        _coconut_match_check_4 = None  #170 (line in Coconut source)
                        _coconut_match_left_out_4 = (_coconut_match_temp_41, NamedResolverRef, 'NamedResolverRef', 2, ())  #170 (line in Coconut source)
            if _coconut_match_check_4:  #170 (line in Coconut source)
                selection = _coconut_match_set_name_selection  #170 (line in Coconut source)
                name = _coconut_match_set_name_name  #170 (line in Coconut source)
                arg = _coconut_match_set_name_arg  #170 (line in Coconut source)
                if _coconut_match_check_4 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_43, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_43, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_43, _coconut.str_like_types)):  #170 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(selection, NamedResolverRef(name, [arg]))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #170 (line in Coconut source)

                _coconut_where_batch_0 = _Batch(selection, name, [arg,])  #181 (line in Coconut source)
                _coconut_where_key_0, = _coconut_where_batch_0.keys()  #182 (line in Coconut source)
                return _coconut_tail_call_of(useCache(lambda cache: (cache.get(_coconut_where_key_0), cache))  #171 (line in Coconut source)
                    .__bind__(lambda found: _prefetch(_coconut_where_batch_0).__bind__(lambda _: _cached(_coconut_where_key_0)) if found is None else (  #172 (line in Coconut source)
                        given(found)))  #173 (line in Coconut source)
                    .__bind__)(lambda found: given(found) if (isinstance)(found, Value) else (  #175 (line in Coconut source)
                        resolveSelection(selection, found).__bind__(  #176 (line in Coconut source)
                            lambda value: useCache(lambda cache: (value, _with(cache, {_coconut_where_key_0: value}))))))  #177 (line in Coconut source)


        if not _coconut_match_check_4:  #183 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("ref" in _coconut_match_kwargs)):  #183 (line in Coconut source)
                _coconut_match_temp_44 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("ref")  #183 (line in Coconut source)
                _coconut_match_set_name_ref = _coconut_match_temp_44  #183 (line in Coconut source)
                if not _coconut_match_kwargs:  #183 (line in Coconut source)
                    _coconut_match_check_4 = True  #183 (line in Coconut source)
            if _coconut_match_check_4:  #183 (line in Coconut source)
                ref = _coconut_match_set_name_ref  #183 (line in Coconut source)

                return _coconut_tail_call_of(_internal)(f"expected only one resolved value for {ref!r}")  #183 (line in Coconut source)



        if not _coconut_match_check_4:  #165 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _resolve_ref', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_4 is None and _coconut_match_left_out_4)  #165 (line in Coconut source)




@_coconut_tco  #186 (line in Coconut source)
def _with(cache: T.Mapping[T.Any, T.Any], more: T.Mapping[T.Any, T.Any]) -> T.Any:  #186 (line in Coconut source)
    """New values replace those that are in the cache."""  #187 (line in Coconut source)
    return _coconut_tail_call_of(frozendict)({**cache, **more})  #188 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with)  #186 (line in Coconut source)


@_coconut_tco  #191 (line in Coconut source)
def _cached(key: T.Any) -> Resolver:  #191 (line in Coconut source)
    return _coconut_tail_call_of(useCache(lambda cache: (cache.get(key), cache)).__bind__)(  #192 (line in Coconut source)
        lambda found: (  #193 (line in Coconut source)
            _internal(f"cache value could not found for key {key}")  #194 (line in Coconut source)
            if found is None  #195 (line in Coconut source)
            else given(found)))  #196 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_cached)  #191 (line in Coconut source)


@_coconut_tco  #201 (line in Coconut source)
def _prefetch(batch: _Batch) -> Resolver:  #201 (line in Coconut source)
    """
    prefetch :: ResolverMonad m => BatchEntry -> ResolverMapT m ()
    -- resolves a batch, and what its results refer to
    """  #205 (line in Coconut source)
    return _coconut_tail_call_of(_run_batch(batch).__bind__)(  #206 (line in Coconut source)
        lambda found: resolveAll([scanRefs(batch.selection, x) for x in found])  #207 (line in Coconut source)
        .__fmap__(lambda refs: _batches(flatten(refs)))  #208 (line in Coconut source)
        .__bind__(lambda batches: resolveAll(map(_run_batch, batches)).__bind__(  #209 (line in Coconut source)
            lambda results: useCache(lambda cache: ((), _with(cache, {  #210 (line in Coconut source)
                key: x  #211 (line in Coconut source)
                for b, xs in zip([batch, *batches], [found, *results])  #212 (line in Coconut source)
                for key, x in zip(b.keys(), xs)}))))))  #213 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_prefetch)  #201 (line in Coconut source)


def _batches(refs: _coconut.typing.Iterable[_SelectionRef]) -> _coconut.typing.Sequence[_Batch]:  #219 (line in Coconut source)
    """
    buildBatches :: [SelectionRef] -> [BatchEntry]
    """  #222 (line in Coconut source)
    if TYPE_CHECKING:  #223 (line in Coconut source)
        _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([((render(sel), ref.resolverTypeName)) for [sel, ref] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #226 (line in Coconut source)
    else:  #223 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #223 (line in Coconut source)
        def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #223 (line in Coconut source)
            if TYPE_CHECKING:  #223 (line in Coconut source)
                _coconut_match_set_name_sel = _coconut.unmatched  #223 (line in Coconut source)
                _coconut_match_set_name_ref = _coconut.unmatched  #223 (line in Coconut source)
                sel = _coconut.unmatched  #226 (line in Coconut source)
                ref = _coconut.unmatched  #226 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #226 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #223 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #223 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((sel, ref))', _coconut_match_args, _coconut_match_kwargs)  #223 (line in Coconut source)
            _coconut_match_temp_45 = _coconut_match_args[0]  #223 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_45, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_45, _coconut.list) or _coconut.isinstance(_coconut_match_temp_45, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_45, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_45) == 2)):  #223 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((sel, ref))', _coconut_match_args, _coconut_match_kwargs)  #223 (line in Coconut source)
            _coconut_match_set_name_sel = _coconut_match_temp_45[0]  #223 (line in Coconut source)
            _coconut_match_set_name_ref = _coconut_match_temp_45[1]  #223 (line in Coconut source)
            if _coconut_match_kwargs:  #223 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((sel, ref))', _coconut_match_args, _coconut_match_kwargs)  #223 (line in Coconut source)
            sel = _coconut_match_set_name_sel  #223 (line in Coconut source)
            ref = _coconut_match_set_name_ref  #223 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_45, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_45, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_45, _coconut.str_like_types)):  #223 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((sel, ref))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #223 (line in Coconut source)
            return (render(sel), ref.resolverTypeName)  #226 (line in Coconut source)

    return [_Batch(same[0][0], name, arguments)  #224 (line in Coconut source)
        for (_, name), same in collectby(  #225 (line in Coconut source)
            (((lambda _coconut_lambda_arg_0: ([((render(sel), ref.resolverTypeName)) for [sel, ref] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0)), refs  #226 (line in Coconut source)
        ).items()  #227 (line in Coconut source)
        for arguments in [list(nub(flatten((ref.resolverArgument for _, ref in same)))),]  #228 (line in Coconut source)
        if arguments]  #229 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_batches)  #219 (line in Coconut source)


@_coconut_tco  #233 (line in Coconut source)
def _run_batch(batch: _Batch) -> Resolver:  #233 (line in Coconut source)
    return _coconut_tail_call_of(asks(_coconut_forward_compose(_coconut.operator.attrgetter("namedResolvers"), _coconut.operator.methodcaller("get", batch.name))).__bind__(  #234 (line in Coconut source)
        lambda resolver: (  #235 (line in Coconut source)
            throwError(f"resolver type {quoted(batch.name)}can't found")  #236 (line in Coconut source)
            if resolver is None  #237 (line in Coconut source)
            else asResolver(resolver.resolverFun(batch.arguments)))  #238 (line in Coconut source)
        ).__fmap__)(lambda results: list(_coconut.map(_coconut_partial(_found, batch.name), results)))  #240 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_run_batch)  #233 (line in Coconut source)


if TYPE_CHECKING:  #243 (line in Coconut source)
    @_coconut_tco  #243 (line in Coconut source)
    def _found(name: str, x: NamedResolverResult) -> ResolverValue:  #243 (line in Coconut source)
        """
    toResolverValue :: Monad m => TypeName -> NamedResolverResult m -> ResolverValue m
    """  #243 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_4() -> None:  #243 (line in Coconut source)
            if _coconut.isinstance(x, _coconut.unhandled_data_type(NamedObjectResolver, 1)[0] or NamedObjectResolver) or _coconut.isinstance(x, _coconut.unhandled_data_type(NamedUnionResolver, 1)[0] or NamedUnionResolver) or _coconut.isinstance(x, _coconut.unhandled_data_type(NamedEnumResolver, 1)[0] or NamedEnumResolver) or _coconut.isinstance(x, _coconut.unhandled_data_type(NamedScalarResolver, 1)[0] or NamedScalarResolver) or _coconut.isinstance(x, _coconut.unhandled_data_type(NamedNullResolver, 0)[0] or NamedNullResolver):  #243 (line in Coconut source)
                pass  #243 (line in Coconut source)
            else:  #243 (line in Coconut source)
                _coconut.match_must_be_total(x)  #243 (line in Coconut source)
        _coconut_case_fields_20 = _coconut_match_fields(None, NamedObjectResolver, 'NamedObjectResolver', 1)  # type: _coconut_matched_fields  #248 (line in Coconut source)
        _coconut_case_fields_21 = _coconut_match_fields(None, NamedUnionResolver, 'NamedUnionResolver', 1)  # type: _coconut_matched_fields  #249 (line in Coconut source)
        _coconut_case_fields_22 = _coconut_match_fields(None, NamedEnumResolver, 'NamedEnumResolver', 1)  # type: _coconut_matched_fields  #250 (line in Coconut source)
        _coconut_case_fields_23 = _coconut_match_fields(None, NamedScalarResolver, 'NamedScalarResolver', 1)  # type: _coconut_matched_fields  #251 (line in Coconut source)
        _coconut_case_fields_24 = _coconut_match_fields(None, NamedNullResolver, 'NamedNullResolver', 0)  # type: _coconut_matched_fields  #252 (line in Coconut source)
        if _coconut.isinstance(x, NamedObjectResolver):  #248 (line in Coconut source)
            fields = _coconut.data_fields_tuple(_coconut.fields_of(NamedObjectResolver)(x))[0]  #248 (line in Coconut source)
            return ResObject(Just(name), fields)  #248 (line in Coconut source)
        if _coconut.isinstance(x, NamedUnionResolver):  #249 (line in Coconut source)
            ref = _coconut.data_fields_tuple(_coconut.fields_of(NamedUnionResolver)(x))[0]  #249 (line in Coconut source)
            return ResRef(given(ref))  #249 (line in Coconut source)
        if _coconut.isinstance(x, NamedEnumResolver):  #250 (line in Coconut source)
            _coconut_case_x_1 = _coconut.data_fields_tuple(_coconut.fields_of(NamedEnumResolver)(x))[0]  #250 (line in Coconut source)
            return ResEnum(_coconut_case_x_1)  #250 (line in Coconut source)
        if _coconut.isinstance(x, NamedScalarResolver):  #251 (line in Coconut source)
            _coconut_case_x_2 = _coconut.data_fields_tuple(_coconut.fields_of(NamedScalarResolver)(x))[0]  #251 (line in Coconut source)
            return ResScalar(_coconut_case_x_2)  #251 (line in Coconut source)
        _coconut_case_instance_7 = _coconut.instance_of(NamedNullResolver, _coconut.typing.cast(NamedNullResolver, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #252 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_7):  #252 (line in Coconut source)
            return ResNull()  #252 (line in Coconut source)


        raise _coconut.NotImplementedError  #243 (line in Coconut source)
else:  #243 (line in Coconut source)
    @_coconut_tco  #243 (line in Coconut source)
    @_coconut_match_params('2 name, x', {"name": 'str', "x": 'NamedResolverResult', "return": 'ResolverValue'})  #243 (line in Coconut source)
    def _found(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #243 (line in Coconut source)
        """
    toResolverValue :: Monad m => TypeName -> NamedResolverResult m -> ResolverValue m
    """  #243 (line in Coconut source)

        _coconut_match_check_5 = False  # type: _coconut.bool  #243 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #243 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #243 (line in Coconut source)
        if not _coconut_match_check_5:  #248 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("name" not in _coconut_match_kwargs):  #248 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_match_args[0]  #248 (line in Coconut source)
                _coconut_match_temp_46 = _coconut_match_args[1]  #248 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_46, NamedObjectResolver if TYPE_CHECKING or _coconut_type(NamedObjectResolver) is _coconut_type else _coconut_checkable(NamedObjectResolver)):  #248 (line in Coconut source)
                    _coconut_match_temp_47 = _coconut_match_fields(_coconut_match_temp_46, NamedObjectResolver, 'NamedObjectResolver', 1)  # type: _coconut_matched_fields  #248 (line in Coconut source)
                    if _coconut_match_temp_47 is not None:  #248 (line in Coconut source)
                        _coconut_match_set_name_fields = _coconut_match_temp_47[0]  #248 (line in Coconut source)
                        if not _coconut_match_kwargs:  #248 (line in Coconut source)
                            _coconut_match_check_5 = True  #248 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_47 is None:  #248 (line in Coconut source)
                        _coconut_match_check_5 = None  #248 (line in Coconut source)
                        _coconut_match_left_out_5 = (_coconut_match_temp_46, NamedObjectResolver, 'NamedObjectResolver', 1, ())  #248 (line in Coconut source)
            if _coconut_match_check_5:  #248 (line in Coconut source)
                name = _coconut_match_set_name_name  #248 (line in Coconut source)
                fields = _coconut_match_set_name_fields  #248 (line in Coconut source)

                return _coconut_tail_call_of(ResObject)(Just(name), fields)  #248 (line in Coconut source)

        if not _coconut_match_check_5:  #249 (line in Coconut source)
            if _coconut_match_args_len == 2:  #249 (line in Coconut source)
                _coconut_match_temp_48 = _coconut_match_args[1]  #249 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_48, NamedUnionResolver if TYPE_CHECKING or _coconut_type(NamedUnionResolver) is _coconut_type else _coconut_checkable(NamedUnionResolver)):  #249 (line in Coconut source)
                    _coconut_match_temp_49 = _coconut_match_fields(_coconut_match_temp_48, NamedUnionResolver, 'NamedUnionResolver', 1)  # type: _coconut_matched_fields  #249 (line in Coconut source)
                    if _coconut_match_temp_49 is not None:  #249 (line in Coconut source)
                        _coconut_match_set_name_ref = _coconut_match_temp_49[0]  #249 (line in Coconut source)
                        if not _coconut_match_kwargs:  #249 (line in Coconut source)
                            _coconut_match_check_5 = True  #249 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_49 is None:  #249 (line in Coconut source)
                        _coconut_match_check_5 = None  #249 (line in Coconut source)
                        _coconut_match_left_out_5 = (_coconut_match_temp_48, NamedUnionResolver, 'NamedUnionResolver', 1, ())  #249 (line in Coconut source)
            if _coconut_match_check_5:  #249 (line in Coconut source)
                ref = _coconut_match_set_name_ref  #249 (line in Coconut source)

                return _coconut_tail_call_of(ResRef)(given(ref))  #249 (line in Coconut source)

        if not _coconut_match_check_5:  #250 (line in Coconut source)
            if _coconut_match_args_len == 2:  #250 (line in Coconut source)
                _coconut_match_temp_50 = _coconut_match_args[1]  #250 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_50, NamedEnumResolver if TYPE_CHECKING or _coconut_type(NamedEnumResolver) is _coconut_type else _coconut_checkable(NamedEnumResolver)):  #250 (line in Coconut source)
                    _coconut_match_temp_51 = _coconut_match_fields(_coconut_match_temp_50, NamedEnumResolver, 'NamedEnumResolver', 1)  # type: _coconut_matched_fields  #250 (line in Coconut source)
                    if _coconut_match_temp_51 is not None:  #250 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_51[0]  #250 (line in Coconut source)
                        if not _coconut_match_kwargs:  #250 (line in Coconut source)
                            _coconut_match_check_5 = True  #250 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_51 is None:  #250 (line in Coconut source)
                        _coconut_match_check_5 = None  #250 (line in Coconut source)
                        _coconut_match_left_out_5 = (_coconut_match_temp_50, NamedEnumResolver, 'NamedEnumResolver', 1, ())  #250 (line in Coconut source)
            if _coconut_match_check_5:  #250 (line in Coconut source)
                x = _coconut_match_set_name_x  #250 (line in Coconut source)

                return _coconut_tail_call_of(ResEnum)(x)  #250 (line in Coconut source)

        if not _coconut_match_check_5:  #251 (line in Coconut source)
            if _coconut_match_args_len == 2:  #251 (line in Coconut source)
                _coconut_match_temp_52 = _coconut_match_args[1]  #251 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_52, NamedScalarResolver if TYPE_CHECKING or _coconut_type(NamedScalarResolver) is _coconut_type else _coconut_checkable(NamedScalarResolver)):  #251 (line in Coconut source)
                    _coconut_match_temp_53 = _coconut_match_fields(_coconut_match_temp_52, NamedScalarResolver, 'NamedScalarResolver', 1)  # type: _coconut_matched_fields  #251 (line in Coconut source)
                    if _coconut_match_temp_53 is not None:  #251 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_53[0]  #251 (line in Coconut source)
                        if not _coconut_match_kwargs:  #251 (line in Coconut source)
                            _coconut_match_check_5 = True  #251 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_53 is None:  #251 (line in Coconut source)
                        _coconut_match_check_5 = None  #251 (line in Coconut source)
                        _coconut_match_left_out_5 = (_coconut_match_temp_52, NamedScalarResolver, 'NamedScalarResolver', 1, ())  #251 (line in Coconut source)
            if _coconut_match_check_5:  #251 (line in Coconut source)
                x = _coconut_match_set_name_x  #251 (line in Coconut source)

                return _coconut_tail_call_of(ResScalar)(x)  #251 (line in Coconut source)

        if not _coconut_match_check_5:  #252 (line in Coconut source)
            if _coconut_match_args_len == 2:  #252 (line in Coconut source)
                _coconut_match_temp_54 = _coconut_match_args[1]  #252 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_54, NamedNullResolver if TYPE_CHECKING or _coconut_type(NamedNullResolver) is _coconut_type else _coconut_checkable(NamedNullResolver)):  #252 (line in Coconut source)
                    _coconut_match_temp_55 = _coconut_match_fields(_coconut_match_temp_54, NamedNullResolver, 'NamedNullResolver', 0)  # type: _coconut_matched_fields  #252 (line in Coconut source)
                    if _coconut_match_temp_55 is not None:  #252 (line in Coconut source)
                        if not _coconut_match_kwargs:  #252 (line in Coconut source)
                            _coconut_match_check_5 = True  #252 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_55 is None:  #252 (line in Coconut source)
                        _coconut_match_check_5 = None  #252 (line in Coconut source)
                        _coconut_match_left_out_5 = (_coconut_match_temp_54, NamedNullResolver, 'NamedNullResolver', 0, ())  #252 (line in Coconut source)
            if _coconut_match_check_5:  #252 (line in Coconut source)

                return _coconut_tail_call_of(ResNull)()  #252 (line in Coconut source)



        if not _coconut_match_check_5:  #243 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _found', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_5 is None and _coconut_match_left_out_5)  #243 (line in Coconut source)




if TYPE_CHECKING:  #255 (line in Coconut source)
    @_coconut_tco  #255 (line in Coconut source)
    def scanRefs(selection: SelectionContent, value: ResolverValue) -> Resolver:  #255 (line in Coconut source)
        """
    scanRefs :: ResolverMonad m => SelectionContent VALID -> ResolverValue m -> m [SelectionRef]
    -- which others a value refers to
    """  #255 (line in Coconut source)

        _coconut_case_fields_25 = _coconut_match_fields(None, ResList, 'ResList', 1)  # type: _coconut_matched_fields  #261 (line in Coconut source)
        _coconut_case_fields_26 = _coconut_match_fields(None, ResLazy, 'ResLazy', 1)  # type: _coconut_matched_fields  #263 (line in Coconut source)
        _coconut_case_fields_27 = _coconut_match_fields(None, ResObject, 'ResObject', 2)  # type: _coconut_matched_fields  #265 (line in Coconut source)
        _coconut_case_fields_28 = _coconut_match_fields(None, ResRef, 'ResRef', 1)  # type: _coconut_matched_fields  #268 (line in Coconut source)
        if _coconut.isinstance(value, ResList):  #261 (line in Coconut source)
            xs = _coconut.data_fields_tuple(_coconut.fields_of(ResList)(value))[0]  #261 (line in Coconut source)
            return resolveAll([scanRefs(selection, asResolverValue(x)) for x in xs]).__fmap__(_flat)  #262 (line in Coconut source)
        if _coconut.isinstance(value, ResLazy):  #263 (line in Coconut source)
            m = _coconut.data_fields_tuple(_coconut.fields_of(ResLazy)(value))[0]  #263 (line in Coconut source)
            return asResolver(m).__bind__(_coconut_base_compose(asResolverValue, (_coconut_partial(scanRefs, selection), 0, False)))  #264 (line in Coconut source)
        if _coconut.isinstance(value, ResObject):  #265 (line in Coconut source)
            name = _coconut.data_fields_tuple(_coconut.fields_of(ResObject)(value))[0]  #265 (line in Coconut source)
            fields = _coconut.data_fields_tuple(_coconut.fields_of(ResObject)(value))[1]  #265 (line in Coconut source)
            return withObject(  #265 (line in Coconut source)
                name, _coconut_partial(_object_refs, fields), selection)  #266 (line in Coconut source)
        if _coconut.isinstance(value, ResRef):  #268 (line in Coconut source)
            ref = _coconut.data_fields_tuple(_coconut.fields_of(ResRef)(value))[0]  #268 (line in Coconut source)
            return asResolver(ref).__fmap__(lambda x: [(selection, x),])  #268 (line in Coconut source)
        return given([])  #269 (line in Coconut source)


else:  #255 (line in Coconut source)
    @_coconut_tco  #255 (line in Coconut source)
    @_coconut_match_params('2 selection, value', {"selection": 'SelectionContent', "value": 'ResolverValue', "return": 'Resolver'})  #255 (line in Coconut source)
    def scanRefs(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #255 (line in Coconut source)
        """
    scanRefs :: ResolverMonad m => SelectionContent VALID -> ResolverValue m -> m [SelectionRef]
    -- which others a value refers to
    """  #255 (line in Coconut source)

        _coconut_match_check_6 = False  # type: _coconut.bool  #255 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #255 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #255 (line in Coconut source)
        if not _coconut_match_check_6:  #261 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("selection" not in _coconut_match_kwargs):  #261 (line in Coconut source)
                _coconut_match_set_name_selection = _coconut_match_args[0]  #261 (line in Coconut source)
                _coconut_match_temp_56 = _coconut_match_args[1]  #261 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_56, ResList if TYPE_CHECKING or _coconut_type(ResList) is _coconut_type else _coconut_checkable(ResList)):  #261 (line in Coconut source)
                    _coconut_match_temp_57 = _coconut_match_fields(_coconut_match_temp_56, ResList, 'ResList', 1)  # type: _coconut_matched_fields  #261 (line in Coconut source)
                    if _coconut_match_temp_57 is not None:  #261 (line in Coconut source)
                        _coconut_match_set_name_xs = _coconut_match_temp_57[0]  #261 (line in Coconut source)
                        if not _coconut_match_kwargs:  #261 (line in Coconut source)
                            _coconut_match_check_6 = True  #261 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_57 is None:  #261 (line in Coconut source)
                        _coconut_match_check_6 = None  #261 (line in Coconut source)
                        _coconut_match_left_out_6 = (_coconut_match_temp_56, ResList, 'ResList', 1, ())  #261 (line in Coconut source)
            if _coconut_match_check_6:  #261 (line in Coconut source)
                selection = _coconut_match_set_name_selection  #261 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #261 (line in Coconut source)

                return _coconut_tail_call_of(resolveAll([scanRefs(selection, asResolverValue(x)) for x in xs]).__fmap__)(_flat)  #262 (line in Coconut source)

        if not _coconut_match_check_6:  #263 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("selection" not in _coconut_match_kwargs):  #263 (line in Coconut source)
                _coconut_match_set_name_selection = _coconut_match_args[0]  #263 (line in Coconut source)
                _coconut_match_temp_58 = _coconut_match_args[1]  #263 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_58, ResLazy if TYPE_CHECKING or _coconut_type(ResLazy) is _coconut_type else _coconut_checkable(ResLazy)):  #263 (line in Coconut source)
                    _coconut_match_temp_59 = _coconut_match_fields(_coconut_match_temp_58, ResLazy, 'ResLazy', 1)  # type: _coconut_matched_fields  #263 (line in Coconut source)
                    if _coconut_match_temp_59 is not None:  #263 (line in Coconut source)
                        _coconut_match_set_name_m = _coconut_match_temp_59[0]  #263 (line in Coconut source)
                        if not _coconut_match_kwargs:  #263 (line in Coconut source)
                            _coconut_match_check_6 = True  #263 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_59 is None:  #263 (line in Coconut source)
                        _coconut_match_check_6 = None  #263 (line in Coconut source)
                        _coconut_match_left_out_6 = (_coconut_match_temp_58, ResLazy, 'ResLazy', 1, ())  #263 (line in Coconut source)
            if _coconut_match_check_6:  #263 (line in Coconut source)
                selection = _coconut_match_set_name_selection  #263 (line in Coconut source)
                m = _coconut_match_set_name_m  #263 (line in Coconut source)

                return _coconut_tail_call_of(asResolver(m).__bind__)(_coconut_base_compose(asResolverValue, (_coconut_partial(scanRefs, selection), 0, False)))  #264 (line in Coconut source)

        if not _coconut_match_check_6:  #265 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("selection" not in _coconut_match_kwargs):  #265 (line in Coconut source)
                _coconut_match_set_name_selection = _coconut_match_args[0]  #265 (line in Coconut source)
                _coconut_match_temp_60 = _coconut_match_args[1]  #265 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_60, ResObject if TYPE_CHECKING or _coconut_type(ResObject) is _coconut_type else _coconut_checkable(ResObject)):  #265 (line in Coconut source)
                    _coconut_match_temp_61 = _coconut_match_fields(_coconut_match_temp_60, ResObject, 'ResObject', 2)  # type: _coconut_matched_fields  #265 (line in Coconut source)
                    if _coconut_match_temp_61 is not None:  #265 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_61[0]  #265 (line in Coconut source)
                        _coconut_match_set_name_fields = _coconut_match_temp_61[1]  #265 (line in Coconut source)
                        if not _coconut_match_kwargs:  #265 (line in Coconut source)
                            _coconut_match_check_6 = True  #265 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_61 is None:  #265 (line in Coconut source)
                        _coconut_match_check_6 = None  #265 (line in Coconut source)
                        _coconut_match_left_out_6 = (_coconut_match_temp_60, ResObject, 'ResObject', 2, ())  #265 (line in Coconut source)
            if _coconut_match_check_6:  #265 (line in Coconut source)
                selection = _coconut_match_set_name_selection  #265 (line in Coconut source)
                name = _coconut_match_set_name_name  #265 (line in Coconut source)
                fields = _coconut_match_set_name_fields  #265 (line in Coconut source)

                return _coconut_tail_call_of(withObject)(  #265 (line in Coconut source)
                    name, _coconut_partial(_object_refs, fields), selection)  #266 (line in Coconut source)

        if not _coconut_match_check_6:  #268 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("selection" not in _coconut_match_kwargs):  #268 (line in Coconut source)
                _coconut_match_set_name_selection = _coconut_match_args[0]  #268 (line in Coconut source)
                _coconut_match_temp_62 = _coconut_match_args[1]  #268 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_62, ResRef if TYPE_CHECKING or _coconut_type(ResRef) is _coconut_type else _coconut_checkable(ResRef)):  #268 (line in Coconut source)
                    _coconut_match_temp_63 = _coconut_match_fields(_coconut_match_temp_62, ResRef, 'ResRef', 1)  # type: _coconut_matched_fields  #268 (line in Coconut source)
                    if _coconut_match_temp_63 is not None:  #268 (line in Coconut source)
                        _coconut_match_set_name_ref = _coconut_match_temp_63[0]  #268 (line in Coconut source)
                        if not _coconut_match_kwargs:  #268 (line in Coconut source)
                            _coconut_match_check_6 = True  #268 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_63 is None:  #268 (line in Coconut source)
                        _coconut_match_check_6 = None  #268 (line in Coconut source)
                        _coconut_match_left_out_6 = (_coconut_match_temp_62, ResRef, 'ResRef', 1, ())  #268 (line in Coconut source)
            if _coconut_match_check_6:  #268 (line in Coconut source)
                selection = _coconut_match_set_name_selection  #268 (line in Coconut source)
                ref = _coconut_match_set_name_ref  #268 (line in Coconut source)

                return _coconut_tail_call_of(asResolver(ref).__fmap__)(lambda x: [(selection, x),])  #268 (line in Coconut source)

        if not _coconut_match_check_6:  #269 (line in Coconut source)
            if _coconut_match_args_len == 2:  #269 (line in Coconut source)
                if not _coconut_match_kwargs:  #269 (line in Coconut source)
                    _coconut_match_check_6 = True  #269 (line in Coconut source)
            if _coconut_match_check_6:  #269 (line in Coconut source)

                return _coconut_tail_call_of(given)([])  #269 (line in Coconut source)



        if not _coconut_match_check_6:  #255 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def scanRefs', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_6 is None and _coconut_match_left_out_6)  #255 (line in Coconut source)




def _flat(xs: _coconut.typing.Iterable[T.Any]) -> _coconut.typing.Sequence[T.Any]:  #272 (line in Coconut source)
    return list(flatten(xs))  #272 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_flat)  #272 (line in Coconut source)


@_coconut_tco  #275 (line in Coconut source)
def _object_refs(  #275 (line in Coconut source)
    fields: ObjectTypeResolver,  #276 (line in Coconut source)
    selections: Maybe[_coconut.typing.Sequence[Field]]  #277 (line in Coconut source)
    ) -> Resolver:  #278 (line in Coconut source)
    return _coconut_tail_call_of(resolveAll([  #278 (line in Coconut source)
        inSelectionField(sel, scanRefs(  #279 (line in Coconut source)
            sel.selectionContent, asResolverValue(fields[sel.selectionName])))  #280 (line in Coconut source)
        for sel in fromMaybe((), selections)  #282 (line in Coconut source)
        if sel.selectionName in fields  #283 (line in Coconut source)
        ]).__fmap__)(_flat)  #284 (line in Coconut source)


# Whole operations:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_object_refs)  #275 (line in Coconut source)


if TYPE_CHECKING:  #290 (line in Coconut source)
    @_coconut_tco  #290 (line in Coconut source)
    def runRootResolverValue(resolvers: RootResolverValue, ctx: ResolverContext) -> T.Any:  #290 (line in Coconut source)
        """
    runRootResolverValue ::
      Monad m => RootResolverValue e m -> ResolverContext -> ResponseStream e m (Value VALID)
    """  #290 (line in Coconut source)

        _coconut_case_fields_29 = _coconut_match_fields(None, OperationResolvers, 'OperationResolvers', 4)  # type: _coconut_matched_fields  #296 (line in Coconut source)
        _coconut_case_fields_30 = _coconut_match_fields(None, NamedResolversValue, 'NamedResolversValue', 1)  # type: _coconut_matched_fields  #314 (line in Coconut source)
        if _coconut.isinstance(resolvers, OperationResolvers):  #296 (line in Coconut source)
            query = _coconut.data_fields_tuple(_coconut.fields_of(OperationResolvers)(resolvers))[0]  #296 (line in Coconut source)
            mutation = _coconut.data_fields_tuple(_coconut.fields_of(OperationResolvers)(resolvers))[1]  #296 (line in Coconut source)
            subscription = _coconut.data_fields_tuple(_coconut.fields_of(OperationResolvers)(resolvers))[2]  #296 (line in Coconut source)
            channels = _coconut.data_fields_tuple(_coconut.fields_of(OperationResolvers)(resolvers))[3]  #296 (line in Coconut source)
            return runResolver(  #296 (line in Coconut source)
                channels,  #297 (line in Coconut source)
                rootFields(  #298 (line in Coconut source)
                    query if ctx.operation.operationType == OPERATION_QUERY  #299 (line in Coconut source)
                    else mutation if ctx.operation.operationType == OPERATION_MUTATION  #300 (line in Coconut source)
                    else subscription  #301 (line in Coconut source)
                ).__bind__(lambda fields: asks(((lambda _coconut_obj: _coconut_obj.currentType.typeName) if TYPE_CHECKING else _coconut.operator.attrgetter("currentType.typeName"))).__bind__(  #302 (line in Coconut source)
                    lambda name: resolveSelection(  #303 (line in Coconut source)
                        SelectionSet(ctx.operation.operationSelection),  #304 (line in Coconut source)
                        ResObject(Just(name), (  #305 (line in Coconut source)
                            withIntroFields(ctx.config, fields)  #306 (line in Coconut source)
                            if ctx.operation.operationType == OPERATION_QUERY  #307 (line in Coconut source)
                            else fields))))), ctx)  #308 (line in Coconut source)
        if _coconut.isinstance(resolvers, NamedResolversValue):  #315 (line in Coconut source)
            _coconut_case_resolvers_0 = _coconut.data_fields_tuple(_coconut.fields_of(NamedResolversValue)(resolvers))[0]  #315 (line in Coconut source)
            if ctx.operation.operationType == OPERATION_QUERY:  #317 (line in Coconut source)
                _coconut_where_name_0 = ctx.schema.query.typeName  #326 (line in Coconut source)
                return runResolver(  #318 (line in Coconut source)
                    nothing,  #319 (line in Coconut source)
                    resolveSelection(  #320 (line in Coconut source)
                        SelectionSet(ctx.operation.operationSelection),  #321 (line in Coconut source)
                        ResRef(given(NamedResolverRef(_coconut_where_name_0, [Scalar("ROOT"),])))),  #322 (line in Coconut source)
                    ctx._replace(namedResolvers=_with_intro(ctx.config, _coconut_where_name_0, _coconut_case_resolvers_0)))  #324 (line in Coconut source)

        return pure(  #327 (line in Coconut source)
            failed("mutation and subscription is not supported for namedResolvers"))  #328 (line in Coconut source)


else:  #290 (line in Coconut source)
    @_coconut_tco  #290 (line in Coconut source)
    @_coconut_match_params('1 resolvers, ctx', {"resolvers": 'RootResolverValue', "ctx": 'ResolverContext', "return": 'T.Any'})  #290 (line in Coconut source)
    def runRootResolverValue(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #290 (line in Coconut source)
        """
    runRootResolverValue ::
      Monad m => RootResolverValue e m -> ResolverContext -> ResponseStream e m (Value VALID)
    """  #290 (line in Coconut source)

        _coconut_match_check_7 = False  # type: _coconut.bool  #290 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #290 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #290 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #290 (line in Coconut source)
        if not _coconut_match_check_7:  #296 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #296 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("ctx" in _coconut_match_kwargs)):  #296 (line in Coconut source)
                _coconut_match_temp_64 = _coconut_match_args[0]  #296 (line in Coconut source)
                _coconut_match_temp_65 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("ctx")  #296 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_64, OperationResolvers if TYPE_CHECKING or _coconut_type(OperationResolvers) is _coconut_type else _coconut_checkable(OperationResolvers)):  #296 (line in Coconut source)
                    _coconut_match_temp_66 = _coconut_match_fields(_coconut_match_temp_64, OperationResolvers, 'OperationResolvers', 4)  # type: _coconut_matched_fields  #296 (line in Coconut source)
                    _coconut_match_set_name_ctx = _coconut_match_temp_65  #296 (line in Coconut source)
                    if _coconut_match_temp_66 is not None:  #296 (line in Coconut source)
                        _coconut_match_set_name_query = _coconut_match_temp_66[0]  #296 (line in Coconut source)
                        _coconut_match_set_name_mutation = _coconut_match_temp_66[1]  #296 (line in Coconut source)
                        _coconut_match_set_name_subscription = _coconut_match_temp_66[2]  #296 (line in Coconut source)
                        _coconut_match_set_name_channels = _coconut_match_temp_66[3]  #296 (line in Coconut source)
                        if not _coconut_match_kwargs:  #296 (line in Coconut source)
                            _coconut_match_check_7 = True  #296 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_66 is None:  #296 (line in Coconut source)
                        _coconut_match_check_7 = None  #296 (line in Coconut source)
                        _coconut_match_left_out_7 = (_coconut_match_temp_64, OperationResolvers, 'OperationResolvers', 4, ())  #296 (line in Coconut source)
            if _coconut_match_check_7:  #296 (line in Coconut source)
                query = _coconut_match_set_name_query  #296 (line in Coconut source)
                mutation = _coconut_match_set_name_mutation  #296 (line in Coconut source)
                subscription = _coconut_match_set_name_subscription  #296 (line in Coconut source)
                channels = _coconut_match_set_name_channels  #296 (line in Coconut source)
                ctx = _coconut_match_set_name_ctx  #296 (line in Coconut source)

                return _coconut_tail_call_of(runResolver)(  #296 (line in Coconut source)
                    channels,  #297 (line in Coconut source)
                    rootFields(  #298 (line in Coconut source)
                        query if ctx.operation.operationType == OPERATION_QUERY  #299 (line in Coconut source)
                        else mutation if ctx.operation.operationType == OPERATION_MUTATION  #300 (line in Coconut source)
                        else subscription  #301 (line in Coconut source)
                    ).__bind__(lambda fields: asks(((lambda _coconut_obj: _coconut_obj.currentType.typeName) if TYPE_CHECKING else _coconut.operator.attrgetter("currentType.typeName"))).__bind__(  #302 (line in Coconut source)
                        lambda name: resolveSelection(  #303 (line in Coconut source)
                            SelectionSet(ctx.operation.operationSelection),  #304 (line in Coconut source)
                            ResObject(Just(name), (  #305 (line in Coconut source)
                                withIntroFields(ctx.config, fields)  #306 (line in Coconut source)
                                if ctx.operation.operationType == OPERATION_QUERY  #307 (line in Coconut source)
                                else fields))))), ctx)  #308 (line in Coconut source)

        if not _coconut_match_check_7:  #314 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #314 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("ctx" in _coconut_match_kwargs)):  #314 (line in Coconut source)
                _coconut_match_temp_67 = _coconut_match_args[0]  #314 (line in Coconut source)
                _coconut_match_temp_68 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("ctx")  #314 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_67, NamedResolversValue if TYPE_CHECKING or _coconut_type(  #314 (line in Coconut source)
                    NamedResolversValue) is _coconut_type else _coconut_checkable(NamedResolversValue)):  #315 (line in Coconut source)
                    _coconut_match_temp_69 = _coconut_match_fields(_coconut_match_temp_67, NamedResolversValue, 'NamedResolversValue', 1)  # type: _coconut_matched_fields  #314 (line in Coconut source)
                    _coconut_match_set_name_ctx = _coconut_match_temp_68  #314 (line in Coconut source)
                    if _coconut_match_temp_69 is not None:  #314 (line in Coconut source)
                        _coconut_match_set_name_resolvers = _coconut_match_temp_69[0]  #314 (line in Coconut source)
                        if not _coconut_match_kwargs:  #314 (line in Coconut source)
                            _coconut_match_check_7 = True  #314 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_69 is None:  #314 (line in Coconut source)
                        _coconut_match_check_7 = None  #314 (line in Coconut source)
                        _coconut_match_left_out_7 = (_coconut_match_temp_67, NamedResolversValue, 'NamedResolversValue', 1, ())  #314 (line in Coconut source)
            if _coconut_match_check_7:  #314 (line in Coconut source)
                resolvers = _coconut_match_set_name_resolvers  #314 (line in Coconut source)
                ctx = _coconut_match_set_name_ctx  #314 (line in Coconut source)
                if ctx.operation.operationType == OPERATION_QUERY:  #317 (line in Coconut source)

                    _coconut_where_name_0 = ctx.schema.query.typeName  #326 (line in Coconut source)
                    return _coconut_tail_call_of(runResolver)(  #318 (line in Coconut source)
                        nothing,  #319 (line in Coconut source)
                        resolveSelection(  #320 (line in Coconut source)
                            SelectionSet(ctx.operation.operationSelection),  #321 (line in Coconut source)
                            ResRef(given(NamedResolverRef(_coconut_where_name_0, [Scalar("ROOT"),])))),  #322 (line in Coconut source)
                        ctx._replace(namedResolvers=_with_intro(ctx.config, _coconut_where_name_0, resolvers)))  #324 (line in Coconut source)

                else:  #317 (line in Coconut source)
                    _coconut_match_check_7 = False  #314 (line in Coconut source)

        if not _coconut_match_check_7:  #327 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #327 (line in Coconut source)
            if _coconut_match_args_len == 2:  #327 (line in Coconut source)
                if not _coconut_match_kwargs:  #327 (line in Coconut source)
                    _coconut_match_check_7 = True  #327 (line in Coconut source)
            if _coconut_match_check_7:  #327 (line in Coconut source)

                return _coconut_tail_call_of(pure)(  #327 (line in Coconut source)
                    failed("mutation and subscription is not supported for namedResolvers"))  #328 (line in Coconut source)



        if not _coconut_match_check_7:  #290 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def runRootResolverValue', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_7 is None and _coconut_match_left_out_7)  #290 (line in Coconut source)




def withIntroFields(config: Config, fields: ObjectTypeResolver) -> ObjectTypeResolver:  #332 (line in Coconut source)
    """
    withIntroFields :: Config -> ObjectTypeResolver m -> ObjectTypeResolver m
    """  #335 (line in Coconut source)
    return {**schemaAPI, **fields} if config.introspection else fields  #336 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withIntroFields)  #332 (line in Coconut source)


@_coconut_tco  #339 (line in Coconut source)
def _with_intro(config: Config, name: str, resolvers: ResolverMap) -> ResolverMap:  #339 (line in Coconut source)
    _coconut_case_match_to_0 = resolvers.get(name)  #340 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #341 (line in Coconut source)
    if TYPE_CHECKING:  #341 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #341 (line in Coconut source)
    if _coconut_case_match_to_0 is None:  #341 (line in Coconut source)
        _coconut_case_match_check_0 = True  #341 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #341 (line in Coconut source)
        return resolvers  #341 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #342 (line in Coconut source)
        if TYPE_CHECKING:  #342 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #342 (line in Coconut source)
            _coconut_match_set_name_func = _coconut.unmatched  #342 (line in Coconut source)
            func = _coconut.unmatched  #342 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, NamedResolver if TYPE_CHECKING or _coconut_type(NamedResolver) is _coconut_type else _coconut_checkable(NamedResolver)):  #342 (line in Coconut source)
            _coconut_match_temp_70 = _coconut_match_fields(_coconut_case_match_to_0, NamedResolver, 'NamedResolver', 2)  # type: _coconut_matched_fields  #342 (line in Coconut source)
            if _coconut_match_temp_70 is not None:  #342 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_70[1]  #342 (line in Coconut source)
                _coconut_case_match_check_0 = True  #342 (line in Coconut source)
        if _coconut_case_match_check_0:  #342 (line in Coconut source)
            func = _coconut_match_set_name_func  #342 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #342 (line in Coconut source)
            return _coconut_tail_call_of(frozendict)({  #342 (line in Coconut source)
                **resolvers,  #343 (line in Coconut source)
                name: NamedResolver(  #344 (line in Coconut source)
                    name,  #345 (line in Coconut source)
                    lambda _: asResolver(func([Scalar("ROOT"),])).__fmap__(  #346 (line in Coconut source)
                        lambda xs: [  #347 (line in Coconut source)
                            NamedObjectResolver(withIntroFields(config, x.fields))  #348 (line in Coconut source)
                            if (isinstance)(x, NamedObjectResolver)  #349 (line in Coconut source)
                            else x  #350 (line in Coconut source)
                            for x in xs]))})  #351 (line in Coconut source)


    if _coconut_case_match_check_0 is False:  #340 (line in Coconut source)
        if TYPE_CHECKING:  #340 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #340 (line in Coconut source)
            if _coconut_case_match_to_0 is None or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(NamedResolver, 2)[0] or NamedResolver):  #340 (line in Coconut source)
                _coconut.match_already_handled()  #340 (line in Coconut source)
            else:  #340 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_0)  #340 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #340 (line in Coconut source)

    raise _coconut_MatchError('match resolvers.get(name):', _coconut_case_match_to_0)  #340 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_intro)  #339 (line in Coconut source)


__all__ = [  #358 (line in Coconut source)
    "resolveSelection",  #359 (line in Coconut source)
    "runRootResolverValue",  #360 (line in Coconut source)
    "scanRefs",  #361 (line in Coconut source)
    "withIntroFields",  #362 (line in Coconut source)
    "withObject"]  #363 (line in Coconut source)
