#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x840601c9

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../../../prelude-source/Data/Morpheus/Internal/Query.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Morpheus.Internal.Query: whether a request can be answered with a schema,
and what it asks for without its variables and fragments.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev142', '39', True)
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



if TYPE_CHECKING:  #6 (line in Coconut source)
    import typing as T  #6 (line in Coconut source)
else:  #6 (line in Coconut source)
    try:  #6 (line in Coconut source)
        T = _coconut.typing  #6 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #6 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #6 (line in Coconut source)

from prelude.base.do_notation import do  #8 (line in Coconut source)
from prelude.base.types import Just  #9 (line in Coconut source)
from prelude.base.types import Maybe  #9 (line in Coconut source)
from prelude.base.types import Nothing  #9 (line in Coconut source)
from prelude.base.types import maybe  #9 (line in Coconut source)
from prelude.base.types import nothing  #9 (line in Coconut source)
from prelude.Data.Morpheus.Internal.AST import Arguments  #10 (line in Coconut source)
from prelude.Data.Morpheus.Internal.AST import DataInterface  #10 (line in Coconut source)
from prelude.Data.Morpheus.Internal.AST import DataObject  #10 (line in Coconut source)
from prelude.Data.Morpheus.Internal.AST import DataUnion  #10 (line in Coconut source)
from prelude.Data.Morpheus.Internal.AST import DirectiveLocation  #10 (line in Coconut source)
from prelude.Data.Morpheus.Internal.AST import Directives  #10 (line in Coconut source)
from prelude.Data.Morpheus.Internal.AST import ExecutableDocument  #10 (line in Coconut source)
from prelude.Data.Morpheus.Internal.AST import Field  #10 (line in Coconut source)
from prelude.Data.Morpheus.Internal.AST import FieldDefinition  #10 (line in Coconut source)
from prelude.Data.Morpheus.Internal.AST import FieldsDefinition  #10 (line in Coconut source)
from prelude.Data.Morpheus.Internal.AST import Fragment  #10 (line in Coconut source)
from prelude.Data.Morpheus.Internal.AST import InlineFragment  #10 (line in Coconut source)
from prelude.Data.Morpheus.Internal.AST import List  #10 (line in Coconut source)
from prelude.Data.Morpheus.Internal.AST import Null  #10 (line in Coconut source)
from prelude.Data.Morpheus.Internal.AST import Object  #10 (line in Coconut source)
from prelude.Data.Morpheus.Internal.AST import Operation  #10 (line in Coconut source)
from prelude.Data.Morpheus.Internal.AST import Schema  #10 (line in Coconut source)
from prelude.Data.Morpheus.Internal.AST import Selection  #10 (line in Coconut source)
from prelude.Data.Morpheus.Internal.AST import SelectionContent  #10 (line in Coconut source)
from prelude.Data.Morpheus.Internal.AST import SelectionField  #10 (line in Coconut source)
from prelude.Data.Morpheus.Internal.AST import SelectionSet  #10 (line in Coconut source)
from prelude.Data.Morpheus.Internal.AST import Selections  #10 (line in Coconut source)
from prelude.Data.Morpheus.Internal.AST import Spread  #10 (line in Coconut source)
from prelude.Data.Morpheus.Internal.AST import TypeContent  #10 (line in Coconut source)
from prelude.Data.Morpheus.Internal.AST import TypeDefinition  #10 (line in Coconut source)
from prelude.Data.Morpheus.Internal.AST import TypeDefinitions  #10 (line in Coconut source)
from prelude.Data.Morpheus.Internal.AST import TypeRef  #10 (line in Coconut source)
from prelude.Data.Morpheus.Internal.AST import UnionSelection  #10 (line in Coconut source)
from prelude.Data.Morpheus.Internal.AST import UnionTag  #10 (line in Coconut source)
from prelude.Data.Morpheus.Internal.AST import UnionTypeDefinition  #10 (line in Coconut source)
from prelude.Data.Morpheus.Internal.AST import Value  #10 (line in Coconut source)
from prelude.Data.Morpheus.Internal.AST import Variable  #10 (line in Coconut source)
from prelude.Data.Morpheus.Internal.AST import VariableDefinitions  #10 (line in Coconut source)
from prelude.Data.Morpheus.Internal.AST import VariableValue  #10 (line in Coconut source)
from prelude.Data.Morpheus.Internal.AST import fieldArguments  #10 (line in Coconut source)
from prelude.Data.Morpheus.Internal.AST import getOperationName  #10 (line in Coconut source)
from prelude.Data.Morpheus.Internal.AST import isInputType  #10 (line in Coconut source)
from prelude.Data.Morpheus.Internal.AST import isLeaf  #10 (line in Coconut source)
from prelude.Data.Morpheus.Internal.AST import render  #10 (line in Coconut source)
from prelude.Data.Morpheus.Internal.Error import GQLError  #51 (line in Coconut source)
from prelude.Data.Morpheus.Internal.Error import Ref  #51 (line in Coconut source)
from prelude.Data.Morpheus.Internal.Error import at  #51 (line in Coconut source)
from prelude.Data.Morpheus.Internal.Error import atPositions  #51 (line in Coconut source)
from prelude.Data.Morpheus.Internal.Error import manyQuoted  #51 (line in Coconut source)
from prelude.Data.Morpheus.Internal.Error import quoted  #51 (line in Coconut source)
from prelude.Data.Morpheus.Internal.Error import withPath  #51 (line in Coconut source)
from prelude.Data.Morpheus.Internal.Input import Config  #54 (line in Coconut source)
from prelude.Data.Morpheus.Internal.Input import Context  #54 (line in Coconut source)
from prelude.Data.Morpheus.Internal.Input import OperationContext  #54 (line in Coconut source)
from prelude.Data.Morpheus.Internal.Input import Scope  #54 (line in Coconut source)
from prelude.Data.Morpheus.Internal.Input import SourceVariable  #54 (line in Coconut source)
from prelude.Data.Morpheus.Internal.Input import WITHOUT_VARIABLES  #54 (line in Coconut source)
from prelude.Data.Morpheus.Internal.Input import shouldInclude  #54 (line in Coconut source)
from prelude.Data.Morpheus.Internal.Input import validateArguments  #54 (line in Coconut source)
from prelude.Data.Morpheus.Internal.Input import validateByType  #54 (line in Coconut source)
from prelude.Data.Morpheus.Internal.Input import validateDirectives  #54 (line in Coconut source)
from prelude.Data.Morpheus.Internal.Merging import emptySelection  #66 (line in Coconut source)
from prelude.Data.Morpheus.Internal.Merging import mergeSets  #66 (line in Coconut source)
from prelude.Data.Morpheus.Internal.Merging import mergeTags  #66 (line in Coconut source)
from prelude.Data.Morpheus.Internal.Result import GQLResult  #67 (line in Coconut source)
from prelude.Data.Morpheus.Internal.Result import Success  #67 (line in Coconut source)
from prelude.Data.Morpheus.Internal.Result import each  #67 (line in Coconut source)
from prelude.Data.Morpheus.Internal.Result import eachValue  #67 (line in Coconut source)


# What a document refers to:


def _each_selection(  #73 (line in Coconut source)
    selections: Selections,  #74 (line in Coconut source)
    inside: _coconut.typing.Callable[[Ref], Selections]  #75 (line in Coconut source)
    ) -> T.Iterator[Selection]:  #76 (line in Coconut source)
    """All of them, and those that are in them, and in the fragments that inside finds."""  #77 (line in Coconut source)
    yield from flatten(  #78 (line in Coconut source)
        (_coconut_chain(_coconut.next(_coconut_lazy_list(_coconut_func() for _coconut_func in (lambda: (x,), lambda: _each_selection(_children(x, inside), inside))) for x in (x,))) for x in selections))  #79 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_each_selection)  #73 (line in Coconut source)


if TYPE_CHECKING:  #83 (line in Coconut source)
    @_coconut_tco  #83 (line in Coconut source)
    def _children(x: Selection, inside: _coconut.typing.Callable[[Ref], Selections]) -> Selections:  #83 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, Field, 'Field', 7)  # type: _coconut_matched_fields  #85 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, SelectionSet, 'SelectionSet', 1)  # type: _coconut_matched_fields  #85 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, InlineFragment, 'InlineFragment', 1)  # type: _coconut_matched_fields  #86 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, Spread, 'Spread', 2)  # type: _coconut_matched_fields  #87 (line in Coconut source)
        if _coconut.isinstance(x, Field) and _coconut.bool():  #85 (line in Coconut source)
            _coconut_case_item_0 = _coconut.data_fields_tuple(_coconut.fields_of(Field)(x))[5]  #85 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, SelectionSet)  #85 (line in Coconut source)
            xs = _coconut.data_fields_tuple(_coconut.fields_of(SelectionSet)(_coconut_case_item_0))[0]  #85 (line in Coconut source)
            return xs  #85 (line in Coconut source)
        if _coconut.isinstance(x, InlineFragment):  #86 (line in Coconut source)
            fragment = _coconut.data_fields_tuple(_coconut.fields_of(InlineFragment)(x))[0]  #86 (line in Coconut source)
            return fragment.fragmentSelection  #86 (line in Coconut source)
        if _coconut.isinstance(x, Spread):  #87 (line in Coconut source)
            ref = _coconut.data_fields_tuple(_coconut.fields_of(Spread)(x))[1]  #87 (line in Coconut source)
            return inside(ref)  #87 (line in Coconut source)
        return ()  #88 (line in Coconut source)


else:  #83 (line in Coconut source)
    @_coconut_tco  #83 (line in Coconut source)
    @_coconut_match_params('1 x, inside', {"x": 'Selection', "inside": '_coconut.typing.Callable[[Ref], Selections]', "return": 'Selections'})  #83 (line in Coconut source)
    def _children(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #83 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #83 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #83 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #83 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #83 (line in Coconut source)
        if not _coconut_match_check_0:  #85 (line in Coconut source)
            if _coconut_match_args_len == 2:  #85 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #85 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, Field if TYPE_CHECKING or _coconut_type(Field) is _coconut_type else _coconut_checkable(Field)):  #85 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_fields(_coconut_match_temp_0, Field, 'Field', 7)  # type: _coconut_matched_fields  #85 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #85 (line in Coconut source)
                        _coconut_match_temp_2 = _coconut_match_temp_1[5]  #85 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_2, SelectionSet if TYPE_CHECKING or _coconut_type(SelectionSet) is _coconut_type else _coconut_checkable(SelectionSet)):  #85 (line in Coconut source)
                            _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_2, SelectionSet, 'SelectionSet', 1)  # type: _coconut_matched_fields  #85 (line in Coconut source)
                            if _coconut_match_temp_3 is not None:  #85 (line in Coconut source)
                                _coconut_match_set_name_xs = _coconut_match_temp_3[0]  #85 (line in Coconut source)
                                if not _coconut_match_kwargs:  #85 (line in Coconut source)
                                    _coconut_match_check_0 = True  #85 (line in Coconut source)
                            elif not TYPE_CHECKING and _coconut_match_temp_3 is None:  #85 (line in Coconut source)
                                _coconut_match_check_0 = None  #85 (line in Coconut source)
                                _coconut_match_left_out_0 = (_coconut_match_temp_2, SelectionSet, 'SelectionSet', 1, ())  #85 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_1 is None:  #85 (line in Coconut source)
                        _coconut_match_check_0 = None  #85 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_0, Field, 'Field', 7, ())  #85 (line in Coconut source)
            if _coconut_match_check_0:  #85 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #85 (line in Coconut source)

                return xs  #85 (line in Coconut source)

        if not _coconut_match_check_0:  #86 (line in Coconut source)
            if _coconut_match_args_len == 2:  #86 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0]  #86 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_4, InlineFragment if TYPE_CHECKING or _coconut_type(InlineFragment) is _coconut_type else _coconut_checkable(InlineFragment)):  #86 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_fields(_coconut_match_temp_4, InlineFragment, 'InlineFragment', 1)  # type: _coconut_matched_fields  #86 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #86 (line in Coconut source)
                        _coconut_match_set_name_fragment = _coconut_match_temp_5[0]  #86 (line in Coconut source)
                        if not _coconut_match_kwargs:  #86 (line in Coconut source)
                            _coconut_match_check_0 = True  #86 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_5 is None:  #86 (line in Coconut source)
                        _coconut_match_check_0 = None  #86 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_4, InlineFragment, 'InlineFragment', 1, ())  #86 (line in Coconut source)
            if _coconut_match_check_0:  #86 (line in Coconut source)
                fragment = _coconut_match_set_name_fragment  #86 (line in Coconut source)

                return fragment.fragmentSelection  #86 (line in Coconut source)

        if not _coconut_match_check_0:  #87 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #87 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("inside" in _coconut_match_kwargs)):  #87 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0]  #87 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("inside")  #87 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_6, Spread if TYPE_CHECKING or _coconut_type(Spread) is _coconut_type else _coconut_checkable(Spread)):  #87 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_fields(_coconut_match_temp_6, Spread, 'Spread', 2)  # type: _coconut_matched_fields  #87 (line in Coconut source)
                    _coconut_match_set_name_inside = _coconut_match_temp_7  #87 (line in Coconut source)
                    if _coconut_match_temp_8 is not None:  #87 (line in Coconut source)
                        _coconut_match_set_name_ref = _coconut_match_temp_8[1]  #87 (line in Coconut source)
                        if not _coconut_match_kwargs:  #87 (line in Coconut source)
                            _coconut_match_check_0 = True  #87 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_8 is None:  #87 (line in Coconut source)
                        _coconut_match_check_0 = None  #87 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_6, Spread, 'Spread', 2, ())  #87 (line in Coconut source)
            if _coconut_match_check_0:  #87 (line in Coconut source)
                ref = _coconut_match_set_name_ref  #87 (line in Coconut source)
                inside = _coconut_match_set_name_inside  #87 (line in Coconut source)

                return _coconut_tail_call_of(inside)(ref)  #87 (line in Coconut source)

        if not _coconut_match_check_0:  #88 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #88 (line in Coconut source)
            if _coconut_match_args_len == 2:  #88 (line in Coconut source)
                if not _coconut_match_kwargs:  #88 (line in Coconut source)
                    _coconut_match_check_0 = True  #88 (line in Coconut source)
            if _coconut_match_check_0:  #88 (line in Coconut source)

                return ()  #88 (line in Coconut source)



        if not _coconut_match_check_0:  #83 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _children', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #83 (line in Coconut source)




def _spreads(selections: Selections, inside: _coconut.typing.Callable[[Ref], Selections]) -> _coconut.typing.Sequence[Ref]:  #91 (line in Coconut source)
    return [x.ref for x in _each_selection(selections, inside) if (isinstance)(x, Spread)]  #92 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_spreads)  #91 (line in Coconut source)


if TYPE_CHECKING:  #95 (line in Coconut source)
    def _value_refs(value: Value) -> _coconut.typing.Iterable[Ref]:  #95 (line in Coconut source)

        _coconut_case_fields_4 = _coconut_match_fields(None, VariableValue, 'VariableValue', 1)  # type: _coconut_matched_fields  #97 (line in Coconut source)
        _coconut_case_fields_5 = _coconut_match_fields(None, Object, 'Object', 1)  # type: _coconut_matched_fields  #98 (line in Coconut source)
        _coconut_case_fields_6 = _coconut_match_fields(None, List, 'List', 1)  # type: _coconut_matched_fields  #99 (line in Coconut source)
        if _coconut.isinstance(value, VariableValue):  #97 (line in Coconut source)
            ref = _coconut.data_fields_tuple(_coconut.fields_of(VariableValue)(value))[0]  #97 (line in Coconut source)
            return (ref,)  #97 (line in Coconut source)
        if _coconut.isinstance(value, Object):  #98 (line in Coconut source)
            fields = _coconut.data_fields_tuple(_coconut.fields_of(Object)(value))[0]  #98 (line in Coconut source)
            return flatten(map(_value_refs, fields.values()))  #98 (line in Coconut source)
        if _coconut.isinstance(value, List):  #99 (line in Coconut source)
            items = _coconut.data_fields_tuple(_coconut.fields_of(List)(value))[0]  #99 (line in Coconut source)
            return flatten(map(_value_refs, items))  #99 (line in Coconut source)
        return ()  #100 (line in Coconut source)


