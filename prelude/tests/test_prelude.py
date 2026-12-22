#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xe94e2dc

# Compiled with Coconut version 3.4.0-post_dev6
# This file was compiled from ../../prelude-source/tests/test_prelude.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Tests for the Prelude (from prelude import *)."""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
import os as _coconut_os
_coconut_header_info = ('3.4.0-post_dev6', '39', True)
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
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_caught, _coconut_except_if, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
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



if TYPE_CHECKING:  #3 (line in Coconut source)
    import typing as T  #3 (line in Coconut source)
else:  #3 (line in Coconut source)
    try:  #3 (line in Coconut source)
        T = _coconut.typing  #3 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #3 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #3 (line in Coconut source)
from fractions import Fraction  #4 (line in Coconut source)

import pytest  #6 (line in Coconut source)

from prelude import *  # NOQA  #8 (line in Coconut source)
from prelude.base.classes import guard  #9 (line in Coconut source)
from prelude import _coconut_op_U3c_U3e  #10 (line in Coconut source)
from prelude.tests.helpers import raised  #11 (line in Coconut source)
from prelude import _coconut_op_U3c_U24_U3e  #12 (line in Coconut source)
from prelude import _coconut_op_U3c_U2a_U3e  #12 (line in Coconut source)
from prelude import _coconut_op_U3e_U3e_U3e_U3d  #12 (line in Coconut source)
from prelude import _coconut_op_U3e_U3e_U3e  #12 (line in Coconut source)
from prelude import _coconut_op_U3c_U7c_U3e  #12 (line in Coconut source)
from prelude import _coconut_op_U2b_U2b  #12 (line in Coconut source)
from prelude import _coconut_op_U21_U21  #12 (line in Coconut source)
from prelude import _coconut_op_U24_U24  #12 (line in Coconut source)
from prelude import _coconut_op_U25_U25  #12 (line in Coconut source)
from prelude import _coconut_op_U3e_U3d_U3e  #12 (line in Coconut source)
from prelude import _coconut_op_U3c_U26_U3e  #12 (line in Coconut source)


def test_Bool() -> None:  #27 (line in Coconut source)
    assert (isinstance)(True, Bool)  #28 (line in Coconut source)
    assert not_(True) == False  #29 (line in Coconut source)
    assert otherwise is True, _coconut_assert_msg('otherwise is True', 'otherwise', otherwise)  #30 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_Bool)  #27 (line in Coconut source)


def test_Maybe() -> None:  #33 (line in Coconut source)
    assert nothing == Nothing()  #34 (line in Coconut source)
    assert nothing < Just(1) < Just(2)  #35 (line in Coconut source)
    assert nothing <= Just(1) <= Just(1)  #36 (line in Coconut source)
    assert Just(2) > Just(1) > nothing  #37 (line in Coconut source)
    assert Just(1) >= Just(1) >= nothing  #38 (line in Coconut source)
    assert Just(1) == Just(1) != Just(2)  #39 (line in Coconut source)
    assert maybe(1, _coconut_partial((_coconut.operator.add), 1), nothing) == 1  #40 (line in Coconut source)
    assert maybe(1, _coconut_partial((_coconut.operator.add), 1), Just(1)) == 2  #41 (line in Coconut source)
    assert (isinstance)(Just(1), Just)  #42 (line in Coconut source)
    assert not ((isinstance)(nothing, Just))  #43 (line in Coconut source)

    if TYPE_CHECKING:  #45 (line in Coconut source)
        def describe(m: Maybe[int]) -> str:  #45 (line in Coconut source)

            return _coconut.typing.cast(_coconut.typing.Any, ...)  #45 (line in Coconut source)
        def _coconut_case_def_exhaustiveness_check_0_0(m: Maybe[int]) -> None:  #45 (line in Coconut source)
            if _coconut.isinstance(m, Just):  #45 (line in Coconut source)
                pass  #45 (line in Coconut source)
            elif _coconut.isinstance(m, Nothing):  #45 (line in Coconut source)
                pass  #45 (line in Coconut source)
            else:  #45 (line in Coconut source)
                _coconut.match_must_be_total(m)  #45 (line in Coconut source)

    else:  #45 (line in Coconut source)
        @_coconut_mark_as_match  #45 (line in Coconut source)
        def describe(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #45 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  #45 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error()  #45 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #45 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #45 (line in Coconut source)
            if TYPE_CHECKING:  #45 (line in Coconut source)
                _coconut_match_args_orig = _coconut_match_args  #45 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #45 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #45 (line in Coconut source)
            if not _coconut_match_check_0:  #47 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #47 (line in Coconut source)
                if TYPE_CHECKING:  #47 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_sentinel  #47 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_sentinel  #47 (line in Coconut source)
                    _coconut_match_temp_2 = False  # type: _coconut.bool  #47 (line in Coconut source)
                    x = _coconut_sentinel  #47 (line in Coconut source)
                if _coconut_match_args_len == 1:  #47 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[0]  #47 (line in Coconut source)
                    _coconut_match_temp_3 = Just  #47 (line in Coconut source)
                    if (TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_0, _coconut_match_temp_3)):  #47 (line in Coconut source)
                        _coconut_match_temp_1 = _coconut.getattr(_coconut_match_temp_3, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_3, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_3)  #47 (line in Coconut source)
                        if not _coconut_match_kwargs:  #47 (line in Coconut source)
                            _coconut_match_check_0 = True  #47 (line in Coconut source)
                if _coconut_match_check_0:  #47 (line in Coconut source)
                    _coconut_match_check_0 = False  #47 (line in Coconut source)
                    if not _coconut_match_check_0 and not TYPE_CHECKING:  #47 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_sentinel  #47 (line in Coconut source)
                        if _coconut_match_temp_1:  #47 (line in Coconut source)
                            if TYPE_CHECKING:  #47 (line in Coconut source)
                                _coconut_match_temp_4 = _coconut_match_temp_0  #47 (line in Coconut source)
                            else:  #47 (line in Coconut source)
                                _coconut_match_temp_4 = _coconut_tuple_getitem(_coconut_match_temp_0, _coconut_all_fields)  #47 (line in Coconut source)
                            if _coconut.len(_coconut_match_temp_4) >= 1:  #47 (line in Coconut source)
                                _coconut_match_set_name_x = _coconut_match_temp_4[0]  #47 (line in Coconut source)
                                _coconut_match_temp_5 = (_coconut.len(_coconut_match_temp_4) <= 1 if _coconut.len(_coconut.getattr(_coconut_match_temp_0, "__match_args__")) <= 1 else _coconut.len(_coconut_match_temp_4) <= _coconut.len(_coconut.getattr(_coconut_match_temp_0, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_match_temp_0, "_coconut_data_defaults", {}) and _coconut_match_temp_4[i] == _coconut.getattr(_coconut_match_temp_0, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_match_temp_0, "__match_args__"))))) if _coconut.hasattr(_coconut_match_temp_0, "__match_args__") else _coconut.len(_coconut_match_temp_4) == 1  #47 (line in Coconut source)
                                if _coconut_match_temp_5:  #47 (line in Coconut source)
                                    _coconut_match_check_0 = True  #47 (line in Coconut source)
                        if _coconut_match_check_0:  #47 (line in Coconut source)
                            if _coconut_match_set_name_x is not _coconut_sentinel:  #47 (line in Coconut source)
                                x = _coconut_match_set_name_x  #47 (line in Coconut source)

                    if not _coconut_match_check_0:  #47 (line in Coconut source)
                        if not _coconut_match_temp_1:  #47 (line in Coconut source)
                            if TYPE_CHECKING:  #47 (line in Coconut source)
                                assert _coconut.isinstance(_coconut_match_temp_0, Just)  #47 (line in Coconut source)
                                _coconut_match_temp_2 = _coconut_self_match(Just, _coconut_match_temp_0)  #47 (line in Coconut source)
                            else:  #47 (line in Coconut source)
                                _coconut_match_temp_2 = _coconut_self_match(Just, _coconut_match_temp_0)  #47 (line in Coconut source)
                            _coconut_match_check_0 = True  #47 (line in Coconut source)
                        if _coconut_match_check_0:  #47 (line in Coconut source)
                            _coconut_match_check_0 = False  #47 (line in Coconut source)
                            if not _coconut_match_check_0 and not TYPE_CHECKING:  #47 (line in Coconut source)
                                _coconut_match_set_name_x = _coconut_sentinel  #47 (line in Coconut source)
                                if _coconut_match_temp_2:  #47 (line in Coconut source)
                                    _coconut_match_set_name_x = _coconut_match_temp_0  #47 (line in Coconut source)
                                    _coconut_match_check_0 = True  #47 (line in Coconut source)
                                if _coconut_match_check_0:  #47 (line in Coconut source)
                                    if _coconut_match_set_name_x is not _coconut_sentinel:  #47 (line in Coconut source)
                                        x = _coconut_match_set_name_x  #47 (line in Coconut source)

                            if not _coconut_match_check_0:  #47 (line in Coconut source)
                                _coconut_match_set_name_x = _coconut_sentinel  #47 (line in Coconut source)
                                if not _coconut_match_temp_2:  #47 (line in Coconut source)
                                    _coconut_match_temp_6 = _coconut.getattr(Just, '__match_args__', ())  # type: _coconut.typing.Any  #47 (line in Coconut source)
                                    if _coconut_type(_coconut_match_temp_6) is not _coconut.tuple:  #47 (line in Coconut source)
                                        raise _coconut.TypeError("Just.__match_args__ must be a tuple")  #47 (line in Coconut source)
                                    if _coconut.len(_coconut_match_temp_6) < 1:  #47 (line in Coconut source)
                                        raise _coconut.TypeError("too many positional args in class match (pattern requires 1; 'Just' only supports %s)" % (_coconut.len(_coconut_match_temp_6),))  #47 (line in Coconut source)
                                    _coconut_match_temp_7 = _coconut.getattr(_coconut_match_temp_0, _coconut_match_temp_6[0], _coconut_sentinel)  #47 (line in Coconut source)
                                    if _coconut_match_temp_7 is not _coconut_sentinel:  #47 (line in Coconut source)
                                        _coconut_match_set_name_x = _coconut_match_temp_7  #47 (line in Coconut source)
                                        _coconut_match_check_0 = True  #47 (line in Coconut source)
                                if _coconut_match_check_0:  #47 (line in Coconut source)
                                    if _coconut_match_set_name_x is not _coconut_sentinel:  #47 (line in Coconut source)
                                        x = _coconut_match_set_name_x  #47 (line in Coconut source)





                if _coconut_match_check_0:  #47 (line in Coconut source)

                        return "Just " + str(x)  #47 (line in Coconut source)

            if not _coconut_match_check_0:  #48 (line in Coconut source)
                if TYPE_CHECKING or ((_coconut_match_args_len == 1)) and (_coconut.isinstance(_coconut_match_args[0], Nothing)):  #48 (line in Coconut source)
                    _coconut_match_kwargs = _coconut_match_kwargs_store  #48 (line in Coconut source)
                    if TYPE_CHECKING:  #48 (line in Coconut source)
                        _coconut_match_args = _coconut_match_args_orig  #48 (line in Coconut source)
                        _coconut_match_temp_8 = _coconut_sentinel  #48 (line in Coconut source)
                        _coconut_match_temp_9 = _coconut_sentinel  #48 (line in Coconut source)
                        _coconut_match_temp_10 = False  # type: _coconut.bool  #48 (line in Coconut source)
                    if _coconut_match_args_len == 1:  #48 (line in Coconut source)
                        _coconut_match_temp_8 = _coconut_match_args[0]  #48 (line in Coconut source)
                        _coconut_match_temp_11 = Nothing  #48 (line in Coconut source)
                        if (TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_8, _coconut_match_temp_11)):  #48 (line in Coconut source)
                            _coconut_match_temp_9 = _coconut.getattr(_coconut_match_temp_11, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_11, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_11)  #48 (line in Coconut source)
                            if not _coconut_match_kwargs:  #48 (line in Coconut source)
                                _coconut_match_check_0 = True  #48 (line in Coconut source)
                    if _coconut_match_check_0:  #48 (line in Coconut source)
                        _coconut_match_check_0 = False  #48 (line in Coconut source)
                        if not _coconut_match_check_0 and not TYPE_CHECKING:  #48 (line in Coconut source)
                            if _coconut_match_temp_9:  #48 (line in Coconut source)
                                _coconut_match_temp_12 = (_coconut_tuple_len(_coconut_match_temp_8) <= 0 if _coconut.len(_coconut.getattr(_coconut_match_temp_8, "__match_args__")) <= 0 else _coconut_tuple_len(_coconut_match_temp_8) <= _coconut.len(_coconut.getattr(_coconut_match_temp_8, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_match_temp_8, "_coconut_data_defaults", {}) and _coconut_tuple_getitem(_coconut_match_temp_8, i) == _coconut.getattr(_coconut_match_temp_8, "_coconut_data_defaults", {})[i] for i in _coconut.range(0, _coconut.len(_coconut.getattr(_coconut_match_temp_8, "__match_args__"))))) if _coconut.hasattr(_coconut_match_temp_8, "__match_args__") else _coconut_tuple_len(_coconut_match_temp_8) == 0  #48 (line in Coconut source)
                                if _coconut_match_temp_12:  #48 (line in Coconut source)
                                    _coconut_match_check_0 = True  #48 (line in Coconut source)

                        if not _coconut_match_check_0:  #48 (line in Coconut source)
                            if not _coconut_match_temp_9:  #48 (line in Coconut source)
                                if TYPE_CHECKING:  #48 (line in Coconut source)
                                    assert _coconut.isinstance(_coconut_match_temp_8, Nothing)  #48 (line in Coconut source)
                                    _coconut_match_temp_10 = _coconut_self_match(Nothing, _coconut_match_temp_8)  #48 (line in Coconut source)
                                else:  #48 (line in Coconut source)
                                    _coconut_match_temp_10 = _coconut_self_match(Nothing, _coconut_match_temp_8)  #48 (line in Coconut source)
                                _coconut_match_check_0 = True  #48 (line in Coconut source)
                            if _coconut_match_check_0:  #48 (line in Coconut source)
                                _coconut_match_check_0 = False  #48 (line in Coconut source)
                                if not _coconut_match_check_0 and not TYPE_CHECKING:  #48 (line in Coconut source)
                                    if _coconut_match_temp_10:  #48 (line in Coconut source)
                                        _coconut_match_check_0 = True  #48 (line in Coconut source)

                                if not _coconut_match_check_0:  #48 (line in Coconut source)
                                    if not _coconut_match_temp_10:  #48 (line in Coconut source)
                                        _coconut_match_check_0 = True  #48 (line in Coconut source)





                if _coconut_match_check_0:  #48 (line in Coconut source)

                        return "Nothing"  #48 (line in Coconut source)


            if _coconut_match_check_0 is False:  #45 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def describe:', _coconut_match_args)  #45 (line in Coconut source)




    assert describe(Just(1)) == "Just 1"  #50 (line in Coconut source)
    assert describe(nothing) == "Nothing"  #51 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_Maybe)  #33 (line in Coconut source)


