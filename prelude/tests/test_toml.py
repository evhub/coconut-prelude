#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x71f1856c

# Compiled with Coconut version 3.4.0-post_dev39
# This file was compiled from ../../prelude-source/tests/test_toml.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Tests of Toml, and of the packages in it."""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev39', '39', True)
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
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_SupportsLt, _coconut_SupportsLe, _coconut_SupportsGt, _coconut_SupportsGe, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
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



import datetime as dt  #3 (line in Coconut source)
import math  #4 (line in Coconut source)
import sys  #5 (line in Coconut source)
if TYPE_CHECKING:  #6 (line in Coconut source)
    import typing as T  #6 (line in Coconut source)
else:  #6 (line in Coconut source)
    try:  #6 (line in Coconut source)
        T = _coconut.typing  #6 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #6 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #6 (line in Coconut source)

import pytest  #8 (line in Coconut source)

from prelude import Just  #10 (line in Coconut source)
from prelude import Left  #10 (line in Coconut source)
from prelude import Maybe  #10 (line in Coconut source)
from prelude import Right  #10 (line in Coconut source)
from prelude import do  #10 (line in Coconut source)
from prelude import error  #10 (line in Coconut source)
from prelude import liftA2  #10 (line in Coconut source)
from prelude import nothing  #10 (line in Coconut source)
from prelude import unIO  #10 (line in Coconut source)
from prelude import _coconut_op_U3c_U7c_U3e  #10 (line in Coconut source)
from prelude.Data.Either import isLeft  #22 (line in Coconut source)
from prelude.Data.Monoid import All  #23 (line in Coconut source)
from prelude.Data.Monoid import Any  #23 (line in Coconut source)
from prelude.Data.Monoid import First  #23 (line in Coconut source)
from prelude.Data.Monoid import Last  #23 (line in Coconut source)
from prelude.Data.Monoid import Sum  #23 (line in Coconut source)
from prelude.Data.Time import Day  #24 (line in Coconut source)
from prelude.Data.Time import LocalTime  #24 (line in Coconut source)
from prelude.Data.Time import TimeOfDay  #24 (line in Coconut source)
from prelude.Data.Time import ZonedTime  #24 (line in Coconut source)
from prelude.Data.Time import toGregorian  #24 (line in Coconut source)
from prelude.Validation import Failure  #25 (line in Coconut source)
import prelude.Data.List.NonEmpty as NE  #26 (line in Coconut source)
from prelude import Toml  #27 (line in Coconut source)
from prelude.Toml.Type import Edsl  #28 (line in Coconut source)
from prelude.Toml.Type.PrefixTree import Branch  #29 (line in Coconut source)
from prelude.Toml.Type.PrefixTree import Leaf  #29 (line in Coconut source)
from prelude.Toml.Type.PrefixTree import differenceWith  #29 (line in Coconut source)
from prelude.Toml.Type.PrefixTree import fromList  #29 (line in Coconut source)
from prelude.Toml.Type.PrefixTree import lookup  #29 (line in Coconut source)
from prelude.Toml.Type.PrefixTree import single  #29 (line in Coconut source)
from prelude.Toml.Type.PrefixTree import toList  #29 (line in Coconut source)

from .helpers import raised  #39 (line in Coconut source)


@_coconut_tco  #42 (line in Coconut source)
def parsed(text: str) -> Toml.TOML:  #42 (line in Coconut source)
    _coconut_case_match_to_0 = Toml.parse(text)  #43 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #44 (line in Coconut source)
    if TYPE_CHECKING:  #44 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #44 (line in Coconut source)
        _coconut_match_set_name_toml = _coconut_sentinel  #44 (line in Coconut source)
        toml = _coconut_sentinel  #44 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Right):  #44 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, Right, 'Right', 1)  # type: _coconut_matched_fields  #44 (line in Coconut source)
        if _coconut_match_temp_0 is not None:  #44 (line in Coconut source)
            _coconut_match_set_name_toml = _coconut_match_temp_0[0]  #44 (line in Coconut source)
            _coconut_case_match_check_0 = True  #44 (line in Coconut source)
    if _coconut_case_match_check_0:  #44 (line in Coconut source)
        toml = _coconut_match_set_name_toml  #44 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #44 (line in Coconut source)
        return toml  #44 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #45 (line in Coconut source)
        if TYPE_CHECKING:  #45 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #45 (line in Coconut source)
            _coconut_match_set_name_e = _coconut_sentinel  #45 (line in Coconut source)
            e = _coconut_sentinel  #45 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Left):  #45 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_match_fields(_coconut_case_match_to_0, Left, 'Left', 1)  # type: _coconut_matched_fields  #45 (line in Coconut source)
            if _coconut_match_temp_1 is not None:  #45 (line in Coconut source)
                _coconut_match_set_name_e = _coconut_match_temp_1[0]  #45 (line in Coconut source)
                _coconut_case_match_check_0 = True  #45 (line in Coconut source)
        if _coconut_case_match_check_0:  #45 (line in Coconut source)
            e = _coconut_match_set_name_e  #45 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #45 (line in Coconut source)
            return _coconut_tail_call_of(error)(str(e.unTomlParseError))  #45 (line in Coconut source)


# What Python's parser says about the same documents:


    if _coconut_case_match_check_0 is False:  #43 (line in Coconut source)
        if TYPE_CHECKING:  #43 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #43 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Right, 1)[0] or Right) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Left, 1)[0] or Left):  #43 (line in Coconut source)
                _coconut.match_already_handled()  #43 (line in Coconut source)
            else:  #43 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_0)  #43 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #43 (line in Coconut source)

    raise _coconut_MatchError('match Toml.parse(text):', _coconut_case_match_to_0)  #43 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(parsed)  #42 (line in Coconut source)


if TYPE_CHECKING:  #51 (line in Coconut source)
    @_coconut_tco  #51 (line in Coconut source)
    def plain_value(v: Toml.Value) -> T.Any:  #51 (line in Coconut source)
        """What tomllib gives for this."""  #51 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, Toml.Array, 'Toml.Array', 1)  # type: _coconut_matched_fields  #54 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Toml.Day, 'Toml.Day', 1)  # type: _coconut_matched_fields  #55 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, Toml.Hours, 'Toml.Hours', 1)  # type: _coconut_matched_fields  #56 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, Toml.Local, 'Toml.Local', 1)  # type: _coconut_matched_fields  #57 (line in Coconut source)
        _coconut_case_fields_4 = _coconut_match_fields(None, LocalTime, 'LocalTime', 2)  # type: _coconut_matched_fields  #57 (line in Coconut source)
        _coconut_case_fields_5 = _coconut_match_fields(None, Toml.Zoned, 'Toml.Zoned', 1)  # type: _coconut_matched_fields  #60 (line in Coconut source)
        _coconut_case_fields_6 = _coconut_match_fields(None, ZonedTime, 'ZonedTime', 2)  # type: _coconut_matched_fields  #60 (line in Coconut source)
        _coconut_case_fields_7 = _coconut_match_fields(None, LocalTime, 'LocalTime', 2)  # type: _coconut_matched_fields  #60 (line in Coconut source)
        if _coconut.isinstance(v, Toml.Array):  #54 (line in Coconut source)
            vs = _coconut.fields_of(Toml.Array)(v)[0]  #54 (line in Coconut source)
            return [plain_value(v) for v in vs]  #54 (line in Coconut source)
        if _coconut.isinstance(v, Toml.Day):  #55 (line in Coconut source)
            _coconut_case_d_0 = _coconut.fields_of(Toml.Day)(v)[0]  #55 (line in Coconut source)
            return dt.date(*toGregorian(_coconut_case_d_0))  #55 (line in Coconut source)
        if _coconut.isinstance(v, Toml.Hours):  #56 (line in Coconut source)
            _coconut_case_t_0 = _coconut.fields_of(Toml.Hours)(v)[0]  #56 (line in Coconut source)
            return plain_time(_coconut_case_t_0)  #56 (line in Coconut source)
        if _coconut.isinstance(v, Toml.Local) and _coconut.bool():  #57 (line in Coconut source)
            _coconut_case_item_0 = _coconut.fields_of(Toml.Local)(v)[0]  #57 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, LocalTime)  #57 (line in Coconut source)
            _coconut_case_d_1 = _coconut.fields_of(LocalTime)(_coconut_case_item_0)[0]  #57 (line in Coconut source)
            _coconut_case_t_1 = _coconut.fields_of(LocalTime)(_coconut_case_item_0)[1]  #57 (line in Coconut source)
            return dt.datetime.combine(  #57 (line in Coconut source)
                dt.date(*toGregorian(_coconut_case_d_1)), plain_time(_coconut_case_t_1))  #58 (line in Coconut source)
        if _coconut.isinstance(v, Toml.Zoned) and _coconut.bool():  #60 (line in Coconut source)
            _coconut_case_item_1 = _coconut.fields_of(Toml.Zoned)(v)[0]  #60 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_1, ZonedTime)  #60 (line in Coconut source)
            _coconut_case_item_2 = _coconut.fields_of(ZonedTime)(_coconut_case_item_1)[0]  #60 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_2, LocalTime)  #60 (line in Coconut source)
            _coconut_case_d_2 = _coconut.fields_of(LocalTime)(_coconut_case_item_2)[0]  #60 (line in Coconut source)
            _coconut_case_t_2 = _coconut.fields_of(LocalTime)(_coconut_case_item_2)[1]  #60 (line in Coconut source)
            zone = _coconut.fields_of(ZonedTime)(_coconut_case_item_1)[1]  #60 (line in Coconut source)
            return dt.datetime.combine(  #61 (line in Coconut source)
                dt.date(*toGregorian(_coconut_case_d_2)),  #62 (line in Coconut source)
                plain_time(_coconut_case_t_2),  #63 (line in Coconut source)
                dt.timezone(dt.timedelta(minutes=zone.timeZoneMinutes)))  #64 (line in Coconut source)
        _coconut_case_v_0 = _coconut_sentinel  #66 (line in Coconut source)
        return _coconut_case_v_0.value  #66 (line in Coconut source)