else:  #95 (line in Coconut source)
    @_coconut_match_params('1 value', {"value": 'Value', "return": '_coconut.typing.Iterable[Ref]'})  #95 (line in Coconut source)
    def _value_refs(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #95 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #95 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #95 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #95 (line in Coconut source)
        if not _coconut_match_check_1:  #97 (line in Coconut source)
            if _coconut_match_args_len == 1:  #97 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[0]  #97 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_9, VariableValue if TYPE_CHECKING or _coconut_type(VariableValue) is _coconut_type else _coconut_checkable(VariableValue)):  #97 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_fields(_coconut_match_temp_9, VariableValue, 'VariableValue', 1)  # type: _coconut_matched_fields  #97 (line in Coconut source)
                    if _coconut_match_temp_10 is not None:  #97 (line in Coconut source)
                        _coconut_match_set_name_ref = _coconut_match_temp_10[0]  #97 (line in Coconut source)
                        if not _coconut_match_kwargs:  #97 (line in Coconut source)
                            _coconut_match_check_1 = True  #97 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_10 is None:  #97 (line in Coconut source)
                        _coconut_match_check_1 = None  #97 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_9, VariableValue, 'VariableValue', 1, ())  #97 (line in Coconut source)
            if _coconut_match_check_1:  #97 (line in Coconut source)
                ref = _coconut_match_set_name_ref  #97 (line in Coconut source)

                return (ref,)  #97 (line in Coconut source)

        if not _coconut_match_check_1:  #98 (line in Coconut source)
            if _coconut_match_args_len == 1:  #98 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[0]  #98 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_11, Object if TYPE_CHECKING or _coconut_type(Object) is _coconut_type else _coconut_checkable(Object)):  #98 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_fields(_coconut_match_temp_11, Object, 'Object', 1)  # type: _coconut_matched_fields  #98 (line in Coconut source)
                    if _coconut_match_temp_12 is not None:  #98 (line in Coconut source)
                        _coconut_match_set_name_fields = _coconut_match_temp_12[0]  #98 (line in Coconut source)
                        if not _coconut_match_kwargs:  #98 (line in Coconut source)
                            _coconut_match_check_1 = True  #98 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_12 is None:  #98 (line in Coconut source)
                        _coconut_match_check_1 = None  #98 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_11, Object, 'Object', 1, ())  #98 (line in Coconut source)
            if _coconut_match_check_1:  #98 (line in Coconut source)
                fields = _coconut_match_set_name_fields  #98 (line in Coconut source)

                return flatten(map(_value_refs, fields.values()))  #98 (line in Coconut source)

        if not _coconut_match_check_1:  #99 (line in Coconut source)
            if _coconut_match_args_len == 1:  #99 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[0]  #99 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_13, List if TYPE_CHECKING or _coconut_type(List) is _coconut_type else _coconut_checkable(List)):  #99 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_fields(_coconut_match_temp_13, List, 'List', 1)  # type: _coconut_matched_fields  #99 (line in Coconut source)
                    if _coconut_match_temp_14 is not None:  #99 (line in Coconut source)
                        _coconut_match_set_name_items = _coconut_match_temp_14[0]  #99 (line in Coconut source)
                        if not _coconut_match_kwargs:  #99 (line in Coconut source)
                            _coconut_match_check_1 = True  #99 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_14 is None:  #99 (line in Coconut source)
                        _coconut_match_check_1 = None  #99 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_13, List, 'List', 1, ())  #99 (line in Coconut source)
            if _coconut_match_check_1:  #99 (line in Coconut source)
                items = _coconut_match_set_name_items  #99 (line in Coconut source)

                return flatten(map(_value_refs, items))  #99 (line in Coconut source)

        if not _coconut_match_check_1:  #100 (line in Coconut source)
            if _coconut_match_args_len == 1:  #100 (line in Coconut source)
                if not _coconut_match_kwargs:  #100 (line in Coconut source)
                    _coconut_match_check_1 = True  #100 (line in Coconut source)
            if _coconut_match_check_1:  #100 (line in Coconut source)

                return ()  #100 (line in Coconut source)



        if not _coconut_match_check_1:  #95 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _value_refs', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_1 is None and _coconut_match_left_out_1)  #95 (line in Coconut source)




def _argument_refs(args: Arguments) -> _coconut.typing.Iterable[Ref]:  #103 (line in Coconut source)
    return flatten((_value_refs(arg.argumentValue) for arg in args.values()))  #104 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_argument_refs)  #103 (line in Coconut source)


def _directive_refs(directives: Directives) -> _coconut.typing.Iterable[Ref]:  #107 (line in Coconut source)
    return flatten((_argument_refs(x.directiveArgs) for x in directives.values()))  #108 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_directive_refs)  #107 (line in Coconut source)


if TYPE_CHECKING:  #111 (line in Coconut source)
    @_coconut_tco  #111 (line in Coconut source)
    def _own_refs(x: Selection) -> _coconut.typing.Iterable[Ref]:  #111 (line in Coconut source)
        """The variables that a selection uses, apart from those in it."""  #111 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #111 (line in Coconut source)
            if _coconut.isinstance(x, _coconut.unhandled_data_type(Field, 7)[0] or Field) or _coconut.isinstance(x, _coconut.unhandled_data_type(InlineFragment, 1)[0] or InlineFragment) or _coconut.isinstance(x, _coconut.unhandled_data_type(Spread, 2)[0] or Spread):  #111 (line in Coconut source)
                pass  #111 (line in Coconut source)
            else:  #111 (line in Coconut source)
                _coconut.match_must_be_total(x)  #111 (line in Coconut source)
        _coconut_case_fields_7 = _coconut_match_fields(None, Field, 'Field', 7)  # type: _coconut_matched_fields  #114 (line in Coconut source)
        _coconut_case_fields_8 = _coconut_match_fields(None, InlineFragment, 'InlineFragment', 1)  # type: _coconut_matched_fields  #116 (line in Coconut source)
        _coconut_case_fields_9 = _coconut_match_fields(None, Spread, 'Spread', 2)  # type: _coconut_matched_fields  #117 (line in Coconut source)
        if _coconut.isinstance(x, Field):  #114 (line in Coconut source)
            args = _coconut.data_fields_tuple(_coconut.fields_of(Field)(x))[3]  #114 (line in Coconut source)
            _coconut_case_directives_0 = _coconut.data_fields_tuple(_coconut.fields_of(Field)(x))[4]  #114 (line in Coconut source)
            return _coconut_chain(_coconut_lazy_list(_coconut_func() for _coconut_func in (lambda: _directive_refs(_coconut_case_directives_0), lambda: _argument_refs(args))))  #115 (line in Coconut source)
        if _coconut.isinstance(x, InlineFragment):  #116 (line in Coconut source)
            fragment = _coconut.data_fields_tuple(_coconut.fields_of(InlineFragment)(x))[0]  #116 (line in Coconut source)
            return _directive_refs(fragment.fragmentDirectives)  #116 (line in Coconut source)
        if _coconut.isinstance(x, Spread):  #117 (line in Coconut source)
            _coconut_case_directives_1 = _coconut.data_fields_tuple(_coconut.fields_of(Spread)(x))[0]  #117 (line in Coconut source)
            return _directive_refs(_coconut_case_directives_1)  #117 (line in Coconut source)


        # Before anything is done with fragments:


        raise _coconut.NotImplementedError  #111 (line in Coconut source)
else:  #111 (line in Coconut source)
    @_coconut_tco  #111 (line in Coconut source)
    @_coconut_match_params('1 x', {"x": 'Selection', "return": '_coconut.typing.Iterable[Ref]'})  #111 (line in Coconut source)
    def _own_refs(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #111 (line in Coconut source)
        """The variables that a selection uses, apart from those in it."""  #111 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #111 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #111 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #111 (line in Coconut source)
        if not _coconut_match_check_2:  #114 (line in Coconut source)
            if _coconut_match_args_len == 1:  #114 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[0]  #114 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_15, Field if TYPE_CHECKING or _coconut_type(Field) is _coconut_type else _coconut_checkable(Field)):  #114 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_match_fields(_coconut_match_temp_15, Field, 'Field', 7)  # type: _coconut_matched_fields  #114 (line in Coconut source)
                    if _coconut_match_temp_16 is not None:  #114 (line in Coconut source)
                        _coconut_match_set_name_args = _coconut_match_temp_16[3]  #114 (line in Coconut source)
                        _coconut_match_set_name_directives = _coconut_match_temp_16[4]  #114 (line in Coconut source)
                        if not _coconut_match_kwargs:  #114 (line in Coconut source)
                            _coconut_match_check_2 = True  #114 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_16 is None:  #114 (line in Coconut source)
                        _coconut_match_check_2 = None  #114 (line in Coconut source)
                        _coconut_match_left_out_2 = (_coconut_match_temp_15, Field, 'Field', 7, ())  #114 (line in Coconut source)
            if _coconut_match_check_2:  #114 (line in Coconut source)
                args = _coconut_match_set_name_args  #114 (line in Coconut source)
                directives = _coconut_match_set_name_directives  #114 (line in Coconut source)

                return _coconut_chain(_coconut_lazy_list(_coconut_func() for _coconut_func in (lambda: _directive_refs(directives), lambda: _argument_refs(args))))  #115 (line in Coconut source)

        if not _coconut_match_check_2:  #116 (line in Coconut source)
            if _coconut_match_args_len == 1:  #116 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[0]  #116 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_17, InlineFragment if TYPE_CHECKING or _coconut_type(InlineFragment) is _coconut_type else _coconut_checkable(InlineFragment)):  #116 (line in Coconut source)
                    _coconut_match_temp_18 = _coconut_match_fields(_coconut_match_temp_17, InlineFragment, 'InlineFragment', 1)  # type: _coconut_matched_fields  #116 (line in Coconut source)
                    if _coconut_match_temp_18 is not None:  #116 (line in Coconut source)
                        _coconut_match_set_name_fragment = _coconut_match_temp_18[0]  #116 (line in Coconut source)
                        if not _coconut_match_kwargs:  #116 (line in Coconut source)
                            _coconut_match_check_2 = True  #116 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_18 is None:  #116 (line in Coconut source)
                        _coconut_match_check_2 = None  #116 (line in Coconut source)
                        _coconut_match_left_out_2 = (_coconut_match_temp_17, InlineFragment, 'InlineFragment', 1, ())  #116 (line in Coconut source)
            if _coconut_match_check_2:  #116 (line in Coconut source)
                fragment = _coconut_match_set_name_fragment  #116 (line in Coconut source)

                return _coconut_tail_call_of(_directive_refs)(fragment.fragmentDirectives)  #116 (line in Coconut source)

        if not _coconut_match_check_2:  #117 (line in Coconut source)
            if _coconut_match_args_len == 1:  #117 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[0]  #117 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_19, Spread if TYPE_CHECKING or _coconut_type(Spread) is _coconut_type else _coconut_checkable(Spread)):  #117 (line in Coconut source)
                    _coconut_match_temp_20 = _coconut_match_fields(_coconut_match_temp_19, Spread, 'Spread', 2)  # type: _coconut_matched_fields  #117 (line in Coconut source)
                    if _coconut_match_temp_20 is not None:  #117 (line in Coconut source)
                        _coconut_match_set_name_directives = _coconut_match_temp_20[0]  #117 (line in Coconut source)
                        if not _coconut_match_kwargs:  #117 (line in Coconut source)
                            _coconut_match_check_2 = True  #117 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_20 is None:  #117 (line in Coconut source)
                        _coconut_match_check_2 = None  #117 (line in Coconut source)
                        _coconut_match_left_out_2 = (_coconut_match_temp_19, Spread, 'Spread', 2, ())  #117 (line in Coconut source)
            if _coconut_match_check_2:  #117 (line in Coconut source)
                directives = _coconut_match_set_name_directives  #117 (line in Coconut source)

                return _coconut_tail_call_of(_directive_refs)(directives)  #117 (line in Coconut source)






        if not _coconut_match_check_2:  #111 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _own_refs', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_2 is None and _coconut_match_left_out_2)  #111 (line in Coconut source)




def _cycles(  #123 (line in Coconut source)
    graph: T.Mapping[str, _coconut.typing.Sequence[Ref]],  #124 (line in Coconut source)
    node: Ref,  #125 (line in Coconut source)
    history: _coconut.typing.Sequence[Ref]  #126 (line in Coconut source)
    ) -> T.Iterator[_coconut.typing.Sequence[Ref]]:  #127 (line in Coconut source)
    """
    cycleCheckingWith :: (Eq name, Monad m) => Graph name -> Ref name -> [Ref name] -> (NonEmpty (Ref name) -> m ()) -> m ()
    """  #130 (line in Coconut source)
    yield from flatten(  #131 (line in Coconut source)
        ((([x, *history],) if x in history else _cycles(graph, x, [*history, x]))  #132 (line in Coconut source)
        for x in graph.get(node.refName, ())))  #133 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_cycles)  #123 (line in Coconut source)


@_coconut_tco  #137 (line in Coconut source)
def _within_itself(found: _coconut.typing.Sequence[Ref]) -> GQLError:  #137 (line in Coconut source)
    return _coconut_tail_call_of(atPositions)(  #137 (line in Coconut source)
        f"Cannot spread fragment {quoted(found[0].refName)} within itself via"  #138 (line in Coconut source)
        + f" {manyQuoted((ref.refName for ref in found))}.",  #139 (line in Coconut source)
        [ref.refPosition for ref in found])  #140 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_within_itself)  #137 (line in Coconut source)


@_coconut_tco  #144 (line in Coconut source)
def _check_fragments(ctx: Context, selection: Selections) -> GQLResult[T.Any]:  #144 (line in Coconut source)
    """
    checkFragmentPreconditions :: SelectionSet RAW -> BaseValidator ()
    """  #147 (line in Coconut source)
    fragments = ctx.local.fragments  #148 (line in Coconut source)
    graph = {  #149 (line in Coconut source)
        name: _spreads(x.fragmentSelection, const(())) for name, x in fragments.items()}  #150 (line in Coconut source)
    cycles = [  #152 (line in Coconut source)
        _within_itself(found)  #153 (line in Coconut source)
        for x in fragments.values()  #154 (line in Coconut source)
        for node in (Ref(x.fragmentName, x.fragmentPosition),)  #155 (line in Coconut source)
        for found in _cycles(graph, node, [node,])]  #156 (line in Coconut source)
    used = _reached(graph, [ref.refName for ref in _spreads(selection, const(()))], _coconut.frozenset())  #158 (line in Coconut source)
    return _coconut_tail_call_of(_check_unused)(ctx, [  #159 (line in Coconut source)
        *cycles, *(  #160 (line in Coconut source)
            at(f"Fragment {quoted(name)} is never used.", x.fragmentPosition)  #162 (line in Coconut source)
            for name, x in fragments.items()  #163 (line in Coconut source)
            if name not in used)])  #164 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_check_fragments)  #144 (line in Coconut source)


if TYPE_CHECKING:  #169 (line in Coconut source)
    @_coconut_tco  #169 (line in Coconut source)
    def _reached(graph: T.Mapping[str, _coconut.typing.Sequence[Ref]], names: _coconut.typing.Sequence[str], seen: T.FrozenSet[str]) -> T.FrozenSet[str]:  #169 (line in Coconut source)
        """The fragments that some are made from, with those themselves."""  #169 (line in Coconut source)

        _coconut.must_not_be_text(_coconut.matched_text((names,)))  #176 (line in Coconut source)
        if _coconut.isinstance(names, _coconut.abc.Sequence) and not _coconut.isinstance(names, (_coconut.str, _coconut.bytes)) and _coconut.len(names) == 0:  #176 (line in Coconut source)
            return seen  #176 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((names,)))  #177 (line in Coconut source)
        _coconut_case_item_1 = names  #177 (line in Coconut source)
        if _coconut.bool():  #177 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_1, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_1, (_coconut.str, _coconut.bytes))  #177 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_1) >= 1  #177 (line in Coconut source)
            _coconut_case_name_0 = _coconut_case_item_1[0]  # pyright: ignore[reportGeneralTypeIssues]  #177 (line in Coconut source)
            _coconut_case_names_0 = _coconut.list(_coconut_case_item_1)[1:]  #177 (line in Coconut source)
            if _coconut_case_name_0 in seen:  #177 (line in Coconut source)
                return _reached(graph, _coconut_case_names_0, seen)  #177 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((names,)))  #178 (line in Coconut source)
        if _coconut.isinstance(names, _coconut.abc.Sequence) and not _coconut.isinstance(names, (_coconut.str, _coconut.bytes)) and _coconut.len(names) >= 1:  #178 (line in Coconut source)
            _coconut_case_name_1 = names[0]  # pyright: ignore[reportGeneralTypeIssues]  #178 (line in Coconut source)
            _coconut_case_names_1 = _coconut.list(names)[1:]  #178 (line in Coconut source)
            return _reached(  #178 (line in Coconut source)
                graph, [*(ref.refName for ref in graph.get(_coconut_case_name_1, ())), *_coconut_case_names_1]  #179 (line in Coconut source)
                , seen | {_coconut_case_name_1})  #178 (line in Coconut source)


        raise _coconut.NotImplementedError  #169 (line in Coconut source)
else:  #169 (line in Coconut source)
    @_coconut_tco  #169 (line in Coconut source)
    @_coconut_match_params('2 graph, names, seen', {"graph": 'T.Mapping[str, _coconut.typing.Sequence[Ref]]', "names": '_coconut.typing.Sequence[str]', "seen": 'T.FrozenSet[str]', "return": 'T.FrozenSet[str]'})  #169 (line in Coconut source)
    def _reached(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #169 (line in Coconut source)
        """The fragments that some are made from, with those themselves."""  #169 (line in Coconut source)
        while True:  #169 (line in Coconut source)

            _coconut_match_check_3 = False  # type: _coconut.bool  #169 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #169 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #169 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #169 (line in Coconut source)
            if not _coconut_match_check_3:  #176 (line in Coconut source)
                if not TYPE_CHECKING:  #176 (line in Coconut source)
                    _coconut_case_fact_0 = (_coconut.len(_coconut_match_args[1]) if (_coconut.isinstance(_coconut_match_args[1], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[1], _coconut.list) or _coconut.isinstance(_coconut_match_args[1], _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_args[1], "ndim", 1) != 0)) else -1) if 2 <= _coconut_match_args_len <= 3 else -1  #176 (line in Coconut source)
                if TYPE_CHECKING or _coconut_case_fact_0 == 0:  #176 (line in Coconut source)
                    _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #176 (line in Coconut source)
                    if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("seen" in _coconut_match_kwargs)):  #176 (line in Coconut source)
                        _coconut_match_temp_21 = _coconut_match_args[1]  #176 (line in Coconut source)
                        _coconut_match_temp_22 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("seen")  #176 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_21, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_21, _coconut.list) or _coconut.isinstance(_coconut_match_temp_21, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_21, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_21) == 0):  #176 (line in Coconut source)
                            _coconut_match_set_name_seen = _coconut_match_temp_22  #176 (line in Coconut source)
                            if not _coconut_match_kwargs:  #176 (line in Coconut source)
                                _coconut_match_check_3 = True  #176 (line in Coconut source)
                    if _coconut_match_check_3:  #176 (line in Coconut source)
                        seen = _coconut_match_set_name_seen  #176 (line in Coconut source)
                        if _coconut_match_check_3 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_21, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_21, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_21, _coconut.str_like_types)):  #176 (line in Coconut source)
                            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(_, [], seen)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #176 (line in Coconut source)

                        return seen  #176 (line in Coconut source)

            if not _coconut_match_check_3:  #177 (line in Coconut source)
                if TYPE_CHECKING or _coconut_case_fact_0 >= 1:  #177 (line in Coconut source)
                    _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #177 (line in Coconut source)
                    if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("graph" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("seen" in _coconut_match_kwargs)):  #177 (line in Coconut source)
                        _coconut_match_set_name_graph = _coconut_match_args[0]  #177 (line in Coconut source)
                        _coconut_match_temp_23 = _coconut_match_args[1]  #177 (line in Coconut source)
                        _coconut_match_temp_24 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("seen")  #177 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_23, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_23, _coconut.list) or _coconut.isinstance(_coconut_match_temp_23, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_23, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_23) >= 1):  #177 (line in Coconut source)
                            _coconut_match_set_name_name = _coconut_match_temp_23[0]  #177 (line in Coconut source)
                            _coconut_match_set_name_seen = _coconut_match_temp_24  #177 (line in Coconut source)
                            _coconut_match_temp_25 = _coconut.list(_coconut_match_temp_23)[1:]  #177 (line in Coconut source)
                            _coconut_match_set_name_names = _coconut_match_temp_25  #177 (line in Coconut source)
                            if not _coconut_match_kwargs:  #177 (line in Coconut source)
                                _coconut_match_check_3 = True  #177 (line in Coconut source)
                    if _coconut_match_check_3:  #177 (line in Coconut source)
                        graph = _coconut_match_set_name_graph  #177 (line in Coconut source)
                        name = _coconut_match_set_name_name  #177 (line in Coconut source)
                        names = _coconut_match_set_name_names  #177 (line in Coconut source)
                        seen = _coconut_match_set_name_seen  #177 (line in Coconut source)
                        if name in seen:  #177 (line in Coconut source)
                            if _coconut_match_check_3 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_23, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_23, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_23, _coconut.str_like_types)):  #177 (line in Coconut source)
                                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(graph, [name] + names, seen if name in seen)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #177 (line in Coconut source)

                            try:  #177 (line in Coconut source)
                                _coconut_tre_check_0 = _reached is _coconut_recursive_func_0  #177 (line in Coconut source)
                            except _coconut.NameError:  #177 (line in Coconut source)
                                _coconut_tre_check_0 = False  #177 (line in Coconut source)
                            if not TYPE_CHECKING and _coconut_tre_check_0:  #177 (line in Coconut source)
                                (_coconut_match_args, _coconut_match_kwargs,) = (graph, names, seen,), {}  #177 (line in Coconut source)
                                continue  #177 (line in Coconut source)
                            else:  #177 (line in Coconut source)
                                return _coconut_tail_call_of(_reached)(graph, names, seen)  #177 (line in Coconut source)

                        else:  #177 (line in Coconut source)
                            _coconut_match_check_3 = False  #177 (line in Coconut source)
                            if not TYPE_CHECKING:  #177 (line in Coconut source)
                                _coconut_case_fact_0 = (_coconut.len(_coconut_match_args[1]) if (_coconut.isinstance(_coconut_match_args[1], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[1], _coconut.list) or _coconut.isinstance(_coconut_match_args[1], _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_args[1], "ndim", 1) != 0)) else -1) if 2 <= _coconut_match_args_len <= 3 else -1  #177 (line in Coconut source)

            if not _coconut_match_check_3:  #178 (line in Coconut source)
                if TYPE_CHECKING or _coconut_case_fact_0 >= 1:  #178 (line in Coconut source)
                    _coconut_match_kwargs = _coconut_match_kwargs_store  #178 (line in Coconut source)
                    if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("graph" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("seen" in _coconut_match_kwargs)):  #178 (line in Coconut source)
                        _coconut_match_set_name_graph = _coconut_match_args[0]  #178 (line in Coconut source)
                        _coconut_match_temp_26 = _coconut_match_args[1]  #178 (line in Coconut source)
                        _coconut_match_temp_27 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("seen")  #178 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_26, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_26, _coconut.list) or _coconut.isinstance(_coconut_match_temp_26, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_26, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_26) >= 1):  #178 (line in Coconut source)
                            _coconut_match_set_name_name = _coconut_match_temp_26[0]  #178 (line in Coconut source)
                            _coconut_match_set_name_seen = _coconut_match_temp_27  #178 (line in Coconut source)
                            _coconut_match_temp_28 = _coconut.list(_coconut_match_temp_26)[1:]  #178 (line in Coconut source)
                            _coconut_match_set_name_names = _coconut_match_temp_28  #178 (line in Coconut source)
                            if not _coconut_match_kwargs:  #178 (line in Coconut source)
                                _coconut_match_check_3 = True  #178 (line in Coconut source)
                    if _coconut_match_check_3:  #178 (line in Coconut source)
                        graph = _coconut_match_set_name_graph  #178 (line in Coconut source)
                        name = _coconut_match_set_name_name  #178 (line in Coconut source)
                        names = _coconut_match_set_name_names  #178 (line in Coconut source)
                        seen = _coconut_match_set_name_seen  #178 (line in Coconut source)
                        if _coconut_match_check_3 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_26, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_26, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_26, _coconut.str_like_types)):  #178 (line in Coconut source)
                            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(graph, [name] + names, seen)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #178 (line in Coconut source)

                        return _coconut_tail_call_of(_reached)(  #178 (line in Coconut source)
                            graph, [*(ref.refName for ref in graph.get(name, ())), *names], seen | {name})  #179 (line in Coconut source)



            if _coconut_match_check_3 is False:  #169 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def _reached', _coconut_match_args, _coconut_match_kwargs)  #169 (line in Coconut source)
            return None  #169 (line in Coconut source)

    _coconut_recursive_func_0 = _reached  #169 (line in Coconut source)



