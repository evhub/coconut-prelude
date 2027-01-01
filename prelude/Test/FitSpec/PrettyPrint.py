#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x405242ec

# Compiled with Coconut version 3.4.0-post_dev141
# This file was compiled from ../../../prelude-source/Test/FitSpec/PrettyPrint.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Test.FitSpec.PrettyPrint: text of several lines, side by side, and tables.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev141', '39', True)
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



if TYPE_CHECKING:  #5 (line in Coconut source)
    import typing as T  #5 (line in Coconut source)
else:  #5 (line in Coconut source)
    try:  #5 (line in Coconut source)
        T = _coconut.typing  #5 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #5 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #5 (line in Coconut source)


def _padded(filler: T.Any, rows: _coconut.typing.Sequence[_coconut.typing.Sequence[T.Any]]) -> _coconut.typing.Sequence[_coconut.typing.Sequence[T.Any]]:  #8 (line in Coconut source)
    """
    normalize :: a -> [[a]] -> [[a]]
    -- rows that are all as long as the longest
    """  #12 (line in Coconut source)
    _coconut_where_longest_0 = max(_coconut.map(len, rows), default=0)  #14 (line in Coconut source)


    return [[*row, *([filler,] * (_coconut_where_longest_0 - len(row)))] for row in rows]  #13 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_padded)  #8 (line in Coconut source)


def _unlines(rows: _coconut.typing.Iterable[str]) -> str:  #17 (line in Coconut source)
    return "".join([f"{row}\n" for row in rows])  #17 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_unlines)  #17 (line in Coconut source)


@_coconut_tco  #20 (line in Coconut source)
def beside(left: str, right: str) -> str:  #20 (line in Coconut source)
    """
    beside :: String -> String -> String
    -- the lines of one text to the left of another's
    """  #24 (line in Coconut source)
    _coconut_where_lefts_0, _coconut_where_rights_0 = _padded("", [left.splitlines(), right.splitlines()])  #26 (line in Coconut source)
    _coconut_where_width_0 = max(_coconut.map(len, _coconut_where_lefts_0), default=0)  #27 (line in Coconut source)


    return _coconut_tail_call_of(_unlines)((x.ljust(_coconut_where_width_0) + y for x, y in zip(_coconut_where_lefts_0, _coconut_where_rights_0)))  #25 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(beside)  #20 (line in Coconut source)


def above(top: str, bottom: str) -> str:  #30 (line in Coconut source)
    """
    above :: String -> String -> String
    -- one text over another, with a new line between them if there's none
    """  #34 (line in Coconut source)
    return top + ("" if top.endswith("\n") or bottom.startswith("\n") else "\n") + bottom  #35 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(above)  #30 (line in Coconut source)


if TYPE_CHECKING:  #38 (line in Coconut source)
    def showTuple(parts: _coconut.typing.Sequence[str]) -> str:  #38 (line in Coconut source)
        """
    showTuple :: [String] -> String
    """  #38 (line in Coconut source)

        _coconut.must_not_be_text(_coconut.matched_text((parts,)))  #43 (line in Coconut source)
        if _coconut.isinstance(parts, _coconut.abc.Sequence) and not _coconut.isinstance(parts, (_coconut.str, _coconut.bytes)) and _coconut.len(parts) == 0:  #43 (line in Coconut source)
            return ""  #43 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((parts,)))  #44 (line in Coconut source)
        if _coconut.isinstance(parts, _coconut.abc.Sequence) and not _coconut.isinstance(parts, (_coconut.str, _coconut.bytes)) and _coconut.len(parts) == 1:  #44 (line in Coconut source)
            _coconut_case_part_0 = parts[0]  # pyright: ignore[reportGeneralTypeIssues]  #44 (line in Coconut source)
            return _coconut_case_part_0  #44 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((parts,)))  #45 (line in Coconut source)
        _coconut_case_item_0 = parts  #45 (line in Coconut source)
        if _coconut.bool():  #45 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_0, (_coconut.str, _coconut.bytes))  #45 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_0) >= 1  #45 (line in Coconut source)
            _coconut_case_part_1 = _coconut_case_item_0[0]  # pyright: ignore[reportGeneralTypeIssues]  #45 (line in Coconut source)
            _coconut_case_parts_0 = _coconut.list(_coconut_case_item_0)[1:]  #45 (line in Coconut source)
            if any(("\n" in s for s in (_coconut_case_part_1, *_coconut_case_parts_0))):  #45 (line in Coconut source)
                return ((beside)("( ", _coconut_case_part_1)) + "".join([(beside)(", ", s) for s in _coconut_case_parts_0])[:-1] + " )\n"  #46 (line in Coconut source)
        return f"({','.join(parts)})"  #47 (line in Coconut source)


