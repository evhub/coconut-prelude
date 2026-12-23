#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xd47a5e7b

# Compiled with Coconut version 3.4.0-post_dev36
# This file was compiled from ../../prelude-source/tests/test_prelude.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Tests for the Prelude (from prelude import *)."""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev36', '39', True)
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
from prelude.Data import Tree  #11 (line in Coconut source)
from prelude.System.Console.ANSI import Dull  #12 (line in Coconut source)
from prelude.tests.helpers import raised  #13 (line in Coconut source)
from prelude import _coconut_op_U3c_U24_U3e  #14 (line in Coconut source)
from prelude import _coconut_op_U3c_U2a_U3e  #14 (line in Coconut source)
from prelude import _coconut_op_U3e_U3e_U3e_U3d  #14 (line in Coconut source)
from prelude import _coconut_op_U3e_U3e_U3e  #14 (line in Coconut source)
from prelude import _coconut_op_U3c_U7c_U3e  #14 (line in Coconut source)
from prelude import _coconut_op_U2b_U2b  #14 (line in Coconut source)
from prelude import _coconut_op_U21_U21  #14 (line in Coconut source)
from prelude import _coconut_op_U24_U24  #14 (line in Coconut source)
from prelude import _coconut_op_U25_U25  #14 (line in Coconut source)
from prelude import _coconut_op_U3e_U3d_U3e  #14 (line in Coconut source)
from prelude import _coconut_op_U3c_U26_U3e  #14 (line in Coconut source)


def test_Bool() -> None:  #29 (line in Coconut source)
    assert (isinstance)(True, Bool)  #30 (line in Coconut source)
    assert not_(True) == False  #31 (line in Coconut source)
    assert otherwise is True, _coconut_assert_msg('otherwise is True', 'otherwise', otherwise)  #32 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_Bool)  #29 (line in Coconut source)


