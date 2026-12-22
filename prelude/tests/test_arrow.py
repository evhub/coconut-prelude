#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x88b38071

# Compiled with Coconut version 3.4.0-post_dev10
# This file was compiled from ../../prelude-source/tests/test_arrow.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Tests for Control.Arrow and Control.Category on Kleisli and user-defined arrows."""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
import os as _coconut_os
_coconut_header_info = ('3.4.0-post_dev10', '39', True)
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
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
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

from prelude import Just  #5 (line in Coconut source)
from prelude import nothing  #5 (line in Coconut source)
from prelude import Left  #5 (line in Coconut source)
from prelude import Right  #5 (line in Coconut source)
from prelude import pure  #5 (line in Coconut source)
from prelude import IO  #5 (line in Coconut source)
from prelude import unIO  #5 (line in Coconut source)
from prelude import _coconut_op_U3e_U3e_U3e_U3d  #6 (line in Coconut source)
from prelude.Control.Arrow import Kleisli  #7 (line in Coconut source)
from prelude.Control.Arrow import ArrowMonad  #7 (line in Coconut source)
from prelude.Control.Arrow import andThen  #7 (line in Coconut source)
from prelude.Control.Arrow import dot  #7 (line in Coconut source)
from prelude.Control.Arrow import arr  #7 (line in Coconut source)
from prelude.Control.Arrow import first  #7 (line in Coconut source)
from prelude.Control.Arrow import second  #7 (line in Coconut source)
from prelude.Control.Arrow import split  #7 (line in Coconut source)
from prelude.Control.Arrow import fanout  #7 (line in Coconut source)
from prelude.Control.Arrow import returnA  #7 (line in Coconut source)
from prelude.Control.Arrow import left  #7 (line in Coconut source)
from prelude.Control.Arrow import right  #7 (line in Coconut source)
from prelude.Control.Arrow import choose  #7 (line in Coconut source)
from prelude.Control.Arrow import fanin  #7 (line in Coconut source)
from prelude.Control.Arrow import app  #7 (line in Coconut source)
from prelude.Control.Arrow import zeroArrow  #7 (line in Coconut source)
from prelude.Control.Arrow import plusArrow  #7 (line in Coconut source)
from prelude.Control.Arrow import loop  #7 (line in Coconut source)
from prelude.Control.Arrow import _coconut_op_U2a_U2a_U2a  #27 (line in Coconut source)
from prelude.Control.Arrow import _coconut_op_U26_U26_U26  #27 (line in Coconut source)
from prelude.Control.Arrow import _coconut_op_U2b_U2b_U2b  #27 (line in Coconut source)
from prelude.Control.Arrow import _coconut_op_U7c_U7c_U7c  #27 (line in Coconut source)
from prelude.Control.Category import id  #28 (line in Coconut source)
from prelude.Control.Exception import NonTermination  #29 (line in Coconut source)
from prelude.Test.QuickCheck import quickCheckResult  #30 (line in Coconut source)
from prelude.Test.QuickCheck import isSuccess  #30 (line in Coconut source)
from prelude.tests.helpers import raised  #31 (line in Coconut source)

half: Kleisli[int, int] = Kleisli(lambda n: Just(n // 2) if n % 2 == 0 else nothing)  #33 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #33 (line in Coconut source)
neighbors: Kleisli[int, int] = Kleisli(lambda n: [n - 1, n + 1])  #34 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #34 (line in Coconut source)


def test_Kleisli_composition() -> None:  #37 (line in Coconut source)
    assert ((andThen)(half, half)).runKleisli(12) == Just(3)  #38 (line in Coconut source)
    assert ((andThen)(half, half)).runKleisli(6) == nothing  #39 (line in Coconut source)
    assert ((dot)(neighbors, neighbors)).runKleisli(0) == [-2, 0, 0, 2]  #40 (line in Coconut source)
# functions are lifted, on either side
    assert ((andThen)(half, (_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())))).runKleisli(4) == Just(3)  #42 (line in Coconut source)
    assert ((andThen)((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())), half)).runKleisli(3) == Just(2)  #43 (line in Coconut source)
    assert ((andThen)((andThen)(id, half), id)).runKleisli(4) == half.runKleisli(4)  #44 (line in Coconut source)
    assert ((andThen)((andThen)(half, arr(str)), returnA)).runKleisli(4) == Just("2")  #45 (line in Coconut source)
