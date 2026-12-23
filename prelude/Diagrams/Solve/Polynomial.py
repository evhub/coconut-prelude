#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x904121e8

# Compiled with Coconut version 3.4.0-post_dev35
# This file was compiled from ../../../prelude-source/Diagrams/Solve/Polynomial.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Diagrams.Solve.Polynomial (the diagrams-solve package): the real roots of
polynomials.

    quadForm(1, -3, 2) == [2, 1]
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



import math as _math  #8 (line in Coconut source)


if TYPE_CHECKING:  #11 (line in Coconut source)
    def quadForm(a: float, b: float, c: float) -> _coconut.typing.Sequence[float]:  #11 (line in Coconut source)
        """
    quadForm :: (Floating d, Ord d) => d -> d -> d -> [d]
    -- the roots of a * x**2 + b * x + c; if they're all 0, that's only [0]
    """  #11 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #11 (line in Coconut source)
else:  #11 (line in Coconut source)
    @_coconut_match_params('0 a, b, c', {"a": 'float', "b": 'float', "c": 'float', "return": '_coconut.typing.Sequence[float]'})  #11 (line in Coconut source)
    def quadForm(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #11 (line in Coconut source)
        """
    quadForm :: (Floating d, Ord d) => d -> d -> d -> [d]
    -- the roots of a * x**2 + b * x + c; if they're all 0, that's only [0]
    """  #11 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #11 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #11 (line in Coconut source)

        if TYPE_CHECKING:  #11 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #11 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #11 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #11 (line in Coconut source)
        if not _coconut_match_check_0:  #17 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #17 (line in Coconut source)
            if TYPE_CHECKING:  #17 (line in Coconut source)
                _coconut_match_set_name_a = _coconut_sentinel  #17 (line in Coconut source)
                _coconut_match_set_name_b = _coconut_sentinel  #17 (line in Coconut source)
                _coconut_match_set_name_c = _coconut_sentinel  #17 (line in Coconut source)
                a = _coconut_sentinel  #17 (line in Coconut source)
                b = _coconut_sentinel  #17 (line in Coconut source)
                c = _coconut_sentinel  #17 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("a" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("b" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("c" in _coconut_match_kwargs)):  #17 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("a")  #17 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("b")  #17 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("c")  #17 (line in Coconut source)
                _coconut_match_set_name_a = _coconut_match_temp_0  #17 (line in Coconut source)
                _coconut_match_set_name_b = _coconut_match_temp_1  #17 (line in Coconut source)
                _coconut_match_set_name_c = _coconut_match_temp_2  #17 (line in Coconut source)
                if not _coconut_match_kwargs:  #17 (line in Coconut source)
                    _coconut_match_check_0 = True  #17 (line in Coconut source)
            if _coconut_match_check_0:  #17 (line in Coconut source)
                a = _coconut_match_set_name_a  #17 (line in Coconut source)
                b = _coconut_match_set_name_b  #17 (line in Coconut source)
                c = _coconut_match_set_name_c  #17 (line in Coconut source)
                if a == b == c == 0:  #17 (line in Coconut source)

                    return [0,]  #17 (line in Coconut source)
                else:  #17 (line in Coconut source)
                    _coconut_match_check_0 = False  #17 (line in Coconut source)

        if not _coconut_match_check_0:  #18 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #18 (line in Coconut source)
            if TYPE_CHECKING:  #18 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #18 (line in Coconut source)
                _coconut_match_set_name_a = _coconut_sentinel  #18 (line in Coconut source)
                _coconut_match_set_name_b = _coconut_sentinel  #18 (line in Coconut source)
                a = _coconut_sentinel  #18 (line in Coconut source)
                b = _coconut_sentinel  #18 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("a" not in _coconut_match_kwargs) and ("b" not in _coconut_match_kwargs):  #18 (line in Coconut source)
                _coconut_match_set_name_a = _coconut_match_args[0]  #18 (line in Coconut source)
                _coconut_match_set_name_b = _coconut_match_args[1]  #18 (line in Coconut source)
                if not _coconut_match_kwargs:  #18 (line in Coconut source)
                    _coconut_match_check_0 = True  #18 (line in Coconut source)
            if _coconut_match_check_0:  #18 (line in Coconut source)
                a = _coconut_match_set_name_a  #18 (line in Coconut source)
                b = _coconut_match_set_name_b  #18 (line in Coconut source)
                if a == b == 0:  #18 (line in Coconut source)

                    return []  #18 (line in Coconut source)
                else:  #18 (line in Coconut source)
                    _coconut_match_check_0 = False  #18 (line in Coconut source)

        if not _coconut_match_check_0:  #19 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #19 (line in Coconut source)
            if TYPE_CHECKING:  #19 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #19 (line in Coconut source)
                _coconut_match_set_name_a = _coconut_sentinel  #19 (line in Coconut source)
                _coconut_match_set_name_b = _coconut_sentinel  #19 (line in Coconut source)
                _coconut_match_set_name_c = _coconut_sentinel  #19 (line in Coconut source)
                a = _coconut_sentinel  #19 (line in Coconut source)
                b = _coconut_sentinel  #19 (line in Coconut source)
                c = _coconut_sentinel  #19 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("a" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("b" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("c" in _coconut_match_kwargs)):  #19 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("a")  #19 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("b")  #19 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("c")  #19 (line in Coconut source)
                _coconut_match_set_name_a = _coconut_match_temp_3  #19 (line in Coconut source)
                _coconut_match_set_name_b = _coconut_match_temp_4  #19 (line in Coconut source)
                _coconut_match_set_name_c = _coconut_match_temp_5  #19 (line in Coconut source)
                if not _coconut_match_kwargs:  #19 (line in Coconut source)
                    _coconut_match_check_0 = True  #19 (line in Coconut source)
            if _coconut_match_check_0:  #19 (line in Coconut source)
                a = _coconut_match_set_name_a  #19 (line in Coconut source)
                b = _coconut_match_set_name_b  #19 (line in Coconut source)
                c = _coconut_match_set_name_c  #19 (line in Coconut source)
                if a == 0:  #19 (line in Coconut source)

                    return [-c / b,]  #19 (line in Coconut source)
                else:  #19 (line in Coconut source)
                    _coconut_match_check_0 = False  #19 (line in Coconut source)

        if not _coconut_match_check_0:  #20 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #20 (line in Coconut source)
            if TYPE_CHECKING:  #20 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #20 (line in Coconut source)
                _coconut_match_set_name_a = _coconut_sentinel  #20 (line in Coconut source)
                _coconut_match_set_name_b = _coconut_sentinel  #20 (line in Coconut source)
                _coconut_match_set_name_c = _coconut_sentinel  #20 (line in Coconut source)
                a = _coconut_sentinel  #20 (line in Coconut source)
                b = _coconut_sentinel  #20 (line in Coconut source)
                c = _coconut_sentinel  #20 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("a" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("b" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("c" in _coconut_match_kwargs)):  #20 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("a")  #20 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("b")  #20 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("c")  #20 (line in Coconut source)
                _coconut_match_set_name_a = _coconut_match_temp_6  #20 (line in Coconut source)
                _coconut_match_set_name_b = _coconut_match_temp_7  #20 (line in Coconut source)
                _coconut_match_set_name_c = _coconut_match_temp_8  #20 (line in Coconut source)
                if not _coconut_match_kwargs:  #20 (line in Coconut source)
                    _coconut_match_check_0 = True  #20 (line in Coconut source)
            if _coconut_match_check_0:  #20 (line in Coconut source)
                a = _coconut_match_set_name_a  #20 (line in Coconut source)
                b = _coconut_match_set_name_b  #20 (line in Coconut source)
                c = _coconut_match_set_name_c  #20 (line in Coconut source)
                if b * b - 4 * a * c < 0:  #20 (line in Coconut source)

                    return []  #20 (line in Coconut source)
                else:  #20 (line in Coconut source)
                    _coconut_match_check_0 = False  #20 (line in Coconut source)

        if not _coconut_match_check_0:  #21 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #21 (line in Coconut source)
            if TYPE_CHECKING:  #21 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #21 (line in Coconut source)
                _coconut_match_set_name_a = _coconut_sentinel  #21 (line in Coconut source)
                _coconut_match_set_name_b = _coconut_sentinel  #21 (line in Coconut source)
                _coconut_match_set_name_c = _coconut_sentinel  #21 (line in Coconut source)
                a = _coconut_sentinel  #21 (line in Coconut source)
                b = _coconut_sentinel  #21 (line in Coconut source)
                c = _coconut_sentinel  #21 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("a" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("b" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("c" in _coconut_match_kwargs)):  #21 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("a")  #21 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("b")  #21 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("c")  #21 (line in Coconut source)
                _coconut_match_set_name_a = _coconut_match_temp_9  #21 (line in Coconut source)
                _coconut_match_set_name_b = _coconut_match_temp_10  #21 (line in Coconut source)
                _coconut_match_set_name_c = _coconut_match_temp_11  #21 (line in Coconut source)
                if not _coconut_match_kwargs:  #21 (line in Coconut source)
                    _coconut_match_check_0 = True  #21 (line in Coconut source)
            if _coconut_match_check_0:  #21 (line in Coconut source)
                a = _coconut_match_set_name_a  #21 (line in Coconut source)
                b = _coconut_match_set_name_b  #21 (line in Coconut source)
                c = _coconut_match_set_name_c  #21 (line in Coconut source)
                if b == 0:  #21 (line in Coconut source)

                    root = _math.sqrt(-c / a)  #22 (line in Coconut source)
                    return [root, -root]  #23 (line in Coconut source)
                else:  #21 (line in Coconut source)
                    _coconut_match_check_0 = False  #21 (line in Coconut source)

        if not _coconut_match_check_0:  #24 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #24 (line in Coconut source)
            if TYPE_CHECKING:  #24 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #24 (line in Coconut source)
                _coconut_match_set_name_a = _coconut_sentinel  #24 (line in Coconut source)
                _coconut_match_set_name_b = _coconut_sentinel  #24 (line in Coconut source)
                _coconut_match_set_name_c = _coconut_sentinel  #24 (line in Coconut source)
                a = _coconut_sentinel  #24 (line in Coconut source)
                b = _coconut_sentinel  #24 (line in Coconut source)
                c = _coconut_sentinel  #24 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("a" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("b" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("c" in _coconut_match_kwargs)):  #24 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("a")  #24 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("b")  #24 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("c")  #24 (line in Coconut source)
                _coconut_match_set_name_a = _coconut_match_temp_12  #24 (line in Coconut source)
                _coconut_match_set_name_b = _coconut_match_temp_13  #24 (line in Coconut source)
                _coconut_match_set_name_c = _coconut_match_temp_14  #24 (line in Coconut source)
                if not _coconut_match_kwargs:  #24 (line in Coconut source)
                    _coconut_match_check_0 = True  #24 (line in Coconut source)
            if _coconut_match_check_0:  #24 (line in Coconut source)
                a = _coconut_match_set_name_a  #24 (line in Coconut source)
                b = _coconut_match_set_name_b  #24 (line in Coconut source)
                c = _coconut_match_set_name_c  #24 (line in Coconut source)
                if b * b - 4 * a * c == 0:  #24 (line in Coconut source)

                    return [-b / (2 * a),]  #24 (line in Coconut source)
                else:  #24 (line in Coconut source)
                    _coconut_match_check_0 = False  #24 (line in Coconut source)

        if not _coconut_match_check_0:  #25 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #25 (line in Coconut source)
            if TYPE_CHECKING:  #25 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #25 (line in Coconut source)
                _coconut_match_set_name_a = _coconut_sentinel  #25 (line in Coconut source)
                _coconut_match_set_name_b = _coconut_sentinel  #25 (line in Coconut source)
                _coconut_match_set_name_c = _coconut_sentinel  #25 (line in Coconut source)
                a = _coconut_sentinel  #25 (line in Coconut source)
                b = _coconut_sentinel  #25 (line in Coconut source)
                c = _coconut_sentinel  #25 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("a" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("b" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("c" in _coconut_match_kwargs)):  #25 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("a")  #25 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("b")  #25 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("c")  #25 (line in Coconut source)
                _coconut_match_set_name_a = _coconut_match_temp_15  #25 (line in Coconut source)
                _coconut_match_set_name_b = _coconut_match_temp_16  #25 (line in Coconut source)
                _coconut_match_set_name_c = _coconut_match_temp_17  #25 (line in Coconut source)
                if not _coconut_match_kwargs:  #25 (line in Coconut source)
                    _coconut_match_check_0 = True  #25 (line in Coconut source)
            if _coconut_match_check_0:  #25 (line in Coconut source)
                a = _coconut_match_set_name_a  #25 (line in Coconut source)
                b = _coconut_match_set_name_b  #25 (line in Coconut source)
                c = _coconut_match_set_name_c  #25 (line in Coconut source)

                q = -(b + _math.copysign(_math.sqrt(b * b - 4 * a * c), b)) / 2  #26 (line in Coconut source)
                return [q / a, c / q]  #27 (line in Coconut source)



        if _coconut_match_check_0 is False:  #11 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def quadForm:', _coconut_match_args, _coconut_match_kwargs)  #11 (line in Coconut source)




@_coconut_tco  #30 (line in Coconut source)
def cubForm(a: float, b: float, c: float, d: float) -> _coconut.typing.Sequence[float]:  #30 (line in Coconut source)
    """
    cubForm :: (Floating d, Ord d) => d -> d -> d -> d -> [d]
    -- the roots of a * x**3 + b * x**2 + c * x + d
    """  #34 (line in Coconut source)
    return _coconut_tail_call_of(cubForm_)(1e-10, a, b, c, d)  #35 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cubForm)  #30 (line in Coconut source)


if TYPE_CHECKING:  #38 (line in Coconut source)
    @_coconut_tco  #38 (line in Coconut source)
    def cubForm_(tolerance: float, a: float, b: float, c: float, d: float) -> _coconut.typing.Sequence[float]:  #38 (line in Coconut source)
        """
    cubForm' :: (Floating d, Ord d) => d -> d -> d -> d -> d -> [d]
    -- where an a that's closer to 0 than the first number is 0
    """  #38 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #38 (line in Coconut source)
else:  #38 (line in Coconut source)
    @_coconut_tco  #38 (line in Coconut source)
    @_coconut_match_params('0 tolerance, a, b, c, d', {"tolerance": 'float', "a": 'float', "b": 'float', "c": 'float', "d": 'float', "return": '_coconut.typing.Sequence[float]'})  #42 (line in Coconut source)
    def cubForm_(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #38 (line in Coconut source)
        """
    cubForm' :: (Floating d, Ord d) => d -> d -> d -> d -> d -> [d]
    -- where an a that's closer to 0 than the first number is 0
    """  #38 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #38 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #38 (line in Coconut source)

        if TYPE_CHECKING:  #38 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #38 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #38 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #38 (line in Coconut source)
        if not _coconut_match_check_1:  #44 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #44 (line in Coconut source)
            if TYPE_CHECKING:  #44 (line in Coconut source)
                _coconut_match_set_name_tolerance = _coconut_sentinel  #44 (line in Coconut source)
                _coconut_match_set_name_a = _coconut_sentinel  #44 (line in Coconut source)
                _coconut_match_set_name_b = _coconut_sentinel  #44 (line in Coconut source)
                _coconut_match_set_name_c = _coconut_sentinel  #44 (line in Coconut source)
                _coconut_match_set_name_d = _coconut_sentinel  #44 (line in Coconut source)
                tolerance = _coconut_sentinel  #44 (line in Coconut source)
                a = _coconut_sentinel  #44 (line in Coconut source)
                b = _coconut_sentinel  #44 (line in Coconut source)
                c = _coconut_sentinel  #44 (line in Coconut source)
                d = _coconut_sentinel  #44 (line in Coconut source)
            if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (_coconut_match_args_len <= 5) and ((_coconut_match_args_len > 0) != ("tolerance" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("a" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("b" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("c" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 4) != ("d" in _coconut_match_kwargs)):  #44 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tolerance")  #44 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("a")  #44 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("b")  #44 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("c")  #44 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[4] if _coconut_match_args_len > 4 else _coconut_match_kwargs.pop("d")  #44 (line in Coconut source)
                _coconut_match_set_name_tolerance = _coconut_match_temp_18  #44 (line in Coconut source)
                _coconut_match_set_name_a = _coconut_match_temp_19  #44 (line in Coconut source)
                _coconut_match_set_name_b = _coconut_match_temp_20  #44 (line in Coconut source)
                _coconut_match_set_name_c = _coconut_match_temp_21  #44 (line in Coconut source)
                _coconut_match_set_name_d = _coconut_match_temp_22  #44 (line in Coconut source)
                if not _coconut_match_kwargs:  #44 (line in Coconut source)
                    _coconut_match_check_1 = True  #44 (line in Coconut source)
            if _coconut_match_check_1:  #44 (line in Coconut source)
                tolerance = _coconut_match_set_name_tolerance  #44 (line in Coconut source)
                a = _coconut_match_set_name_a  #44 (line in Coconut source)
                b = _coconut_match_set_name_b  #44 (line in Coconut source)
                c = _coconut_match_set_name_c  #44 (line in Coconut source)
                d = _coconut_match_set_name_d  #44 (line in Coconut source)
                if abs(a) < tolerance:  #44 (line in Coconut source)

                    return _coconut_tail_call_of(quadForm)(b, c, d)  #44 (line in Coconut source)
                else:  #44 (line in Coconut source)
                    _coconut_match_check_1 = False  #44 (line in Coconut source)

        if not _coconut_match_check_1:  #45 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #45 (line in Coconut source)
            if TYPE_CHECKING:  #45 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #45 (line in Coconut source)
                _coconut_match_set_name_a = _coconut_sentinel  #45 (line in Coconut source)
                _coconut_match_set_name_b = _coconut_sentinel  #45 (line in Coconut source)
                _coconut_match_set_name_c = _coconut_sentinel  #45 (line in Coconut source)
                _coconut_match_set_name_d = _coconut_sentinel  #45 (line in Coconut source)
                a = _coconut_sentinel  #45 (line in Coconut source)
                b = _coconut_sentinel  #45 (line in Coconut source)
                c = _coconut_sentinel  #45 (line in Coconut source)
                d = _coconut_sentinel  #45 (line in Coconut source)
            if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 5) and ((_coconut_match_args_len > 1) != ("a" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("b" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("c" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 4) != ("d" in _coconut_match_kwargs)):  #45 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("a")  #45 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("b")  #45 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("c")  #45 (line in Coconut source)
                _coconut_match_temp_26 = _coconut_match_args[4] if _coconut_match_args_len > 4 else _coconut_match_kwargs.pop("d")  #45 (line in Coconut source)
                _coconut_match_set_name_a = _coconut_match_temp_23  #45 (line in Coconut source)
                _coconut_match_set_name_b = _coconut_match_temp_24  #45 (line in Coconut source)
                _coconut_match_set_name_c = _coconut_match_temp_25  #45 (line in Coconut source)
                _coconut_match_set_name_d = _coconut_match_temp_26  #45 (line in Coconut source)
                if not _coconut_match_kwargs:  #45 (line in Coconut source)
                    _coconut_match_check_1 = True  #45 (line in Coconut source)
            if _coconut_match_check_1:  #45 (line in Coconut source)
                a = _coconut_match_set_name_a  #45 (line in Coconut source)
                b = _coconut_match_set_name_b  #45 (line in Coconut source)
                c = _coconut_match_set_name_c  #45 (line in Coconut source)
                d = _coconut_match_set_name_d  #45 (line in Coconut source)
# x = y - shift turns it into y**3 + 3 * p * y + 2 * q
                shift = b / (3 * a)  #47 (line in Coconut source)
                p = c / (3 * a) - shift**2  #48 (line in Coconut source)
                q = shift**3 - shift * c / (2 * a) + d / (2 * a)  #49 (line in Coconut source)
                return [y - shift for y in _depressed(p, q)]  #50 (line in Coconut source)



        if _coconut_match_check_1 is False:  #38 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def cubForm_:', _coconut_match_args, _coconut_match_kwargs)  #38 (line in Coconut source)




if TYPE_CHECKING:  #53 (line in Coconut source)
    def _depressed(p: float, q: float) -> _coconut.typing.Sequence[float]:  #53 (line in Coconut source)
        """The roots of y**3 + 3 * p * y + 2 * q."""  #53 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #53 (line in Coconut source)
else:  #53 (line in Coconut source)
    @_coconut_match_params('0 p, q', {"p": 'float', "q": 'float', "return": '_coconut.typing.Sequence[float]'})  #53 (line in Coconut source)
    def _depressed(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #53 (line in Coconut source)
        """The roots of y**3 + 3 * p * y + 2 * q."""  #53 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #53 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #53 (line in Coconut source)

        if TYPE_CHECKING:  #53 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #53 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #53 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #53 (line in Coconut source)
        if not _coconut_match_check_2:  #56 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #56 (line in Coconut source)
            if TYPE_CHECKING:  #56 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_sentinel  #56 (line in Coconut source)
                _coconut_match_set_name_q = _coconut_sentinel  #56 (line in Coconut source)
                p = _coconut_sentinel  #56 (line in Coconut source)
                q = _coconut_sentinel  #56 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("p" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("q" in _coconut_match_kwargs)):  #56 (line in Coconut source)
                _coconut_match_temp_27 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("p")  #56 (line in Coconut source)
                _coconut_match_temp_28 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("q")  #56 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_27  #56 (line in Coconut source)
                _coconut_match_set_name_q = _coconut_match_temp_28  #56 (line in Coconut source)
                if not _coconut_match_kwargs:  #56 (line in Coconut source)
                    _coconut_match_check_2 = True  #56 (line in Coconut source)
            if _coconut_match_check_2:  #56 (line in Coconut source)
                p = _coconut_match_set_name_p  #56 (line in Coconut source)
                q = _coconut_match_set_name_q  #56 (line in Coconut source)
                if p == q == 0:  #56 (line in Coconut source)

                    return [0,]  #56 (line in Coconut source)
                else:  #56 (line in Coconut source)
                    _coconut_match_check_2 = False  #56 (line in Coconut source)

        if not _coconut_match_check_2:  #57 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #57 (line in Coconut source)
            if TYPE_CHECKING:  #57 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #57 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_sentinel  #57 (line in Coconut source)
                _coconut_match_set_name_q = _coconut_sentinel  #57 (line in Coconut source)
                p = _coconut_sentinel  #57 (line in Coconut source)
                q = _coconut_sentinel  #57 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("p" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("q" in _coconut_match_kwargs)):  #57 (line in Coconut source)
                _coconut_match_temp_29 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("p")  #57 (line in Coconut source)
                _coconut_match_temp_30 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("q")  #57 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_29  #57 (line in Coconut source)
                _coconut_match_set_name_q = _coconut_match_temp_30  #57 (line in Coconut source)
                if not _coconut_match_kwargs:  #57 (line in Coconut source)
                    _coconut_match_check_2 = True  #57 (line in Coconut source)
            if _coconut_match_check_2:  #57 (line in Coconut source)
                p = _coconut_match_set_name_p  #57 (line in Coconut source)
                q = _coconut_match_set_name_q  #57 (line in Coconut source)
                if q * q + p**3 == 0:  #57 (line in Coconut source)

                    root = _math.copysign(_math.sqrt(-p), q)  #58 (line in Coconut source)
                    return [-2 * root, root]  #59 (line in Coconut source)
                else:  #57 (line in Coconut source)
                    _coconut_match_check_2 = False  #57 (line in Coconut source)

        if not _coconut_match_check_2:  #60 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #60 (line in Coconut source)
            if TYPE_CHECKING:  #60 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #60 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_sentinel  #60 (line in Coconut source)
                _coconut_match_set_name_q = _coconut_sentinel  #60 (line in Coconut source)
                p = _coconut_sentinel  #60 (line in Coconut source)
                q = _coconut_sentinel  #60 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("p" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("q" in _coconut_match_kwargs)):  #60 (line in Coconut source)
                _coconut_match_temp_31 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("p")  #60 (line in Coconut source)
                _coconut_match_temp_32 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("q")  #60 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_31  #60 (line in Coconut source)
                _coconut_match_set_name_q = _coconut_match_temp_32  #60 (line in Coconut source)
                if not _coconut_match_kwargs:  #60 (line in Coconut source)
                    _coconut_match_check_2 = True  #60 (line in Coconut source)
            if _coconut_match_check_2:  #60 (line in Coconut source)
                p = _coconut_match_set_name_p  #60 (line in Coconut source)
                q = _coconut_match_set_name_q  #60 (line in Coconut source)
                if q * q + p**3 > 0:  #60 (line in Coconut source)
# of the two cube roots, this is the one that isn't a difference
                    big = -(q + _math.copysign(_math.sqrt(q * q + p**3), q))  #62 (line in Coconut source)
                    root = _math.copysign(abs(big)**(1 / 3), big)  #63 (line in Coconut source)
                    return [root - p / root,]  #64 (line in Coconut source)
                else:  #60 (line in Coconut source)
                    _coconut_match_check_2 = False  #60 (line in Coconut source)

        if not _coconut_match_check_2:  #65 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #65 (line in Coconut source)
            if TYPE_CHECKING:  #65 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #65 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_sentinel  #65 (line in Coconut source)
                _coconut_match_set_name_q = _coconut_sentinel  #65 (line in Coconut source)
                p = _coconut_sentinel  #65 (line in Coconut source)
                q = _coconut_sentinel  #65 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("p" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("q" in _coconut_match_kwargs)):  #65 (line in Coconut source)
                _coconut_match_temp_33 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("p")  #65 (line in Coconut source)
                _coconut_match_temp_34 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("q")  #65 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_33  #65 (line in Coconut source)
                _coconut_match_set_name_q = _coconut_match_temp_34  #65 (line in Coconut source)
                if not _coconut_match_kwargs:  #65 (line in Coconut source)
                    _coconut_match_check_2 = True  #65 (line in Coconut source)
            if _coconut_match_check_2:  #65 (line in Coconut source)
                p = _coconut_match_set_name_p  #65 (line in Coconut source)
                q = _coconut_match_set_name_q  #65 (line in Coconut source)

                size = _math.sqrt(-p)  #66 (line in Coconut source)
                third = _math.acos(max(-1, min(1, -q / size**3))) / 3  #67 (line in Coconut source)
                return [2 * size * _math.cos(third - k * 2 * _math.pi / 3) for k in range(3)]  #68 (line in Coconut source)



        if _coconut_match_check_2 is False:  #53 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _depressed:', _coconut_match_args, _coconut_match_kwargs)  #53 (line in Coconut source)




__all__ = ["quadForm", "cubForm", "cubForm_"]  #71 (line in Coconut source)