def test_Maybe() -> None:  #35 (line in Coconut source)
    assert nothing == Nothing()  #36 (line in Coconut source)
    assert nothing < Just(1) < Just(2)  #37 (line in Coconut source)
    assert nothing <= Just(1) <= Just(1)  #38 (line in Coconut source)
    assert Just(2) > Just(1) > nothing  #39 (line in Coconut source)
    assert Just(1) >= Just(1) >= nothing  #40 (line in Coconut source)
    assert Just(1) == Just(1) != Just(2)  #41 (line in Coconut source)
    assert maybe(1, _coconut_partial((_coconut.operator.add), 1), nothing) == 1  #42 (line in Coconut source)
    assert maybe(1, _coconut_partial((_coconut.operator.add), 1), Just(1)) == 2  #43 (line in Coconut source)
    assert (isinstance)(Just(1), Just)  #44 (line in Coconut source)
    assert not ((isinstance)(nothing, Just))  #45 (line in Coconut source)

    if TYPE_CHECKING:  #47 (line in Coconut source)
        def describe(m: Maybe[int]) -> str:  #47 (line in Coconut source)

            _coconut_case_fields_0 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #49 (line in Coconut source)
            _coconut_case_fields_1 = _coconut_match_fields(None, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #50 (line in Coconut source)
            if _coconut.isinstance(m, Just):  #49 (line in Coconut source)
                x = _coconut.fields_of(Just)(m)[0]  #49 (line in Coconut source)
                return "Just " + str(x)  #49 (line in Coconut source)
            _coconut_case_instance_0 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #50 (line in Coconut source)
            if _coconut.is_instance(m, _coconut_case_instance_0):  #50 (line in Coconut source)
                return "Nothing"  #50 (line in Coconut source)

            raise _coconut.NotImplementedError  #47 (line in Coconut source)
        def _coconut_case_def_exhaustiveness_check_0_0(m: Maybe[int]) -> None:  #47 (line in Coconut source)
            if _coconut.isinstance(m, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(m, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #47 (line in Coconut source)
                pass  #47 (line in Coconut source)
            else:  #47 (line in Coconut source)
                _coconut.match_must_be_total(m)  #47 (line in Coconut source)

    else:  #47 (line in Coconut source)
        @_coconut_match_params('1 m', {"m": 'Maybe[int]', "return": 'str'}, closure={"Maybe": lambda: Maybe, "int": lambda: int, "str": lambda: str})  #47 (line in Coconut source)
        def describe(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #47 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  #47 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #47 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #47 (line in Coconut source)
            if not _coconut_match_check_0:  #49 (line in Coconut source)
                if _coconut_match_args_len == 1:  #49 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[0]  #49 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_0, Just):  #49 (line in Coconut source)
                        _coconut_match_temp_1 = _coconut_match_fields(_coconut_match_temp_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #49 (line in Coconut source)
                        if _coconut_match_temp_1 is not None:  #49 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_1[0]  #49 (line in Coconut source)
                            if not _coconut_match_kwargs:  #49 (line in Coconut source)
                                _coconut_match_check_0 = True  #49 (line in Coconut source)
                if _coconut_match_check_0:  #49 (line in Coconut source)
                    x = _coconut_match_set_name_x  #49 (line in Coconut source)

                    return "Just " + str(x)  #49 (line in Coconut source)

            if not _coconut_match_check_0:  #50 (line in Coconut source)
                if _coconut_match_args_len == 1:  #50 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[0]  #50 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_2, Nothing):  #50 (line in Coconut source)
                        _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_2, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #50 (line in Coconut source)
                        if _coconut_match_temp_3 is not None:  #50 (line in Coconut source)
                            if not _coconut_match_kwargs:  #50 (line in Coconut source)
                                _coconut_match_check_0 = True  #50 (line in Coconut source)
                if _coconut_match_check_0:  #50 (line in Coconut source)

                    return "Nothing"  #50 (line in Coconut source)


            if _coconut_match_check_0 is False:  #47 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def describe:', _coconut_match_args, _coconut_match_kwargs)  #47 (line in Coconut source)




    assert describe(Just(1)) == "Just 1"  #52 (line in Coconut source)
    assert describe(nothing) == "Nothing"  #53 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_Maybe)  #35 (line in Coconut source)


def test_Either() -> None:  #56 (line in Coconut source)
    assert Left(10) < Right(1)  #57 (line in Coconut source)
    assert Left(1) != Right(1)  #58 (line in Coconut source)
    assert Left(1) < Left(2) < Right(0) < Right(1)  #59 (line in Coconut source)
    assert Left(2) == Left(2)  #60 (line in Coconut source)
    assert either(lambda x: x + 1, lambda x: x * 2, Left(2)) == 3  #61 (line in Coconut source)
    assert either(lambda x: x + 1, lambda x: x * 2, Right(2)) == 4  #62 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_Either)  #56 (line in Coconut source)


def test_Ordering() -> None:  #65 (line in Coconut source)
    assert lt == LT()  #66 (line in Coconut source)
    assert eq == EQ()  #67 (line in Coconut source)
    assert gt == GT()  #68 (line in Coconut source)
    assert lt < eq < gt  #69 (line in Coconut source)
    assert [fromEnum(x) for x in (lt, eq, gt)] == [0, 1, 2]  #70 (line in Coconut source)
    assert succ(lt) == eq == pred(gt)  #71 (line in Coconut source)
    assert succ(eq) == gt  #72 (line in Coconut source)
    assert pred(eq) == lt  #73 (line in Coconut source)
    assert toEnum(2, Ordering) == gt  #74 (line in Coconut source)
    assert minBound(Ordering) == lt == minBound(eq)  #75 (line in Coconut source)
    assert maxBound(Ordering) == gt  #76 (line in Coconut source)
    assert (list)(enumFrom(eq)) == [eq, gt]  #77 (line in Coconut source)
    assert (list)(enumFromTo(lt, gt)) == [lt, eq, gt]  #78 (line in Coconut source)
    assert (_coconut_op_U3c_U3e)(lt, gt) == lt  #79 (line in Coconut source)
    assert (_coconut_op_U3c_U3e)(eq, gt) == gt  #80 (line in Coconut source)
    assert mconcat([eq, eq, gt, lt]) == gt  #81 (line in Coconut source)
    assert and_(((isinstance)(raised(bad), ValueError) for bad in (_coconut_implicit_lambda(lambda _=None: succ(gt)), _coconut_implicit_lambda(lambda _=None: pred(lt)), _coconut_implicit_lambda(lambda _=None: toEnum(3, Ordering)))))  #82 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_Ordering)  #65 (line in Coconut source)


def test_Tuples() -> None:  #85 (line in Coconut source)
    assert fst((1, 2)) == 1 == snd((2, 1))  #86 (line in Coconut source)
    if TYPE_CHECKING:  # type: ignore  #87 (line in Coconut source)
        _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([(x + y) for [x, y] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  # type: ignore  #87 (line in Coconut source)
    else:  # type: ignore  #87 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  # type: ignore  #87 (line in Coconut source)
        def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  # type: ignore  #87 (line in Coconut source)
            _coconut_match_check_1 = False  # type: ignore  #87 (line in Coconut source)
            if TYPE_CHECKING:  # type: ignore  #87 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  # type: ignore  #87 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_sentinel  # type: ignore  #87 (line in Coconut source)
                x = _coconut_sentinel  # type: ignore  #87 (line in Coconut source)
                y = _coconut_sentinel  # type: ignore  #87 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  # type: ignore  #87 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  # type: ignore  #87 (line in Coconut source)
            if _coconut_match_args_len == 1:  # type: ignore  #87 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0]  # type: ignore  #87 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_4, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_4, _coconut.list) or _coconut.isinstance(_coconut_match_temp_4, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_4) == 2):  # type: ignore  #87 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_4[0]  # type: ignore  #87 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_4[1]  # type: ignore  #87 (line in Coconut source)
                    if not _coconut_match_kwargs:  # type: ignore  #87 (line in Coconut source)
                        _coconut_match_check_1 = True  # type: ignore  #87 (line in Coconut source)
            if _coconut_match_check_1:  # type: ignore  #87 (line in Coconut source)
                x = _coconut_match_set_name_x  # type: ignore  #87 (line in Coconut source)
                y = _coconut_match_set_name_y  # type: ignore  #87 (line in Coconut source)
            if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_4, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_4, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_4, _coconut.str_like_types)):  # type: ignore  #87 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'assert uncurry((+))((1, 2)) == 3 == curry(def ((x, y)) => x + y)(1, 2)  # type: ignore\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  # type: ignore  #87 (line in Coconut source)
            if _coconut_match_check_1 is False:  # type: ignore  #87 (line in Coconut source)
                raise _coconut_FunctionMatchError('assert uncurry((+))((1, 2)) == 3 == curry(def ((x, y)) => x + y)(1, 2)  # type: ignore', _coconut_match_args, _coconut_match_kwargs)  # type: ignore  #87 (line in Coconut source)
            return x + y  # type: ignore  #87 (line in Coconut source)

    assert uncurry((_coconut.operator.add))((1, 2)) == 3 == curry(((lambda _coconut_lambda_arg_0: ([(x + y) for [x, y] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0))(1, 2)  # type: ignore  #87 (line in Coconut source)
    assert curry(uncurry((_coconut_minus)))(3, 2) == 1  # type: ignore  #88 (line in Coconut source)
    assert curry_tuple is curry, _coconut_assert_msg('curry_tuple is curry', 'curry_tuple', curry_tuple, 'curry', curry)  #89 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_Tuples)  #85 (line in Coconut source)


def test_Ord() -> None:  #92 (line in Coconut source)
    assert compare(1, 2) == lt == compare(nothing, Just(1))  #93 (line in Coconut source)
    assert compare(2, 2) == eq == compare(Left(2), Left(2))  #94 (line in Coconut source)
    assert compare(2, 1) == gt == compare(Right(1), Left(0))  #95 (line in Coconut source)
    assert max(1, 2) == 2 == min(2, 3)  #96 (line in Coconut source)
    assert min(eq, gt) == eq == max(lt, eq)  #97 (line in Coconut source)
    assert max("a", "b") == "b"  #98 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_Ord)  #92 (line in Coconut source)


def test_Enum() -> None:  #101 (line in Coconut source)
    assert succ(5) == 6 == pred(7)  #102 (line in Coconut source)
    assert fromEnum(10) == 10  #103 (line in Coconut source)
    assert fromEnum("a") == 97  #104 (line in Coconut source)
    assert toEnum(98, str) == "b"  #105 (line in Coconut source)
    assert toEnum(1, bool) is True  #106 (line in Coconut source)
    assert (list)(_coconut_iter_getitem(enumFrom(2), _coconut.slice(None, 2))) == [2, 3]  #107 (line in Coconut source)
    assert (list)(_coconut_iter_getitem(enumFromThen(2, 4), _coconut.slice(None, 3))) == [2, 4, 6]  #108 (line in Coconut source)
    assert (list)(_coconut_iter_getitem(enumFromThen(10, 7), _coconut.slice(None, 3))) == [10, 7, 4]  #109 (line in Coconut source)
    assert (list)(enumFromTo(2, 4)) == [2, 3, 4]  #110 (line in Coconut source)
    assert (list)(enumFromThenTo(2, 4, 8)) == [2, 4, 6, 8] == (list)(enumFromThenTo(2, 4, 9))  #111 (line in Coconut source)
    assert (list)(enumFromThenTo(2, 4, 1)) == []  #112 (line in Coconut source)
    assert (list)(enumFromThenTo(4, 3, 1)) == [4, 3, 2, 1]  #113 (line in Coconut source)
    assert (list)(_coconut_iter_getitem(enumFromThen(1, 1), _coconut.slice(None, 3))) == [1, 1, 1] == (list)(_coconut_iter_getitem(enumFromThenTo(1, 1, 1), _coconut.slice(None, 3)))  #114 (line in Coconut source)
    assert (list)(enumFromTo(1, 1)) == [1,]  #115 (line in Coconut source)
    assert (list)(enumFromTo(3, 1)) == []  #116 (line in Coconut source)
# Chars enumerate to Strings
    assert enumFromTo("a", "e") == "abcde"  #118 (line in Coconut source)
    assert enumFromThenTo("a", "c", "i") == "acegi"  #119 (line in Coconut source)
# Haskell's (odd) semantics for floating-point enumerations
    assert (list)(enumFromTo(1.0, 2.5)) == [1.0, 2.0, 3.0]  #121 (line in Coconut source)
    assert (list)(enumFromThenTo(1.0, 1.5, 2.0)) == [1.0, 1.5, 2.0]  #122 (line in Coconut source)
    assert (list)(enumFromThenTo(5.0, 4.0, 3.0)) == [5.0, 4.0, 3.0]  #123 (line in Coconut source)
    assert (list)(enumFrom(False)) == [False, True]  #124 (line in Coconut source)
    assert (list)(enumFromThen(False, True)) == [False, True]  #125 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_Enum)  #101 (line in Coconut source)


def test_Bounded() -> None:  #128 (line in Coconut source)
    assert minBound(True) is False  #129 (line in Coconut source)
    assert maxBound(bool) is True  #130 (line in Coconut source)
    assert minBound(eq) == lt  #131 (line in Coconut source)
    assert maxBound(eq) == gt  #132 (line in Coconut source)
    assert minBound((False, gt)) == (False, lt)  #133 (line in Coconut source)
    assert maxBound((True, lt)) == (True, gt)  #134 (line in Coconut source)
    assert maxBound(int) == 2**63 - 1  #135 (line in Coconut source)
    assert minBound("x") == "\x00"  #136 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_Bounded)  #128 (line in Coconut source)


def test_Rational() -> None:  #139 (line in Coconut source)
    assert Rational(1, 3) == (over)(1, 3) == (_coconut_op_U25_U25)(1, 3)  #140 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_Rational)  #139 (line in Coconut source)


def test_Num() -> None:  #143 (line in Coconut source)
    assert negate(2) == -2  #144 (line in Coconut source)
    assert abs(-10) == 10 == abs(Fraction(10))  #145 (line in Coconut source)
    assert signum(0) == 0  #146 (line in Coconut source)
    assert signum(-2) == -1  #147 (line in Coconut source)
    assert signum(-2.5) == -1.0  #148 (line in Coconut source)
    assert signum(Fraction(2, 2)) == 1  #149 (line in Coconut source)
    assert fromInteger(10) == 10  #150 (line in Coconut source)
    assert subtract(2, 1) == -1  #151 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_Num)  #143 (line in Coconut source)


def test_Real() -> None:  #154 (line in Coconut source)
    assert toRational(10) == (over)(10, 1)  #155 (line in Coconut source)
    assert toRational((over)(1, 3)) == (over)(1, 3)  #156 (line in Coconut source)
    assert toRational(1.5) == (over)(3, 2)  #157 (line in Coconut source)
    assert realToFrac((over)(1, 2)) == 0.5  #158 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_Real)  #154 (line in Coconut source)


def test_Integral() -> None:  #161 (line in Coconut source)
    assert (isinstance)(10, int)  #162 (line in Coconut source)
    assert quot(10, 3) == 3 == div(10, 3)  #163 (line in Coconut source)
    assert rem(10, 3) == 1 == mod(10, 3)  #164 (line in Coconut source)
    assert div(-10, 3) == -4 == div(10, -3)  #165 (line in Coconut source)
    assert quot(-10, 3) == -3 == quot(10, -3)  #166 (line in Coconut source)
    assert mod(-10, 3) == 2  #167 (line in Coconut source)
    assert mod(10, -3) == -2  #168 (line in Coconut source)
    assert rem(-10, 3) == -1  #169 (line in Coconut source)
    assert rem(10, -3) == 1  #170 (line in Coconut source)
    assert quotRem(-10, -3) == (3, -1) == divMod(-10, -3)  #171 (line in Coconut source)
    assert quotRem(10, -3) == (-3, 1)  #172 (line in Coconut source)
    assert quotRem(-10, 3) == (-3, -1)  #173 (line in Coconut source)
    assert toInteger(10) == 10  #174 (line in Coconut source)
    assert power(2, 10) == 1024  #175 (line in Coconut source)
    assert fracPower(2.0, -1) == 0.5  #176 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_Integral)  #161 (line in Coconut source)


def test_Fractional() -> None:  #179 (line in Coconut source)
    assert recip((over)(2, 3)) == (over)(3, 2)  #180 (line in Coconut source)
    assert fromRational((over)(1, 3)) == (over)(1, 3)  #181 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_Fractional)  #179 (line in Coconut source)


def test_RealFrac() -> None:  #184 (line in Coconut source)
    assert properFraction((over)(10, 3)) == (3, (over)(1, 3))  #185 (line in Coconut source)
    assert properFraction(-3.5) == (-3, -0.5)  #186 (line in Coconut source)
    assert truncate((over)(4, 3)) == 1  #187 (line in Coconut source)
    assert round((over)(5, 3)) == 2  #188 (line in Coconut source)
    assert truncate((over)(-4, 3)) == -1  #189 (line in Coconut source)
    assert floor((over)(-4, 3)) == -2  #190 (line in Coconut source)
    assert round((over)(-4, 3)) == -1  #191 (line in Coconut source)
    assert ceiling((over)(-4, 3)) == -1  #192 (line in Coconut source)
    assert ceiling((over)(4, 3)) == 2  #193 (line in Coconut source)
    assert floor((over)(4, 3)) == 1  #194 (line in Coconut source)
# Haskell rounds halves to even
    assert round(2.5) == 2  #196 (line in Coconut source)
    assert round(3.5) == 4  #197 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_RealFrac)  #184 (line in Coconut source)


def test_RealFloat() -> None:  #200 (line in Coconut source)
    assert floatRadix(1.2) == 2  #201 (line in Coconut source)
    assert floatDigits(0.5) == 53  #202 (line in Coconut source)
    assert floatRange(0.1) == (-1021, 1024)  #203 (line in Coconut source)
    assert scaleFloat(1, 1.5) == 3  #204 (line in Coconut source)
    assert not isNegativeZero(0.0)  #205 (line in Coconut source)
    assert isNegativeZero(float("-0"))  #206 (line in Coconut source)
    assert isIEEE(0.9) is True  #207 (line in Coconut source)
    m, e = decodeFloat(1.5)  #208 (line in Coconut source)
    assert m * 2**e == 1.5 and m.bit_length() == 53  #209 (line in Coconut source)
    assert encodeFloat(m, e) == 1.5  #210 (line in Coconut source)
    assert decodeFloat(0.0) == (0, 0)  #211 (line in Coconut source)
    assert exponent(8.0) == 4  #212 (line in Coconut source)
    assert significand(8.0) == 0.5  #213 (line in Coconut source)
    assert isDenormalized(5e-324)  #214 (line in Coconut source)
    assert not isDenormalized(1.0)  #215 (line in Coconut source)
    assert isNaN(float("nan"))  #216 (line in Coconut source)
    assert isInfinite(float("inf"))  #217 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_RealFloat)  #200 (line in Coconut source)


def test_Numeric_functions() -> None:  #220 (line in Coconut source)
    assert even(2)  #221 (line in Coconut source)
    assert not even(3)  #222 (line in Coconut source)
    assert odd(3)  #223 (line in Coconut source)
    assert not odd(2)  #224 (line in Coconut source)
    assert gcd(4, 6) == 2 == gcd(-4, -6)  #225 (line in Coconut source)
    assert lcm(0, 2) == 0 == lcm(2, 0)  #226 (line in Coconut source)
    assert lcm(4, 6) == 12 == lcm(-4, -6)  #227 (line in Coconut source)
    assert fromIntegral(10) == 10  #228 (line in Coconut source)
    assert realToFrac(0.5) == 0.5  #229 (line in Coconut source)
    assert logBase(2, 8) == 3  #230 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_Numeric_functions)  #220 (line in Coconut source)


def test_Monoids() -> None:  #233 (line in Coconut source)
    assert mappend(Just([]), mempty) == Just([]) == mappend(mempty, Just([]))  #234 (line in Coconut source)
    assert mappend(nothing, Just([])) == Just([]) == mappend(Just([]), nothing)  #235 (line in Coconut source)
    assert mappend(nothing, pure([1,])) == Just([1,])  #236 (line in Coconut source)
    assert (_coconut_op_U3c_U3e)([1, 2], [3, 4]) == [1, 2, 3, 4]  #237 (line in Coconut source)
    assert (_coconut_op_U3c_U3e)("ab", "cd") == "abcd"  #238 (line in Coconut source)
    assert (_coconut_op_U3c_U3e)(Just([1, 2]), Just([3, 4])) == Just([1, 2, 3, 4])  #239 (line in Coconut source)
    assert (_coconut_op_U3c_U3e)(([1,], "a"), ([2,], "b")) == ([1, 2], "ab")  #240 (line in Coconut source)
    assert mconcat([[1,], [2, 3]]) == [1, 2, 3]  #241 (line in Coconut source)
    assert mconcat([]) == mempty  #242 (line in Coconut source)
    assert (_coconut_op_U3c_U3e)({1: "a"}, {1: "b", 2: "c"}) == {1: "a", 2: "c"}  #243 (line in Coconut source)
    assert (_coconut_op_U3c_U3e)({1}, {2}) == {1, 2}  #244 (line in Coconut source)
    assert ((_coconut_op_U3c_U3e)(show, (_coconut_implicit_lambda(lambda _=None: "!"))))(1) == "1!"  #245 (line in Coconut source)
    assert (asTypeOf)(mempty, ([1,], "a")) == ([], "")  #246 (line in Coconut source)
    assert (_coconut_op_U3c_U3e)(None, None) is None  #247 (line in Coconut source)
    try:  #248 (line in Coconut source)
        mappend(1, 2)  #249 (line in Coconut source)
    except TypeError:  #250 (line in Coconut source)
        pass  #251 (line in Coconut source)
    else:  #252 (line in Coconut source)
        assert False  #253 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_Monoids)  #233 (line in Coconut source)


def test_Functor() -> None:  #256 (line in Coconut source)
    assert fmap(error, nothing) == nothing  #257 (line in Coconut source)
    assert (_coconut_op_U3c_U24_U3e)(_coconut_partial((_coconut.operator.add), 1), Just(2)) == Just(3)  #258 (line in Coconut source)
    assert fmap(_coconut_partial((_coconut.operator.add), 1), Left(10)) == Left(10)  #259 (line in Coconut source)
    assert fmap(_coconut_partial((_coconut.operator.add), 1), Right(10)) == Right(11)  #260 (line in Coconut source)
    assert fmap(_coconut_partial((_coconut.operator.add), 1), [1, 2, 3]) == [2, 3, 4]  #261 (line in Coconut source)
    assert fmapConst(10, [1, 2, 3]) == [10, 10, 10]  #262 (line in Coconut source)
    assert fmap(_coconut_partial((_coconut.operator.add), 1), _coconut.frozenset([1, 2])) == _coconut.frozenset([2, 3])  #263 (line in Coconut source)
    assert fmap(lambda x: x + 1, lambda x: x * 2)(3) == 7  #264 (line in Coconut source)
    assert (_coconut_op_U3c_U26_U3e)(Just(1), (_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ()))) == Just(2)  #265 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_Functor)  #256 (line in Coconut source)


def test_Applicative() -> None:  #268 (line in Coconut source)
    assert pure("12") == (fmap)(lambda s: s + "2", pure("1"))  #269 (line in Coconut source)
    assert (_coconut_op_U3c_U2a_U3e)(nothing, Just(10)) == nothing  #270 (line in Coconut source)
    assert (_coconut_op_U3c_U2a_U3e)(Just(_coconut_partial((_coconut.operator.add), 1)), Just(2)) == Just(3)  #271 (line in Coconut source)
    assert (_coconut_op_U3c_U2a_U3e)([_coconut_partial((_coconut.operator.add), 1), _coconut_partial((_coconut.operator.mul), 3)], [10, 20, 30]) == [11, 21, 31, 30, 60, 90]  #272 (line in Coconut source)
    assert (_coconut_op_U3c_U2a_U3e)((_coconut_partial((_coconut.operator.add), 1), _coconut_partial((_coconut.operator.mul), 3)), (10, 20, 30)) == (11, 21, 31, 30, 60, 90)  #273 (line in Coconut source)
    assert (_coconut_op_U3c_U2a_U3e)(pure(error), nothing) == nothing  #274 (line in Coconut source)
    assert (_coconut_op_U3c_U2a_U3e)(pure((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ()))), Just(2)) == Just(3)  #275 (line in Coconut source)
    assert (_coconut_op_U3c_U2a_U3e)(pure((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ()))), Left(10)) == Left(10)  #276 (line in Coconut source)
    assert (_coconut_op_U3c_U2a_U3e)(pure((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ()))), [1, 2, 3]) == [2, 3, 4]  #277 (line in Coconut source)
    assert (_coconut_op_U3c_U2a_U3e)(pure(_coconut_partial((_coconut.operator.add), 1)), _coconut.frozenset([1, 2])) == _coconut.frozenset([2, 3])  #278 (line in Coconut source)
    assert (_coconut_op_U3c_U2a_U3e)(fail("derp"), Right(1)) == Left("derp")  #279 (line in Coconut source)
    assert seqAr(nothing, Just(1)) == nothing  #280 (line in Coconut source)
    assert seqAl(Just(1), nothing) == nothing  #281 (line in Coconut source)
    assert seqAr(Just(1), Just(2)) == Just(2) == seqAl(Just(2), Just(1))  #282 (line in Coconut source)
    assert seqAr([1, 2], [3, 4]) == [3, 4, 3, 4]  #283 (line in Coconut source)
    assert liftA2((_coconut.operator.add), [1, 2, 3], [10, 20, 30]) == [11, 21, 31, 12, 22, 32, 13, 23, 33]  #284 (line in Coconut source)
    assert liftA2((_coconut_comma_op), Just(1), Just("a")) == Just((1, "a"))  #285 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_Applicative)  #268 (line in Coconut source)


def test_Monad() -> None:  #288 (line in Coconut source)
    assert nothing == (_coconut_op_U3e_U3e_U3e_U3d)(nothing, Just)  #289 (line in Coconut source)
    assert nothing == bindFrom(Just, nothing)  #290 (line in Coconut source)
    assert Just(2) == (_coconut_op_U3e_U3e_U3e_U3d)(Just(1), (lambda x: Just(x + 1)))  #291 (line in Coconut source)
    assert Left(2) == (_coconut_op_U3e_U3e_U3e_U3d)(Left(2), Right)  #292 (line in Coconut source)
    assert Left(2) == bindFrom(Right, Left(2))  #293 (line in Coconut source)
    assert Left(2) == (_coconut_op_U3e_U3e_U3e_U3d)(Right(2), Left)  #294 (line in Coconut source)
    assert Just(2) == (_coconut_op_U3e_U3e_U3e)(Just(1), Just(2))  #295 (line in Coconut source)
    assert nothing == (_coconut_op_U3e_U3e_U3e)(nothing, Just(2))  #296 (line in Coconut source)
    assert Right(2) == (_coconut_op_U3e_U3e_U3e)(Right(1), Right(2))  #297 (line in Coconut source)
    assert Left(1) == (_coconut_op_U3e_U3e_U3e)(Left(1), Right(2))  #298 (line in Coconut source)
    assert [] == (_coconut_op_U3e_U3e_U3e)([], [1,])  #299 (line in Coconut source)
    assert fail("derp") == (fmap)(_coconut_partial((_coconut.operator.add), 1), fail("derp"))  #300 (line in Coconut source)
    assert nothing == (_coconut_op_U3e_U3e_U3e_U3d)(Just(1), _coconut_forward_compose(str, fail))  #301 (line in Coconut source)
    assert Left(1) == (_coconut_op_U3e_U3e_U3e_U3d)(Left(1), _coconut_forward_compose(str, fail))  #302 (line in Coconut source)
    assert Left("1") == (_coconut_op_U3e_U3e_U3e_U3d)(Right(1), _coconut_forward_compose(str, fail))  #303 (line in Coconut source)
    assert [] == (_coconut_op_U3e_U3e_U3e_U3d)([1, 2], _coconut_forward_compose(str, fail))  #304 (line in Coconut source)
    assert Just(1) == (_coconut_op_U3e_U3e_U3e_U3d)(Just(1), return_)  #305 (line in Coconut source)
    assert Just(2) == (_coconut_op_U3e_U3e_U3e_U3d)(Just(1), (lambda _: return_(2)))  #306 (line in Coconut source)
    assert nothing == (_coconut_op_U3e_U3e_U3e_U3d)(nothing, return_)  #307 (line in Coconut source)
    assert [1,] == (_coconut_op_U3e_U3e_U3e_U3d)([1,], return_)  #308 (line in Coconut source)
    assert [2, 3] == (_coconut_op_U3e_U3e_U3e_U3d)([1, 2], (lambda x: return_(x + 1)))  #309 (line in Coconut source)
    assert [1, 10, 2, 20] == (_coconut_op_U3e_U3e_U3e_U3d)([1, 2], (lambda x: [x, x * 10]))  #310 (line in Coconut source)
    assert [] == (_coconut_op_U3e_U3e_U3e_U3d)([], return_)  #311 (line in Coconut source)
    assert Right(1) == (_coconut_op_U3e_U3e_U3e_U3d)(Right(1), return_)  #312 (line in Coconut source)
    assert Right(2) == (_coconut_op_U3e_U3e_U3e_U3d)(Right(1), (lambda x: return_(x + 1)))  #313 (line in Coconut source)
    assert join(return_(return_(5))) == return_(5)  #314 (line in Coconut source)
    assert Just(1) == join(Just(Just(1)))  #315 (line in Coconut source)
    assert nothing == join(Just(nothing))  #316 (line in Coconut source)
    assert nothing == join(nothing)  #317 (line in Coconut source)
    assert [1, 2, 3, 4, 5, 6] == join([[1, 2, 3], [], [4,], [5, 6]])  #318 (line in Coconut source)
    assert [1,] == join([fail("derp"), return_(1)])  #319 (line in Coconut source)
    safe_recip = (lambda x: nothing if x == 0 else Just(1 / x))  #320 (line in Coconut source)
    assert ((_coconut_op_U3e_U3d_U3e)(safe_recip, safe_recip))(4) == Just(4.0)  #321 (line in Coconut source)
    assert ((_coconut_op_U3e_U3d_U3e)(safe_recip, safe_recip))(0) == nothing  #322 (line in Coconut source)
    glob = [1,]  #323 (line in Coconut source)

    @_coconut_tco  #325 (line in Coconut source)
    def mutate_glob(x: int) -> Maybe[int]:  #325 (line in Coconut source)
        glob[0] = 2  # NOQA (deliberate mutation to check that bind doesn't call the function)  #326 (line in Coconut source)
        return _coconut_tail_call_of(Just)(glob[0])  #327 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(mutate_glob, None, lambda: {"int": lambda: int, "Maybe": lambda: Maybe})  #325 (line in Coconut source)


    assert nothing == (_coconut_op_U3e_U3e_U3e_U3d)(nothing, mutate_glob)  #329 (line in Coconut source)
    assert glob[0] == 1, _coconut_assert_msg('glob[0] == 1', 'glob[0]', glob[0])  #330 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_Monad)  #288 (line in Coconut source)


def test_do() -> None:  #333 (line in Coconut source)
    assert Left(3) == do([  #334 (line in Coconut source)
        Right(1),  #335 (line in Coconut source)
        Right(2),  #336 (line in Coconut source)
        Left(3),  #337 (line in Coconut source)
        Right(4)],  #338 (line in Coconut source)
        lambda *xs: error(repr(xs)))  #339 (line in Coconut source)
    @_coconut_partial(do, [Right(1), Right(2)])  #340 (line in Coconut source)
    @_coconut_tco  #341 (line in Coconut source)
    def right3(x: int, y: int) -> Either[T.Any, int]:  #341 (line in Coconut source)
        return _coconut_tail_call_of(Right)(x + y)  #341 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(right3, None, lambda: {"int": lambda: int, "Either": lambda: Either, "T": lambda: T})  #340 (line in Coconut source)


    assert right3 == Right(3)  #342 (line in Coconut source)

    @do  #344 (line in Coconut source)
    def safe_div(x: int, y: int) -> T.Generator[T.Any, T.Any, float]:  #345 (line in Coconut source)
        a = yield Just(x)  #346 (line in Coconut source)
        b = yield (nothing if y == 0 else Just(y))  #347 (line in Coconut source)
        return a / b  #348 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(safe_div, None, lambda: {"int": lambda: int, "T": lambda: T, "float": lambda: float})  #344 (line in Coconut source)


    assert safe_div(6, 3) == Just(2.0)  #350 (line in Coconut source)
    assert safe_div(6, 0) == nothing  #351 (line in Coconut source)

    @do  #353 (line in Coconut source)
    def pairs() -> T.Generator[T.Any, T.Any, (_coconut.typing.Tuple[int, str])]:  #354 (line in Coconut source)
        x = yield [1, 2]  #355 (line in Coconut source)
        y = yield ["a", "b"]  #356 (line in Coconut source)
        return (x, y)  #357 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(pairs, None, lambda: {"T": lambda: T, "_coconut": lambda: _coconut, "int": lambda: int, "str": lambda: str})  #353 (line in Coconut source)


    assert pairs() == [(1, "a"), (1, "b"), (2, "a"), (2, "b")]  #359 (line in Coconut source)

    @do  #361 (line in Coconut source)
    def pythagorean(n: int) -> T.Generator[T.Any, T.Any, (_coconut.typing.Tuple[int, int, int])]:  #362 (line in Coconut source)
        a = yield (list)(range(1, n))  #363 (line in Coconut source)
        b = yield (list)(range(a, n))  #364 (line in Coconut source)
        c = yield (list)(range(b, n))  #365 (line in Coconut source)
        yield guard(a**2 + b**2 == c**2)  #366 (line in Coconut source)
        return (a, b, c)  #367 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(pythagorean, None, lambda: {"int": lambda: int, "T": lambda: T, "_coconut": lambda: _coconut})  #361 (line in Coconut source)


    assert pythagorean(14) == [(3, 4, 5), (5, 12, 13), (6, 8, 10)]  #369 (line in Coconut source)

    @do  #371 (line in Coconut source)
    def no_binds() -> T.Generator[T.Any, T.Any, int]:  #372 (line in Coconut source)
        return 1  #373 (line in Coconut source)
        yield  #374 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(no_binds, None, lambda: {"T": lambda: T, "int": lambda: int})  #371 (line in Coconut source)


    assert no_binds() == pure(1)  #376 (line in Coconut source)
    assert (asTypeOf)(no_binds(), [0,]) == [1,]  #377 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_do)  #333 (line in Coconut source)


def test_Alternative() -> None:  #380 (line in Coconut source)
    assert (_coconut_op_U3c_U7c_U3e)(nothing, Just(1)) == Just(1)  #381 (line in Coconut source)
    assert (_coconut_op_U3c_U7c_U3e)(Just(2), Just(1)) == Just(2)  #382 (line in Coconut source)
    assert (_coconut_op_U3c_U7c_U3e)([1,], [2,]) == [1, 2]  #383 (line in Coconut source)
    assert (_coconut_op_U3c_U7c_U3e)(Left(1), Right(2)) == Right(2)  #384 (line in Coconut source)
    assert (_coconut_op_U3c_U7c_U3e)(empty, Just(1)) == Just(1)  #385 (line in Coconut source)
    assert (_coconut_op_U3c_U7c_U3e)(Just(1), empty) == Just(1)  #386 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_Alternative)  #380 (line in Coconut source)


def test_Foldable() -> None:  #389 (line in Coconut source)
    assert sequence_([[1,], [2,], [3,]]) == [(),]  #390 (line in Coconut source)
    assert sequence_([[1,], [], [3,]]) == []  #391 (line in Coconut source)
    assert sequence_([Just(1), Just(2), Just(3)]) == Just(())  #392 (line in Coconut source)
    assert sequence_([Just(1), nothing, Just(3)]) == nothing  #393 (line in Coconut source)
    assert sequence_([Right(1), Right(2), Right(3)]) == Right(())  #394 (line in Coconut source)
    assert sequence_([Right(1), Left(2), Right(3)]) == Left(2)  #395 (line in Coconut source)
    assert mapM_(Just, [1, 2, 3]) == Just(())  #396 (line in Coconut source)
    assert foldMap(lambda x: [x, x], [[1,], [2, 3]]) == [[1,], [1,], [2, 3], [2, 3]]  #397 (line in Coconut source)
    assert foldMap(lambda x: [x,], Just(1)) == [1,]  #398 (line in Coconut source)
    assert foldr((_coconut.operator.pow), 2, [1, 2, 3]) == 1  #399 (line in Coconut source)
    assert foldl((_coconut.operator.pow), 2, [1, 2, 3]) == 64  #400 (line in Coconut source)
    assert (list)(foldr(cons, [], [2, 3, 4])) == [2, 3, 4]  #401 (line in Coconut source)
    assert (list)(foldl(flip(cons), [], [2, 3, 4])) == [4, 3, 2]  #402 (line in Coconut source)
    assert foldr1((_coconut_minus), [10, 4, 3]) == 9  #403 (line in Coconut source)
    assert foldl1((_coconut_minus), [10, 4, 3]) == 3  #404 (line in Coconut source)
    assert null([])  #405 (line in Coconut source)
    assert not null([1,])  #406 (line in Coconut source)
    assert null(nothing)  #407 (line in Coconut source)
    assert not null(Just(1))  #408 (line in Coconut source)
    assert null(Left(1))  #409 (line in Coconut source)
    assert null(iter(()))  #410 (line in Coconut source)
    assert length([]) == 0  #411 (line in Coconut source)
    assert length([1, 2, 3]) == 3  #412 (line in Coconut source)
    assert length(Just(1)) == 1  #413 (line in Coconut source)
    assert length(Left(1)) == 0  #414 (line in Coconut source)
    assert length({1: "a", 2: "b"}) == 2  #415 (line in Coconut source)
    assert length((x for x in range(5))) == 5  #416 (line in Coconut source)
    assert (elem)(1, [1, 2, 3])  #417 (line in Coconut source)
    assert not ((elem)(1, [2, 3]))  #418 (line in Coconut source)
    assert (elem)(1, Just(1))  #419 (line in Coconut source)
    assert (elem)("a", {1: "a"})  #420 (line in Coconut source)
    assert maximum([1, 2, 3]) == 3  #421 (line in Coconut source)
    assert minimum([1, 2, 3]) == 1  #422 (line in Coconut source)
    assert sum([2, 3, 4]) == 9  #423 (line in Coconut source)
    assert product([2, 3, 4]) == 24  #424 (line in Coconut source)
    assert sum(Just(3)) == 3  #425 (line in Coconut source)
    assert product([]) == 1  #426 (line in Coconut source)
    assert (list)(toList(Just(1))) == [1,]  #427 (line in Coconut source)
    assert (list)(toList(Right(1))) == [1,]  #428 (line in Coconut source)
    assert (list)(toList(Left(1))) == []  #429 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_Foldable)  #389 (line in Coconut source)


@pytest.mark.parametrize("_sequence", [sequenceA, sequence])  #432 (line in Coconut source)
def test_sequence(_sequence: T.Any) -> None:  #433 (line in Coconut source)
    assert _sequence([Just(1), nothing, Just(3)]) == nothing  #434 (line in Coconut source)
    assert _sequence([Right(1), Right(2), Left(3), Right(4)]) == Left(3)  #435 (line in Coconut source)
    assert _sequence([[1, 2, 3], [], [4,], [5, 6]]) == []  #436 (line in Coconut source)
    assert _sequence([Just(1), Just(2), Just(3)]) == Just([1, 2, 3])  #437 (line in Coconut source)
    assert _sequence((Just(1), Just(2))) == Just((1, 2))  #438 (line in Coconut source)
    assert _sequence([Right(1), Right(2), Right(3)]) == Right([1, 2, 3])  #439 (line in Coconut source)
    assert _sequence([[1, 2], [3,]]) == [[1, 3], [2, 3]]  #440 (line in Coconut source)
    assert _sequence(Just([1, 2])) == [Just(1), Just(2)]  #441 (line in Coconut source)
    assert (asTypeOf)(_sequence(nothing), []) == [nothing,]  #442 (line in Coconut source)
    assert _sequence({"a": Just(1), "b": Just(2)}) == Just({"a": 1, "b": 2})  #443 (line in Coconut source)
    assert (asTypeOf)(_sequence([]), Just(None)) == Just([])  #444 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_sequence)  #432 (line in Coconut source)


@pytest.mark.parametrize("_traverse", [traverse, mapM])  #447 (line in Coconut source)
def test_traverse(_traverse: T.Any) -> None:  #448 (line in Coconut source)
    assert _traverse(lambda x: [x,], [1, 2, 3]) == [[1, 2, 3],]  #449 (line in Coconut source)
    assert _traverse(Just, [Just(1), nothing, Just(2)]) == Just([Just(1), nothing, Just(2)])  #450 (line in Coconut source)
    assert _traverse(lambda x: Just(x) if x > 0 else nothing, [1, 2]) == Just([1, 2])  #451 (line in Coconut source)
    assert _traverse(lambda x: Just(x) if x > 0 else nothing, [1, 0]) == nothing  #452 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_traverse)  #447 (line in Coconut source)


def test_Miscellaneous_functions() -> None:  #455 (line in Coconut source)
    assert id(10) == 10  #456 (line in Coconut source)
    assert const(10)(5) == 10  #457 (line in Coconut source)
    def _coconut_lambda_1(x: int):  #458 (line in Coconut source)
        return x + 1  #458 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_1, None, lambda: {"int": lambda: int})  #458 (line in Coconut source)



    assert ((dot)(abs, (_coconut_lambda_1)))(-3) == 2  #458 (line in Coconut source)
    assert flip((_coconut_minus))(10, 5) == -5  #459 (line in Coconut source)
    assert (apply)(abs, -2) == 2 == (_coconut_op_U24_U24)(abs, -2)  #460 (line in Coconut source)
    assert of((_coconut.operator.truediv), 6)(2) == 3  #461 (line in Coconut source)
    assert of(lambda x, y, z: (x, y, z), 1, 2)(3) == (1, 2, 3)  #462 (line in Coconut source)
    assert until(lambda x: x < 0, _coconut_partial(subtract, 1), 10) == -1  #463 (line in Coconut source)
    assert until(lambda x: x > 10**5, (_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())), 0) == 10**5 + 1  #464 (line in Coconut source)
    assert asTypeOf(5, 10) == 5  #465 (line in Coconut source)
    assert asTypeOf(pure([]), nothing) == Just([])  #466 (line in Coconut source)
    assert asTypeOf(fail("herp"), Right(1)) == Left("herp")  #467 (line in Coconut source)
    assert asTypeOf(mempty, Just([])) == nothing  #468 (line in Coconut source)

    class Test(_coconut.collections.namedtuple("Test", ('x',))):  #470 (line in Coconut source)
        __slots__ = ()  #470 (line in Coconut source)
        _coconut_is_data = True  #470 (line in Coconut source)
        __match_args__ = ('x',)  #470 (line in Coconut source)
        def __add__(self, other): return _coconut.NotImplemented  #470 (line in Coconut source)
        def __mul__(self, other): return _coconut.NotImplemented  #470 (line in Coconut source)
        def __rmul__(self, other): return _coconut.NotImplemented  #470 (line in Coconut source)
        __ne__ = _coconut.object.__ne__  #470 (line in Coconut source)
        def __eq__(self, other):  #470 (line in Coconut source)
            return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #470 (line in Coconut source)
        def __hash__(self):  #470 (line in Coconut source)
            return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #470 (line in Coconut source)
        if not TYPE_CHECKING:  #470 (line in Coconut source)
            _make = _coconut.classmethod(_coconut.data_fields_make)  #470 (line in Coconut source)
            _replace = _coconut.data_fields_replace  #470 (line in Coconut source)
            _asdict = _coconut.data_fields_asdict  #470 (line in Coconut source)
            __repr__ = _coconut.data_fields_repr  #470 (line in Coconut source)
            __replace__ = _coconut.data_copy_replace  #470 (line in Coconut source)
            if _coconut.namedtuple_fields_use_overrides: (x,) = _coconut.data_field_getters(1)  #470 (line in Coconut source)
            __reduce__ = _coconut_data_reduce  #470 (line in Coconut source)

        @staticmethod  #471 (line in Coconut source)
        @_coconut_tco  #472 (line in Coconut source)
        def __mempty__() -> T.Any:  #472 (line in Coconut source)
            return _coconut_tail_call_of(pure)(0)  #472 (line in Coconut source)


        @staticmethod  #474 (line in Coconut source)
        @_coconut_tco  #475 (line in Coconut source)
        def __pure__(x: T.Any) -> Test:  #475 (line in Coconut source)
            return _coconut_tail_call_of(Test)(x)  #475 (line in Coconut source)


        if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), {"T": lambda: T, "Test": lambda: Test}, data_fields=('x',))  #475 (line in Coconut source)

    assert (asTypeOf)(mempty, Test(1)) == Test(0)  #477 (line in Coconut source)
    errs = [raised(lambda: raise_error("derp")) for raise_error in [error, errorWithoutStackTrace]]  #478 (line in Coconut source)
    assert and_(((isinstance)(err, ErrorCall) and str(err) == "derp" for err in errs)), errs  #479 (line in Coconut source)
    try:  #480 (line in Coconut source)
        undefined + 1  # pyright: ignore  #481 (line in Coconut source)
    except ErrorCall:  #482 (line in Coconut source)
        pass  #483 (line in Coconut source)
    except TypeError:  #484 (line in Coconut source)
        pass  #485 (line in Coconut source)
    else:  #486 (line in Coconut source)
        assert False  #487 (line in Coconut source)
    try:  #488 (line in Coconut source)
        bool(undefined)  #489 (line in Coconut source)
    except ErrorCall:  #490 (line in Coconut source)
        pass  #491 (line in Coconut source)
    else:  #492 (line in Coconut source)
        assert False  #493 (line in Coconut source)
    assert repr(undefined) == "undefined"  #494 (line in Coconut source)
    assert seq(1, 2) == 2  #495 (line in Coconut source)
    assert (cbv)(abs, -2) == 2  #496 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_Miscellaneous_functions)  #455 (line in Coconut source)


def test_currying() -> None:  #499 (line in Coconut source)
    assert curried((_coconut.operator.add))(1)(2) == 3 == curried((_coconut.operator.add))(1, 2)  #500 (line in Coconut source)
    add3 = curried(lambda x, y, z: x + y + z)  #501 (line in Coconut source)
    assert add3(1)(2)(3) == add3(1, 2)(3) == add3(1)(2, 3) == add3(1, 2, 3) == 6  #502 (line in Coconut source)
    assert uncurried(curried((_coconut.operator.add)))(1, 2) == 3  #503 (line in Coconut source)
    assert uncurried(lambda x: lambda y: x - y)(3, 2) == 1  #504 (line in Coconut source)
    assert of(lambda x: lambda y: x * y, 2, 3) == 6  #505 (line in Coconut source)
    assert of(lambda x, y=1: x + y, 1, y=2) == 3  #506 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_currying)  #499 (line in Coconut source)


def test_List_operations() -> None:  #509 (line in Coconut source)
    assert (list)(cons(1, [2, 3])) == [1, 2, 3]  #510 (line in Coconut source)
    assert (list)(map(_coconut_partial((_coconut.operator.add), 1), [1, 2, 3])) == [2, 3, 4]  #511 (line in Coconut source)
    assert (list)((_coconut_op_U2b_U2b)([1, 2], [3, 4])) == [1, 2, 3, 4]  #512 (line in Coconut source)
    assert (_coconut_op_U2b_U2b)("ab", "cd") == "abcd"  #513 (line in Coconut source)
    assert (list)(filter(lambda x: x > 1, [1, 2, 3])) == [2, 3]  #514 (line in Coconut source)
    assert filter(((lambda _coconut_obj: _coconut_obj.isupper()) if TYPE_CHECKING else _coconut.operator.methodcaller("isupper")), "aBcD") == "BD"  #515 (line in Coconut source)
    assert head([1, 2, 3]) == 1  #516 (line in Coconut source)
    assert last([1, 2, 3]) == 3  #517 (line in Coconut source)
    assert tail([1, 2, 3]) == [2, 3]  #518 (line in Coconut source)
    assert init([1, 2, 3]) == [1, 2]  #519 (line in Coconut source)
    assert (_coconut_op_U21_U21)([1, 2, 3], 1) == 2 == (at)(_coconut_reiterable(_coconut_func() for _coconut_func in (lambda: 1, lambda: 2, lambda: 3)), 1)  #520 (line in Coconut source)
    assert reverse([1, 2, 3]) == [3, 2, 1]  #521 (line in Coconut source)
    assert reverse("abc") == "cba"  #522 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_List_operations)  #509 (line in Coconut source)


def test_Special_folds() -> None:  #525 (line in Coconut source)
    assert and_([True, True])  #526 (line in Coconut source)
    assert or_([False, True])  #527 (line in Coconut source)
    assert any(_coconut_partial((_coconut.operator.eq), 2), [1, 2, 3])  #528 (line in Coconut source)
    assert not all(_coconut_partial((_coconut.operator.eq), 2), [1, 2, 3])  #529 (line in Coconut source)
    assert (list)(concat([])) == []  #530 (line in Coconut source)
    assert (list)(concat([[],])) == []  #531 (line in Coconut source)
    assert (list)(concat([[1,], [2, 3]])) == [1, 2, 3]  #532 (line in Coconut source)
    assert (list)(concatMap(lambda x: [x, x], [1, 2])) == [1, 1, 2, 2]  #533 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_Special_folds)  #525 (line in Coconut source)


def test_Scans() -> None:  #536 (line in Coconut source)
    assert (list)(scanl((_coconut.operator.add), 0, [1, 2, 3])) == [0, 1, 3, 6]  #537 (line in Coconut source)
    assert (list)(scanl1((_coconut.operator.add), [1, 2, 3])) == [1, 3, 6]  #538 (line in Coconut source)
    assert (list)(scanr((_coconut.operator.add), 0, [1, 2, 3])) == [6, 5, 3, 0]  #539 (line in Coconut source)
    assert (list)(scanr1((_coconut.operator.add), [1, 2, 3])) == [6, 5, 3]  #540 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_Scans)  #536 (line in Coconut source)


def test_Infinite_lists() -> None:  #543 (line in Coconut source)
    assert (list)((take)(3, iterate(_coconut_partial(subtract, 1), 3))) == [3, 2, 1]  #544 (line in Coconut source)
    assert (list)(_coconut_iter_getitem(repeat(1), _coconut.slice(None, 3))) == [1, 1, 1] == replicate(3, 1)  #545 (line in Coconut source)
    assert (list)(_coconut_iter_getitem(cycle([1, 2]), _coconut.slice(None, 4))) == [1, 2, 1, 2]  #546 (line in Coconut source)
    assert (list)(take(5, (map)(lambda x: x * x, enumFrom(1)))) == [1, 4, 9, 16, 25]  #547 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_Infinite_lists)  #543 (line in Coconut source)


def test_Sublists() -> None:  #550 (line in Coconut source)
    assert take(2, [1, 2, 3]) == [1, 2]  #551 (line in Coconut source)
    assert drop(2, [1, 2, 3]) == [3,]  #552 (line in Coconut source)
    assert take(-1, [1,]) == []  #553 (line in Coconut source)
    assert (fmap)(list, splitAt(2, [1, 2, 3, 4])) == ([1, 2], [3, 4])  #554 (line in Coconut source)
    assert (list)(takeWhile(lambda x: x < 2, [0, 1, 2, 3])) == [0, 1]  #555 (line in Coconut source)
    assert (list)(dropWhile(lambda x: x < 2, [0, 1, 2, 3])) == [2, 3]  #556 (line in Coconut source)
    assert span(lambda x: x < 2, [0, 1, 2, 3]) == ([0, 1], [2, 3])  #557 (line in Coconut source)
    assert break_(lambda x: x > 2, [1, 2, 3]) == ([1, 2], [3,])  #558 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_Sublists)  #550 (line in Coconut source)


def test_Searching_lists() -> None:  #561 (line in Coconut source)
    assert (notElem)(10, [1, 2, 3])  #562 (line in Coconut source)
    assert lookup("b", [("a", 1), ("b", 2), ("c", 3)]) == Just(2)  #563 (line in Coconut source)
    assert lookup("b", [("a", 1),]) == nothing  #564 (line in Coconut source)
    assert lookup("a", []) == nothing  #565 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_Searching_lists)  #561 (line in Coconut source)


def test_Zipping_and_unzipping_lists() -> None:  #568 (line in Coconut source)
    assert (list)(zip([1, 2], [3, 4])) == [(1, 3), (2, 4)]  #569 (line in Coconut source)
    assert unzip([(1, 3), (2, 4)]) == ([1, 2], [3, 4])  #570 (line in Coconut source)
    assert (list)(zip3([1, 2], [3, 4], [5, 6])) == [(1, 3, 5), (2, 4, 6)]  #571 (line in Coconut source)
    assert unzip3([(1, 3, 5), (2, 4, 6)]) == ([1, 2], [3, 4], [5, 6])  #572 (line in Coconut source)
    assert (list)(zipWith((_coconut.operator.add), [1, 2], [10, 20])) == [11, 22]  #573 (line in Coconut source)
    assert (list)(zipWith3(lambda x, y, z: x + y + z, [1, 2], [10, 20], [100, 200])) == [111, 222]  #574 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_Zipping_and_unzipping_lists)  #568 (line in Coconut source)


def test_Functions_on_strings() -> None:  #577 (line in Coconut source)
    assert lines("\nabc\ndef\n") == ["", "abc", "def"]  #578 (line in Coconut source)
    assert lines("") == []  #579 (line in Coconut source)
    assert lines("a\n\nb") == ["a", "", "b"]  #580 (line in Coconut source)
    assert words(" abc def ") == ["abc", "def"]  #581 (line in Coconut source)
    assert unlines(["abc", "def"]) == "abc\ndef\n"  #582 (line in Coconut source)
    assert unlines(["abc",]) == "abc\n"  #583 (line in Coconut source)
    assert unlines([]) == ""  #584 (line in Coconut source)
    assert unwords(["abc", "def"]) == "abc def"  #585 (line in Coconut source)
    assert unwords(["abc",]) == "abc"  #586 (line in Coconut source)
    assert unwords([]) == ""  #587 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_Functions_on_strings)  #577 (line in Coconut source)


def test_Show() -> None:  #590 (line in Coconut source)
    assert show(1) == "1"  #591 (line in Coconut source)
    assert show("abc") == '"abc"'  #592 (line in Coconut source)
    assert show('a"b\n') == '"a\\"b\\n"'  #593 (line in Coconut source)
    assert show(Just(-1)) == "Just (-1)"  #594 (line in Coconut source)
    assert show(Just(Just([1, 2]))) == "Just (Just [1,2])"  #595 (line in Coconut source)
    assert show(Left((1, "a"))) == 'Left (1,"a")'  #596 (line in Coconut source)
    assert show(nothing) == "Nothing"  #597 (line in Coconut source)
    assert show([lt, eq, gt]) == "[LT,EQ,GT]"  #598 (line in Coconut source)
    assert show(True) == "True"  #599 (line in Coconut source)
    assert show(None) == "()" == show(())  #600 (line in Coconut source)
    assert show((over)(1, 3)) == "1 % 3"  #601 (line in Coconut source)
    assert show(Just((over)(-1, 3))) == "Just ((-1) % 3)"  #602 (line in Coconut source)
    assert show(0.1) == "0.1"  #603 (line in Coconut source)
    assert show(0.01) == "1.0e-2"  #604 (line in Coconut source)
    assert show(1e7) == "1.0e7"  #605 (line in Coconut source)
    assert show(1234567.0) == "1234567.0"  #606 (line in Coconut source)
    assert show(-1.5) == "-1.5"  #607 (line in Coconut source)
    assert show(float("inf")) == "Infinity"  #608 (line in Coconut source)
    assert show({1: "a"}) == 'fromList [(1,"a")]'  #609 (line in Coconut source)
    assert show("\xe9" + "1") == '"\\233\\&1"'  #610 (line in Coconut source)
    assert show("123") == '"123"'  #611 (line in Coconut source)
    assert show("\x0eH\x0f1") == r'"\SO\&H\SI1"'  #612 (line in Coconut source)
    assert show(pure(1)) == "pure 1"  #613 (line in Coconut source)
    assert shows(3)("abc") == "3abc"  #614 (line in Coconut source)
    assert showList([1,])("abc") == "[1]abc"  #615 (line in Coconut source)
    assert showList(_coconut_reiterable(_coconut_func() for _coconut_func in (lambda: 1, lambda: 2)))("") == "[1,2]"  #616 (line in Coconut source)
    assert showString("abc")("def") == "abcdef"  #617 (line in Coconut source)
    assert showChar("a")("bcd") == "abcd"  #618 (line in Coconut source)
    assert showParen(True, showString("abc"))("def") == "(abc)def"  #619 (line in Coconut source)
    assert showParen(False, showString("abc"))("def") == "abcdef"  #620 (line in Coconut source)
    assert showsPrec(11, -5)("") == "(-5)"  #621 (line in Coconut source)

    class P(_coconut.collections.namedtuple("P", ('x', 'y'))):  #623 (line in Coconut source)
        __slots__ = ()  #623 (line in Coconut source)
        _coconut_is_data = True  #623 (line in Coconut source)
        __match_args__ = ('x', 'y')  #623 (line in Coconut source)
        def __add__(self, other): return _coconut.NotImplemented  #623 (line in Coconut source)
        def __mul__(self, other): return _coconut.NotImplemented  #623 (line in Coconut source)
        def __rmul__(self, other): return _coconut.NotImplemented  #623 (line in Coconut source)
        __ne__ = _coconut.object.__ne__  #623 (line in Coconut source)
        def __eq__(self, other):  #623 (line in Coconut source)
            return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #623 (line in Coconut source)
        def __hash__(self):  #623 (line in Coconut source)
            return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #623 (line in Coconut source)
        if not TYPE_CHECKING:  #623 (line in Coconut source)
            _make = _coconut.classmethod(_coconut.data_fields_make)  #623 (line in Coconut source)
            _replace = _coconut.data_fields_replace  #623 (line in Coconut source)
            _asdict = _coconut.data_fields_asdict  #623 (line in Coconut source)
            __repr__ = _coconut.data_fields_repr  #623 (line in Coconut source)
            __replace__ = _coconut.data_copy_replace  #623 (line in Coconut source)
            if _coconut.namedtuple_fields_use_overrides: (x, y,) = _coconut.data_field_getters(2)  #623 (line in Coconut source)
            __reduce__ = _coconut_data_reduce  #623 (line in Coconut source)

        def __show__(self) -> str:  #624 (line in Coconut source)
            return "P!"  #624 (line in Coconut source)


        if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), {"str": lambda: str}, data_fields=('x', 'y'))  #624 (line in Coconut source)

    assert show(Just(P(1, 2))) == "Just P!"  #626 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_Show)  #590 (line in Coconut source)