# and functions alone still compose as functions
    assert ((andThen)((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())), str))(1) == "2"  #47 (line in Coconut source)
    assert ((dot)(str, (_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ()))))(1) == "2"  #48 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_Kleisli_composition)  #37 (line in Coconut source)


def test_Kleisli_pairs() -> None:  #51 (line in Coconut source)
    assert first(half).runKleisli((4, "a")) == Just((2, "a"))  #52 (line in Coconut source)
    assert second(half).runKleisli(("a", 4)) == Just(("a", 2))  #53 (line in Coconut source)
    assert second(half).runKleisli(("a", 3)) == nothing  #54 (line in Coconut source)
    assert ((_coconut_op_U2a_U2a_U2a)(half, neighbors.runKleisli)).runKleisli((4, 1)) == Just((2, [0, 2]))  #55 (line in Coconut source)
    assert ((_coconut_op_U26_U26_U26)(neighbors, (_coconut_complex_partial(_coconut.operator.mul, {1: 10}, 2, ())))).runKleisli(1) == [(0, 10), (2, 10)]  #56 (line in Coconut source)
    assert ((_coconut_op_U26_U26_U26)((_coconut_complex_partial(_coconut.operator.mul, {1: 10}, 2, ())), neighbors)).runKleisli(1) == [(10, 0), (10, 2)]  #57 (line in Coconut source)
# effects run from left to right
    assert ((_coconut_op_U26_U26_U26)(neighbors, neighbors)).runKleisli(1) == [(0, 0), (0, 2), (2, 0), (2, 2)]  #59 (line in Coconut source)
    log: T.List[int] = []  #60 (line in Coconut source)
    record: Kleisli[int, int] = Kleisli(lambda n: IO(lambda: log.append(n) or n))  # NOQA (recording the order of effects)  #61 (line in Coconut source)
    assert unIO(split(record, record).runKleisli((1, 2))) == (1, 2)  #62 (line in Coconut source)
    assert unIO(fanout(record, (dot)(record, (_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())))).runKleisli(3)) == (3, 4)  #63 (line in Coconut source)
    assert log == [1, 2, 3, 4]  #64 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_Kleisli_pairs)  #51 (line in Coconut source)


def test_Kleisli_choice() -> None:  #67 (line in Coconut source)
    assert left(half).runKleisli(Left(4)) == Just(Left(2))  #68 (line in Coconut source)
    assert left(half).runKleisli(Left(3)) == nothing  #69 (line in Coconut source)
    assert left(half).runKleisli(Right(3)) == pure(Right(3))  #70 (line in Coconut source)
    assert right(half).runKleisli(Right(4)) == Just(Right(2))  #71 (line in Coconut source)
    assert ((_coconut_op_U2b_U2b_U2b)(half, (_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())))).runKleisli(Left(4)) == Just(Left(2))  #72 (line in Coconut source)
    assert ((_coconut_op_U7c_U7c_U7c)(half, len)).runKleisli(Left(4)) == Just(2)  #73 (line in Coconut source)
    assert ((_coconut_op_U7c_U7c_U7c)(half, len)).runKleisli(Right("abc")) == pure(3)  #74 (line in Coconut source)
    assert choose(half, half).runKleisli(Right(3)) == nothing  #75 (line in Coconut source)
    assert fanin(half, half).runKleisli(Right(4)) == Just(2)  #76 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_Kleisli_choice)  #67 (line in Coconut source)


def test_Kleisli_apply_and_plus() -> None:  #79 (line in Coconut source)
    assert ((andThen)(Kleisli(lambda n: Just((half, n))), app)).runKleisli(4) == Just(2)  #80 (line in Coconut source)
    @_coconut_tco  #81 (line in Coconut source)
    def _coconut_lambda_0(n: int):  #81 (line in Coconut source)
        return _coconut_tail_call_of(Just)(n * 3 + 1)  #81 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_0, None, {"int": lambda: int})  #81 (line in Coconut source)



    assert plusArrow(half, Kleisli(_coconut_lambda_0)).runKleisli(3) == Just(10)  #81 (line in Coconut source)
    assert plusArrow(half, (_coconut_complex_partial(_coconut.operator.mul, {1: 3}, 2, ()))).runKleisli(3) == Just(9)  #82 (line in Coconut source)
    assert plusArrow(zeroArrow, neighbors).runKleisli(1) == [0, 2]  #83 (line in Coconut source)
    assert plusArrow(neighbors, neighbors).runKleisli(1) == [0, 2, 0, 2]  #84 (line in Coconut source)
    assert ((andThen)(neighbors, zeroArrow)).runKleisli(1) == []  #85 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_Kleisli_apply_and_plus)  #79 (line in Coconut source)


