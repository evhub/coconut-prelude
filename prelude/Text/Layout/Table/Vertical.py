#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xd77c99f3

# Compiled with Coconut version 3.4.0-post_dev137
# This file was compiled from ../../../../prelude-source/Text/Layout/Table/Vertical.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Text.Layout.Table.Vertical (the table-layout package): columns that aren't all
as long as each other as rows.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev137', '39', True)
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



from prelude.base.types import Just  #6 (line in Coconut source)
from prelude.base.types import Maybe  #6 (line in Coconut source)
from prelude.base.types import nothing  #6 (line in Coconut source)
from prelude.Data.List import transpose  #7 (line in Coconut source)
from prelude.Text.Layout.Table.Spec import Center  #8 (line in Coconut source)
from prelude.Text.Layout.Table.Spec import Col  #8 (line in Coconut source)
from prelude.Text.Layout.Table.Spec import End  #8 (line in Coconut source)
from prelude.Text.Layout.Table.Spec import Position  #8 (line in Coconut source)
from prelude.Text.Layout.Table.Spec import Start  #8 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #11 (line in Coconut source)

def vPad(x: _coconut_typevar_A_0, positions: _coconut.typing.Iterable[Position], columns: _coconut.typing.Iterable[Col[_coconut_typevar_A_0]]) -> _coconut.typing.Sequence[_coconut.typing.Sequence[_coconut_typevar_A_0]]:  #11 (line in Coconut source)
    """
    vPad :: a -> [Position V] -> [Col a] -> [Col a]
    -- columns as long as the longest, by adding xs to them
    """  #15 (line in Coconut source)
    _coconut_where_cols_0 = list(columns)  #23 (line in Coconut source)
    _coconut_where_n_0 = max([0, *map(len, _coconut_where_cols_0)])  #24 (line in Coconut source)


    return list(  #16 (line in Coconut source)
        _coconut.map(  #17 (line in Coconut source)
            lambda position, col: _filled(position, x, _coconut_where_n_0 - len(col), list(col)),  #18 (line in Coconut source)
            positions, _coconut_where_cols_0))  #19 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(vPad)  #11 (line in Coconut source)


