#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xa65fd450

# Compiled with Coconut version 3.4.0-post_dev37
# This file was compiled from ../../prelude-source/tests/test_prelude.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Tests for the Prelude (from prelude import *)."""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev37', '39', True)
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
from prelude.util import constructors_of  #14 (line in Coconut source)
from prelude import _coconut_op_U3c_U24_U3e  #15 (line in Coconut source)
from prelude import _coconut_op_U3c_U2a_U3e  #15 (line in Coconut source)
from prelude import _coconut_op_U3e_U3e_U3e_U3d  #15 (line in Coconut source)
from prelude import _coconut_op_U3e_U3e_U3e  #15 (line in Coconut source)
from prelude import _coconut_op_U3c_U7c_U3e  #15 (line in Coconut source)
from prelude import _coconut_op_U2b_U2b  #15 (line in Coconut source)
from prelude import _coconut_op_U21_U21  #15 (line in Coconut source)
from prelude import _coconut_op_U24_U24  #15 (line in Coconut source)
from prelude import _coconut_op_U25_U25  #15 (line in Coconut source)
from prelude import _coconut_op_U3e_U3d_U3e  #15 (line in Coconut source)
from prelude import _coconut_op_U3c_U26_U3e  #15 (line in Coconut source)


def test_Bool() -> None:  #30 (line in Coconut source)
    assert (isinstance)(True, Bool)  #31 (line in Coconut source)
    assert not_(True) == False  #32 (line in Coconut source)
    assert otherwise is True, _coconut_assert_msg('otherwise is True', 'otherwise', otherwise)  #33 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_Bool)  #30 (line in Coconut source)