def test_Either() -> None:  #54 (line in Coconut source)
    assert Left(10) < Right(1)  #55 (line in Coconut source)
    assert Left(1) != Right(1)  #56 (line in Coconut source)
    assert Left(1) < Left(2) < Right(0) < Right(1)  #57 (line in Coconut source)
    assert Left(2) == Left(2)  #58 (line in Coconut source)
    assert either(lambda x: x + 1, lambda x: x * 2, Left(2)) == 3  #59 (line in Coconut source)
    assert either(lambda x: x + 1, lambda x: x * 2, Right(2)) == 4  #60 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_Either)  #54 (line in Coconut source)


def test_Ordering() -> None:  #63 (line in Coconut source)
    assert lt == LT()  #64 (line in Coconut source)
    assert eq == EQ()  #65 (line in Coconut source)
    assert gt == GT()  #66 (line in Coconut source)
    assert lt < eq < gt  #67 (line in Coconut source)
    assert [fromEnum(x) for x in (lt, eq, gt)] == [0, 1, 2]  #68 (line in Coconut source)
    assert succ(lt) == eq == pred(gt)  #69 (line in Coconut source)
    assert succ(eq) == gt  #70 (line in Coconut source)
    assert pred(eq) == lt  #71 (line in Coconut source)
    assert toEnum(2, Ordering) == gt  #72 (line in Coconut source)
    assert minBound(Ordering) == lt == minBound(eq)  #73 (line in Coconut source)
    assert maxBound(Ordering) == gt  #74 (line in Coconut source)
    assert (list)(enumFrom(eq)) == [eq, gt]  #75 (line in Coconut source)
    assert (list)(enumFromTo(lt, gt)) == [lt, eq, gt]  #76 (line in Coconut source)
    assert (_coconut_op_U3c_U3e)(lt, gt) == lt  #77 (line in Coconut source)
    assert (_coconut_op_U3c_U3e)(eq, gt) == gt  #78 (line in Coconut source)
    assert mconcat([eq, eq, gt, lt]) == gt  #79 (line in Coconut source)
    assert and_(((isinstance)(raised(bad), ValueError) for bad in (_coconut_implicit_lambda(lambda _=None: succ(gt)), _coconut_implicit_lambda(lambda _=None: pred(lt)), _coconut_implicit_lambda(lambda _=None: toEnum(3, Ordering)))))  #80 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_Ordering)  #63 (line in Coconut source)