else:  #38 (line in Coconut source)
    @_coconut_match_params('0 parts', {"parts": '_coconut.typing.Sequence[str]', "return": 'str'})  #38 (line in Coconut source)
    def showTuple(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #38 (line in Coconut source)
        """
    showTuple :: [String] -> String
    """  #38 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #38 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #38 (line in Coconut source)

        _coconut_match_iterators_0 = _coconut_match_iterators()  #38 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #38 (line in Coconut source)
        if not _coconut_match_check_0:  #43 (line in Coconut source)
            if not TYPE_CHECKING:  #43 (line in Coconut source)
                _coconut_case_fact_0 = (_coconut.len(_coconut_match_args[0]) if (_coconut.isinstance(_coconut_match_args[0], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[0], _coconut.list) or _coconut.isinstance(_coconut_match_args[0], _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_args[0], "ndim", 1) != 0)) else -1) if _coconut_match_args_len == 1 else -1  #43 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 == 0:  #43 (line in Coconut source)
                if _coconut_match_args_len == 1:  #43 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[0]  #43 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_0) == 0):  #43 (line in Coconut source)
                        if not _coconut_match_kwargs:  #43 (line in Coconut source)
                            _coconut_match_check_0 = True  #43 (line in Coconut source)
                if _coconut_match_check_0:  #43 (line in Coconut source)
                    if _coconut_match_iterators_0 and not TYPE_CHECKING:  #43 (line in Coconut source)
                        _coconut_match_iterators_0.clear()  #43 (line in Coconut source)
                    if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #43 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case([])\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #43 (line in Coconut source)

                    return ""  #43 (line in Coconut source)

        if not _coconut_match_check_0:  #44 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 == 1:  #44 (line in Coconut source)
                if _coconut_match_args_len == 1:  #44 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_args[0]  #44 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list) or _coconut.isinstance(_coconut_match_temp_1, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_1, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_1) == 1):  #44 (line in Coconut source)
                        _coconut_match_set_name_part = _coconut_match_temp_1[0]  #44 (line in Coconut source)
                        if not _coconut_match_kwargs:  #44 (line in Coconut source)
                            _coconut_match_check_0 = True  #44 (line in Coconut source)
                if _coconut_match_check_0:  #44 (line in Coconut source)
                    part = _coconut_match_set_name_part  #44 (line in Coconut source)
                    if _coconut_match_iterators_0 and not TYPE_CHECKING:  #44 (line in Coconut source)
                        _coconut_match_iterators_0.clear()  #44 (line in Coconut source)
                    if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_1, _coconut.str_like_types)):  #44 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case([part])\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #44 (line in Coconut source)

                    return part  #44 (line in Coconut source)

        if not _coconut_match_check_0:  #45 (line in Coconut source)
            if _coconut_match_args_len == 1:  #45 (line in Coconut source)
                if (not TYPE_CHECKING and _coconut_type(_coconut_match_args[0]) in _coconut_iterable_types or _coconut.isinstance(_coconut_match_args[0], _coconut.abc.Iterable) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_args[0], "ndim", 1) != 0)):  #45 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut.list(_coconut_match_iterators_0.take(_coconut.iter(_coconut_match_args[0]), _coconut_match_args[0])) if TYPE_CHECKING or _coconut_type(_coconut_match_args[0]) is not _coconut.list else _coconut_match_args[0]  #45 (line in Coconut source)
                    if _coconut.len(_coconut_match_temp_2) >= 1:  #45 (line in Coconut source)
                        _coconut_match_set_name_part = _coconut_match_temp_2[0]  #45 (line in Coconut source)
                        _coconut_match_temp_3 = _coconut_match_temp_2[1:]  #45 (line in Coconut source)
                        _coconut_match_set_name_parts = _coconut_match_temp_3  #45 (line in Coconut source)
                        if not _coconut_match_kwargs:  #45 (line in Coconut source)
                            _coconut_match_check_0 = True  #45 (line in Coconut source)
            if _coconut_match_check_0:  #45 (line in Coconut source)
                part = _coconut_match_set_name_part  #45 (line in Coconut source)
                parts = _coconut_match_set_name_parts  #45 (line in Coconut source)
                if any(("\n" in s for s in (part, *parts))):  #45 (line in Coconut source)
                    if _coconut_match_iterators_0 and not TYPE_CHECKING:  #45 (line in Coconut source)
                        _coconut_match_iterators_0.clear()  #45 (line in Coconut source)
                    if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_args[0], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[0], _coconut.list)) and (not _coconut.isinstance(_coconut_match_args[0], _coconut.abc.Sequence) or _coconut.isinstance(_coconut_match_args[0], _coconut.str_like_types))):  #45 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case([part, *parts] if any("\\n" in s for s in (part, *parts)))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #45 (line in Coconut source)

                    return ((beside)("( ", part)) + "".join([(beside)(", ", s) for s in parts])[:-1] + " )\n"  #46 (line in Coconut source)
                else:  #45 (line in Coconut source)
                    _coconut_match_check_0 = False  #45 (line in Coconut source)

        if not _coconut_match_check_0:  #47 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("parts" in _coconut_match_kwargs)):  #47 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("parts")  #47 (line in Coconut source)
                _coconut_match_set_name_parts = _coconut_match_temp_4  #47 (line in Coconut source)
                if not _coconut_match_kwargs:  #47 (line in Coconut source)
                    _coconut_match_check_0 = True  #47 (line in Coconut source)
            if _coconut_match_check_0:  #47 (line in Coconut source)
                parts = _coconut_match_set_name_parts  #47 (line in Coconut source)
                if _coconut_match_iterators_0 and not TYPE_CHECKING:  #47 (line in Coconut source)
                    parts, = _coconut_match_iterators_0.finish((0,), parts)  #47 (line in Coconut source)

                return f"({','.join(parts)})"  #47 (line in Coconut source)



        if _coconut_match_check_0 is False:  #38 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def showTuple', _coconut_match_args, _coconut_match_kwargs)  #38 (line in Coconut source)