def test_Maybe() -> None:  #36 (line in Coconut source)
    assert nothing == Nothing()  #37 (line in Coconut source)
    assert nothing < Just(1) < Just(2)  #38 (line in Coconut source)
    assert nothing <= Just(1) <= Just(1)  #39 (line in Coconut source)
    assert Just(2) > Just(1) > nothing  #40 (line in Coconut source)
    assert Just(1) >= Just(1) >= nothing  #41 (line in Coconut source)
    assert Just(1) == Just(1) != Just(2)  #42 (line in Coconut source)
    assert maybe(1, _coconut_partial((_coconut.operator.add), 1), nothing) == 1  #43 (line in Coconut source)
    assert maybe(1, _coconut_partial((_coconut.operator.add), 1), Just(1)) == 2  #44 (line in Coconut source)
    assert (isinstance)(Just(1), Just)  #45 (line in Coconut source)
    assert not ((isinstance)(nothing, Just))  #46 (line in Coconut source)

    if TYPE_CHECKING:  #48 (line in Coconut source)
        def describe(m: Maybe[int]) -> str:  #48 (line in Coconut source)

            def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #48 (line in Coconut source)
                if _coconut.isinstance(m, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(m, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #48 (line in Coconut source)
                    pass  #48 (line in Coconut source)
                else:  #48 (line in Coconut source)
                    _coconut.match_must_be_total(m)  #48 (line in Coconut source)
            _coconut_case_fields_0 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #50 (line in Coconut source)
            _coconut_case_fields_1 = _coconut_match_fields(None, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #51 (line in Coconut source)
            if _coconut.isinstance(m, Just):  #50 (line in Coconut source)
                x = _coconut.fields_of(Just)(m)[0]  #50 (line in Coconut source)
                return "Just " + str(x)  #50 (line in Coconut source)
            _coconut_case_instance_0 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #51 (line in Coconut source)
            if _coconut.is_instance(m, _coconut_case_instance_0):  #51 (line in Coconut source)
                return "Nothing"  #51 (line in Coconut source)

            raise _coconut.NotImplementedError  #48 (line in Coconut source)
    else:  #48 (line in Coconut source)
        @_coconut_match_params('1 m', {"m": 'Maybe[int]', "return": 'str'}, closure={"Maybe": lambda: Maybe, "int": lambda: int, "str": lambda: str})  #48 (line in Coconut source)
        def describe(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #48 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  #48 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #48 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #48 (line in Coconut source)
            if not _coconut_match_check_0:  #50 (line in Coconut source)
                if _coconut_match_args_len == 1:  #50 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[0]  #50 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_0, Just):  #50 (line in Coconut source)
                        _coconut_match_temp_1 = _coconut_match_fields(_coconut_match_temp_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #50 (line in Coconut source)
                        if _coconut_match_temp_1 is not None:  #50 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_1[0]  #50 (line in Coconut source)
                            if not _coconut_match_kwargs:  #50 (line in Coconut source)
                                _coconut_match_check_0 = True  #50 (line in Coconut source)
                if _coconut_match_check_0:  #50 (line in Coconut source)
                    x = _coconut_match_set_name_x  #50 (line in Coconut source)

                    return "Just " + str(x)  #50 (line in Coconut source)

            if not _coconut_match_check_0:  #51 (line in Coconut source)
                if _coconut_match_args_len == 1:  #51 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[0]  #51 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_2, Nothing):  #51 (line in Coconut source)
                        _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_2, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #51 (line in Coconut source)
                        if _coconut_match_temp_3 is not None:  #51 (line in Coconut source)
                            if not _coconut_match_kwargs:  #51 (line in Coconut source)
                                _coconut_match_check_0 = True  #51 (line in Coconut source)
                if _coconut_match_check_0:  #51 (line in Coconut source)

                    return "Nothing"  #51 (line in Coconut source)


            if _coconut_match_check_0 is False:  #48 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def describe:', _coconut_match_args, _coconut_match_kwargs)  #48 (line in Coconut source)




    assert describe(Just(1)) == "Just 1"  #53 (line in Coconut source)
    assert describe(nothing) == "Nothing"  #54 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_Maybe)  #36 (line in Coconut source)


def test_Either() -> None:  #57 (line in Coconut source)
    assert Left(10) < Right(1)  #58 (line in Coconut source)
    assert Left(1) != Right(1)  #59 (line in Coconut source)
    assert Left(1) < Left(2) < Right(0) < Right(1)  #60 (line in Coconut source)
    assert Left(2) == Left(2)  #61 (line in Coconut source)
    assert either(lambda x: x + 1, lambda x: x * 2, Left(2)) == 3  #62 (line in Coconut source)
    assert either(lambda x: x + 1, lambda x: x * 2, Right(2)) == 4  #63 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_Either)  #57 (line in Coconut source)


def test_Ordering() -> None:  #66 (line in Coconut source)
    assert lt == LT()  #67 (line in Coconut source)
    assert eq == EQ()  #68 (line in Coconut source)
    assert gt == GT()  #69 (line in Coconut source)
    assert lt < eq < gt  #70 (line in Coconut source)
    assert [fromEnum(x) for x in (lt, eq, gt)] == [0, 1, 2]  #71 (line in Coconut source)
    assert succ(lt) == eq == pred(gt)  #72 (line in Coconut source)
    assert succ(eq) == gt  #73 (line in Coconut source)
    assert pred(eq) == lt  #74 (line in Coconut source)
    assert toEnum(2, Ordering) == gt  #75 (line in Coconut source)
    assert minBound(Ordering) == lt == minBound(eq)  #76 (line in Coconut source)
    assert maxBound(Ordering) == gt  #77 (line in Coconut source)
    assert (list)(enumFrom(eq)) == [eq, gt]  #78 (line in Coconut source)
    assert (list)(enumFromTo(lt, gt)) == [lt, eq, gt]  #79 (line in Coconut source)
    assert (_coconut_op_U3c_U3e)(lt, gt) == lt  #80 (line in Coconut source)
    assert (_coconut_op_U3c_U3e)(eq, gt) == gt  #81 (line in Coconut source)
    assert mconcat([eq, eq, gt, lt]) == gt  #82 (line in Coconut source)
    assert and_(((isinstance)(raised(bad), ValueError) for bad in (_coconut_implicit_lambda(lambda _=None: succ(gt)), _coconut_implicit_lambda(lambda _=None: pred(lt)), _coconut_implicit_lambda(lambda _=None: toEnum(3, Ordering)))))  #83 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_Ordering)  #66 (line in Coconut source)


def test_Tuples() -> None:  #86 (line in Coconut source)
    assert fst((1, 2)) == 1 == snd((2, 1))  #87 (line in Coconut source)
    if TYPE_CHECKING:  # type: ignore  #88 (line in Coconut source)
        _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([(x + y) for [x, y] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  # type: ignore  #88 (line in Coconut source)
    else:  # type: ignore  #88 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  # type: ignore  #88 (line in Coconut source)
        def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  # type: ignore  #88 (line in Coconut source)
            _coconut_match_check_1 = False  # type: ignore  #88 (line in Coconut source)
            if TYPE_CHECKING:  # type: ignore  #88 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  # type: ignore  #88 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_sentinel  # type: ignore  #88 (line in Coconut source)
                x = _coconut_sentinel  # type: ignore  #88 (line in Coconut source)
                y = _coconut_sentinel  # type: ignore  #88 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  # type: ignore  #88 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  # type: ignore  #88 (line in Coconut source)
            if _coconut_match_args_len == 1:  # type: ignore  #88 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0]  # type: ignore  #88 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_4, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_4, _coconut.list) or _coconut.isinstance(_coconut_match_temp_4, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_4) == 2):  # type: ignore  #88 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_4[0]  # type: ignore  #88 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_4[1]  # type: ignore  #88 (line in Coconut source)
                    if not _coconut_match_kwargs:  # type: ignore  #88 (line in Coconut source)
                        _coconut_match_check_1 = True  # type: ignore  #88 (line in Coconut source)
            if _coconut_match_check_1:  # type: ignore  #88 (line in Coconut source)
                x = _coconut_match_set_name_x  # type: ignore  #88 (line in Coconut source)
                y = _coconut_match_set_name_y  # type: ignore  #88 (line in Coconut source)
            if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_4, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_4, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_4, _coconut.str_like_types)):  # type: ignore  #88 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'assert uncurry((+))((1, 2)) == 3 == curry(def ((x, y)) => x + y)(1, 2)  # type: ignore\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  # type: ignore  #88 (line in Coconut source)
            if _coconut_match_check_1 is False:  # type: ignore  #88 (line in Coconut source)
                raise _coconut_FunctionMatchError('assert uncurry((+))((1, 2)) == 3 == curry(def ((x, y)) => x + y)(1, 2)  # type: ignore', _coconut_match_args, _coconut_match_kwargs)  # type: ignore  #88 (line in Coconut source)
            return x + y  # type: ignore  #88 (line in Coconut source)

    assert uncurry((_coconut.operator.add))((1, 2)) == 3 == curry(((lambda _coconut_lambda_arg_0: ([(x + y) for [x, y] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0))(1, 2)  # type: ignore  #88 (line in Coconut source)
    assert curry(uncurry((_coconut_minus)))(3, 2) == 1  # type: ignore  #89 (line in Coconut source)
    assert curry_tuple is curry, _coconut_assert_msg('curry_tuple is curry', 'curry_tuple', curry_tuple, 'curry', curry)  #90 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_Tuples)  #86 (line in Coconut source)


def test_Ord() -> None:  #93 (line in Coconut source)
    assert compare(1, 2) == lt == compare(nothing, Just(1))  #94 (line in Coconut source)
    assert compare(2, 2) == eq == compare(Left(2), Left(2))  #95 (line in Coconut source)
    assert compare(2, 1) == gt == compare(Right(1), Left(0))  #96 (line in Coconut source)
    assert max(1, 2) == 2 == min(2, 3)  #97 (line in Coconut source)
    assert min(eq, gt) == eq == max(lt, eq)  #98 (line in Coconut source)
    assert max("a", "b") == "b"  #99 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_Ord)  #93 (line in Coconut source)


def test_Enum() -> None:  #102 (line in Coconut source)
    assert succ(5) == 6 == pred(7)  #103 (line in Coconut source)
    assert fromEnum(10) == 10  #104 (line in Coconut source)
    assert fromEnum("a") == 97  #105 (line in Coconut source)
    assert toEnum(98, str) == "b"  #106 (line in Coconut source)
    assert toEnum(1, bool) is True  #107 (line in Coconut source)
    assert (list)(_coconut_iter_getitem(enumFrom(2), _coconut.slice(None, 2))) == [2, 3]  #108 (line in Coconut source)
    assert (list)(_coconut_iter_getitem(enumFromThen(2, 4), _coconut.slice(None, 3))) == [2, 4, 6]  #109 (line in Coconut source)
    assert (list)(_coconut_iter_getitem(enumFromThen(10, 7), _coconut.slice(None, 3))) == [10, 7, 4]  #110 (line in Coconut source)
    assert (list)(enumFromTo(2, 4)) == [2, 3, 4]  #111 (line in Coconut source)
    assert (list)(enumFromThenTo(2, 4, 8)) == [2, 4, 6, 8] == (list)(enumFromThenTo(2, 4, 9))  #112 (line in Coconut source)
    assert (list)(enumFromThenTo(2, 4, 1)) == []  #113 (line in Coconut source)
    assert (list)(enumFromThenTo(4, 3, 1)) == [4, 3, 2, 1]  #114 (line in Coconut source)
    assert (list)(_coconut_iter_getitem(enumFromThen(1, 1), _coconut.slice(None, 3))) == [1, 1, 1] == (list)(_coconut_iter_getitem(enumFromThenTo(1, 1, 1), _coconut.slice(None, 3)))  #115 (line in Coconut source)
    assert (list)(enumFromTo(1, 1)) == [1,]  #116 (line in Coconut source)
    assert (list)(enumFromTo(3, 1)) == []  #117 (line in Coconut source)
# Chars enumerate to Strings
    assert enumFromTo("a", "e") == "abcde"  #119 (line in Coconut source)
    assert enumFromThenTo("a", "c", "i") == "acegi"  #120 (line in Coconut source)
# Haskell's (odd) semantics for floating-point enumerations
    assert (list)(enumFromTo(1.0, 2.5)) == [1.0, 2.0, 3.0]  #122 (line in Coconut source)
    assert (list)(enumFromThenTo(1.0, 1.5, 2.0)) == [1.0, 1.5, 2.0]  #123 (line in Coconut source)
    assert (list)(enumFromThenTo(5.0, 4.0, 3.0)) == [5.0, 4.0, 3.0]  #124 (line in Coconut source)
    assert (list)(enumFrom(False)) == [False, True]  #125 (line in Coconut source)
    assert (list)(enumFromThen(False, True)) == [False, True]  #126 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_Enum)  #102 (line in Coconut source)


def test_Bounded() -> None:  #129 (line in Coconut source)
    assert minBound(True) is False  #130 (line in Coconut source)
    assert maxBound(bool) is True  #131 (line in Coconut source)
    assert minBound(eq) == lt  #132 (line in Coconut source)
    assert maxBound(eq) == gt  #133 (line in Coconut source)
    assert minBound((False, gt)) == (False, lt)  #134 (line in Coconut source)
    assert maxBound((True, lt)) == (True, gt)  #135 (line in Coconut source)
    assert maxBound(int) == 2**63 - 1  #136 (line in Coconut source)
    assert minBound("x") == "\x00"  #137 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_Bounded)  #129 (line in Coconut source)


def test_Rational() -> None:  #140 (line in Coconut source)
    assert Rational(1, 3) == (over)(1, 3) == (_coconut_op_U25_U25)(1, 3)  #141 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_Rational)  #140 (line in Coconut source)


def test_Num() -> None:  #144 (line in Coconut source)
    assert negate(2) == -2  #145 (line in Coconut source)
    assert abs(-10) == 10 == abs(Fraction(10))  #146 (line in Coconut source)
    assert signum(0) == 0  #147 (line in Coconut source)
    assert signum(-2) == -1  #148 (line in Coconut source)
    assert signum(-2.5) == -1.0  #149 (line in Coconut source)
    assert signum(Fraction(2, 2)) == 1  #150 (line in Coconut source)
    assert fromInteger(10) == 10  #151 (line in Coconut source)
    assert subtract(2, 1) == -1  #152 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_Num)  #144 (line in Coconut source)


def test_Real() -> None:  #155 (line in Coconut source)
    assert toRational(10) == (over)(10, 1)  #156 (line in Coconut source)
    assert toRational((over)(1, 3)) == (over)(1, 3)  #157 (line in Coconut source)
    assert toRational(1.5) == (over)(3, 2)  #158 (line in Coconut source)
    assert realToFrac((over)(1, 2)) == 0.5  #159 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_Real)  #155 (line in Coconut source)


def test_Integral() -> None:  #162 (line in Coconut source)
    assert (isinstance)(10, int)  #163 (line in Coconut source)
    assert quot(10, 3) == 3 == div(10, 3)  #164 (line in Coconut source)
    assert rem(10, 3) == 1 == mod(10, 3)  #165 (line in Coconut source)
    assert div(-10, 3) == -4 == div(10, -3)  #166 (line in Coconut source)
    assert quot(-10, 3) == -3 == quot(10, -3)  #167 (line in Coconut source)
    assert mod(-10, 3) == 2  #168 (line in Coconut source)
    assert mod(10, -3) == -2  #169 (line in Coconut source)
    assert rem(-10, 3) == -1  #170 (line in Coconut source)
    assert rem(10, -3) == 1  #171 (line in Coconut source)
    assert quotRem(-10, -3) == (3, -1) == divMod(-10, -3)  #172 (line in Coconut source)
    assert quotRem(10, -3) == (-3, 1)  #173 (line in Coconut source)
    assert quotRem(-10, 3) == (-3, -1)  #174 (line in Coconut source)
    assert toInteger(10) == 10  #175 (line in Coconut source)
    assert power(2, 10) == 1024  #176 (line in Coconut source)
    assert fracPower(2.0, -1) == 0.5  #177 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_Integral)  #162 (line in Coconut source)


def test_Fractional() -> None:  #180 (line in Coconut source)
    assert recip((over)(2, 3)) == (over)(3, 2)  #181 (line in Coconut source)
    assert fromRational((over)(1, 3)) == (over)(1, 3)  #182 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_Fractional)  #180 (line in Coconut source)


def test_RealFrac() -> None:  #185 (line in Coconut source)
    assert properFraction((over)(10, 3)) == (3, (over)(1, 3))  #186 (line in Coconut source)
    assert properFraction(-3.5) == (-3, -0.5)  #187 (line in Coconut source)
    assert truncate((over)(4, 3)) == 1  #188 (line in Coconut source)
    assert round((over)(5, 3)) == 2  #189 (line in Coconut source)
    assert truncate((over)(-4, 3)) == -1  #190 (line in Coconut source)
    assert floor((over)(-4, 3)) == -2  #191 (line in Coconut source)
    assert round((over)(-4, 3)) == -1  #192 (line in Coconut source)
    assert ceiling((over)(-4, 3)) == -1  #193 (line in Coconut source)
    assert ceiling((over)(4, 3)) == 2  #194 (line in Coconut source)
    assert floor((over)(4, 3)) == 1  #195 (line in Coconut source)
# Haskell rounds halves to even
    assert round(2.5) == 2  #197 (line in Coconut source)
    assert round(3.5) == 4  #198 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_RealFrac)  #185 (line in Coconut source)


def test_RealFloat() -> None:  #201 (line in Coconut source)
    assert floatRadix(1.2) == 2  #202 (line in Coconut source)
    assert floatDigits(0.5) == 53  #203 (line in Coconut source)
    assert floatRange(0.1) == (-1021, 1024)  #204 (line in Coconut source)
    assert scaleFloat(1, 1.5) == 3  #205 (line in Coconut source)
    assert not isNegativeZero(0.0)  #206 (line in Coconut source)
    assert isNegativeZero(float("-0"))  #207 (line in Coconut source)
    assert isIEEE(0.9) is True  #208 (line in Coconut source)
    m, e = decodeFloat(1.5)  #209 (line in Coconut source)
    assert m * 2**e == 1.5 and m.bit_length() == 53  #210 (line in Coconut source)
    assert encodeFloat(m, e) == 1.5  #211 (line in Coconut source)
    assert decodeFloat(0.0) == (0, 0)  #212 (line in Coconut source)
    assert exponent(8.0) == 4  #213 (line in Coconut source)
    assert significand(8.0) == 0.5  #214 (line in Coconut source)
    assert isDenormalized(5e-324)  #215 (line in Coconut source)
    assert not isDenormalized(1.0)  #216 (line in Coconut source)
    assert isNaN(float("nan"))  #217 (line in Coconut source)
    assert isInfinite(float("inf"))  #218 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_RealFloat)  #201 (line in Coconut source)


def test_Numeric_functions() -> None:  #221 (line in Coconut source)
    assert even(2)  #222 (line in Coconut source)
    assert not even(3)  #223 (line in Coconut source)
    assert odd(3)  #224 (line in Coconut source)
    assert not odd(2)  #225 (line in Coconut source)
    assert gcd(4, 6) == 2 == gcd(-4, -6)  #226 (line in Coconut source)
    assert lcm(0, 2) == 0 == lcm(2, 0)  #227 (line in Coconut source)
    assert lcm(4, 6) == 12 == lcm(-4, -6)  #228 (line in Coconut source)
    assert fromIntegral(10) == 10  #229 (line in Coconut source)
    assert realToFrac(0.5) == 0.5  #230 (line in Coconut source)
    assert logBase(2, 8) == 3  #231 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_Numeric_functions)  #221 (line in Coconut source)


def test_Monoids() -> None:  #234 (line in Coconut source)
    assert mappend(Just([]), mempty) == Just([]) == mappend(mempty, Just([]))  #235 (line in Coconut source)
    assert mappend(nothing, Just([])) == Just([]) == mappend(Just([]), nothing)  #236 (line in Coconut source)
    assert mappend(nothing, pure([1,])) == Just([1,])  #237 (line in Coconut source)
    assert (_coconut_op_U3c_U3e)([1, 2], [3, 4]) == [1, 2, 3, 4]  #238 (line in Coconut source)
    assert (_coconut_op_U3c_U3e)("ab", "cd") == "abcd"  #239 (line in Coconut source)
    assert (_coconut_op_U3c_U3e)(Just([1, 2]), Just([3, 4])) == Just([1, 2, 3, 4])  #240 (line in Coconut source)
    assert (_coconut_op_U3c_U3e)(([1,], "a"), ([2,], "b")) == ([1, 2], "ab")  #241 (line in Coconut source)
    assert mconcat([[1,], [2, 3]]) == [1, 2, 3]  #242 (line in Coconut source)
    assert mconcat([]) == mempty  #243 (line in Coconut source)
    assert (_coconut_op_U3c_U3e)({1: "a"}, {1: "b", 2: "c"}) == {1: "a", 2: "c"}  #244 (line in Coconut source)
    assert (_coconut_op_U3c_U3e)({1}, {2}) == {1, 2}  #245 (line in Coconut source)
    assert ((_coconut_op_U3c_U3e)(show, (_coconut_implicit_lambda(lambda _=None: "!"))))(1) == "1!"  #246 (line in Coconut source)
    assert (asTypeOf)(mempty, ([1,], "a")) == ([], "")  #247 (line in Coconut source)
    assert (_coconut_op_U3c_U3e)(None, None) is None  #248 (line in Coconut source)
    try:  #249 (line in Coconut source)
        mappend(1, 2)  #250 (line in Coconut source)
    except TypeError:  #251 (line in Coconut source)
        pass  #252 (line in Coconut source)
    else:  #253 (line in Coconut source)
        assert False  #254 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_Monoids)  #234 (line in Coconut source)


def test_Functor() -> None:  #257 (line in Coconut source)
    assert fmap(error, nothing) == nothing  #258 (line in Coconut source)
    assert (_coconut_op_U3c_U24_U3e)(_coconut_partial((_coconut.operator.add), 1), Just(2)) == Just(3)  #259 (line in Coconut source)
    assert fmap(_coconut_partial((_coconut.operator.add), 1), Left(10)) == Left(10)  #260 (line in Coconut source)
    assert fmap(_coconut_partial((_coconut.operator.add), 1), Right(10)) == Right(11)  #261 (line in Coconut source)
    assert fmap(_coconut_partial((_coconut.operator.add), 1), [1, 2, 3]) == [2, 3, 4]  #262 (line in Coconut source)
    assert fmapConst(10, [1, 2, 3]) == [10, 10, 10]  #263 (line in Coconut source)
    assert fmap(_coconut_partial((_coconut.operator.add), 1), _coconut.frozenset([1, 2])) == _coconut.frozenset([2, 3])  #264 (line in Coconut source)
    assert fmap(lambda x: x + 1, lambda x: x * 2)(3) == 7  #265 (line in Coconut source)
    assert (_coconut_op_U3c_U26_U3e)(Just(1), (_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ()))) == Just(2)  #266 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_Functor)  #257 (line in Coconut source)


def test_Applicative() -> None:  #269 (line in Coconut source)
    assert pure("12") == (fmap)(lambda s: s + "2", pure("1"))  #270 (line in Coconut source)
    assert (_coconut_op_U3c_U2a_U3e)(nothing, Just(10)) == nothing  #271 (line in Coconut source)
    assert (_coconut_op_U3c_U2a_U3e)(Just(_coconut_partial((_coconut.operator.add), 1)), Just(2)) == Just(3)  #272 (line in Coconut source)
    assert (_coconut_op_U3c_U2a_U3e)([_coconut_partial((_coconut.operator.add), 1), _coconut_partial((_coconut.operator.mul), 3)], [10, 20, 30]) == [11, 21, 31, 30, 60, 90]  #273 (line in Coconut source)
    assert (_coconut_op_U3c_U2a_U3e)((_coconut_partial((_coconut.operator.add), 1), _coconut_partial((_coconut.operator.mul), 3)), (10, 20, 30)) == (11, 21, 31, 30, 60, 90)  #274 (line in Coconut source)
    assert (_coconut_op_U3c_U2a_U3e)(pure(error), nothing) == nothing  #275 (line in Coconut source)
    assert (_coconut_op_U3c_U2a_U3e)(pure((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ()))), Just(2)) == Just(3)  #276 (line in Coconut source)
    assert (_coconut_op_U3c_U2a_U3e)(pure((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ()))), Left(10)) == Left(10)  #277 (line in Coconut source)
    assert (_coconut_op_U3c_U2a_U3e)(pure((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ()))), [1, 2, 3]) == [2, 3, 4]  #278 (line in Coconut source)
    assert (_coconut_op_U3c_U2a_U3e)(pure(_coconut_partial((_coconut.operator.add), 1)), _coconut.frozenset([1, 2])) == _coconut.frozenset([2, 3])  #279 (line in Coconut source)
    assert (_coconut_op_U3c_U2a_U3e)(fail("derp"), Right(1)) == Left("derp")  #280 (line in Coconut source)
    assert seqAr(nothing, Just(1)) == nothing  #281 (line in Coconut source)
    assert seqAl(Just(1), nothing) == nothing  #282 (line in Coconut source)
    assert seqAr(Just(1), Just(2)) == Just(2) == seqAl(Just(2), Just(1))  #283 (line in Coconut source)
    assert seqAr([1, 2], [3, 4]) == [3, 4, 3, 4]  #284 (line in Coconut source)
    assert liftA2((_coconut.operator.add), [1, 2, 3], [10, 20, 30]) == [11, 21, 31, 12, 22, 32, 13, 23, 33]  #285 (line in Coconut source)
    assert liftA2((_coconut_comma_op), Just(1), Just("a")) == Just((1, "a"))  #286 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_Applicative)  #269 (line in Coconut source)


def test_Monad() -> None:  #289 (line in Coconut source)
    assert nothing == (_coconut_op_U3e_U3e_U3e_U3d)(nothing, Just)  #290 (line in Coconut source)
    assert nothing == bindFrom(Just, nothing)  #291 (line in Coconut source)
    assert Just(2) == (_coconut_op_U3e_U3e_U3e_U3d)(Just(1), (lambda x: Just(x + 1)))  #292 (line in Coconut source)
    assert Left(2) == (_coconut_op_U3e_U3e_U3e_U3d)(Left(2), Right)  #293 (line in Coconut source)
    assert Left(2) == bindFrom(Right, Left(2))  #294 (line in Coconut source)
    assert Left(2) == (_coconut_op_U3e_U3e_U3e_U3d)(Right(2), Left)  #295 (line in Coconut source)
    assert Just(2) == (_coconut_op_U3e_U3e_U3e)(Just(1), Just(2))  #296 (line in Coconut source)
    assert nothing == (_coconut_op_U3e_U3e_U3e)(nothing, Just(2))  #297 (line in Coconut source)
    assert Right(2) == (_coconut_op_U3e_U3e_U3e)(Right(1), Right(2))  #298 (line in Coconut source)
    assert Left(1) == (_coconut_op_U3e_U3e_U3e)(Left(1), Right(2))  #299 (line in Coconut source)
    assert [] == (_coconut_op_U3e_U3e_U3e)([], [1,])  #300 (line in Coconut source)
    assert fail("derp") == (fmap)(_coconut_partial((_coconut.operator.add), 1), fail("derp"))  #301 (line in Coconut source)
    assert nothing == (_coconut_op_U3e_U3e_U3e_U3d)(Just(1), _coconut_forward_compose(str, fail))  #302 (line in Coconut source)
    assert Left(1) == (_coconut_op_U3e_U3e_U3e_U3d)(Left(1), _coconut_forward_compose(str, fail))  #303 (line in Coconut source)
    assert Left("1") == (_coconut_op_U3e_U3e_U3e_U3d)(Right(1), _coconut_forward_compose(str, fail))  #304 (line in Coconut source)
    assert [] == (_coconut_op_U3e_U3e_U3e_U3d)([1, 2], _coconut_forward_compose(str, fail))  #305 (line in Coconut source)
    assert Just(1) == (_coconut_op_U3e_U3e_U3e_U3d)(Just(1), return_)  #306 (line in Coconut source)
    assert Just(2) == (_coconut_op_U3e_U3e_U3e_U3d)(Just(1), (lambda _: return_(2)))  #307 (line in Coconut source)
    assert nothing == (_coconut_op_U3e_U3e_U3e_U3d)(nothing, return_)  #308 (line in Coconut source)
    assert [1,] == (_coconut_op_U3e_U3e_U3e_U3d)([1,], return_)  #309 (line in Coconut source)
    assert [2, 3] == (_coconut_op_U3e_U3e_U3e_U3d)([1, 2], (lambda x: return_(x + 1)))  #310 (line in Coconut source)
    assert [1, 10, 2, 20] == (_coconut_op_U3e_U3e_U3e_U3d)([1, 2], (lambda x: [x, x * 10]))  #311 (line in Coconut source)
    assert [] == (_coconut_op_U3e_U3e_U3e_U3d)([], return_)  #312 (line in Coconut source)
    assert Right(1) == (_coconut_op_U3e_U3e_U3e_U3d)(Right(1), return_)  #313 (line in Coconut source)
    assert Right(2) == (_coconut_op_U3e_U3e_U3e_U3d)(Right(1), (lambda x: return_(x + 1)))  #314 (line in Coconut source)
    assert join(return_(return_(5))) == return_(5)  #315 (line in Coconut source)
    assert Just(1) == join(Just(Just(1)))  #316 (line in Coconut source)
    assert nothing == join(Just(nothing))  #317 (line in Coconut source)
    assert nothing == join(nothing)  #318 (line in Coconut source)
    assert [1, 2, 3, 4, 5, 6] == join([[1, 2, 3], [], [4,], [5, 6]])  #319 (line in Coconut source)
    assert [1,] == join([fail("derp"), return_(1)])  #320 (line in Coconut source)
    safe_recip = (lambda x: nothing if x == 0 else Just(1 / x))  #321 (line in Coconut source)
    assert ((_coconut_op_U3e_U3d_U3e)(safe_recip, safe_recip))(4) == Just(4.0)  #322 (line in Coconut source)
    assert ((_coconut_op_U3e_U3d_U3e)(safe_recip, safe_recip))(0) == nothing  #323 (line in Coconut source)
    glob = [1,]  #324 (line in Coconut source)

    @_coconut_tco  #326 (line in Coconut source)
    def mutate_glob(x: int) -> Maybe[int]:  #326 (line in Coconut source)
        glob[0] = 2  # NOQA (deliberate mutation to check that bind doesn't call the function)  #327 (line in Coconut source)
        return _coconut_tail_call_of(Just)(glob[0])  #328 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(mutate_glob, None, lambda: {"int": lambda: int, "Maybe": lambda: Maybe})  #326 (line in Coconut source)


    assert nothing == (_coconut_op_U3e_U3e_U3e_U3d)(nothing, mutate_glob)  #330 (line in Coconut source)
    assert glob[0] == 1, _coconut_assert_msg('glob[0] == 1', 'glob[0]', glob[0])  #331 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_Monad)  #289 (line in Coconut source)


def test_do() -> None:  #334 (line in Coconut source)
    assert Left(3) == do([  #335 (line in Coconut source)
        Right(1),  #336 (line in Coconut source)
        Right(2),  #337 (line in Coconut source)
        Left(3),  #338 (line in Coconut source)
        Right(4)],  #339 (line in Coconut source)
        lambda *xs: error(repr(xs)))  #340 (line in Coconut source)
    @_coconut_partial(do, [Right(1), Right(2)])  #341 (line in Coconut source)
    @_coconut_tco  #342 (line in Coconut source)
    def right3(x: int, y: int) -> Either[T.Any, int]:  #342 (line in Coconut source)
        return _coconut_tail_call_of(Right)(x + y)  #342 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(right3, None, lambda: {"int": lambda: int, "Either": lambda: Either, "T": lambda: T})  #341 (line in Coconut source)


    assert right3 == Right(3)  #343 (line in Coconut source)

    @do  #345 (line in Coconut source)
    def safe_div(x: int, y: int) -> T.Generator[T.Any, T.Any, float]:  #346 (line in Coconut source)
        a = yield Just(x)  #347 (line in Coconut source)
        b = yield (nothing if y == 0 else Just(y))  #348 (line in Coconut source)
        return a / b  #349 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(safe_div, None, lambda: {"int": lambda: int, "T": lambda: T, "float": lambda: float})  #345 (line in Coconut source)


    assert safe_div(6, 3) == Just(2.0)  #351 (line in Coconut source)
    assert safe_div(6, 0) == nothing  #352 (line in Coconut source)

    @do  #354 (line in Coconut source)
    def pairs() -> T.Generator[T.Any, T.Any, (_coconut.typing.Tuple[int, str])]:  #355 (line in Coconut source)
        x = yield [1, 2]  #356 (line in Coconut source)
        y = yield ["a", "b"]  #357 (line in Coconut source)
        return (x, y)  #358 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(pairs, None, lambda: {"T": lambda: T, "_coconut": lambda: _coconut, "int": lambda: int, "str": lambda: str})  #354 (line in Coconut source)


    assert pairs() == [(1, "a"), (1, "b"), (2, "a"), (2, "b")]  #360 (line in Coconut source)

    @do  #362 (line in Coconut source)
    def pythagorean(n: int) -> T.Generator[T.Any, T.Any, (_coconut.typing.Tuple[int, int, int])]:  #363 (line in Coconut source)
        a = yield (list)(range(1, n))  #364 (line in Coconut source)
        b = yield (list)(range(a, n))  #365 (line in Coconut source)
        c = yield (list)(range(b, n))  #366 (line in Coconut source)
        yield guard(a**2 + b**2 == c**2)  #367 (line in Coconut source)
        return (a, b, c)  #368 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(pythagorean, None, lambda: {"int": lambda: int, "T": lambda: T, "_coconut": lambda: _coconut})  #362 (line in Coconut source)


    assert pythagorean(14) == [(3, 4, 5), (5, 12, 13), (6, 8, 10)]  #370 (line in Coconut source)

    @do  #372 (line in Coconut source)
    def no_binds() -> T.Generator[T.Any, T.Any, int]:  #373 (line in Coconut source)
        return 1  #374 (line in Coconut source)
        yield  #375 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(no_binds, None, lambda: {"T": lambda: T, "int": lambda: int})  #372 (line in Coconut source)


    assert no_binds() == pure(1)  #377 (line in Coconut source)
    assert (asTypeOf)(no_binds(), [0,]) == [1,]  #378 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_do)  #334 (line in Coconut source)


def test_Alternative() -> None:  #381 (line in Coconut source)
    assert (_coconut_op_U3c_U7c_U3e)(nothing, Just(1)) == Just(1)  #382 (line in Coconut source)
    assert (_coconut_op_U3c_U7c_U3e)(Just(2), Just(1)) == Just(2)  #383 (line in Coconut source)
    assert (_coconut_op_U3c_U7c_U3e)([1,], [2,]) == [1, 2]  #384 (line in Coconut source)
    assert (_coconut_op_U3c_U7c_U3e)(Left(1), Right(2)) == Right(2)  #385 (line in Coconut source)
    assert (_coconut_op_U3c_U7c_U3e)(empty, Just(1)) == Just(1)  #386 (line in Coconut source)
    assert (_coconut_op_U3c_U7c_U3e)(Just(1), empty) == Just(1)  #387 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_Alternative)  #381 (line in Coconut source)


def test_Foldable() -> None:  #390 (line in Coconut source)
    assert sequence_([[1,], [2,], [3,]]) == [(),]  #391 (line in Coconut source)
    assert sequence_([[1,], [], [3,]]) == []  #392 (line in Coconut source)
    assert sequence_([Just(1), Just(2), Just(3)]) == Just(())  #393 (line in Coconut source)
    assert sequence_([Just(1), nothing, Just(3)]) == nothing  #394 (line in Coconut source)
    assert sequence_([Right(1), Right(2), Right(3)]) == Right(())  #395 (line in Coconut source)
    assert sequence_([Right(1), Left(2), Right(3)]) == Left(2)  #396 (line in Coconut source)
    assert mapM_(Just, [1, 2, 3]) == Just(())  #397 (line in Coconut source)
    assert foldMap(lambda x: [x, x], [[1,], [2, 3]]) == [[1,], [1,], [2, 3], [2, 3]]  #398 (line in Coconut source)
    assert foldMap(lambda x: [x,], Just(1)) == [1,]  #399 (line in Coconut source)
    assert foldr((_coconut.operator.pow), 2, [1, 2, 3]) == 1  #400 (line in Coconut source)
    assert foldl((_coconut.operator.pow), 2, [1, 2, 3]) == 64  #401 (line in Coconut source)
    assert (list)(foldr(cons, [], [2, 3, 4])) == [2, 3, 4]  #402 (line in Coconut source)
    assert (list)(foldl(flip(cons), [], [2, 3, 4])) == [4, 3, 2]  #403 (line in Coconut source)
    assert foldr1((_coconut_minus), [10, 4, 3]) == 9  #404 (line in Coconut source)
    assert foldl1((_coconut_minus), [10, 4, 3]) == 3  #405 (line in Coconut source)
    assert null([])  #406 (line in Coconut source)
    assert not null([1,])  #407 (line in Coconut source)
    assert null(nothing)  #408 (line in Coconut source)
    assert not null(Just(1))  #409 (line in Coconut source)
    assert null(Left(1))  #410 (line in Coconut source)
    assert null(iter(()))  #411 (line in Coconut source)
    assert length([]) == 0  #412 (line in Coconut source)
    assert length([1, 2, 3]) == 3  #413 (line in Coconut source)
    assert length(Just(1)) == 1  #414 (line in Coconut source)
    assert length(Left(1)) == 0  #415 (line in Coconut source)
    assert length({1: "a", 2: "b"}) == 2  #416 (line in Coconut source)
    assert length((x for x in range(5))) == 5  #417 (line in Coconut source)
    assert (elem)(1, [1, 2, 3])  #418 (line in Coconut source)
    assert not ((elem)(1, [2, 3]))  #419 (line in Coconut source)
    assert (elem)(1, Just(1))  #420 (line in Coconut source)
    assert (elem)("a", {1: "a"})  #421 (line in Coconut source)
    assert maximum([1, 2, 3]) == 3  #422 (line in Coconut source)
    assert minimum([1, 2, 3]) == 1  #423 (line in Coconut source)
    assert sum([2, 3, 4]) == 9  #424 (line in Coconut source)
    assert product([2, 3, 4]) == 24  #425 (line in Coconut source)
    assert sum(Just(3)) == 3  #426 (line in Coconut source)
    assert product([]) == 1  #427 (line in Coconut source)
    assert (list)(toList(Just(1))) == [1,]  #428 (line in Coconut source)
    assert (list)(toList(Right(1))) == [1,]  #429 (line in Coconut source)
    assert (list)(toList(Left(1))) == []  #430 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_Foldable)  #390 (line in Coconut source)


@pytest.mark.parametrize("_sequence", [sequenceA, sequence])  #433 (line in Coconut source)
def test_sequence(_sequence: T.Any) -> None:  #434 (line in Coconut source)
    assert _sequence([Just(1), nothing, Just(3)]) == nothing  #435 (line in Coconut source)
    assert _sequence([Right(1), Right(2), Left(3), Right(4)]) == Left(3)  #436 (line in Coconut source)
    assert _sequence([[1, 2, 3], [], [4,], [5, 6]]) == []  #437 (line in Coconut source)
    assert _sequence([Just(1), Just(2), Just(3)]) == Just([1, 2, 3])  #438 (line in Coconut source)
    assert _sequence((Just(1), Just(2))) == Just((1, 2))  #439 (line in Coconut source)
    assert _sequence([Right(1), Right(2), Right(3)]) == Right([1, 2, 3])  #440 (line in Coconut source)
    assert _sequence([[1, 2], [3,]]) == [[1, 3], [2, 3]]  #441 (line in Coconut source)
    assert _sequence(Just([1, 2])) == [Just(1), Just(2)]  #442 (line in Coconut source)
    assert (asTypeOf)(_sequence(nothing), []) == [nothing,]  #443 (line in Coconut source)
    assert _sequence({"a": Just(1), "b": Just(2)}) == Just({"a": 1, "b": 2})  #444 (line in Coconut source)
    assert (asTypeOf)(_sequence([]), Just(None)) == Just([])  #445 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_sequence)  #433 (line in Coconut source)


@pytest.mark.parametrize("_traverse", [traverse, mapM])  #448 (line in Coconut source)
def test_traverse(_traverse: T.Any) -> None:  #449 (line in Coconut source)
    assert _traverse(lambda x: [x,], [1, 2, 3]) == [[1, 2, 3],]  #450 (line in Coconut source)
    assert _traverse(Just, [Just(1), nothing, Just(2)]) == Just([Just(1), nothing, Just(2)])  #451 (line in Coconut source)
    assert _traverse(lambda x: Just(x) if x > 0 else nothing, [1, 2]) == Just([1, 2])  #452 (line in Coconut source)
    assert _traverse(lambda x: Just(x) if x > 0 else nothing, [1, 0]) == nothing  #453 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_traverse)  #448 (line in Coconut source)


def test_Miscellaneous_functions() -> None:  #456 (line in Coconut source)
    assert id(10) == 10  #457 (line in Coconut source)
    assert const(10)(5) == 10  #458 (line in Coconut source)
    def _coconut_lambda_1(x: int):  #459 (line in Coconut source)
        return x + 1  #459 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_1, None, lambda: {"int": lambda: int})  #459 (line in Coconut source)



    assert ((dot)(abs, (_coconut_lambda_1)))(-3) == 2  #459 (line in Coconut source)
    assert flip((_coconut_minus))(10, 5) == -5  #460 (line in Coconut source)
    assert (apply)(abs, -2) == 2 == (_coconut_op_U24_U24)(abs, -2)  #461 (line in Coconut source)
    assert of((_coconut.operator.truediv), 6)(2) == 3  #462 (line in Coconut source)
    assert of(lambda x, y, z: (x, y, z), 1, 2)(3) == (1, 2, 3)  #463 (line in Coconut source)
    assert until(lambda x: x < 0, _coconut_partial(subtract, 1), 10) == -1  #464 (line in Coconut source)
    assert until(lambda x: x > 10**5, (_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())), 0) == 10**5 + 1  #465 (line in Coconut source)
    assert asTypeOf(5, 10) == 5  #466 (line in Coconut source)
    assert asTypeOf(pure([]), nothing) == Just([])  #467 (line in Coconut source)
    assert asTypeOf(fail("herp"), Right(1)) == Left("herp")  #468 (line in Coconut source)
    assert asTypeOf(mempty, Just([])) == nothing  #469 (line in Coconut source)

    class Test(_coconut.collections.namedtuple("Test", ('x',))):  #471 (line in Coconut source)
        __slots__ = ()  #471 (line in Coconut source)
        _coconut_is_data = True  #471 (line in Coconut source)
        __match_args__ = ('x',)  #471 (line in Coconut source)
        def __add__(self, other): return _coconut.NotImplemented  #471 (line in Coconut source)
        def __mul__(self, other): return _coconut.NotImplemented  #471 (line in Coconut source)
        def __rmul__(self, other): return _coconut.NotImplemented  #471 (line in Coconut source)
        __ne__ = _coconut.object.__ne__  #471 (line in Coconut source)
        def __eq__(self, other):  #471 (line in Coconut source)
            return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #471 (line in Coconut source)
        def __hash__(self):  #471 (line in Coconut source)
            return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #471 (line in Coconut source)
        if not TYPE_CHECKING:  #471 (line in Coconut source)
            _make = _coconut.classmethod(_coconut.data_fields_make)  #471 (line in Coconut source)
            _replace = _coconut.data_fields_replace  #471 (line in Coconut source)
            _asdict = _coconut.data_fields_asdict  #471 (line in Coconut source)
            __repr__ = _coconut.data_fields_repr  #471 (line in Coconut source)
            __replace__ = _coconut.data_copy_replace  #471 (line in Coconut source)
            if _coconut.namedtuple_fields_use_overrides: (x,) = _coconut.data_field_getters(1)  #471 (line in Coconut source)
            __reduce__ = _coconut_data_reduce  #471 (line in Coconut source)

        @staticmethod  #472 (line in Coconut source)
        @_coconut_tco  #473 (line in Coconut source)
        def __mempty__() -> T.Any:  #473 (line in Coconut source)
            return _coconut_tail_call_of(pure)(0)  #473 (line in Coconut source)


        @staticmethod  #475 (line in Coconut source)
        @_coconut_tco  #476 (line in Coconut source)
        def __pure__(x: T.Any) -> Test:  #476 (line in Coconut source)
            return _coconut_tail_call_of(Test)(x)  #476 (line in Coconut source)


        if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), {"T": lambda: T, "Test": lambda: Test}, data_fields=('x',))  #476 (line in Coconut source)

    assert (asTypeOf)(mempty, Test(1)) == Test(0)  #478 (line in Coconut source)
    errs = [raised(lambda: raise_error("derp")) for raise_error in [error, errorWithoutStackTrace]]  #479 (line in Coconut source)
    assert and_(((isinstance)(err, ErrorCall) and str(err) == "derp" for err in errs)), errs  #480 (line in Coconut source)
    try:  #481 (line in Coconut source)
        undefined + 1  # pyright: ignore  #482 (line in Coconut source)
    except ErrorCall:  #483 (line in Coconut source)
        pass  #484 (line in Coconut source)
    except TypeError:  #485 (line in Coconut source)
        pass  #486 (line in Coconut source)
    else:  #487 (line in Coconut source)
        assert False  #488 (line in Coconut source)
    try:  #489 (line in Coconut source)
        bool(undefined)  #490 (line in Coconut source)
    except ErrorCall:  #491 (line in Coconut source)
        pass  #492 (line in Coconut source)
    else:  #493 (line in Coconut source)
        assert False  #494 (line in Coconut source)
    assert repr(undefined) == "undefined"  #495 (line in Coconut source)
    assert seq(1, 2) == 2  #496 (line in Coconut source)
    assert (cbv)(abs, -2) == 2  #497 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_Miscellaneous_functions)  #456 (line in Coconut source)


def test_currying() -> None:  #500 (line in Coconut source)
    assert curried((_coconut.operator.add))(1)(2) == 3 == curried((_coconut.operator.add))(1, 2)  #501 (line in Coconut source)
    add3 = curried(lambda x, y, z: x + y + z)  #502 (line in Coconut source)
    assert add3(1)(2)(3) == add3(1, 2)(3) == add3(1)(2, 3) == add3(1, 2, 3) == 6  #503 (line in Coconut source)
    assert uncurried(curried((_coconut.operator.add)))(1, 2) == 3  #504 (line in Coconut source)
    assert uncurried(lambda x: lambda y: x - y)(3, 2) == 1  #505 (line in Coconut source)
    assert of(lambda x: lambda y: x * y, 2, 3) == 6  #506 (line in Coconut source)
    assert of(lambda x, y=1: x + y, 1, y=2) == 3  #507 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_currying)  #500 (line in Coconut source)


def test_List_operations() -> None:  #510 (line in Coconut source)
    assert (list)(cons(1, [2, 3])) == [1, 2, 3]  #511 (line in Coconut source)
    assert (list)(map(_coconut_partial((_coconut.operator.add), 1), [1, 2, 3])) == [2, 3, 4]  #512 (line in Coconut source)
    assert (list)((_coconut_op_U2b_U2b)([1, 2], [3, 4])) == [1, 2, 3, 4]  #513 (line in Coconut source)
    assert (_coconut_op_U2b_U2b)("ab", "cd") == "abcd"  #514 (line in Coconut source)
    assert (list)(filter(lambda x: x > 1, [1, 2, 3])) == [2, 3]  #515 (line in Coconut source)
    assert filter(((lambda _coconut_obj: _coconut_obj.isupper()) if TYPE_CHECKING else _coconut.operator.methodcaller("isupper")), "aBcD") == "BD"  #516 (line in Coconut source)
    assert head([1, 2, 3]) == 1  #517 (line in Coconut source)
    assert last([1, 2, 3]) == 3  #518 (line in Coconut source)
    assert tail([1, 2, 3]) == [2, 3]  #519 (line in Coconut source)
    assert init([1, 2, 3]) == [1, 2]  #520 (line in Coconut source)
    assert (_coconut_op_U21_U21)([1, 2, 3], 1) == 2 == (at)(_coconut_reiterable(_coconut_func() for _coconut_func in (lambda: 1, lambda: 2, lambda: 3)), 1)  #521 (line in Coconut source)
    assert reverse([1, 2, 3]) == [3, 2, 1]  #522 (line in Coconut source)
    assert reverse("abc") == "cba"  #523 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_List_operations)  #510 (line in Coconut source)


def test_Special_folds() -> None:  #526 (line in Coconut source)
    assert and_([True, True])  #527 (line in Coconut source)
    assert or_([False, True])  #528 (line in Coconut source)
    assert any(_coconut_partial((_coconut.operator.eq), 2), [1, 2, 3])  #529 (line in Coconut source)
    assert not all(_coconut_partial((_coconut.operator.eq), 2), [1, 2, 3])  #530 (line in Coconut source)
    assert (list)(concat([])) == []  #531 (line in Coconut source)
    assert (list)(concat([[],])) == []  #532 (line in Coconut source)
    assert (list)(concat([[1,], [2, 3]])) == [1, 2, 3]  #533 (line in Coconut source)
    assert (list)(concatMap(lambda x: [x, x], [1, 2])) == [1, 1, 2, 2]  #534 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_Special_folds)  #526 (line in Coconut source)


def test_Scans() -> None:  #537 (line in Coconut source)
    assert (list)(scanl((_coconut.operator.add), 0, [1, 2, 3])) == [0, 1, 3, 6]  #538 (line in Coconut source)
    assert (list)(scanl1((_coconut.operator.add), [1, 2, 3])) == [1, 3, 6]  #539 (line in Coconut source)
    assert (list)(scanr((_coconut.operator.add), 0, [1, 2, 3])) == [6, 5, 3, 0]  #540 (line in Coconut source)
    assert (list)(scanr1((_coconut.operator.add), [1, 2, 3])) == [6, 5, 3]  #541 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_Scans)  #537 (line in Coconut source)


def test_Infinite_lists() -> None:  #544 (line in Coconut source)
    assert (list)((take)(3, iterate(_coconut_partial(subtract, 1), 3))) == [3, 2, 1]  #545 (line in Coconut source)
    assert (list)(_coconut_iter_getitem(repeat(1), _coconut.slice(None, 3))) == [1, 1, 1] == replicate(3, 1)  #546 (line in Coconut source)
    assert (list)(_coconut_iter_getitem(cycle([1, 2]), _coconut.slice(None, 4))) == [1, 2, 1, 2]  #547 (line in Coconut source)
    assert (list)(take(5, (map)(lambda x: x * x, enumFrom(1)))) == [1, 4, 9, 16, 25]  #548 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_Infinite_lists)  #544 (line in Coconut source)


def test_Sublists() -> None:  #551 (line in Coconut source)
    assert take(2, [1, 2, 3]) == [1, 2]  #552 (line in Coconut source)
    assert drop(2, [1, 2, 3]) == [3,]  #553 (line in Coconut source)
    assert take(-1, [1,]) == []  #554 (line in Coconut source)
    assert (fmap)(list, splitAt(2, [1, 2, 3, 4])) == ([1, 2], [3, 4])  #555 (line in Coconut source)
    assert (list)(takeWhile(lambda x: x < 2, [0, 1, 2, 3])) == [0, 1]  #556 (line in Coconut source)
    assert (list)(dropWhile(lambda x: x < 2, [0, 1, 2, 3])) == [2, 3]  #557 (line in Coconut source)
    assert span(lambda x: x < 2, [0, 1, 2, 3]) == ([0, 1], [2, 3])  #558 (line in Coconut source)
    assert break_(lambda x: x > 2, [1, 2, 3]) == ([1, 2], [3,])  #559 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_Sublists)  #551 (line in Coconut source)


def test_Searching_lists() -> None:  #562 (line in Coconut source)
    assert (notElem)(10, [1, 2, 3])  #563 (line in Coconut source)
    assert lookup("b", [("a", 1), ("b", 2), ("c", 3)]) == Just(2)  #564 (line in Coconut source)
    assert lookup("b", [("a", 1),]) == nothing  #565 (line in Coconut source)
    assert lookup("a", []) == nothing  #566 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_Searching_lists)  #562 (line in Coconut source)


def test_Zipping_and_unzipping_lists() -> None:  #569 (line in Coconut source)
    assert (list)(zip([1, 2], [3, 4])) == [(1, 3), (2, 4)]  #570 (line in Coconut source)
    assert unzip([(1, 3), (2, 4)]) == ([1, 2], [3, 4])  #571 (line in Coconut source)
    assert (list)(zip3([1, 2], [3, 4], [5, 6])) == [(1, 3, 5), (2, 4, 6)]  #572 (line in Coconut source)
    assert unzip3([(1, 3, 5), (2, 4, 6)]) == ([1, 2], [3, 4], [5, 6])  #573 (line in Coconut source)
    assert (list)(zipWith((_coconut.operator.add), [1, 2], [10, 20])) == [11, 22]  #574 (line in Coconut source)
    assert (list)(zipWith3(lambda x, y, z: x + y + z, [1, 2], [10, 20], [100, 200])) == [111, 222]  #575 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_Zipping_and_unzipping_lists)  #569 (line in Coconut source)


def test_Functions_on_strings() -> None:  #578 (line in Coconut source)
    assert lines("\nabc\ndef\n") == ["", "abc", "def"]  #579 (line in Coconut source)
    assert lines("") == []  #580 (line in Coconut source)
    assert lines("a\n\nb") == ["a", "", "b"]  #581 (line in Coconut source)
    assert words(" abc def ") == ["abc", "def"]  #582 (line in Coconut source)
    assert unlines(["abc", "def"]) == "abc\ndef\n"  #583 (line in Coconut source)
    assert unlines(["abc",]) == "abc\n"  #584 (line in Coconut source)
    assert unlines([]) == ""  #585 (line in Coconut source)
    assert unwords(["abc", "def"]) == "abc def"  #586 (line in Coconut source)
    assert unwords(["abc",]) == "abc"  #587 (line in Coconut source)
    assert unwords([]) == ""  #588 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_Functions_on_strings)  #578 (line in Coconut source)


def test_Show() -> None:  #591 (line in Coconut source)
    assert show(1) == "1"  #592 (line in Coconut source)
    assert show("abc") == '"abc"'  #593 (line in Coconut source)
    assert show('a"b\n') == '"a\\"b\\n"'  #594 (line in Coconut source)
    assert show(Just(-1)) == "Just (-1)"  #595 (line in Coconut source)
    assert show(Just(Just([1, 2]))) == "Just (Just [1,2])"  #596 (line in Coconut source)
    assert show(Left((1, "a"))) == 'Left (1,"a")'  #597 (line in Coconut source)
    assert show(nothing) == "Nothing"  #598 (line in Coconut source)
    assert show([lt, eq, gt]) == "[LT,EQ,GT]"  #599 (line in Coconut source)
    assert show(True) == "True"  #600 (line in Coconut source)
    assert show(None) == "()" == show(())  #601 (line in Coconut source)
    assert show((over)(1, 3)) == "1 % 3"  #602 (line in Coconut source)
    assert show(Just((over)(-1, 3))) == "Just ((-1) % 3)"  #603 (line in Coconut source)
    assert show(0.1) == "0.1"  #604 (line in Coconut source)
    assert show(0.01) == "1.0e-2"  #605 (line in Coconut source)
    assert show(1e7) == "1.0e7"  #606 (line in Coconut source)
    assert show(1234567.0) == "1234567.0"  #607 (line in Coconut source)
    assert show(-1.5) == "-1.5"  #608 (line in Coconut source)
    assert show(float("inf")) == "Infinity"  #609 (line in Coconut source)
    assert show({1: "a"}) == 'fromList [(1,"a")]'  #610 (line in Coconut source)
    assert show("\xe9" + "1") == '"\\233\\&1"'  #611 (line in Coconut source)
    assert show("123") == '"123"'  #612 (line in Coconut source)
    assert show("\x0eH\x0f1") == r'"\SO\&H\SI1"'  #613 (line in Coconut source)
    assert show(pure(1)) == "pure 1"  #614 (line in Coconut source)
    assert shows(3)("abc") == "3abc"  #615 (line in Coconut source)
    assert showList([1,])("abc") == "[1]abc"  #616 (line in Coconut source)
    assert showList(_coconut_reiterable(_coconut_func() for _coconut_func in (lambda: 1, lambda: 2)))("") == "[1,2]"  #617 (line in Coconut source)
    assert showString("abc")("def") == "abcdef"  #618 (line in Coconut source)
    assert showChar("a")("bcd") == "abcd"  #619 (line in Coconut source)
    assert showParen(True, showString("abc"))("def") == "(abc)def"  #620 (line in Coconut source)
    assert showParen(False, showString("abc"))("def") == "abcdef"  #621 (line in Coconut source)
    assert showsPrec(11, -5)("") == "(-5)"  #622 (line in Coconut source)

    class P(_coconut.collections.namedtuple("P", ('x', 'y'))):  #624 (line in Coconut source)
        __slots__ = ()  #624 (line in Coconut source)
        _coconut_is_data = True  #624 (line in Coconut source)
        __match_args__ = ('x', 'y')  #624 (line in Coconut source)
        def __add__(self, other): return _coconut.NotImplemented  #624 (line in Coconut source)
        def __mul__(self, other): return _coconut.NotImplemented  #624 (line in Coconut source)
        def __rmul__(self, other): return _coconut.NotImplemented  #624 (line in Coconut source)
        __ne__ = _coconut.object.__ne__  #624 (line in Coconut source)
        def __eq__(self, other):  #624 (line in Coconut source)
            return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #624 (line in Coconut source)
        def __hash__(self):  #624 (line in Coconut source)
            return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #624 (line in Coconut source)
        if not TYPE_CHECKING:  #624 (line in Coconut source)
            _make = _coconut.classmethod(_coconut.data_fields_make)  #624 (line in Coconut source)
            _replace = _coconut.data_fields_replace  #624 (line in Coconut source)
            _asdict = _coconut.data_fields_asdict  #624 (line in Coconut source)
            __repr__ = _coconut.data_fields_repr  #624 (line in Coconut source)
            __replace__ = _coconut.data_copy_replace  #624 (line in Coconut source)
            if _coconut.namedtuple_fields_use_overrides: (x, y,) = _coconut.data_field_getters(2)  #624 (line in Coconut source)
            __reduce__ = _coconut_data_reduce  #624 (line in Coconut source)

        def __show__(self) -> str:  #625 (line in Coconut source)
            return "P!"  #625 (line in Coconut source)


        if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), {"str": lambda: str}, data_fields=('x', 'y'))  #625 (line in Coconut source)

    assert show(Just(P(1, 2))) == "Just P!"  #627 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_Show)  #591 (line in Coconut source)


