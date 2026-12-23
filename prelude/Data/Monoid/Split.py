#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xb2eb4225

# Compiled with Coconut version 3.4.0-post_dev35
# This file was compiled from ../../../prelude-source/Data/Monoid/Split.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Monoid.Split (the monoid-extras package): a monoid with a place that
splits it, and stays where it is as more is joined to either side.

    M("ab") <> split <> M("cd") == Splits("ab", "cd")
    unsplit(M("ab") <> split <> M("cd")) == "abcd"
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
import os as _coconut_os
_coconut_header_info = ('3.4.0-post_dev35', '39', True)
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
        _coconut_module_name = _coconut_os.path.splitext(_coconut_os.path.basename(_coconut_file_dir))[0]
        if _coconut_module_name and _coconut_module_name[0].isalpha() and all(c.isalpha() or c.isdigit() for c in _coconut_module_name) and _coconut_os.path.exists(_coconut_os.path.join(_coconut_file_dir, "__init__.py")):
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
from __coconut__ import *  # pyright: ignore[reportAssignmentType]
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_SupportsLt, _coconut_SupportsLe, _coconut_SupportsGt, _coconut_SupportsGe, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
if _coconut_pop_path:
    _coconut_sys.path.pop(0)
    _coconut_loaded_header = _coconut_sys.modules.get('__coconut__')
    if _coconut_loaded_header is not None:
        _coconut_headers = _coconut_sys.__dict__.setdefault("_coconut_headers", {})
        _coconut_headers.setdefault(getattr(_coconut_loaded_header, "_coconut_header_info", None), _coconut_loaded_header)
        _coconut_headers.setdefault(_coconut_os.path.dirname(getattr(_coconut_loaded_header, "__file__", None) or ""), _coconut_loaded_header)
if _coconut_other_header is not None:
    _coconut_sys.modules['__coconut__'] = _coconut_other_header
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



if TYPE_CHECKING:  #9 (line in Coconut source)
    import typing as T  #9 (line in Coconut source)
else:  #9 (line in Coconut source)
    try:  #9 (line in Coconut source)
        T = _coconut.typing  #9 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #9 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #9 (line in Coconut source)