@_coconut_tco  #50 (line in Coconut source)
def table(separator: str, rows: _coconut.typing.Sequence[_coconut.typing.Sequence[str]]) -> str:  #50 (line in Coconut source)
    """
    table :: String -> [[String]] -> String
    -- rows of cells, which can have several lines
    """  #54 (line in Coconut source)
    _coconut_where_columns_0 = [  #60 (line in Coconut source)
        [line for cell in column for line in cell]  #61 (line in Coconut source)
        for column in zip(*(  #62 (line in Coconut source)
            _padded("", [cell.splitlines() for cell in row])  #63 (line in Coconut source)
            for row in _padded("", rows)))]  #64 (line in Coconut source)


    return _coconut_tail_call_of(_unlines)(  #55 (line in Coconut source)
        (separator.join(cells).rstrip(" ") for cells in zip(*(  #56 (line in Coconut source)
            [line.ljust(max(_coconut.map(len, column))) for line in column] for column in _coconut_where_columns_0))))  #57 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(table)  #50 (line in Coconut source)


@_coconut_tco  #69 (line in Coconut source)
def columns(separator: str, texts: _coconut.typing.Sequence[str]) -> str:  #69 (line in Coconut source)
    """
    columns :: String -> [String] -> String
    """  #72 (line in Coconut source)
    return _coconut_tail_call_of(table)(separator, [texts,])  #73 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(columns)  #69 (line in Coconut source)


def _plural(what: str) -> str:  #76 (line in Coconut source)
    return (what + "s" if what.endswith(("se", "n"))  #77 (line in Coconut source)
        else what[:-1] + "ies" if what.endswith("y")  #78 (line in Coconut source)
        else what)  #79 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_plural)  #76 (line in Coconut source)


def showQuantity(n: int, what: str) -> str:  #83 (line in Coconut source)
    """
    showQuantity :: Int -> String -> String
    """  #86 (line in Coconut source)
    return f"{n} {(what if n == 1 else _plural(what))}"  #87 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(showQuantity)  #83 (line in Coconut source)


if TYPE_CHECKING:  #90 (line in Coconut source)
    def showEach(what: str, xs: _coconut.typing.Sequence[T.Any]) -> str:  #90 (line in Coconut source)
        """
    showEach :: Show a => String -> [a] -> String
    """  #90 (line in Coconut source)

        _coconut.must_not_be_text(_coconut.matched_text((xs,)))  #95 (line in Coconut source)
        if _coconut.isinstance(xs, _coconut.abc.Sequence) and not _coconut.isinstance(xs, (_coconut.str, _coconut.bytes)) and _coconut.len(xs) == 1:  #95 (line in Coconut source)
            _coconut_case_x_0 = xs[0]  # pyright: ignore[reportGeneralTypeIssues]  #95 (line in Coconut source)
            return f"{what} {_coconut_case_x_0}"  #95 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((xs,)))  #96 (line in Coconut source)
        _coconut_case_item_1 = xs  #96 (line in Coconut source)
        if _coconut.bool():  #96 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_1, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_1, (_coconut.str, _coconut.bytes))  #96 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_1) >= 1  #96 (line in Coconut source)
            _coconut_case_x_1 = _coconut_case_item_1[-1]  # pyright: ignore[reportGeneralTypeIssues]  #96 (line in Coconut source)
            _coconut_case_xs_0 = _coconut.list(_coconut_case_item_1)[0:-1]  #96 (line in Coconut source)
            return f"each of {_plural(what)} {', '.join(_coconut.map(str, _coconut_case_xs_0))} and {_coconut_case_x_1}"  #96 (line in Coconut source)


        raise _coconut.NotImplementedError  #90 (line in Coconut source)