def test_Read() -> None:  #629 (line in Coconut source)
    assert read("[]") == []  #630 (line in Coconut source)
    assert read("10") == 10  #631 (line in Coconut source)
    assert read("-10") == -10  #632 (line in Coconut source)
    assert read(' "abc" ') == "abc"  #633 (line in Coconut source)
    assert read("Just (-1)") == Just(-1)  #634 (line in Coconut source)
    assert read("[Left 1,Right (Just LT)]") == [Left(1), Right(Just(lt))]  #635 (line in Coconut source)
    assert read("(1,True,'x')") == (1, True, "x")  #636 (line in Coconut source)
    assert read("1 % 3") == (over)(1, 3)  #637 (line in Coconut source)
    assert read("1", float) == 1.0  #638 (line in Coconut source)
    assert read("1.5e3") == 1500.0  #639 (line in Coconut source)
    xs = [Just([1, 2]), (nothing, "a\nb"), [lt, gt], Left((over)(-1, 2)), 1.0e-2, {1: (2, 3)}]  #640 (line in Coconut source)
    assert [read(show(x)) for x in xs] == xs  #641 (line in Coconut source)
    bads = ["Just", "[1,", "Foo 1", "1 2"]  #642 (line in Coconut source)
    assert [(isinstance)(raised(lambda: read(bad)), ValueError) for bad in bads] == [True,] * len(bads)  #643 (line in Coconut source)
    try:  #644 (line in Coconut source)
        read("1", str)  #645 (line in Coconut source)
    except ValueError:  #646 (line in Coconut source)
        pass  #647 (line in Coconut source)
    else:  #648 (line in Coconut source)
        assert False  #649 (line in Coconut source)
    assert reads("1 rest") == [(1, " rest"),]  #650 (line in Coconut source)
    assert lex(" hello world") == [("hello", " world"),]  #651 (line in Coconut source)
    assert lex("<= 1") == [("<=", " 1"),]  #652 (line in Coconut source)
    assert lex("") == [("", ""),]  #653 (line in Coconut source)
    assert lex("12.5e-3 x") == [("12.5e-3", " x"),]  #654 (line in Coconut source)
    assert lex("'a' b") == [("'a'", " b"),]  #655 (line in Coconut source)
    assert readParen(True, reads)("(1) x") == [(1, " x"),]  #656 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_Read)  #629 (line in Coconut source)