def test_Read() -> None:  #630 (line in Coconut source)
    assert read("[]") == []  #631 (line in Coconut source)
    assert read("10") == 10  #632 (line in Coconut source)
    assert read("-10") == -10  #633 (line in Coconut source)
    assert read(' "abc" ') == "abc"  #634 (line in Coconut source)
    assert read("Just (-1)") == Just(-1)  #635 (line in Coconut source)
    assert read("[Left 1,Right (Just LT)]") == [Left(1), Right(Just(lt))]  #636 (line in Coconut source)
    assert read("(1,True,'x')") == (1, True, "x")  #637 (line in Coconut source)
    assert read("1 % 3") == (over)(1, 3)  #638 (line in Coconut source)
    assert read("1", float) == 1.0  #639 (line in Coconut source)
    assert read("1.5e3") == 1500.0  #640 (line in Coconut source)
    xs = [Just([1, 2]), (nothing, "a\nb"), [lt, gt], Left((over)(-1, 2)), 1.0e-2, {1: (2, 3)}]  #641 (line in Coconut source)
    assert [read(show(x)) for x in xs] == xs  #642 (line in Coconut source)
    bads = ["Just", "[1,", "Foo 1", "1 2"]  #643 (line in Coconut source)
    assert [(isinstance)(raised(lambda: read(bad)), ValueError) for bad in bads] == [True,] * len(bads)  #644 (line in Coconut source)
    try:  #645 (line in Coconut source)
        read("1", str)  #646 (line in Coconut source)
    except ValueError:  #647 (line in Coconut source)
        pass  #648 (line in Coconut source)
    else:  #649 (line in Coconut source)
        assert False  #650 (line in Coconut source)
    assert reads("1 rest") == [(1, " rest"),]  #651 (line in Coconut source)
    assert lex(" hello world") == [("hello", " world"),]  #652 (line in Coconut source)
    assert lex("<= 1") == [("<=", " 1"),]  #653 (line in Coconut source)
    assert lex("") == [("", ""),]  #654 (line in Coconut source)
    assert lex("12.5e-3 x") == [("12.5e-3", " x"),]  #655 (line in Coconut source)
    assert lex("'a' b") == [("'a'", " b"),]  #656 (line in Coconut source)
    assert readParen(True, reads)("(1) x") == [(1, " x"),]  #657 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_Read)  #630 (line in Coconut source)