@_coconut_tco  #183 (line in Coconut source)
def _check_unused(ctx: Context, errors: _coconut.typing.Sequence[GQLError]) -> GQLResult[T.Any]:  #183 (line in Coconut source)
    if errors:  #185 (line in Coconut source)
        return _coconut_tail_call_of(ctx.failAll)([withPath(err, ctx.scope.path) for err in errors])  #184 (line in Coconut source)
    return _coconut_tail_call_of(Success)(())  #186 (line in Coconut source)


# Variables:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_check_unused)  #183 (line in Coconut source)


@_coconut_tco  #193 (line in Coconut source)
def _unknown_error(ctx: Context, what: str, ref: Ref) -> GQLError:  #193 (line in Coconut source)
    return _coconut_tail_call_of(withPath)(  #194 (line in Coconut source)
        at(f"Unknown {what} {quoted(ref.refName)}.", ref.refPosition), ctx.scope.path)  #195 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_unknown_error)  #193 (line in Coconut source)


@_coconut_tco  #199 (line in Coconut source)
def _unknown(ctx: Context, what: str, ref: Ref) -> GQLResult[T.Any]:  #199 (line in Coconut source)
    return _coconut_tail_call_of(ctx.fail)(_unknown_error(ctx, what, ref))  #200 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_unknown)  #199 (line in Coconut source)


@_coconut_tco  #203 (line in Coconut source)
def _resolve_variables(  #203 (line in Coconut source)
    ctx: Context,  #204 (line in Coconut source)
    given: T.Mapping[str, Value],  #205 (line in Coconut source)
    operation: Operation  #206 (line in Coconut source)
    ) -> GQLResult[VariableDefinitions]:  #207 (line in Coconut source)
    """
    resolveOperationVariables :: Config -> Variables -> Operation RAW -> BaseValidator (VariableDefinitions VALID)
    """  #210 (line in Coconut source)
    fragments = ctx.local.fragments  #211 (line in Coconut source)
    selections = list(_each_selection(  #212 (line in Coconut source)
        operation.operationSelection,  #213 (line in Coconut source)
        lambda ref: fragments[  #214 (line in Coconut source)
            ref.refName  #215 (line in Coconut source)
        ].fragmentSelection if ref.refName in fragments else ()))  #216 (line in Coconut source)
    missing: _coconut.typing.Sequence[Ref] = [  #218 (line in Coconut source)
        x.ref  #219 (line in Coconut source)
        for x in selections  #220 (line in Coconut source)
        if (isinstance)(x, Spread) and x.ref.refName not in fragments]  #221 (line in Coconut source)
    if missing:  #223 (line in Coconut source)
        return _coconut_tail_call_of(ctx.failAll)([_unknown_error(ctx, "Fragment", ref) for ref in missing])  #224 (line in Coconut source)
    uses = {ref.refName for x in selections for ref in _own_refs(x)}  #225 (line in Coconut source)
    return _coconut_tail_call_of(_check_unused(ctx, [  #226 (line in Coconut source)
        at(  #227 (line in Coconut source)
            f'Variable {quoted("$" + name)} is never used in operation'  #228 (line in Coconut source)
            + f" {quoted(getOperationName(operation.operationName))}.",  #229 (line in Coconut source)
            var.variablePosition)  #230 (line in Coconut source)
        for name, var in operation.operationArguments.items()  #232 (line in Coconut source)
        if name not in uses  #233 (line in Coconut source)
        ]).__fmap__(const(ident)).__ap__)(  #234 (line in Coconut source)
        eachValue(_coconut_partial(_resolve_variable, ctx, given), operation.operationArguments))  #235 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_resolve_variables)  #203 (line in Coconut source)