else:  #51 (line in Coconut source)
    @_coconut_tco  #51 (line in Coconut source)
    @_coconut_match_params('0 v', {"v": 'Toml.Value', "return": 'T.Any'})  #52 (line in Coconut source)
    def plain_value(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #51 (line in Coconut source)
        """What tomllib gives for this."""  #51 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #51 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #51 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #51 (line in Coconut source)
        if not _coconut_match_check_0:  #54 (line in Coconut source)
            if _coconut_match_args_len == 1:  #54 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0]  #54 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, Toml.Array):  #54 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_2, Toml.Array, 'Toml.Array', 1)  # type: _coconut_matched_fields  #54 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #54 (line in Coconut source)
                        _coconut_match_set_name_vs = _coconut_match_temp_3[0]  #54 (line in Coconut source)
                        if not _coconut_match_kwargs:  #54 (line in Coconut source)
                            _coconut_match_check_0 = True  #54 (line in Coconut source)
            if _coconut_match_check_0:  #54 (line in Coconut source)
                vs = _coconut_match_set_name_vs  #54 (line in Coconut source)

                return [plain_value(v) for v in vs]  #54 (line in Coconut source)

        if not _coconut_match_check_0:  #55 (line in Coconut source)
            if _coconut_match_args_len == 1:  #55 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0]  #55 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_4, Toml.Day):  #55 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_fields(_coconut_match_temp_4, Toml.Day, 'Toml.Day', 1)  # type: _coconut_matched_fields  #55 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #55 (line in Coconut source)
                        _coconut_match_set_name_d = _coconut_match_temp_5[0]  #55 (line in Coconut source)
                        if not _coconut_match_kwargs:  #55 (line in Coconut source)
                            _coconut_match_check_0 = True  #55 (line in Coconut source)
            if _coconut_match_check_0:  #55 (line in Coconut source)
                d = _coconut_match_set_name_d  #55 (line in Coconut source)

                return _coconut_tail_call_of(dt.date)(*toGregorian(d))  #55 (line in Coconut source)

        if not _coconut_match_check_0:  #56 (line in Coconut source)
            if _coconut_match_args_len == 1:  #56 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0]  #56 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_6, Toml.Hours):  #56 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_fields(_coconut_match_temp_6, Toml.Hours, 'Toml.Hours', 1)  # type: _coconut_matched_fields  #56 (line in Coconut source)
                    if _coconut_match_temp_7 is not None:  #56 (line in Coconut source)
                        _coconut_match_set_name_t = _coconut_match_temp_7[0]  #56 (line in Coconut source)
                        if not _coconut_match_kwargs:  #56 (line in Coconut source)
                            _coconut_match_check_0 = True  #56 (line in Coconut source)
            if _coconut_match_check_0:  #56 (line in Coconut source)
                t = _coconut_match_set_name_t  #56 (line in Coconut source)

                return _coconut_tail_call_of(plain_time)(t)  #56 (line in Coconut source)

        if not _coconut_match_check_0:  #57 (line in Coconut source)
            if _coconut_match_args_len == 1:  #57 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0]  #57 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_8, Toml.Local):  #57 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_fields(_coconut_match_temp_8, Toml.Local, 'Toml.Local', 1)  # type: _coconut_matched_fields  #57 (line in Coconut source)
                    if _coconut_match_temp_9 is not None:  #57 (line in Coconut source)
                        _coconut_match_temp_10 = _coconut_match_temp_9[0]  #57 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_10, LocalTime):  #57 (line in Coconut source)
                            _coconut_match_temp_11 = _coconut_match_fields(_coconut_match_temp_10, LocalTime, 'LocalTime', 2)  # type: _coconut_matched_fields  #57 (line in Coconut source)
                            if _coconut_match_temp_11 is not None:  #57 (line in Coconut source)
                                _coconut_match_set_name_d = _coconut_match_temp_11[0]  #57 (line in Coconut source)
                                _coconut_match_set_name_t = _coconut_match_temp_11[1]  #57 (line in Coconut source)
                                if not _coconut_match_kwargs:  #57 (line in Coconut source)
                                    _coconut_match_check_0 = True  #57 (line in Coconut source)
            if _coconut_match_check_0:  #57 (line in Coconut source)
                d = _coconut_match_set_name_d  #57 (line in Coconut source)
                t = _coconut_match_set_name_t  #57 (line in Coconut source)

                return _coconut_tail_call_of(dt.datetime.combine)(  #57 (line in Coconut source)
                    dt.date(*toGregorian(d)), plain_time(t))  #58 (line in Coconut source)

        if not _coconut_match_check_0:  #60 (line in Coconut source)
            if _coconut_match_args_len == 1:  #60 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[0]  #60 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_12, Toml.Zoned):  #60 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_fields(_coconut_match_temp_12, Toml.Zoned, 'Toml.Zoned', 1)  # type: _coconut_matched_fields  #60 (line in Coconut source)
                    if _coconut_match_temp_13 is not None:  #60 (line in Coconut source)
                        _coconut_match_temp_14 = _coconut_match_temp_13[0]  #60 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_14, ZonedTime):  #60 (line in Coconut source)
                            _coconut_match_temp_15 = _coconut_match_fields(_coconut_match_temp_14, ZonedTime, 'ZonedTime', 2)  # type: _coconut_matched_fields  #60 (line in Coconut source)
                            if _coconut_match_temp_15 is not None:  #60 (line in Coconut source)
                                _coconut_match_temp_16 = _coconut_match_temp_15[0]  #60 (line in Coconut source)
                                _coconut_match_set_name_zone = _coconut_match_temp_15[1]  #60 (line in Coconut source)
                                if _coconut.isinstance(_coconut_match_temp_16, LocalTime):  #60 (line in Coconut source)
                                    _coconut_match_temp_17 = _coconut_match_fields(_coconut_match_temp_16, LocalTime, 'LocalTime', 2)  # type: _coconut_matched_fields  #60 (line in Coconut source)
                                    if _coconut_match_temp_17 is not None:  #60 (line in Coconut source)
                                        _coconut_match_set_name_d = _coconut_match_temp_17[0]  #60 (line in Coconut source)
                                        _coconut_match_set_name_t = _coconut_match_temp_17[1]  #60 (line in Coconut source)
                                        if not _coconut_match_kwargs:  #60 (line in Coconut source)
                                            _coconut_match_check_0 = True  #60 (line in Coconut source)
            if _coconut_match_check_0:  #60 (line in Coconut source)
                d = _coconut_match_set_name_d  #60 (line in Coconut source)
                t = _coconut_match_set_name_t  #60 (line in Coconut source)
                zone = _coconut_match_set_name_zone  #60 (line in Coconut source)

                return _coconut_tail_call_of(dt.datetime.combine)(  #61 (line in Coconut source)
                    dt.date(*toGregorian(d)),  #62 (line in Coconut source)
                    plain_time(t),  #63 (line in Coconut source)
                    dt.timezone(dt.timedelta(minutes=zone.timeZoneMinutes)))  #64 (line in Coconut source)

        if not _coconut_match_check_0:  #66 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("v" in _coconut_match_kwargs)):  #66 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("v")  #66 (line in Coconut source)
                _coconut_match_set_name_v = _coconut_match_temp_18  #66 (line in Coconut source)
                if not _coconut_match_kwargs:  #66 (line in Coconut source)
                    _coconut_match_check_0 = True  #66 (line in Coconut source)
            if _coconut_match_check_0:  #66 (line in Coconut source)
                v = _coconut_match_set_name_v  #66 (line in Coconut source)

                return v.value  #66 (line in Coconut source)



        if _coconut_match_check_0 is False:  #51 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def plain_value:', _coconut_match_args, _coconut_match_kwargs)  #51 (line in Coconut source)




@_coconut_tco  #69 (line in Coconut source)
def plain_time(t: TimeOfDay) -> dt.time:  #69 (line in Coconut source)
    return _coconut_tail_call_of(dt.time)(t.todHour, t.todMin, int(t.todSec), int(t.todSec % 1 * 10**6))  #70 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(plain_time)  #69 (line in Coconut source)


def within(pieces: _coconut.typing.Iterable[str], x: T.Any) -> T.Dict[str, T.Any]:  #73 (line in Coconut source)
    return reduce(  #73 (line in Coconut source)
        lambda inner, piece: {piece: inner}, reversed([*pieces,]), x)  #74 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(within)  #73 (line in Coconut source)


def merged(d1: T.Any, d2: T.Any) -> T.Any:  #78 (line in Coconut source)
    return {  #79 (line in Coconut source)
        **d1,  #80 (line in Coconut source)
        **d2,  #81 (line in Coconut source)
        **{k: merged(d1[k], d2[k]) for k in d1 if k in d2 and (isinstance)(d1[k], dict)}}  #82 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(merged)  #78 (line in Coconut source)


def plain(toml: Toml.TOML) -> T.Any:  #86 (line in Coconut source)
    return reduce(merged, [  #87 (line in Coconut source)
        *(within(k.unKey, plain_value(v)) for k, v in toml.tomlPairs.items()),  #88 (line in Coconut source)
        *(within(k.unKey, plain(t)) for k, t in toList(toml.tomlTables)), *(  #89 (line in Coconut source)
            within(k.unKey, [plain(t) for t in ts])  #91 (line in Coconut source)
            for k, ts in toml.tomlTableArrays.items())], {})  #92 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(plain)  #86 (line in Coconut source)


VALID = [  #97 (line in Coconut source)
    "",  #98 (line in Coconut source)
    "# only a comment",  #99 (line in Coconut source)
    'title = "TOML"\nn = 1_000 # c\n\n\nx = -17\r\ny = +3',  #100 (line in Coconut source)
    "hex = 0xDEAD_beef\noct = 0o755\nbin = 0b1101",  #101 (line in Coconut source)
    "a = 1.5\nb = -0.01\nc = 5e+22\nd = 1e06\ne = -2E-2\nf = 6.626e-34\ng = 9_224_617.445_991",  #102 (line in Coconut source)
    "a = inf\nb = -inf\nc = +inf",  #103 (line in Coconut source)
    "t = true\nf = false",  #104 (line in Coconut source)
    r'''a = "\b\t\n\f\r\"\\ \u00e9 \U0001F600"''',  #105 (line in Coconut source)
    r"""a = 'C:\Users\nodejs' """,  #106 (line in Coconut source)
    'a = """\nRoses are red\nViolets are blue"""',  #107 (line in Coconut source)
    'a = """The quick brown \\\n\n\n  fox jumps over \\\n    the lazy dog."""',  #108 (line in Coconut source)
    'a = """Here are two quotes: "". And one more" """',  #109 (line in Coconut source)
    'a = """She said "hi.""""\nb = """x"""""',  #110 (line in Coconut source)
    "a = '''\nThe first newline is\ntrimmed\n   in raw strings.'''\nb = ''''quoted''''",  #111 (line in Coconut source)
    'a = "tab\there"',  #112 (line in Coconut source)
    "a = 1979-05-27T07:32:00Z\nb = 1979-05-27T00:32:00-07:00\nc = 1979-05-27 07:32:00.5z",  #113 (line in Coconut source)
    "a = 1979-05-27T07:32:00\nb = 1979-05-27T00:32:00.999999\nc = 1979-05-27\nd = 07:32:00\ne = 00:32:00.25",  #114 (line in Coconut source)
    "a = []\nb = [1, 2, 3,]\nc = [\n  1, # one\n  2\n]\nd = [[1, 2], [3]]\ne = [ [], [[]] ]",  #115 (line in Coconut source)
    "[a]\nx = 1\n[a.b.c]\ny = 2\n[d.e]\n[a.b]\nz = 3",  #116 (line in Coconut source)
    '[ g .  h  . \'l\' ]\nx = 1\n["a.b"."c d"]\ny = 2',  #117 (line in Coconut source)
    '"key with spaces" = 1\n\'quoted "too"\' = 2\n1234 = 3\n"" = 4',  #118 (line in Coconut source)
    "point = { x = 1, y = 2 }\nempty = {}\nname = { first = \"Tom\", inner = { a = 1 } }",  #119 (line in Coconut source)
    "points = [ { x = 1 }, { x = 2, y = 3 } ]",  #120 (line in Coconut source)
    "[[products]]\nname = \"Hammer\"\n\n[[products]]\n\n[[products]]\nname = \"Nail\"\ncolor = \"gray\"",  #121 (line in Coconut source)
    "[[fruits]]\nname = \"apple\"\n[fruits.physical]\ncolor = \"red\"\n[[fruits.varieties]]\nname = \"a\"\n"  #122 (line in Coconut source)
    + "[[fruits.varieties]]\nname = \"b\"\n[[fruits]]\nname = \"banana\"\n[[fruits.varieties]]\nname = \"p\"",  #123 (line in Coconut source)
    "[[a]]\nx = 1\n[b]\ny = 1\n[a.c]\nz = 1\n[[a.d]]\nw = 1\n[b.e]\n[[a.d]]\n[[a]]\n[b.f]\n[[a.d]]",  #125 (line in Coconut source)
    "[a]\n[[a.b]]\nx = 1\n[c]\n[a.b.d]\ny = 1\n[a.e]\nz = 1",  #126 (line in Coconut source)
    'site."google.com" = true\na.b = 1\na.c = 2']  #127 (line in Coconut source)

INVALID = [  #130 (line in Coconut source)
    "a",  #131 (line in Coconut source)
    "a =",  #132 (line in Coconut source)
    "= 1",  #133 (line in Coconut source)
    "a = 1 b = 2",  #134 (line in Coconut source)
    "a = 1\na = 2",  #135 (line in Coconut source)
    "a = 01",  #136 (line in Coconut source)
    "a = + 1",  #137 (line in Coconut source)
    "a =\n1",  #138 (line in Coconut source)
    "a\n= 1",  #139 (line in Coconut source)
    "[a\n]",  #140 (line in Coconut source)
    "a = 1__0",  #141 (line in Coconut source)
    "a = _1",  #142 (line in Coconut source)
    "a = 1_",  #143 (line in Coconut source)
    "a = 1.",  #144 (line in Coconut source)
    "a = .5",  #145 (line in Coconut source)
    "a = 0x",  #146 (line in Coconut source)
    "a = +0x1",  #147 (line in Coconut source)
    "a = True",  #148 (line in Coconut source)
    'a = "unterminated',  #149 (line in Coconut source)
    'a = "new\nline"',  #150 (line in Coconut source)
    r'a = "\q"',  #151 (line in Coconut source)
    r'a = "\uD800"',  #152 (line in Coconut source)
    'a = "\x01"',  #153 (line in Coconut source)
    "a = 'x\ny'",  #154 (line in Coconut source)
    "a = [1, 2",  #155 (line in Coconut source)
    "a = [1,, 2]",  #156 (line in Coconut source)
    "a = 2020-13-01",  #157 (line in Coconut source)
    "a = 2020-02-30",  #158 (line in Coconut source)
    "a = 25:00:00",  #159 (line in Coconut source)
    "[a]\n[a]",  #160 (line in Coconut source)
    "[a\nx = 1",  #161 (line in Coconut source)
    "[]\n",  #162 (line in Coconut source)
    "[[a]\n",  #163 (line in Coconut source)
    "a = 1\n[a]",  #164 (line in Coconut source)
    "[a]\nb = 1\n[a.b]",  #165 (line in Coconut source)
    "[[a]]\n[a]",  #166 (line in Coconut source)
    "[a]\n[[a]]",  #167 (line in Coconut source)
    "a = {x = 1, x = 2}",  #168 (line in Coconut source)
    "a.b = 1\n[a.b]\nc = 1",  #169 (line in Coconut source)
    "a.b = 1\na = 2",  #170 (line in Coconut source)
    "a.b = 1\na.b.c = 2",  #171 (line in Coconut source)
    "[a]\nb.c = 1\n[a.b]\nd = 2",  #172 (line in Coconut source)
    "[a.b]\n[[a]]",  #173 (line in Coconut source)
    "[[a]]\nb.c = 1\nb = 2",  #174 (line in Coconut source)
    "a = [1]\n[[a]]"]  #175 (line in Coconut source)


def test_parser() -> None:  #179 (line in Coconut source)
    assert [doc for doc in VALID if isLeft(Toml.parse(doc))] == []  #180 (line in Coconut source)
    assert [doc for doc in INVALID if not isLeft(Toml.parse(doc))] == []  #181 (line in Coconut source)
# what it printed parses to the same thing again
    tomls = [parsed(doc) for doc in VALID]  #183 (line in Coconut source)
    assert [Toml.nested(parsed(Toml.pretty(t))) for t in tomls] == [  #184 (line in Coconut source)
        Toml.nested(t) for t in tomls]  #185 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_parser)  #179 (line in Coconut source)


@pytest.mark.skipif(sys.version_info < (3, 11), reason="needs tomllib")  #189 (line in Coconut source)
def test_parser_against_tomllib() -> None:  #190 (line in Coconut source)
    tomllib: T.Any = __import__("tomllib")  #191 (line in Coconut source)
    assert [plain(parsed(doc)) for doc in VALID] == [tomllib.loads(doc) for doc in VALID]  #192 (line in Coconut source)
    assert [doc for doc in INVALID if raised(lambda: tomllib.loads(doc)) is None] == []  #193 (line in Coconut source)
    printed = [Toml.pretty(parsed(doc)) for doc in VALID]  #194 (line in Coconut source)
    assert [tomllib.loads(doc) for doc in printed] == [  #195 (line in Coconut source)
        tomllib.loads(doc) for doc in VALID]  #196 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_parser_against_tomllib)  #189 (line in Coconut source)


def test_values() -> None:  #200 (line in Coconut source)
    x = parsed("a = nan").tomlPairs[Toml.key("a")]  #201 (line in Coconut source)
    assert (isinstance)(x, Toml.Double) and math.isnan(x.value)  #202 (line in Coconut source)
# only arrays of one type, as in TOML 0.5
    assert isLeft(Toml.parse('a = [1, "x"]'))  #204 (line in Coconut source)
    assert Toml.array([Toml.Integer(1), Toml.Text("x")]) == Left(  #205 (line in Coconut source)
        Toml.TypeMismatchError(Toml.TInteger(), Toml.TText()))  #206 (line in Coconut source)
    assert Toml.valueType(Toml.toValue([1, 2])) == Toml.TArray()  #208 (line in Coconut source)
    assert Toml.showType(Toml.TInteger()) == "Integer"  #209 (line in Coconut source)
    assert Toml.matchInteger(Toml.Text("x")) == Left(  #210 (line in Coconut source)
        Toml.TomlMatchError(Toml.TInteger(), Toml.Text("x")))  #211 (line in Coconut source)
    assert Toml.parse("a = 1\n[a]") == Left(Toml.TomlParseError("SameNameKeyTable a"))  #213 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_values)  #200 (line in Coconut source)


def test_prefix_trees() -> None:  #216 (line in Coconut source)
    keys = [Toml.key(k) for k in ("a", "a.b.c", "a.b.d", "x.y", "a.b", "x.z.w", "x")]  #217 (line in Coconut source)
    trees = fromList([(k, i) for i, k in enumerate(keys)])  #218 (line in Coconut source)
    assert dict(toList(trees)) == {k: i for i, k in enumerate(keys)}  #219 (line in Coconut source)
    assert [lookup(k, trees) for k in keys] == [Just(i) for i in range(7)]  #220 (line in Coconut source)
    assert (  #221 (line in Coconut source)
        [lookup(Toml.key(k), trees) for k in ("a.b.e", "q", "x.z", "a.b.c.d")]  #222 (line in Coconut source)
        == [nothing,] * 4)  #223 (line in Coconut source)
    assert fromList([(Toml.key("a.b"), 1), (Toml.key("a.c"), 2)]) == {  #225 (line in Coconut source)
        "a": Branch(  #226 (line in Coconut source)
            Toml.key("a"),  #227 (line in Coconut source)
            nothing,  #228 (line in Coconut source)
            frozendict(b=Leaf(Toml.key("b"), 1), c=Leaf(Toml.key("c"), 2)))}  #229 (line in Coconut source)
    assert Toml.keysDiff(Toml.key("a.b"), Toml.key("a.c")) == Toml.Diff(  #232 (line in Coconut source)
        Toml.key("a"), Toml.key("b"), Toml.key("c"))  #233 (line in Coconut source)
    assert Toml.keysDiff(Toml.key("a"), Toml.key("a.c")) == Toml.FstIsPref(Toml.key("c"))  #235 (line in Coconut source)
    without = differenceWith(  #236 (line in Coconut source)
        lambda x, y: nothing if x == y else Just(x), trees, single(Toml.key("a.b"), 4))  #237 (line in Coconut source)
    assert (  #239 (line in Coconut source)
        lookup(Toml.key("a.b"), without) == nothing  #240 (line in Coconut source)
        and lookup(Toml.key("a.b.c"), without) == Just(1))  #241 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_prefix_trees)  #216 (line in Coconut source)


def test_edsl_and_printer() -> None:  #245 (line in Coconut source)
    @do  #246 (line in Coconut source)
    async def document() -> Edsl.TDSL:  #247 (line in Coconut source)
        await Edsl.keyVal("title", "Example")  #248 (line in Coconut source)
        await Edsl.keyVal("ports", [80, 443])  #249 (line in Coconut source)
        await Edsl.table("server", Edsl.keyVal("host", "x"))  #250 (line in Coconut source)
        return Edsl.tableArray(  #251 (line in Coconut source)
            "users", [Edsl.keyVal("name", "a"), Edsl.keyVal("name", "b")])  #252 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(document, None, lambda: {"Edsl": lambda: Edsl})  #246 (line in Coconut source)


    toml = Edsl.mkToml(document())  #255 (line in Coconut source)
    text = '''ports = [80, 443]
title = "Example"

[server]
  host = "x"

[[users]]
  name = "a"

[[users]]
  name = "b"
'''  #267 (line in Coconut source)
    assert Toml.pretty(toml) == text and Toml.parse(text) == Right(toml)  #268 (line in Coconut source)
    multiline = (Toml.defaultOptions)._replace(  #269 (line in Coconut source)
        printOptionsLines=Toml.MultiLine(), printOptionsIndent=0)  #270 (line in Coconut source)
    assert Toml.prettyOptions(multiline, toml).startswith(  #272 (line in Coconut source)
        "ports = [ 80\n, 443\n]\ntitle")  #273 (line in Coconut source)
    assert Toml.parse(Toml.prettyOptions(multiline, toml)) == Right(toml)  #275 (line in Coconut source)
    assert Toml.tomlDiff(toml, toml) == Toml.TOML()  #276 (line in Coconut source)
    assert Toml.tomlDiff(toml, Edsl.mkToml(Edsl.keyVal("title", "Example"))) == parsed(  #277 (line in Coconut source)
        text.replace('title = "Example"\n', ""))  #278 (line in Coconut source)


# Codecs:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_edsl_and_printer)  #245 (line in Coconut source)


class _coconut_union_Level(_coconut.union_base):  #285 (line in Coconut source)
    __slots__ = ()  #285 (line in Coconut source)
    if TYPE_CHECKING:  #285 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Debug], _coconut.typing.Type[Release]], ...]]'  #285 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Level]]'  #285 (line in Coconut source)
    else:  #285 (line in Coconut source)
        _coconut_union_variants = ('Debug', 'Release')  #285 (line in Coconut source)
_coconut.class_named(_coconut_py_str('Level'))(_coconut_union_Level)  #285 (line in Coconut source)
class Debug(_coconut_union_Level, _coconut.collections.namedtuple("Debug", ()), _coconut.union_variant):  #286 (line in Coconut source)
    __slots__ = ()  #286 (line in Coconut source)
    _coconut_is_data = True  #286 (line in Coconut source)
    __match_args__ = ()  #286 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #286 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #286 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #286 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #286 (line in Coconut source)
    def __eq__(self, other):  #286 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #286 (line in Coconut source)
    def __hash__(self):  #286 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #286 (line in Coconut source)
    if not TYPE_CHECKING:  #286 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #286 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #286 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #286 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #286 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #286 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #286 (line in Coconut source)

class Release(_coconut_union_Level, _coconut.collections.namedtuple("Release", ()), _coconut.union_variant):  #287 (line in Coconut source)
    __slots__ = ()  #287 (line in Coconut source)
    _coconut_is_data = True  #287 (line in Coconut source)
    __match_args__ = ()  #287 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #287 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #287 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #287 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #287 (line in Coconut source)
    def __eq__(self, other):  #287 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #287 (line in Coconut source)
    def __hash__(self):  #287 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #287 (line in Coconut source)
    if not TYPE_CHECKING:  #287 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #287 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #287 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #287 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #287 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #287 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #287 (line in Coconut source)



if TYPE_CHECKING:  #285 (line in Coconut source)
    Level = Debug | Release  #285 (line in Coconut source)
else:  #285 (line in Coconut source)
    _coconut_union_Level.__union_variants__ = (Debug, Release)  #285 (line in Coconut source)
    _coconut_union_Level.__union__ = _coconut_union_Level  #285 (line in Coconut source)
    Level = _coconut_union_Level  #285 (line in Coconut source)

class Server(_coconut.typing.NamedTuple("Server", [("host", 'str'), ("port", 'int')])):  #290 (line in Coconut source)
    __slots__ = ()  #290 (line in Coconut source)
    _coconut_is_data = True  #290 (line in Coconut source)
    __match_args__ = ('host', 'port')  #290 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #290 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #290 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #290 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #290 (line in Coconut source)
    def __eq__(self, other):  #290 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #290 (line in Coconut source)
    def __hash__(self):  #290 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #290 (line in Coconut source)
    if not TYPE_CHECKING:  #290 (line in Coconut source)
        host: str  #290 (line in Coconut source)
        port: int  #290 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #290 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #290 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #290 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #290 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #290 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (host, port,) = _coconut.data_field_getters(2)  #290 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #290 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('host', 'port'))  #290 (line in Coconut source)
class User(_coconut.typing.NamedTuple("User", [("name", 'str'), ("admin", 'Maybe[bool]')])):  #291 (line in Coconut source)
    __slots__ = ()  #291 (line in Coconut source)
    _coconut_is_data = True  #291 (line in Coconut source)
    __match_args__ = ('name', 'admin')  #291 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #291 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #291 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #291 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #291 (line in Coconut source)
    def __eq__(self, other):  #291 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #291 (line in Coconut source)
    def __hash__(self):  #291 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #291 (line in Coconut source)
    if not TYPE_CHECKING:  #291 (line in Coconut source)
        name: str  #291 (line in Coconut source)
        admin: Maybe[bool]  #291 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #291 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #291 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #291 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #291 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #291 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name, admin,) = _coconut.data_field_getters(2)  #291 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #291 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name', 'admin'))  #291 (line in Coconut source)
class Config(_coconut.typing.NamedTuple("Config", [("title", 'str'), ("level", 'Level'), ("server", 'Server'), ("users", 'T.List[User]'), ("tags", 'T.List[str]'), ("ratio", 'Maybe[float]')])):  #292 (line in Coconut source)
    __slots__ = ()  #292 (line in Coconut source)
    _coconut_is_data = True  #292 (line in Coconut source)
    __match_args__ = ('title', 'level', 'server', 'users', 'tags', 'ratio')  #292 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #292 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #292 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #292 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #292 (line in Coconut source)
    def __eq__(self, other):  #292 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #292 (line in Coconut source)
    def __hash__(self):  #292 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #292 (line in Coconut source)
    if not TYPE_CHECKING:  #292 (line in Coconut source)
        title: str  #292 (line in Coconut source)
        level: Level  #292 (line in Coconut source)
        server: Server  #292 (line in Coconut source)
        users: T.List[User]  #292 (line in Coconut source)
        tags: T.List[str]  #292 (line in Coconut source)
        ratio: Maybe[float]  #292 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #292 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #292 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #292 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #292 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #292 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (title, level, server, users, tags, ratio,) = _coconut.data_field_getters(6)  #292 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #292 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('title', 'level', 'server', 'users', 'tags', 'ratio'))  #292 (line in Coconut source)


CONFIG = Config(  #302 (line in Coconut source)
    "x",  #303 (line in Coconut source)
    Release(),  #304 (line in Coconut source)
    Server("h", 80),  #305 (line in Coconut source)
    [User("a", Just(True)), User("b", nothing)],  #306 (line in Coconut source)
    ["t", "u"],  #307 (line in Coconut source)
    nothing)  #308 (line in Coconut source)
CONFIG_TEXT = '''level = "Release"
tags = ["t", "u"]
title = "x"

[server]
  host = "h"
  port = 80

[[users]]
  admin = true
  name = "a"

[[users]]
  name = "b"
'''  #324 (line in Coconut source)


def test_generic_codec() -> None:  #327 (line in Coconut source)
    codec = Toml.genericCodec(Config)  #328 (line in Coconut source)
    assert Toml.encode(codec, CONFIG) == CONFIG_TEXT  #329 (line in Coconut source)
    assert Toml.decode(codec, CONFIG_TEXT) == Right(CONFIG)  #330 (line in Coconut source)
    assert Toml.decodeExact(codec, CONFIG_TEXT) == Right(CONFIG)  #331 (line in Coconut source)
    extra = CONFIG_TEXT.replace("[server]", "[server]\nextra = 1")  #332 (line in Coconut source)
    assert Toml.decode(codec, extra) == Right(CONFIG)  #333 (line in Coconut source)
    assert Toml.decodeExact(codec, extra) == Left(  #334 (line in Coconut source)
        [Toml.NotExactDecode(parsed("[server]\nextra = 1")),])  #335 (line in Coconut source)
# every error, not only the first
    broken = (  #338 (line in Coconut source)
        CONFIG_TEXT.replace('title = "x"', "title = 1")  #339 (line in Coconut source)
        .replace("host = ", "h = ")  #340 (line in Coconut source)
        .replace('"Release"', '"Fast"'))  #341 (line in Coconut source)
    found = Toml.decodeValidation(codec, broken)  #343 (line in Coconut source)
    assert (isinstance)(found, Failure)  #344 (line in Coconut source)
    errors = found.error  #345 (line in Coconut source)
    assert [type(e).__name__ for e in errors] == [  #346 (line in Coconut source)
        "BiMapError", "BiMapError", "KeyNotFound"]  #347 (line in Coconut source)
    assert errors[2] == Toml.KeyNotFound(Toml.key("server.host"))  #349 (line in Coconut source)
    message = Toml.prettyTomlDecodeErrors(errors)  #350 (line in Coconut source)
    assert (  #351 (line in Coconut source)
        message.startswith("tomland errors number: 3\n")  #352 (line in Coconut source)
        and "Key server.host is not found" in message)  #353 (line in Coconut source)
    assert "Expected: TText" in message and "expected one of: Debug, Release" in message  #355 (line in Coconut source)
    assert (isinstance)(Toml.decode(codec, "x = ").x[0], Toml.ParseError)  #356 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_generic_codec)  #327 (line in Coconut source)


class Account(_coconut.typing.NamedTuple("Account", [("accountName", 'str'), ("accountTags", 'frozenset[int]'), ("accountLimits", 'T.Mapping[str, int]'), ("note", '_coconut.typing.Optional[str]')])):  #359 (line in Coconut source)
    __slots__ = ()  #359 (line in Coconut source)
    _coconut_is_data = True  #359 (line in Coconut source)
    __match_args__ = ('accountName', 'accountTags', 'accountLimits', 'note')  #359 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #359 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #359 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #359 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #359 (line in Coconut source)
    def __eq__(self, other):  #359 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #359 (line in Coconut source)
    def __hash__(self):  #359 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #359 (line in Coconut source)
    if not TYPE_CHECKING:  #359 (line in Coconut source)
        accountName: str  #359 (line in Coconut source)
        accountTags: frozenset[int]  #359 (line in Coconut source)
        accountLimits: T.Mapping[str, int]  #359 (line in Coconut source)
        note: _coconut.typing.Optional[str]  #359 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #359 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #359 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #359 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #359 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #359 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (accountName, accountTags, accountLimits, note,) = _coconut.data_field_getters(4)  #359 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #359 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('accountName', 'accountTags', 'accountLimits', 'note'))  #359 (line in Coconut source)
class Flags(_coconut.typing.NamedTuple("Flags", [("verbose", 'All'), ("quiet", 'Any'), ("total", 'Sum[int]'), ("first", 'First[str]'), ("last", 'Last[int]'), ("bytes_", 'Toml.ByteStringAsBytes')])):  #365 (line in Coconut source)
    __slots__ = ()  #365 (line in Coconut source)
    _coconut_is_data = True  #365 (line in Coconut source)
    __match_args__ = ('verbose', 'quiet', 'total', 'first', 'last', 'bytes_')  #365 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #365 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #365 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #365 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #365 (line in Coconut source)
    def __eq__(self, other):  #365 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #365 (line in Coconut source)
    def __hash__(self):  #365 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #365 (line in Coconut source)
    if not TYPE_CHECKING:  #365 (line in Coconut source)
        verbose: All  #365 (line in Coconut source)
        quiet: Any  #365 (line in Coconut source)
        total: Sum[int]  #365 (line in Coconut source)
        first: First[str]  #365 (line in Coconut source)
        last: Last[int]  #365 (line in Coconut source)
        bytes_: Toml.ByteStringAsBytes  #365 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #365 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #365 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #365 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #365 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #365 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (verbose, quiet, total, first, last, bytes_,) = _coconut.data_field_getters(6)  #365 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #365 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('verbose', 'quiet', 'total', 'first', 'last', 'bytes_'))  #365 (line in Coconut source)


def test_generic_codecs_of_other_types() -> None:  #375 (line in Coconut source)
    codec = Toml.stripTypeNameCodec(Account)  #376 (line in Coconut source)
    account = Account("a", frozenset({3, 1}), frozendict(x=1, y=2), None)  #377 (line in Coconut source)
    text = Toml.encode(codec, account)  #378 (line in Coconut source)
    assert text == '''name = "a"
tags = [1, 3]

[[limits]]
  key = "x"
  val = 1

[[limits]]
  key = "y"
  val = 2
''', _coconut_assert_msg('text == \'\'\'name = "a"\ntags = [1, 3]\n\n[[limits]]\n  key = "x"\n  val = 1\n\n[[limits]]\n  key = "y"\n  val = 2\n\'\'\'', 'text', text)  #389 (line in Coconut source)
    assert Toml.decode(codec, text) == Right(account)  #390 (line in Coconut source)
    assert Toml.decode(codec, 'note = "n"\n' + text) == Right(  #391 (line in Coconut source)
        (account)._replace(note="n"))  #392 (line in Coconut source)
    flags = Toml.genericCodec(Flags)  #394 (line in Coconut source)
    empty = Flags(  #395 (line in Coconut source)
        All(True),  #396 (line in Coconut source)
        Any(False),  #397 (line in Coconut source)
        Sum(0),  #398 (line in Coconut source)
        First(nothing),  #399 (line in Coconut source)
        Last(nothing),  #400 (line in Coconut source)
        Toml.ByteStringAsBytes(b"hi"))  #401 (line in Coconut source)
    assert (  #403 (line in Coconut source)
        Toml.encode(flags, (empty)._replace(total=Sum(3)))  #404 (line in Coconut source)
        == "bytes_ = [104, 105]\nquiet = false\ntotal = 3\nverbose = true\n")  #405 (line in Coconut source)
    assert Toml.decode(flags, "bytes_ = [104, 105]") == Right(empty)  #407 (line in Coconut source)
    err = raised(lambda: Toml.genericCodec(int))  #408 (line in Coconut source)
    assert (isinstance)(err, TypeError)  #409 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_generic_codecs_of_other_types)  #375 (line in Coconut source)


class Point(_coconut.typing.NamedTuple("Point", [("x", 'int'), ("y", 'int')])):  #412 (line in Coconut source)
    __slots__ = ()  #412 (line in Coconut source)
    _coconut_is_data = True  #412 (line in Coconut source)
    __match_args__ = ('x', 'y')  #412 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #412 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #412 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #412 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #412 (line in Coconut source)
    def __eq__(self, other):  #412 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #412 (line in Coconut source)
    def __hash__(self):  #412 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #412 (line in Coconut source)
    if not TYPE_CHECKING:  #412 (line in Coconut source)
        x: int  #412 (line in Coconut source)
        y: int  #412 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #412 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #412 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #412 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #412 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #412 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (x, y,) = _coconut.data_field_getters(2)  #412 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #412 (line in Coconut source)

    @staticmethod  #413 (line in Coconut source)
    @_coconut_tco  #414 (line in Coconut source)
    def __hasItemCodec__() -> T.Any:  #414 (line in Coconut source)
        return _coconut_tail_call_of(Left)(  #414 (line in Coconut source)
            Toml._TextBy(lambda p: f"{p.x},{p.y}", _parse_point))  #415 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('x', 'y'))  #414 (line in Coconut source)

@_coconut_tco  #419 (line in Coconut source)
def _parse_point(s: str) -> T.Any:  #419 (line in Coconut source)
    _coconut_case_match_to_1 = s.split(",")  #420 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #421 (line in Coconut source)
    if TYPE_CHECKING:  #421 (line in Coconut source)
        _coconut_match_set_name_x = _coconut_sentinel  #421 (line in Coconut source)
        _coconut_match_set_name_y = _coconut_sentinel  #421 (line in Coconut source)
        x = _coconut_sentinel  #421 (line in Coconut source)
        y = _coconut_sentinel  #421 (line in Coconut source)
    if ((_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_1) == 2):  #421 (line in Coconut source)
        _coconut_match_set_name_x = _coconut_case_match_to_1[0]  #421 (line in Coconut source)
        _coconut_match_set_name_y = _coconut_case_match_to_1[1]  #421 (line in Coconut source)
        _coconut_case_match_check_1 = True  #421 (line in Coconut source)
    if _coconut_case_match_check_1:  #421 (line in Coconut source)
        x = _coconut_match_set_name_x  #421 (line in Coconut source)
        y = _coconut_match_set_name_y  #421 (line in Coconut source)
    if _coconut_case_match_check_1 and not (x.isdigit() and y.isdigit()):  #421 (line in Coconut source)
        _coconut_case_match_check_1 = False  #421 (line in Coconut source)
    if _coconut_case_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_1, _coconut.str_like_types)):  #421 (line in Coconut source)
        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case [x, y] if x.isdigit() and y.isdigit() = Right(Point(int(x), int(y)))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #421 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #421 (line in Coconut source)
        if TYPE_CHECKING:  #421 (line in Coconut source)
            assert x.isdigit() and y.isdigit()  #421 (line in Coconut source)
        return _coconut_tail_call_of(Right)(Point(int(x), int(y)))  #421 (line in Coconut source)
    return _coconut_tail_call_of(Left)("not a point")  #422 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parse_point)  #419 (line in Coconut source)