def test_Tuples() -> None:  #83 (line in Coconut source)
    assert fst((1, 2)) == 1 == snd((2, 1))  #84 (line in Coconut source)
    if TYPE_CHECKING:  # type: ignore  #85 (line in Coconut source)
        _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([(x + y) for [x, y] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  # type: ignore  #85 (line in Coconut source)
    else:  # type: ignore  #85 (line in Coconut source)
        @_coconut_mark_as_match  # type: ignore  #85 (line in Coconut source)
        def _coconut_lambda_0(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  # type: ignore  #85 (line in Coconut source)
            _coconut_match_check_1 = False  # type: ignore  #85 (line in Coconut source)
            _coconut_match_temp_13 = False  # type: ignore  #85 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  # type: ignore  #85 (line in Coconut source)
            _coconut_match_set_name_y = _coconut_sentinel  # type: ignore  #85 (line in Coconut source)
            if TYPE_CHECKING:  # type: ignore  #85 (line in Coconut source)
                x = _coconut_sentinel  # type: ignore  #85 (line in Coconut source)
                y = _coconut_sentinel  # type: ignore  #85 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error()  # type: ignore  #85 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  # type: ignore  #85 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  # type: ignore  #85 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  # type: ignore  #85 (line in Coconut source)
            if _coconut_match_args_len == 1:  # type: ignore  #85 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[0]  # type: ignore  #85 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_14, (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_temp_14, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_14) == 2):  # type: ignore  #85 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut.isinstance(_coconut_match_temp_14, _coconut.str_like_types)  # type: ignore  #85 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_14[0]  # type: ignore  #85 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_14[1]  # type: ignore  #85 (line in Coconut source)
                    if not _coconut_match_kwargs:  # type: ignore  #85 (line in Coconut source)
                        _coconut_match_check_1 = True  # type: ignore  #85 (line in Coconut source)
            if _coconut_match_check_1:  # type: ignore  #85 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  # type: ignore  #85 (line in Coconut source)
                    x = _coconut_match_set_name_x  # type: ignore  #85 (line in Coconut source)
                if _coconut_match_set_name_y is not _coconut_sentinel:  # type: ignore  #85 (line in Coconut source)
                    y = _coconut_match_set_name_y  # type: ignore  #85 (line in Coconut source)
            if _coconut_match_check_1 and (_coconut_match_temp_13):  # type: ignore  #85 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'assert uncurry((+))((1, 2)) == 3 == curry(def ((x, y)) => x + y)(1, 2)  # type: ignore\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  # type: ignore  #85 (line in Coconut source)
            if _coconut_match_check_1 is False:  # type: ignore  #85 (line in Coconut source)
                raise _coconut_FunctionMatchError('assert uncurry((+))((1, 2)) == 3 == curry(def ((x, y)) => x + y)(1, 2)  # type: ignore', _coconut_match_args)  # type: ignore  #85 (line in Coconut source)
            return x + y  # type: ignore  #85 (line in Coconut source)

    assert uncurry((_coconut.operator.add))((1, 2)) == 3 == curry(((lambda _coconut_lambda_arg_0: ([(x + y) for [x, y] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0))(1, 2)  # type: ignore  #85 (line in Coconut source)
    assert curry(uncurry((_coconut_minus)))(3, 2) == 1  # type: ignore  #86 (line in Coconut source)
    assert curry_tuple is curry, _coconut_assert_msg('curry_tuple is curry', 'curry_tuple', curry_tuple, 'curry', curry)  #87 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_Tuples)  #83 (line in Coconut source)


def test_Ord() -> None:  #90 (line in Coconut source)
    assert compare(1, 2) == lt == compare(nothing, Just(1))  #91 (line in Coconut source)
    assert compare(2, 2) == eq == compare(Left(2), Left(2))  #92 (line in Coconut source)
    assert compare(2, 1) == gt == compare(Right(1), Left(0))  #93 (line in Coconut source)
    assert max(1, 2) == 2 == min(2, 3)  #94 (line in Coconut source)
    assert min(eq, gt) == eq == max(lt, eq)  #95 (line in Coconut source)
    assert max("a", "b") == "b"  #96 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_Ord)  #90 (line in Coconut source)


def test_Enum() -> None:  #99 (line in Coconut source)
    assert succ(5) == 6 == pred(7)  #100 (line in Coconut source)
    assert fromEnum(10) == 10  #101 (line in Coconut source)
    assert fromEnum("a") == 97  #102 (line in Coconut source)
    assert toEnum(98, str) == "b"  #103 (line in Coconut source)
    assert toEnum(1, bool) is True  #104 (line in Coconut source)
    assert (list)(_coconut_iter_getitem(enumFrom(2), _coconut.slice(None, 2))) == [2, 3]  #105 (line in Coconut source)
    assert (list)(_coconut_iter_getitem(enumFromThen(2, 4), _coconut.slice(None, 3))) == [2, 4, 6]  #106 (line in Coconut source)
    assert (list)(_coconut_iter_getitem(enumFromThen(10, 7), _coconut.slice(None, 3))) == [10, 7, 4]  #107 (line in Coconut source)
    assert (list)(enumFromTo(2, 4)) == [2, 3, 4]  #108 (line in Coconut source)
    assert (list)(enumFromThenTo(2, 4, 8)) == [2, 4, 6, 8] == (list)(enumFromThenTo(2, 4, 9))  #109 (line in Coconut source)
    assert (list)(enumFromThenTo(2, 4, 1)) == []  #110 (line in Coconut source)
    assert (list)(enumFromThenTo(4, 3, 1)) == [4, 3, 2, 1]  #111 (line in Coconut source)
    assert (list)(_coconut_iter_getitem(enumFromThen(1, 1), _coconut.slice(None, 3))) == [1, 1, 1] == (list)(_coconut_iter_getitem(enumFromThenTo(1, 1, 1), _coconut.slice(None, 3)))  #112 (line in Coconut source)
    assert (list)(enumFromTo(1, 1)) == [1,]  #113 (line in Coconut source)
    assert (list)(enumFromTo(3, 1)) == []  #114 (line in Coconut source)
# Chars enumerate to Strings
    assert enumFromTo("a", "e") == "abcde"  #116 (line in Coconut source)
    assert enumFromThenTo("a", "c", "i") == "acegi"  #117 (line in Coconut source)
# Haskell's (odd) semantics for floating-point enumerations
    assert (list)(enumFromTo(1.0, 2.5)) == [1.0, 2.0, 3.0]  #119 (line in Coconut source)
    assert (list)(enumFromThenTo(1.0, 1.5, 2.0)) == [1.0, 1.5, 2.0]  #120 (line in Coconut source)
    assert (list)(enumFromThenTo(5.0, 4.0, 3.0)) == [5.0, 4.0, 3.0]  #121 (line in Coconut source)
    assert (list)(enumFrom(False)) == [False, True]  #122 (line in Coconut source)
    assert (list)(enumFromThen(False, True)) == [False, True]  #123 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_Enum)  #99 (line in Coconut source)


def test_Bounded() -> None:  #126 (line in Coconut source)
    assert minBound(True) is False  #127 (line in Coconut source)
    assert maxBound(bool) is True  #128 (line in Coconut source)
    assert minBound(eq) == lt  #129 (line in Coconut source)
    assert maxBound(eq) == gt  #130 (line in Coconut source)
    assert minBound((False, gt)) == (False, lt)  #131 (line in Coconut source)
    assert maxBound((True, lt)) == (True, gt)  #132 (line in Coconut source)
    assert maxBound(int) == 2**63 - 1  #133 (line in Coconut source)
    assert minBound("x") == "\x00"  #134 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_Bounded)  #126 (line in Coconut source)


def test_Rational() -> None:  #137 (line in Coconut source)
    assert Rational(1, 3) == (over)(1, 3) == (_coconut_op_U25_U25)(1, 3)  #138 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_Rational)  #137 (line in Coconut source)


def test_Num() -> None:  #141 (line in Coconut source)
    assert negate(2) == -2  #142 (line in Coconut source)
    assert abs(-10) == 10 == abs(Fraction(10))  #143 (line in Coconut source)
    assert signum(0) == 0  #144 (line in Coconut source)
    assert signum(-2) == -1  #145 (line in Coconut source)
    assert signum(-2.5) == -1.0  #146 (line in Coconut source)
    assert signum(Fraction(2, 2)) == 1  #147 (line in Coconut source)
    assert fromInteger(10) == 10  #148 (line in Coconut source)
    assert subtract(2, 1) == -1  #149 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_Num)  #141 (line in Coconut source)


def test_Real() -> None:  #152 (line in Coconut source)
    assert toRational(10) == (over)(10, 1)  #153 (line in Coconut source)
    assert toRational((over)(1, 3)) == (over)(1, 3)  #154 (line in Coconut source)
    assert toRational(1.5) == (over)(3, 2)  #155 (line in Coconut source)
    assert realToFrac((over)(1, 2)) == 0.5  #156 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_Real)  #152 (line in Coconut source)


def test_Integral() -> None:  #159 (line in Coconut source)
    assert (isinstance)(10, int)  #160 (line in Coconut source)
    assert quot(10, 3) == 3 == div(10, 3)  #161 (line in Coconut source)
    assert rem(10, 3) == 1 == mod(10, 3)  #162 (line in Coconut source)
    assert div(-10, 3) == -4 == div(10, -3)  #163 (line in Coconut source)
    assert quot(-10, 3) == -3 == quot(10, -3)  #164 (line in Coconut source)
    assert mod(-10, 3) == 2  #165 (line in Coconut source)
    assert mod(10, -3) == -2  #166 (line in Coconut source)
    assert rem(-10, 3) == -1  #167 (line in Coconut source)
    assert rem(10, -3) == 1  #168 (line in Coconut source)
    assert quotRem(-10, -3) == (3, -1) == divMod(-10, -3)  #169 (line in Coconut source)
    assert quotRem(10, -3) == (-3, 1)  #170 (line in Coconut source)
    assert quotRem(-10, 3) == (-3, -1)  #171 (line in Coconut source)
    assert toInteger(10) == 10  #172 (line in Coconut source)
    assert power(2, 10) == 1024  #173 (line in Coconut source)
    assert fracPower(2.0, -1) == 0.5  #174 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_Integral)  #159 (line in Coconut source)


def test_Fractional() -> None:  #177 (line in Coconut source)
    assert recip((over)(2, 3)) == (over)(3, 2)  #178 (line in Coconut source)
    assert fromRational((over)(1, 3)) == (over)(1, 3)  #179 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_Fractional)  #177 (line in Coconut source)


def test_RealFrac() -> None:  #182 (line in Coconut source)
    assert properFraction((over)(10, 3)) == (3, (over)(1, 3))  #183 (line in Coconut source)
    assert properFraction(-3.5) == (-3, -0.5)  #184 (line in Coconut source)
    assert truncate((over)(4, 3)) == 1  #185 (line in Coconut source)
    assert round((over)(5, 3)) == 2  #186 (line in Coconut source)
    assert truncate((over)(-4, 3)) == -1  #187 (line in Coconut source)
    assert floor((over)(-4, 3)) == -2  #188 (line in Coconut source)
    assert round((over)(-4, 3)) == -1  #189 (line in Coconut source)
    assert ceiling((over)(-4, 3)) == -1  #190 (line in Coconut source)
    assert ceiling((over)(4, 3)) == 2  #191 (line in Coconut source)
    assert floor((over)(4, 3)) == 1  #192 (line in Coconut source)
# Haskell rounds halves to even
    assert round(2.5) == 2  #194 (line in Coconut source)
    assert round(3.5) == 4  #195 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_RealFrac)  #182 (line in Coconut source)


def test_RealFloat() -> None:  #198 (line in Coconut source)
    assert floatRadix(1.2) == 2  #199 (line in Coconut source)
    assert floatDigits(0.5) == 53  #200 (line in Coconut source)
    assert floatRange(0.1) == (-1021, 1024)  #201 (line in Coconut source)
    assert scaleFloat(1, 1.5) == 3  #202 (line in Coconut source)
    assert not isNegativeZero(0.0)  #203 (line in Coconut source)
    assert isNegativeZero(float("-0"))  #204 (line in Coconut source)
    assert isIEEE(0.9) is True  #205 (line in Coconut source)
    m, e = decodeFloat(1.5)  #206 (line in Coconut source)
    assert m * 2**e == 1.5 and m.bit_length() == 53  #207 (line in Coconut source)
    assert encodeFloat(m, e) == 1.5  #208 (line in Coconut source)
    assert decodeFloat(0.0) == (0, 0)  #209 (line in Coconut source)
    assert exponent(8.0) == 4  #210 (line in Coconut source)
    assert significand(8.0) == 0.5  #211 (line in Coconut source)
    assert isDenormalized(5e-324)  #212 (line in Coconut source)
    assert not isDenormalized(1.0)  #213 (line in Coconut source)
    assert isNaN(float("nan"))  #214 (line in Coconut source)
    assert isInfinite(float("inf"))  #215 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_RealFloat)  #198 (line in Coconut source)


def test_Numeric_functions() -> None:  #218 (line in Coconut source)
    assert even(2)  #219 (line in Coconut source)
    assert not even(3)  #220 (line in Coconut source)
    assert odd(3)  #221 (line in Coconut source)
    assert not odd(2)  #222 (line in Coconut source)
    assert gcd(4, 6) == 2 == gcd(-4, -6)  #223 (line in Coconut source)
    assert lcm(0, 2) == 0 == lcm(2, 0)  #224 (line in Coconut source)
    assert lcm(4, 6) == 12 == lcm(-4, -6)  #225 (line in Coconut source)
    assert fromIntegral(10) == 10  #226 (line in Coconut source)
    assert realToFrac(0.5) == 0.5  #227 (line in Coconut source)
    assert logBase(2, 8) == 3  #228 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_Numeric_functions)  #218 (line in Coconut source)


def test_Monoids() -> None:  #231 (line in Coconut source)
    assert mappend(Just([]), mempty) == Just([]) == mappend(mempty, Just([]))  #232 (line in Coconut source)
    assert mappend(nothing, Just([])) == Just([]) == mappend(Just([]), nothing)  #233 (line in Coconut source)
    assert mappend(nothing, pure([1,])) == Just([1,])  #234 (line in Coconut source)
    assert (_coconut_op_U3c_U3e)([1, 2], [3, 4]) == [1, 2, 3, 4]  #235 (line in Coconut source)
    assert (_coconut_op_U3c_U3e)("ab", "cd") == "abcd"  #236 (line in Coconut source)
    assert (_coconut_op_U3c_U3e)(Just([1, 2]), Just([3, 4])) == Just([1, 2, 3, 4])  #237 (line in Coconut source)
    assert (_coconut_op_U3c_U3e)(([1,], "a"), ([2,], "b")) == ([1, 2], "ab")  #238 (line in Coconut source)
    assert mconcat([[1,], [2, 3]]) == [1, 2, 3]  #239 (line in Coconut source)
    assert mconcat([]) == mempty  #240 (line in Coconut source)
    assert (_coconut_op_U3c_U3e)({1: "a"}, {1: "b", 2: "c"}) == {1: "a", 2: "c"}  #241 (line in Coconut source)
    assert (_coconut_op_U3c_U3e)({1}, {2}) == {1, 2}  #242 (line in Coconut source)
    assert ((_coconut_op_U3c_U3e)(show, (_coconut_implicit_lambda(lambda _=None: "!"))))(1) == "1!"  #243 (line in Coconut source)
    assert (asTypeOf)(mempty, ([1,], "a")) == ([], "")  #244 (line in Coconut source)
    assert (_coconut_op_U3c_U3e)(None, None) is None  #245 (line in Coconut source)
    try:  #246 (line in Coconut source)
        mappend(1, 2)  #247 (line in Coconut source)
    except TypeError:  #248 (line in Coconut source)
        pass  #249 (line in Coconut source)
    else:  #250 (line in Coconut source)
        assert False  #251 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_Monoids)  #231 (line in Coconut source)


def test_Functor() -> None:  #254 (line in Coconut source)
    assert fmap(error, nothing) == nothing  #255 (line in Coconut source)
    assert (_coconut_op_U3c_U24_U3e)(_coconut_partial((_coconut.operator.add), 1), Just(2)) == Just(3)  #256 (line in Coconut source)
    assert fmap(_coconut_partial((_coconut.operator.add), 1), Left(10)) == Left(10)  #257 (line in Coconut source)
    assert fmap(_coconut_partial((_coconut.operator.add), 1), Right(10)) == Right(11)  #258 (line in Coconut source)
    assert fmap(_coconut_partial((_coconut.operator.add), 1), [1, 2, 3]) == [2, 3, 4]  #259 (line in Coconut source)
    assert fmapConst(10, [1, 2, 3]) == [10, 10, 10]  #260 (line in Coconut source)
    assert fmap(_coconut_partial((_coconut.operator.add), 1), _coconut.frozenset([1, 2])) == _coconut.frozenset([2, 3])  #261 (line in Coconut source)
    assert fmap(lambda x: x + 1, lambda x: x * 2)(3) == 7  #262 (line in Coconut source)
    assert (_coconut_op_U3c_U26_U3e)(Just(1), (_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ()))) == Just(2)  #263 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_Functor)  #254 (line in Coconut source)


def test_Applicative() -> None:  #266 (line in Coconut source)
    assert pure("12") == (fmap)(lambda s: s + "2", pure("1"))  #267 (line in Coconut source)
    assert (_coconut_op_U3c_U2a_U3e)(nothing, Just(10)) == nothing  #268 (line in Coconut source)
    assert (_coconut_op_U3c_U2a_U3e)(Just(_coconut_partial((_coconut.operator.add), 1)), Just(2)) == Just(3)  #269 (line in Coconut source)
    assert (_coconut_op_U3c_U2a_U3e)([_coconut_partial((_coconut.operator.add), 1), _coconut_partial((_coconut.operator.mul), 3)], [10, 20, 30]) == [11, 21, 31, 30, 60, 90]  #270 (line in Coconut source)
    assert (_coconut_op_U3c_U2a_U3e)((_coconut_partial((_coconut.operator.add), 1), _coconut_partial((_coconut.operator.mul), 3)), (10, 20, 30)) == (11, 21, 31, 30, 60, 90)  #271 (line in Coconut source)
    assert (_coconut_op_U3c_U2a_U3e)(pure(error), nothing) == nothing  #272 (line in Coconut source)
    assert (_coconut_op_U3c_U2a_U3e)(pure((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ()))), Just(2)) == Just(3)  #273 (line in Coconut source)
    assert (_coconut_op_U3c_U2a_U3e)(pure((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ()))), Left(10)) == Left(10)  #274 (line in Coconut source)
    assert (_coconut_op_U3c_U2a_U3e)(pure((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ()))), [1, 2, 3]) == [2, 3, 4]  #275 (line in Coconut source)
    assert (_coconut_op_U3c_U2a_U3e)(pure(_coconut_partial((_coconut.operator.add), 1)), _coconut.frozenset([1, 2])) == _coconut.frozenset([2, 3])  #276 (line in Coconut source)
    assert (_coconut_op_U3c_U2a_U3e)(fail("derp"), Right(1)) == Left("derp")  #277 (line in Coconut source)
    assert seqAr(nothing, Just(1)) == nothing  #278 (line in Coconut source)
    assert seqAl(Just(1), nothing) == nothing  #279 (line in Coconut source)
    assert seqAr(Just(1), Just(2)) == Just(2) == seqAl(Just(2), Just(1))  #280 (line in Coconut source)
    assert seqAr([1, 2], [3, 4]) == [3, 4, 3, 4]  #281 (line in Coconut source)
    assert liftA2((_coconut.operator.add), [1, 2, 3], [10, 20, 30]) == [11, 21, 31, 12, 22, 32, 13, 23, 33]  #282 (line in Coconut source)
    assert liftA2((_coconut_comma_op), Just(1), Just("a")) == Just((1, "a"))  #283 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_Applicative)  #266 (line in Coconut source)


def test_Monad() -> None:  #286 (line in Coconut source)
    assert nothing == (_coconut_op_U3e_U3e_U3e_U3d)(nothing, Just)  #287 (line in Coconut source)
    assert nothing == bindFrom(Just, nothing)  #288 (line in Coconut source)
    assert Just(2) == (_coconut_op_U3e_U3e_U3e_U3d)(Just(1), (lambda x: Just(x + 1)))  #289 (line in Coconut source)
    assert Left(2) == (_coconut_op_U3e_U3e_U3e_U3d)(Left(2), Right)  #290 (line in Coconut source)
    assert Left(2) == bindFrom(Right, Left(2))  #291 (line in Coconut source)
    assert Left(2) == (_coconut_op_U3e_U3e_U3e_U3d)(Right(2), Left)  #292 (line in Coconut source)
    assert Just(2) == (_coconut_op_U3e_U3e_U3e)(Just(1), Just(2))  #293 (line in Coconut source)
    assert nothing == (_coconut_op_U3e_U3e_U3e)(nothing, Just(2))  #294 (line in Coconut source)
    assert Right(2) == (_coconut_op_U3e_U3e_U3e)(Right(1), Right(2))  #295 (line in Coconut source)
    assert Left(1) == (_coconut_op_U3e_U3e_U3e)(Left(1), Right(2))  #296 (line in Coconut source)
    assert [] == (_coconut_op_U3e_U3e_U3e)([], [1,])  #297 (line in Coconut source)
    assert fail("derp") == (fmap)(_coconut_partial((_coconut.operator.add), 1), fail("derp"))  #298 (line in Coconut source)
    assert nothing == (_coconut_op_U3e_U3e_U3e_U3d)(Just(1), _coconut_forward_compose(str, fail))  #299 (line in Coconut source)
    assert Left(1) == (_coconut_op_U3e_U3e_U3e_U3d)(Left(1), _coconut_forward_compose(str, fail))  #300 (line in Coconut source)
    assert Left("1") == (_coconut_op_U3e_U3e_U3e_U3d)(Right(1), _coconut_forward_compose(str, fail))  #301 (line in Coconut source)
    assert [] == (_coconut_op_U3e_U3e_U3e_U3d)([1, 2], _coconut_forward_compose(str, fail))  #302 (line in Coconut source)
    assert Just(1) == (_coconut_op_U3e_U3e_U3e_U3d)(Just(1), return_)  #303 (line in Coconut source)
    assert Just(2) == (_coconut_op_U3e_U3e_U3e_U3d)(Just(1), (lambda _: return_(2)))  #304 (line in Coconut source)
    assert nothing == (_coconut_op_U3e_U3e_U3e_U3d)(nothing, return_)  #305 (line in Coconut source)
    assert [1,] == (_coconut_op_U3e_U3e_U3e_U3d)([1,], return_)  #306 (line in Coconut source)
    assert [2, 3] == (_coconut_op_U3e_U3e_U3e_U3d)([1, 2], (lambda x: return_(x + 1)))  #307 (line in Coconut source)
    assert [1, 10, 2, 20] == (_coconut_op_U3e_U3e_U3e_U3d)([1, 2], (lambda x: [x, x * 10]))  #308 (line in Coconut source)
    assert [] == (_coconut_op_U3e_U3e_U3e_U3d)([], return_)  #309 (line in Coconut source)
    assert Right(1) == (_coconut_op_U3e_U3e_U3e_U3d)(Right(1), return_)  #310 (line in Coconut source)
    assert Right(2) == (_coconut_op_U3e_U3e_U3e_U3d)(Right(1), (lambda x: return_(x + 1)))  #311 (line in Coconut source)
    assert join(return_(return_(5))) == return_(5)  #312 (line in Coconut source)
    assert Just(1) == join(Just(Just(1)))  #313 (line in Coconut source)
    assert nothing == join(Just(nothing))  #314 (line in Coconut source)
    assert nothing == join(nothing)  #315 (line in Coconut source)
    assert [1, 2, 3, 4, 5, 6] == join([[1, 2, 3], [], [4,], [5, 6]])  #316 (line in Coconut source)
    assert [1,] == join([fail("derp"), return_(1)])  #317 (line in Coconut source)
    safe_recip = (lambda x: nothing if x == 0 else Just(1 / x))  #318 (line in Coconut source)
    assert ((_coconut_op_U3e_U3d_U3e)(safe_recip, safe_recip))(4) == Just(4.0)  #319 (line in Coconut source)
    assert ((_coconut_op_U3e_U3d_U3e)(safe_recip, safe_recip))(0) == nothing  #320 (line in Coconut source)
    glob = [1,]  #321 (line in Coconut source)

    @_coconut_tco  #323 (line in Coconut source)
    def mutate_glob(x: int) -> Maybe[int]:  #323 (line in Coconut source)
        glob[0] = 2  # NOQA (deliberate mutation to check that bind doesn't call the function)  #324 (line in Coconut source)
        return _coconut_tail_call_of(Just)(glob[0])  #325 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(mutate_glob, None, {"int": lambda: int, "Maybe": lambda: Maybe})  #323 (line in Coconut source)


    assert nothing == (_coconut_op_U3e_U3e_U3e_U3d)(nothing, mutate_glob)  #327 (line in Coconut source)
    assert glob[0] == 1, _coconut_assert_msg('glob[0] == 1', 'glob[0]', glob[0])  #328 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_Monad)  #286 (line in Coconut source)


def test_do() -> None:  #331 (line in Coconut source)
    assert Left(3) == do([Right(1), Right(2), Left(3), Right(4)], lambda *xs: error(repr(xs)))  #332 (line in Coconut source)
    @_coconut_partial(do, [Right(1), Right(2)])  #338 (line in Coconut source)
    @_coconut_tco  #339 (line in Coconut source)
    def right3(x: int, y: int) -> Either[T.Any, int]:  #339 (line in Coconut source)
        return _coconut_tail_call_of(Right)(x + y)  #339 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(right3, None, {"int": lambda: int, "Either": lambda: Either, "T": lambda: T})  #338 (line in Coconut source)


    assert right3 == Right(3)  #340 (line in Coconut source)

    @do  #342 (line in Coconut source)
    def safe_div(x: int, y: int) -> T.Generator[T.Any, T.Any, float]:  #343 (line in Coconut source)
        a = yield Just(x)  #344 (line in Coconut source)
        b = yield (nothing if y == 0 else Just(y))  #345 (line in Coconut source)
        return a / b  #346 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(safe_div, None, {"int": lambda: int, "T": lambda: T, "float": lambda: float})  #342 (line in Coconut source)


    assert safe_div(6, 3) == Just(2.0)  #348 (line in Coconut source)
    assert safe_div(6, 0) == nothing  #349 (line in Coconut source)

    @do  #351 (line in Coconut source)
    def pairs() -> T.Generator[T.Any, T.Any, (_coconut.typing.Tuple[int, str])]:  #352 (line in Coconut source)
        x = yield [1, 2]  #353 (line in Coconut source)
        y = yield ["a", "b"]  #354 (line in Coconut source)
        return (x, y)  #355 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(pairs, None, {"T": lambda: T, "_coconut": lambda: _coconut, "int": lambda: int, "str": lambda: str})  #351 (line in Coconut source)


    assert pairs() == [(1, "a"), (1, "b"), (2, "a"), (2, "b")]  #357 (line in Coconut source)

    @do  #359 (line in Coconut source)
    def pythagorean(n: int) -> T.Generator[T.Any, T.Any, (_coconut.typing.Tuple[int, int, int])]:  #360 (line in Coconut source)
        a = yield (list)(range(1, n))  #361 (line in Coconut source)
        b = yield (list)(range(a, n))  #362 (line in Coconut source)
        c = yield (list)(range(b, n))  #363 (line in Coconut source)
        yield guard(a**2 + b**2 == c**2)  #364 (line in Coconut source)
        return (a, b, c)  #365 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(pythagorean, None, {"int": lambda: int, "T": lambda: T, "_coconut": lambda: _coconut})  #359 (line in Coconut source)


    assert pythagorean(14) == [(3, 4, 5), (5, 12, 13), (6, 8, 10)]  #367 (line in Coconut source)

    @do  #369 (line in Coconut source)
    def no_binds() -> T.Generator[T.Any, T.Any, int]:  #370 (line in Coconut source)
        return 1  #371 (line in Coconut source)
        yield  #372 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(no_binds, None, {"T": lambda: T, "int": lambda: int})  #369 (line in Coconut source)


    assert no_binds() == pure(1)  #374 (line in Coconut source)
    assert (asTypeOf)(no_binds(), [0,]) == [1,]  #375 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_do)  #331 (line in Coconut source)


def test_Alternative() -> None:  #378 (line in Coconut source)
    assert (_coconut_op_U3c_U7c_U3e)(nothing, Just(1)) == Just(1)  #379 (line in Coconut source)
    assert (_coconut_op_U3c_U7c_U3e)(Just(2), Just(1)) == Just(2)  #380 (line in Coconut source)
    assert (_coconut_op_U3c_U7c_U3e)([1,], [2,]) == [1, 2]  #381 (line in Coconut source)
    assert (_coconut_op_U3c_U7c_U3e)(Left(1), Right(2)) == Right(2)  #382 (line in Coconut source)
    assert (_coconut_op_U3c_U7c_U3e)(empty, Just(1)) == Just(1)  #383 (line in Coconut source)
    assert (_coconut_op_U3c_U7c_U3e)(Just(1), empty) == Just(1)  #384 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_Alternative)  #378 (line in Coconut source)


def test_Foldable() -> None:  #387 (line in Coconut source)
    assert sequence_([[1,], [2,], [3,]]) == [(),]  #388 (line in Coconut source)
    assert sequence_([[1,], [], [3,]]) == []  #389 (line in Coconut source)
    assert sequence_([Just(1), Just(2), Just(3)]) == Just(())  #390 (line in Coconut source)
    assert sequence_([Just(1), nothing, Just(3)]) == nothing  #391 (line in Coconut source)
    assert sequence_([Right(1), Right(2), Right(3)]) == Right(())  #392 (line in Coconut source)
    assert sequence_([Right(1), Left(2), Right(3)]) == Left(2)  #393 (line in Coconut source)
    assert mapM_(Just, [1, 2, 3]) == Just(())  #394 (line in Coconut source)
    assert foldMap(lambda x: [x, x], [[1,], [2, 3]]) == [[1,], [1,], [2, 3], [2, 3]]  #395 (line in Coconut source)
    assert foldMap(lambda x: [x,], Just(1)) == [1,]  #396 (line in Coconut source)
    assert foldr((_coconut.operator.pow), 2, [1, 2, 3]) == 1  #397 (line in Coconut source)
    assert foldl((_coconut.operator.pow), 2, [1, 2, 3]) == 64  #398 (line in Coconut source)
    assert (list)(foldr(cons, [], [2, 3, 4])) == [2, 3, 4]  #399 (line in Coconut source)
    assert (list)(foldl(flip(cons), [], [2, 3, 4])) == [4, 3, 2]  #400 (line in Coconut source)
    assert foldr1((_coconut_minus), [10, 4, 3]) == 9  #401 (line in Coconut source)
    assert foldl1((_coconut_minus), [10, 4, 3]) == 3  #402 (line in Coconut source)
    assert null([])  #403 (line in Coconut source)
    assert not null([1,])  #404 (line in Coconut source)
    assert null(nothing)  #405 (line in Coconut source)
    assert not null(Just(1))  #406 (line in Coconut source)
    assert null(Left(1))  #407 (line in Coconut source)
    assert null(iter(()))  #408 (line in Coconut source)
    assert length([]) == 0  #409 (line in Coconut source)
    assert length([1, 2, 3]) == 3  #410 (line in Coconut source)
    assert length(Just(1)) == 1  #411 (line in Coconut source)
    assert length(Left(1)) == 0  #412 (line in Coconut source)
    assert length({1: "a", 2: "b"}) == 2  #413 (line in Coconut source)
    assert length((x for x in range(5))) == 5  #414 (line in Coconut source)
    assert (elem)(1, [1, 2, 3])  #415 (line in Coconut source)
    assert not ((elem)(1, [2, 3]))  #416 (line in Coconut source)
    assert (elem)(1, Just(1))  #417 (line in Coconut source)
    assert (elem)("a", {1: "a"})  #418 (line in Coconut source)
    assert maximum([1, 2, 3]) == 3  #419 (line in Coconut source)
    assert minimum([1, 2, 3]) == 1  #420 (line in Coconut source)
    assert sum([2, 3, 4]) == 9  #421 (line in Coconut source)
    assert product([2, 3, 4]) == 24  #422 (line in Coconut source)
    assert sum(Just(3)) == 3  #423 (line in Coconut source)
    assert product([]) == 1  #424 (line in Coconut source)
    assert (list)(toList(Just(1))) == [1,]  #425 (line in Coconut source)
    assert (list)(toList(Right(1))) == [1,]  #426 (line in Coconut source)
    assert (list)(toList(Left(1))) == []  #427 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_Foldable)  #387 (line in Coconut source)


@pytest.mark.parametrize("_sequence", [sequenceA, sequence])  #430 (line in Coconut source)
def test_sequence(_sequence: T.Any) -> None:  #431 (line in Coconut source)
    assert _sequence([Just(1), nothing, Just(3)]) == nothing  #432 (line in Coconut source)
    assert _sequence([Right(1), Right(2), Left(3), Right(4)]) == Left(3)  #433 (line in Coconut source)
    assert _sequence([[1, 2, 3], [], [4,], [5, 6]]) == []  #434 (line in Coconut source)
    assert _sequence([Just(1), Just(2), Just(3)]) == Just([1, 2, 3])  #435 (line in Coconut source)
    assert _sequence((Just(1), Just(2))) == Just((1, 2))  #436 (line in Coconut source)
    assert _sequence([Right(1), Right(2), Right(3)]) == Right([1, 2, 3])  #437 (line in Coconut source)
    assert _sequence([[1, 2], [3,]]) == [[1, 3], [2, 3]]  #438 (line in Coconut source)
    assert _sequence(Just([1, 2])) == [Just(1), Just(2)]  #439 (line in Coconut source)
    assert (asTypeOf)(_sequence(nothing), []) == [nothing,]  #440 (line in Coconut source)
    assert _sequence({"a": Just(1), "b": Just(2)}) == Just({"a": 1, "b": 2})  #441 (line in Coconut source)
    assert (asTypeOf)(_sequence([]), Just(None)) == Just([])  #442 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_sequence)  #430 (line in Coconut source)


@pytest.mark.parametrize("_traverse", [traverse, mapM])  #445 (line in Coconut source)
def test_traverse(_traverse: T.Any) -> None:  #446 (line in Coconut source)
    assert _traverse(lambda x: [x,], [1, 2, 3]) == [[1, 2, 3],]  #447 (line in Coconut source)
    assert _traverse(Just, [Just(1), nothing, Just(2)]) == Just([Just(1), nothing, Just(2)])  #448 (line in Coconut source)
    assert _traverse(lambda x: Just(x) if x > 0 else nothing, [1, 2]) == Just([1, 2])  #449 (line in Coconut source)
    assert _traverse(lambda x: Just(x) if x > 0 else nothing, [1, 0]) == nothing  #450 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_traverse)  #445 (line in Coconut source)


def test_Miscellaneous_functions() -> None:  #453 (line in Coconut source)
    assert id(10) == 10  #454 (line in Coconut source)
    assert const(10)(5) == 10  #455 (line in Coconut source)
    def _coconut_lambda_1(x: int):  #456 (line in Coconut source)
        return x + 1  #456 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_1, None, {"int": lambda: int})  #456 (line in Coconut source)



    assert ((dot)(abs, (_coconut_lambda_1)))(-3) == 2  #456 (line in Coconut source)
    assert flip((_coconut_minus))(10, 5) == -5  #457 (line in Coconut source)
    assert (apply)(abs, -2) == 2 == (_coconut_op_U24_U24)(abs, -2)  #458 (line in Coconut source)
    assert of((_coconut.operator.truediv), 6)(2) == 3  #459 (line in Coconut source)
    assert of(lambda x, y, z: (x, y, z), 1, 2)(3) == (1, 2, 3)  #460 (line in Coconut source)
    assert until(lambda x: x < 0, _coconut_partial(subtract, 1), 10) == -1  #461 (line in Coconut source)
    assert until(lambda x: x > 10**5, (_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())), 0) == 10**5 + 1  #462 (line in Coconut source)
    assert asTypeOf(5, 10) == 5  #463 (line in Coconut source)
    assert asTypeOf(pure([]), nothing) == Just([])  #464 (line in Coconut source)
    assert asTypeOf(fail("herp"), Right(1)) == Left("herp")  #465 (line in Coconut source)
    assert asTypeOf(mempty, Just([])) == nothing  #466 (line in Coconut source)

    class Test(_coconut.collections.namedtuple("Test", ('x',))):  #468 (line in Coconut source)
        __slots__ = ()  #468 (line in Coconut source)
        _coconut_is_data = True  #468 (line in Coconut source)
        __match_args__ = ('x',)  #468 (line in Coconut source)
        def __add__(self, other): return _coconut.NotImplemented  #468 (line in Coconut source)
        def __mul__(self, other): return _coconut.NotImplemented  #468 (line in Coconut source)
        def __rmul__(self, other): return _coconut.NotImplemented  #468 (line in Coconut source)
        __ne__ = _coconut.object.__ne__  #468 (line in Coconut source)
        def __eq__(self, other):  #468 (line in Coconut source)
            return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #468 (line in Coconut source)
        def __hash__(self):  #468 (line in Coconut source)
            return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #468 (line in Coconut source)
        if not TYPE_CHECKING:  #468 (line in Coconut source)
            _make = _coconut.classmethod(_coconut.data_fields_make)  #468 (line in Coconut source)
            _replace = _coconut.data_fields_replace  #468 (line in Coconut source)
            _asdict = _coconut.data_fields_asdict  #468 (line in Coconut source)
            __repr__ = _coconut.data_fields_repr  #468 (line in Coconut source)
            if _coconut.namedtuple_fields_use_overrides: (x,) = _coconut.data_field_getters(1)  #468 (line in Coconut source)
            __reduce__ = _coconut_data_reduce  #468 (line in Coconut source)

        @staticmethod  #469 (line in Coconut source)
        @_coconut_tco  #470 (line in Coconut source)
        def __mempty__() -> T.Any:  #470 (line in Coconut source)
            return _coconut_tail_call_of(pure)(0)  #470 (line in Coconut source)


        @staticmethod  #472 (line in Coconut source)
        @_coconut_tco  #473 (line in Coconut source)
        def __pure__(x: T.Any) -> Test:  #473 (line in Coconut source)
            return _coconut_tail_call_of(Test)(x)  #473 (line in Coconut source)


    assert (asTypeOf)(mempty, Test(1)) == Test(0)  #475 (line in Coconut source)
    errs = [raised(lambda: raise_error("derp")) for raise_error in [error, errorWithoutStackTrace]]  #476 (line in Coconut source)
    assert and_(((isinstance)(err, ErrorCall) and str(err) == "derp" for err in errs)), errs  #477 (line in Coconut source)
    try:  #478 (line in Coconut source)
        undefined + 1  # pyright: ignore  #479 (line in Coconut source)
    except ErrorCall:  #480 (line in Coconut source)
        pass  #481 (line in Coconut source)
    except TypeError:  #482 (line in Coconut source)
        pass  #483 (line in Coconut source)
    else:  #484 (line in Coconut source)
        assert False  #485 (line in Coconut source)
    try:  #486 (line in Coconut source)
        bool(undefined)  #487 (line in Coconut source)
    except ErrorCall:  #488 (line in Coconut source)
        pass  #489 (line in Coconut source)
    else:  #490 (line in Coconut source)
        assert False  #491 (line in Coconut source)
    assert repr(undefined) == "undefined"  #492 (line in Coconut source)
    assert seq(1, 2) == 2  #493 (line in Coconut source)
    assert (cbv)(abs, -2) == 2  #494 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_Miscellaneous_functions)  #453 (line in Coconut source)


def test_currying() -> None:  #497 (line in Coconut source)
    assert curried((_coconut.operator.add))(1)(2) == 3 == curried((_coconut.operator.add))(1, 2)  #498 (line in Coconut source)
    add3 = curried(lambda x, y, z: x + y + z)  #499 (line in Coconut source)
    assert add3(1)(2)(3) == add3(1, 2)(3) == add3(1)(2, 3) == add3(1, 2, 3) == 6  #500 (line in Coconut source)
    assert uncurried(curried((_coconut.operator.add)))(1, 2) == 3  #501 (line in Coconut source)
    assert uncurried(lambda x: lambda y: x - y)(3, 2) == 1  #502 (line in Coconut source)
    assert of(lambda x: lambda y: x * y, 2, 3) == 6  #503 (line in Coconut source)
    assert of(lambda x, y=1: x + y, 1, y=2) == 3  #504 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_currying)  #497 (line in Coconut source)


def test_List_operations() -> None:  #507 (line in Coconut source)
    assert (list)(cons(1, [2, 3])) == [1, 2, 3]  #508 (line in Coconut source)
    assert (list)(map(_coconut_partial((_coconut.operator.add), 1), [1, 2, 3])) == [2, 3, 4]  #509 (line in Coconut source)
    assert (list)((_coconut_op_U2b_U2b)([1, 2], [3, 4])) == [1, 2, 3, 4]  #510 (line in Coconut source)
    assert (_coconut_op_U2b_U2b)("ab", "cd") == "abcd"  #511 (line in Coconut source)
    assert (list)(filter(lambda x: x > 1, [1, 2, 3])) == [2, 3]  #512 (line in Coconut source)
    assert filter(((lambda _coconut_obj: _coconut_obj.isupper()) if TYPE_CHECKING else _coconut.operator.methodcaller("isupper")), "aBcD") == "BD"  #513 (line in Coconut source)
    assert head([1, 2, 3]) == 1  #514 (line in Coconut source)
    assert last([1, 2, 3]) == 3  #515 (line in Coconut source)
    assert tail([1, 2, 3]) == [2, 3]  #516 (line in Coconut source)
    assert init([1, 2, 3]) == [1, 2]  #517 (line in Coconut source)
    assert (_coconut_op_U21_U21)([1, 2, 3], 1) == 2 == (at)(_coconut_reiterable(_coconut_func() for _coconut_func in (lambda: 1, lambda: 2, lambda: 3)), 1)  #518 (line in Coconut source)
    assert reverse([1, 2, 3]) == [3, 2, 1]  #519 (line in Coconut source)
    assert reverse("abc") == "cba"  #520 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_List_operations)  #507 (line in Coconut source)


def test_Special_folds() -> None:  #523 (line in Coconut source)
    assert and_([True, True])  #524 (line in Coconut source)
    assert or_([False, True])  #525 (line in Coconut source)
    assert any(_coconut_partial((_coconut.operator.eq), 2), [1, 2, 3])  #526 (line in Coconut source)
    assert not all(_coconut_partial((_coconut.operator.eq), 2), [1, 2, 3])  #527 (line in Coconut source)
    assert (list)(concat([])) == []  #528 (line in Coconut source)
    assert (list)(concat([[],])) == []  #529 (line in Coconut source)
    assert (list)(concat([[1,], [2, 3]])) == [1, 2, 3]  #530 (line in Coconut source)
    assert (list)(concatMap(lambda x: [x, x], [1, 2])) == [1, 1, 2, 2]  #531 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_Special_folds)  #523 (line in Coconut source)


def test_Scans() -> None:  #534 (line in Coconut source)
    assert (list)(scanl((_coconut.operator.add), 0, [1, 2, 3])) == [0, 1, 3, 6]  #535 (line in Coconut source)
    assert (list)(scanl1((_coconut.operator.add), [1, 2, 3])) == [1, 3, 6]  #536 (line in Coconut source)
    assert (list)(scanr((_coconut.operator.add), 0, [1, 2, 3])) == [6, 5, 3, 0]  #537 (line in Coconut source)
    assert (list)(scanr1((_coconut.operator.add), [1, 2, 3])) == [6, 5, 3]  #538 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_Scans)  #534 (line in Coconut source)


def test_Infinite_lists() -> None:  #541 (line in Coconut source)
    assert (list)((take)(3, iterate(_coconut_partial(subtract, 1), 3))) == [3, 2, 1]  #542 (line in Coconut source)
    assert (list)(_coconut_iter_getitem(repeat(1), _coconut.slice(None, 3))) == [1, 1, 1] == replicate(3, 1)  #543 (line in Coconut source)
    assert (list)(_coconut_iter_getitem(cycle([1, 2]), _coconut.slice(None, 4))) == [1, 2, 1, 2]  #544 (line in Coconut source)
    assert (list)(take(5, (map)(lambda x: x * x, enumFrom(1)))) == [1, 4, 9, 16, 25]  #545 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_Infinite_lists)  #541 (line in Coconut source)


def test_Sublists() -> None:  #548 (line in Coconut source)
    assert take(2, [1, 2, 3]) == [1, 2]  #549 (line in Coconut source)
    assert drop(2, [1, 2, 3]) == [3,]  #550 (line in Coconut source)
    assert take(-1, [1,]) == []  #551 (line in Coconut source)
    assert (fmap)(list, splitAt(2, [1, 2, 3, 4])) == ([1, 2], [3, 4])  #552 (line in Coconut source)
    assert (list)(takeWhile(lambda x: x < 2, [0, 1, 2, 3])) == [0, 1]  #553 (line in Coconut source)
    assert (list)(dropWhile(lambda x: x < 2, [0, 1, 2, 3])) == [2, 3]  #554 (line in Coconut source)
    assert span(lambda x: x < 2, [0, 1, 2, 3]) == ([0, 1], [2, 3])  #555 (line in Coconut source)
    assert break_(lambda x: x > 2, [1, 2, 3]) == ([1, 2], [3,])  #556 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_Sublists)  #548 (line in Coconut source)


def test_Searching_lists() -> None:  #559 (line in Coconut source)
    assert (notElem)(10, [1, 2, 3])  #560 (line in Coconut source)
    assert lookup("b", [("a", 1), ("b", 2), ("c", 3)]) == Just(2)  #561 (line in Coconut source)
    assert lookup("b", [("a", 1),]) == nothing  #562 (line in Coconut source)
    assert lookup("a", []) == nothing  #563 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_Searching_lists)  #559 (line in Coconut source)


def test_Zipping_and_unzipping_lists() -> None:  #566 (line in Coconut source)
    assert (list)(zip([1, 2], [3, 4])) == [(1, 3), (2, 4)]  #567 (line in Coconut source)
    assert unzip([(1, 3), (2, 4)]) == ([1, 2], [3, 4])  #568 (line in Coconut source)
    assert (list)(zip3([1, 2], [3, 4], [5, 6])) == [(1, 3, 5), (2, 4, 6)]  #569 (line in Coconut source)
    assert unzip3([(1, 3, 5), (2, 4, 6)]) == ([1, 2], [3, 4], [5, 6])  #570 (line in Coconut source)
    assert (list)(zipWith((_coconut.operator.add), [1, 2], [10, 20])) == [11, 22]  #571 (line in Coconut source)
    assert (list)(zipWith3(lambda x, y, z: x + y + z, [1, 2], [10, 20], [100, 200])) == [111, 222]  #572 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_Zipping_and_unzipping_lists)  #566 (line in Coconut source)


def test_Functions_on_strings() -> None:  #575 (line in Coconut source)
    assert lines("\nabc\ndef\n") == ["", "abc", "def"]  #576 (line in Coconut source)
    assert lines("") == []  #577 (line in Coconut source)
    assert lines("a\n\nb") == ["a", "", "b"]  #578 (line in Coconut source)
    assert words(" abc def ") == ["abc", "def"]  #579 (line in Coconut source)
    assert unlines(["abc", "def"]) == "abc\ndef\n"  #580 (line in Coconut source)
    assert unlines(["abc",]) == "abc\n"  #581 (line in Coconut source)
    assert unlines([]) == ""  #582 (line in Coconut source)
    assert unwords(["abc", "def"]) == "abc def"  #583 (line in Coconut source)
    assert unwords(["abc",]) == "abc"  #584 (line in Coconut source)
    assert unwords([]) == ""  #585 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_Functions_on_strings)  #575 (line in Coconut source)


def test_Show() -> None:  #588 (line in Coconut source)
    assert show(1) == "1"  #589 (line in Coconut source)
    assert show("abc") == '"abc"'  #590 (line in Coconut source)
    assert show('a"b\n') == '"a\\"b\\n"'  #591 (line in Coconut source)
    assert show(Just(-1)) == "Just (-1)"  #592 (line in Coconut source)
    assert show(Just(Just([1, 2]))) == "Just (Just [1,2])"  #593 (line in Coconut source)
    assert show(Left((1, "a"))) == 'Left (1,"a")'  #594 (line in Coconut source)
    assert show(nothing) == "Nothing"  #595 (line in Coconut source)
    assert show([lt, eq, gt]) == "[LT,EQ,GT]"  #596 (line in Coconut source)
    assert show(True) == "True"  #597 (line in Coconut source)
    assert show(None) == "()" == show(())  #598 (line in Coconut source)
    assert show((over)(1, 3)) == "1 % 3"  #599 (line in Coconut source)
    assert show(Just((over)(-1, 3))) == "Just ((-1) % 3)"  #600 (line in Coconut source)
    assert show(0.1) == "0.1"  #601 (line in Coconut source)
    assert show(0.01) == "1.0e-2"  #602 (line in Coconut source)
    assert show(1e7) == "1.0e7"  #603 (line in Coconut source)
    assert show(1234567.0) == "1234567.0"  #604 (line in Coconut source)
    assert show(-1.5) == "-1.5"  #605 (line in Coconut source)
    assert show(float("inf")) == "Infinity"  #606 (line in Coconut source)
    assert show({1: "a"}) == 'fromList [(1,"a")]'  #607 (line in Coconut source)
    assert show("\xe9" + "1") == '"\\233\\&1"'  #608 (line in Coconut source)
    assert show(pure(1)) == "pure 1"  #609 (line in Coconut source)
    assert shows(3)("abc") == "3abc"  #610 (line in Coconut source)
    assert showList([1,])("abc") == "[1]abc"  #611 (line in Coconut source)
    assert showList(_coconut_reiterable(_coconut_func() for _coconut_func in (lambda: 1, lambda: 2)))("") == "[1,2]"  #612 (line in Coconut source)
    assert showString("abc")("def") == "abcdef"  #613 (line in Coconut source)
    assert showChar("a")("bcd") == "abcd"  #614 (line in Coconut source)
    assert showParen(True, showString("abc"))("def") == "(abc)def"  #615 (line in Coconut source)
    assert showParen(False, showString("abc"))("def") == "abcdef"  #616 (line in Coconut source)
    assert showsPrec(11, -5)("") == "(-5)"  #617 (line in Coconut source)

    class P(_coconut.collections.namedtuple("P", ('x', 'y'))):  #619 (line in Coconut source)
        __slots__ = ()  #619 (line in Coconut source)
        _coconut_is_data = True  #619 (line in Coconut source)
        __match_args__ = ('x', 'y')  #619 (line in Coconut source)
        def __add__(self, other): return _coconut.NotImplemented  #619 (line in Coconut source)
        def __mul__(self, other): return _coconut.NotImplemented  #619 (line in Coconut source)
        def __rmul__(self, other): return _coconut.NotImplemented  #619 (line in Coconut source)
        __ne__ = _coconut.object.__ne__  #619 (line in Coconut source)
        def __eq__(self, other):  #619 (line in Coconut source)
            return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #619 (line in Coconut source)
        def __hash__(self):  #619 (line in Coconut source)
            return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #619 (line in Coconut source)
        if not TYPE_CHECKING:  #619 (line in Coconut source)
            _make = _coconut.classmethod(_coconut.data_fields_make)  #619 (line in Coconut source)
            _replace = _coconut.data_fields_replace  #619 (line in Coconut source)
            _asdict = _coconut.data_fields_asdict  #619 (line in Coconut source)
            __repr__ = _coconut.data_fields_repr  #619 (line in Coconut source)
            if _coconut.namedtuple_fields_use_overrides: (x, y,) = _coconut.data_field_getters(2)  #619 (line in Coconut source)
            __reduce__ = _coconut_data_reduce  #619 (line in Coconut source)

        def __show__(self) -> str:  #620 (line in Coconut source)
            return "P!"  #620 (line in Coconut source)


    assert show(Just(P(1, 2))) == "Just P!"  #622 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_Show)  #588 (line in Coconut source)


def test_Read() -> None:  #625 (line in Coconut source)
    assert read("[]") == []  #626 (line in Coconut source)
    assert read("10") == 10  #627 (line in Coconut source)
    assert read("-10") == -10  #628 (line in Coconut source)
    assert read(' "abc" ') == "abc"  #629 (line in Coconut source)
    assert read("Just (-1)") == Just(-1)  #630 (line in Coconut source)
    assert read("[Left 1,Right (Just LT)]") == [Left(1), Right(Just(lt))]  #631 (line in Coconut source)
    assert read("(1,True,'x')") == (1, True, "x")  #632 (line in Coconut source)
    assert read("1 % 3") == (over)(1, 3)  #633 (line in Coconut source)
    assert read("1", float) == 1.0  #634 (line in Coconut source)
    assert read("1.5e3") == 1500.0  #635 (line in Coconut source)
    xs = [Just([1, 2]), (nothing, "a\nb"), [lt, gt], Left((over)(-1, 2)), 1.0e-2, {1: (2, 3)}]  #636 (line in Coconut source)
    assert [read(show(x)) for x in xs] == xs  #637 (line in Coconut source)
    bads = ["Just", "[1,", "Foo 1", "1 2"]  #638 (line in Coconut source)
    assert [(isinstance)(raised(lambda: read(bad)), ValueError) for bad in bads] == [True,] * len(bads)  #639 (line in Coconut source)
    try:  #640 (line in Coconut source)
        read("1", str)  #641 (line in Coconut source)
    except ValueError:  #642 (line in Coconut source)
        pass  #643 (line in Coconut source)
    else:  #644 (line in Coconut source)
        assert False  #645 (line in Coconut source)
    assert reads("1 rest") == [(1, " rest"),]  #646 (line in Coconut source)
    assert lex(" hello world") == [("hello", " world"),]  #647 (line in Coconut source)
    assert lex("<= 1") == [("<=", " 1"),]  #648 (line in Coconut source)
    assert lex("") == [("", ""),]  #649 (line in Coconut source)
    assert lex("12.5e-3 x") == [("12.5e-3", " x"),]  #650 (line in Coconut source)
    assert lex("'a' b") == [("'a'", " b"),]  #651 (line in Coconut source)
    assert readParen(True, reads)("(1) x") == [(1, " x"),]  #652 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_Read)  #625 (line in Coconut source)


def test_IO() -> None:  #655 (line in Coconut source)
    assert unIO(pure(5)) == 5  #656 (line in Coconut source)
    assert unIO(mempty) == mempty  #657 (line in Coconut source)
    assert unIO(mappend(mempty, asIO(pure(gt)))) == gt  #658 (line in Coconut source)
    assert unIO((fmap)(_coconut_complex_partial(_coconut.operator.mul, {1: 2}, 2, ()), pure(5))) == 10  #659 (line in Coconut source)
    try:  #660 (line in Coconut source)
        unIO(fail("herp"))  #661 (line in Coconut source)
    except IOError as err:  #662 (line in Coconut source)
        assert str(err) == "herp"  #663 (line in Coconut source)
    else:  #664 (line in Coconut source)
        assert False, "expected error"  #665 (line in Coconut source)
    assert 6 == unIO((_coconut_op_U3e_U3e_U3e_U3d)(pure(5), (lambda x: pure(x + 1))))  #666 (line in Coconut source)
    @_coconut_partial(do, [asIO(pure(1)), pure(2)])  #667 (line in Coconut source)
    @_coconut_tco  #668 (line in Coconut source)
    def three(x1: int, x2: int) -> T.Any:  #668 (line in Coconut source)
        return _coconut_tail_call_of(pure)(x1 + x2)  #668 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(three, None, {"int": lambda: int, "T": lambda: T})  #667 (line in Coconut source)


    assert unIO(three) == 3  #669 (line in Coconut source)
# IO is stack-safe
    assert unIO(mapM_(pure, range(10**5))) == ()  #671 (line in Coconut source)
    assert unIO(foldl(lambda acc, x: (_coconut_op_U3e_U3e_U3e_U3d)(acc, (lambda y: pure(x + y))), pure(0), range(10**4))) == sum(range(10**4))  #672 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_IO)  #655 (line in Coconut source)


def test_IO_output(capsys: T.Any) -> None:  #675 (line in Coconut source)
    unIO((_coconut_op_U3e_U3e_U3e)((_coconut_op_U3e_U3e_U3e)((_coconut_op_U3e_U3e_U3e)(putStrLn("hello"), putStr("a")), print(Just("b"))), mapM_(print, [1, 2])))  #676 (line in Coconut source)
    assert capsys.readouterr().out == 'hello\naJust "b"\n1\n2\n'  #677 (line in Coconut source)

    @runIO  #679 (line in Coconut source)
    @do  #680 (line in Coconut source)
    def main() -> T.Generator[T.Any, T.Any, int]:  #681 (line in Coconut source)
        yield putStrLn("start")  #682 (line in Coconut source)
        x = yield pure(1)  #683 (line in Coconut source)
        yield print(x)  #684 (line in Coconut source)
        return x + 1  #685 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(main, None, {"T": lambda: T, "int": lambda: int})  #679 (line in Coconut source)


    assert main() == 2  #687 (line in Coconut source)
    assert capsys.readouterr().out == "start\n1\n"  #688 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_IO_output)  #675 (line in Coconut source)


def test_files(tmp_path: T.Any) -> None:  #691 (line in Coconut source)
    path = str(tmp_path / "test.txt")  #692 (line in Coconut source)
    unIO((_coconut_op_U3e_U3e_U3e)(writeFile(path, "a\n"), appendFile(path, "b\n")))  #693 (line in Coconut source)
    assert unIO(readFile(path)) == "a\nb\n"  #694 (line in Coconut source)
    assert unIO((fmap)(lines, readFile(path))) == ["a", "b"]  #695 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_files)  #691 (line in Coconut source)


def test_Exception_handling() -> None:  #698 (line in Coconut source)
    try:  #699 (line in Coconut source)
        unIO(ioError(IOError("derp")))  #700 (line in Coconut source)
    except IOError as err:  #701 (line in Coconut source)
        assert str(err) == "derp"  #702 (line in Coconut source)
    else:  #703 (line in Coconut source)
        assert False, "expected error"  #704 (line in Coconut source)
    assert (isinstance)(userError("derp"), IOError)  #705 (line in Coconut source)
    assert str(userError("derp")) == "derp"  #706 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_Exception_handling)  #698 (line in Coconut source)


def test_function_monad() -> None:  #709 (line in Coconut source)
    assert liftA2((_coconut_comma_op), id, id)(1) == (1, 1) == lift((_coconut_comma_op))(ident, ident)(1)  #710 (line in Coconut source)
    assert ((fmap)((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())), (_coconut_complex_partial(_coconut.operator.mul, {1: 2}, 2, ()))))(3) == 7  #711 (line in Coconut source)
    assert pure(5)(10) == 5  #712 (line in Coconut source)
    assert ((ap)(_coconut_partial(_coconut_partial, (_coconut.operator.mul)), (_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ()))))(3) == 12 == (((_coconut_op_U3e_U3e_U3e_U3d)((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())), _coconut_partial(_coconut_partial, (_coconut.operator.mul)))))(3)  #713 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_function_monad)  #709 (line in Coconut source)