def test_IO() -> None:  #659 (line in Coconut source)
    assert unIO(pure(5)) == 5  #660 (line in Coconut source)
    assert unIO(mempty) == mempty  #661 (line in Coconut source)
    assert unIO(mappend(mempty, asIO(pure(gt)))) == gt  #662 (line in Coconut source)
    assert unIO((fmap)(_coconut_complex_partial(_coconut.operator.mul, {1: 2}, 2, ()), pure(5))) == 10  #663 (line in Coconut source)
    try:  #664 (line in Coconut source)
        unIO(fail("herp"))  #665 (line in Coconut source)
    except IOError as err:  #666 (line in Coconut source)
        assert str(err) == "herp"  #667 (line in Coconut source)
    else:  #668 (line in Coconut source)
        assert False, "expected error"  #669 (line in Coconut source)
    assert 6 == unIO((_coconut_op_U3e_U3e_U3e_U3d)(pure(5), (lambda x: pure(x + 1))))  #670 (line in Coconut source)
    @_coconut_partial(do, [asIO(pure(1)), pure(2)])  #671 (line in Coconut source)
    @_coconut_tco  #672 (line in Coconut source)
    def three(x1: int, x2: int) -> T.Any:  #672 (line in Coconut source)
        return _coconut_tail_call_of(pure)(x1 + x2)  #672 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(three, None, lambda: {"int": lambda: int, "T": lambda: T})  #671 (line in Coconut source)


    assert unIO(three) == 3  #673 (line in Coconut source)