class Shape(_coconut.typing.NamedTuple("Shape", [("points", 'T.List[Point]'), ("origin", 'Point')])):  #425 (line in Coconut source)
    __slots__ = ()  #425 (line in Coconut source)
    _coconut_is_data = True  #425 (line in Coconut source)
    __match_args__ = ('points', 'origin')  #425 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #425 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #425 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #425 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #425 (line in Coconut source)
    def __eq__(self, other):  #425 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #425 (line in Coconut source)
    def __hash__(self):  #425 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #425 (line in Coconut source)
    if not TYPE_CHECKING:  #425 (line in Coconut source)
        points: T.List[Point]  #425 (line in Coconut source)
        origin: Point  #425 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #425 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #425 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #425 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #425 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #425 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (points, origin,) = _coconut.data_field_getters(2)  #425 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #425 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('points', 'origin'))  #425 (line in Coconut source)


def test_own_item_codec() -> None:  #428 (line in Coconut source)
    shape = Shape([Point(1, 2), Point(3, 4)], Point(0, 0))  #429 (line in Coconut source)
    text = 'origin = "0,0"\npoints = ["1,2", "3,4"]\n'  #430 (line in Coconut source)
    assert Toml.encode(Toml.genericCodec(Shape), shape) == text  #431 (line in Coconut source)
    assert Toml.decode(Toml.genericCodec(Shape), text) == Right(shape)  #432 (line in Coconut source)
    bad = Toml.decode(Toml.genericCodec(Shape), text.replace("3,4", "3"))  #433 (line in Coconut source)
    assert bad == Left(  #434 (line in Coconut source)
        [Toml.BiMapError(Toml.key("points"), Toml.ArbitraryError("not a point")),])  #435 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_own_item_codec)  #428 (line in Coconut source)