def test_deriving() -> None:  #716 (line in Coconut source)
    class _coconut_union_Color(_coconut.union_base):  #717 (line in Coconut source)
        __slots__ = ()  #717 (line in Coconut source)
        if TYPE_CHECKING:  #717 (line in Coconut source)
            __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Red], _coconut.typing.Type[Green], _coconut.typing.Type[Blue]], ...]]'  #717 (line in Coconut source)
            __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Color]]'  #717 (line in Coconut source)
        else:  #717 (line in Coconut source)
            _coconut_union_variants = ('Red', 'Green', 'Blue')  #717 (line in Coconut source)
    _coconut_union_Color.__name__ = _coconut_union_Color.__qualname__ = _coconut_py_str('Color')  #717 (line in Coconut source)
    class Red(_coconut_union_Color, _coconut.collections.namedtuple("Red", ()), _coconut.union_variant):  #718 (line in Coconut source)
        __slots__ = ()  #718 (line in Coconut source)
        _coconut_is_data = True  #718 (line in Coconut source)
        __match_args__ = ()  #718 (line in Coconut source)
        def __add__(self, other): return _coconut.NotImplemented  #718 (line in Coconut source)
        def __mul__(self, other): return _coconut.NotImplemented  #718 (line in Coconut source)
        def __rmul__(self, other): return _coconut.NotImplemented  #718 (line in Coconut source)
        __ne__ = _coconut.object.__ne__  #718 (line in Coconut source)
        def __eq__(self, other):  #718 (line in Coconut source)
            return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #718 (line in Coconut source)
        def __hash__(self):  #718 (line in Coconut source)
            return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #718 (line in Coconut source)
        if not TYPE_CHECKING:  #718 (line in Coconut source)
            _make = _coconut.classmethod(_coconut.data_fields_make)  #718 (line in Coconut source)
            _replace = _coconut.data_fields_replace  #718 (line in Coconut source)
            _asdict = _coconut.data_fields_asdict  #718 (line in Coconut source)
            __repr__ = _coconut.data_fields_repr  #718 (line in Coconut source)
            __reduce__ = _coconut_data_reduce  #718 (line in Coconut source)

    class Green(_coconut_union_Color, _coconut.collections.namedtuple("Green", ()), _coconut.union_variant):  #719 (line in Coconut source)
        __slots__ = ()  #719 (line in Coconut source)
        _coconut_is_data = True  #719 (line in Coconut source)
        __match_args__ = ()  #719 (line in Coconut source)
        def __add__(self, other): return _coconut.NotImplemented  #719 (line in Coconut source)
        def __mul__(self, other): return _coconut.NotImplemented  #719 (line in Coconut source)
        def __rmul__(self, other): return _coconut.NotImplemented  #719 (line in Coconut source)
        __ne__ = _coconut.object.__ne__  #719 (line in Coconut source)
        def __eq__(self, other):  #719 (line in Coconut source)
            return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #719 (line in Coconut source)
        def __hash__(self):  #719 (line in Coconut source)
            return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #719 (line in Coconut source)
        if not TYPE_CHECKING:  #719 (line in Coconut source)
            _make = _coconut.classmethod(_coconut.data_fields_make)  #719 (line in Coconut source)
            _replace = _coconut.data_fields_replace  #719 (line in Coconut source)
            _asdict = _coconut.data_fields_asdict  #719 (line in Coconut source)
            __repr__ = _coconut.data_fields_repr  #719 (line in Coconut source)
            __reduce__ = _coconut_data_reduce  #719 (line in Coconut source)

    class Blue(_coconut_union_Color, _coconut.collections.namedtuple("Blue", ()), _coconut.union_variant):  #720 (line in Coconut source)
        __slots__ = ()  #720 (line in Coconut source)
        _coconut_is_data = True  #720 (line in Coconut source)
        __match_args__ = ()  #720 (line in Coconut source)
        def __add__(self, other): return _coconut.NotImplemented  #720 (line in Coconut source)
        def __mul__(self, other): return _coconut.NotImplemented  #720 (line in Coconut source)
        def __rmul__(self, other): return _coconut.NotImplemented  #720 (line in Coconut source)
        __ne__ = _coconut.object.__ne__  #720 (line in Coconut source)
        def __eq__(self, other):  #720 (line in Coconut source)
            return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #720 (line in Coconut source)
        def __hash__(self):  #720 (line in Coconut source)
            return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #720 (line in Coconut source)
        if not TYPE_CHECKING:  #720 (line in Coconut source)
            _make = _coconut.classmethod(_coconut.data_fields_make)  #720 (line in Coconut source)
            _replace = _coconut.data_fields_replace  #720 (line in Coconut source)
            _asdict = _coconut.data_fields_asdict  #720 (line in Coconut source)
            __repr__ = _coconut.data_fields_repr  #720 (line in Coconut source)
            __reduce__ = _coconut_data_reduce  #720 (line in Coconut source)


    if TYPE_CHECKING:  #717 (line in Coconut source)
        Color = Red | Green | Blue  #717 (line in Coconut source)
    else:  #717 (line in Coconut source)
        _coconut_union_Color.__union_variants__ = (Red, Green, Blue)  #717 (line in Coconut source)
        _coconut_union_Color.__union__ = _coconut_union_Color  #717 (line in Coconut source)
        Color = _coconut_union_Color  #717 (line in Coconut source)

    deriving(Ord, Enum, Bounded, Read)(Color)  #722 (line in Coconut source)
    assert Red() < Green() < Blue()  #723 (line in Coconut source)
    assert minBound(Color) == Red()  #724 (line in Coconut source)
    assert maxBound(Green()) == Blue()  #725 (line in Coconut source)
    assert (list)(enumFrom(Green())) == [Green(), Blue()]  #726 (line in Coconut source)
    assert succ(Red()) == Green()  #727 (line in Coconut source)
    assert toEnum(2, Color) == Blue()  #728 (line in Coconut source)
    assert fromEnum(Blue()) == 2  #729 (line in Coconut source)
    assert read("[Red,Blue]") == [Red(), Blue()]  #730 (line in Coconut source)
    assert show(Green()) == "Green"  #731 (line in Coconut source)
    class Pt(_coconut.collections.namedtuple("Pt", ('x', 'y'))):  #732 (line in Coconut source)
        __slots__ = ()  #732 (line in Coconut source)
        _coconut_is_data = True  #732 (line in Coconut source)
        __match_args__ = ('x', 'y')  #732 (line in Coconut source)
        def __add__(self, other): return _coconut.NotImplemented  #732 (line in Coconut source)
        def __mul__(self, other): return _coconut.NotImplemented  #732 (line in Coconut source)
        def __rmul__(self, other): return _coconut.NotImplemented  #732 (line in Coconut source)
        __ne__ = _coconut.object.__ne__  #732 (line in Coconut source)
        def __eq__(self, other):  #732 (line in Coconut source)
            return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #732 (line in Coconut source)
        def __hash__(self):  #732 (line in Coconut source)
            return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #732 (line in Coconut source)
        if not TYPE_CHECKING:  #732 (line in Coconut source)
            _make = _coconut.classmethod(_coconut.data_fields_make)  #732 (line in Coconut source)
            _replace = _coconut.data_fields_replace  #732 (line in Coconut source)
            _asdict = _coconut.data_fields_asdict  #732 (line in Coconut source)
            __repr__ = _coconut.data_fields_repr  #732 (line in Coconut source)
            if _coconut.namedtuple_fields_use_overrides: (x, y,) = _coconut.data_field_getters(2)  #732 (line in Coconut source)
            __reduce__ = _coconut_data_reduce  #732 (line in Coconut source)

    deriving("Read")(Pt)  #733 (line in Coconut source)
    assert read("Pt 1 (-2)") == Pt(1, -2)  #734 (line in Coconut source)
    try:  #735 (line in Coconut source)
        deriving("Functor")  #736 (line in Coconut source)
    except TypeError:  #737 (line in Coconut source)
        pass  #738 (line in Coconut source)
    else:  #739 (line in Coconut source)
        assert False  #740 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_deriving)  #716 (line in Coconut source)