@_coconut_tco  #239 (line in Coconut source)
def _resolve_variable(  #239 (line in Coconut source)
    outer: Context,  #240 (line in Coconut source)
    given: T.Mapping[str, Value],  #241 (line in Coconut source)
    var: Variable  #242 (line in Coconut source)
    ) -> GQLResult[Variable]:  #243 (line in Coconut source)
    """
    lookupAndValidateValueOnBody :: Variables -> VALIDATION_MODE -> Variable RAW -> BaseValidator (Variable VALID)
    """  #246 (line in Coconut source)
    _coconut_where_ctx_0 = outer.inScope(position=Just(var.variablePosition))  #250 (line in Coconut source)
    _coconut_where_found_0 = given.get(var.variableName)  #251 (line in Coconut source)

    @_coconut_tco  #253 (line in Coconut source)
    def _coconut_where_validate_0(tp: TypeDefinition,  #254 (line in Coconut source)
        is_default: bool,  #255 (line in Coconut source)
        value: Value  #256 (line in Coconut source)
        ) -> GQLResult[Value]:  #257 (line in Coconut source)
        return _coconut_tail_call_of(validateByType)(  #258 (line in Coconut source)
            _coconut_where_ctx_0._replace(source=SourceVariable(var, is_default)),  #259 (line in Coconut source)
            var.variableType.typeWrappers,  #260 (line in Coconut source)
            tp,  #261 (line in Coconut source)
            value)  #262 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_where_validate_0, None,  #253 (line in Coconut source)
        lambda: {"TypeDefinition": lambda: TypeDefinition,  #254 (line in Coconut source)
        "bool": lambda: bool, "Value": lambda: Value,  #255 (line in Coconut source)
        "GQLResult": lambda: GQLResult})  #257 (line in Coconut source)


    @_coconut_tco  #265 (line in Coconut source)
    def _coconut_where_resolve_0(tp: TypeDefinition) -> GQLResult[Value]:  #265 (line in Coconut source)
        _coconut_case_match_to_0 = (_coconut_where_found_0, var.variableValue)  #266 (line in Coconut source)
        if not TYPE_CHECKING:  #267 (line in Coconut source)
            _coconut_match_temp_29 = _coconut_sentinel  #267 (line in Coconut source)
        _coconut_case_match_check_0 = False  # type: _coconut.bool  #267 (line in Coconut source)
        if not TYPE_CHECKING:  #267 (line in Coconut source)
            _coconut_case_fact_1 = _coconut.len(_coconut_case_match_to_0) if (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0)) else -1  #267 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_1 == 2:  #267 (line in Coconut source)
            if TYPE_CHECKING:  #267 (line in Coconut source)
                _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #267 (line in Coconut source)
                _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_0,)))  #267 (line in Coconut source)
                _coconut_match_set_name_default = _coconut.unmatched  #267 (line in Coconut source)
                default = _coconut.unmatched  #267 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_0) == 2) and (_coconut_case_match_to_0[0] is None):  #267 (line in Coconut source)
                _coconut_match_temp_30 = _coconut_case_match_to_0[1]  #267 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_30, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #267 (line in Coconut source)
                    _coconut_match_temp_29 = _coconut_match_fields(_coconut_match_temp_30, Just, 'Just', 1)  # type: _coconut_matched_fields  #267 (line in Coconut source)
                    if _coconut_match_temp_29 is not None:  #267 (line in Coconut source)
                        _coconut_match_set_name_default = _coconut_match_temp_29[0]  #267 (line in Coconut source)
                        _coconut_case_match_check_0 = True  #267 (line in Coconut source)
            if _coconut_case_match_check_0:  #267 (line in Coconut source)
                default = _coconut_match_set_name_default  #267 (line in Coconut source)
            if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #267 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (None, Just(default))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #267 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #267 (line in Coconut source)
            return _coconut_tail_call_of(_coconut_where_validate_0)(tp, True, default)  #267 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #268 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_1 == 2:  #268 (line in Coconut source)
                if TYPE_CHECKING:  #268 (line in Coconut source)
                    _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #268 (line in Coconut source)
                    assert not _coconut.isinstance(_coconut_case_match_to_0[1], _coconut.unhandled_data_type(Just, 1)[0] or Just)  #268 (line in Coconut source)
                    _coconut_case_match_to_0 = (_coconut_case_match_to_0[0], _coconut_case_match_to_0[1])  #268 (line in Coconut source)
                    _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_0,)))  #268 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_0) == 2) and (_coconut_case_match_to_0[0] is None):  #268 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #268 (line in Coconut source)
                if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #268 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (None, _)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #268 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #268 (line in Coconut source)
                if var.variableType.isNullable() or _coconut_where_ctx_0.config.validationMode == WITHOUT_VARIABLES:  #270 (line in Coconut source)
                    return _coconut_tail_call_of(Success)(Null())  #269 (line in Coconut source)
                return _coconut_tail_call_of(_coconut_where_ctx_0.fail)(at(  #272 (line in Coconut source)
                        f'Variable {quoted("$" + var.variableName)} of required type'  #273 (line in Coconut source)
                        + f" {quoted(render(var.variableType))} was not provided.",  #274 (line in Coconut source)
                        var.variablePosition))  #275 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #278 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_1 == 2:  #278 (line in Coconut source)
                if TYPE_CHECKING:  #278 (line in Coconut source)
                    _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #278 (line in Coconut source)
                    assert _coconut_case_match_to_0[0] is not None  #278 (line in Coconut source)
                    _coconut_case_match_to_0 = (_coconut_case_match_to_0[0], _coconut_case_match_to_0[1])  #278 (line in Coconut source)
                    _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_0,)))  #278 (line in Coconut source)
                    _coconut_match_set_name_value = _coconut.unmatched  #278 (line in Coconut source)
                    value = _coconut.unmatched  #278 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_0) == 2):  #278 (line in Coconut source)
                    _coconut_match_set_name_value = _coconut_case_match_to_0[0]  #278 (line in Coconut source)
                    _coconut_match_temp_31 = _coconut_case_match_to_0[1]  #278 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_31, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #278 (line in Coconut source)
                        _coconut_match_temp_32 = _coconut_match_fields(_coconut_match_temp_31, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #278 (line in Coconut source)
                        if _coconut_match_temp_32 is not None:  #278 (line in Coconut source)
                            _coconut_case_match_check_0 = True  #278 (line in Coconut source)
                if _coconut_case_match_check_0:  #278 (line in Coconut source)
                    value = _coconut_match_set_name_value  #278 (line in Coconut source)
                if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #278 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (value, Nothing())\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #278 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #278 (line in Coconut source)
                return _coconut_tail_call_of(_coconut_where_validate_0)(tp, False, value)  #278 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #279 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_1 == 2:  #279 (line in Coconut source)
                if TYPE_CHECKING:  #279 (line in Coconut source)
                    _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #279 (line in Coconut source)
                    assert _coconut_case_match_to_0[0] is not None  #279 (line in Coconut source)
                    assert not _coconut.isinstance(_coconut_case_match_to_0[1], _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing)  #279 (line in Coconut source)
                    _coconut_case_match_to_0 = (_coconut_case_match_to_0[0], _coconut_case_match_to_0[1])  #279 (line in Coconut source)
                    _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_0,)))  #279 (line in Coconut source)
                    _coconut_match_set_name_value = _coconut.unmatched  #279 (line in Coconut source)
                    _coconut_match_set_name_default = _coconut.unmatched  #279 (line in Coconut source)
                    value = _coconut.unmatched  #279 (line in Coconut source)
                    default = _coconut.unmatched  #279 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_0) == 2):  #279 (line in Coconut source)
                    _coconut_match_set_name_value = _coconut_case_match_to_0[0]  #279 (line in Coconut source)
                    _coconut_match_temp_33 = _coconut_case_match_to_0[1]  #279 (line in Coconut source)
                    if (not TYPE_CHECKING and _coconut_match_temp_29 is _coconut_match_temp_33 or _coconut.isinstance(_coconut_match_temp_33, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just))):  #279 (line in Coconut source)
                        _coconut_match_temp_34 = _coconut_match_fields(_coconut_match_temp_33, Just, 'Just', 1) if TYPE_CHECKING or _coconut_match_temp_29 is not _coconut_match_temp_33 else _coconut_match_temp_33  # type: _coconut_matched_fields  #279 (line in Coconut source)
                        if _coconut_match_temp_34 is not None:  #279 (line in Coconut source)
                            _coconut_match_set_name_default = _coconut_match_temp_34[0]  #279 (line in Coconut source)
                            _coconut_case_match_check_0 = True  #279 (line in Coconut source)
                if _coconut_case_match_check_0:  #279 (line in Coconut source)
                    value = _coconut_match_set_name_value  #279 (line in Coconut source)
                    default = _coconut_match_set_name_default  #279 (line in Coconut source)
                if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #279 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (value, Just(default))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #279 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #279 (line in Coconut source)
                return _coconut_tail_call_of(_coconut_where_validate_0(tp, True, default)  #280 (line in Coconut source)
                    .__fmap__(const(ident))  #281 (line in Coconut source)
                    .__ap__)(_coconut_where_validate_0(tp, False, value))  #282 (line in Coconut source)


        if _coconut_case_match_check_0 is False:  #266 (line in Coconut source)
            if TYPE_CHECKING:  #266 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #266 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) and _coconut.len(_coconut_case_match_to_0) == 2:  #266 (line in Coconut source)
                    _coconut_exhaustiveness_field_0 = _coconut_case_match_to_0[0]  #266 (line in Coconut source)
                    _coconut_exhaustiveness_field_1 = _coconut_case_match_to_0[1]  #266 (line in Coconut source)
                    if _coconut_exhaustiveness_field_0 is None:  #266 (line in Coconut source)
                        _coconut.match_already_handled()  #266 (line in Coconut source)
                    else:  #266 (line in Coconut source)
                        _coconut.match_unhandled(_coconut_exhaustiveness_field_0)  #266 (line in Coconut source)
                        if _coconut.isinstance(_coconut_exhaustiveness_field_1, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing) or _coconut.isinstance(_coconut_exhaustiveness_field_1, _coconut.unhandled_data_type(Just, 1)[0] or Just):  #266 (line in Coconut source)
                            _coconut.match_already_handled()  #266 (line in Coconut source)
                        else:  #266 (line in Coconut source)
                            _coconut.match_must_be_total(_coconut_exhaustiveness_field_1)  #266 (line in Coconut source)
                            _coconut.match_unhandled(_coconut_exhaustiveness_field_1)  #266 (line in Coconut source)
                else:  #266 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut.tuple_leftover(_coconut_case_match_to_0, _coconut_case_match_to_0 if not _coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #266 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_case_match_to_0)  #266 (line in Coconut source)

        raise _coconut_MatchError('match (found, var.variableValue):', _coconut_case_match_to_0)  #266 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_where_resolve_0, None, lambda: {"TypeDefinition": lambda: TypeDefinition, "GQLResult": lambda: GQLResult, "Value": lambda: Value})  #265 (line in Coconut source)


    return _coconut_tail_call_of(_input_type(_coconut_where_ctx_0, var).__bind__(_coconut_where_resolve_0).__fmap__)(  #247 (line in Coconut source)
        lambda value: var._replace(variableValue=Just(value)))  #248 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_resolve_variable)  #239 (line in Coconut source)


@_coconut_tco  #286 (line in Coconut source)
def _input_type(ctx: Context, var: Variable) -> GQLResult[TypeDefinition]:  #286 (line in Coconut source)
    _coconut_where_name_0 = var.variableType.typeConName  #295 (line in Coconut source)


    # Fragments:


    _coconut_case_match_to_1 = ctx.schema.lookupType(_coconut_where_name_0)  #287 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #288 (line in Coconut source)
    if TYPE_CHECKING:  #288 (line in Coconut source)
        _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #288 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_1, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #288 (line in Coconut source)
        _coconut_match_temp_35 = _coconut_match_fields(_coconut_case_match_to_1, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #288 (line in Coconut source)
        if _coconut_match_temp_35 is not None:  #288 (line in Coconut source)
            _coconut_case_match_check_1 = True  #288 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #288 (line in Coconut source)
        return _coconut_tail_call_of(_unknown)(ctx, "type", Ref(_coconut_where_name_0, var.variablePosition))  #288 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #289 (line in Coconut source)
        if TYPE_CHECKING:  #289 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #289 (line in Coconut source)
            _coconut_match_set_name_tp = _coconut.unmatched  #289 (line in Coconut source)
            tp = _coconut.unmatched  #289 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #289 (line in Coconut source)
            _coconut_match_temp_36 = _coconut_match_fields(_coconut_case_match_to_1, Just, 'Just', 1)  # type: _coconut_matched_fields  #289 (line in Coconut source)
            if _coconut_match_temp_36 is not None:  #289 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_36[0]  #289 (line in Coconut source)
                _coconut_case_match_check_1 = True  #289 (line in Coconut source)
        if _coconut_case_match_check_1:  #289 (line in Coconut source)
            tp = _coconut_match_set_name_tp  #289 (line in Coconut source)
        if _coconut_case_match_check_1 and not (isInputType(tp.typeContent)):  #289 (line in Coconut source)
            _coconut_case_match_check_1 = False  #289 (line in Coconut source)

        if _coconut_case_match_check_1 is True:  #289 (line in Coconut source)
            if TYPE_CHECKING:  #289 (line in Coconut source)
                assert isInputType(tp.typeContent)  #289 (line in Coconut source)
            return _coconut_tail_call_of(Success)(tp)  #289 (line in Coconut source)
    return _coconut_tail_call_of(ctx.fail)(at(  #290 (line in Coconut source)
        f'Variable {quoted("$" + var.variableName)} cannot be non-input type {quoted(_coconut_where_name_0)}.',  #291 (line in Coconut source)
        var.variablePosition))  #292 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_input_type)  #286 (line in Coconut source)


@_coconut_tco  #301 (line in Coconut source)
def _wrong_type(  #301 (line in Coconut source)
    name: Maybe[str],  #302 (line in Coconut source)
    fragment: Fragment,  #303 (line in Coconut source)
    place: T.Any,  #304 (line in Coconut source)
    allowed: _coconut.typing.Sequence[str]  #305 (line in Coconut source)
    ) -> GQLError:  #306 (line in Coconut source)
    return _coconut_tail_call_of(at)(  #306 (line in Coconut source)
        f'Fragment {maybe("", lambda x: quoted(x) + " ", name)}cannot be spread here as objects of type'  #307 (line in Coconut source)
        + f" {manyQuoted(allowed)} can never be of type {quoted(fragment.fragmentType)}.",  #308 (line in Coconut source)
        place)  #309 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_wrong_type)  #301 (line in Coconut source)


@_coconut_tco  #313 (line in Coconut source)
def _spread(ctx: Context, allowed: _coconut.typing.Sequence[str], ref: Ref) -> GQLResult[UnionTag]:  #313 (line in Coconut source)
    """
    validateSpread :: … -> [TypeName] -> Ref FragmentName -> FragmentValidator s UnionTag
    """  #316 (line in Coconut source)
    fragment: _coconut.typing.Optional[Fragment] = ctx.local.fragments.get(ref.refName)  #317 (line in Coconut source)
    if fragment is None:  #318 (line in Coconut source)
        return _coconut_tail_call_of(_unknown)(ctx, "Fragment", ref)  #319 (line in Coconut source)
    if fragment.fragmentType not in allowed:  #320 (line in Coconut source)
        return _coconut_tail_call_of(ctx.fail)(  #321 (line in Coconut source)
            _wrong_type(Just(ref.refName), fragment, ref.refPosition, allowed))  #322 (line in Coconut source)
    return _coconut_tail_call_of(_fragment_selection(ctx, fragment).__fmap__)(  #324 (line in Coconut source)
        lambda selections: UnionTag(fragment.fragmentType, [  #325 (line in Coconut source)
            T.cast(T.Any, x)._replace(selectionOrigin=Just(ref.refName))  #326 (line in Coconut source)
            for x in selections]))  #327 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_spread)  #313 (line in Coconut source)


@_coconut_tco  #332 (line in Coconut source)
def _fragment_selection(ctx: Context, fragment: Fragment) -> GQLResult[Selections]:  #332 (line in Coconut source)
    """
    validateFragmentSelection :: Fragment RAW -> FragmentValidator s (SelectionSet VALID)
    -- a fragment that was defined has been validated already, by itself
    """  #336 (line in Coconut source)
    if (_coconut.isinstance)(ctx.local, _Validated) and fragment.fragmentName in ctx.local.fragments:  #339 (line in Coconut source)
        return _coconut_tail_call_of(Success)(fragment.fragmentSelection)  #338 (line in Coconut source)
    return _coconut_tail_call_of(_validate_fragment)(ctx, fragment)  #341 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_fragment_selection)  #332 (line in Coconut source)


class _Validated(OperationContext):  #345 (line in Coconut source)
    """What there is once the fragments have been validated."""  #346 (line in Coconut source)


@_coconut_tco  #349 (line in Coconut source)
def _validate_fragment(ctx: Context, fragment: Fragment) -> GQLResult[Selections]:  #349 (line in Coconut source)
    _coconut_case_match_to_2 = ctx.schema.lookupType(fragment.fragmentType)  #350 (line in Coconut source)
    if not TYPE_CHECKING:  #351 (line in Coconut source)
        _coconut_match_temp_37 = _coconut_match_temp_38 = _coconut_sentinel  #351 (line in Coconut source)
    _coconut_case_match_check_2 = False  # type: _coconut.bool  #351 (line in Coconut source)
    if TYPE_CHECKING:  #351 (line in Coconut source)
        _coconut_case_match_to_2_orig = _coconut_case_match_to_2  #351 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_2, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #351 (line in Coconut source)
        _coconut_match_temp_39 = _coconut_match_fields(_coconut_case_match_to_2, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #351 (line in Coconut source)
        if _coconut_match_temp_39 is not None:  #351 (line in Coconut source)
            _coconut_case_match_check_2 = True  #351 (line in Coconut source)
    if _coconut_case_match_check_2 is True:  #351 (line in Coconut source)
        return _coconut_tail_call_of(_unknown)(ctx, "type", Ref(fragment.fragmentType, fragment.fragmentPosition))  #352 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #353 (line in Coconut source)
        if not TYPE_CHECKING:  #353 (line in Coconut source)
            _coconut_case_fact_2 = _coconut.isinstance(_coconut_case_match_to_2, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just))  #353 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_2:  #353 (line in Coconut source)
            if TYPE_CHECKING:  #353 (line in Coconut source)
                _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #353 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut.unmatched  #353 (line in Coconut source)
                tp = _coconut.unmatched  #353 (line in Coconut source)
            if (not TYPE_CHECKING or _coconut.isinstance(_coconut_case_match_to_2, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just))):  #353 (line in Coconut source)
                _coconut_match_temp_37 = _coconut_match_fields(_coconut_case_match_to_2, Just, 'Just', 1)  # type: _coconut_matched_fields  #353 (line in Coconut source)
                if _coconut_match_temp_37 is not None:  #353 (line in Coconut source)
                    _coconut_match_set_name_tp = _coconut_match_temp_37[0]  #353 (line in Coconut source)
                    _coconut_match_temp_40 = _coconut_match_temp_37[0]  #353 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_40, TypeDefinition if TYPE_CHECKING or _coconut_type(TypeDefinition) is _coconut_type else _coconut_checkable(TypeDefinition)):  #353 (line in Coconut source)
                        _coconut_match_temp_38 = _coconut_match_fields(_coconut_match_temp_40, TypeDefinition, 'TypeDefinition', 2, star=True)  #353 (line in Coconut source)
                        if _coconut_match_temp_38 is not None:  #353 (line in Coconut source)
                            _coconut_match_temp_41 = _coconut_match_temp_38[1]  #353 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_41, DataObject if TYPE_CHECKING or _coconut_type(DataObject) is _coconut_type else _coconut_checkable(DataObject)):  #353 (line in Coconut source)
                                _coconut_match_temp_42 = _coconut_match_fields(_coconut_match_temp_41, DataObject, 'DataObject', 2)  # type: _coconut_matched_fields  #353 (line in Coconut source)
                                if _coconut_match_temp_42 is not None:  #353 (line in Coconut source)
                                    _coconut_case_match_check_2 = True  #353 (line in Coconut source)
            if _coconut_case_match_check_2:  #353 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #353 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #353 (line in Coconut source)
            if TYPE_CHECKING:  #353 (line in Coconut source)
                assert _coconut.isinstance(tp, TypeDefinition)  #353 (line in Coconut source)
            return _coconut_tail_call_of(_validate_set)(ctx, tp, fragment.fragmentSelection)  #354 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #355 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_2:  #355 (line in Coconut source)
            if TYPE_CHECKING:  #355 (line in Coconut source)
                _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #355 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut.unmatched  #355 (line in Coconut source)
                tp = _coconut.unmatched  #355 (line in Coconut source)
            if (not TYPE_CHECKING or _coconut.isinstance(_coconut_case_match_to_2, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just))):  #355 (line in Coconut source)
                _coconut_match_temp_43 = _coconut_match_fields(_coconut_case_match_to_2, Just, 'Just', 1) if TYPE_CHECKING or _coconut_match_temp_37 is not _coconut_case_match_to_2 else _coconut_case_match_to_2  # type: _coconut_matched_fields  #355 (line in Coconut source)
                if _coconut_match_temp_43 is not None:  #355 (line in Coconut source)
                    _coconut_match_set_name_tp = _coconut_match_temp_43[0]  #355 (line in Coconut source)
                    _coconut_match_temp_44 = _coconut_match_temp_43[0]  #355 (line in Coconut source)
                    if (not TYPE_CHECKING and _coconut_match_temp_38 is _coconut_match_temp_44 or _coconut.isinstance(_coconut_match_temp_44, TypeDefinition if TYPE_CHECKING or _coconut_type(TypeDefinition) is _coconut_type else _coconut_checkable(TypeDefinition))):  #355 (line in Coconut source)
                        _coconut_match_temp_45 = _coconut_match_fields(_coconut_match_temp_44, TypeDefinition, 'TypeDefinition', 2, star=True) if TYPE_CHECKING or _coconut_match_temp_38 is not _coconut_match_temp_44 else _coconut_match_temp_44  #355 (line in Coconut source)
                        if _coconut_match_temp_45 is not None:  #355 (line in Coconut source)
                            _coconut_match_temp_46 = _coconut_match_temp_45[1]  #355 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_46, DataInterface if TYPE_CHECKING or _coconut_type(DataInterface) is _coconut_type else _coconut_checkable(DataInterface)):  #355 (line in Coconut source)
                                _coconut_match_temp_47 = _coconut_match_fields(_coconut_match_temp_46, DataInterface, 'DataInterface', 1)  # type: _coconut_matched_fields  #355 (line in Coconut source)
                                if _coconut_match_temp_47 is not None:  #355 (line in Coconut source)
                                    _coconut_case_match_check_2 = True  #355 (line in Coconut source)
            if _coconut_case_match_check_2:  #355 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #355 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #355 (line in Coconut source)
            if TYPE_CHECKING:  #355 (line in Coconut source)
                assert _coconut.isinstance(tp, TypeDefinition)  #355 (line in Coconut source)
            return _coconut_tail_call_of(_validate_set)(ctx, tp, fragment.fragmentSelection)  #356 (line in Coconut source)
    return _coconut_tail_call_of(ctx.fail)(at(  #357 (line in Coconut source)
        f"Fragment {quoted(fragment.fragmentName)} cannot condition on non composite type"  #358 (line in Coconut source)
        + f" {quoted(fragment.fragmentType)}.",  #359 (line in Coconut source)
        fragment.fragmentPosition))  #360 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_validate_fragment)  #349 (line in Coconut source)