def test_IO() -> None:  #660 (line in Coconut source)
    assert unIO(pure(5)) == 5  #661 (line in Coconut source)
    assert unIO(mempty) == mempty  #662 (line in Coconut source)
    assert unIO(mappend(mempty, asIO(pure(gt)))) == gt  #663 (line in Coconut source)
    assert unIO((fmap)(_coconut_complex_partial(_coconut.operator.mul, {1: 2}, 2, ()), pure(5))) == 10  #664 (line in Coconut source)
    try:  #665 (line in Coconut source)
        unIO(fail("herp"))  #666 (line in Coconut source)
    except IOError as err:  #667 (line in Coconut source)
        assert str(err) == "herp"  #668 (line in Coconut source)
    else:  #669 (line in Coconut source)
        assert False, "expected error"  #670 (line in Coconut source)
    assert 6 == unIO((_coconut_op_U3e_U3e_U3e_U3d)(pure(5), (lambda x: pure(x + 1))))  #671 (line in Coconut source)
    @_coconut_partial(do, [asIO(pure(1)), pure(2)])  #672 (line in Coconut source)
    @_coconut_tco  #673 (line in Coconut source)
    def three(x1: int, x2: int) -> T.Any:  #673 (line in Coconut source)
        return _coconut_tail_call_of(pure)(x1 + x2)  #673 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(three, None, lambda: {"int": lambda: int, "T": lambda: T})  #672 (line in Coconut source)


    assert unIO(three) == 3  #674 (line in Coconut source)