if TYPE_CHECKING:  #27 (line in Coconut source)
    _coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #27 (line in Coconut source)
    def _filled(position: Position, x: _coconut_typevar_A_1, missing: int, col: _coconut.typing.Sequence[_coconut_typevar_A_1]) -> _coconut.typing.Sequence[_coconut_typevar_A_1]:  #27 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #27 (line in Coconut source)
            if _coconut.isinstance(position, _coconut.unhandled_data_type(Start, 0)[0] or Start) or _coconut.isinstance(position, _coconut.unhandled_data_type(End, 0)[0] or End) or _coconut.isinstance(position, _coconut.unhandled_data_type(Center, 0)[0] or Center):  #27 (line in Coconut source)
                pass  #27 (line in Coconut source)
            else:  #27 (line in Coconut source)
                _coconut.match_must_be_total(position)  #27 (line in Coconut source)
        _coconut_case_fields_0 = _coconut_match_fields(None, Start, 'Start', 0)  # type: _coconut_matched_fields  #29 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, End, 'End', 0)  # type: _coconut_matched_fields  #30 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, Center, 'Center', 0)  # type: _coconut_matched_fields  #31 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(Start, _coconut.typing.cast(Start, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #29 (line in Coconut source)
        if _coconut.is_instance(position, _coconut_case_instance_0):  #29 (line in Coconut source)
            return [*col, *[x,] * missing]  #29 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(End, _coconut.typing.cast(End, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #30 (line in Coconut source)
        if _coconut.is_instance(position, _coconut_case_instance_1):  #30 (line in Coconut source)
            return [*[x,] * missing, *col]  #30 (line in Coconut source)
        _coconut_case_instance_2 = _coconut.instance_of(Center, _coconut.typing.cast(Center, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #31 (line in Coconut source)
        if _coconut.is_instance(position, _coconut_case_instance_2):  #31 (line in Coconut source)
            return [*[x,] * (missing // 2), *col, *[x,] * (missing - missing // 2)]  #32 (line in Coconut source)


        raise _coconut.NotImplementedError  #27 (line in Coconut source)
else:  #27 (line in Coconut source)
    @_coconut_match_params('1 position, x, missing, col', {"position": 'Position', "missing": 'int'})  #27 (line in Coconut source)
    def _filled(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #27 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #27 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #27 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #27 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #27 (line in Coconut source)
        if not _coconut_match_check_0:  #29 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #29 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("missing" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("col" in _coconut_match_kwargs)):  #29 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #29 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #29 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("missing")  #29 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("col")  #29 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, Start if TYPE_CHECKING or _coconut_type(Start) is _coconut_type else _coconut_checkable(Start)):  #29 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_fields(_coconut_match_temp_0, Start, 'Start', 0)  # type: _coconut_matched_fields  #29 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_1  #29 (line in Coconut source)
                    _coconut_match_set_name_missing = _coconut_match_temp_2  #29 (line in Coconut source)
                    _coconut_match_set_name_col = _coconut_match_temp_3  #29 (line in Coconut source)
                    if _coconut_match_temp_4 is not None:  #29 (line in Coconut source)
                        if not _coconut_match_kwargs:  #29 (line in Coconut source)
                            _coconut_match_check_0 = True  #29 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_4 is None:  #29 (line in Coconut source)
                        _coconut_match_check_0 = None  #29 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_0, Start, 'Start', 0, ())  #29 (line in Coconut source)
            if _coconut_match_check_0:  #29 (line in Coconut source)
                x = _coconut_match_set_name_x  #29 (line in Coconut source)
                missing = _coconut_match_set_name_missing  #29 (line in Coconut source)
                col = _coconut_match_set_name_col  #29 (line in Coconut source)

                return [*col, *[x,] * missing]  #29 (line in Coconut source)

        if not _coconut_match_check_0:  #30 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #30 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("missing" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("col" in _coconut_match_kwargs)):  #30 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[0]  #30 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #30 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("missing")  #30 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("col")  #30 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_5, End if TYPE_CHECKING or _coconut_type(End) is _coconut_type else _coconut_checkable(End)):  #30 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_fields(_coconut_match_temp_5, End, 'End', 0)  # type: _coconut_matched_fields  #30 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_6  #30 (line in Coconut source)
                    _coconut_match_set_name_missing = _coconut_match_temp_7  #30 (line in Coconut source)
                    _coconut_match_set_name_col = _coconut_match_temp_8  #30 (line in Coconut source)
                    if _coconut_match_temp_9 is not None:  #30 (line in Coconut source)
                        if not _coconut_match_kwargs:  #30 (line in Coconut source)
                            _coconut_match_check_0 = True  #30 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_9 is None:  #30 (line in Coconut source)
                        _coconut_match_check_0 = None  #30 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_5, End, 'End', 0, ())  #30 (line in Coconut source)
            if _coconut_match_check_0:  #30 (line in Coconut source)
                x = _coconut_match_set_name_x  #30 (line in Coconut source)
                missing = _coconut_match_set_name_missing  #30 (line in Coconut source)
                col = _coconut_match_set_name_col  #30 (line in Coconut source)

                return [*[x,] * missing, *col]  #30 (line in Coconut source)

        if not _coconut_match_check_0:  #31 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #31 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("missing" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("col" in _coconut_match_kwargs)):  #31 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[0]  #31 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #31 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("missing")  #31 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("col")  #31 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_10, Center if TYPE_CHECKING or _coconut_type(Center) is _coconut_type else _coconut_checkable(Center)):  #31 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_fields(_coconut_match_temp_10, Center, 'Center', 0)  # type: _coconut_matched_fields  #31 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_11  #31 (line in Coconut source)
                    _coconut_match_set_name_missing = _coconut_match_temp_12  #31 (line in Coconut source)
                    _coconut_match_set_name_col = _coconut_match_temp_13  #31 (line in Coconut source)
                    if _coconut_match_temp_14 is not None:  #31 (line in Coconut source)
                        if not _coconut_match_kwargs:  #31 (line in Coconut source)
                            _coconut_match_check_0 = True  #31 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_14 is None:  #31 (line in Coconut source)
                        _coconut_match_check_0 = None  #31 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_10, Center, 'Center', 0, ())  #31 (line in Coconut source)
            if _coconut_match_check_0:  #31 (line in Coconut source)
                x = _coconut_match_set_name_x  #31 (line in Coconut source)
                missing = _coconut_match_set_name_missing  #31 (line in Coconut source)
                col = _coconut_match_set_name_col  #31 (line in Coconut source)

                return [*[x,] * (missing // 2), *col, *[x,] * (missing - missing // 2)]  #32 (line in Coconut source)



        if not _coconut_match_check_0:  #27 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _filled[A]', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #27 (line in Coconut source)




_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #35 (line in Coconut source)

@_coconut_tco  #38 (line in Coconut source)
def vPadAll(x: _coconut_typevar_A_2, position: Position, columns: _coconut.typing.Iterable[Col[_coconut_typevar_A_2]]) -> _coconut.typing.Sequence[_coconut.typing.Sequence[_coconut_typevar_A_2]]:  #35 (line in Coconut source)
    """
    vPadAll :: a -> Position V -> [Col a] -> [Col a]
    """  #38 (line in Coconut source)
    return _coconut_tail_call_of(vPad)(x, cycle([position,]), columns)  #39 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(vPadAll)  #35 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #42 (line in Coconut source)

@_coconut_tco  #45 (line in Coconut source)
def colsAsRows(positions: _coconut.typing.Iterable[Position], columns: _coconut.typing.Iterable[Col[_coconut_typevar_A_3]]) -> _coconut.typing.Sequence[_coconut.typing.Sequence[Maybe[_coconut_typevar_A_3]]]:  #42 (line in Coconut source)
    """
    colsAsRows :: [Position V] -> [Col a] -> [Row (Maybe a)]
    """  #45 (line in Coconut source)
    return _coconut_tail_call_of(transpose)(vPad(nothing, positions, [list(map(Just, col)) for col in columns]))  #46 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(colsAsRows)  #42 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #49 (line in Coconut source)

@_coconut_tco  #52 (line in Coconut source)
def colsAsRowsAll(position: Position, columns: _coconut.typing.Iterable[Col[_coconut_typevar_A_4]]) -> _coconut.typing.Sequence[_coconut.typing.Sequence[Maybe[_coconut_typevar_A_4]]]:  #49 (line in Coconut source)
    """
    colsAsRowsAll :: Position V -> [Col a] -> [Row (Maybe a)]
    """  #52 (line in Coconut source)
    return _coconut_tail_call_of(colsAsRows)(cycle([position,]), columns)  #53 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(colsAsRowsAll)  #49 (line in Coconut source)


__all__ = ["vPad", "vPadAll", "colsAsRowsAll", "colsAsRows"]  #56 (line in Coconut source)