else:  #90 (line in Coconut source)
    @_coconut_match_params('2 what, xs', {"what": 'str', "xs": '_coconut.typing.Sequence[T.Any]', "return": 'str'})  #90 (line in Coconut source)
    def showEach(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #90 (line in Coconut source)
        """
    showEach :: Show a => String -> [a] -> String
    """  #90 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #90 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #90 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #90 (line in Coconut source)
        if not _coconut_match_check_1:  #95 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("what" not in _coconut_match_kwargs):  #95 (line in Coconut source)
                _coconut_match_set_name_what = _coconut_match_args[0]  #95 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[1]  #95 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_5, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_5, _coconut.list) or _coconut.isinstance(_coconut_match_temp_5, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_5, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_5) == 1):  #95 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_5[0]  #95 (line in Coconut source)
                    if not _coconut_match_kwargs:  #95 (line in Coconut source)
                        _coconut_match_check_1 = True  #95 (line in Coconut source)
            if _coconut_match_check_1:  #95 (line in Coconut source)
                what = _coconut_match_set_name_what  #95 (line in Coconut source)
                x = _coconut_match_set_name_x  #95 (line in Coconut source)
                if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_5, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_5, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_5, _coconut.str_like_types)):  #95 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(what, [x])\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #95 (line in Coconut source)

                return f"{what} {x}"  #95 (line in Coconut source)

        if not _coconut_match_check_1:  #96 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("what" not in _coconut_match_kwargs):  #96 (line in Coconut source)
                if (not TYPE_CHECKING and _coconut_type(_coconut_match_args[1]) in _coconut_iterable_types or _coconut.isinstance(_coconut_match_args[1], _coconut.abc.Iterable) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_args[1], "ndim", 1) != 0)):  #96 (line in Coconut source)
                    _coconut_match_set_name_what = _coconut_match_args[0]  #96 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut.list(_coconut_match_args[1]) if TYPE_CHECKING or _coconut_type(_coconut_match_args[1]) is not _coconut.list else _coconut_match_args[1]  #96 (line in Coconut source)
                    if _coconut.len(_coconut_match_temp_6) >= 1:  #96 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_6[-1]  #96 (line in Coconut source)
                        _coconut_match_temp_7 = _coconut_match_temp_6[:-1]  #96 (line in Coconut source)
                        _coconut_match_set_name_xs = _coconut_match_temp_7  #96 (line in Coconut source)
                        if not _coconut_match_kwargs:  #96 (line in Coconut source)
                            _coconut_match_check_1 = True  #96 (line in Coconut source)
            if _coconut_match_check_1:  #96 (line in Coconut source)
                what = _coconut_match_set_name_what  #96 (line in Coconut source)
                x = _coconut_match_set_name_x  #96 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #96 (line in Coconut source)
                if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_args[1], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[1], _coconut.list)) and (not _coconut.isinstance(_coconut_match_args[1], _coconut.abc.Sequence) or _coconut.isinstance(_coconut_match_args[1], _coconut.str_like_types))):  #96 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(what, [*xs, x])\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #96 (line in Coconut source)

                return f"each of {_plural(what)} {', '.join(_coconut.map(str, xs))} and {x}"  #96 (line in Coconut source)



        if _coconut_match_check_1 is False:  #90 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def showEach', _coconut_match_args, _coconut_match_kwargs)  #90 (line in Coconut source)




def headToUpper(s: str) -> str:  #99 (line in Coconut source)
    """
    headToUpper :: String -> String
    """  #102 (line in Coconut source)
    return s[:1].upper() + s[1:]  #103 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(headToUpper)  #99 (line in Coconut source)


__all__ = [  #106 (line in Coconut source)
    "above",  #107 (line in Coconut source)
    "beside",  #108 (line in Coconut source)
    "columns",  #109 (line in Coconut source)
    "headToUpper",  #110 (line in Coconut source)
    "showEach",  #111 (line in Coconut source)
    "showQuantity",  #112 (line in Coconut source)
    "showTuple",  #113 (line in Coconut source)
    "table"]  #114 (line in Coconut source)