# IO is stack-safe
    assert unIO(mapM_(pure, range(10**5))) == ()  #675 (line in Coconut source)
    assert unIO(foldl(lambda acc, x: (_coconut_op_U3e_U3e_U3e_U3d)(acc, (lambda y: pure(x + y))), pure(0), range(10**4))) == sum(range(10**4))  #676 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_IO)  #659 (line in Coconut source)


def test_IO_output(capsys: T.Any) -> None:  #679 (line in Coconut source)
    unIO((_coconut_op_U3e_U3e_U3e)((_coconut_op_U3e_U3e_U3e)((_coconut_op_U3e_U3e_U3e)(putStrLn("hello"), putStr("a")), print(Just("b"))), mapM_(print, [1, 2])))  #680 (line in Coconut source)
    assert capsys.readouterr().out == 'hello\naJust "b"\n1\n2\n'  #681 (line in Coconut source)

    @runIO  #683 (line in Coconut source)
    @do  #684 (line in Coconut source)
    def main() -> T.Generator[T.Any, T.Any, int]:  #685 (line in Coconut source)
        yield putStrLn("start")  #686 (line in Coconut source)
        x = yield pure(1)  #687 (line in Coconut source)
        yield print(x)  #688 (line in Coconut source)
        return x + 1  #689 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(main, None, lambda: {"T": lambda: T, "int": lambda: int})  #683 (line in Coconut source)


    assert main() == 2  #691 (line in Coconut source)
    assert capsys.readouterr().out == "start\n1\n"  #692 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_IO_output)  #679 (line in Coconut source)