def test_ArrowMonad() -> None:  #88 (line in Coconut source)
    m = ArrowMonad(Kleisli(lambda _: [1, 2]))  #89 (line in Coconut source)
    assert ((_coconut_op_U3e_U3e_U3e_U3d)(m, (lambda x: ArrowMonad(Kleisli(lambda _: [x, x * 10]))))).runArrowMonad.runKleisli(()) == [1, 10, 2, 20]  #90 (line in Coconut source)
    assert ((_coconut_op_U3e_U3e_U3e_U3d)(m, (lambda x: pure(x + 1)))).runArrowMonad.runKleisli(()) == [2, 3]  #91 (line in Coconut source)
# over functions, it's the monad of functions from ()
    assert ((_coconut_op_U3e_U3e_U3e_U3d)(ArrowMonad(const(3)), (lambda x: ArrowMonad(const(x + 1))))).runArrowMonad(()) == 4  #93 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_ArrowMonad)  #88 (line in Coconut source)


def test_loop() -> None:  #96 (line in Coconut source)
    @_coconut_mark_as_match  #97 (line in Coconut source)
    def factorial(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  # pyright: ignore[reportRedeclaration]  #97 (line in Coconut source)
        _coconut_match_check_0 = False  #97 (line in Coconut source)
        _coconut_match_temp_0 = False  #97 (line in Coconut source)
        _coconut_match_set_name_n = _coconut_sentinel  #97 (line in Coconut source)
        _coconut_match_set_name_rec = _coconut_sentinel  #97 (line in Coconut source)
        if TYPE_CHECKING:  #97 (line in Coconut source)
            n = _coconut_sentinel  #97 (line in Coconut source)
            rec = _coconut_sentinel  #97 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #97 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #97 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #97 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #97 (line in Coconut source)
        if _coconut_match_args_len == 1:  #97 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_match_args[0]  #97 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_match_temp_1, (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_temp_1, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_1) == 2):  #97 (line in Coconut source)
                _coconut_match_temp_0 = _coconut.isinstance(_coconut_match_temp_1, _coconut.str_like_types)  #97 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_match_temp_1[0]  #97 (line in Coconut source)
                _coconut_match_set_name_rec = _coconut_match_temp_1[1]  #97 (line in Coconut source)
                if not _coconut_match_kwargs:  #97 (line in Coconut source)
                    _coconut_match_check_0 = True  #97 (line in Coconut source)
        if _coconut_match_check_0:  #97 (line in Coconut source)
            if _coconut_match_set_name_n is not _coconut_sentinel:  #97 (line in Coconut source)
                n = _coconut_match_set_name_n  #97 (line in Coconut source)
            if _coconut_match_set_name_rec is not _coconut_sentinel:  #97 (line in Coconut source)
                rec = _coconut_match_set_name_rec  #97 (line in Coconut source)
        if _coconut_match_check_0 and (_coconut_match_temp_0):  #97 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def factorial((n, rec)) = (() => fac(n), fac) where:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #97 (line in Coconut source)
        if _coconut_match_check_0 is False:  #97 (line in Coconut source)
            raise _coconut_FunctionMatchError('def factorial((n, rec)) = (() => fac(n), fac) where:', _coconut_match_args)  #97 (line in Coconut source)

        _coconut_where_fac_0 = (lambda k: k * rec()(k - 1) if k > 0 else 1)  #98 (line in Coconut source)

        return (lambda: _coconut_where_fac_0(n), _coconut_where_fac_0)  #97 (line in Coconut source)


    if TYPE_CHECKING:  #97 (line in Coconut source)
        @_coconut_match_signature(factorial)  # type: ignore  #97 (line in Coconut source)
        def factorial(_coconut_match_arg_0: _coconut.typing.Any, /): ...  #97 (line in Coconut source)


    assert loop(factorial)(5)() == 120  #100 (line in Coconut source)
    assert loop(Kleisli(_coconut_base_compose(factorial, (Just, 0, False)))).runKleisli(4).x() == 24  #101 (line in Coconut source)
# what's fed back can only be used lazily
    def _coconut_lambda_builder_0():  #103 (line in Coconut source)
        if TYPE_CHECKING:  #103 (line in Coconut source)
            _coconut_lambda_1 = (lambda _coconut_lambda_arg_0: ([((x, get())) for [x, get] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #103 (line in Coconut source)
        else:  #103 (line in Coconut source)
            @_coconut_mark_as_match  #103 (line in Coconut source)
            def _coconut_lambda_1(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #103 (line in Coconut source)
                _coconut_match_check_1 = False  #103 (line in Coconut source)
                _coconut_match_temp_2 = False  #103 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #103 (line in Coconut source)
                _coconut_match_set_name_get = _coconut_sentinel  #103 (line in Coconut source)
                if TYPE_CHECKING:  #103 (line in Coconut source)
                    x = _coconut_sentinel  #103 (line in Coconut source)
                    get = _coconut_sentinel  #103 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error()  #103 (line in Coconut source)
                if _coconut_match_first_arg is not _coconut_sentinel:  #103 (line in Coconut source)
                    _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #103 (line in Coconut source)
                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #103 (line in Coconut source)
                if _coconut_match_args_len == 1:  #103 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_args[0]  #103 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_3, (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_temp_3, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_3) == 2):  #103 (line in Coconut source)
                        _coconut_match_temp_2 = _coconut.isinstance(_coconut_match_temp_3, _coconut.str_like_types)  #103 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_3[0]  #103 (line in Coconut source)
                        _coconut_match_set_name_get = _coconut_match_temp_3[1]  #103 (line in Coconut source)
                        if not _coconut_match_kwargs:  #103 (line in Coconut source)
                            _coconut_match_check_1 = True  #103 (line in Coconut source)
                if _coconut_match_check_1:  #103 (line in Coconut source)
                    if _coconut_match_set_name_x is not _coconut_sentinel:  #103 (line in Coconut source)
                        x = _coconut_match_set_name_x  #103 (line in Coconut source)
                    if _coconut_match_set_name_get is not _coconut_sentinel:  #103 (line in Coconut source)
                        get = _coconut_match_set_name_get  #103 (line in Coconut source)
                if _coconut_match_check_1 and (_coconut_match_temp_2):  #103 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'assert raised(=> loop(def ((x, get)) => (x, get()))(1)) `isinstance` NonTermination\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #103 (line in Coconut source)
                if _coconut_match_check_1 is False:  #103 (line in Coconut source)
                    raise _coconut_FunctionMatchError('assert raised(=> loop(def ((x, get)) => (x, get()))(1)) `isinstance` NonTermination', _coconut_match_args)  #103 (line in Coconut source)
                return (x, get())  #103 (line in Coconut source)

        return _coconut_lambda_1  #103 (line in Coconut source)
    assert (isinstance)(raised(_coconut_implicit_lambda(lambda _=None: loop(((lambda _coconut_lambda_arg_0: ([((x, get())) for [x, get] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_builder_0()))(1))), NonTermination)  #103 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_loop)  #96 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #106 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #106 (line in Coconut source)
if TYPE_CHECKING:  #106 (line in Coconut source)
    class _coconut_data_fields_Circuit(_coconut.typing.Tuple['_coconut.typing.Callable[[_coconut_typevar_A_0], (_coconut.typing.Tuple[T.Any, _coconut_typevar_B_0])]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0, _coconut_typevar_B_0]):  #106 (line in Coconut source)
        __match_args__ = ('step',)  #106 (line in Coconut source)
        def __new__(cls, step: '_coconut.typing.Callable[[_coconut_typevar_A_0], (_coconut.typing.Tuple[T.Any, _coconut_typevar_B_0])]'):  #106 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #106 (line in Coconut source)
        @_coconut.property  #106 (line in Coconut source)
        def step(self) -> '_coconut.typing.Callable[[_coconut_typevar_A_0], (_coconut.typing.Tuple[T.Any, _coconut_typevar_B_0])]':  #106 (line in Coconut source)
            raise _coconut.NotImplementedError()  #106 (line in Coconut source)
else:  #106 (line in Coconut source)
    class _coconut_data_fields_Circuit(_coconut.typing.NamedTuple("Circuit", [("step", '_coconut.typing.Callable[[_coconut_typevar_A_0], (_coconut.typing.Tuple[T.Any, _coconut_typevar_B_0])]')]), _coconut.typing.Generic[_coconut_typevar_A_0, _coconut_typevar_B_0]):  #106 (line in Coconut source)
        __slots__ = ()  #106 (line in Coconut source)
class Circuit(_coconut_data_fields_Circuit[_coconut_typevar_A_0, _coconut_typevar_B_0], _coconut.typing.Generic[_coconut_typevar_A_0, _coconut_typevar_B_0]):  #106 (line in Coconut source)
    """A stateful stream function: feeding it an input gives an output and the next circuit."""  #107 (line in Coconut source)
    __slots__ = ()  #106 (line in Coconut source)
    _coconut_is_data = True  #106 (line in Coconut source)
    __match_args__ = ('step',)  #106 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #106 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #106 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #106 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #106 (line in Coconut source)
    def __eq__(self, other):  #106 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #106 (line in Coconut source)
    def __hash__(self):  #106 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #106 (line in Coconut source)
    if not TYPE_CHECKING:  #106 (line in Coconut source)
        step: _coconut.typing.Callable[[_coconut_typevar_A_0], (_coconut.typing.Tuple[T.Any, _coconut_typevar_B_0])]  #106 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #106 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #106 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #106 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #106 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #106 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (step,) = _coconut.data_field_getters(1)  #106 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #106 (line in Coconut source)

    @staticmethod  #108 (line in Coconut source)
    @_coconut_tco  #109 (line in Coconut source)
    def __arr__(func: _coconut.typing.Callable[[T.Any], T.Any]) -> Circuit:  #109 (line in Coconut source)
        return _coconut_tail_call_of(Circuit)(lambda x: (Circuit.__arr__(func), func(x)))  #109 (line in Coconut source)


    @_coconut_tco  #111 (line in Coconut source)
    def __andThen__(self, other: Circuit) -> Circuit:  #111 (line in Coconut source)
        def step(x: T.Any) -> (_coconut.typing.Tuple[Circuit, T.Any]):  #112 (line in Coconut source)
            next_self, y = self.step(x)  #113 (line in Coconut source)
            next_other, z = other.step(y)  #114 (line in Coconut source)
            return ((andThen)(next_self, next_other), z)  #115 (line in Coconut source)

        if not TYPE_CHECKING: _coconut_lazy_annotate_def(step, None, {"T": lambda: T, "_coconut": lambda: _coconut, "Circuit": lambda: Circuit})  #112 (line in Coconut source)


        return _coconut_tail_call_of(Circuit)(step)  #117 (line in Coconut source)


    @_coconut_tco  #119 (line in Coconut source)
    def __first__(self) -> Circuit:  #119 (line in Coconut source)
        def step(pair: (_coconut.typing.Tuple[T.Any, T.Any])) -> (_coconut.typing.Tuple[Circuit, T.Any]):  #120 (line in Coconut source)
            next_self, y = self.step(pair[0])  #121 (line in Coconut source)
            return (first(next_self), (y, pair[1]))  #122 (line in Coconut source)

        if not TYPE_CHECKING: _coconut_lazy_annotate_def(step, None, {"_coconut": lambda: _coconut, "T": lambda: T, "Circuit": lambda: Circuit})  #120 (line in Coconut source)


        return _coconut_tail_call_of(Circuit)(step)  #124 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('step',))  #124 (line in Coconut source)

@_coconut_tco  #127 (line in Coconut source)
def accum(acc: T.Any, func: _coconut.typing.Callable[[T.Any, T.Any], T.Any]) -> Circuit:  #127 (line in Coconut source)
    return _coconut_tail_call_of(Circuit)(lambda x: (accum(func(acc, x), func), func(acc, x)))  #128 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(accum)  #127 (line in Coconut source)


def run_circuit(circuit: Circuit, xs: _coconut.typing.Iterable[T.Any]) -> T.List[T.Any]:  #131 (line in Coconut source)
    if TYPE_CHECKING:  #132 (line in Coconut source)
        _coconut_lambda_2 = (lambda _coconut_lambda_arg_0, x: ([(c.step(x)) for [c, _coconut_wildcard] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #132 (line in Coconut source)
    else:  #132 (line in Coconut source)
        @_coconut_tco  #132 (line in Coconut source)
        @_coconut_mark_as_match  #132 (line in Coconut source)
        def _coconut_lambda_2(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #132 (line in Coconut source)
            _coconut_match_check_2 = False  #132 (line in Coconut source)
            _coconut_match_temp_4 = False  #132 (line in Coconut source)
            _coconut_match_set_name_c = _coconut_sentinel  #132 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #132 (line in Coconut source)
            if TYPE_CHECKING:  #132 (line in Coconut source)
                c = _coconut_sentinel  #132 (line in Coconut source)
                x = _coconut_sentinel  #132 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error()  #132 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #132 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #132 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #132 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #132 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[0]  #132 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #132 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_5, (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_temp_5, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_5) == 2):  #132 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut.isinstance(_coconut_match_temp_5, _coconut.str_like_types)  #132 (line in Coconut source)
                    _coconut_match_set_name_c = _coconut_match_temp_5[0]  #132 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_6  #132 (line in Coconut source)
                    if not _coconut_match_kwargs:  #132 (line in Coconut source)
                        _coconut_match_check_2 = True  #132 (line in Coconut source)
            if _coconut_match_check_2:  #132 (line in Coconut source)
                if _coconut_match_set_name_c is not _coconut_sentinel:  #132 (line in Coconut source)
                    c = _coconut_match_set_name_c  #132 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  #132 (line in Coconut source)
                    x = _coconut_match_set_name_x  #132 (line in Coconut source)
            if _coconut_match_check_2 and (_coconut_match_temp_4):  #132 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'|> scan$((def ((c, _), x) => c.step(x)), ?, (circuit, None))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #132 (line in Coconut source)
            if _coconut_match_check_2 is False:  #132 (line in Coconut source)
                raise _coconut_FunctionMatchError('|> scan$((def ((c, _), x) => c.step(x)), ?, (circuit, None))', _coconut_match_args)  #132 (line in Coconut source)
            return _coconut_tail_call_of(c.step)(x)  #132 (line in Coconut source)

    return ((list)((map)(_coconut.operator.itemgetter((1)), _coconut_iter_getitem(((_coconut_complex_partial(scan, {0: (((lambda _coconut_lambda_arg_0, x: ([(c.step(x)) for [c, _coconut_wildcard] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_2)), 2: (circuit, None)}, 3, ()))(xs)), (_coconut.slice(1, None))))))  #132 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(run_circuit)  #131 (line in Coconut source)


def test_user_defined_arrow() -> None:  #141 (line in Coconut source)
    total = accum(0, (_coconut.operator.add))  #142 (line in Coconut source)
    size = accum(0, lambda n, _: n + 1)  #143 (line in Coconut source)
    @_coconut_mark_as_match  #144 (line in Coconut source)
    def _coconut_lambda_3(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #144 (line in Coconut source)
        _coconut_match_check_3 = False  #144 (line in Coconut source)
        _coconut_match_temp_7 = False  #144 (line in Coconut source)
        _coconut_match_set_name_t = _coconut_sentinel  #144 (line in Coconut source)
        _coconut_match_set_name_n = _coconut_sentinel  #144 (line in Coconut source)
        if TYPE_CHECKING:  #144 (line in Coconut source)
            t = _coconut_sentinel  #144 (line in Coconut source)
            n = _coconut_sentinel  #144 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #144 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #144 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #144 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #144 (line in Coconut source)
        if _coconut_match_args_len == 1:  #144 (line in Coconut source)
            _coconut_match_temp_8 = _coconut_match_args[0]  #144 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_match_temp_8, (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_temp_8, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_8) == 2):  #144 (line in Coconut source)
                _coconut_match_temp_7 = _coconut.isinstance(_coconut_match_temp_8, _coconut.str_like_types)  #144 (line in Coconut source)
                _coconut_match_set_name_t = _coconut_match_temp_8[0]  #144 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_match_temp_8[1]  #144 (line in Coconut source)
                if not _coconut_match_kwargs:  #144 (line in Coconut source)
                    _coconut_match_check_3 = True  #144 (line in Coconut source)
        if _coconut_match_check_3:  #144 (line in Coconut source)
            if _coconut_match_set_name_t is not _coconut_sentinel:  #144 (line in Coconut source)
                t = _coconut_match_set_name_t  #144 (line in Coconut source)
            if _coconut_match_set_name_n is not _coconut_sentinel:  #144 (line in Coconut source)
                n = _coconut_match_set_name_n  #144 (line in Coconut source)
        if _coconut_match_check_3 and (_coconut_match_temp_7):  #144 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'mean = (total &&& size) `andThen` (def ((t, n)) => t / n)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #144 (line in Coconut source)
        if _coconut_match_check_3 is False:  #144 (line in Coconut source)
            raise _coconut_FunctionMatchError('mean = (total &&& size) `andThen` (def ((t, n)) => t / n)', _coconut_match_args)  #144 (line in Coconut source)
        return t / n  #144 (line in Coconut source)

    mean = (andThen)(((_coconut_op_U26_U26_U26)(total, size)), (_coconut_lambda_3))  #144 (line in Coconut source)
    assert run_circuit(mean, [0, 10, 7, 8]) == [0.0, 5.0, 17 / 3, 6.25]  #145 (line in Coconut source)
    assert run_circuit(second(total), [("a", 1), ("b", 2)]) == [("a", 1), ("b", 3)]  #146 (line in Coconut source)
    assert (isinstance)(raised(_coconut_implicit_lambda(lambda _=None: left(total))), TypeError)  #147 (line in Coconut source)
    assert (isinstance)(raised(_coconut_implicit_lambda(lambda _=None: loop(total))), TypeError)  #148 (line in Coconut source)
    assert (isinstance)(raised(_coconut_implicit_lambda(lambda _=None: plusArrow(total, total))), TypeError)  #149 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_user_defined_arrow)  #141 (line in Coconut source)


def test_arrow_laws() -> None:  #152 (line in Coconut source)
    f, g = (_coconut_complex_partial(_coconut.operator.add, {1: 3}, 2, ())), (_coconut_complex_partial(_coconut.operator.mul, {1: 2}, 2, ()))  #153 (line in Coconut source)
    step: Kleisli[int, int] = Kleisli(lambda n: Just(n + 1) if n > 0 else nothing)  #154 (line in Coconut source)

    def same(k1: T.Any, k2: T.Any) -> T.Any:  #156 (line in Coconut source)
        def _coconut_lambda_4(n: int):  #156 (line in Coconut source)
            return k1.runKleisli(n) == k2.runKleisli(n)  #156 (line in Coconut source)
        if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_4, None, {"int": lambda: int})  #156 (line in Coconut source)



        return _coconut_lambda_4  #156 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(same, None, {"T": lambda: T})  #156 (line in Coconut source)


    def same_pair(k1: T.Any, k2: T.Any) -> T.Any:  #158 (line in Coconut source)
        def _coconut_lambda_5(p: (_coconut.typing.Tuple[int, int])):  #158 (line in Coconut source)
            return k1.runKleisli(p) == k2.runKleisli(p)  #158 (line in Coconut source)
        if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_5, None, {"_coconut": lambda: _coconut, "int": lambda: int})  #158 (line in Coconut source)



        return _coconut_lambda_5  #158 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(same_pair, None, {"T": lambda: T})  #158 (line in Coconut source)


    laws = [same((andThen)(((andThen)(half, step)), half), (andThen)(half, ((andThen)(step, half)))), same((andThen)(half, arr(_coconut_base_compose(f, (g, 0, False)))), (andThen)((andThen)(half, arr(f)), arr(g))), same_pair(first((andThen)(half, step)), (andThen)(first(half), first(step))), same_pair((andThen)(first(half), second(f)), (andThen)(second(f), first(half))), same_pair((andThen)(first(half), (_coconut.operator.itemgetter((0)))), (andThen)((_coconut.operator.itemgetter((0))), half))]  #160 (line in Coconut source)
    assert all((isSuccess(unIO(quickCheckResult(law))) for law in laws))  #167 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_arrow_laws)  #152 (line in Coconut source)
