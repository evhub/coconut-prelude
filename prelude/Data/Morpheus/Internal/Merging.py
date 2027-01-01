#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x2cc32757

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../../../prelude-source/Data/Morpheus/Internal/Merging.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Morpheus.Internal.Merging: what was asked for twice, as one. That's an
error if the two can't have the same result.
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
from prelude.base.types import nothing  #9 (line in Coconut source)
from prelude.Data.Morpheus.Internal.AST import Directives  #10 (line in Coconut source)
from prelude.Data.Morpheus.Internal.AST import Field  #10 (line in Coconut source)
from prelude.Data.Morpheus.Internal.AST import Selection  #10 (line in Coconut source)
from prelude.Data.Morpheus.Internal.AST import SelectionContent  #10 (line in Coconut source)
from prelude.Data.Morpheus.Internal.AST import SelectionSet  #10 (line in Coconut source)
from prelude.Data.Morpheus.Internal.AST import Selections  #10 (line in Coconut source)
from prelude.Data.Morpheus.Internal.AST import UnionSelection  #10 (line in Coconut source)
from prelude.Data.Morpheus.Internal.AST import UnionTag  #10 (line in Coconut source)
from prelude.Data.Morpheus.Internal.AST import merged  #10 (line in Coconut source)
from prelude.Data.Morpheus.Internal.Error import GQLError  #21 (line in Coconut source)
from prelude.Data.Morpheus.Internal.Error import Ref  #21 (line in Coconut source)
from prelude.Data.Morpheus.Internal.Error import asError  #21 (line in Coconut source)
from prelude.Data.Morpheus.Internal.Error import atPositions  #21 (line in Coconut source)
from prelude.Data.Morpheus.Internal.Error import quoted  #21 (line in Coconut source)
from prelude.Data.Morpheus.Internal.Result import GQLResult  #28 (line in Coconut source)
from prelude.Data.Morpheus.Internal.Result import Success  #28 (line in Coconut source)
from prelude.Data.Morpheus.Internal.Result import each  #28 (line in Coconut source)
from prelude.Data.Morpheus.Internal.Result import failed  #28 (line in Coconut source)


_aliases = "Use different aliases on the fields to fetch both if this was intentional."  #31 (line in Coconut source)


@_coconut_tco  #34 (line in Coconut source)
def emptySelection() -> GQLResult[T.Any]:  #34 (line in Coconut source)
    return _coconut_tail_call_of(failed)("empty selection sets are not supported.")  #35 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(emptySelection)  #34 (line in Coconut source)


@_coconut_tco  #38 (line in Coconut source)
def mergeSets(sets: _coconut.typing.Sequence[Selections], path: _coconut.typing.Sequence[Ref]=()) -> GQLResult[Selections]:  #38 (line in Coconut source)
    """
    mergeConcat :: NonEmpty (SelectionSet VALID) -> HistoryT m (SelectionSet VALID)
    -- path is which fields they're in
    """  #42 (line in Coconut source)
    everything = [x for xs in sets for x in xs]  #43 (line in Coconut source)
    if not everything:  #44 (line in Coconut source)
        return _coconut_tail_call_of(emptySelection)()  #45 (line in Coconut source)
    if len({x.key() for x in everything}) == len(everything):  #46 (line in Coconut source)
        return _coconut_tail_call_of(Success)(everything)  #47 (line in Coconut source)
    return reduce(  #48 (line in Coconut source)
        lambda found, more: found.__bind__(  #49 (line in Coconut source)
            lambda xs: _merge_by_name([*xs, *more], ((lambda _coconut_obj: _coconut_obj.key()) if TYPE_CHECKING else _coconut.operator.methodcaller("key")), _coconut_complex_partial(_merge_selection, {2: path}, 3, ()))),  #50 (line in Coconut source)
        sets[1:],  #52 (line in Coconut source)
        Success(sets[0]))  #53 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mergeSets)  #38 (line in Coconut source)


_coconut_typevar_X_0 = _coconut.typing.TypeVar("_coconut_typevar_X_0", infer_variance=True)  #57 (line in Coconut source)