def test_definesBind() -> None:  #743 (line in Coconut source)
    @definesBind  #744 (line in Coconut source)
    class FunctionMonad(_coconut.collections.namedtuple("FunctionMonad", ('func',))):  #745 (line in Coconut source)
        __slots__ = ()  #745 (line in Coconut source)
        _coconut_is_data = True  #745 (line in Coconut source)
        __match_args__ = ('func',)  #745 (line in Coconut source)
        def __add__(self, other): return _coconut.NotImplemented  #745 (line in Coconut source)
        def __mul__(self, other): return _coconut.NotImplemented  #745 (line in Coconut source)
        def __rmul__(self, other): return _coconut.NotImplemented  #745 (line in Coconut source)
        __ne__ = _coconut.object.__ne__  #745 (line in Coconut source)
        def __eq__(self, other):  #745 (line in Coconut source)
            return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #745 (line in Coconut source)
        def __hash__(self):  #745 (line in Coconut source)
            return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #745 (line in Coconut source)
        if not TYPE_CHECKING:  #745 (line in Coconut source)
            _make = _coconut.classmethod(_coconut.data_fields_make)  #745 (line in Coconut source)
            _replace = _coconut.data_fields_replace  #745 (line in Coconut source)
            _asdict = _coconut.data_fields_asdict  #745 (line in Coconut source)
            __repr__ = _coconut.data_fields_repr  #745 (line in Coconut source)
            if _coconut.namedtuple_fields_use_overrides: (func,) = _coconut.data_field_getters(1)  #745 (line in Coconut source)
            __reduce__ = _coconut_data_reduce  #745 (line in Coconut source)

        @staticmethod  #746 (line in Coconut source)
        @_coconut_tco  #747 (line in Coconut source)
        def __pure__(x: T.Any) -> FunctionMonad:  #747 (line in Coconut source)
            return _coconut_tail_call_of(FunctionMonad)(lambda e: x)  #748 (line in Coconut source)


        @_coconut_tco  #750 (line in Coconut source)
        def __bind__(self, f: T.Any) -> FunctionMonad:  #750 (line in Coconut source)
            return _coconut_tail_call_of(FunctionMonad)(lambda r: (((f)((self.func)(r))).func)(r))  #751 (line in Coconut source)


        @_coconut_tco  #753 (line in Coconut source)
        def __call__(self, *args: T.Any) -> T.Any:  #753 (line in Coconut source)
            return _coconut_tail_call_of(self.func)(*args)  #754 (line in Coconut source)


    assert 8 == ((fmap)(_coconut_partial((_coconut.operator.mul), 2), FunctionMonad(_coconut_partial((_coconut.operator.add), 1))))(3)  # type: ignore  #756 (line in Coconut source)
    assert 6 == ((join)(FunctionMonad(lambda x: FunctionMonad(lambda y: x + y))))(3)  #757 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_definesBind)  #743 (line in Coconut source)