# IO is stack-safe
    assert unIO(mapM_(pure, range(10**5))) == ()  #676 (line in Coconut source)
    assert unIO(foldl(lambda acc, x: (_coconut_op_U3e_U3e_U3e_U3d)(acc, (lambda y: pure(x + y))), pure(0), range(10**4))) == sum(range(10**4))  #677 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_IO)  #660 (line in Coconut source)


def test_IO_output(capsys: T.Any) -> None:  #680 (line in Coconut source)
    unIO((_coconut_op_U3e_U3e_U3e)((_coconut_op_U3e_U3e_U3e)((_coconut_op_U3e_U3e_U3e)(putStrLn("hello"), putStr("a")), print(Just("b"))), mapM_(print, [1, 2])))  #681 (line in Coconut source)
    assert capsys.readouterr().out == 'hello\naJust "b"\n1\n2\n'  #682 (line in Coconut source)

    @runIO  #684 (line in Coconut source)
    @do  #685 (line in Coconut source)
    def main() -> T.Generator[T.Any, T.Any, int]:  #686 (line in Coconut source)
        yield putStrLn("start")  #687 (line in Coconut source)
        x = yield pure(1)  #688 (line in Coconut source)
        yield print(x)  #689 (line in Coconut source)
        return x + 1  #690 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(main, None, lambda: {"T": lambda: T, "int": lambda: int})  #684 (line in Coconut source)


    assert main() == 2  #692 (line in Coconut source)
    assert capsys.readouterr().out == "start\n1\n"  #693 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_IO_output)  #680 (line in Coconut source)