from prelude.base.classes import mappend  #11 (line in Coconut source)
from prelude.base.classes import mempty  #11 (line in Coconut source)
from prelude.Data.Monoid.Action import act  #12 (line in Coconut source)
from prelude.util import deriving  #13 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #16 (line in Coconut source)
if TYPE_CHECKING: _coconut_union_type_Split: 'Split[_coconut.typing.Any]'  #16 (line in Coconut source)
class _coconut_union_Split(_coconut.union_base, _coconut.typing.Generic[_coconut_typevar_A_0]):  #16 (line in Coconut source)
    """
    data Split m = M m | m :| m
    -- Splits is :|, what's before the place and after it
    """  #20 (line in Coconut source)
    __slots__ = ()  #16 (line in Coconut source)
    if TYPE_CHECKING:  #16 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Type[_coconut_union_Split[_coconut.typing.Any]], ...]]'  #16 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Split[_coconut.typing.Any]]]'  #16 (line in Coconut source)
    else:  #16 (line in Coconut source)
        _coconut_union_variants = ('M', 'Splits')  #16 (line in Coconut source)

    if TYPE_CHECKING:  #24 (line in Coconut source)
        def __mappend__(self: _coconut.typing.Union[M[_coconut_typevar_A_0], Splits[_coconut_typevar_A_0]], other: Split[_coconut_typevar_A_0]) -> Split[_coconut_typevar_A_0]:  # pyright: ignore[reportGeneralTypeIssues]  #24 (line in Coconut source)

            return _coconut.typing.cast(_coconut.typing.Any, ...)  #24 (line in Coconut source)
        def _coconut_case_def_exhaustiveness_check_0_0(self: _coconut.typing.Union[M[_coconut_typevar_A_0], Splits[_coconut_typevar_A_0]], other: Split[_coconut_typevar_A_0]) -> None:  # pyright: ignore[reportGeneralTypeIssues]  #24 (line in Coconut source)
            if _coconut.isinstance(self, M):  #24 (line in Coconut source)
                if _coconut.isinstance(other, M) or _coconut.isinstance(other, Splits):  #24 (line in Coconut source)
                    pass  #24 (line in Coconut source)
                else:  #24 (line in Coconut source)
                    _coconut.match_must_be_total(other)  #24 (line in Coconut source)
            elif _coconut.isinstance(self, Splits):  #24 (line in Coconut source)
                _coconut.match_unhandled(self)  #24 (line in Coconut source)
                if _coconut.isinstance(other, M) or _coconut.isinstance(other, Splits):  #24 (line in Coconut source)
                    pass  #24 (line in Coconut source)
                else:  #24 (line in Coconut source)
                    _coconut.match_must_be_total(other)  #24 (line in Coconut source)
            else:  #24 (line in Coconut source)
                _coconut.match_must_be_total(self)  #24 (line in Coconut source)

    else:  #24 (line in Coconut source)
        @_coconut_match_params('2 self, other', {"other": 'Split[_coconut_typevar_A_0]', "return": 'Split[_coconut_typevar_A_0]'}, classdict=_coconut.locals())  #24 (line in Coconut source)
        def __mappend__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #24 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  #24 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #24 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #24 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #24 (line in Coconut source)
            if TYPE_CHECKING:  #24 (line in Coconut source)
                _coconut_match_args_orig = _coconut_match_args  #24 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #24 (line in Coconut source)
            if not _coconut_match_check_0:  #26 (line in Coconut source)
                if TYPE_CHECKING:  #26 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #26 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_sentinel  #26 (line in Coconut source)
                    x = _coconut_sentinel  #26 (line in Coconut source)
                    y = _coconut_sentinel  #26 (line in Coconut source)
                if _coconut_match_args_len == 2:  #26 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[0]  #26 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_args[1]  #26 (line in Coconut source)
                    if (_coconut.isinstance(_coconut_match_temp_0, M)) and (_coconut.isinstance(_coconut_match_temp_1, M)):  #26 (line in Coconut source)
                        _coconut_match_temp_2 = _coconut_match_temp_0 if _coconut_type(_coconut_match_temp_0) is M and _coconut.len(_coconut_match_temp_0) == 1 else _coconut_match_data_fields(_coconut_match_temp_0, M, 'M', 1)  #26 (line in Coconut source)
                        _coconut_match_temp_3 = _coconut_match_temp_1 if _coconut_type(_coconut_match_temp_1) is M and _coconut.len(_coconut_match_temp_1) == 1 else _coconut_match_data_fields(_coconut_match_temp_1, M, 'M', 1)  #26 (line in Coconut source)
                        if (_coconut_match_temp_2 is not None) and (_coconut_match_temp_3 is not None):  #26 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_2[0]  #26 (line in Coconut source)
                            _coconut_match_set_name_y = _coconut_match_temp_3[0]  #26 (line in Coconut source)
                            if not _coconut_match_kwargs:  #26 (line in Coconut source)
                                _coconut_match_check_0 = True  #26 (line in Coconut source)
                if _coconut_match_check_0:  #26 (line in Coconut source)
                    x = _coconut_match_set_name_x  #26 (line in Coconut source)
                    y = _coconut_match_set_name_y  #26 (line in Coconut source)

                    return M(mappend(x, y))  #26 (line in Coconut source)

            if not _coconut_match_check_0:  #27 (line in Coconut source)
                if TYPE_CHECKING:  #27 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #27 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #27 (line in Coconut source)
                    _coconut_match_set_name_before = _coconut_sentinel  #27 (line in Coconut source)
                    _coconut_match_set_name_after = _coconut_sentinel  #27 (line in Coconut source)
                    x = _coconut_sentinel  #27 (line in Coconut source)
                    before = _coconut_sentinel  #27 (line in Coconut source)
                    after = _coconut_sentinel  #27 (line in Coconut source)
                if _coconut_match_args_len == 2:  #27 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[0]  #27 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_args[1]  #27 (line in Coconut source)
                    if (_coconut.isinstance(_coconut_match_temp_4, M)) and (_coconut.isinstance(_coconut_match_temp_5, Splits)):  #27 (line in Coconut source)
                        _coconut_match_temp_6 = _coconut_match_temp_4 if _coconut_type(_coconut_match_temp_4) is M and _coconut.len(_coconut_match_temp_4) == 1 else _coconut_match_data_fields(_coconut_match_temp_4, M, 'M', 1)  #27 (line in Coconut source)
                        _coconut_match_temp_7 = _coconut_match_temp_5 if _coconut_type(_coconut_match_temp_5) is Splits and _coconut.len(_coconut_match_temp_5) == 2 else _coconut_match_data_fields(_coconut_match_temp_5, Splits, 'Splits', 2)  #27 (line in Coconut source)
                        if (_coconut_match_temp_6 is not None) and (_coconut_match_temp_7 is not None):  #27 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_6[0]  #27 (line in Coconut source)
                            _coconut_match_set_name_before = _coconut_match_temp_7[0]  #27 (line in Coconut source)
                            _coconut_match_set_name_after = _coconut_match_temp_7[1]  #27 (line in Coconut source)
                            if not _coconut_match_kwargs:  #27 (line in Coconut source)
                                _coconut_match_check_0 = True  #27 (line in Coconut source)
                if _coconut_match_check_0:  #27 (line in Coconut source)
                    x = _coconut_match_set_name_x  #27 (line in Coconut source)
                    before = _coconut_match_set_name_before  #27 (line in Coconut source)
                    after = _coconut_match_set_name_after  #27 (line in Coconut source)

                    return Splits(mappend(x, before), after)  #27 (line in Coconut source)

            if not _coconut_match_check_0:  #28 (line in Coconut source)
                if TYPE_CHECKING:  #28 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #28 (line in Coconut source)
                    _coconut_match_set_name_before = _coconut_sentinel  #28 (line in Coconut source)
                    _coconut_match_set_name_after = _coconut_sentinel  #28 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_sentinel  #28 (line in Coconut source)
                    before = _coconut_sentinel  #28 (line in Coconut source)
                    after = _coconut_sentinel  #28 (line in Coconut source)
                    y = _coconut_sentinel  #28 (line in Coconut source)
                if _coconut_match_args_len == 2:  #28 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_args[0]  #28 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_args[1]  #28 (line in Coconut source)
                    if (_coconut.isinstance(_coconut_match_temp_8, Splits)) and (_coconut.isinstance(_coconut_match_temp_9, M)):  #28 (line in Coconut source)
                        _coconut_match_temp_10 = _coconut_match_temp_8 if _coconut_type(_coconut_match_temp_8) is Splits and _coconut.len(_coconut_match_temp_8) == 2 else _coconut_match_data_fields(_coconut_match_temp_8, Splits, 'Splits', 2)  #28 (line in Coconut source)
                        _coconut_match_temp_11 = _coconut_match_temp_9 if _coconut_type(_coconut_match_temp_9) is M and _coconut.len(_coconut_match_temp_9) == 1 else _coconut_match_data_fields(_coconut_match_temp_9, M, 'M', 1)  #28 (line in Coconut source)
                        if (_coconut_match_temp_10 is not None) and (_coconut_match_temp_11 is not None):  #28 (line in Coconut source)
                            _coconut_match_set_name_before = _coconut_match_temp_10[0]  #28 (line in Coconut source)
                            _coconut_match_set_name_after = _coconut_match_temp_10[1]  #28 (line in Coconut source)
                            _coconut_match_set_name_y = _coconut_match_temp_11[0]  #28 (line in Coconut source)
                            if not _coconut_match_kwargs:  #28 (line in Coconut source)
                                _coconut_match_check_0 = True  #28 (line in Coconut source)
                if _coconut_match_check_0:  #28 (line in Coconut source)
                    before = _coconut_match_set_name_before  #28 (line in Coconut source)
                    after = _coconut_match_set_name_after  #28 (line in Coconut source)
                    y = _coconut_match_set_name_y  #28 (line in Coconut source)

                    return Splits(before, mappend(after, y))  #28 (line in Coconut source)

            if not _coconut_match_check_0:  #29 (line in Coconut source)
                if TYPE_CHECKING:  #29 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #29 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #29 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_sentinel  #29 (line in Coconut source)
                    _coconut_match_set_name_before = _coconut_sentinel  #29 (line in Coconut source)
                    _coconut_match_set_name_after = _coconut_sentinel  #29 (line in Coconut source)
                    x = _coconut_sentinel  #29 (line in Coconut source)
                    y = _coconut_sentinel  #29 (line in Coconut source)
                    before = _coconut_sentinel  #29 (line in Coconut source)
                    after = _coconut_sentinel  #29 (line in Coconut source)
                if _coconut_match_args_len == 2:  #29 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_args[0]  #29 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_args[1]  #29 (line in Coconut source)
                    if (_coconut.isinstance(_coconut_match_temp_12, Splits)) and (_coconut.isinstance(_coconut_match_temp_13, Splits)):  #29 (line in Coconut source)
                        _coconut_match_temp_14 = _coconut_match_temp_12 if _coconut_type(_coconut_match_temp_12) is Splits and _coconut.len(_coconut_match_temp_12) == 2 else _coconut_match_data_fields(_coconut_match_temp_12, Splits, 'Splits', 2)  #29 (line in Coconut source)
                        _coconut_match_temp_15 = _coconut_match_temp_13 if _coconut_type(_coconut_match_temp_13) is Splits and _coconut.len(_coconut_match_temp_13) == 2 else _coconut_match_data_fields(_coconut_match_temp_13, Splits, 'Splits', 2)  #29 (line in Coconut source)
                        if (_coconut_match_temp_14 is not None) and (_coconut_match_temp_15 is not None):  #29 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_14[0]  #29 (line in Coconut source)
                            _coconut_match_set_name_y = _coconut_match_temp_14[1]  #29 (line in Coconut source)
                            _coconut_match_set_name_before = _coconut_match_temp_15[0]  #29 (line in Coconut source)
                            _coconut_match_set_name_after = _coconut_match_temp_15[1]  #29 (line in Coconut source)
                            if not _coconut_match_kwargs:  #29 (line in Coconut source)
                                _coconut_match_check_0 = True  #29 (line in Coconut source)
                if _coconut_match_check_0:  #29 (line in Coconut source)
                    x = _coconut_match_set_name_x  #29 (line in Coconut source)
                    y = _coconut_match_set_name_y  #29 (line in Coconut source)
                    before = _coconut_match_set_name_before  #29 (line in Coconut source)
                    after = _coconut_match_set_name_after  #29 (line in Coconut source)

                    return Splits(mappend(mappend(x, y), before), after)  #29 (line in Coconut source)


            if _coconut_match_check_0 is False:  #24 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __mappend__:', _coconut_match_args, _coconut_match_kwargs)  #24 (line in Coconut source)




    @staticmethod  #31 (line in Coconut source)
    def __mempty__() -> Split:  #32 (line in Coconut source)
        return M(mempty)  #32 (line in Coconut source)


    @_coconut_tco  #34 (line in Coconut source)
    def __act__(self: _coconut.typing.Union[M[_coconut_typevar_A_0], Splits[_coconut_typevar_A_0]], x: T.Any) -> T.Any:  # pyright: ignore[reportGeneralTypeIssues]  #34 (line in Coconut source)
        return _coconut_tail_call_of(act)(unsplit(self), x)  #34 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #16 (line in Coconut source)