@_coconut_tco  #364 (line in Coconut source)
def _validate_definition(ctx: Context, fragment: Fragment) -> GQLResult[Fragment]:  #364 (line in Coconut source)
    return _coconut_tail_call_of(_validate_fragment(ctx, fragment).__fmap__(  #365 (line in Coconut source)
        lambda found: lambda directives: fragment._replace(  #366 (line in Coconut source)
            fragmentSelection=found, fragmentDirectives=directives)  #367 (line in Coconut source)
        ).__ap__)(validateDirectives(ctx, "FRAGMENT_DEFINITION", fragment.fragmentDirectives))  #369 (line in Coconut source)


# Selections:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_validate_definition)  #364 (line in Coconut source)


@_coconut_tco  #375 (line in Coconut source)
def _validate_set(  #375 (line in Coconut source)
    ctx: Context,  #376 (line in Coconut source)
    tp: TypeDefinition,  #377 (line in Coconut source)
    selections: Selections  #378 (line in Coconut source)
    ) -> GQLResult[Selections]:  #379 (line in Coconut source)
    """
    validateSelectionSet :: TypeDefinition IMPLEMENTABLE VALID -> SelectionSet RAW -> FragmentValidator s (SelectionSet VALID)
    """  #382 (line in Coconut source)
    return _coconut_tail_call_of(each(_coconut_partial(_validate_selection, ctx, tp), selections).__bind__)(  #383 (line in Coconut source)
        lambda found: mergeSets([xs.x for xs in found if (isinstance)(xs, Just)]))  #384 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_validate_set)  #375 (line in Coconut source)


@_coconut_tco  #388 (line in Coconut source)
def _if_included(  #388 (line in Coconut source)
    ctx: Context,  #389 (line in Coconut source)
    location: DirectiveLocation,  #390 (line in Coconut source)
    directives: Directives,  #391 (line in Coconut source)
    validate: _coconut.typing.Callable[[Directives], GQLResult[Selections]]  #392 (line in Coconut source)
    ) -> GQLResult[Maybe[Selections]]:  #393 (line in Coconut source)
    """
    processSelectionDirectives :: … -> FragmentValidator s (Maybe (SelectionSet VALID))
    """  #396 (line in Coconut source)
    return _coconut_tail_call_of(validateDirectives(ctx, location, directives).__bind__)(  #397 (line in Coconut source)
        lambda found: shouldInclude(ctx, found).__bind__(  #398 (line in Coconut source)
            lambda include: validate(found).__fmap__(lambda xs: Just(xs) if include else nothing)))  #399 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_if_included)  #388 (line in Coconut source)