def test_files(tmp_path: T.Any) -> None:  #695 (line in Coconut source)
    path = str(tmp_path / "test.txt")  #696 (line in Coconut source)
    unIO((_coconut_op_U3e_U3e_U3e)(writeFile(path, "a\n"), appendFile(path, "b\n")))  #697 (line in Coconut source)
    assert unIO(readFile(path)) == "a\nb\n"  #698 (line in Coconut source)
    assert unIO((fmap)(lines, readFile(path))) == ["a", "b"]  #699 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_files)  #695 (line in Coconut source)


def test_Exception_handling() -> None:  #702 (line in Coconut source)
    try:  #703 (line in Coconut source)
        unIO(ioError(IOError("derp")))  #704 (line in Coconut source)
    except IOError as err:  #705 (line in Coconut source)
        assert str(err) == "derp"  #706 (line in Coconut source)
    else:  #707 (line in Coconut source)
        assert False, "expected error"  #708 (line in Coconut source)
    assert (isinstance)(userError("derp"), IOError)  #709 (line in Coconut source)
    assert str(userError("derp")) == "derp"  #710 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_Exception_handling)  #702 (line in Coconut source)


def test_function_monad() -> None:  #713 (line in Coconut source)
    assert liftA2((_coconut_comma_op), id, id)(1) == (1, 1) == lift((_coconut_comma_op))(ident, ident)(1)  #714 (line in Coconut source)
    assert ((fmap)((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())), (_coconut_complex_partial(_coconut.operator.mul, {1: 2}, 2, ()))))(3) == 7  #715 (line in Coconut source)
    assert pure(5)(10) == 5  #716 (line in Coconut source)
    assert ((ap)(_coconut_partial(_coconut_partial, (_coconut.operator.mul)), (_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ()))))(3) == 12 == (((_coconut_op_U3e_U3e_U3e_U3d)((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())), _coconut_partial(_coconut_partial, (_coconut.operator.mul)))))(3)  #717 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_function_monad)  #713 (line in Coconut source)


