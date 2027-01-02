#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x1c85a6a4

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../prelude-source/Granite/Stat.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Granite.Stat: the statistics that layers show in place of their data: histograms,
densities, trends, box plots, counts, and summaries.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev144', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__)))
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
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-1])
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



from bisect import bisect_right  #6 (line in Coconut source)
from collections import Counter  #7 (line in Coconut source)
import math  #8 (line in Coconut source)
if TYPE_CHECKING:  #9 (line in Coconut source)
    import typing as T  #9 (line in Coconut source)
else:  #9 (line in Coconut source)
    try:  #9 (line in Coconut source)
        T = _coconut.typing  #9 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #9 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #9 (line in Coconut source)

from prelude.base.types import Maybe  #11 (line in Coconut source)
from prelude.base.types import maybe  #11 (line in Coconut source)
from prelude.Granite.Data.Frame import ColCat  #12 (line in Coconut source)
from prelude.Granite.Data.Frame import ColNum  #12 (line in Coconut source)
from prelude.Granite.Data.Frame import DataFrame  #12 (line in Coconut source)
from prelude.Granite.Data.Frame import columnAsNum  #12 (line in Coconut source)
from prelude.Granite.Data.Frame import fromColumns  #12 (line in Coconut source)
from prelude.Granite.Data.Frame import lookupColumn  #12 (line in Coconut source)
from prelude.Granite.Data.Frame import textOr  #12 (line in Coconut source)
from prelude.Granite.Spec import BinByCount  #21 (line in Coconut source)
from prelude.Granite.Spec import BinByEdges  #21 (line in Coconut source)
from prelude.Granite.Spec import BinByWidth  #21 (line in Coconut source)
from prelude.Granite.Spec import BinSpec  #21 (line in Coconut source)
from prelude.Granite.Spec import ColumnRef  #21 (line in Coconut source)
from prelude.Granite.Spec import Mapping  #21 (line in Coconut source)
from prelude.Granite.Spec import SmoothLm  #21 (line in Coconut source)
from prelude.Granite.Spec import SmoothLoess  #21 (line in Coconut source)
from prelude.Granite.Spec import SmoothMethod  #21 (line in Coconut source)
from prelude.Granite.Spec import SmoothMovingAvg  #21 (line in Coconut source)
from prelude.Granite.Spec import Stat  #21 (line in Coconut source)
from prelude.Granite.Spec import StatBin  #21 (line in Coconut source)
from prelude.Granite.Spec import StatBoxplot  #21 (line in Coconut source)
from prelude.Granite.Spec import StatCount  #21 (line in Coconut source)
from prelude.Granite.Spec import StatDensity  #21 (line in Coconut source)
from prelude.Granite.Spec import StatIdentity  #21 (line in Coconut source)
from prelude.Granite.Spec import StatSmooth  #21 (line in Coconut source)
from prelude.Granite.Spec import StatSummary  #21 (line in Coconut source)
from prelude.Granite.Spec import SummaryFun  #21 (line in Coconut source)
from prelude.Granite.Spec import SumMean  #21 (line in Coconut source)
from prelude.Granite.Spec import SumMedian  #21 (line in Coconut source)
from prelude.Granite.Spec import SumQuantile  #21 (line in Coconut source)
from prelude.Granite.Spec import SumSum  #21 (line in Coconut source)