def roundtrip(codec: Toml.TomlCodec[T.Any], xs: _coconut.typing.Sequence[T.Any]) -> _coconut.typing.Sequence[T.Any]:  #439 (line in Coconut source)
    return [Toml.decode(codec, Toml.encode(codec, x)) for x in xs]  #440 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(roundtrip)  #439 (line in Coconut source)


def test_combinators() -> None:  #444 (line in Coconut source)
    day = Day(60000)  #445 (line in Coconut source)
    time = LocalTime(day, TimeOfDay(1, 2, 3))  #446 (line in Coconut source)
    cases = [  #447 (line in Coconut source)
        (Toml.bool("k"), [True, False]),  #448 (line in Coconut source)
        (Toml.int("k"), [0, -5, 2**63 - 1]),  #449 (line in Coconut source)
        (Toml.integer("k"), [2**80,]),  #450 (line in Coconut source)
        (Toml.natural("k"), [5,]),  #451 (line in Coconut source)
        (Toml.double("k"), [1.5, -2.0, float("inf"), 1e100]),  #452 (line in Coconut source)
        (Toml.text("k"), ["", 'q"\\\n\tü', "\x7f"]),  #453 (line in Coconut source)
        (Toml.byteString("k"), [b"abc",]),  #454 (line in Coconut source)
        (Toml.byteStringArray("k"), [b"\xff\x00",]),  #455 (line in Coconut source)
        (Toml.day("k"), [day,]),  #456 (line in Coconut source)
        (Toml.localTime("k"), [time,]),  #457 (line in Coconut source)
        (Toml.timeOfDay("k"), [TimeOfDay(23, 59, 59),]),  #458 (line in Coconut source)
        (Toml.read(Maybe[int], "k"), [Just(3), nothing]),  #459 (line in Coconut source)
        (Toml.enumBounded(Level, "k"), [Debug(), Release()]),  #460 (line in Coconut source)
        (Toml.arrayOf(Toml._Integer, "k"), [[], [1, 2]]),  #461 (line in Coconut source)
        (Toml.arrayOf(Toml._Array(Toml._Bool), "k"), [[[True,], []],]),  #462 (line in Coconut source)
        (Toml.arrayNonEmptyOf(Toml._Text, "k"), [NE.fromList(["a", "b"]),]),  #463 (line in Coconut source)
        (Toml.arraySetOf(Toml._Text, "k"), [frozenset("ab"),]),  #464 (line in Coconut source)
        (Toml.arrayIntSet("k"), [frozenset({1, 5}),]),  #465 (line in Coconut source)
        (Toml.list(Toml.int("i"), "k"), [[], [1, 2]]),  #466 (line in Coconut source)
        (Toml.nonEmpty(Toml.int("i"), "k"), [NE.fromList([1, 2]),]),  #467 (line in Coconut source)
        (Toml.set(Toml.int("i"), "k"), [frozenset({1, 2}),]),  #468 (line in Coconut source)
        (Toml.map(Toml.int("i"), Toml.text("t"), "k"), [frozendict({1: "a", 2: "b"}), frozendict()]),  #469 (line in Coconut source)
        (Toml.tableMap(Toml._KeyText, Toml.int, "k"), [frozendict({"a": 1, "b.c": 2, '"': 3}), frozendict()]),  #470 (line in Coconut source)
        (Toml.tableMap(Toml._KeyInt, lambda k: Toml.table(Toml.int("i"), k), "k"), [frozendict({1: 5, 2: 6}),]),  #471 (line in Coconut source)
        (Toml.pair(Toml.int("a"), Toml.text("b")), [(1, "x"),]),  #472 (line in Coconut source)
        (Toml.triple(Toml.int("a"), Toml.text("b"), Toml.bool("c")), [(1, "x", True),]),  #473 (line in Coconut source)
        (Toml.table(Toml.table(Toml.int("x"), "b.c"), "a"), [4,]),  #474 (line in Coconut source)
        (Toml.dioptional(Toml.int("k")), [nothing, Just(1)]),  #475 (line in Coconut source)
        (Toml.all("k"), [All(True), All(False)]),  #476 (line in Coconut source)
        (Toml.sum(Toml.int, "k"), [Sum(4),]),  #477 (line in Coconut source)
        (Toml.first(Toml.int, "k"), [First(nothing), First(Just(1))])]  #478 (line in Coconut source)
    assert [roundtrip(codec, xs) for codec, xs in cases] == [[Right(x) for x in xs] for _, xs in cases]  #480 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_combinators)  #444 (line in Coconut source)