def test_deriving() -> None:  #720 (line in Coconut source)
    class _coconut_union_Color(_coconut.union_base):  #721 (line in Coconut source)
        __slots__ = ()  #721 (line in Coconut source)
        if TYPE_CHECKING:  #721 (line in Coconut source)
            __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Red], _coconut.typing.Type[Green], _coconut.typing.Type[Blue]], ...]]'  #721 (line in Coconut source)
            __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Color]]'  #721 (line in Coconut source)
        else:  #721 (line in Coconut source)
            _coconut_union_variants = ('Red', 'Green', 'Blue')  #721 (line in Coconut source)
    _coconut.class_named(_coconut_py_str('Color'))(_coconut_union_Color)  #721 (line in Coconut source)
    class Red(_coconut_union_Color, _coconut.collections.namedtuple("Red", ()), _coconut.union_variant):  #722 (line in Coconut source)
        __slots__ = ()  #722 (line in Coconut source)
        _coconut_is_data = True  #722 (line in Coconut source)
        __match_args__ = ()  #722 (line in Coconut source)
        def __add__(self, other): return _coconut.NotImplemented  #722 (line in Coconut source)
        def __mul__(self, other): return _coconut.NotImplemented  #722 (line in Coconut source)
        def __rmul__(self, other): return _coconut.NotImplemented  #722 (line in Coconut source)
        __ne__ = _coconut.object.__ne__  #722 (line in Coconut source)
        def __eq__(self, other):  #722 (line in Coconut source)
            return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #722 (line in Coconut source)
        def __hash__(self):  #722 (line in Coconut source)
            return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #722 (line in Coconut source)
        if not TYPE_CHECKING:  #722 (line in Coconut source)
            _make = _coconut.classmethod(_coconut.data_fields_make)  #722 (line in Coconut source)
            _replace = _coconut.data_fields_replace  #722 (line in Coconut source)
            _asdict = _coconut.data_fields_asdict  #722 (line in Coconut source)
            __repr__ = _coconut.data_fields_repr  #722 (line in Coconut source)
            __replace__ = _coconut.data_copy_replace  #722 (line in Coconut source)
            __reduce__ = _coconut_data_reduce  #722 (line in Coconut source)

    class Green(_coconut_union_Color, _coconut.collections.namedtuple("Green", ()), _coconut.union_variant):  #723 (line in Coconut source)
        __slots__ = ()  #723 (line in Coconut source)
        _coconut_is_data = True  #723 (line in Coconut source)
        __match_args__ = ()  #723 (line in Coconut source)
        def __add__(self, other): return _coconut.NotImplemented  #723 (line in Coconut source)
        def __mul__(self, other): return _coconut.NotImplemented  #723 (line in Coconut source)
        def __rmul__(self, other): return _coconut.NotImplemented  #723 (line in Coconut source)
        __ne__ = _coconut.object.__ne__  #723 (line in Coconut source)
        def __eq__(self, other):  #723 (line in Coconut source)
            return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #723 (line in Coconut source)
        def __hash__(self):  #723 (line in Coconut source)
            return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #723 (line in Coconut source)
        if not TYPE_CHECKING:  #723 (line in Coconut source)
            _make = _coconut.classmethod(_coconut.data_fields_make)  #723 (line in Coconut source)
            _replace = _coconut.data_fields_replace  #723 (line in Coconut source)
            _asdict = _coconut.data_fields_asdict  #723 (line in Coconut source)
            __repr__ = _coconut.data_fields_repr  #723 (line in Coconut source)
            __replace__ = _coconut.data_copy_replace  #723 (line in Coconut source)
            __reduce__ = _coconut_data_reduce  #723 (line in Coconut source)

    class Blue(_coconut_union_Color, _coconut.collections.namedtuple("Blue", ()), _coconut.union_variant):  #724 (line in Coconut source)
        __slots__ = ()  #724 (line in Coconut source)
        _coconut_is_data = True  #724 (line in Coconut source)
        __match_args__ = ()  #724 (line in Coconut source)
        def __add__(self, other): return _coconut.NotImplemented  #724 (line in Coconut source)
        def __mul__(self, other): return _coconut.NotImplemented  #724 (line in Coconut source)
        def __rmul__(self, other): return _coconut.NotImplemented  #724 (line in Coconut source)
        __ne__ = _coconut.object.__ne__  #724 (line in Coconut source)
        def __eq__(self, other):  #724 (line in Coconut source)
            return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #724 (line in Coconut source)
        def __hash__(self):  #724 (line in Coconut source)
            return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #724 (line in Coconut source)
        if not TYPE_CHECKING:  #724 (line in Coconut source)
            _make = _coconut.classmethod(_coconut.data_fields_make)  #724 (line in Coconut source)
            _replace = _coconut.data_fields_replace  #724 (line in Coconut source)
            _asdict = _coconut.data_fields_asdict  #724 (line in Coconut source)
            __repr__ = _coconut.data_fields_repr  #724 (line in Coconut source)
            __replace__ = _coconut.data_copy_replace  #724 (line in Coconut source)
            __reduce__ = _coconut_data_reduce  #724 (line in Coconut source)


    if TYPE_CHECKING:  #721 (line in Coconut source)
        Color = Red | Green | Blue  #721 (line in Coconut source)
    else:  #721 (line in Coconut source)
        _coconut_union_Color.__union_variants__ = (Red, Green, Blue)  #721 (line in Coconut source)
        _coconut_union_Color.__union__ = _coconut_union_Color  #721 (line in Coconut source)
        Color = _coconut_union_Color  #721 (line in Coconut source)

    deriving(Ord, Enum, Bounded, Read)(Color)  #726 (line in Coconut source)
    assert Red() < Green() < Blue()  #727 (line in Coconut source)
    assert minBound(Color) == Red()  #728 (line in Coconut source)
    assert maxBound(Green()) == Blue()  #729 (line in Coconut source)
    assert (list)(enumFrom(Green())) == [Green(), Blue()]  #730 (line in Coconut source)
    assert succ(Red()) == Green()  #731 (line in Coconut source)
    assert toEnum(2, Color) == Blue()  #732 (line in Coconut source)
    assert fromEnum(Blue()) == 2  #733 (line in Coconut source)
    assert read("[Red,Blue]") == [Red(), Blue()]  #734 (line in Coconut source)
    assert show(Green()) == "Green"  #735 (line in Coconut source)
    class Pt(_coconut.collections.namedtuple("Pt", ('x', 'y'))):  #736 (line in Coconut source)
        __slots__ = ()  #736 (line in Coconut source)
        _coconut_is_data = True  #736 (line in Coconut source)
        __match_args__ = ('x', 'y')  #736 (line in Coconut source)
        def __add__(self, other): return _coconut.NotImplemented  #736 (line in Coconut source)
        def __mul__(self, other): return _coconut.NotImplemented  #736 (line in Coconut source)
        def __rmul__(self, other): return _coconut.NotImplemented  #736 (line in Coconut source)
        __ne__ = _coconut.object.__ne__  #736 (line in Coconut source)
        def __eq__(self, other):  #736 (line in Coconut source)
            return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #736 (line in Coconut source)
        def __hash__(self):  #736 (line in Coconut source)
            return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #736 (line in Coconut source)
        if not TYPE_CHECKING:  #736 (line in Coconut source)
            _make = _coconut.classmethod(_coconut.data_fields_make)  #736 (line in Coconut source)
            _replace = _coconut.data_fields_replace  #736 (line in Coconut source)
            _asdict = _coconut.data_fields_asdict  #736 (line in Coconut source)
            __repr__ = _coconut.data_fields_repr  #736 (line in Coconut source)
            __replace__ = _coconut.data_copy_replace  #736 (line in Coconut source)
            if _coconut.namedtuple_fields_use_overrides: (x, y,) = _coconut.data_field_getters(2)  #736 (line in Coconut source)
            __reduce__ = _coconut_data_reduce  #736 (line in Coconut source)

    deriving("Read")(Pt)  #737 (line in Coconut source)
    assert read("Pt 1 (-2)") == Pt(1, -2)  #738 (line in Coconut source)
    try:  #739 (line in Coconut source)
        deriving("Monad")  #740 (line in Coconut source)
    except TypeError:  #741 (line in Coconut source)
        pass  #742 (line in Coconut source)
    else:  #743 (line in Coconut source)
        assert False  #744 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_deriving)  #720 (line in Coconut source)


def lipstick() -> T.Any:  #747 (line in Coconut source)
    class _coconut_union_Lipstick(_coconut.union_base):  #748 (line in Coconut source)
        __slots__ = ()  #748 (line in Coconut source)
        if TYPE_CHECKING:  #748 (line in Coconut source)
            __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Rouge], _coconut.typing.Type[Vivid]], ...]]'  #748 (line in Coconut source)
            __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Lipstick]]'  #748 (line in Coconut source)
        else:  #748 (line in Coconut source)
            _coconut_union_variants = ('Rouge', 'Vivid')  #748 (line in Coconut source)
    _coconut.class_named(_coconut_py_str('Lipstick'))(_coconut_union_Lipstick)  #748 (line in Coconut source)
    class Rouge(_coconut_union_Lipstick, _coconut.collections.namedtuple("Rouge", ()), _coconut.union_variant):  #749 (line in Coconut source)
        __slots__ = ()  #749 (line in Coconut source)
        _coconut_is_data = True  #749 (line in Coconut source)
        __match_args__ = ()  #749 (line in Coconut source)
        def __add__(self, other): return _coconut.NotImplemented  #749 (line in Coconut source)
        def __mul__(self, other): return _coconut.NotImplemented  #749 (line in Coconut source)
        def __rmul__(self, other): return _coconut.NotImplemented  #749 (line in Coconut source)
        __ne__ = _coconut.object.__ne__  #749 (line in Coconut source)
        def __eq__(self, other):  #749 (line in Coconut source)
            return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #749 (line in Coconut source)
        def __hash__(self):  #749 (line in Coconut source)
            return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #749 (line in Coconut source)
        if not TYPE_CHECKING:  #749 (line in Coconut source)
            _make = _coconut.classmethod(_coconut.data_fields_make)  #749 (line in Coconut source)
            _replace = _coconut.data_fields_replace  #749 (line in Coconut source)
            _asdict = _coconut.data_fields_asdict  #749 (line in Coconut source)
            __repr__ = _coconut.data_fields_repr  #749 (line in Coconut source)
            __replace__ = _coconut.data_copy_replace  #749 (line in Coconut source)
            __reduce__ = _coconut_data_reduce  #749 (line in Coconut source)

    class Vivid(_coconut_union_Lipstick, _coconut.collections.namedtuple("Vivid", ()), _coconut.union_variant):  #750 (line in Coconut source)
        __slots__ = ()  #750 (line in Coconut source)
        _coconut_is_data = True  #750 (line in Coconut source)
        __match_args__ = ()  #750 (line in Coconut source)
        def __add__(self, other): return _coconut.NotImplemented  #750 (line in Coconut source)
        def __mul__(self, other): return _coconut.NotImplemented  #750 (line in Coconut source)
        def __rmul__(self, other): return _coconut.NotImplemented  #750 (line in Coconut source)
        __ne__ = _coconut.object.__ne__  #750 (line in Coconut source)
        def __eq__(self, other):  #750 (line in Coconut source)
            return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #750 (line in Coconut source)
        def __hash__(self):  #750 (line in Coconut source)
            return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #750 (line in Coconut source)
        if not TYPE_CHECKING:  #750 (line in Coconut source)
            _make = _coconut.classmethod(_coconut.data_fields_make)  #750 (line in Coconut source)
            _replace = _coconut.data_fields_replace  #750 (line in Coconut source)
            _asdict = _coconut.data_fields_asdict  #750 (line in Coconut source)
            __repr__ = _coconut.data_fields_repr  #750 (line in Coconut source)
            __replace__ = _coconut.data_copy_replace  #750 (line in Coconut source)
            __reduce__ = _coconut_data_reduce  #750 (line in Coconut source)


    if TYPE_CHECKING:  #748 (line in Coconut source)
        Lipstick = Rouge | Vivid  #748 (line in Coconut source)
    else:  #748 (line in Coconut source)
        _coconut_union_Lipstick.__union_variants__ = (Rouge, Vivid)  #748 (line in Coconut source)
        _coconut_union_Lipstick.__union__ = _coconut_union_Lipstick  #748 (line in Coconut source)
        Lipstick = _coconut_union_Lipstick  #748 (line in Coconut source)

    deriving("Read")(Lipstick)  #752 (line in Coconut source)
    return Lipstick  #753 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lipstick)  #747 (line in Coconut source)