def test_files(tmp_path: T.Any) -> None:  #696 (line in Coconut source)
    path = str(tmp_path / "test.txt")  #697 (line in Coconut source)
    unIO((_coconut_op_U3e_U3e_U3e)(writeFile(path, "a\n"), appendFile(path, "b\n")))  #698 (line in Coconut source)
    assert unIO(readFile(path)) == "a\nb\n"  #699 (line in Coconut source)
    assert unIO((fmap)(lines, readFile(path))) == ["a", "b"]  #700 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_files)  #696 (line in Coconut source)


def test_Exception_handling() -> None:  #703 (line in Coconut source)
    try:  #704 (line in Coconut source)
        unIO(ioError(IOError("derp")))  #705 (line in Coconut source)
    except IOError as err:  #706 (line in Coconut source)
        assert str(err) == "derp"  #707 (line in Coconut source)
    else:  #708 (line in Coconut source)
        assert False, "expected error"  #709 (line in Coconut source)
    assert (isinstance)(userError("derp"), IOError)  #710 (line in Coconut source)
    assert str(userError("derp")) == "derp"  #711 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_Exception_handling)  #703 (line in Coconut source)


def test_function_monad() -> None:  #714 (line in Coconut source)
    assert liftA2((_coconut_comma_op), id, id)(1) == (1, 1) == lift((_coconut_comma_op))(ident, ident)(1)  #715 (line in Coconut source)
    assert ((fmap)((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())), (_coconut_complex_partial(_coconut.operator.mul, {1: 2}, 2, ()))))(3) == 7  #716 (line in Coconut source)
    assert pure(5)(10) == 5  #717 (line in Coconut source)
    assert ((ap)(_coconut_partial(_coconut_partial, (_coconut.operator.mul)), (_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ()))))(3) == 12 == (((_coconut_op_U3e_U3e_U3e_U3d)((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())), _coconut_partial(_coconut_partial, (_coconut.operator.mul)))))(3)  #718 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_function_monad)  #714 (line in Coconut source)


def test_deriving() -> None:  #721 (line in Coconut source)
    @deriving(Ord, Enum, Bounded, Read)  #722 (line in Coconut source)
    @_coconut.class_named(_coconut_py_str('Color'))  #723 (line in Coconut source)
    class _coconut_union_Color(_coconut.union_base):  #723 (line in Coconut source)
        __slots__ = ()  #723 (line in Coconut source)
        if TYPE_CHECKING:  #723 (line in Coconut source)
            __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Red], _coconut.typing.Type[Green], _coconut.typing.Type[Blue]], ...]]'  #723 (line in Coconut source)
            __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Color]]'  #723 (line in Coconut source)
        else:  #723 (line in Coconut source)
            _coconut_union_variants = ('Red', 'Green', 'Blue')  #723 (line in Coconut source)
    class Red(_coconut_union_Color, _coconut.collections.namedtuple("Red", ()), _coconut.union_variant):  #724 (line in Coconut source)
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

    class Green(_coconut_union_Color, _coconut.collections.namedtuple("Green", ()), _coconut.union_variant):  #725 (line in Coconut source)
        __slots__ = ()  #725 (line in Coconut source)
        _coconut_is_data = True  #725 (line in Coconut source)
        __match_args__ = ()  #725 (line in Coconut source)
        def __add__(self, other): return _coconut.NotImplemented  #725 (line in Coconut source)
        def __mul__(self, other): return _coconut.NotImplemented  #725 (line in Coconut source)
        def __rmul__(self, other): return _coconut.NotImplemented  #725 (line in Coconut source)
        __ne__ = _coconut.object.__ne__  #725 (line in Coconut source)
        def __eq__(self, other):  #725 (line in Coconut source)
            return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #725 (line in Coconut source)
        def __hash__(self):  #725 (line in Coconut source)
            return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #725 (line in Coconut source)
        if not TYPE_CHECKING:  #725 (line in Coconut source)
            _make = _coconut.classmethod(_coconut.data_fields_make)  #725 (line in Coconut source)
            _replace = _coconut.data_fields_replace  #725 (line in Coconut source)
            _asdict = _coconut.data_fields_asdict  #725 (line in Coconut source)
            __repr__ = _coconut.data_fields_repr  #725 (line in Coconut source)
            __replace__ = _coconut.data_copy_replace  #725 (line in Coconut source)
            __reduce__ = _coconut_data_reduce  #725 (line in Coconut source)

    class Blue(_coconut_union_Color, _coconut.collections.namedtuple("Blue", ()), _coconut.union_variant):  #726 (line in Coconut source)
        __slots__ = ()  #726 (line in Coconut source)
        _coconut_is_data = True  #726 (line in Coconut source)
        __match_args__ = ()  #726 (line in Coconut source)
        def __add__(self, other): return _coconut.NotImplemented  #726 (line in Coconut source)
        def __mul__(self, other): return _coconut.NotImplemented  #726 (line in Coconut source)
        def __rmul__(self, other): return _coconut.NotImplemented  #726 (line in Coconut source)
        __ne__ = _coconut.object.__ne__  #726 (line in Coconut source)
        def __eq__(self, other):  #726 (line in Coconut source)
            return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #726 (line in Coconut source)
        def __hash__(self):  #726 (line in Coconut source)
            return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #726 (line in Coconut source)
        if not TYPE_CHECKING:  #726 (line in Coconut source)
            _make = _coconut.classmethod(_coconut.data_fields_make)  #726 (line in Coconut source)
            _replace = _coconut.data_fields_replace  #726 (line in Coconut source)
            _asdict = _coconut.data_fields_asdict  #726 (line in Coconut source)
            __repr__ = _coconut.data_fields_repr  #726 (line in Coconut source)
            __replace__ = _coconut.data_copy_replace  #726 (line in Coconut source)
            __reduce__ = _coconut_data_reduce  #726 (line in Coconut source)


    if TYPE_CHECKING:  #723 (line in Coconut source)
        Color = Red | Green | Blue  #723 (line in Coconut source)
    else:  #723 (line in Coconut source)
        _coconut_union_Color.__union_variants__ = (Red, Green, Blue)  #723 (line in Coconut source)
        _coconut_union_Color.__union__ = _coconut_union_Color  #723 (line in Coconut source)
        Color = _coconut_union_Color  #723 (line in Coconut source)

    assert Red() < Green() < Blue()  #728 (line in Coconut source)
    assert minBound(Color) == Red()  #729 (line in Coconut source)
    assert maxBound(Green()) == Blue()  #730 (line in Coconut source)
    assert (list)(enumFrom(Green())) == [Green(), Blue()]  #731 (line in Coconut source)
    assert succ(Red()) == Green()  #732 (line in Coconut source)
    assert toEnum(2, Color) == Blue()  #733 (line in Coconut source)
    assert fromEnum(Blue()) == 2  #734 (line in Coconut source)
    assert read("[Red,Blue]") == [Red(), Blue()]  #735 (line in Coconut source)
    assert show(Green()) == "Green"  #736 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_deriving)  #721 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #740 (line in Coconut source)