if TYPE_CHECKING:  #404 (line in Coconut source)
    @_coconut_tco  #404 (line in Coconut source)
    def _validate_selection(outer: Context, tp: TypeDefinition, x: Selection) -> GQLResult[Maybe[Selections]]:  #404 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #404 (line in Coconut source)
            if _coconut.isinstance(x, _coconut.unhandled_data_type(Field, 7)[0] or Field) or _coconut.isinstance(x, _coconut.unhandled_data_type(Spread, 2)[0] or Spread) or _coconut.isinstance(x, _coconut.unhandled_data_type(InlineFragment, 1)[0] or InlineFragment):  #404 (line in Coconut source)
                pass  #404 (line in Coconut source)
            else:  #404 (line in Coconut source)
                _coconut.match_must_be_total(x)  #404 (line in Coconut source)
        _coconut_case_fields_10 = _coconut_match_fields(None, Field, 'Field', 7)  # type: _coconut_matched_fields  #410 (line in Coconut source)
        _coconut_case_fields_11 = _coconut_match_fields(None, Spread, 'Spread', 2)  # type: _coconut_matched_fields  #427 (line in Coconut source)
        _coconut_case_fields_12 = _coconut_match_fields(None, InlineFragment, 'InlineFragment', 1)  # type: _coconut_matched_fields  #435 (line in Coconut source)
        if _coconut.isinstance(x, Field):  #413 (line in Coconut source)
            place = _coconut.data_fields_tuple(_coconut.fields_of(Field)(x))[0]  #413 (line in Coconut source)
            name = _coconut.data_fields_tuple(_coconut.fields_of(Field)(x))[2]  #413 (line in Coconut source)
            args = _coconut.data_fields_tuple(_coconut.fields_of(Field)(x))[3]  #413 (line in Coconut source)
            _coconut_case_directives_2 = _coconut.data_fields_tuple(_coconut.fields_of(Field)(x))[4]  #413 (line in Coconut source)
            content = _coconut.data_fields_tuple(_coconut.fields_of(Field)(x))[5]  #413 (line in Coconut source)
            _coconut_case_x_0 = x  #410 (line in Coconut source)
            _coconut_where_ctx_1 = outer.onType(tp).inScope(fieldName=name, position=Just(place))  #426 (line in Coconut source)
            def _coconut_lambda_builder_0(_coconut_lambda_locals_0, _coconut_lambda_refs_0):  #410 (line in Coconut source)
                if TYPE_CHECKING:  #410 (line in Coconut source)
                    found = _coconut.typing.cast(_coconut.typing.Any, None)  #410 (line in Coconut source)
                else:  #410 (line in Coconut source)
                    try: found = _coconut_lambda_locals_0['found'] if 'found' in _coconut_lambda_locals_0 else _coconut_lambda_refs_0()[0]()  #410 (line in Coconut source)
                    except _coconut.NameError: pass  #410 (line in Coconut source)
                if TYPE_CHECKING:  #410 (line in Coconut source)
                    _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([([T.cast(T.Any, _coconut_case_x_0)._replace(  #419 (line in Coconut source)
                                selectionArguments=valid,  #420 (line in Coconut source)
                                selectionDirectives=found,  #421 (line in Coconut source)
                                selectionContent=inside),]) for  #422 (line in Coconut source)
                            [valid, inside] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #419 (line in Coconut source)
                else:  #410 (line in Coconut source)
                    @_coconut_match_params('1 _coconut_match_arg_0')  #410 (line in Coconut source)
                    def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #410 (line in Coconut source)
                        if TYPE_CHECKING:  #410 (line in Coconut source)
                            _coconut_match_set_name_valid = _coconut.unmatched  #410 (line in Coconut source)
                            _coconut_match_set_name_inside = _coconut.unmatched  #410 (line in Coconut source)
                            valid = _coconut.unmatched  #410 (line in Coconut source)
                            inside = _coconut.unmatched  #410 (line in Coconut source)
                        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #419 (line in Coconut source)

                        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #410 (line in Coconut source)
                        if not (_coconut_match_args_len == 1):  #410 (line in Coconut source)
                            raise _coconut_FunctionMatchError('def ((valid, inside))', _coconut_match_args, _coconut_match_kwargs)  #410 (line in Coconut source)
                        _coconut_match_temp_48 = _coconut_match_args[0]  #410 (line in Coconut source)
                        if not (((_coconut.isinstance(_coconut_match_temp_48, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_48, _coconut.list) or _coconut.isinstance(_coconut_match_temp_48, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_48, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_48) == 2)):  #410 (line in Coconut source)
                            raise _coconut_FunctionMatchError('def ((valid, inside))', _coconut_match_args, _coconut_match_kwargs)  #410 (line in Coconut source)
                        _coconut_match_set_name_valid = _coconut_match_temp_48[0]  #410 (line in Coconut source)
                        _coconut_match_set_name_inside = _coconut_match_temp_48[1]  #410 (line in Coconut source)
                        if _coconut_match_kwargs:  #410 (line in Coconut source)
                            raise _coconut_FunctionMatchError('def ((valid, inside))', _coconut_match_args, _coconut_match_kwargs)  #410 (line in Coconut source)
                        valid = _coconut_match_set_name_valid  #410 (line in Coconut source)
                        inside = _coconut_match_set_name_inside  #410 (line in Coconut source)
                        if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_48, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_48, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_48, _coconut.str_like_types)):  #410 (line in Coconut source)
                            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((valid, inside))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #410 (line in Coconut source)
                        return [T.cast(T.Any, _coconut_case_x_0)._replace(  #419 (line in Coconut source)
                                    selectionArguments=valid,  #420 (line in Coconut source)
                                    selectionDirectives=found,  #421 (line in Coconut source)
                                    selectionContent=inside),]  #422 (line in Coconut source)

                return _coconut_lambda_0  #410 (line in Coconut source)
            return _if_included(  #414 (line in Coconut source)
                _coconut_where_ctx_1,  #415 (line in Coconut source)
                "FIELD",  #416 (line in Coconut source)
                _coconut_case_directives_2, lambda found: _validate_content(_coconut_where_ctx_1, tp, Ref(name, place), args, content).__fmap__(  #418 (line in Coconut source)
                    ((lambda _coconut_lambda_arg_0: ([([T.cast(T.Any, _coconut_case_x_0)._replace(  #419 (line in Coconut source)
                        selectionArguments=valid,  #420 (line in Coconut source)
                        selectionDirectives=found,  #421 (line in Coconut source)
                        selectionContent=inside),]) for  #422 (line in Coconut source)
                    [valid, inside] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_builder_0(_coconut.locals(), TYPE_CHECKING or (lambda: (lambda: found, ))))))  #419 (line in Coconut source)

        if _coconut.isinstance(x, Spread):  #427 (line in Coconut source)
            _coconut_case_directives_3 = _coconut.data_fields_tuple(_coconut.fields_of(Spread)(x))[0]  #427 (line in Coconut source)
            ref = _coconut.data_fields_tuple(_coconut.fields_of(Spread)(x))[1]  #427 (line in Coconut source)
            _coconut_case_ctx_0 = outer  #427 (line in Coconut source)
            return _if_included(  #427 (line in Coconut source)
                _coconut_case_ctx_0,  #428 (line in Coconut source)
                "FRAGMENT_SPREAD",  #429 (line in Coconut source)
                _coconut_case_directives_3, lambda _: _spread(_coconut_case_ctx_0, _coconut_case_ctx_0.schema.possibleTypes(tp), ref).__fmap__(  #431 (line in Coconut source)
                    ((lambda _coconut_obj: _coconut_obj.unionTagSelection) if TYPE_CHECKING else _coconut.operator.attrgetter("unionTagSelection"))))  #432 (line in Coconut source)
        if _coconut.isinstance(x, InlineFragment):  #435 (line in Coconut source)
            fragment = _coconut.data_fields_tuple(_coconut.fields_of(InlineFragment)(x))[0]  #435 (line in Coconut source)
            _coconut_case_ctx_1 = outer  #435 (line in Coconut source)
            return _if_included(  #435 (line in Coconut source)
                _coconut_case_ctx_1,  #436 (line in Coconut source)
                "INLINE_FRAGMENT",  #437 (line in Coconut source)
                fragment.fragmentDirectives,  #438 (line in Coconut source)
                lambda _: _inline(_coconut_case_ctx_1, _coconut_case_ctx_1.schema.possibleTypes(tp), fragment).__fmap__(  #439 (line in Coconut source)
                    ((lambda _coconut_obj: _coconut_obj.unionTagSelection) if TYPE_CHECKING else _coconut.operator.attrgetter("unionTagSelection"))))  #440 (line in Coconut source)


        raise _coconut.NotImplementedError  #404 (line in Coconut source)
else:  #404 (line in Coconut source)
    @_coconut_tco  #404 (line in Coconut source)
    @_coconut_match_params('0 outer, tp, x', {"outer": 'Context', "tp": 'TypeDefinition', "x": 'Selection', "return": 'GQLResult[Maybe[Selections]]'})  #404 (line in Coconut source)
    def _validate_selection(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #404 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #404 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #404 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #404 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #404 (line in Coconut source)
        if not _coconut_match_check_4:  #410 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #410 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("outer" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("tp" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)):  #410 (line in Coconut source)
                _coconut_match_temp_49 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("outer")  #410 (line in Coconut source)
                _coconut_match_temp_50 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("tp")  #410 (line in Coconut source)
                _coconut_match_temp_51 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #410 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_51,  #410 (line in Coconut source)
                    Field if TYPE_CHECKING or _coconut_type(Field) is _coconut_type else _coconut_checkable(Field)):  #413 (line in Coconut source)
                    _coconut_match_set_name_outer = _coconut_match_temp_49  #410 (line in Coconut source)
                    _coconut_match_set_name_tp = _coconut_match_temp_50  #410 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_51  #410 (line in Coconut source)
                    _coconut_match_temp_52 = _coconut_match_fields(_coconut_match_temp_51, Field, 'Field', 7)  # type: _coconut_matched_fields  #410 (line in Coconut source)
                    if _coconut_match_temp_52 is not None:  #410 (line in Coconut source)
                        _coconut_match_set_name_place = _coconut_match_temp_52[0]  #410 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_52[2]  #410 (line in Coconut source)
                        _coconut_match_set_name_args = _coconut_match_temp_52[3]  #410 (line in Coconut source)
                        _coconut_match_set_name_directives = _coconut_match_temp_52[4]  #410 (line in Coconut source)
                        _coconut_match_set_name_content = _coconut_match_temp_52[5]  #410 (line in Coconut source)
                        if not _coconut_match_kwargs:  #410 (line in Coconut source)
                            _coconut_match_check_4 = True  #410 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_52 is None:  #410 (line in Coconut source)
                        _coconut_match_check_4 = None  #410 (line in Coconut source)
                        _coconut_match_left_out_3 = (_coconut_match_temp_51, Field, 'Field', 7, ())  #410 (line in Coconut source)
            if _coconut_match_check_4:  #410 (line in Coconut source)
                outer = _coconut_match_set_name_outer  #410 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #410 (line in Coconut source)
                x = _coconut_match_set_name_x  #410 (line in Coconut source)
                place = _coconut_match_set_name_place  #410 (line in Coconut source)
                name = _coconut_match_set_name_name  #410 (line in Coconut source)
                args = _coconut_match_set_name_args  #410 (line in Coconut source)
                directives = _coconut_match_set_name_directives  #410 (line in Coconut source)
                content = _coconut_match_set_name_content  #410 (line in Coconut source)

                _coconut_where_ctx_1 = outer.onType(tp).inScope(fieldName=name, position=Just(place))  #426 (line in Coconut source)
                def _coconut_lambda_builder_0(_coconut_lambda_locals_0, _coconut_lambda_refs_0):  #410 (line in Coconut source)
                    if TYPE_CHECKING:  #410 (line in Coconut source)
                        found = _coconut.typing.cast(_coconut.typing.Any, None)  #410 (line in Coconut source)
                    else:  #410 (line in Coconut source)
                        try: found = _coconut_lambda_locals_0['found'] if 'found' in _coconut_lambda_locals_0 else _coconut_lambda_refs_0()[0]()  #410 (line in Coconut source)
                        except _coconut.NameError: pass  #410 (line in Coconut source)
                    if TYPE_CHECKING:  #410 (line in Coconut source)
                        _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([([T.cast(T.Any, x)._replace(  #419 (line in Coconut source)
                                    selectionArguments=valid,  #420 (line in Coconut source)
                                    selectionDirectives=found,  #421 (line in Coconut source)
                                    selectionContent=inside),]) for  #422 (line in Coconut source)
                                [valid, inside] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #419 (line in Coconut source)
                    else:  #410 (line in Coconut source)
                        @_coconut_match_params('1 _coconut_match_arg_0')  #410 (line in Coconut source)
                        def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #410 (line in Coconut source)
                            if TYPE_CHECKING:  #410 (line in Coconut source)
                                _coconut_match_set_name_valid = _coconut.unmatched  #410 (line in Coconut source)
                                _coconut_match_set_name_inside = _coconut.unmatched  #410 (line in Coconut source)
                                valid = _coconut.unmatched  #410 (line in Coconut source)
                                inside = _coconut.unmatched  #410 (line in Coconut source)
                            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #419 (line in Coconut source)

                            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #410 (line in Coconut source)
                            if not (_coconut_match_args_len == 1):  #410 (line in Coconut source)
                                raise _coconut_FunctionMatchError('def ((valid, inside))', _coconut_match_args, _coconut_match_kwargs)  #410 (line in Coconut source)
                            _coconut_match_temp_48 = _coconut_match_args[0]  #410 (line in Coconut source)
                            if not (((_coconut.isinstance(_coconut_match_temp_48, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_48, _coconut.list) or _coconut.isinstance(_coconut_match_temp_48, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_48, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_48) == 2)):  #410 (line in Coconut source)
                                raise _coconut_FunctionMatchError('def ((valid, inside))', _coconut_match_args, _coconut_match_kwargs)  #410 (line in Coconut source)
                            _coconut_match_set_name_valid = _coconut_match_temp_48[0]  #410 (line in Coconut source)
                            _coconut_match_set_name_inside = _coconut_match_temp_48[1]  #410 (line in Coconut source)
                            if _coconut_match_kwargs:  #410 (line in Coconut source)
                                raise _coconut_FunctionMatchError('def ((valid, inside))', _coconut_match_args, _coconut_match_kwargs)  #410 (line in Coconut source)
                            valid = _coconut_match_set_name_valid  #410 (line in Coconut source)
                            inside = _coconut_match_set_name_inside  #410 (line in Coconut source)
                            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_48, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_48, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_48, _coconut.str_like_types)):  #410 (line in Coconut source)
                                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((valid, inside))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #410 (line in Coconut source)
                            return [T.cast(T.Any, x)._replace(  #419 (line in Coconut source)
                                        selectionArguments=valid,  #420 (line in Coconut source)
                                        selectionDirectives=found,  #421 (line in Coconut source)
                                        selectionContent=inside),]  #422 (line in Coconut source)

                    return _coconut_lambda_0  #410 (line in Coconut source)
                return _coconut_tail_call_of(_if_included)(  #414 (line in Coconut source)
                    _coconut_where_ctx_1,  #415 (line in Coconut source)
                    "FIELD",  #416 (line in Coconut source)
                    directives,  #417 (line in Coconut source)
                    lambda found: _validate_content(_coconut_where_ctx_1, tp, Ref(name, place), args, content).__fmap__(  #418 (line in Coconut source)
                        ((lambda _coconut_lambda_arg_0: ([([T.cast(T.Any, x)._replace(  #419 (line in Coconut source)
                            selectionArguments=valid,  #420 (line in Coconut source)
                            selectionDirectives=found,  #421 (line in Coconut source)
                            selectionContent=inside),]) for  #422 (line in Coconut source)
                        [valid, inside] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_builder_0(_coconut.locals(), TYPE_CHECKING or (lambda: (lambda: found, ))))))  #419 (line in Coconut source)


        if not _coconut_match_check_4:  #427 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #427 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("ctx" not in _coconut_match_kwargs) and ("tp" not in _coconut_match_kwargs):  #427 (line in Coconut source)
                _coconut_match_set_name_ctx = _coconut_match_args[0]  #427 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_args[1]  #427 (line in Coconut source)
                _coconut_match_temp_53 = _coconut_match_args[2]  #427 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_53, Spread if TYPE_CHECKING or _coconut_type(Spread) is _coconut_type else _coconut_checkable(Spread)):  #427 (line in Coconut source)
                    _coconut_match_temp_54 = _coconut_match_fields(_coconut_match_temp_53, Spread, 'Spread', 2)  # type: _coconut_matched_fields  #427 (line in Coconut source)
                    if _coconut_match_temp_54 is not None:  #427 (line in Coconut source)
                        _coconut_match_set_name_directives = _coconut_match_temp_54[0]  #427 (line in Coconut source)
                        _coconut_match_set_name_ref = _coconut_match_temp_54[1]  #427 (line in Coconut source)
                        if not _coconut_match_kwargs:  #427 (line in Coconut source)
                            _coconut_match_check_4 = True  #427 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_54 is None:  #427 (line in Coconut source)
                        _coconut_match_check_4 = None  #427 (line in Coconut source)
                        _coconut_match_left_out_3 = (_coconut_match_temp_53, Spread, 'Spread', 2, ())  #427 (line in Coconut source)
            if _coconut_match_check_4:  #427 (line in Coconut source)
                ctx = _coconut_match_set_name_ctx  #427 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #427 (line in Coconut source)
                directives = _coconut_match_set_name_directives  #427 (line in Coconut source)
                ref = _coconut_match_set_name_ref  #427 (line in Coconut source)

                return _coconut_tail_call_of(_if_included)(  #427 (line in Coconut source)
                    ctx,  #428 (line in Coconut source)
                    "FRAGMENT_SPREAD",  #429 (line in Coconut source)
                    directives,  #430 (line in Coconut source)
                    lambda _: _spread(ctx, ctx.schema.possibleTypes(tp), ref).__fmap__(  #431 (line in Coconut source)
                        ((lambda _coconut_obj: _coconut_obj.unionTagSelection) if TYPE_CHECKING else _coconut.operator.attrgetter("unionTagSelection"))))  #432 (line in Coconut source)

        if not _coconut_match_check_4:  #435 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #435 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("ctx" not in _coconut_match_kwargs) and ("tp" not in _coconut_match_kwargs):  #435 (line in Coconut source)
                _coconut_match_set_name_ctx = _coconut_match_args[0]  #435 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_args[1]  #435 (line in Coconut source)
                _coconut_match_temp_55 = _coconut_match_args[2]  #435 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_55, InlineFragment if TYPE_CHECKING or _coconut_type(InlineFragment) is _coconut_type else _coconut_checkable(InlineFragment)):  #435 (line in Coconut source)
                    _coconut_match_temp_56 = _coconut_match_fields(_coconut_match_temp_55, InlineFragment, 'InlineFragment', 1)  # type: _coconut_matched_fields  #435 (line in Coconut source)
                    if _coconut_match_temp_56 is not None:  #435 (line in Coconut source)
                        _coconut_match_set_name_fragment = _coconut_match_temp_56[0]  #435 (line in Coconut source)
                        if not _coconut_match_kwargs:  #435 (line in Coconut source)
                            _coconut_match_check_4 = True  #435 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_56 is None:  #435 (line in Coconut source)
                        _coconut_match_check_4 = None  #435 (line in Coconut source)
                        _coconut_match_left_out_3 = (_coconut_match_temp_55, InlineFragment, 'InlineFragment', 1, ())  #435 (line in Coconut source)
            if _coconut_match_check_4:  #435 (line in Coconut source)
                ctx = _coconut_match_set_name_ctx  #435 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #435 (line in Coconut source)
                fragment = _coconut_match_set_name_fragment  #435 (line in Coconut source)

                return _coconut_tail_call_of(_if_included)(  #435 (line in Coconut source)
                    ctx,  #436 (line in Coconut source)
                    "INLINE_FRAGMENT",  #437 (line in Coconut source)
                    fragment.fragmentDirectives,  #438 (line in Coconut source)
                    lambda _: _inline(ctx, ctx.schema.possibleTypes(tp), fragment).__fmap__(  #439 (line in Coconut source)
                        ((lambda _coconut_obj: _coconut_obj.unionTagSelection) if TYPE_CHECKING else _coconut.operator.attrgetter("unionTagSelection"))))  #440 (line in Coconut source)



        if not _coconut_match_check_4:  #404 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _validate_selection', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_4 is None and _coconut_match_left_out_3)  #404 (line in Coconut source)




@_coconut_tco  #445 (line in Coconut source)
def _inline(ctx: Context, allowed: _coconut.typing.Sequence[str], fragment: Fragment) -> GQLResult[UnionTag]:  #445 (line in Coconut source)
    if fragment.fragmentType in allowed:  #447 (line in Coconut source)
        return _coconut_tail_call_of(_validate_fragment(ctx, fragment).__fmap__)(_coconut_partial(UnionTag, fragment.fragmentType))  #446 (line in Coconut source)
    return _coconut_tail_call_of(ctx.fail)(_wrong_type(nothing, fragment, fragment.fragmentPosition, allowed))  #448 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_inline)  #445 (line in Coconut source)


_typename = FieldDefinition("__typename", TypeRef("String"))  #452 (line in Coconut source)


if TYPE_CHECKING:  #455 (line in Coconut source)
    def _fields(content: TypeContent) -> FieldsDefinition:  #455 (line in Coconut source)
        """What can be asked for of an object, or an interface."""  #455 (line in Coconut source)

        _coconut_case_fields_13 = _coconut_match_fields(None, DataObject, 'DataObject', 2)  # type: _coconut_matched_fields  #458 (line in Coconut source)
        _coconut_case_fields_14 = _coconut_match_fields(None, DataInterface, 'DataInterface', 1)  # type: _coconut_matched_fields  #459 (line in Coconut source)
        if _coconut.isinstance(content, DataObject):  #458 (line in Coconut source)
            _coconut_case_fields_15 = _coconut.data_fields_tuple(_coconut.fields_of(DataObject)(content))[1]  #458 (line in Coconut source)
            return _coconut_case_fields_15  #458 (line in Coconut source)
        if _coconut.isinstance(content, DataInterface):  #459 (line in Coconut source)
            _coconut_case_fields_16 = _coconut.data_fields_tuple(_coconut.fields_of(DataInterface)(content))[0]  #459 (line in Coconut source)
            return _coconut_case_fields_16  #459 (line in Coconut source)
        return {}  #460 (line in Coconut source)


else:  #455 (line in Coconut source)
    @_coconut_match_params('1 content', {"content": 'TypeContent', "return": 'FieldsDefinition'})  #455 (line in Coconut source)
    def _fields(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #455 (line in Coconut source)
        """What can be asked for of an object, or an interface."""  #455 (line in Coconut source)

        _coconut_match_check_5 = False  # type: _coconut.bool  #455 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #455 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #455 (line in Coconut source)
        if not _coconut_match_check_5:  #458 (line in Coconut source)
            if _coconut_match_args_len == 1:  #458 (line in Coconut source)
                _coconut_match_temp_57 = _coconut_match_args[0]  #458 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_57, DataObject if TYPE_CHECKING or _coconut_type(DataObject) is _coconut_type else _coconut_checkable(DataObject)):  #458 (line in Coconut source)
                    _coconut_match_temp_58 = _coconut_match_fields(_coconut_match_temp_57, DataObject, 'DataObject', 2)  # type: _coconut_matched_fields  #458 (line in Coconut source)
                    if _coconut_match_temp_58 is not None:  #458 (line in Coconut source)
                        _coconut_match_set_name_fields = _coconut_match_temp_58[1]  #458 (line in Coconut source)
                        if not _coconut_match_kwargs:  #458 (line in Coconut source)
                            _coconut_match_check_5 = True  #458 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_58 is None:  #458 (line in Coconut source)
                        _coconut_match_check_5 = None  #458 (line in Coconut source)
                        _coconut_match_left_out_4 = (_coconut_match_temp_57, DataObject, 'DataObject', 2, ())  #458 (line in Coconut source)
            if _coconut_match_check_5:  #458 (line in Coconut source)
                fields = _coconut_match_set_name_fields  #458 (line in Coconut source)

                return fields  #458 (line in Coconut source)

        if not _coconut_match_check_5:  #459 (line in Coconut source)
            if _coconut_match_args_len == 1:  #459 (line in Coconut source)
                _coconut_match_temp_59 = _coconut_match_args[0]  #459 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_59, DataInterface if TYPE_CHECKING or _coconut_type(DataInterface) is _coconut_type else _coconut_checkable(DataInterface)):  #459 (line in Coconut source)
                    _coconut_match_temp_60 = _coconut_match_fields(_coconut_match_temp_59, DataInterface, 'DataInterface', 1)  # type: _coconut_matched_fields  #459 (line in Coconut source)
                    if _coconut_match_temp_60 is not None:  #459 (line in Coconut source)
                        _coconut_match_set_name_fields = _coconut_match_temp_60[0]  #459 (line in Coconut source)
                        if not _coconut_match_kwargs:  #459 (line in Coconut source)
                            _coconut_match_check_5 = True  #459 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_60 is None:  #459 (line in Coconut source)
                        _coconut_match_check_5 = None  #459 (line in Coconut source)
                        _coconut_match_left_out_4 = (_coconut_match_temp_59, DataInterface, 'DataInterface', 1, ())  #459 (line in Coconut source)
            if _coconut_match_check_5:  #459 (line in Coconut source)
                fields = _coconut_match_set_name_fields  #459 (line in Coconut source)

                return fields  #459 (line in Coconut source)

        if not _coconut_match_check_5:  #460 (line in Coconut source)
            if _coconut_match_args_len == 1:  #460 (line in Coconut source)
                if not _coconut_match_kwargs:  #460 (line in Coconut source)
                    _coconut_match_check_5 = True  #460 (line in Coconut source)
            if _coconut_match_check_5:  #460 (line in Coconut source)

                return {}  #460 (line in Coconut source)



        if not _coconut_match_check_5:  #455 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _fields', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_5 is None and _coconut_match_left_out_4)  #455 (line in Coconut source)




@do  #463 (line in Coconut source)
@_coconut_lazy_annotated  #464 (line in Coconut source)
async def _validate_content(  #464 (line in Coconut source)
    ctx: Context,  #465 (line in Coconut source)
    tp: TypeDefinition,  #466 (line in Coconut source)
    ref: Ref,  #467 (line in Coconut source)
    args: Arguments,  #468 (line in Coconut source)
    content: SelectionContent  #469 (line in Coconut source)
    ) -> GQLResult[(_coconut.typing.Tuple[Arguments, SelectionContent])]:  #470 (line in Coconut source)
    """
    validateSelectionContent :: … -> FragmentValidator s (Arguments VALID, SelectionContent VALID)
    """  #473 (line in Coconut source)
    fields = _fields(tp.typeContent)  #474 (line in Coconut source)
    field: FieldDefinition = await (  #475 (line in Coconut source)
        Success(_typename)  #476 (line in Coconut source)
        if ref.refName == "__typename"  #477 (line in Coconut source)
        else Success(fields[ref.refName])  #478 (line in Coconut source)
        if ref.refName in fields  #479 (line in Coconut source)
        else ctx.fail(withPath(  #480 (line in Coconut source)
            at(  #481 (line in Coconut source)
                f"Cannot query field {quoted(ref.refName)} on type"  #482 (line in Coconut source)
                + f" {quoted(ctx.scope.currentTypeName)}.",  #483 (line in Coconut source)
                ref.refPosition),  #484 (line in Coconut source)
            ctx.scope.path)))  #486 (line in Coconut source)
    field_type: TypeDefinition = await ctx.askOutput(field.fieldType.typeConName)  #489 (line in Coconut source)
    valid = await validateArguments(ctx, fieldArguments(field), args)  #490 (line in Coconut source)
    inside = await _validate_inside(ctx, field_type, ref, content)  #491 (line in Coconut source)
    return Success((valid, inside))  #492 (line in Coconut source)



if TYPE_CHECKING:  #495 (line in Coconut source)
    @_coconut_tco  #495 (line in Coconut source)
    def _validate_inside(ctx: Context, tp: TypeDefinition, ref: Ref, content: SelectionContent) -> GQLResult[SelectionContent]:  #495 (line in Coconut source)

        _coconut_case_fields_17 = _coconut_match_fields(None, SelectionSet, 'SelectionSet', 1)  # type: _coconut_matched_fields  #502 (line in Coconut source)
        if _coconut.isinstance(content, SelectionSet):  #502 (line in Coconut source)
            selections = _coconut.data_fields_tuple(_coconut.fields_of(SelectionSet)(content))[0]  #502 (line in Coconut source)
            return _by_type(ctx.onType(tp).inScope(fieldName=ref.refName), tp, ref, selections)  #503 (line in Coconut source)
        return (  #504 (line in Coconut source)
            Success(SelectionField())  #505 (line in Coconut source)
            if isLeaf(tp.typeContent)  #506 (line in Coconut source)
            else ctx.fail(at(  #507 (line in Coconut source)
                f"Field {quoted(ref.refName)} of type {quoted(tp.typeName)}"  #508 (line in Coconut source)
                + " must have a selection of subfields",  #509 (line in Coconut source)
                ref.refPosition)))  #510 (line in Coconut source)


else:  #495 (line in Coconut source)
    @_coconut_tco  #495 (line in Coconut source)
    @_coconut_match_params('4 ctx, tp, ref, content', {"ctx": 'Context', "tp": 'TypeDefinition', "ref": 'Ref', "content": 'SelectionContent', "return": 'GQLResult[SelectionContent]'})  #495 (line in Coconut source)
    def _validate_inside(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #495 (line in Coconut source)

        _coconut_match_check_6 = False  # type: _coconut.bool  #495 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #495 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #495 (line in Coconut source)
        if not _coconut_match_check_6:  #502 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("ctx" not in _coconut_match_kwargs) and ("tp" not in _coconut_match_kwargs) and ("ref" not in _coconut_match_kwargs):  #502 (line in Coconut source)
                _coconut_match_set_name_ctx = _coconut_match_args[0]  #502 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_args[1]  #502 (line in Coconut source)
                _coconut_match_set_name_ref = _coconut_match_args[2]  #502 (line in Coconut source)
                _coconut_match_temp_61 = _coconut_match_args[3]  #502 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_61, SelectionSet if TYPE_CHECKING or _coconut_type(SelectionSet) is _coconut_type else _coconut_checkable(SelectionSet)):  #502 (line in Coconut source)
                    _coconut_match_temp_62 = _coconut_match_fields(_coconut_match_temp_61, SelectionSet, 'SelectionSet', 1)  # type: _coconut_matched_fields  #502 (line in Coconut source)
                    if _coconut_match_temp_62 is not None:  #502 (line in Coconut source)
                        _coconut_match_set_name_selections = _coconut_match_temp_62[0]  #502 (line in Coconut source)
                        if not _coconut_match_kwargs:  #502 (line in Coconut source)
                            _coconut_match_check_6 = True  #502 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_62 is None:  #502 (line in Coconut source)
                        _coconut_match_check_6 = None  #502 (line in Coconut source)
                        _coconut_match_left_out_5 = (_coconut_match_temp_61, SelectionSet, 'SelectionSet', 1, ())  #502 (line in Coconut source)
            if _coconut_match_check_6:  #502 (line in Coconut source)
                ctx = _coconut_match_set_name_ctx  #502 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #502 (line in Coconut source)
                ref = _coconut_match_set_name_ref  #502 (line in Coconut source)
                selections = _coconut_match_set_name_selections  #502 (line in Coconut source)

                return _coconut_tail_call_of(_by_type)(ctx.onType(tp).inScope(fieldName=ref.refName), tp, ref, selections)  #503 (line in Coconut source)

        if not _coconut_match_check_6:  #504 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("ctx" not in _coconut_match_kwargs) and ("tp" not in _coconut_match_kwargs) and ("ref" not in _coconut_match_kwargs):  #504 (line in Coconut source)
                _coconut_match_set_name_ctx = _coconut_match_args[0]  #504 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_args[1]  #504 (line in Coconut source)
                _coconut_match_set_name_ref = _coconut_match_args[2]  #504 (line in Coconut source)
                if not _coconut_match_kwargs:  #504 (line in Coconut source)
                    _coconut_match_check_6 = True  #504 (line in Coconut source)
            if _coconut_match_check_6:  #504 (line in Coconut source)
                ctx = _coconut_match_set_name_ctx  #504 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #504 (line in Coconut source)
                ref = _coconut_match_set_name_ref  #504 (line in Coconut source)

                if isLeaf(tp.typeContent):  #506 (line in Coconut source)
                    return _coconut_tail_call_of(Success)(SelectionField())  #505 (line in Coconut source)
                return _coconut_tail_call_of(ctx.fail)(at(  #507 (line in Coconut source)
                        f"Field {quoted(ref.refName)} of type {quoted(tp.typeName)}"  #508 (line in Coconut source)
                        + " must have a selection of subfields",  #509 (line in Coconut source)
                        ref.refPosition))  #510 (line in Coconut source)



        if not _coconut_match_check_6:  #495 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _validate_inside', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_6 is None and _coconut_match_left_out_5)  #495 (line in Coconut source)




@_coconut_tco  #515 (line in Coconut source)
def _by_type(  #515 (line in Coconut source)
    ctx: Context,  #516 (line in Coconut source)
    tp: TypeDefinition,  #517 (line in Coconut source)
    ref: Ref,  #518 (line in Coconut source)
    selections: Selections  #519 (line in Coconut source)
    ) -> GQLResult[SelectionContent]:  #520 (line in Coconut source)
    """
    validateByTypeContent :: TypeDefinition OUT VALID -> Ref FieldName -> SelectionSet RAW -> FragmentValidator s (SelectionContent VALID)
    """  #523 (line in Coconut source)
    _coconut_case_match_to_3 = tp.typeContent  #524 (line in Coconut source)
    _coconut_case_match_check_3 = False  # type: _coconut.bool  #525 (line in Coconut source)
    if TYPE_CHECKING:  #525 (line in Coconut source)
        _coconut_case_match_to_3_orig = _coconut_case_match_to_3  #525 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_3, DataObject if TYPE_CHECKING or _coconut_type(DataObject) is _coconut_type else _coconut_checkable(DataObject)):  #525 (line in Coconut source)
        _coconut_match_temp_63 = _coconut_match_fields(_coconut_case_match_to_3, DataObject, 'DataObject', 2)  # type: _coconut_matched_fields  #525 (line in Coconut source)
        if _coconut_match_temp_63 is not None:  #525 (line in Coconut source)
            _coconut_case_match_check_3 = True  #525 (line in Coconut source)
    if _coconut_case_match_check_3 is True:  #525 (line in Coconut source)
        return _coconut_tail_call_of(_validate_set(ctx, tp, selections).__fmap__)(SelectionSet)  #525 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #526 (line in Coconut source)
        if TYPE_CHECKING:  #526 (line in Coconut source)
            _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #526 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_3, DataInterface if TYPE_CHECKING or _coconut_type(DataInterface) is _coconut_type else _coconut_checkable(DataInterface)):  #526 (line in Coconut source)
            _coconut_match_temp_64 = _coconut_match_fields(_coconut_case_match_to_3, DataInterface, 'DataInterface', 1)  # type: _coconut_matched_fields  #526 (line in Coconut source)
            if _coconut_match_temp_64 is not None:  #526 (line in Coconut source)
                _coconut_case_match_check_3 = True  #526 (line in Coconut source)
        if _coconut_case_match_check_3 is True:  #526 (line in Coconut source)
            return _coconut_tail_call_of(_validate_interface)(ctx, tp, selections)  #526 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #527 (line in Coconut source)
        if TYPE_CHECKING:  #527 (line in Coconut source)
            _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #527 (line in Coconut source)
            _coconut_match_set_name_members = _coconut.unmatched  #527 (line in Coconut source)
            members = _coconut.unmatched  #527 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_3, DataUnion if TYPE_CHECKING or _coconut_type(DataUnion) is _coconut_type else _coconut_checkable(DataUnion)):  #527 (line in Coconut source)
            _coconut_match_temp_65 = _coconut_match_fields(_coconut_case_match_to_3, DataUnion, 'DataUnion', 1)  # type: _coconut_matched_fields  #527 (line in Coconut source)
            if _coconut_match_temp_65 is not None:  #527 (line in Coconut source)
                _coconut_match_set_name_members = _coconut_match_temp_65[0]  #527 (line in Coconut source)
                _coconut_case_match_check_3 = True  #527 (line in Coconut source)
        if _coconut_case_match_check_3:  #527 (line in Coconut source)
            members = _coconut_match_set_name_members  #527 (line in Coconut source)
        if _coconut_case_match_check_3 is True:  #527 (line in Coconut source)
            return _coconut_tail_call_of(_validate_union)(ctx, tp, members, selections)  #527 (line in Coconut source)
    return _coconut_tail_call_of(ctx.fail)(at(  #528 (line in Coconut source)
        f"Field {quoted(ref.refName)} must not have a selection since type"  #529 (line in Coconut source)
        + f" {quoted(tp.typeName)} has no subfields.",  #530 (line in Coconut source)
        ref.refPosition))  #531 (line in Coconut source)


# Interfaces and unions:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_by_type)  #515 (line in Coconut source)


@_coconut_tco  #538 (line in Coconut source)
def _tags_of(  #538 (line in Coconut source)
    ctx: Context,  #539 (line in Coconut source)
    allowed: _coconut.typing.Sequence[str],  #540 (line in Coconut source)
    x: Selection  #541 (line in Coconut source)
    ) -> GQLResult[_coconut.Union[UnionTag, Selection]]:  #542 (line in Coconut source)
    """
    splitFragment :: … -> FragmentValidator s (Either UnionTag (Selection RAW))
    """  #545 (line in Coconut source)
    _coconut_case_match_to_4 = x  #546 (line in Coconut source)
    _coconut_case_match_check_4 = False  # type: _coconut.bool  #547 (line in Coconut source)
    if TYPE_CHECKING:  #547 (line in Coconut source)
        _coconut_case_match_to_4_orig = _coconut_case_match_to_4  #547 (line in Coconut source)
        _coconut_match_set_name_directives = _coconut.unmatched  #547 (line in Coconut source)
        _coconut_match_set_name_ref = _coconut.unmatched  #547 (line in Coconut source)
        directives = _coconut.unmatched  #547 (line in Coconut source)
        ref = _coconut.unmatched  #547 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_4, Spread if TYPE_CHECKING or _coconut_type(Spread) is _coconut_type else _coconut_checkable(Spread)):  #547 (line in Coconut source)
        _coconut_match_temp_66 = _coconut_match_fields(_coconut_case_match_to_4, Spread, 'Spread', 2)  # type: _coconut_matched_fields  #547 (line in Coconut source)
        if _coconut_match_temp_66 is not None:  #547 (line in Coconut source)
            _coconut_match_set_name_directives = _coconut_match_temp_66[0]  #547 (line in Coconut source)
            _coconut_match_set_name_ref = _coconut_match_temp_66[1]  #547 (line in Coconut source)
            _coconut_case_match_check_4 = True  #547 (line in Coconut source)
    if _coconut_case_match_check_4:  #547 (line in Coconut source)
        directives = _coconut_match_set_name_directives  #547 (line in Coconut source)
        ref = _coconut_match_set_name_ref  #547 (line in Coconut source)
    if _coconut_case_match_check_4 is True:  #547 (line in Coconut source)
        return _coconut_tail_call_of(validateDirectives(ctx, "FRAGMENT_SPREAD", directives)  #548 (line in Coconut source)
            .__bind__)(lambda _: _spread(ctx, allowed, ref))  #549 (line in Coconut source)
    if _coconut_case_match_check_4 is False:  #551 (line in Coconut source)
        if TYPE_CHECKING:  #551 (line in Coconut source)
            _coconut_case_match_to_4 = _coconut_case_match_to_4_orig  #551 (line in Coconut source)
            _coconut_match_set_name_fragment = _coconut.unmatched  #551 (line in Coconut source)
            fragment = _coconut.unmatched  #551 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_4, InlineFragment if TYPE_CHECKING or _coconut_type(InlineFragment) is _coconut_type else _coconut_checkable(InlineFragment)):  #551 (line in Coconut source)
            _coconut_match_temp_67 = _coconut_match_fields(_coconut_case_match_to_4, InlineFragment, 'InlineFragment', 1)  # type: _coconut_matched_fields  #551 (line in Coconut source)
            if _coconut_match_temp_67 is not None:  #551 (line in Coconut source)
                _coconut_match_set_name_fragment = _coconut_match_temp_67[0]  #551 (line in Coconut source)
                _coconut_case_match_check_4 = True  #551 (line in Coconut source)
        if _coconut_case_match_check_4:  #551 (line in Coconut source)
            fragment = _coconut_match_set_name_fragment  #551 (line in Coconut source)
        if _coconut_case_match_check_4 is True:  #551 (line in Coconut source)
            return _coconut_tail_call_of(validateDirectives(ctx, "INLINE_FRAGMENT", fragment.fragmentDirectives)  #552 (line in Coconut source)
                .__bind__)(lambda _: _inline(ctx, allowed, fragment))  #553 (line in Coconut source)
    if TYPE_CHECKING:  #555 (line in Coconut source)
        assert not _coconut.isinstance(x, (_coconut.unhandled_data_type(Spread, 2)[0] or Spread, _coconut.unhandled_data_type(InlineFragment, 1)[0] or InlineFragment))  #555 (line in Coconut source)
    return _coconut_tail_call_of(Success)(x)  #555 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_tags_of)  #538 (line in Coconut source)


@_coconut_tco  #558 (line in Coconut source)
def _explore(  #558 (line in Coconut source)
    ctx: Context,  #559 (line in Coconut source)
    types: TypeDefinitions,  #560 (line in Coconut source)
    selections: Selections  #561 (line in Coconut source)
    ) -> GQLResult[(_coconut.typing.Tuple[_coconut.typing.Sequence[UnionTag], Selections])]:  #562 (line in Coconut source)
    """
    exploreFragments :: … -> FragmentValidator s ([UnionTag], Maybe (SelectionSet RAW))
    """  #565 (line in Coconut source)
    return _coconut_tail_call_of(each(_coconut_partial(_tags_of, ctx, list(types)), selections).__fmap__)(lambda found: (  #566 (line in Coconut source)
        [x for x in found if (isinstance)(x, UnionTag)],  #567 (line in Coconut source)
        [x for x in found if not (isinstance)(x, UnionTag)]))  #568 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_explore)  #558 (line in Coconut source)


@_coconut_tco  #572 (line in Coconut source)
def _by_tag(tags: _coconut.typing.Sequence[UnionTag], types: TypeDefinitions) -> T.Mapping[str, _coconut.typing.Sequence[Selections]]:  #572 (line in Coconut source)
    """
    tagUnionFragments :: [UnionTag] -> OrdMap TypeName (TypeDefinition IMPLEMENTABLE VALID) -> OrdMap TypeName [SelectionSet VALID]
    -- what's asked for of each type: what was asked for of any interface of it too
    """  #576 (line in Coconut source)
    return _coconut_tail_call_of(frozendict)({  #577 (line in Coconut source)
        name: [  #578 (line in Coconut source)
            tag.unionTagSelection  #579 (line in Coconut source)
            for tag in tags  #580 (line in Coconut source)
            if tag.unionTagName in _compatible(types[name])]  #581 (line in Coconut source)
        for name in {tag.unionTagName: None for tag in tags}})  #583 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_by_tag)  #572 (line in Coconut source)


def _compatible(tp: TypeDefinition) -> _coconut.typing.Sequence[str]:  #587 (line in Coconut source)
    _coconut_case_match_to_5 = tp.typeContent  #588 (line in Coconut source)
    _coconut_case_match_check_5 = False  # type: _coconut.bool  #589 (line in Coconut source)
    if TYPE_CHECKING:  #589 (line in Coconut source)
        _coconut_match_set_name_implements = _coconut.unmatched  #589 (line in Coconut source)
        implements = _coconut.unmatched  #589 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_5, DataObject if TYPE_CHECKING or _coconut_type(DataObject) is _coconut_type else _coconut_checkable(DataObject)):  #589 (line in Coconut source)
        _coconut_match_temp_68 = _coconut_match_fields(_coconut_case_match_to_5, DataObject, 'DataObject', 2)  # type: _coconut_matched_fields  #589 (line in Coconut source)
        if _coconut_match_temp_68 is not None:  #589 (line in Coconut source)
            _coconut_match_set_name_implements = _coconut_match_temp_68[0]  #589 (line in Coconut source)
            _coconut_case_match_check_5 = True  #589 (line in Coconut source)
    if _coconut_case_match_check_5:  #589 (line in Coconut source)
        implements = _coconut_match_set_name_implements  #589 (line in Coconut source)
    if _coconut_case_match_check_5 is True:  #589 (line in Coconut source)
        return [tp.typeName, *implements]  #589 (line in Coconut source)
    return [tp.typeName,]  #590 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_compatible)  #587 (line in Coconut source)


@_coconut_tco  #593 (line in Coconut source)
def _join_clusters(  #593 (line in Coconut source)
    default: Maybe[Selections],  #594 (line in Coconut source)
    tags: T.Mapping[str, _coconut.typing.Sequence[Selections]]  #595 (line in Coconut source)
    ) -> GQLResult[SelectionContent]:  #596 (line in Coconut source)
    if tags:  #604 (line in Coconut source)
        return _coconut_tail_call_of(each(  #597 (line in Coconut source)
                lambda name: mergeSets([*maybe([], lambda xs: [xs,], default), *tags[name]])  #598 (line in Coconut source)
                .__fmap__(_coconut_partial(UnionTag, name)),  #599 (line in Coconut source)
                tags)  #600 (line in Coconut source)
            .__bind__(mergeTags)  #602 (line in Coconut source)
            .__fmap__)(_coconut_partial(UnionSelection, default))  #603 (line in Coconut source)
    return _coconut_tail_call_of(maybe)(emptySelection(), _coconut_base_compose(SelectionSet, (Success, 0, False)), default)  #605 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_join_clusters)  #593 (line in Coconut source)


@_coconut_tco  #609 (line in Coconut source)
def _merged(sets: _coconut.typing.Sequence[Selections]) -> GQLResult[Maybe[Selections]]:  #609 (line in Coconut source)
    if sets:  #610 (line in Coconut source)
        return _coconut_tail_call_of(mergeSets(sets).__fmap__)(Just)  #610 (line in Coconut source)
    return _coconut_tail_call_of(Success)(nothing)  #610 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_merged)  #609 (line in Coconut source)


@do  #613 (line in Coconut source)
@_coconut_lazy_annotated  #614 (line in Coconut source)
async def _validate_interface(  #614 (line in Coconut source)
    ctx: Context,  #615 (line in Coconut source)
    tp: TypeDefinition,  #616 (line in Coconut source)
    selections: Selections  #617 (line in Coconut source)
    ) -> GQLResult[SelectionContent]:  #618 (line in Coconut source)
    """
    validateInterfaceSelection :: … -> TypeDefinition IMPLEMENTABLE VALID -> SelectionSet RAW -> FragmentValidator s (SelectionContent VALID)
    """  #621 (line in Coconut source)
    types = {  #622 (line in Coconut source)
        x.typeName: x for x in (tp, *ctx.schema.possibleInterfaceTypes(tp.typeName))}  #623 (line in Coconut source)
    spreads, plain = await _explore(ctx, types, selections)  #625 (line in Coconut source)
    valid: _coconut.typing.Sequence[Selections] = await (  #626 (line in Coconut source)
        _validate_set(ctx, tp, plain).__fmap__(lambda xs: [xs,]) if plain else Success([]))  #627 (line in Coconut source)
    tags = _by_tag(spreads, types)  #629 (line in Coconut source)
    default = await _merged([*valid, *((() if (__coconut_none_coalesce_0__ := tags.get(tp.typeName)) is None else __coconut_none_coalesce_0__))])  #630 (line in Coconut source)
    return _join_clusters(default, {k: xs for k, xs in tags.items() if k != tp.typeName})  #631 (line in Coconut source)



@do  #634 (line in Coconut source)
@_coconut_lazy_annotated  #635 (line in Coconut source)
async def _validate_union(  #635 (line in Coconut source)
    ctx: Context,  #636 (line in Coconut source)
    tp: TypeDefinition,  #637 (line in Coconut source)
    members: UnionTypeDefinition,  #638 (line in Coconut source)
    selections: Selections  #639 (line in Coconut source)
    ) -> GQLResult[SelectionContent]:  #640 (line in Coconut source)
    """
    validateUnionSelection :: … -> UnionTypeDefinition OUT VALID -> SelectionSet RAW -> FragmentValidator s (SelectionContent VALID)
    """  #643 (line in Coconut source)
    types = await eachValue(lambda member: ctx.askMember(member.memberName), members)  #644 (line in Coconut source)
    spreads, plain = await _explore(ctx, types, selections)  #645 (line in Coconut source)
    default: Maybe[Selections] = await (  #646 (line in Coconut source)
        _validate_set(  #647 (line in Coconut source)
            ctx,  #648 (line in Coconut source)
            TypeDefinition(ctx.scope.currentTypeName, DataObject([], frozendict())),  #649 (line in Coconut source)
            plain  #650 (line in Coconut source)
        ).__fmap__(Just)  #651 (line in Coconut source)
        if plain  #652 (line in Coconut source)
        else Success(nothing))  #653 (line in Coconut source)
    return _join_clusters(default, _by_tag(spreads, types))  #655 (line in Coconut source)


# Operations:



@_coconut_tco  #661 (line in Coconut source)
def _operation_type(ctx: Context, operation: Operation) -> GQLResult[TypeDefinition]:  #661 (line in Coconut source)
    _coconut_where_roots_0 = ctx.schema.roots()  #669 (line in Coconut source)


    _coconut_case_match_to_6 = _coconut_where_roots_0.get(operation.operationType)  #662 (line in Coconut source)
    _coconut_case_match_check_6 = False  # type: _coconut.bool  #663 (line in Coconut source)
    if TYPE_CHECKING:  #663 (line in Coconut source)
        _coconut_case_match_to_6_orig = _coconut_case_match_to_6  #663 (line in Coconut source)
    if _coconut_case_match_to_6 is None:  #663 (line in Coconut source)
        _coconut_case_match_check_6 = True  #663 (line in Coconut source)
    if _coconut_case_match_check_6 is True:  #663 (line in Coconut source)
        return _coconut_tail_call_of(ctx.fail)(at(  #663 (line in Coconut source)
            f"Schema is not configured for {operation.operationType}s.",  #664 (line in Coconut source)
            operation.operationPosition))  #665 (line in Coconut source)
    if TYPE_CHECKING:  #667 (line in Coconut source)
        tp = _coconut_case_match_to_6 = _coconut_case_match_to_6_orig  #667 (line in Coconut source)
        assert _coconut_case_match_to_6 is not None  #667 (line in Coconut source)
    tp = _coconut_case_match_to_6  #667 (line in Coconut source)
    return _coconut_tail_call_of(Success)(tp)  #667 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_operation_type)  #661 (line in Coconut source)


@_coconut_tco  #672 (line in Coconut source)
def _single_field(  #672 (line in Coconut source)
    ctx: Context,  #673 (line in Coconut source)
    operation: Operation,  #674 (line in Coconut source)
    found: Selections  #675 (line in Coconut source)
    ) -> GQLResult[T.Any]:  #676 (line in Coconut source)
    """
    singleTopLevelSelection :: Operation RAW -> SelectionSet VALID -> SelectionValidator ()
    """  #679 (line in Coconut source)
    _, *more = [None, *(x for x in found if x.key() != "__typename")]  #680 (line in Coconut source)
    if operation.operationType != "subscription" or len(more) < 2:  #681 (line in Coconut source)
        return _coconut_tail_call_of(Success)(())  #682 (line in Coconut source)
    name = maybe(  #683 (line in Coconut source)
        "Anonymous Subscription",  #684 (line in Coconut source)
        lambda x: "Subscription " + quoted(x),  #685 (line in Coconut source)
        operation.operationName)  #686 (line in Coconut source)
    return _coconut_tail_call_of(ctx.failAll)([  #688 (line in Coconut source)
        at(  #689 (line in Coconut source)
            f"{name} must select only one top level field.",  #690 (line in Coconut source)
            T.cast(T.Any, x).selectionPosition)  #691 (line in Coconut source)
        for x in more[1:]])  #693 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_single_field)  #672 (line in Coconut source)


@do  #697 (line in Coconut source)
@_coconut_lazy_annotated  #698 (line in Coconut source)
async def _validate_operation(  #698 (line in Coconut source)
    ctx: Context,  #699 (line in Coconut source)
    operation: Operation  #700 (line in Coconut source)
    ) -> GQLResult[Operation]:  #701 (line in Coconut source)
    tp = await _operation_type(ctx, operation)  #702 (line in Coconut source)
    selection = await _validate_set(ctx, tp, operation.operationSelection)  #703 (line in Coconut source)
    await _single_field(ctx, operation, selection)  #704 (line in Coconut source)
    directives = await validateDirectives(  #705 (line in Coconut source)
        ctx, operation.operationType.upper(), operation.operationDirectives)  #706 (line in Coconut source)
    return Success(operation._replace(  #708 (line in Coconut source)
        operationArguments=frozendict(),  #709 (line in Coconut source)
        operationSelection=selection,  #710 (line in Coconut source)
        operationDirectives=directives))  #711 (line in Coconut source)



@do  #715 (line in Coconut source)
@_coconut_lazy_annotated  #716 (line in Coconut source)
async def validateRequest(  #716 (line in Coconut source)
    config: Config,  #717 (line in Coconut source)
    schema: Schema,  #718 (line in Coconut source)
    document: ExecutableDocument  #719 (line in Coconut source)
    ) -> GQLResult[Operation]:  #720 (line in Coconut source)
    """
    validateRequest :: Config -> Schema VALID -> ExecutableDocument -> GQLResult (Operation VALID)
    """  #723 (line in Coconut source)
    operation = document.operation  #724 (line in Coconut source)
    ctx = Context(  #725 (line in Coconut source)
        schema,  #726 (line in Coconut source)
        config,  #727 (line in Coconut source)
        Scope(Just(operation.operationPosition)),  #728 (line in Coconut source)
        OperationContext(document.fragments, frozendict(), operation.operationName))  #729 (line in Coconut source)
    variables = await (  #731 (line in Coconut source)
        _check_fragments(ctx, operation.operationSelection)  #732 (line in Coconut source)
        .__fmap__(const(ident))  #733 (line in Coconut source)
        .__ap__(_resolve_variables(ctx, document.inputVariables, operation)))  #734 (line in Coconut source)
    with_variables = ctx._replace(local=ctx.local._replace(variables=variables))  #736 (line in Coconut source)
    fragments = await eachValue(  #737 (line in Coconut source)
        _coconut_partial(_validate_definition, with_variables), document.fragments)  #738 (line in Coconut source)
    return _validate_operation(  #740 (line in Coconut source)
        with_variables._replace(  #741 (line in Coconut source)
            local=_Validated(fragments, variables, operation.operationName)),  #742 (line in Coconut source)
        operation)  #744 (line in Coconut source)