def test_ways_to_write_a_table() -> None:  #483 (line in Coconut source)
# tomland's codecs only find a.b = 1 as the key a.b, and not as b in the table a
    codec = Toml.table(Toml.pair(Toml.int("b"), Toml.table(Toml.int("d"), "c")), "a")  #485 (line in Coconut source)
    documents = [  #486 (line in Coconut source)
        "[a]\nb = 1\n[a.c]\nd = 2",  #487 (line in Coconut source)
        "[a.c]\nd = 2\n[a]\nb = 1",  #488 (line in Coconut source)
        "a.b = 1\na.c.d = 2",  #489 (line in Coconut source)
        "a = {b = 1, c = {d = 2}}"]  #490 (line in Coconut source)
    assert [Toml.decodeExact(codec, doc) for doc in documents] == [Right((1, 2)),] * 4  #492 (line in Coconut source)
    dotted = Toml.pair(Toml.int("a.b"), Toml.int("a.c.d"))  #493 (line in Coconut source)
    assert [Toml.decodeExact(dotted, doc) for doc in documents] == [Right((1, 2)),] * 4  #494 (line in Coconut source)
    colors = Toml.tableMap(Toml._KeyText, Toml.text, "colors")  #495 (line in Coconut source)
    assert (  #496 (line in Coconut source)
        Toml.encode(colors, frozendict({"a.b c": "x"})) == '[colors]\n  "a.b c" = "x"\n')  #497 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_ways_to_write_a_table)  #483 (line in Coconut source)