if TYPE_CHECKING:  #740 (line in Coconut source)
    class _coconut_data_fields_Pt(_coconut.typing.Tuple['_coconut_typevar_A_0', '_coconut_typevar_A_0'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #740 (line in Coconut source)
        __match_args__ = ('x', 'y')  #740 (line in Coconut source)
        def __new__(cls, x: '_coconut_typevar_A_0', y: '_coconut_typevar_A_0'):  #740 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #740 (line in Coconut source)
        @_coconut.property  #740 (line in Coconut source)
        def x(self) -> '_coconut_typevar_A_0':  #740 (line in Coconut source)
            raise _coconut.NotImplementedError()  #740 (line in Coconut source)
        @_coconut.property  #740 (line in Coconut source)
        def y(self) -> '_coconut_typevar_A_0':  #740 (line in Coconut source)
            raise _coconut.NotImplementedError()  #740 (line in Coconut source)
else:  #740 (line in Coconut source)
    class _coconut_data_fields_Pt(_coconut.typing.NamedTuple("Pt", [("x", '_coconut_typevar_A_0'), ("y", '_coconut_typevar_A_0')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #740 (line in Coconut source)
        __slots__ = ()  #740 (line in Coconut source)
@deriving(Ord, Read)  #739 (line in Coconut source)
class Pt(_coconut_data_fields_Pt[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #740 (line in Coconut source)
    __slots__ = ()  #740 (line in Coconut source)
    _coconut_is_data = True  #740 (line in Coconut source)
    __match_args__ = ('x', 'y')  #740 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #740 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #740 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #740 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #740 (line in Coconut source)
    def __eq__(self, other):  #740 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #740 (line in Coconut source)
    def __hash__(self):  #740 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #740 (line in Coconut source)
    if not TYPE_CHECKING:  #740 (line in Coconut source)
        x: _coconut_typevar_A_0  #740 (line in Coconut source)
        y: _coconut_typevar_A_0  #740 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #740 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #740 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #740 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #740 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #740 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (x, y,) = _coconut.data_field_getters(2)  #740 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #740 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('x', 'y'))  #740 (line in Coconut source)


def test_deriving_for_one_constructor() -> None:  #743 (line in Coconut source)
    assert read("Pt 1 (-2)") == Pt(1, -2)  #744 (line in Coconut source)
    assert Pt(1, 2) < Pt(1, 3) <= Pt(1, 3) and max(Pt(0, 9), Pt(1, 0)) == Pt(1, 0)  #745 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_deriving_for_one_constructor)  #743 (line in Coconut source)


def test_deriving_errors() -> None:  #748 (line in Coconut source)
    assert "import Ord, and give that" in str(raised(lambda: deriving("Ord")))  #749 (line in Coconut source)
    assert "cannot derive Pt (can derive Eq, " in str(raised(lambda: deriving(Pt)))  #750 (line in Coconut source)
    assert "nullary, unlike Pt" in str(raised(lambda: deriving(Enum)(Pt)))  #751 (line in Coconut source)
    assert "nullary, unlike Shape" in str(raised(lambda: toEnum(0, Shape)))  #752 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_deriving_errors)  #748 (line in Coconut source)


@deriving(Enum)  #755 (line in Coconut source)
@_coconut.class_named(_coconut_py_str('Shape'))  #756 (line in Coconut source)
class _coconut_union_Shape(_coconut.union_base):  #756 (line in Coconut source)
    __slots__ = ()  #756 (line in Coconut source)
    if TYPE_CHECKING:  #756 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Dot], _coconut.typing.Type[Circle]], ...]]'  #756 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Shape]]'  #756 (line in Coconut source)
    else:  #756 (line in Coconut source)
        _coconut_union_variants = ('Dot', 'Circle')  #756 (line in Coconut source)
class Dot(_coconut_union_Shape, _coconut.collections.namedtuple("Dot", ()), _coconut.union_variant):  #757 (line in Coconut source)
    __slots__ = ()  #757 (line in Coconut source)
    _coconut_is_data = True  #757 (line in Coconut source)
    __match_args__ = ()  #757 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #757 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #757 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #757 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #757 (line in Coconut source)
    def __eq__(self, other):  #757 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #757 (line in Coconut source)
    def __hash__(self):  #757 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #757 (line in Coconut source)
    if not TYPE_CHECKING:  #757 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #757 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #757 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #757 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #757 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #757 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #757 (line in Coconut source)

class Circle(_coconut_union_Shape, _coconut.typing.NamedTuple("Circle", [("radius", 'float')]), _coconut.union_variant):  #758 (line in Coconut source)
    __slots__ = ()  #758 (line in Coconut source)
    _coconut_is_data = True  #758 (line in Coconut source)
    __match_args__ = ('radius',)  #758 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #758 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #758 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #758 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #758 (line in Coconut source)
    def __eq__(self, other):  #758 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #758 (line in Coconut source)
    def __hash__(self):  #758 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #758 (line in Coconut source)
    if not TYPE_CHECKING:  #758 (line in Coconut source)
        radius: float  #758 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #758 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #758 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #758 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #758 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #758 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (radius,) = _coconut.data_field_getters(1)  #758 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #758 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('radius',))  #758 (line in Coconut source)


if TYPE_CHECKING:  #756 (line in Coconut source)
    Shape = Dot | Circle  #756 (line in Coconut source)
else:  #756 (line in Coconut source)
    _coconut_union_Shape.__union_variants__ = (Dot, Circle)  #756 (line in Coconut source)
    _coconut_union_Shape.__union__ = _coconut_union_Shape  #756 (line in Coconut source)
    Shape = _coconut_union_Shape  #756 (line in Coconut source)

class Described(T.Protocol):  #761 (line in Coconut source)
    """A program's own class, which says what a value is made of."""  #762 (line in Coconut source)
    def described(self) -> str:  #763 (line in Coconut source)
        return "?"  #763 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #763 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #763 (line in Coconut source)

@derivable(Described)  #766 (line in Coconut source)
def _(tp: T.Any) -> None:  #767 (line in Coconut source)
    tp.described = lambda self: (f"{type(self).__name__}, one of {len(constructors_of(tp))}, with {', '.join(self._fields) or 'no fields'}")  # NOQA (deriving a method)  #768 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_)  #766 (line in Coconut source)


@deriving(Described, Eq, Show)  #773 (line in Coconut source)
@_coconut.class_named(_coconut_py_str('Animal'))  #774 (line in Coconut source)
class _coconut_union_Animal(_coconut.union_base):  #774 (line in Coconut source)
    __slots__ = ()  #774 (line in Coconut source)
    if TYPE_CHECKING:  #774 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Cat], _coconut.typing.Type[Fish]], ...]]'  #774 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Animal]]'  #774 (line in Coconut source)
    else:  #774 (line in Coconut source)
        _coconut_union_variants = ('Cat', 'Fish')  #774 (line in Coconut source)
class Cat(_coconut_union_Animal, _coconut.typing.NamedTuple("Cat", [("name", 'str'), ("lives", 'int')]), _coconut.union_variant):  #775 (line in Coconut source)
    __slots__ = ()  #775 (line in Coconut source)
    _coconut_is_data = True  #775 (line in Coconut source)
    __match_args__ = ('name', 'lives')  #775 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #775 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #775 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #775 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #775 (line in Coconut source)
    def __eq__(self, other):  #775 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #775 (line in Coconut source)
    def __hash__(self):  #775 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #775 (line in Coconut source)
    if not TYPE_CHECKING:  #775 (line in Coconut source)
        name: str  #775 (line in Coconut source)
        lives: int  #775 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #775 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #775 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #775 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #775 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #775 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name, lives,) = _coconut.data_field_getters(2)  #775 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #775 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name', 'lives'))  #775 (line in Coconut source)
class Fish(_coconut_union_Animal, _coconut.collections.namedtuple("Fish", ()), _coconut.union_variant):  #776 (line in Coconut source)
    __slots__ = ()  #776 (line in Coconut source)
    _coconut_is_data = True  #776 (line in Coconut source)
    __match_args__ = ()  #776 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #776 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #776 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #776 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #776 (line in Coconut source)
    def __eq__(self, other):  #776 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #776 (line in Coconut source)
    def __hash__(self):  #776 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #776 (line in Coconut source)
    if not TYPE_CHECKING:  #776 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #776 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #776 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #776 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #776 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #776 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #776 (line in Coconut source)



if TYPE_CHECKING:  #774 (line in Coconut source)
    Animal = Cat | Fish  #774 (line in Coconut source)
else:  #774 (line in Coconut source)
    _coconut_union_Animal.__union_variants__ = (Cat, Fish)  #774 (line in Coconut source)
    _coconut_union_Animal.__union__ = _coconut_union_Animal  #774 (line in Coconut source)
    Animal = _coconut_union_Animal  #774 (line in Coconut source)

def test_derivable() -> None:  #779 (line in Coconut source)
    cat: T.Any = Cat("Tom", 9)  #780 (line in Coconut source)
    fish: T.Any = Fish()  #781 (line in Coconut source)
    assert (  #782 (line in Coconut source)
        cat.described() == "Cat, one of 2, with name, lives" and fish.described() == "Fish, one of 2, with no fields")  #783 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_derivable)  #779 (line in Coconut source)


def lipstick() -> T.Any:  #787 (line in Coconut source)
    @deriving(Read)  #788 (line in Coconut source)
    @_coconut.class_named(_coconut_py_str('Lipstick'))  #789 (line in Coconut source)
    class _coconut_union_Lipstick(_coconut.union_base):  #789 (line in Coconut source)
        __slots__ = ()  #789 (line in Coconut source)
        if TYPE_CHECKING:  #789 (line in Coconut source)
            __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Rouge], _coconut.typing.Type[Vivid]], ...]]'  #789 (line in Coconut source)
            __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Lipstick]]'  #789 (line in Coconut source)
        else:  #789 (line in Coconut source)
            _coconut_union_variants = ('Rouge', 'Vivid')  #789 (line in Coconut source)
    class Rouge(_coconut_union_Lipstick, _coconut.collections.namedtuple("Rouge", ()), _coconut.union_variant):  #790 (line in Coconut source)
        __slots__ = ()  #790 (line in Coconut source)
        _coconut_is_data = True  #790 (line in Coconut source)
        __match_args__ = ()  #790 (line in Coconut source)
        def __add__(self, other): return _coconut.NotImplemented  #790 (line in Coconut source)
        def __mul__(self, other): return _coconut.NotImplemented  #790 (line in Coconut source)
        def __rmul__(self, other): return _coconut.NotImplemented  #790 (line in Coconut source)
        __ne__ = _coconut.object.__ne__  #790 (line in Coconut source)
        def __eq__(self, other):  #790 (line in Coconut source)
            return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #790 (line in Coconut source)
        def __hash__(self):  #790 (line in Coconut source)
            return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #790 (line in Coconut source)
        if not TYPE_CHECKING:  #790 (line in Coconut source)
            _make = _coconut.classmethod(_coconut.data_fields_make)  #790 (line in Coconut source)
            _replace = _coconut.data_fields_replace  #790 (line in Coconut source)
            _asdict = _coconut.data_fields_asdict  #790 (line in Coconut source)
            __repr__ = _coconut.data_fields_repr  #790 (line in Coconut source)
            __replace__ = _coconut.data_copy_replace  #790 (line in Coconut source)
            __reduce__ = _coconut_data_reduce  #790 (line in Coconut source)

    class Vivid(_coconut_union_Lipstick, _coconut.collections.namedtuple("Vivid", ()), _coconut.union_variant):  #791 (line in Coconut source)
        __slots__ = ()  #791 (line in Coconut source)
        _coconut_is_data = True  #791 (line in Coconut source)
        __match_args__ = ()  #791 (line in Coconut source)
        def __add__(self, other): return _coconut.NotImplemented  #791 (line in Coconut source)
        def __mul__(self, other): return _coconut.NotImplemented  #791 (line in Coconut source)
        def __rmul__(self, other): return _coconut.NotImplemented  #791 (line in Coconut source)
        __ne__ = _coconut.object.__ne__  #791 (line in Coconut source)
        def __eq__(self, other):  #791 (line in Coconut source)
            return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #791 (line in Coconut source)
        def __hash__(self):  #791 (line in Coconut source)
            return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #791 (line in Coconut source)
        if not TYPE_CHECKING:  #791 (line in Coconut source)
            _make = _coconut.classmethod(_coconut.data_fields_make)  #791 (line in Coconut source)
            _replace = _coconut.data_fields_replace  #791 (line in Coconut source)
            _asdict = _coconut.data_fields_asdict  #791 (line in Coconut source)
            __repr__ = _coconut.data_fields_repr  #791 (line in Coconut source)
            __replace__ = _coconut.data_copy_replace  #791 (line in Coconut source)
            __reduce__ = _coconut_data_reduce  #791 (line in Coconut source)


    if TYPE_CHECKING:  #789 (line in Coconut source)
        Lipstick = Rouge | Vivid  #789 (line in Coconut source)
    else:  #789 (line in Coconut source)
        _coconut_union_Lipstick.__union_variants__ = (Rouge, Vivid)  #789 (line in Coconut source)
        _coconut_union_Lipstick.__union__ = _coconut_union_Lipstick  #789 (line in Coconut source)
        Lipstick = _coconut_union_Lipstick  #789 (line in Coconut source)

    return Lipstick  #793 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lipstick)  #787 (line in Coconut source)


def wine() -> T.Any:  #796 (line in Coconut source)
    @deriving(Read)  #797 (line in Coconut source)
    @_coconut.class_named(_coconut_py_str('Wine'))  #798 (line in Coconut source)
    class _coconut_union_Wine(_coconut.union_base):  #798 (line in Coconut source)
        __slots__ = ()  #798 (line in Coconut source)
        if TYPE_CHECKING:  #798 (line in Coconut source)
            __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Rouge], _coconut.typing.Type[Bottles], _coconut.typing.Type[Node]], ...]]'  #798 (line in Coconut source)
            __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Wine]]'  #798 (line in Coconut source)
        else:  #798 (line in Coconut source)
            _coconut_union_variants = ('Rouge', 'Bottles', 'Node')  #798 (line in Coconut source)
    class Rouge(_coconut_union_Wine, _coconut.collections.namedtuple("Rouge", ()), _coconut.union_variant):  #799 (line in Coconut source)
        __slots__ = ()  #799 (line in Coconut source)
        _coconut_is_data = True  #799 (line in Coconut source)
        __match_args__ = ()  #799 (line in Coconut source)
        def __add__(self, other): return _coconut.NotImplemented  #799 (line in Coconut source)
        def __mul__(self, other): return _coconut.NotImplemented  #799 (line in Coconut source)
        def __rmul__(self, other): return _coconut.NotImplemented  #799 (line in Coconut source)
        __ne__ = _coconut.object.__ne__  #799 (line in Coconut source)
        def __eq__(self, other):  #799 (line in Coconut source)
            return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #799 (line in Coconut source)
        def __hash__(self):  #799 (line in Coconut source)
            return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #799 (line in Coconut source)
        if not TYPE_CHECKING:  #799 (line in Coconut source)
            _make = _coconut.classmethod(_coconut.data_fields_make)  #799 (line in Coconut source)
            _replace = _coconut.data_fields_replace  #799 (line in Coconut source)
            _asdict = _coconut.data_fields_asdict  #799 (line in Coconut source)
            __repr__ = _coconut.data_fields_repr  #799 (line in Coconut source)
            __replace__ = _coconut.data_copy_replace  #799 (line in Coconut source)
            __reduce__ = _coconut_data_reduce  #799 (line in Coconut source)

    class Bottles(_coconut_union_Wine, _coconut.typing.NamedTuple("Bottles", [("n", 'int')]), _coconut.union_variant):  #800 (line in Coconut source)
        __slots__ = ()  #800 (line in Coconut source)
        _coconut_is_data = True  #800 (line in Coconut source)
        __match_args__ = ('n',)  #800 (line in Coconut source)
        def __add__(self, other): return _coconut.NotImplemented  #800 (line in Coconut source)
        def __mul__(self, other): return _coconut.NotImplemented  #800 (line in Coconut source)
        def __rmul__(self, other): return _coconut.NotImplemented  #800 (line in Coconut source)
        __ne__ = _coconut.object.__ne__  #800 (line in Coconut source)
        def __eq__(self, other):  #800 (line in Coconut source)
            return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #800 (line in Coconut source)
        def __hash__(self):  #800 (line in Coconut source)
            return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #800 (line in Coconut source)
        if not TYPE_CHECKING:  #800 (line in Coconut source)
            n: int  #800 (line in Coconut source)
            _make = _coconut.classmethod(_coconut.data_fields_make)  #800 (line in Coconut source)
            _replace = _coconut.data_fields_replace  #800 (line in Coconut source)
            _asdict = _coconut.data_fields_asdict  #800 (line in Coconut source)
            __repr__ = _coconut.data_fields_repr  #800 (line in Coconut source)
            __replace__ = _coconut.data_copy_replace  #800 (line in Coconut source)
            if _coconut.namedtuple_fields_use_overrides: (n,) = _coconut.data_field_getters(1)  #800 (line in Coconut source)
            __reduce__ = _coconut_data_reduce  #800 (line in Coconut source)
        if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), {"int": lambda: int}, data_fields=('n',))  #800 (line in Coconut source)
    class Node(_coconut_union_Wine, _coconut.typing.NamedTuple("Node", [("x", 'int')]), _coconut.union_variant):  #801 (line in Coconut source)
        __slots__ = ()  #801 (line in Coconut source)
        _coconut_is_data = True  #801 (line in Coconut source)
        __match_args__ = ('x',)  #801 (line in Coconut source)
        def __add__(self, other): return _coconut.NotImplemented  #801 (line in Coconut source)
        def __mul__(self, other): return _coconut.NotImplemented  #801 (line in Coconut source)
        def __rmul__(self, other): return _coconut.NotImplemented  #801 (line in Coconut source)
        __ne__ = _coconut.object.__ne__  #801 (line in Coconut source)
        def __eq__(self, other):  #801 (line in Coconut source)
            return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #801 (line in Coconut source)
        def __hash__(self):  #801 (line in Coconut source)
            return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #801 (line in Coconut source)
        if not TYPE_CHECKING:  #801 (line in Coconut source)
            x: int  #801 (line in Coconut source)
            _make = _coconut.classmethod(_coconut.data_fields_make)  #801 (line in Coconut source)
            _replace = _coconut.data_fields_replace  #801 (line in Coconut source)
            _asdict = _coconut.data_fields_asdict  #801 (line in Coconut source)
            __repr__ = _coconut.data_fields_repr  #801 (line in Coconut source)
            __replace__ = _coconut.data_copy_replace  #801 (line in Coconut source)
            if _coconut.namedtuple_fields_use_overrides: (x,) = _coconut.data_field_getters(1)  #801 (line in Coconut source)
            __reduce__ = _coconut_data_reduce  #801 (line in Coconut source)
        if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), {"int": lambda: int}, data_fields=('x',))  #801 (line in Coconut source)

    if TYPE_CHECKING:  #798 (line in Coconut source)
        Wine = Rouge | Bottles | Node  #798 (line in Coconut source)
    else:  #798 (line in Coconut source)
        _coconut_union_Wine.__union_variants__ = (Rouge, Bottles, Node)  #798 (line in Coconut source)
        _coconut_union_Wine.__union__ = _coconut_union_Wine  #798 (line in Coconut source)
        Wine = _coconut_union_Wine  #798 (line in Coconut source)

    return Wine  #803 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(wine)  #796 (line in Coconut source)