if TYPE_CHECKING:  #48 (line in Coconut source)
    @_coconut_tco  #48 (line in Coconut source)
    def applyStat(stat: Stat, m: Mapping, df: DataFrame) -> DataFrame:  #48 (line in Coconut source)
        """
    applyStat :: Stat -> Mapping -> DataFrame -> DataFrame
    -- what there is to draw, in columns with the same names (or the data itself,
    --  if it doesn't have the numbers that this needs)
    """  #48 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #48 (line in Coconut source)
            if _coconut.isinstance(stat, _coconut.unhandled_data_type(StatIdentity, 0)[0] or StatIdentity) or _coconut.isinstance(stat, _coconut.unhandled_data_type(StatBin, 1)[0] or StatBin) or _coconut.isinstance(stat, _coconut.unhandled_data_type(StatDensity, 0)[0] or StatDensity) or _coconut.isinstance(stat, _coconut.unhandled_data_type(StatSmooth, 1)[0] or StatSmooth) or _coconut.isinstance(stat, _coconut.unhandled_data_type(StatBoxplot, 0)[0] or StatBoxplot) or _coconut.isinstance(stat, _coconut.unhandled_data_type(StatCount, 0)[0] or StatCount) or _coconut.isinstance(stat, _coconut.unhandled_data_type(StatSummary, 1)[0] or StatSummary):  #48 (line in Coconut source)
                pass  #48 (line in Coconut source)
            else:  #48 (line in Coconut source)
                _coconut.match_must_be_total(stat)  #48 (line in Coconut source)
        _coconut_case_fields_0 = _coconut_match_fields(None, StatIdentity, 'StatIdentity', 0)  # type: _coconut_matched_fields  #55 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, StatBin, 'StatBin', 1)  # type: _coconut_matched_fields  #56 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, StatDensity, 'StatDensity', 0)  # type: _coconut_matched_fields  #58 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, StatSmooth, 'StatSmooth', 1)  # type: _coconut_matched_fields  #60 (line in Coconut source)
        _coconut_case_fields_4 = _coconut_match_fields(None, StatBoxplot, 'StatBoxplot', 0)  # type: _coconut_matched_fields  #68 (line in Coconut source)
        _coconut_case_fields_5 = _coconut_match_fields(None, StatCount, 'StatCount', 0)  # type: _coconut_matched_fields  #70 (line in Coconut source)
        _coconut_case_fields_6 = _coconut_match_fields(None, StatSummary, 'StatSummary', 1)  # type: _coconut_matched_fields  #78 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(StatIdentity, _coconut.typing.cast(StatIdentity, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #55 (line in Coconut source)
        if _coconut.is_instance(stat, _coconut_case_instance_0):  #55 (line in Coconut source)
            return df  #55 (line in Coconut source)
        if _coconut.isinstance(stat, StatBin):  #56 (line in Coconut source)
            spec = _coconut.data_fields_tuple(_coconut.fields_of(StatBin)(stat))[0]  #56 (line in Coconut source)
            return _of_numbers(m.aesX, df, lambda xs: _curve(m, "x", "count", binData(spec, xs)))  #57 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(StatDensity, _coconut.typing.cast(StatDensity, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #58 (line in Coconut source)
        if _coconut.is_instance(stat, _coconut_case_instance_1):  #58 (line in Coconut source)
            return _of_numbers(m.aesX, df, lambda xs: _curve(m, "x", "density", kdeData(128, xs)))  #59 (line in Coconut source)
        if _coconut.isinstance(stat, StatSmooth):  #60 (line in Coconut source)
            way = _coconut.data_fields_tuple(_coconut.fields_of(StatSmooth)(stat))[0]  #60 (line in Coconut source)
            return _of_numbers(  #61 (line in Coconut source)
                m.aesX,  #62 (line in Coconut source)
                df,  #63 (line in Coconut source)
                lambda xs: _of_numbers(  #64 (line in Coconut source)
                    m.aesY, df, lambda ys: _curve(m, "x", "y", _smoothed(way, xs, ys))))  #65 (line in Coconut source)
        _coconut_case_instance_2 = _coconut.instance_of(StatBoxplot, _coconut.typing.cast(StatBoxplot, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #68 (line in Coconut source)
        if _coconut.is_instance(stat, _coconut_case_instance_2):  #68 (line in Coconut source)
            return _of_numbers(m.aesY, df, lambda ys: _boxes(m, _groups(m, df, ys)))  #69 (line in Coconut source)
        _coconut_case_instance_3 = _coconut.instance_of(StatCount, _coconut.typing.cast(StatCount, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #70 (line in Coconut source)
        if _coconut.is_instance(stat, _coconut_case_instance_3):  #70 (line in Coconut source)
            _coconut_where_found_0 = countByCategory(textOr("", m.aesX, df, 0))  #77 (line in Coconut source)
            return fromColumns([  #71 (line in Coconut source)
                    (refName(m.aesX, "x"), ColCat([name for name, _ in _coconut_where_found_0])),  #73 (line in Coconut source)
                    (refName(m.aesY, "count"), ColNum([float(n) for _, n in _coconut_where_found_0]))])  #74 (line in Coconut source)

        if _coconut.isinstance(stat, StatSummary):  #78 (line in Coconut source)
            func = _coconut.data_fields_tuple(_coconut.fields_of(StatSummary)(stat))[0]  #78 (line in Coconut source)
            return _of_numbers(  #79 (line in Coconut source)
                m.aesY,  #80 (line in Coconut source)
                df,  #81 (line in Coconut source)
                lambda ys: _summary(  #82 (line in Coconut source)
                    m, [(name, _summarized(func, vs)) for name, vs in _groups(m, df, ys)]))  #83 (line in Coconut source)


        raise _coconut.NotImplementedError  #48 (line in Coconut source)
else:  #48 (line in Coconut source)
    @_coconut_tco  #48 (line in Coconut source)
    @_coconut_match_params('1 stat, m, df', {"stat": 'Stat', "m": 'Mapping', "df": 'DataFrame', "return": 'DataFrame'})  #48 (line in Coconut source)
    def applyStat(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #48 (line in Coconut source)
        """
    applyStat :: Stat -> Mapping -> DataFrame -> DataFrame
    -- what there is to draw, in columns with the same names (or the data itself,
    --  if it doesn't have the numbers that this needs)
    """  #48 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #48 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #48 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #48 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #48 (line in Coconut source)
        if not _coconut_match_check_0:  #55 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #55 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("df" in _coconut_match_kwargs)):  #55 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #55 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("df")  #55 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, StatIdentity if TYPE_CHECKING or _coconut_type(StatIdentity) is _coconut_type else _coconut_checkable(StatIdentity)):  #55 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_fields(_coconut_match_temp_0, StatIdentity, 'StatIdentity', 0)  # type: _coconut_matched_fields  #55 (line in Coconut source)
                    _coconut_match_set_name_df = _coconut_match_temp_1  #55 (line in Coconut source)
                    if _coconut_match_temp_2 is not None:  #55 (line in Coconut source)
                        if not _coconut_match_kwargs:  #55 (line in Coconut source)
                            _coconut_match_check_0 = True  #55 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_2 is None:  #55 (line in Coconut source)
                        _coconut_match_check_0 = None  #55 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_0, StatIdentity, 'StatIdentity', 0, ())  #55 (line in Coconut source)
            if _coconut_match_check_0:  #55 (line in Coconut source)
                df = _coconut_match_set_name_df  #55 (line in Coconut source)

                return df  #55 (line in Coconut source)

        if not _coconut_match_check_0:  #56 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #56 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("m" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("df" in _coconut_match_kwargs)):  #56 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0]  #56 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("m")  #56 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("df")  #56 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_3, StatBin if TYPE_CHECKING or _coconut_type(StatBin) is _coconut_type else _coconut_checkable(StatBin)):  #56 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_fields(_coconut_match_temp_3, StatBin, 'StatBin', 1)  # type: _coconut_matched_fields  #56 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_match_temp_4  #56 (line in Coconut source)
                    _coconut_match_set_name_df = _coconut_match_temp_5  #56 (line in Coconut source)
                    if _coconut_match_temp_6 is not None:  #56 (line in Coconut source)
                        _coconut_match_set_name_spec = _coconut_match_temp_6[0]  #56 (line in Coconut source)
                        if not _coconut_match_kwargs:  #56 (line in Coconut source)
                            _coconut_match_check_0 = True  #56 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_6 is None:  #56 (line in Coconut source)
                        _coconut_match_check_0 = None  #56 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_3, StatBin, 'StatBin', 1, ())  #56 (line in Coconut source)
            if _coconut_match_check_0:  #56 (line in Coconut source)
                spec = _coconut_match_set_name_spec  #56 (line in Coconut source)
                m = _coconut_match_set_name_m  #56 (line in Coconut source)
                df = _coconut_match_set_name_df  #56 (line in Coconut source)

                return _coconut_tail_call_of(_of_numbers)(m.aesX, df, lambda xs: _curve(m, "x", "count", binData(spec, xs)))  #57 (line in Coconut source)

        if not _coconut_match_check_0:  #58 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #58 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("m" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("df" in _coconut_match_kwargs)):  #58 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[0]  #58 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("m")  #58 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("df")  #58 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_7, StatDensity if TYPE_CHECKING or _coconut_type(StatDensity) is _coconut_type else _coconut_checkable(StatDensity)):  #58 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_fields(_coconut_match_temp_7, StatDensity, 'StatDensity', 0)  # type: _coconut_matched_fields  #58 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_match_temp_8  #58 (line in Coconut source)
                    _coconut_match_set_name_df = _coconut_match_temp_9  #58 (line in Coconut source)
                    if _coconut_match_temp_10 is not None:  #58 (line in Coconut source)
                        if not _coconut_match_kwargs:  #58 (line in Coconut source)
                            _coconut_match_check_0 = True  #58 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_10 is None:  #58 (line in Coconut source)
                        _coconut_match_check_0 = None  #58 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_7, StatDensity, 'StatDensity', 0, ())  #58 (line in Coconut source)
            if _coconut_match_check_0:  #58 (line in Coconut source)
                m = _coconut_match_set_name_m  #58 (line in Coconut source)
                df = _coconut_match_set_name_df  #58 (line in Coconut source)

                return _coconut_tail_call_of(_of_numbers)(m.aesX, df, lambda xs: _curve(m, "x", "density", kdeData(128, xs)))  #59 (line in Coconut source)

        if not _coconut_match_check_0:  #60 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #60 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("m" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("df" in _coconut_match_kwargs)):  #60 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[0]  #60 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("m")  #60 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("df")  #60 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_11, StatSmooth if TYPE_CHECKING or _coconut_type(StatSmooth) is _coconut_type else _coconut_checkable(StatSmooth)):  #60 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_fields(_coconut_match_temp_11, StatSmooth, 'StatSmooth', 1)  # type: _coconut_matched_fields  #60 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_match_temp_12  #60 (line in Coconut source)
                    _coconut_match_set_name_df = _coconut_match_temp_13  #60 (line in Coconut source)
                    if _coconut_match_temp_14 is not None:  #60 (line in Coconut source)
                        _coconut_match_set_name_way = _coconut_match_temp_14[0]  #60 (line in Coconut source)
                        if not _coconut_match_kwargs:  #60 (line in Coconut source)
                            _coconut_match_check_0 = True  #60 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_14 is None:  #60 (line in Coconut source)
                        _coconut_match_check_0 = None  #60 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_11, StatSmooth, 'StatSmooth', 1, ())  #60 (line in Coconut source)
            if _coconut_match_check_0:  #60 (line in Coconut source)
                way = _coconut_match_set_name_way  #60 (line in Coconut source)
                m = _coconut_match_set_name_m  #60 (line in Coconut source)
                df = _coconut_match_set_name_df  #60 (line in Coconut source)

                return _coconut_tail_call_of(_of_numbers)(  #61 (line in Coconut source)
                    m.aesX,  #62 (line in Coconut source)
                    df,  #63 (line in Coconut source)
                    lambda xs: _of_numbers(  #64 (line in Coconut source)
                        m.aesY, df, lambda ys: _curve(m, "x", "y", _smoothed(way, xs, ys))))  #65 (line in Coconut source)

        if not _coconut_match_check_0:  #68 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #68 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("m" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("df" in _coconut_match_kwargs)):  #68 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[0]  #68 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("m")  #68 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("df")  #68 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_15, StatBoxplot if TYPE_CHECKING or _coconut_type(StatBoxplot) is _coconut_type else _coconut_checkable(StatBoxplot)):  #68 (line in Coconut source)
                    _coconut_match_temp_18 = _coconut_match_fields(_coconut_match_temp_15, StatBoxplot, 'StatBoxplot', 0)  # type: _coconut_matched_fields  #68 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_match_temp_16  #68 (line in Coconut source)
                    _coconut_match_set_name_df = _coconut_match_temp_17  #68 (line in Coconut source)
                    if _coconut_match_temp_18 is not None:  #68 (line in Coconut source)
                        if not _coconut_match_kwargs:  #68 (line in Coconut source)
                            _coconut_match_check_0 = True  #68 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_18 is None:  #68 (line in Coconut source)
                        _coconut_match_check_0 = None  #68 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_15, StatBoxplot, 'StatBoxplot', 0, ())  #68 (line in Coconut source)
            if _coconut_match_check_0:  #68 (line in Coconut source)
                m = _coconut_match_set_name_m  #68 (line in Coconut source)
                df = _coconut_match_set_name_df  #68 (line in Coconut source)

                return _coconut_tail_call_of(_of_numbers)(m.aesY, df, lambda ys: _boxes(m, _groups(m, df, ys)))  #69 (line in Coconut source)

        if not _coconut_match_check_0:  #70 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #70 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("m" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("df" in _coconut_match_kwargs)):  #70 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[0]  #70 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("m")  #70 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("df")  #70 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_19, StatCount if TYPE_CHECKING or _coconut_type(StatCount) is _coconut_type else _coconut_checkable(StatCount)):  #70 (line in Coconut source)
                    _coconut_match_temp_22 = _coconut_match_fields(_coconut_match_temp_19, StatCount, 'StatCount', 0)  # type: _coconut_matched_fields  #70 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_match_temp_20  #70 (line in Coconut source)
                    _coconut_match_set_name_df = _coconut_match_temp_21  #70 (line in Coconut source)
                    if _coconut_match_temp_22 is not None:  #70 (line in Coconut source)
                        if not _coconut_match_kwargs:  #70 (line in Coconut source)
                            _coconut_match_check_0 = True  #70 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_22 is None:  #70 (line in Coconut source)
                        _coconut_match_check_0 = None  #70 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_19, StatCount, 'StatCount', 0, ())  #70 (line in Coconut source)
            if _coconut_match_check_0:  #70 (line in Coconut source)
                m = _coconut_match_set_name_m  #70 (line in Coconut source)
                df = _coconut_match_set_name_df  #70 (line in Coconut source)

                _coconut_where_found_0 = countByCategory(textOr("", m.aesX, df, 0))  #77 (line in Coconut source)
                return _coconut_tail_call_of(fromColumns)([  #71 (line in Coconut source)
                        (refName(m.aesX, "x"), ColCat([name for name, _ in _coconut_where_found_0])),  #73 (line in Coconut source)
                        (refName(m.aesY, "count"), ColNum([float(n) for _, n in _coconut_where_found_0]))])  #74 (line in Coconut source)


        if not _coconut_match_check_0:  #78 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #78 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("m" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("df" in _coconut_match_kwargs)):  #78 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[0]  #78 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("m")  #78 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("df")  #78 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_23, StatSummary if TYPE_CHECKING or _coconut_type(StatSummary) is _coconut_type else _coconut_checkable(StatSummary)):  #78 (line in Coconut source)
                    _coconut_match_temp_26 = _coconut_match_fields(_coconut_match_temp_23, StatSummary, 'StatSummary', 1)  # type: _coconut_matched_fields  #78 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_match_temp_24  #78 (line in Coconut source)
                    _coconut_match_set_name_df = _coconut_match_temp_25  #78 (line in Coconut source)
                    if _coconut_match_temp_26 is not None:  #78 (line in Coconut source)
                        _coconut_match_set_name_func = _coconut_match_temp_26[0]  #78 (line in Coconut source)
                        if not _coconut_match_kwargs:  #78 (line in Coconut source)
                            _coconut_match_check_0 = True  #78 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_26 is None:  #78 (line in Coconut source)
                        _coconut_match_check_0 = None  #78 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_23, StatSummary, 'StatSummary', 1, ())  #78 (line in Coconut source)
            if _coconut_match_check_0:  #78 (line in Coconut source)
                func = _coconut_match_set_name_func  #78 (line in Coconut source)
                m = _coconut_match_set_name_m  #78 (line in Coconut source)
                df = _coconut_match_set_name_df  #78 (line in Coconut source)

                return _coconut_tail_call_of(_of_numbers)(  #79 (line in Coconut source)
                    m.aesY,  #80 (line in Coconut source)
                    df,  #81 (line in Coconut source)
                    lambda ys: _summary(  #82 (line in Coconut source)
                        m, [(name, _summarized(func, vs)) for name, vs in _groups(m, df, ys)]))  #83 (line in Coconut source)



        if not _coconut_match_check_0:  #48 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def applyStat', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #48 (line in Coconut source)




@_coconut_tco  #88 (line in Coconut source)
def _of_numbers(  #88 (line in Coconut source)
    ref: Maybe[ColumnRef],  #89 (line in Coconut source)
    df: DataFrame,  #90 (line in Coconut source)
    func: _coconut.typing.Callable[[_coconut.typing.Sequence[float]], DataFrame]  #91 (line in Coconut source)
    ) -> DataFrame:  #92 (line in Coconut source)
    """What a function makes of a column, or the data itself if it isn't there."""  #93 (line in Coconut source)
    return _coconut_tail_call_of(maybe)(df, func, numbers(ref, df))  #94 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_of_numbers)  #88 (line in Coconut source)


@_coconut_tco  #97 (line in Coconut source)
def numbers(ref: Maybe[ColumnRef], df: DataFrame) -> Maybe[_coconut.typing.Sequence[float]]:  #97 (line in Coconut source)
    """The numbers that a mapping refers to."""  #98 (line in Coconut source)
    return _coconut_tail_call_of(ref.__bind__(lambda r: lookupColumn(r.name, df)).__bind__)(columnAsNum)  #99 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(numbers)  #97 (line in Coconut source)


@_coconut_tco  #102 (line in Coconut source)
def refName(ref: Maybe[ColumnRef], default: str) -> str:  #102 (line in Coconut source)
    """The name of a column that a mapping refers to, or another one."""  #103 (line in Coconut source)
    return _coconut_tail_call_of(maybe)(default, ((lambda _coconut_obj: _coconut_obj.name) if TYPE_CHECKING else _coconut.operator.attrgetter("name")), ref)  #104 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(refName)  #102 (line in Coconut source)


@_coconut_tco  #107 (line in Coconut source)
def _curve(  #107 (line in Coconut source)
    m: Mapping,  #108 (line in Coconut source)
    x_name: str,  #109 (line in Coconut source)
    y_name: str,  #110 (line in Coconut source)
    found: (_coconut.typing.Tuple[_coconut.typing.Sequence[float], _coconut.typing.Sequence[float]])  #111 (line in Coconut source)
    ) -> DataFrame:  #112 (line in Coconut source)
    return _coconut_tail_call_of(fromColumns)([  #113 (line in Coconut source)
            (refName(m.aesX, x_name), ColNum(found[0])),  #115 (line in Coconut source)
            (refName(m.aesY, y_name), ColNum(found[1]))])  #116 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_curve)  #107 (line in Coconut source)


@_coconut_tco  #121 (line in Coconut source)
def _groups(m: Mapping, df: DataFrame, ys: _coconut.typing.Sequence[float]) -> T.List[(_coconut.typing.Tuple[str, T.List[float]])]:  #121 (line in Coconut source)
    """The ys by what's in the x column, in the order in which that comes up."""  #122 (line in Coconut source)
    return _coconut_tail_call_of(_grouped)(zip(textOr("all", m.aesX, df, len(ys)), ys))  #123 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_groups)  #121 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #126 (line in Coconut source)

def _grouped(pairs: _coconut.typing.Iterable[(_coconut.typing.Tuple[str, _coconut_typevar_A_0])]) -> T.List[(_coconut.typing.Tuple[str, T.List[_coconut_typevar_A_0]])]:  #126 (line in Coconut source)
    return list(collectby(_coconut.operator.itemgetter((0)), pairs, _coconut.operator.itemgetter((1))).items())  #127 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_grouped)  #126 (line in Coconut source)


@_coconut_tco  #130 (line in Coconut source)
def _summary(m: Mapping, found: _coconut.typing.Sequence[(_coconut.typing.Tuple[str, float])]) -> DataFrame:  #130 (line in Coconut source)
    return _coconut_tail_call_of(fromColumns)([  #131 (line in Coconut source)
            (refName(m.aesX, "x"), ColCat([name for name, _ in found])),  #133 (line in Coconut source)
            (refName(m.aesY, "y"), ColNum([v for _, v in found]))])  #134 (line in Coconut source)


# Histograms


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_summary)  #130 (line in Coconut source)


def binData(spec: BinSpec, xs: _coconut.typing.Sequence[float]) -> (_coconut.typing.Tuple[_coconut.typing.Sequence[float], _coconut.typing.Sequence[float]]):  #142 (line in Coconut source)
    """
    binData :: BinSpec -> [Double] -> ([Double], [Double])
    -- the middle of each bin, and how much is in it
    """  #146 (line in Coconut source)
    _coconut_where_edges_0 = _edges(spec, min(xs), max(xs)) if xs else []  #155 (line in Coconut source)
    _coconut_where_counts_0 = Counter(map(_coconut_partial(_bin_of, _coconut_where_edges_0), xs))  #156 (line in Coconut source)


    return ((  #147 (line in Coconut source)
            [(low + high) / 2 for low, high in zip(_coconut_where_edges_0, _coconut_where_edges_0[1:])],  #149 (line in Coconut source)
            [float(_coconut_where_counts_0[i]) for i in range(max(1, len(_coconut_where_edges_0) - 1))])  #150 (line in Coconut source)
        if xs  #152 (line in Coconut source)
        else ([], []))  #153 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(binData)  #142 (line in Coconut source)


if TYPE_CHECKING:  #159 (line in Coconut source)
    @_coconut_tco  #159 (line in Coconut source)
    def _edges(spec: BinSpec, low: float, high: float) -> _coconut.typing.Sequence[float]:  #159 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #159 (line in Coconut source)
            if _coconut.isinstance(spec, _coconut.unhandled_data_type(BinByCount, 1)[0] or BinByCount) or _coconut.isinstance(spec, _coconut.unhandled_data_type(BinByWidth, 1)[0] or BinByWidth) or _coconut.isinstance(spec, _coconut.unhandled_data_type(BinByEdges, 1)[0] or BinByEdges):  #159 (line in Coconut source)
                pass  #159 (line in Coconut source)
            else:  #159 (line in Coconut source)
                _coconut.match_must_be_total(spec)  #159 (line in Coconut source)
        _coconut_case_fields_7 = _coconut_match_fields(None, BinByCount, 'BinByCount', 1)  # type: _coconut_matched_fields  #161 (line in Coconut source)
        _coconut_case_fields_8 = _coconut_match_fields(None, BinByWidth, 'BinByWidth', 1)  # type: _coconut_matched_fields  #162 (line in Coconut source)
        _coconut_case_fields_9 = _coconut_match_fields(None, BinByWidth, 'BinByWidth', 1)  # type: _coconut_matched_fields  #163 (line in Coconut source)
        _coconut_case_fields_10 = _coconut_match_fields(None, BinByWidth, 'BinByWidth', 1)  # type: _coconut_matched_fields  #164 (line in Coconut source)
        _coconut_case_fields_11 = _coconut_match_fields(None, BinByEdges, 'BinByEdges', 1)  # type: _coconut_matched_fields  #166 (line in Coconut source)
        if _coconut.isinstance(spec, BinByCount):  #161 (line in Coconut source)
            n = _coconut.data_fields_tuple(_coconut.fields_of(BinByCount)(spec))[0]  #161 (line in Coconut source)
            return _even_edges(n, low, high)  #161 (line in Coconut source)
        if _coconut.isinstance(spec, BinByWidth):  #162 (line in Coconut source)
            _coconut_case_w_0 = _coconut.data_fields_tuple(_coconut.fields_of(BinByWidth)(spec))[0]  #162 (line in Coconut source)
            if _coconut_case_w_0 <= 0:  #162 (line in Coconut source)
                return _even_edges(1, low, high)  #162 (line in Coconut source)
        if _coconut.isinstance(spec, BinByWidth):  #163 (line in Coconut source)
            _coconut_case_w_1 = _coconut.data_fields_tuple(_coconut.fields_of(BinByWidth)(spec))[0]  #163 (line in Coconut source)
            if low == high:  #163 (line in Coconut source)
                return [low - _coconut_case_w_1 / 2, high + _coconut_case_w_1 / 2]  #163 (line in Coconut source)
        if _coconut.isinstance(spec, BinByWidth):  #164 (line in Coconut source)
            _coconut_case_w_2 = _coconut.data_fields_tuple(_coconut.fields_of(BinByWidth)(spec))[0]  #164 (line in Coconut source)
            return [low + _coconut_case_w_2 * i for i in range(max(1, math.ceil((high - low) / _coconut_case_w_2)) + 1)]  #165 (line in Coconut source)
        if _coconut.isinstance(spec, BinByEdges):  #166 (line in Coconut source)
            edges = _coconut.data_fields_tuple(_coconut.fields_of(BinByEdges)(spec))[0]  #166 (line in Coconut source)
            return sorted(edges)  #166 (line in Coconut source)


        raise _coconut.NotImplementedError  #159 (line in Coconut source)
else:  #159 (line in Coconut source)
    @_coconut_tco  #159 (line in Coconut source)
    @_coconut_match_params('1 spec, low, high', {"spec": 'BinSpec', "low": 'float', "high": 'float', "return": '_coconut.typing.Sequence[float]'})  #159 (line in Coconut source)
    def _edges(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #159 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #159 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #159 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #159 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #159 (line in Coconut source)
        if not TYPE_CHECKING:  #159 (line in Coconut source)
            _coconut_match_temp_27 = _coconut_sentinel  #159 (line in Coconut source)
        if not _coconut_match_check_1:  #161 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #161 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("low" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("high" in _coconut_match_kwargs)):  #161 (line in Coconut source)
                _coconut_match_temp_28 = _coconut_match_args[0]  #161 (line in Coconut source)
                _coconut_match_temp_29 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("low")  #161 (line in Coconut source)
                _coconut_match_temp_30 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("high")  #161 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_28, BinByCount if TYPE_CHECKING or _coconut_type(BinByCount) is _coconut_type else _coconut_checkable(BinByCount)):  #161 (line in Coconut source)
                    _coconut_match_temp_31 = _coconut_match_fields(_coconut_match_temp_28, BinByCount, 'BinByCount', 1)  # type: _coconut_matched_fields  #161 (line in Coconut source)
                    _coconut_match_set_name_low = _coconut_match_temp_29  #161 (line in Coconut source)
                    _coconut_match_set_name_high = _coconut_match_temp_30  #161 (line in Coconut source)
                    if _coconut_match_temp_31 is not None:  #161 (line in Coconut source)
                        _coconut_match_set_name_n = _coconut_match_temp_31[0]  #161 (line in Coconut source)
                        if not _coconut_match_kwargs:  #161 (line in Coconut source)
                            _coconut_match_check_1 = True  #161 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_31 is None:  #161 (line in Coconut source)
                        _coconut_match_check_1 = None  #161 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_28, BinByCount, 'BinByCount', 1, ())  #161 (line in Coconut source)
            if _coconut_match_check_1:  #161 (line in Coconut source)
                n = _coconut_match_set_name_n  #161 (line in Coconut source)
                low = _coconut_match_set_name_low  #161 (line in Coconut source)
                high = _coconut_match_set_name_high  #161 (line in Coconut source)

                return _coconut_tail_call_of(_even_edges)(n, low, high)  #161 (line in Coconut source)

        if not _coconut_match_check_1:  #162 (line in Coconut source)
            if not TYPE_CHECKING:  #162 (line in Coconut source)
                _coconut_case_fact_0 = (_coconut.isinstance(_coconut_match_args[0], BinByWidth if TYPE_CHECKING or _coconut_type(BinByWidth) is _coconut_type else _coconut_checkable(BinByWidth))) if 1 <= _coconut_match_args_len <= 3 else False  #162 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #162 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #162 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("low" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("high" in _coconut_match_kwargs)):  #162 (line in Coconut source)
                    _coconut_match_temp_32 = _coconut_match_args[0]  #162 (line in Coconut source)
                    _coconut_match_temp_33 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("low")  #162 (line in Coconut source)
                    _coconut_match_temp_34 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("high")  #162 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_32, BinByWidth if TYPE_CHECKING or _coconut_type(BinByWidth) is _coconut_type else _coconut_checkable(BinByWidth))):  #162 (line in Coconut source)
                        _coconut_match_temp_27 = _coconut_match_fields(_coconut_match_temp_32, BinByWidth, 'BinByWidth', 1)  # type: _coconut_matched_fields  #162 (line in Coconut source)
                        _coconut_match_set_name_low = _coconut_match_temp_33  #162 (line in Coconut source)
                        _coconut_match_set_name_high = _coconut_match_temp_34  #162 (line in Coconut source)
                        if _coconut_match_temp_27 is not None:  #162 (line in Coconut source)
                            _coconut_match_set_name_w = _coconut_match_temp_27[0]  #162 (line in Coconut source)
                            if not _coconut_match_kwargs:  #162 (line in Coconut source)
                                _coconut_match_check_1 = True  #162 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_27 is None:  #162 (line in Coconut source)
                            _coconut_match_check_1 = None  #162 (line in Coconut source)
                            _coconut_match_left_out_1 = (_coconut_match_temp_32, BinByWidth, 'BinByWidth', 1, ())  #162 (line in Coconut source)
                if _coconut_match_check_1:  #162 (line in Coconut source)
                    w = _coconut_match_set_name_w  #162 (line in Coconut source)
                    low = _coconut_match_set_name_low  #162 (line in Coconut source)
                    high = _coconut_match_set_name_high  #162 (line in Coconut source)
                    if w <= 0:  #162 (line in Coconut source)

                        return _coconut_tail_call_of(_even_edges)(1, low, high)  #162 (line in Coconut source)
                    else:  #162 (line in Coconut source)
                        _coconut_match_check_1 = False  #162 (line in Coconut source)
                        if not TYPE_CHECKING:  #162 (line in Coconut source)
                            _coconut_case_fact_0 = (_coconut.isinstance(_coconut_match_args[0], BinByWidth if TYPE_CHECKING or _coconut_type(BinByWidth) is _coconut_type else _coconut_checkable(BinByWidth))) if 1 <= _coconut_match_args_len <= 3 else False  #162 (line in Coconut source)

        if not _coconut_match_check_1:  #163 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #163 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #163 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("low" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("high" in _coconut_match_kwargs)):  #163 (line in Coconut source)
                    _coconut_match_temp_35 = _coconut_match_args[0]  #163 (line in Coconut source)
                    _coconut_match_temp_36 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("low")  #163 (line in Coconut source)
                    _coconut_match_temp_37 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("high")  #163 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_35, BinByWidth if TYPE_CHECKING or _coconut_type(BinByWidth) is _coconut_type else _coconut_checkable(BinByWidth))):  #163 (line in Coconut source)
                        _coconut_match_temp_38 = _coconut_match_fields(_coconut_match_temp_35, BinByWidth, 'BinByWidth', 1) if TYPE_CHECKING or _coconut_match_temp_27 is not _coconut_match_temp_35 else _coconut_match_temp_35  # type: _coconut_matched_fields  #163 (line in Coconut source)
                        _coconut_match_set_name_low = _coconut_match_temp_36  #163 (line in Coconut source)
                        _coconut_match_set_name_high = _coconut_match_temp_37  #163 (line in Coconut source)
                        if _coconut_match_temp_38 is not None:  #163 (line in Coconut source)
                            _coconut_match_set_name_w = _coconut_match_temp_38[0]  #163 (line in Coconut source)
                            if not _coconut_match_kwargs:  #163 (line in Coconut source)
                                _coconut_match_check_1 = True  #163 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_38 is None:  #163 (line in Coconut source)
                            _coconut_match_check_1 = None  #163 (line in Coconut source)
                            _coconut_match_left_out_1 = (_coconut_match_temp_35, BinByWidth, 'BinByWidth', 1, ())  #163 (line in Coconut source)
                if _coconut_match_check_1:  #163 (line in Coconut source)
                    w = _coconut_match_set_name_w  #163 (line in Coconut source)
                    low = _coconut_match_set_name_low  #163 (line in Coconut source)
                    high = _coconut_match_set_name_high  #163 (line in Coconut source)
                    if low == high:  #163 (line in Coconut source)

                        return [low - w / 2, high + w / 2]  #163 (line in Coconut source)
                    else:  #163 (line in Coconut source)
                        _coconut_match_check_1 = False  #163 (line in Coconut source)
                        if not TYPE_CHECKING:  #163 (line in Coconut source)
                            _coconut_case_fact_0 = (_coconut.isinstance(_coconut_match_args[0], BinByWidth if TYPE_CHECKING or _coconut_type(BinByWidth) is _coconut_type else _coconut_checkable(BinByWidth))) if 1 <= _coconut_match_args_len <= 3 else False  #163 (line in Coconut source)

        if not _coconut_match_check_1:  #164 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #164 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #164 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("low" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("high" in _coconut_match_kwargs)):  #164 (line in Coconut source)
                    _coconut_match_temp_39 = _coconut_match_args[0]  #164 (line in Coconut source)
                    _coconut_match_temp_40 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("low")  #164 (line in Coconut source)
                    _coconut_match_temp_41 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("high")  #164 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_39, BinByWidth if TYPE_CHECKING or _coconut_type(BinByWidth) is _coconut_type else _coconut_checkable(BinByWidth))):  #164 (line in Coconut source)
                        _coconut_match_temp_42 = _coconut_match_fields(_coconut_match_temp_39, BinByWidth, 'BinByWidth', 1) if TYPE_CHECKING or _coconut_match_temp_27 is not _coconut_match_temp_39 else _coconut_match_temp_39  # type: _coconut_matched_fields  #164 (line in Coconut source)
                        _coconut_match_set_name_low = _coconut_match_temp_40  #164 (line in Coconut source)
                        _coconut_match_set_name_high = _coconut_match_temp_41  #164 (line in Coconut source)
                        if _coconut_match_temp_42 is not None:  #164 (line in Coconut source)
                            _coconut_match_set_name_w = _coconut_match_temp_42[0]  #164 (line in Coconut source)
                            if not _coconut_match_kwargs:  #164 (line in Coconut source)
                                _coconut_match_check_1 = True  #164 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_42 is None:  #164 (line in Coconut source)
                            _coconut_match_check_1 = None  #164 (line in Coconut source)
                            _coconut_match_left_out_1 = (_coconut_match_temp_39, BinByWidth, 'BinByWidth', 1, ())  #164 (line in Coconut source)
                if _coconut_match_check_1:  #164 (line in Coconut source)
                    w = _coconut_match_set_name_w  #164 (line in Coconut source)
                    low = _coconut_match_set_name_low  #164 (line in Coconut source)
                    high = _coconut_match_set_name_high  #164 (line in Coconut source)

                    return [low + w * i for i in range(max(1, math.ceil((high - low) / w)) + 1)]  #165 (line in Coconut source)

        if not _coconut_match_check_1:  #166 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #166 (line in Coconut source)
            if _coconut_match_args_len == 3:  #166 (line in Coconut source)
                _coconut_match_temp_43 = _coconut_match_args[0]  #166 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_43, BinByEdges if TYPE_CHECKING or _coconut_type(BinByEdges) is _coconut_type else _coconut_checkable(BinByEdges)):  #166 (line in Coconut source)
                    _coconut_match_temp_44 = _coconut_match_fields(_coconut_match_temp_43, BinByEdges, 'BinByEdges', 1)  # type: _coconut_matched_fields  #166 (line in Coconut source)
                    if _coconut_match_temp_44 is not None:  #166 (line in Coconut source)
                        _coconut_match_set_name_edges = _coconut_match_temp_44[0]  #166 (line in Coconut source)
                        if not _coconut_match_kwargs:  #166 (line in Coconut source)
                            _coconut_match_check_1 = True  #166 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_44 is None:  #166 (line in Coconut source)
                        _coconut_match_check_1 = None  #166 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_43, BinByEdges, 'BinByEdges', 1, ())  #166 (line in Coconut source)
            if _coconut_match_check_1:  #166 (line in Coconut source)
                edges = _coconut_match_set_name_edges  #166 (line in Coconut source)

                return sorted(edges)  #166 (line in Coconut source)



        if not _coconut_match_check_1:  #159 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _edges', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_1 is None and _coconut_match_left_out_1)  #159 (line in Coconut source)




def _even_edges(n: int, low: float, high: float) -> _coconut.typing.Sequence[float]:  #169 (line in Coconut source)
    return ([low, high]  #170 (line in Coconut source)
        if n < 1  #171 (line in Coconut source)
        else [low - 0.5, high + 0.5]  #172 (line in Coconut source)
        if low == high  #173 (line in Coconut source)
        else [low + (high - low) / n * i for i in range(n + 1)])  #174 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_even_edges)  #169 (line in Coconut source)


def _bin_of(edges: _coconut.typing.Sequence[float], x: float) -> int:  #178 (line in Coconut source)
    """The bin that a number is in, where the last one includes its end."""  #179 (line in Coconut source)
    _coconut_where_close_0 = 1e-9  #185 (line in Coconut source)


    # Densities


    return (  #180 (line in Coconut source)
        -1  #181 (line in Coconut source)
        if len(edges) < 2 or x + _coconut_where_close_0 < edges[0] or x > edges[-1] +  #182 (line in Coconut source)
        _coconut_where_close_0 else min(len(edges) - 2, bisect_right(edges, x + _coconut_where_close_0, 1) - 1))  #183 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_bin_of)  #178 (line in Coconut source)


def kdeData(n: int, xs: _coconut.typing.Sequence[float]) -> (_coconut.typing.Tuple[_coconut.typing.Sequence[float], _coconut.typing.Sequence[float]]):  #191 (line in Coconut source)
    """
    kdeData :: Int -> [Double] -> ([Double], [Double])
    -- a density at so many places, by a sum of normal distributions
    """  #195 (line in Coconut source)
    _coconut_where_mean_0 = sum(xs) / max(1, len(xs))  #197 (line in Coconut source)
    _coconut_where_variance_0 = sum(((x - _coconut_where_mean_0)**2 for x in xs)) / max(1, len(xs) - 1)  #198 (line in Coconut source)
    _coconut_where_h_0 = 1.06 * math.sqrt(max(_coconut_where_variance_0, 1e-12)) * max(1, len(xs))**-0.2  #199 (line in Coconut source)
    _coconut_where_grid_0 = _spaced(n, min(xs) - 3 * _coconut_where_h_0, max(xs) + 3 * _coconut_where_h_0) if xs else []  #200 (line in Coconut source)


    return (_coconut_where_grid_0, [_density(xs, _coconut_where_h_0, at) for at in _coconut_where_grid_0])  #196 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(kdeData)  #191 (line in Coconut source)


def _density(xs: _coconut.typing.Sequence[float], h: float, at: float) -> float:  #203 (line in Coconut source)
    return sum(  #204 (line in Coconut source)
        (math.exp(-((at - x)**2) / (2 * h * h)) / (h * math.sqrt(2 * math.pi))  #205 (line in Coconut source)
        for x in xs)  #206 (line in Coconut source)
        ) / len(xs)  #207 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_density)  #203 (line in Coconut source)


def _spaced(n: int, low: float, high: float) -> _coconut.typing.Sequence[float]:  #210 (line in Coconut source)
    return [low,] if n < 2 else [low + (high - low) / (n - 1) * i for i in range(n)]  #211 (line in Coconut source)


# Trends


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_spaced)  #210 (line in Coconut source)


def _smoothed(way: SmoothMethod, xs: _coconut.typing.Sequence[float], ys: _coconut.typing.Sequence[float]) -> (_coconut.typing.Tuple[_coconut.typing.Sequence[float], _coconut.typing.Sequence[float]]):  #217 (line in Coconut source)
    _coconut_where_pairs_0 = sorted(zip(xs, ys), key=_coconut.operator.itemgetter((0)))  #219 (line in Coconut source)
    _coconut_where_in_order_0 = [x for x, _ in _coconut_where_pairs_0]  #220 (line in Coconut source)


    return (_coconut_where_in_order_0, _smooth(way, _coconut_where_in_order_0, [y for _, y in _coconut_where_pairs_0]))  #218 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_smoothed)  #217 (line in Coconut source)


if TYPE_CHECKING:  #223 (line in Coconut source)
    @_coconut_tco  #223 (line in Coconut source)
    def _smooth(way: SmoothMethod, xs: _coconut.typing.Sequence[float], ys: _coconut.typing.Sequence[float]) -> _coconut.typing.Sequence[float]:  #223 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_2() -> None:  #223 (line in Coconut source)
            if _coconut.isinstance(way, _coconut.unhandled_data_type(SmoothLm, 0)[0] or SmoothLm) or _coconut.isinstance(way, _coconut.unhandled_data_type(SmoothLoess, 1)[0] or SmoothLoess) or _coconut.isinstance(way, _coconut.unhandled_data_type(SmoothMovingAvg, 1)[0] or SmoothMovingAvg):  #223 (line in Coconut source)
                pass  #223 (line in Coconut source)
            else:  #223 (line in Coconut source)
                _coconut.match_must_be_total(way)  #223 (line in Coconut source)
        _coconut_case_fields_12 = _coconut_match_fields(None, SmoothLm, 'SmoothLm', 0)  # type: _coconut_matched_fields  #225 (line in Coconut source)
        _coconut_case_fields_13 = _coconut_match_fields(None, SmoothLoess, 'SmoothLoess', 1)  # type: _coconut_matched_fields  #226 (line in Coconut source)
        _coconut_case_fields_14 = _coconut_match_fields(None, SmoothMovingAvg, 'SmoothMovingAvg', 1)  # type: _coconut_matched_fields  #227 (line in Coconut source)
        _coconut_case_instance_4 = _coconut.instance_of(SmoothLm, _coconut.typing.cast(SmoothLm, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #225 (line in Coconut source)
        if _coconut.is_instance(way, _coconut_case_instance_4):  #225 (line in Coconut source)
            return smoothLm(xs, ys)  #225 (line in Coconut source)
        if _coconut.isinstance(way, SmoothLoess):  #226 (line in Coconut source)
            part = _coconut.data_fields_tuple(_coconut.fields_of(SmoothLoess)(way))[0]  #226 (line in Coconut source)
            return smoothLoess(part, xs, ys)  #226 (line in Coconut source)
        if _coconut.isinstance(way, SmoothMovingAvg):  #227 (line in Coconut source)
            window = _coconut.data_fields_tuple(_coconut.fields_of(SmoothMovingAvg)(way))[0]  #227 (line in Coconut source)
            return smoothMovingAvg(window, ys)  #227 (line in Coconut source)


        raise _coconut.NotImplementedError  #223 (line in Coconut source)
else:  #223 (line in Coconut source)
    @_coconut_tco  #223 (line in Coconut source)
    @_coconut_match_params('1 way, xs, ys', {"way": 'SmoothMethod', "xs": '_coconut.typing.Sequence[float]', "ys": '_coconut.typing.Sequence[float]', "return": '_coconut.typing.Sequence[float]'})  #223 (line in Coconut source)
    def _smooth(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #223 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #223 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #223 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #223 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #223 (line in Coconut source)
        if not _coconut_match_check_2:  #225 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #225 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("xs" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("ys" in _coconut_match_kwargs)):  #225 (line in Coconut source)
                _coconut_match_temp_45 = _coconut_match_args[0]  #225 (line in Coconut source)
                _coconut_match_temp_46 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("xs")  #225 (line in Coconut source)
                _coconut_match_temp_47 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("ys")  #225 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_45, SmoothLm if TYPE_CHECKING or _coconut_type(SmoothLm) is _coconut_type else _coconut_checkable(SmoothLm)):  #225 (line in Coconut source)
                    _coconut_match_temp_48 = _coconut_match_fields(_coconut_match_temp_45, SmoothLm, 'SmoothLm', 0)  # type: _coconut_matched_fields  #225 (line in Coconut source)
                    _coconut_match_set_name_xs = _coconut_match_temp_46  #225 (line in Coconut source)
                    _coconut_match_set_name_ys = _coconut_match_temp_47  #225 (line in Coconut source)
                    if _coconut_match_temp_48 is not None:  #225 (line in Coconut source)
                        if not _coconut_match_kwargs:  #225 (line in Coconut source)
                            _coconut_match_check_2 = True  #225 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_48 is None:  #225 (line in Coconut source)
                        _coconut_match_check_2 = None  #225 (line in Coconut source)
                        _coconut_match_left_out_2 = (_coconut_match_temp_45, SmoothLm, 'SmoothLm', 0, ())  #225 (line in Coconut source)
            if _coconut_match_check_2:  #225 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #225 (line in Coconut source)
                ys = _coconut_match_set_name_ys  #225 (line in Coconut source)

                return _coconut_tail_call_of(smoothLm)(xs, ys)  #225 (line in Coconut source)

        if not _coconut_match_check_2:  #226 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #226 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("xs" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("ys" in _coconut_match_kwargs)):  #226 (line in Coconut source)
                _coconut_match_temp_49 = _coconut_match_args[0]  #226 (line in Coconut source)
                _coconut_match_temp_50 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("xs")  #226 (line in Coconut source)
                _coconut_match_temp_51 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("ys")  #226 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_49, SmoothLoess if TYPE_CHECKING or _coconut_type(SmoothLoess) is _coconut_type else _coconut_checkable(SmoothLoess)):  #226 (line in Coconut source)
                    _coconut_match_temp_52 = _coconut_match_fields(_coconut_match_temp_49, SmoothLoess, 'SmoothLoess', 1)  # type: _coconut_matched_fields  #226 (line in Coconut source)
                    _coconut_match_set_name_xs = _coconut_match_temp_50  #226 (line in Coconut source)
                    _coconut_match_set_name_ys = _coconut_match_temp_51  #226 (line in Coconut source)
                    if _coconut_match_temp_52 is not None:  #226 (line in Coconut source)
                        _coconut_match_set_name_part = _coconut_match_temp_52[0]  #226 (line in Coconut source)
                        if not _coconut_match_kwargs:  #226 (line in Coconut source)
                            _coconut_match_check_2 = True  #226 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_52 is None:  #226 (line in Coconut source)
                        _coconut_match_check_2 = None  #226 (line in Coconut source)
                        _coconut_match_left_out_2 = (_coconut_match_temp_49, SmoothLoess, 'SmoothLoess', 1, ())  #226 (line in Coconut source)
            if _coconut_match_check_2:  #226 (line in Coconut source)
                part = _coconut_match_set_name_part  #226 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #226 (line in Coconut source)
                ys = _coconut_match_set_name_ys  #226 (line in Coconut source)

                return _coconut_tail_call_of(smoothLoess)(part, xs, ys)  #226 (line in Coconut source)

        if not _coconut_match_check_2:  #227 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #227 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("ys" in _coconut_match_kwargs)):  #227 (line in Coconut source)
                _coconut_match_temp_53 = _coconut_match_args[0]  #227 (line in Coconut source)
                _coconut_match_temp_54 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("ys")  #227 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_53, SmoothMovingAvg if TYPE_CHECKING or _coconut_type(SmoothMovingAvg) is _coconut_type else _coconut_checkable(SmoothMovingAvg)):  #227 (line in Coconut source)
                    _coconut_match_temp_55 = _coconut_match_fields(_coconut_match_temp_53, SmoothMovingAvg, 'SmoothMovingAvg', 1)  # type: _coconut_matched_fields  #227 (line in Coconut source)
                    _coconut_match_set_name_ys = _coconut_match_temp_54  #227 (line in Coconut source)
                    if _coconut_match_temp_55 is not None:  #227 (line in Coconut source)
                        _coconut_match_set_name_window = _coconut_match_temp_55[0]  #227 (line in Coconut source)
                        if not _coconut_match_kwargs:  #227 (line in Coconut source)
                            _coconut_match_check_2 = True  #227 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_55 is None:  #227 (line in Coconut source)
                        _coconut_match_check_2 = None  #227 (line in Coconut source)
                        _coconut_match_left_out_2 = (_coconut_match_temp_53, SmoothMovingAvg, 'SmoothMovingAvg', 1, ())  #227 (line in Coconut source)
            if _coconut_match_check_2:  #227 (line in Coconut source)
                window = _coconut_match_set_name_window  #227 (line in Coconut source)
                ys = _coconut_match_set_name_ys  #227 (line in Coconut source)

                return _coconut_tail_call_of(smoothMovingAvg)(window, ys)  #227 (line in Coconut source)



        if not _coconut_match_check_2:  #223 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _smooth', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_2 is None and _coconut_match_left_out_2)  #223 (line in Coconut source)




def smoothLm(xs: _coconut.typing.Sequence[float], ys: _coconut.typing.Sequence[float]) -> _coconut.typing.Sequence[float]:  #230 (line in Coconut source)
    """
    smoothLm :: [Double] -> [Double] -> [Double]
    -- the line that fits best
    """  #234 (line in Coconut source)
    _coconut_where_mean_x_0, _coconut_where_mean_y_0 = (sum(vs) / max(1, len(xs)) for vs in (xs, ys))  #240 (line in Coconut source)
    _coconut_where_across_0 = sum(((x - _coconut_where_mean_x_0) * (y - _coconut_where_mean_y_0) for x, y in zip(xs, ys)))  #241 (line in Coconut source)
    _coconut_where_spread_0 = sum(((x - _coconut_where_mean_x_0)**2 for x in xs))  #242 (line in Coconut source)
    _coconut_where_slope_0 = _coconut_where_across_0 / _coconut_where_spread_0 if _coconut_where_spread_0 else 0  #243 (line in Coconut source)


    return (  #235 (line in Coconut source)
        ys  #236 (line in Coconut source)
        if len(xs) < 2  #237 (line in Coconut source)
        else [_coconut_where_mean_y_0 - _coconut_where_slope_0 * _coconut_where_mean_x_0 + _coconut_where_slope_0 * x for x in xs])  #238 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(smoothLm)  #230 (line in Coconut source)


def smoothMovingAvg(window: int, ys: _coconut.typing.Sequence[float]) -> _coconut.typing.Sequence[float]:  #246 (line in Coconut source)
    """
    smoothMovingAvg :: Int -> [Double] -> [Double]
    -- the mean of each and those before it, so many together
    """  #250 (line in Coconut source)
    return (  #251 (line in Coconut source)
        ys  #252 (line in Coconut source)
        if window <= 1  #253 (line in Coconut source)
        else [  #254 (line in Coconut source)
            sum(near) / len(near)  #255 (line in Coconut source)
            for i in range(len(ys))  #256 (line in Coconut source)
            for near in [ys[max(0, i - window + 1):i + 1],]])  #257 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(smoothMovingAvg)  #246 (line in Coconut source)


def smoothLoess(part: float, xs: _coconut.typing.Sequence[float], ys: _coconut.typing.Sequence[float]) -> _coconut.typing.Sequence[float]:  #262 (line in Coconut source)
    """
    smoothLoess :: Double -> [Double] -> [Double] -> [Double]
    -- at each place, a line that fits that part of the data that's nearest
    """  #266 (line in Coconut source)
    return ys if len(xs) < 2 else [_loess(xs, ys, max(2, round(part * len(xs))), x) for x in xs]  #267 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(smoothLoess)  #262 (line in Coconut source)


def _loess(xs: _coconut.typing.Sequence[float], ys: _coconut.typing.Sequence[float], k: int, at: float) -> float:  #270 (line in Coconut source)
    _coconut_where_near_0 = sorted(  #272 (line in Coconut source)
        ((abs(x - at), x, y) for x, y in zip(xs, ys)), key=_coconut.operator.itemgetter((0))  #273 (line in Coconut source)
        )[:k]  #274 (line in Coconut source)
    _coconut_where_furthest_0 = max((d for d, _, _ in _coconut_where_near_0)) + 1e-12  #275 (line in Coconut source)
    _coconut_where_weighted_0 = [(_tricube(d / _coconut_where_furthest_0), x, y) for d, x, y in _coconut_where_near_0]  #276 (line in Coconut source)
    _coconut_where_sw_0 = sum((w for w, _, _ in _coconut_where_weighted_0))  #277 (line in Coconut source)
    _coconut_where_swx_0 = sum((w * x for w, x, _ in _coconut_where_weighted_0))  #278 (line in Coconut source)
    _coconut_where_swy_0 = sum((w * y for w, _, y in _coconut_where_weighted_0))  #279 (line in Coconut source)
    _coconut_where_swxx_0 = sum((w * x * x for w, x, _ in _coconut_where_weighted_0))  #280 (line in Coconut source)
    _coconut_where_swxy_0 = sum((w * x * y for w, x, y in _coconut_where_weighted_0))  #281 (line in Coconut source)
    _coconut_where_spread_1 = _coconut_where_sw_0 * _coconut_where_swxx_0 - _coconut_where_swx_0 * _coconut_where_swx_0  #282 (line in Coconut source)
    _coconut_where_slope_1 = (_coconut_where_sw_0 * _coconut_where_swxy_0 - _coconut_where_swx_0 * _coconut_where_swy_0) / _coconut_where_spread_1 if _coconut_where_spread_1 else 0  #283 (line in Coconut source)
    _coconut_where_intercept_0 = (_coconut_where_swy_0 - _coconut_where_slope_1 * _coconut_where_swx_0) / _coconut_where_sw_0 if _coconut_where_sw_0 else 0  #284 (line in Coconut source)


    return _coconut_where_intercept_0 + _coconut_where_slope_1 * at  #271 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_loess)  #270 (line in Coconut source)


def _tricube(u: float) -> float:  #287 (line in Coconut source)
    return 0 if abs(u) >= 1 else (1 - abs(u)**3)**3  #287 (line in Coconut source)


# Box plots


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_tricube)  #287 (line in Coconut source)


class BoxStats(_coconut.NamedTuple("BoxStats", [("yMin", 'float'), ("q1", 'float'), ("med", 'float'), ("q3", 'float'), ("yMax", 'float')])):  #293 (line in Coconut source)
    """
    data BoxStats = BoxStats { yMin, q1, med, q3, yMax :: Double }
    """  #296 (line in Coconut source)

    __slots__ = ()  #293 (line in Coconut source)
    _coconut_is_data = True  #293 (line in Coconut source)
    __match_args__ = ('yMin', 'q1', 'med', 'q3', 'yMax')  #293 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #293 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #293 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #293 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #293 (line in Coconut source)
    def __eq__(self, other):  #293 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #293 (line in Coconut source)
    def __hash__(self):  #293 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #293 (line in Coconut source)
    if not TYPE_CHECKING:  #293 (line in Coconut source)
        yMin: float  #293 (line in Coconut source)
        q1: float  #293 (line in Coconut source)
        med: float  #293 (line in Coconut source)
        q3: float  #293 (line in Coconut source)
        yMax: float  #293 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #293 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #293 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #293 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #293 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #293 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (yMin, q1, med, q3, yMax,) = _coconut.data_field_getters(5)  #293 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #293 (line in Coconut source)
    __record_syntax__ = True  #298 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('yMin', 'q1', 'med', 'q3', 'yMax'))  #298 (line in Coconut source)

def boxplotSummary(xs: _coconut.typing.Sequence[float]) -> BoxStats:  #301 (line in Coconut source)
    """
    boxplotSummary :: [Double] -> BoxStats
    -- the quartiles are the medians of both halves (with the middle in both)
    """  #305 (line in Coconut source)
    _coconut_where_in_order_1 = sorted(xs)  #317 (line in Coconut source)
    _coconut_where_half_0 = (len(xs) + 1) // 2  #318 (line in Coconut source)


    return (  #306 (line in Coconut source)
        BoxStats(  #307 (line in Coconut source)
            _coconut_where_in_order_1[0],  #308 (line in Coconut source)
            _median(_coconut_where_in_order_1[:_coconut_where_half_0]),  #309 (line in Coconut source)
            _median(_coconut_where_in_order_1),  #310 (line in Coconut source)
            _median(_coconut_where_in_order_1[len(xs) - _coconut_where_half_0:]), _coconut_where_in_order_1[-1])  #311 (line in Coconut source)
        if xs  #314 (line in Coconut source)
        else BoxStats(0, 0, 0, 0, 0))  #315 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(boxplotSummary)  #301 (line in Coconut source)


def _median(in_order: _coconut.typing.Sequence[float]) -> float:  #321 (line in Coconut source)
    _coconut_where_n_0 = len(in_order)  #326 (line in Coconut source)


    return (in_order[_coconut_where_n_0 // 2]  #322 (line in Coconut source)
        if _coconut_where_n_0 % 2  #323 (line in Coconut source)
        else (in_order[_coconut_where_n_0 // 2 - 1] + in_order[_coconut_where_n_0 // 2]) / 2)  #324 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_median)  #321 (line in Coconut source)


@_coconut_tco  #329 (line in Coconut source)
def _boxes(m: Mapping, groups: _coconut.typing.Sequence[(_coconut.typing.Tuple[str, T.List[float]])]) -> DataFrame:  #329 (line in Coconut source)
    _coconut_where_boxes_0 = [boxplotSummary(ys) for _, ys in groups]  #345 (line in Coconut source)


    # Counts and summaries


    return _coconut_tail_call_of(fromColumns)([  #330 (line in Coconut source)
            (refName(m.aesX, "group"), ColCat([name for name, _ in groups])), *(  #332 (line in Coconut source)
                (f"__{column}", ColNum([getattr(box, field) for box in _coconut_where_boxes_0]))  #334 (line in Coconut source)
                for column, field in [  #335 (line in Coconut source)
                    ("ymin", "yMin"),  #336 (line in Coconut source)
                    ("q1", "q1"),  #337 (line in Coconut source)
                    ("median", "med"),  #338 (line in Coconut source)
                    ("q3", "q3"),  #339 (line in Coconut source)
                    ("ymax", "yMax")])])  #340 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_boxes)  #329 (line in Coconut source)


def countByCategory(xs: _coconut.typing.Sequence[str]) -> T.List[(_coconut.typing.Tuple[str, int])]:  #351 (line in Coconut source)
    """
    countByCategory :: [Text] -> [(Text, Int)]
    """  #354 (line in Coconut source)
    return list(Counter(xs).items())  #355 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(countByCategory)  #351 (line in Coconut source)


def summarizeByCategory(  #358 (line in Coconut source)
    func: SummaryFun,  #359 (line in Coconut source)
    pairs: _coconut.typing.Sequence[(_coconut.typing.Tuple[str, float])]  #360 (line in Coconut source)
    ) -> T.List[(_coconut.typing.Tuple[str, float])]:  #361 (line in Coconut source)
    """
    summarizeByCategory :: SummaryFun -> [(Text, Double)] -> [(Text, Double)]
    """  #364 (line in Coconut source)
    return [(name, _summarized(func, vs)) for name, vs in _grouped(pairs)]  #365 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(summarizeByCategory)  #358 (line in Coconut source)


if TYPE_CHECKING:  #368 (line in Coconut source)
    @_coconut_tco  #368 (line in Coconut source)
    def _summarized(func: SummaryFun, xs: _coconut.typing.Sequence[float]) -> float:  #368 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_3() -> None:  #368 (line in Coconut source)
            if _coconut.isinstance(func, _coconut.unhandled_data_type(SumMean, 0)[0] or SumMean) or _coconut.isinstance(func, _coconut.unhandled_data_type(SumSum, 0)[0] or SumSum) or _coconut.isinstance(func, _coconut.unhandled_data_type(SumMedian, 0)[0] or SumMedian) or _coconut.isinstance(func, _coconut.unhandled_data_type(SumQuantile, 1)[0] or SumQuantile):  #368 (line in Coconut source)
                pass  #368 (line in Coconut source)
            else:  #368 (line in Coconut source)
                _coconut.match_must_be_total(func)  #368 (line in Coconut source)
        _coconut_case_fields_15 = _coconut_match_fields(None, SumMean, 'SumMean', 0)  # type: _coconut_matched_fields  #370 (line in Coconut source)
        _coconut_case_fields_16 = _coconut_match_fields(None, SumSum, 'SumSum', 0)  # type: _coconut_matched_fields  #371 (line in Coconut source)
        _coconut_case_fields_17 = _coconut_match_fields(None, SumMedian, 'SumMedian', 0)  # type: _coconut_matched_fields  #372 (line in Coconut source)
        _coconut_case_fields_18 = _coconut_match_fields(None, SumQuantile, 'SumQuantile', 1)  # type: _coconut_matched_fields  #373 (line in Coconut source)
        _coconut_case_instance_5 = _coconut.instance_of(SumMean, _coconut.typing.cast(SumMean, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #370 (line in Coconut source)
        if _coconut.is_instance(func, _coconut_case_instance_5):  #370 (line in Coconut source)
            return sum(xs) / len(xs)  #370 (line in Coconut source)
        _coconut_case_instance_6 = _coconut.instance_of(SumSum, _coconut.typing.cast(SumSum, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #371 (line in Coconut source)
        if _coconut.is_instance(func, _coconut_case_instance_6):  #371 (line in Coconut source)
            return sum(xs)  #371 (line in Coconut source)
        _coconut_case_instance_7 = _coconut.instance_of(SumMedian, _coconut.typing.cast(SumMedian, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #372 (line in Coconut source)
        if _coconut.is_instance(func, _coconut_case_instance_7):  #372 (line in Coconut source)
            return _median(sorted(xs))  #372 (line in Coconut source)
        if _coconut.isinstance(func, SumQuantile):  #373 (line in Coconut source)
            p = _coconut.data_fields_tuple(_coconut.fields_of(SumQuantile)(func))[0]  #373 (line in Coconut source)
            return sorted(xs)[max(0, min(len(xs) - 1, round(p * (len(xs) - 1))))]  #374 (line in Coconut source)


        raise _coconut.NotImplementedError  #368 (line in Coconut source)
else:  #368 (line in Coconut source)
    @_coconut_tco  #368 (line in Coconut source)
    @_coconut_match_params('1 func, xs', {"func": 'SummaryFun', "xs": '_coconut.typing.Sequence[float]', "return": 'float'})  #368 (line in Coconut source)
    def _summarized(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #368 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #368 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #368 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #368 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #368 (line in Coconut source)
        if not _coconut_match_check_3:  #370 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #370 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("xs" in _coconut_match_kwargs)):  #370 (line in Coconut source)
                _coconut_match_temp_56 = _coconut_match_args[0]  #370 (line in Coconut source)
                _coconut_match_temp_57 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("xs")  #370 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_56, SumMean if TYPE_CHECKING or _coconut_type(SumMean) is _coconut_type else _coconut_checkable(SumMean)):  #370 (line in Coconut source)
                    _coconut_match_temp_58 = _coconut_match_fields(_coconut_match_temp_56, SumMean, 'SumMean', 0)  # type: _coconut_matched_fields  #370 (line in Coconut source)
                    _coconut_match_set_name_xs = _coconut_match_temp_57  #370 (line in Coconut source)
                    if _coconut_match_temp_58 is not None:  #370 (line in Coconut source)
                        if not _coconut_match_kwargs:  #370 (line in Coconut source)
                            _coconut_match_check_3 = True  #370 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_58 is None:  #370 (line in Coconut source)
                        _coconut_match_check_3 = None  #370 (line in Coconut source)
                        _coconut_match_left_out_3 = (_coconut_match_temp_56, SumMean, 'SumMean', 0, ())  #370 (line in Coconut source)
            if _coconut_match_check_3:  #370 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #370 (line in Coconut source)

                return sum(xs) / len(xs)  #370 (line in Coconut source)

        if not _coconut_match_check_3:  #371 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #371 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("xs" in _coconut_match_kwargs)):  #371 (line in Coconut source)
                _coconut_match_temp_59 = _coconut_match_args[0]  #371 (line in Coconut source)
                _coconut_match_temp_60 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("xs")  #371 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_59, SumSum if TYPE_CHECKING or _coconut_type(SumSum) is _coconut_type else _coconut_checkable(SumSum)):  #371 (line in Coconut source)
                    _coconut_match_temp_61 = _coconut_match_fields(_coconut_match_temp_59, SumSum, 'SumSum', 0)  # type: _coconut_matched_fields  #371 (line in Coconut source)
                    _coconut_match_set_name_xs = _coconut_match_temp_60  #371 (line in Coconut source)
                    if _coconut_match_temp_61 is not None:  #371 (line in Coconut source)
                        if not _coconut_match_kwargs:  #371 (line in Coconut source)
                            _coconut_match_check_3 = True  #371 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_61 is None:  #371 (line in Coconut source)
                        _coconut_match_check_3 = None  #371 (line in Coconut source)
                        _coconut_match_left_out_3 = (_coconut_match_temp_59, SumSum, 'SumSum', 0, ())  #371 (line in Coconut source)
            if _coconut_match_check_3:  #371 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #371 (line in Coconut source)

                return sum(xs)  #371 (line in Coconut source)

        if not _coconut_match_check_3:  #372 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #372 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("xs" in _coconut_match_kwargs)):  #372 (line in Coconut source)
                _coconut_match_temp_62 = _coconut_match_args[0]  #372 (line in Coconut source)
                _coconut_match_temp_63 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("xs")  #372 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_62, SumMedian if TYPE_CHECKING or _coconut_type(SumMedian) is _coconut_type else _coconut_checkable(SumMedian)):  #372 (line in Coconut source)
                    _coconut_match_temp_64 = _coconut_match_fields(_coconut_match_temp_62, SumMedian, 'SumMedian', 0)  # type: _coconut_matched_fields  #372 (line in Coconut source)
                    _coconut_match_set_name_xs = _coconut_match_temp_63  #372 (line in Coconut source)
                    if _coconut_match_temp_64 is not None:  #372 (line in Coconut source)
                        if not _coconut_match_kwargs:  #372 (line in Coconut source)
                            _coconut_match_check_3 = True  #372 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_64 is None:  #372 (line in Coconut source)
                        _coconut_match_check_3 = None  #372 (line in Coconut source)
                        _coconut_match_left_out_3 = (_coconut_match_temp_62, SumMedian, 'SumMedian', 0, ())  #372 (line in Coconut source)
            if _coconut_match_check_3:  #372 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #372 (line in Coconut source)

                return _coconut_tail_call_of(_median)(sorted(xs))  #372 (line in Coconut source)

        if not _coconut_match_check_3:  #373 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #373 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("xs" in _coconut_match_kwargs)):  #373 (line in Coconut source)
                _coconut_match_temp_65 = _coconut_match_args[0]  #373 (line in Coconut source)
                _coconut_match_temp_66 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("xs")  #373 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_65, SumQuantile if TYPE_CHECKING or _coconut_type(SumQuantile) is _coconut_type else _coconut_checkable(SumQuantile)):  #373 (line in Coconut source)
                    _coconut_match_temp_67 = _coconut_match_fields(_coconut_match_temp_65, SumQuantile, 'SumQuantile', 1)  # type: _coconut_matched_fields  #373 (line in Coconut source)
                    _coconut_match_set_name_xs = _coconut_match_temp_66  #373 (line in Coconut source)
                    if _coconut_match_temp_67 is not None:  #373 (line in Coconut source)
                        _coconut_match_set_name_p = _coconut_match_temp_67[0]  #373 (line in Coconut source)
                        if not _coconut_match_kwargs:  #373 (line in Coconut source)
                            _coconut_match_check_3 = True  #373 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_67 is None:  #373 (line in Coconut source)
                        _coconut_match_check_3 = None  #373 (line in Coconut source)
                        _coconut_match_left_out_3 = (_coconut_match_temp_65, SumQuantile, 'SumQuantile', 1, ())  #373 (line in Coconut source)
            if _coconut_match_check_3:  #373 (line in Coconut source)
                p = _coconut_match_set_name_p  #373 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #373 (line in Coconut source)

                return sorted(xs)[max(0, min(len(xs) - 1, round(p * (len(xs) - 1))))]  #374 (line in Coconut source)



        if not _coconut_match_check_3:  #368 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _summarized', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_3 is None and _coconut_match_left_out_3)  #368 (line in Coconut source)




__all__ = [  #377 (line in Coconut source)
    "applyStat",  #378 (line in Coconut source)
    "binData",  #379 (line in Coconut source)
    "boxplotSummary",  #380 (line in Coconut source)
    "BoxStats",  #381 (line in Coconut source)
    "countByCategory",  #382 (line in Coconut source)
    "kdeData",  #383 (line in Coconut source)
    "numbers",  #384 (line in Coconut source)
    "refName",  #385 (line in Coconut source)
    "smoothLm",  #386 (line in Coconut source)
    "smoothLoess",  #387 (line in Coconut source)
    "smoothMovingAvg",  #388 (line in Coconut source)
    "summarizeByCategory"]  #389 (line in Coconut source)