def errors(codec: Toml.TomlCodec[T.Any], text: str) -> T.List[str]:  #501 (line in Coconut source)
    return [  #502 (line in Coconut source)
        Toml.prettyTomlDecodeError(e).removeprefix("tomland decode error:  ")  #503 (line in Coconut source)
        for e in Toml.decode(codec, text).x]  #504 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(errors)  #501 (line in Coconut source)


def test_combinators_errors() -> None:  #508 (line in Coconut source)
    assert errors(Toml.int("k"), f"k = {2**63}")[0].startswith(  #509 (line in Coconut source)
        "BiMap error in key 'k' : Value 9223372036854775808 is")  #510 (line in Coconut source)
    assert errors(Toml.natural("k"), "k = -1") == [  #512 (line in Coconut source)
        "BiMap error in key 'k' : Value is below zero, but expected Natural: -1",]  #513 (line in Coconut source)
    assert errors(Toml.table(Toml.int("x"), "a.b"), "") == ["Table [a.b] is not found",]  #515 (line in Coconut source)
    assert errors(Toml.nonEmpty(Toml.int("x"), "a"), "") == [  #516 (line in Coconut source)
        "Table array [[a]] is not found",]  #517 (line in Coconut source)
    assert errors(Toml.table(Toml.list(Toml.int("x"), "b"), "a"), "[[a.b]]\ny = 1") == [  #519 (line in Coconut source)
        "Key a.b.x is not found",]  #520 (line in Coconut source)
    assert len(errors(Toml.list(Toml.int("x"), "b"), "[[b]]\ny = 1\n[[b]]\n")) == 2  #522 (line in Coconut source)
    even = Toml.validateIf(lambda n: n % 2 == 0, Toml._Int, "k")  #523 (line in Coconut source)
    assert Toml.decode(even, "k = 2") == Right(2)  #524 (line in Coconut source)
    assert errors(even, "k = 1") == [  #525 (line in Coconut source)
        "BiMap error in key 'k' : Value does not pass the validation for key: k",]  #526 (line in Coconut source)
    one = Toml.hardcoded("v1", Toml._Text, "version")  #528 (line in Coconut source)
    assert (  #529 (line in Coconut source)
        Toml.decode(one, 'version = "v1"') == Right("v1")  #530 (line in Coconut source)
        and len(errors(one, 'version = "v2"')) == 1)  #531 (line in Coconut source)
    assert errors(Toml.arrayNonEmptyOf(Toml._Text, "k"), "k = []") == [  #533 (line in Coconut source)
        "BiMap error in key 'k' : Empty array list, but expected NonEmpty",]  #534 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_combinators_errors)  #508 (line in Coconut source)