def wine() -> T.Any:  #756 (line in Coconut source)
    class _coconut_union_Wine(_coconut.union_base):  #757 (line in Coconut source)
        __slots__ = ()  #757 (line in Coconut source)
        if TYPE_CHECKING:  #757 (line in Coconut source)
            __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Rouge], _coconut.typing.Type[Bottles], _coconut.typing.Type[Node]], ...]]'  #757 (line in Coconut source)
            __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Wine]]'  #757 (line in Coconut source)
        else:  #757 (line in Coconut source)
            _coconut_union_variants = ('Rouge', 'Bottles', 'Node')  #757 (line in Coconut source)
    _coconut.class_named(_coconut_py_str('Wine'))(_coconut_union_Wine)  #757 (line in Coconut source)
    class Rouge(_coconut_union_Wine, _coconut.collections.namedtuple("Rouge", ()), _coconut.union_variant):  #758 (line in Coconut source)
        __slots__ = ()  #758 (line in Coconut source)
        _coconut_is_data = True  #758 (line in Coconut source)
        __match_args__ = ()  #758 (line in Coconut source)
        def __add__(self, other): return _coconut.NotImplemented  #758 (line in Coconut source)
        def __mul__(self, other): return _coconut.NotImplemented  #758 (line in Coconut source)
        def __rmul__(self, other): return _coconut.NotImplemented  #758 (line in Coconut source)
        __ne__ = _coconut.object.__ne__  #758 (line in Coconut source)
        def __eq__(self, other):  #758 (line in Coconut source)
            return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #758 (line in Coconut source)
        def __hash__(self):  #758 (line in Coconut source)
            return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #758 (line in Coconut source)
        if not TYPE_CHECKING:  #758 (line in Coconut source)
            _make = _coconut.classmethod(_coconut.data_fields_make)  #758 (line in Coconut source)
            _replace = _coconut.data_fields_replace  #758 (line in Coconut source)
            _asdict = _coconut.data_fields_asdict  #758 (line in Coconut source)
            __repr__ = _coconut.data_fields_repr  #758 (line in Coconut source)
            __replace__ = _coconut.data_copy_replace  #758 (line in Coconut source)
            __reduce__ = _coconut_data_reduce  #758 (line in Coconut source)

    class Bottles(_coconut_union_Wine, _coconut.typing.NamedTuple("Bottles", [("n", 'int')]), _coconut.union_variant):  #759 (line in Coconut source)
        __slots__ = ()  #759 (line in Coconut source)
        _coconut_is_data = True  #759 (line in Coconut source)
        __match_args__ = ('n',)  #759 (line in Coconut source)
        def __add__(self, other): return _coconut.NotImplemented  #759 (line in Coconut source)
        def __mul__(self, other): return _coconut.NotImplemented  #759 (line in Coconut source)
        def __rmul__(self, other): return _coconut.NotImplemented  #759 (line in Coconut source)
        __ne__ = _coconut.object.__ne__  #759 (line in Coconut source)
        def __eq__(self, other):  #759 (line in Coconut source)
            return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #759 (line in Coconut source)
        def __hash__(self):  #759 (line in Coconut source)
            return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #759 (line in Coconut source)
        if not TYPE_CHECKING:  #759 (line in Coconut source)
            n: int  #759 (line in Coconut source)
            _make = _coconut.classmethod(_coconut.data_fields_make)  #759 (line in Coconut source)
            _replace = _coconut.data_fields_replace  #759 (line in Coconut source)
            _asdict = _coconut.data_fields_asdict  #759 (line in Coconut source)
            __repr__ = _coconut.data_fields_repr  #759 (line in Coconut source)
            __replace__ = _coconut.data_copy_replace  #759 (line in Coconut source)
            if _coconut.namedtuple_fields_use_overrides: (n,) = _coconut.data_field_getters(1)  #759 (line in Coconut source)
            __reduce__ = _coconut_data_reduce  #759 (line in Coconut source)
        if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), {"int": lambda: int}, data_fields=('n',))  #759 (line in Coconut source)
    class Node(_coconut_union_Wine, _coconut.typing.NamedTuple("Node", [("x", 'int')]), _coconut.union_variant):  #760 (line in Coconut source)
        __slots__ = ()  #760 (line in Coconut source)
        _coconut_is_data = True  #760 (line in Coconut source)
        __match_args__ = ('x',)  #760 (line in Coconut source)
        def __add__(self, other): return _coconut.NotImplemented  #760 (line in Coconut source)
        def __mul__(self, other): return _coconut.NotImplemented  #760 (line in Coconut source)
        def __rmul__(self, other): return _coconut.NotImplemented  #760 (line in Coconut source)
        __ne__ = _coconut.object.__ne__  #760 (line in Coconut source)
        def __eq__(self, other):  #760 (line in Coconut source)
            return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #760 (line in Coconut source)
        def __hash__(self):  #760 (line in Coconut source)
            return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #760 (line in Coconut source)
        if not TYPE_CHECKING:  #760 (line in Coconut source)
            x: int  #760 (line in Coconut source)
            _make = _coconut.classmethod(_coconut.data_fields_make)  #760 (line in Coconut source)
            _replace = _coconut.data_fields_replace  #760 (line in Coconut source)
            _asdict = _coconut.data_fields_asdict  #760 (line in Coconut source)
            __repr__ = _coconut.data_fields_repr  #760 (line in Coconut source)
            __replace__ = _coconut.data_copy_replace  #760 (line in Coconut source)
            if _coconut.namedtuple_fields_use_overrides: (x,) = _coconut.data_field_getters(1)  #760 (line in Coconut source)
            __reduce__ = _coconut_data_reduce  #760 (line in Coconut source)
        if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), {"int": lambda: int}, data_fields=('x',))  #760 (line in Coconut source)

    if TYPE_CHECKING:  #757 (line in Coconut source)
        Wine = Rouge | Bottles | Node  #757 (line in Coconut source)
    else:  #757 (line in Coconut source)
        _coconut_union_Wine.__union_variants__ = (Rouge, Bottles, Node)  #757 (line in Coconut source)
        _coconut_union_Wine.__union__ = _coconut_union_Wine  #757 (line in Coconut source)
        Wine = _coconut_union_Wine  #757 (line in Coconut source)

    deriving("Read")(Wine)  #762 (line in Coconut source)
    return Wine  #763 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(wine)  #756 (line in Coconut source)


def test_reading_constructors_with_the_same_name() -> None:  #766 (line in Coconut source)
    types = [lipstick(), wine()]  #767 (line in Coconut source)
    assert (isinstance)(raised(lambda: read("Rouge")), ValueError)  #768 (line in Coconut source)
    assert [(issubclass)(type(read("Rouge", tp)), tp) for tp in types] == [True, True]  #769 (line in Coconut source)
    assert read("Bottles 2").n == 2  #770 (line in Coconut source)
# the prelude's own constructors don't get in the way of a program's
    assert (issubclass)(type(read("Vivid")), types[0]) and read("Dull") == Dull()  #772 (line in Coconut source)
    assert read("Node 5").x == 5 and read("Node {rootLabel = 1, subForest = []}") == Tree.Node(1, [])  #773 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_reading_constructors_with_the_same_name)  #766 (line in Coconut source)


def test_definesBind() -> None:  #776 (line in Coconut source)
    @definesBind  #777 (line in Coconut source)
    class FunctionMonad(_coconut.collections.namedtuple("FunctionMonad", ('func',))):  #778 (line in Coconut source)
        __slots__ = ()  #778 (line in Coconut source)
        _coconut_is_data = True  #778 (line in Coconut source)
        __match_args__ = ('func',)  #778 (line in Coconut source)
        def __add__(self, other): return _coconut.NotImplemented  #778 (line in Coconut source)
        def __mul__(self, other): return _coconut.NotImplemented  #778 (line in Coconut source)
        def __rmul__(self, other): return _coconut.NotImplemented  #778 (line in Coconut source)
        __ne__ = _coconut.object.__ne__  #778 (line in Coconut source)
        def __eq__(self, other):  #778 (line in Coconut source)
            return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #778 (line in Coconut source)
        def __hash__(self):  #778 (line in Coconut source)
            return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #778 (line in Coconut source)
        if not TYPE_CHECKING:  #778 (line in Coconut source)
            _make = _coconut.classmethod(_coconut.data_fields_make)  #778 (line in Coconut source)
            _replace = _coconut.data_fields_replace  #778 (line in Coconut source)
            _asdict = _coconut.data_fields_asdict  #778 (line in Coconut source)
            __repr__ = _coconut.data_fields_repr  #778 (line in Coconut source)
            __replace__ = _coconut.data_copy_replace  #778 (line in Coconut source)
            if _coconut.namedtuple_fields_use_overrides: (func,) = _coconut.data_field_getters(1)  #778 (line in Coconut source)
            __reduce__ = _coconut_data_reduce  #778 (line in Coconut source)

        @staticmethod  #779 (line in Coconut source)
        @_coconut_tco  #780 (line in Coconut source)
        def __pure__(x: T.Any) -> FunctionMonad:  #780 (line in Coconut source)
            return _coconut_tail_call_of(FunctionMonad)(lambda e: x)  #781 (line in Coconut source)


        @_coconut_tco  #783 (line in Coconut source)
        def __bind__(self, f: T.Any) -> FunctionMonad:  #783 (line in Coconut source)
            return _coconut_tail_call_of(FunctionMonad)(lambda r: (((f)((self.func)(r))).func)(r))  #784 (line in Coconut source)


        @_coconut_tco  #786 (line in Coconut source)
        def __call__(self, *args: T.Any) -> T.Any:  #786 (line in Coconut source)
            return _coconut_tail_call_of(self.func)(*args)  #787 (line in Coconut source)


        if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), {"T": lambda: T, "FunctionMonad": lambda: FunctionMonad}, data_fields=('func',))  #787 (line in Coconut source)

    assert 8 == ((fmap)(_coconut_partial((_coconut.operator.mul), 2), FunctionMonad(_coconut_partial((_coconut.operator.add), 1))))(3)  # type: ignore  #789 (line in Coconut source)
    assert 6 == ((join)(FunctionMonad(lambda x: FunctionMonad(lambda y: x + y))))(3)  #790 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_definesBind)  #776 (line in Coconut source)