_coconut.class_named(_coconut_py_str('Split'))(_coconut_union_Split)  #16 (line in Coconut source)
if TYPE_CHECKING:  #21 (line in Coconut source)
    class _coconut_data_fields_M(_coconut.typing.Tuple['_coconut_typevar_A_0'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #21 (line in Coconut source)
        __match_args__ = ('value',)  #21 (line in Coconut source)
        def __new__(cls, value: '_coconut_typevar_A_0'):  #21 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #21 (line in Coconut source)
        @_coconut.property  #21 (line in Coconut source)
        def value(self) -> '_coconut_typevar_A_0':  #21 (line in Coconut source)
            raise _coconut.NotImplementedError()  #21 (line in Coconut source)
else:  #21 (line in Coconut source)
    class _coconut_data_fields_M(_coconut.typing.NamedTuple("M", [("value", '_coconut_typevar_A_0')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #21 (line in Coconut source)
        __slots__ = ()  #21 (line in Coconut source)
class M(_coconut_union_Split[_coconut_typevar_A_0], _coconut_data_fields_M[_coconut_typevar_A_0], _coconut.union_variant):  #21 (line in Coconut source)
    __slots__ = ()  #21 (line in Coconut source)
    _coconut_is_data = True  #21 (line in Coconut source)
    __match_args__ = ('value',)  #21 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #21 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #21 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #21 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #21 (line in Coconut source)
    def __eq__(self, other):  #21 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #21 (line in Coconut source)
    def __hash__(self):  #21 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #21 (line in Coconut source)
    if not TYPE_CHECKING:  #21 (line in Coconut source)
        value: _coconut_typevar_A_0  #21 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #21 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #21 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #21 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #21 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #21 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (value,) = _coconut.data_field_getters(1)  #21 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #21 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('value',))  #21 (line in Coconut source)
if TYPE_CHECKING:  #22 (line in Coconut source)
    class _coconut_data_fields_Splits(_coconut.typing.Tuple['_coconut_typevar_A_0', '_coconut_typevar_A_0'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #22 (line in Coconut source)
        __match_args__ = ('before', 'after')  #22 (line in Coconut source)
        def __new__(cls, before: '_coconut_typevar_A_0', after: '_coconut_typevar_A_0'):  #22 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #22 (line in Coconut source)
        @_coconut.property  #22 (line in Coconut source)
        def before(self) -> '_coconut_typevar_A_0':  #22 (line in Coconut source)
            raise _coconut.NotImplementedError()  #22 (line in Coconut source)
        @_coconut.property  #22 (line in Coconut source)
        def after(self) -> '_coconut_typevar_A_0':  #22 (line in Coconut source)
            raise _coconut.NotImplementedError()  #22 (line in Coconut source)
else:  #22 (line in Coconut source)
    class _coconut_data_fields_Splits(_coconut.typing.NamedTuple("Splits", [("before", '_coconut_typevar_A_0'), ("after", '_coconut_typevar_A_0')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #22 (line in Coconut source)
        __slots__ = ()  #22 (line in Coconut source)
class Splits(_coconut_union_Split[_coconut_typevar_A_0], _coconut_data_fields_Splits[_coconut_typevar_A_0], _coconut.union_variant):  #22 (line in Coconut source)
    __slots__ = ()  #22 (line in Coconut source)
    _coconut_is_data = True  #22 (line in Coconut source)
    __match_args__ = ('before', 'after')  #22 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #22 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #22 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #22 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #22 (line in Coconut source)
    def __eq__(self, other):  #22 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #22 (line in Coconut source)
    def __hash__(self):  #22 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #22 (line in Coconut source)
    if not TYPE_CHECKING:  #22 (line in Coconut source)
        before: _coconut_typevar_A_0  #22 (line in Coconut source)
        after: _coconut_typevar_A_0  #22 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #22 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #22 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #22 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #22 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #22 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (before, after,) = _coconut.data_field_getters(2)  #22 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #22 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('before', 'after'))  #22 (line in Coconut source)
if TYPE_CHECKING:  #16 (line in Coconut source)
    Split = _coconut.typing.Union[M[_coconut_typevar_A_0], Splits[_coconut_typevar_A_0]]  #16 (line in Coconut source)
else:  #16 (line in Coconut source)
    _coconut_union_Split.__union_variants__ = (M, Splits)  #16 (line in Coconut source)
    _coconut_union_Split.__union__ = _coconut_union_Split  #16 (line in Coconut source)
    Split = _coconut_union_Split  #16 (line in Coconut source)

deriving("Read", "Functor", "Foldable", "Traversable")(Split)  #37 (line in Coconut source)

#: split :: Monoid m => Split m
split = Splits(mempty, mempty)  #40 (line in Coconut source)


if TYPE_CHECKING:  #43 (line in Coconut source)
    _coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #43 (line in Coconut source)
    @_coconut_tco  #43 (line in Coconut source)
    def unsplit(x: Split[_coconut_typevar_A_1]) -> _coconut_typevar_A_1:  #43 (line in Coconut source)
        """
    unsplit :: Semigroup m => Split m -> m
    """  #43 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #43 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_1(x: Split[_coconut_typevar_A_1]) -> None:  #43 (line in Coconut source)
        if _coconut.isinstance(x, M) or _coconut.isinstance(x, Splits):  #43 (line in Coconut source)
            pass  #43 (line in Coconut source)
        else:  #43 (line in Coconut source)
            _coconut.match_must_be_total(x)  #43 (line in Coconut source)

else:  #43 (line in Coconut source)
    @_coconut_tco  #43 (line in Coconut source)
    @_coconut_match_params('1 x')  #46 (line in Coconut source)
    def unsplit(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #43 (line in Coconut source)
        """
    unsplit :: Semigroup m => Split m -> m
    """  #43 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #43 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #43 (line in Coconut source)

        if TYPE_CHECKING:  #43 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #43 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #43 (line in Coconut source)
        if not _coconut_match_check_1:  #48 (line in Coconut source)
            if TYPE_CHECKING:  #48 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #48 (line in Coconut source)
                x = _coconut_sentinel  #48 (line in Coconut source)
            if _coconut_match_args_len == 1:  #48 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[0]  #48 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_16, M):  #48 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_temp_16 if _coconut_type(_coconut_match_temp_16) is M and _coconut.len(_coconut_match_temp_16) == 1 else _coconut_match_data_fields(_coconut_match_temp_16, M, 'M', 1)  #48 (line in Coconut source)
                    if _coconut_match_temp_17 is not None:  #48 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_17[0]  #48 (line in Coconut source)
                        if not _coconut_match_kwargs:  #48 (line in Coconut source)
                            _coconut_match_check_1 = True  #48 (line in Coconut source)
            if _coconut_match_check_1:  #48 (line in Coconut source)
                x = _coconut_match_set_name_x  #48 (line in Coconut source)

                return x  #48 (line in Coconut source)

        if not _coconut_match_check_1:  #49 (line in Coconut source)
            if TYPE_CHECKING:  #49 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #49 (line in Coconut source)
                _coconut_match_set_name_before = _coconut_sentinel  #49 (line in Coconut source)
                _coconut_match_set_name_after = _coconut_sentinel  #49 (line in Coconut source)
                before = _coconut_sentinel  #49 (line in Coconut source)
                after = _coconut_sentinel  #49 (line in Coconut source)
            if _coconut_match_args_len == 1:  #49 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[0]  #49 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_18, Splits):  #49 (line in Coconut source)
                    _coconut_match_temp_19 = _coconut_match_temp_18 if _coconut_type(_coconut_match_temp_18) is Splits and _coconut.len(_coconut_match_temp_18) == 2 else _coconut_match_data_fields(_coconut_match_temp_18, Splits, 'Splits', 2)  #49 (line in Coconut source)
                    if _coconut_match_temp_19 is not None:  #49 (line in Coconut source)
                        _coconut_match_set_name_before = _coconut_match_temp_19[0]  #49 (line in Coconut source)
                        _coconut_match_set_name_after = _coconut_match_temp_19[1]  #49 (line in Coconut source)
                        if not _coconut_match_kwargs:  #49 (line in Coconut source)
                            _coconut_match_check_1 = True  #49 (line in Coconut source)
            if _coconut_match_check_1:  #49 (line in Coconut source)
                before = _coconut_match_set_name_before  #49 (line in Coconut source)
                after = _coconut_match_set_name_after  #49 (line in Coconut source)

                return _coconut_tail_call_of(mappend)(before, after)  #49 (line in Coconut source)



        if _coconut_match_check_1 is False:  #43 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def unsplit[A]:', _coconut_match_args, _coconut_match_kwargs)  #43 (line in Coconut source)




__all__ = ["Split", "M", "Splits", "split", "unsplit"]  #52 (line in Coconut source)