class _coconut_union_Auth(_coconut.union_base):  #538 (line in Coconut source)
    __slots__ = ()  #538 (line in Coconut source)
    if TYPE_CHECKING:  #538 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Token], _coconut.typing.Type[Login]], ...]]'  #538 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Auth]]'  #538 (line in Coconut source)
    else:  #538 (line in Coconut source)
        _coconut_union_variants = ('Token', 'Login')  #538 (line in Coconut source)
_coconut.class_named(_coconut_py_str('Auth'))(_coconut_union_Auth)  #538 (line in Coconut source)
class Token(_coconut_union_Auth, _coconut.typing.NamedTuple("Token", [("token", 'str')]), _coconut.union_variant):  #539 (line in Coconut source)
    __slots__ = ()  #539 (line in Coconut source)
    _coconut_is_data = True  #539 (line in Coconut source)
    __match_args__ = ('token',)  #539 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #539 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #539 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #539 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #539 (line in Coconut source)
    def __eq__(self, other):  #539 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #539 (line in Coconut source)
    def __hash__(self):  #539 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #539 (line in Coconut source)
    if not TYPE_CHECKING:  #539 (line in Coconut source)
        token: str  #539 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #539 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #539 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #539 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #539 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #539 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (token,) = _coconut.data_field_getters(1)  #539 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #539 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('token',))  #539 (line in Coconut source)