def test_reading_constructors_with_the_same_name() -> None:  #806 (line in Coconut source)
    types = [lipstick(), wine()]  #807 (line in Coconut source)
    assert (isinstance)(raised(lambda: read("Rouge")), ValueError)  #808 (line in Coconut source)
    assert [(issubclass)(type(read("Rouge", tp)), tp) for tp in types] == [True, True]  #809 (line in Coconut source)
    assert read("Bottles 2").n == 2  #810 (line in Coconut source)
# the prelude's own constructors don't get in the way of a program's
    assert (issubclass)(type(read("Vivid")), types[0]) and read("Dull") == Dull()  #812 (line in Coconut source)
    assert read("Node 5").x == 5 and read("Node {rootLabel = 1, subForest = []}") == Tree.Node(1, [])  #813 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_reading_constructors_with_the_same_name)  #806 (line in Coconut source)


def test_definesBind() -> None:  #816 (line in Coconut source)
    @definesBind  #817 (line in Coconut source)
    class FunctionMonad(_coconut.collections.namedtuple("FunctionMonad", ('func',))):  #818 (line in Coconut source)
        __slots__ = ()  #818 (line in Coconut source)
        _coconut_is_data = True  #818 (line in Coconut source)
        __match_args__ = ('func',)  #818 (line in Coconut source)
        def __add__(self, other): return _coconut.NotImplemented  #818 (line in Coconut source)
        def __mul__(self, other): return _coconut.NotImplemented  #818 (line in Coconut source)
        def __rmul__(self, other): return _coconut.NotImplemented  #818 (line in Coconut source)
        __ne__ = _coconut.object.__ne__  #818 (line in Coconut source)
        def __eq__(self, other):  #818 (line in Coconut source)
            return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #818 (line in Coconut source)
        def __hash__(self):  #818 (line in Coconut source)
            return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #818 (line in Coconut source)
        if not TYPE_CHECKING:  #818 (line in Coconut source)
            _make = _coconut.classmethod(_coconut.data_fields_make)  #818 (line in Coconut source)
            _replace = _coconut.data_fields_replace  #818 (line in Coconut source)
            _asdict = _coconut.data_fields_asdict  #818 (line in Coconut source)
            __repr__ = _coconut.data_fields_repr  #818 (line in Coconut source)
            __replace__ = _coconut.data_copy_replace  #818 (line in Coconut source)
            if _coconut.namedtuple_fields_use_overrides: (func,) = _coconut.data_field_getters(1)  #818 (line in Coconut source)
            __reduce__ = _coconut_data_reduce  #818 (line in Coconut source)

        @staticmethod  #819 (line in Coconut source)
        @_coconut_tco  #820 (line in Coconut source)
        def __pure__(x: T.Any) -> FunctionMonad:  #820 (line in Coconut source)
            return _coconut_tail_call_of(FunctionMonad)(lambda e: x)  #821 (line in Coconut source)


        @_coconut_tco  #823 (line in Coconut source)
        def __bind__(self, f: T.Any) -> FunctionMonad:  #823 (line in Coconut source)
            return _coconut_tail_call_of(FunctionMonad)(lambda r: (((f)((self.func)(r))).func)(r))  #824 (line in Coconut source)


        @_coconut_tco  #826 (line in Coconut source)
        def __call__(self, *args: T.Any) -> T.Any:  #826 (line in Coconut source)
            return _coconut_tail_call_of(self.func)(*args)  #827 (line in Coconut source)


        if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), {"T": lambda: T, "FunctionMonad": lambda: FunctionMonad}, data_fields=('func',))  #827 (line in Coconut source)

    assert 8 == ((fmap)(_coconut_partial((_coconut.operator.mul), 2), FunctionMonad(_coconut_partial((_coconut.operator.add), 1))))(3)  # type: ignore  #829 (line in Coconut source)
    assert 6 == ((join)(FunctionMonad(lambda x: FunctionMonad(lambda y: x + y))))(3)  #830 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_definesBind)  #816 (line in Coconut source)