@_coconut_tco  #62 (line in Coconut source)
def _merge_by_name(  #57 (line in Coconut source)
    xs: _coconut.typing.Sequence[_coconut_typevar_X_0],  #58 (line in Coconut source)
    name: _coconut.typing.Callable[[_coconut_typevar_X_0], str],  #59 (line in Coconut source)
    merge: _coconut.typing.Callable[[_coconut_typevar_X_0, _coconut_typevar_X_0], GQLResult[_coconut_typevar_X_0]]  #60 (line in Coconut source)
    ) -> GQLResult[_coconut.typing.Sequence[_coconut_typevar_X_0]]:  #61 (line in Coconut source)
    _coconut_where_groups_0: T.Mapping[str, _coconut.typing.Sequence[_coconut_typevar_X_0]] = collectby(name, xs)  #70 (line in Coconut source)


    return _coconut_tail_call_of(each)(  #62 (line in Coconut source)
        lambda same: reduce(  #63 (line in Coconut source)
            lambda found, y: found.__bind__(lambda x: Success(x) if x == y else merge(x, y)),  #64 (line in Coconut source)
            same[1:],  #65 (line in Coconut source)
            Success(same[0])),  #66 (line in Coconut source)
        _coconut_where_groups_0.values())  #68 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_merge_by_name)  #57 (line in Coconut source)


@_coconut_tco  #73 (line in Coconut source)
def _conflict(err: GQLError, path: _coconut.typing.Sequence[Ref]) -> GQLResult[T.Any]:  #73 (line in Coconut source)
    if not path:  #74 (line in Coconut source)
        return _coconut_tail_call_of(failed)(err)  #75 (line in Coconut source)
    start, *fields = [f"{quoted(ref.refName)} conflict because " for ref in path]  #76 (line in Coconut source)
    return _coconut_tail_call_of(failed)(  #77 (line in Coconut source)
        atPositions(  #78 (line in Coconut source)
            "Fields " + start + "".join(["subfields " + x for x in reversed(fields)]),  #79 (line in Coconut source)
            [ref.refPosition for ref in path]  #80 (line in Coconut source)
        ).__mappend__(err))  #81 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_conflict)  #73 (line in Coconut source)