class Login(_coconut_union_Auth, _coconut.typing.NamedTuple("Login", [("user", 'str'), ("password", 'str')]), _coconut.union_variant):  #540 (line in Coconut source)
    __slots__ = ()  #540 (line in Coconut source)
    _coconut_is_data = True  #540 (line in Coconut source)
    __match_args__ = ('user', 'password')  #540 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #540 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #540 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #540 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #540 (line in Coconut source)
    def __eq__(self, other):  #540 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #540 (line in Coconut source)
    def __hash__(self):  #540 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #540 (line in Coconut source)
    if not TYPE_CHECKING:  #540 (line in Coconut source)
        user: str  #540 (line in Coconut source)
        password: str  #540 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #540 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #540 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #540 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #540 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #540 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (user, password,) = _coconut.data_field_getters(2)  #540 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #540 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('user', 'password'))  #540 (line in Coconut source)


if TYPE_CHECKING:  #538 (line in Coconut source)
    Auth = Token | Login  #538 (line in Coconut source)
else:  #538 (line in Coconut source)
    _coconut_union_Auth.__union_variants__ = (Token, Login)  #538 (line in Coconut source)
    _coconut_union_Auth.__union__ = _coconut_union_Auth  #538 (line in Coconut source)
    Auth = _coconut_union_Auth  #538 (line in Coconut source)

@_coconut_tco  #543 (line in Coconut source)
def _token(auth: Auth) -> Maybe[str]:  #543 (line in Coconut source)
    if (isinstance)(auth, Token):  #544 (line in Coconut source)
        return _coconut_tail_call_of(Just)(auth.token)  #544 (line in Coconut source)
    return nothing  #544 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_token)  #543 (line in Coconut source)


@_coconut_tco  #548 (line in Coconut source)
def _login(auth: Auth) -> Maybe[(_coconut.typing.Tuple[str, str])]:  #548 (line in Coconut source)
    if (isinstance)(auth, Login):  #548 (line in Coconut source)
        return _coconut_tail_call_of(Just)((auth.user, auth.password))  #548 (line in Coconut source)
    return nothing  #548 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_login)  #548 (line in Coconut source)


def test_written_codecs() -> None:  #551 (line in Coconut source)
    server = liftA2(  #552 (line in Coconut source)
        Server,  #553 (line in Coconut source)
        Toml.getting(Toml.text("host"), ((lambda _coconut_obj: _coconut_obj.host) if TYPE_CHECKING else _coconut.operator.attrgetter("host"))),  #554 (line in Coconut source)
        Toml.getting(Toml.int("port"), ((lambda _coconut_obj: _coconut_obj.port) if TYPE_CHECKING else _coconut.operator.attrgetter("port"))))  #555 (line in Coconut source)
    assert Toml.encode(server, Server("a", 1)) == 'host = "a"\nport = 1\n'  #557 (line in Coconut source)
    assert Toml.decode(server, 'port = 1\nhost = "a"') == Right(Server("a", 1))  #558 (line in Coconut source)
    assert len(Toml.decode(server, "").x) == 2  #559 (line in Coconut source)
    if TYPE_CHECKING:  #560 (line in Coconut source)
        _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([(Login(user, password)) for [user, password] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #561 (line in Coconut source)
    else:  #560 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #560 (line in Coconut source)
        def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #560 (line in Coconut source)
            _coconut_match_check_1 = False  #560 (line in Coconut source)
            if TYPE_CHECKING:  #560 (line in Coconut source)
                _coconut_match_set_name_user = _coconut_sentinel  #560 (line in Coconut source)
                _coconut_match_set_name_password = _coconut_sentinel  #560 (line in Coconut source)
                user = _coconut_sentinel  #560 (line in Coconut source)
                password = _coconut_sentinel  #560 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #561 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #560 (line in Coconut source)
            if _coconut_match_args_len == 1:  #560 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[0]  #560 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_19, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_19, _coconut.list) or _coconut.isinstance(_coconut_match_temp_19, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_19) == 2):  #560 (line in Coconut source)
                    _coconut_match_set_name_user = _coconut_match_temp_19[0]  #560 (line in Coconut source)
                    _coconut_match_set_name_password = _coconut_match_temp_19[1]  #560 (line in Coconut source)
                    if not _coconut_match_kwargs:  #560 (line in Coconut source)
                        _coconut_match_check_1 = True  #560 (line in Coconut source)
            if _coconut_match_check_1:  #560 (line in Coconut source)
                user = _coconut_match_set_name_user  #560 (line in Coconut source)
                password = _coconut_match_set_name_password  #560 (line in Coconut source)
            if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_19, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_19, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_19, _coconut.str_like_types)):  #560 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'_login, (def ((user, password)) => Login(user, password)), Toml.pair(Toml.text("user"), Toml.text("password"))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #560 (line in Coconut source)
            if _coconut_match_check_1 is False:  #560 (line in Coconut source)
                raise _coconut_FunctionMatchError('_login, (def ((user, password)) => Login(user, password)), Toml.pair(Toml.text("user"), Toml.text("password"))', _coconut_match_args, _coconut_match_kwargs)  #560 (line in Coconut source)
            return Login(user, password)  #561 (line in Coconut source)

    auth = (_coconut_op_U3c_U7c_U3e)(Toml.dimatch(_token, Token, Toml.text("token")), Toml.dimatch(  #560 (line in Coconut source)
        _login, (((lambda _coconut_lambda_arg_0: ([(Login(user, password)) for [user, password] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0)), Toml.pair(Toml.text("user"), Toml.text("password"))))  #561 (line in Coconut source)
    values = [Token("t"), Login("u", "p")]  #563 (line in Coconut source)
    assert [Toml.encode(auth, x) for x in values] == [  #564 (line in Coconut source)
        'token = "t"\n', 'password = "p"\nuser = "u"\n']  #565 (line in Coconut source)
    assert roundtrip(auth, values) == [Right(x) for x in values]  #567 (line in Coconut source)
    doubled = Toml.dimap(lambda x: x // 2, lambda x: x * 2, Toml.int("k"))  #568 (line in Coconut source)
    assert (  #569 (line in Coconut source)
        Toml.encode(doubled, 6) == "k = 3\n"  #570 (line in Coconut source)
        and Toml.decode(doubled, "k = 3") == Right(6))  #571 (line in Coconut source)
    assert Toml.encode(Toml.diwrap(Sum, Toml.int("k")), Sum(6)) == "k = 6\n"  #573 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_written_codecs)  #551 (line in Coconut source)


def test_files(tmp_path: T.Any) -> None:  #576 (line in Coconut source)
    path = str(tmp_path / "config.toml")  #577 (line in Coconut source)
    codec = Toml.genericCodec(Config)  #578 (line in Coconut source)
    assert unIO(Toml.encodeToFile(codec, path, CONFIG)) == CONFIG_TEXT  #579 (line in Coconut source)
    assert unIO(Toml.decodeFile(codec, path)) == CONFIG  #580 (line in Coconut source)
    assert unIO(Toml.decodeFileEither(codec, path)) == Right(CONFIG)  #581 (line in Coconut source)
    assert unIO(Toml.decodeFileExact(codec, path)) == Right(CONFIG)  #582 (line in Coconut source)
    err = raised(lambda: unIO(Toml.decodeFile(Toml.int("nope"), path)))  #583 (line in Coconut source)
    assert (isinstance)(err, Toml.LoadTomlException) and "Key nope is not found" in str(  #584 (line in Coconut source)
        err)  #585 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_files)  #576 (line in Coconut source)