if TYPE_CHECKING:  #85 (line in Coconut source)
    @_coconut_tco  #85 (line in Coconut source)
    def _merge_selection(x: Selection, y: Selection, path: _coconut.typing.Sequence[Ref]) -> GQLResult[Selection]:  #85 (line in Coconut source)

        _coconut_case_instance_0 = _coconut.instance_of(Field, _coconut.typing.cast(Field, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #87 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(Field, _coconut.typing.cast(Field, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #87 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_0) and _coconut.is_instance(y, _coconut_case_instance_1):  #91 (line in Coconut source)
            _coconut_case_x_0 = x  #91 (line in Coconut source)
            _coconut_case_y_0 = y  #91 (line in Coconut source)
            if _coconut_case_x_0.selectionName != _coconut_case_y_0.selectionName:  #91 (line in Coconut source)
                return _conflict(  #92 (line in Coconut source)
                    atPositions(  #93 (line in Coconut source)
                        f"{quoted(_coconut_case_x_0.selectionName)} and {quoted(_coconut_case_y_0.selectionName)} are different fields. "  #94 (line in Coconut source)
                        + _aliases,  #95 (line in Coconut source)
                        [_coconut_case_x_0.selectionPosition, _coconut_case_y_0.selectionPosition]), path)  #96 (line in Coconut source)
        _coconut_case_instance_2 = _coconut.instance_of(Field, _coconut.typing.cast(Field, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #100 (line in Coconut source)
        _coconut_case_instance_3 = _coconut.instance_of(Field, _coconut.typing.cast(Field, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #100 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_2) and _coconut.is_instance(y, _coconut_case_instance_3):  #100 (line in Coconut source)
            _coconut_case_x_1 = x  #100 (line in Coconut source)
            _coconut_case_y_1 = y  #100 (line in Coconut source)
            return _merge_fields(_coconut_case_x_1, _coconut_case_y_1, [*path, Ref(_coconut_case_x_1.selectionName, _coconut_case_x_1.selectionPosition)])  #101 (line in Coconut source)
        return _conflict(asError("INTERNAL: can't merge. " + _aliases), path)  #102 (line in Coconut source)


else:  #85 (line in Coconut source)
    @_coconut_tco  #85 (line in Coconut source)
    @_coconut_match_params('0 x, y, path', {"x": 'Selection', "y": 'Selection', "path": '_coconut.typing.Sequence[Ref]', "return": 'GQLResult[Selection]'})  #85 (line in Coconut source)
    def _merge_selection(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #85 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #85 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #85 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #85 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #85 (line in Coconut source)
        if not _coconut_match_check_0:  #87 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #87 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("path" in _coconut_match_kwargs)):  #87 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #87 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #87 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("path")  #87 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_0, Field if TYPE_CHECKING or _coconut_type(Field) is _coconut_type else _coconut_checkable(Field))) and (_coconut.isinstance(_coconut_match_temp_1, Field if TYPE_CHECKING or _coconut_type(Field) is _coconut_type else _coconut_checkable(Field))):  #87 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_0  #87 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_1  #87 (line in Coconut source)
                    _coconut_match_set_name_path = _coconut_match_temp_2  #87 (line in Coconut source)
                    if not _coconut_match_kwargs:  #87 (line in Coconut source)
                        _coconut_match_check_0 = True  #87 (line in Coconut source)
            if _coconut_match_check_0:  #87 (line in Coconut source)
                x = _coconut_match_set_name_x  #87 (line in Coconut source)
                y = _coconut_match_set_name_y  #87 (line in Coconut source)
                path = _coconut_match_set_name_path  #87 (line in Coconut source)
                if x.selectionName != y.selectionName:  #91 (line in Coconut source)

                    return _coconut_tail_call_of(_conflict)(  #92 (line in Coconut source)
                        atPositions(  #93 (line in Coconut source)
                            f"{quoted(x.selectionName)} and {quoted(y.selectionName)} are different fields. "  #94 (line in Coconut source)
                            + _aliases,  #95 (line in Coconut source)
                            [x.selectionPosition, y.selectionPosition]), path)  #96 (line in Coconut source)
                else:  #91 (line in Coconut source)
                    _coconut_match_check_0 = False  #87 (line in Coconut source)

        if not _coconut_match_check_0:  #100 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #100 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("path" in _coconut_match_kwargs)):  #100 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #100 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #100 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("path")  #100 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_3, Field if TYPE_CHECKING or _coconut_type(Field) is _coconut_type else _coconut_checkable(Field))) and (_coconut.isinstance(_coconut_match_temp_4, Field if TYPE_CHECKING or _coconut_type(Field) is _coconut_type else _coconut_checkable(Field))):  #100 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_3  #100 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_4  #100 (line in Coconut source)
                    _coconut_match_set_name_path = _coconut_match_temp_5  #100 (line in Coconut source)
                    if not _coconut_match_kwargs:  #100 (line in Coconut source)
                        _coconut_match_check_0 = True  #100 (line in Coconut source)
            if _coconut_match_check_0:  #100 (line in Coconut source)
                x = _coconut_match_set_name_x  #100 (line in Coconut source)
                y = _coconut_match_set_name_y  #100 (line in Coconut source)
                path = _coconut_match_set_name_path  #100 (line in Coconut source)

                return _coconut_tail_call_of(_merge_fields)(x, y, [*path, Ref(x.selectionName, x.selectionPosition)])  #101 (line in Coconut source)

        if not _coconut_match_check_0:  #102 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #102 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("path" in _coconut_match_kwargs)):  #102 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("path")  #102 (line in Coconut source)
                _coconut_match_set_name_path = _coconut_match_temp_6  #102 (line in Coconut source)
                if not _coconut_match_kwargs:  #102 (line in Coconut source)
                    _coconut_match_check_0 = True  #102 (line in Coconut source)
            if _coconut_match_check_0:  #102 (line in Coconut source)
                path = _coconut_match_set_name_path  #102 (line in Coconut source)

                return _coconut_tail_call_of(_conflict)(asError("INTERNAL: can't merge. " + _aliases), path)  #102 (line in Coconut source)



        if _coconut_match_check_0 is False:  #85 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _merge_selection', _coconut_match_args, _coconut_match_kwargs)  #85 (line in Coconut source)




@do  #105 (line in Coconut source)
@_coconut_lazy_annotated  #106 (line in Coconut source)
async def _merge_fields(x: T.Any, y: T.Any, path: _coconut.typing.Sequence[Ref]) -> GQLResult[Selection]:  #106 (line in Coconut source)
    """Two selections of the same field."""  #107 (line in Coconut source)
    await (  #108 (line in Coconut source)
        Success(())  #109 (line in Coconut source)
        if x.selectionArguments == y.selectionArguments  #110 (line in Coconut source)
        else _conflict(  #111 (line in Coconut source)
            atPositions(  #112 (line in Coconut source)
                "they have differing arguments. " + _aliases,  #113 (line in Coconut source)
                [x.selectionPosition, y.selectionPosition]),  #114 (line in Coconut source)
            path))  #116 (line in Coconut source)
    content = await _merge_content(x.selectionContent, y.selectionContent, path)  #119 (line in Coconut source)
    directives: Directives = await merged(  #120 (line in Coconut source)
        x.selectionDirectives, y.selectionDirectives, ((lambda _coconut_obj: _coconut_obj.directiveName) if TYPE_CHECKING else _coconut.operator.attrgetter("directiveName")), ((lambda _coconut_obj: _coconut_obj.nameCollision()) if TYPE_CHECKING else _coconut.operator.methodcaller("nameCollision")))  #121 (line in Coconut source)
    return Success(x._replace(  #123 (line in Coconut source)
        selectionAlias=(  #124 (line in Coconut source)
            x.selectionAlias  #125 (line in Coconut source)
            if (isinstance)(x.selectionAlias, Just) and (isinstance)(y.selectionAlias, Just)  #126 (line in Coconut source)
            else nothing),  #127 (line in Coconut source)
        selectionContent=content,  #129 (line in Coconut source)
        selectionDirectives=directives,  #130 (line in Coconut source)
        selectionOrigin=nothing))  #131 (line in Coconut source)



if TYPE_CHECKING:  #135 (line in Coconut source)
    @_coconut_tco  #135 (line in Coconut source)
    def _merge_content(x: SelectionContent, y: SelectionContent, path: _coconut.typing.Sequence[Ref]) -> GQLResult[SelectionContent]:  #135 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, SelectionSet, 'SelectionSet', 1)  # type: _coconut_matched_fields  #141 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, UnionSelection, 'UnionSelection', 2)  # type: _coconut_matched_fields  #143 (line in Coconut source)
        if _coconut.isinstance(x, SelectionSet) and _coconut.isinstance(y, SelectionSet):  #141 (line in Coconut source)
            xs = _coconut.data_fields_tuple(_coconut.fields_of(SelectionSet)(x))[0]  #141 (line in Coconut source)
            ys = _coconut.data_fields_tuple(_coconut.fields_of(SelectionSet)(y))[0]  #141 (line in Coconut source)
            return mergeSets([xs, ys], path).__fmap__(SelectionSet)  #142 (line in Coconut source)
        if _coconut.isinstance(x, UnionSelection) and _coconut.isinstance(y, UnionSelection):  #143 (line in Coconut source)
            d1 = _coconut.data_fields_tuple(_coconut.fields_of(UnionSelection)(x))[0]  #143 (line in Coconut source)
            tags1 = _coconut.data_fields_tuple(_coconut.fields_of(UnionSelection)(x))[1]  #143 (line in Coconut source)
            d2 = _coconut.data_fields_tuple(_coconut.fields_of(UnionSelection)(y))[0]  #143 (line in Coconut source)
            tags2 = _coconut.data_fields_tuple(_coconut.fields_of(UnionSelection)(y))[1]  #143 (line in Coconut source)
            return _merge_defaults(d1, d2, path).__bind__(  #144 (line in Coconut source)
                lambda default: mergeTags([*tags1.values(), *tags2.values()], path)  #145 (line in Coconut source)
                .__fmap__(lambda tags: UnionSelection(default, tags)))  #146 (line in Coconut source)
        _coconut_case_x_2 = _coconut_case_y_2 = _coconut_sentinel  #148 (line in Coconut source)
        if _coconut_case_x_2 == _coconut_case_y_2:  #148 (line in Coconut source)
            return Success(_coconut_case_x_2)  #148 (line in Coconut source)
        return failed(atPositions(  #149 (line in Coconut source)
            ".".join([_coconut_comp_ref.refName for _coconut_comp_ref in path]), [ref.refPosition for ref in path]))  #150 (line in Coconut source)


else:  #135 (line in Coconut source)
    @_coconut_tco  #135 (line in Coconut source)
    @_coconut_match_params('0 x, y, path', {"x": 'SelectionContent', "y": 'SelectionContent', "path": '_coconut.typing.Sequence[Ref]', "return": 'GQLResult[SelectionContent]'})  #135 (line in Coconut source)
    def _merge_content(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #135 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #135 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #135 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #135 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #135 (line in Coconut source)
        if not _coconut_match_check_1:  #141 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #141 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("path" in _coconut_match_kwargs)):  #141 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[0]  #141 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[1]  #141 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("path")  #141 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_7, SelectionSet if TYPE_CHECKING or _coconut_type(SelectionSet) is _coconut_type else _coconut_checkable(SelectionSet))) and (_coconut.isinstance(_coconut_match_temp_8, SelectionSet if TYPE_CHECKING or _coconut_type(SelectionSet) is _coconut_type else _coconut_checkable(SelectionSet))):  #141 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_fields(_coconut_match_temp_7, SelectionSet, 'SelectionSet', 1)  # type: _coconut_matched_fields  #141 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_fields(_coconut_match_temp_8, SelectionSet, 'SelectionSet', 1)  # type: _coconut_matched_fields  #141 (line in Coconut source)
                    _coconut_match_set_name_path = _coconut_match_temp_9  #141 (line in Coconut source)
                    if (_coconut_match_temp_10 is not None) and (_coconut_match_temp_11 is not None):  #141 (line in Coconut source)
                        _coconut_match_set_name_xs = _coconut_match_temp_10[0]  #141 (line in Coconut source)
                        _coconut_match_set_name_ys = _coconut_match_temp_11[0]  #141 (line in Coconut source)
                        if not _coconut_match_kwargs:  #141 (line in Coconut source)
                            _coconut_match_check_1 = True  #141 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_10 is None:  #141 (line in Coconut source)
                        _coconut_match_check_1 = None  #141 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_7, SelectionSet, 'SelectionSet', 1, ())  #141 (line in Coconut source)
            if _coconut_match_check_1:  #141 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #141 (line in Coconut source)
                ys = _coconut_match_set_name_ys  #141 (line in Coconut source)
                path = _coconut_match_set_name_path  #141 (line in Coconut source)

                return _coconut_tail_call_of(mergeSets([xs, ys], path).__fmap__)(SelectionSet)  #142 (line in Coconut source)

        if not _coconut_match_check_1:  #143 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #143 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("path" in _coconut_match_kwargs)):  #143 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[0]  #143 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[1]  #143 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("path")  #143 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_12, UnionSelection if TYPE_CHECKING or _coconut_type(UnionSelection) is _coconut_type else _coconut_checkable(UnionSelection))) and (_coconut.isinstance(_coconut_match_temp_13, UnionSelection if TYPE_CHECKING or _coconut_type(UnionSelection) is _coconut_type else _coconut_checkable(UnionSelection))):  #143 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_fields(_coconut_match_temp_12, UnionSelection, 'UnionSelection', 2)  # type: _coconut_matched_fields  #143 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_match_fields(_coconut_match_temp_13, UnionSelection, 'UnionSelection', 2)  # type: _coconut_matched_fields  #143 (line in Coconut source)
                    _coconut_match_set_name_path = _coconut_match_temp_14  #143 (line in Coconut source)
                    if (_coconut_match_temp_15 is not None) and (_coconut_match_temp_16 is not None):  #143 (line in Coconut source)
                        _coconut_match_set_name_d1 = _coconut_match_temp_15[0]  #143 (line in Coconut source)
                        _coconut_match_set_name_tags1 = _coconut_match_temp_15[1]  #143 (line in Coconut source)
                        _coconut_match_set_name_d2 = _coconut_match_temp_16[0]  #143 (line in Coconut source)
                        _coconut_match_set_name_tags2 = _coconut_match_temp_16[1]  #143 (line in Coconut source)
                        if not _coconut_match_kwargs:  #143 (line in Coconut source)
                            _coconut_match_check_1 = True  #143 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_15 is None:  #143 (line in Coconut source)
                        _coconut_match_check_1 = None  #143 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_12, UnionSelection, 'UnionSelection', 2, ())  #143 (line in Coconut source)
            if _coconut_match_check_1:  #143 (line in Coconut source)
                d1 = _coconut_match_set_name_d1  #143 (line in Coconut source)
                tags1 = _coconut_match_set_name_tags1  #143 (line in Coconut source)
                d2 = _coconut_match_set_name_d2  #143 (line in Coconut source)
                tags2 = _coconut_match_set_name_tags2  #143 (line in Coconut source)
                path = _coconut_match_set_name_path  #143 (line in Coconut source)

                return _coconut_tail_call_of(_merge_defaults(d1, d2, path).__bind__)(  #144 (line in Coconut source)
                    lambda default: mergeTags([*tags1.values(), *tags2.values()], path)  #145 (line in Coconut source)
                    .__fmap__(lambda tags: UnionSelection(default, tags)))  #146 (line in Coconut source)

        if not _coconut_match_check_1:  #148 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #148 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("x" not in _coconut_match_kwargs) and ("y" not in _coconut_match_kwargs):  #148 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_args[0]  #148 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_match_args[1]  #148 (line in Coconut source)
                if not _coconut_match_kwargs:  #148 (line in Coconut source)
                    _coconut_match_check_1 = True  #148 (line in Coconut source)
            if _coconut_match_check_1:  #148 (line in Coconut source)
                x = _coconut_match_set_name_x  #148 (line in Coconut source)
                y = _coconut_match_set_name_y  #148 (line in Coconut source)
                if x == y:  #148 (line in Coconut source)

                    return _coconut_tail_call_of(Success)(x)  #148 (line in Coconut source)
                else:  #148 (line in Coconut source)
                    _coconut_match_check_1 = False  #148 (line in Coconut source)

        if not _coconut_match_check_1:  #149 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #149 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("path" in _coconut_match_kwargs)):  #149 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("path")  #149 (line in Coconut source)
                _coconut_match_set_name_path = _coconut_match_temp_17  #149 (line in Coconut source)
                if not _coconut_match_kwargs:  #149 (line in Coconut source)
                    _coconut_match_check_1 = True  #149 (line in Coconut source)
            if _coconut_match_check_1:  #149 (line in Coconut source)
                path = _coconut_match_set_name_path  #149 (line in Coconut source)

                return _coconut_tail_call_of(failed)(atPositions(  #149 (line in Coconut source)
                    ".".join([_coconut_comp_ref.refName for _coconut_comp_ref in path]), [ref.refPosition for ref in path]))  #150 (line in Coconut source)



        if not _coconut_match_check_1:  #135 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _merge_content', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_1 is None and _coconut_match_left_out_0)  #135 (line in Coconut source)




if TYPE_CHECKING:  #154 (line in Coconut source)
    @_coconut_tco  #154 (line in Coconut source)
    def _merge_defaults(x: Maybe[Selections], y: Maybe[Selections], path: _coconut.typing.Sequence[Ref]) -> GQLResult[Maybe[Selections]]:  #154 (line in Coconut source)

        _coconut_case_fields_2 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #160 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #161 (line in Coconut source)
        if _coconut.isinstance(x, Just) and _coconut.isinstance(y, Just):  #160 (line in Coconut source)
            xs = _coconut.data_fields_tuple(_coconut.fields_of(Just)(x))[0]  #160 (line in Coconut source)
            ys = _coconut.data_fields_tuple(_coconut.fields_of(Just)(y))[0]  #160 (line in Coconut source)
            return mergeSets([xs, ys], path).__fmap__(Just)  #160 (line in Coconut source)
        _coconut_case_instance_4 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #161 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_4):  #161 (line in Coconut source)
            _coconut_case_y_3 = _coconut_sentinel  #161 (line in Coconut source)
            return Success(_coconut_case_y_3)  #161 (line in Coconut source)
        _coconut_case_x_3 = _coconut_sentinel  #162 (line in Coconut source)
        return Success(_coconut_case_x_3)  #162 (line in Coconut source)


else:  #154 (line in Coconut source)
    @_coconut_tco  #154 (line in Coconut source)
    @_coconut_match_params('0 x, y, path', {"x": 'Maybe[Selections]', "y": 'Maybe[Selections]', "path": '_coconut.typing.Sequence[Ref]', "return": 'GQLResult[Maybe[Selections]]'})  #154 (line in Coconut source)
    def _merge_defaults(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #154 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #154 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #154 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #154 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #154 (line in Coconut source)
        if not _coconut_match_check_2:  #160 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #160 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("path" in _coconut_match_kwargs)):  #160 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[0]  #160 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[1]  #160 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("path")  #160 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_18, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just))) and (_coconut.isinstance(_coconut_match_temp_19, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just))):  #160 (line in Coconut source)
                    _coconut_match_temp_21 = _coconut_match_fields(_coconut_match_temp_18, Just, 'Just', 1)  # type: _coconut_matched_fields  #160 (line in Coconut source)
                    _coconut_match_temp_22 = _coconut_match_fields(_coconut_match_temp_19, Just, 'Just', 1)  # type: _coconut_matched_fields  #160 (line in Coconut source)
                    _coconut_match_set_name_path = _coconut_match_temp_20  #160 (line in Coconut source)
                    if (_coconut_match_temp_21 is not None) and (_coconut_match_temp_22 is not None):  #160 (line in Coconut source)
                        _coconut_match_set_name_xs = _coconut_match_temp_21[0]  #160 (line in Coconut source)
                        _coconut_match_set_name_ys = _coconut_match_temp_22[0]  #160 (line in Coconut source)
                        if not _coconut_match_kwargs:  #160 (line in Coconut source)
                            _coconut_match_check_2 = True  #160 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_21 is None:  #160 (line in Coconut source)
                        _coconut_match_check_2 = None  #160 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_18, Just, 'Just', 1, ())  #160 (line in Coconut source)
            if _coconut_match_check_2:  #160 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #160 (line in Coconut source)
                ys = _coconut_match_set_name_ys  #160 (line in Coconut source)
                path = _coconut_match_set_name_path  #160 (line in Coconut source)

                return _coconut_tail_call_of(mergeSets([xs, ys], path).__fmap__)(Just)  #160 (line in Coconut source)

        if not _coconut_match_check_2:  #161 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #161 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("y" not in _coconut_match_kwargs):  #161 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[0]  #161 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_match_args[1]  #161 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_23, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #161 (line in Coconut source)
                    _coconut_match_temp_24 = _coconut_match_fields(_coconut_match_temp_23, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #161 (line in Coconut source)
                    if _coconut_match_temp_24 is not None:  #161 (line in Coconut source)
                        if not _coconut_match_kwargs:  #161 (line in Coconut source)
                            _coconut_match_check_2 = True  #161 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_24 is None:  #161 (line in Coconut source)
                        _coconut_match_check_2 = None  #161 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_23, Nothing, 'Nothing', 0, ())  #161 (line in Coconut source)
            if _coconut_match_check_2:  #161 (line in Coconut source)
                y = _coconut_match_set_name_y  #161 (line in Coconut source)

                return _coconut_tail_call_of(Success)(y)  #161 (line in Coconut source)

        if not _coconut_match_check_2:  #162 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #162 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("x" not in _coconut_match_kwargs):  #162 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_args[0]  #162 (line in Coconut source)
                if not _coconut_match_kwargs:  #162 (line in Coconut source)
                    _coconut_match_check_2 = True  #162 (line in Coconut source)
            if _coconut_match_check_2:  #162 (line in Coconut source)
                x = _coconut_match_set_name_x  #162 (line in Coconut source)

                return _coconut_tail_call_of(Success)(x)  #162 (line in Coconut source)



        if not _coconut_match_check_2:  #154 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _merge_defaults', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_2 is None and _coconut_match_left_out_1)  #154 (line in Coconut source)




@_coconut_tco  #165 (line in Coconut source)
def mergeTags(  #165 (line in Coconut source)
    tags: _coconut.typing.Sequence[UnionTag],  #166 (line in Coconut source)
    path: _coconut.typing.Sequence[Ref]=()  #167 (line in Coconut source)
    ) -> GQLResult[T.Mapping[str, UnionTag]]:  #168 (line in Coconut source)
    """Those for the same type, joined."""  #169 (line in Coconut source)
    return _coconut_tail_call_of(_merge_by_name(  #170 (line in Coconut source)
        tags,  #171 (line in Coconut source)
        ((lambda _coconut_obj: _coconut_obj.unionTagName) if TYPE_CHECKING else _coconut.operator.attrgetter("unionTagName")),  #172 (line in Coconut source)
        lambda x, y: mergeSets([x.unionTagSelection, y.unionTagSelection], path)  #173 (line in Coconut source)
        .__fmap__(_coconut_partial(UnionTag, x.unionTagName))  #174 (line in Coconut source)
        ).__fmap__)(lambda found: frozendict({tag.unionTagName: tag for tag in found}))  #175 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(mergeTags)  #165 (line in Coconut source)
