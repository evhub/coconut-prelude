#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xb9ba8be9

# Compiled with Coconut version 3.4.0-post_dev39
# This file was compiled from ../../prelude-source/tests/test_quickcheck2.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Tests for the rest of QuickCheck: random functions, coverage, tables, options, and Test.QuickCheck.Monadic."""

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



if TYPE_CHECKING:  #3 (line in Coconut source)
    import typing as T  #3 (line in Coconut source)
else:  #3 (line in Coconut source)
    try:  #3 (line in Coconut source)
        T = _coconut.typing  #3 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #3 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #3 (line in Coconut source)

import prelude.Test.QuickCheck as Q  #5 (line in Coconut source)
import prelude.Test.QuickCheck.Monadic as QM  #6 (line in Coconut source)
from prelude import Just  #7 (line in Coconut source)
from prelude import nothing  #7 (line in Coconut source)
from prelude import IO  #7 (line in Coconut source)
from prelude import bind  #7 (line in Coconut source)
from prelude import pure  #7 (line in Coconut source)
from prelude import show  #7 (line in Coconut source)
from prelude.base.do_notation import do  #8 (line in Coconut source)
from prelude.base.io import unIO  #9 (line in Coconut source)
from prelude.Control.Monad.State import get  #10 (line in Coconut source)
from prelude.Control.Monad.State import modify  #10 (line in Coconut source)
from prelude.Control.Monad.State import evalState  #10 (line in Coconut source)
from prelude.Data.Int import Int8  #11 (line in Coconut source)
from prelude.Data.IORef import newIORef  #12 (line in Coconut source)
from prelude.Data.IORef import readIORef  #12 (line in Coconut source)
from prelude.Data.IORef import modifyIORef  #12 (line in Coconut source)
from prelude.Test.QuickCheck import _coconut_op_U3d_U2f_U3d  #13 (line in Coconut source)
from prelude.Test.QuickCheck import _coconut_op_U2e_U26_U2e  #13 (line in Coconut source)
from prelude.Test.QuickCheck import _coconut_op_U2e_U26_U26_U2e  #13 (line in Coconut source)
from prelude.Test.QuickCheck import _coconut_op_U2e_U7c_U7c_U2e  #13 (line in Coconut source)


quiet: Q.Args = Q.stdArgs._replace(chatty=False, seed=0)  #21 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #21 (line in Coconut source)


@_coconut_tco  #24 (line in Coconut source)
def check(prop: T.Any, args: Q.Args=quiet) -> T.Any:  #24 (line in Coconut source)
    return _coconut_tail_call_of(unIO)(  #24 (line in Coconut source)
        Q.quickCheckWithResult(args, prop))  #25 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(check)  #24 (line in Coconut source)


@_coconut_tco  #29 (line in Coconut source)
def run_gen(g: Q.Gen[T.Any], seed: int=1) -> T.Any:  #29 (line in Coconut source)
    import random  #30 (line in Coconut source)
    return _coconut_tail_call_of(g.run)(30, random.Random(seed))  #31 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(run_gen)  #29 (line in Coconut source)


def test_random_functions() -> None:  #34 (line in Coconut source)
    def prop_map(f: _coconut.typing.Callable[[int], int], g: _coconut.typing.Callable[[int], int], xs: list[int]) -> bool:  #35 (line in Coconut source)
        return [g(f(x)) for x in xs] == [g(y) for y in [f(x) for x in xs]]  #36 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(prop_map, None, lambda: {"_coconut": lambda: _coconut, "int": lambda: int, "list": lambda: list, "bool": lambda: bool})  #35 (line in Coconut source)


    assert Q.isSuccess(check(prop_map))  #38 (line in Coconut source)

    def prop_commute(f: Q.Fun[int, int], x: int) -> bool:  #40 (line in Coconut source)
        return f(x + 1) == f(x) + 1  #40 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(prop_commute, None, lambda: {"Q": lambda: Q, "int": lambda: int, "bool": lambda: bool})  #40 (line in Coconut source)


    failure = check(prop_commute)  #41 (line in Coconut source)
    assert not Q.isSuccess(failure)  #42 (line in Coconut source)
    assert failure.failingTestCase == ["{_->0}", "0"]  #43 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_random_functions)  #34 (line in Coconut source)


def test_random_functions_shrink() -> None:  #46 (line in Coconut source)
    def prop_constant(f: Q.Fun[str, int]) -> bool:  #47 (line in Coconut source)
        return (f("banana") == f("monkey") or f("banana") == f("elephant"))  #48 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(prop_constant, None, lambda: {"Q": lambda: Q, "str": lambda: str, "int": lambda: int, "bool": lambda: bool})  #47 (line in Coconut source)


    failure = check(prop_constant)  #50 (line in Coconut source)
    assert failure.failingTestCase[0].endswith("_->0}")  #51 (line in Coconut source)
    assert failure.failingTestCase[0].count("->") <= 3  #52 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_random_functions_shrink)  #46 (line in Coconut source)


def test_function_values() -> None:  #55 (line in Coconut source)
    _coconut_type_expr_0 = lambda: not TYPE_CHECKING and _coconut.typing.Callable[[int], str]  #56 (line in Coconut source)
    f = run_gen(Q.arbitrary(_coconut.Annotated['_coconut.typing.Callable[[int], str]', _coconut_type_expr_0]))  #56 (line in Coconut source)
    assert f(1) == f(1)  #57 (line in Coconut source)
    assert show(f) == "{1->" + show(f(1)) + ', _->""}'  #58 (line in Coconut source)
    assert (isinstance)(Q.applyFun2(run_gen(Q.arbitrary(Q.Fun[int, int])), 1, 2), int)  #59 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_function_values)  #55 (line in Coconut source)


def test_generators() -> None:  #62 (line in Coconut source)
    assert run_gen(Q.chooseEnum(("a", "c"))) in "abc"  #63 (line in Coconut source)
    assert run_gen(Q.growingElements([1, 2, 3])) == 1  #64 (line in Coconut source)
    assert (  #65 (line in Coconut source)
        (((int)(  #67 (line in Coconut source)
        run_gen(Q.suchThatMap(Q.arbitrary(int), lambda x: Just(str(x)) if x > 3 else nothing)))) >  #66 (line in Coconut source)
        (3)))  #68 (line in Coconut source)
    assert run_gen(Q.applyArbitrary2(lambda x, y: (x, y), bool, str))[0] in (True, False)  #70 (line in Coconut source)
    infinite = run_gen(Q.infiniteList(int))  #71 (line in Coconut source)
    assert list(_coconut_iter_getitem(infinite, _coconut.slice(None, 5))) == list(_coconut_iter_getitem(infinite, _coconut.slice(None, 5)))  #72 (line in Coconut source)
    ordered = run_gen(Q.orderedList(int))  #73 (line in Coconut source)
    assert ordered == sorted(ordered)  #74 (line in Coconut source)
    assert run_gen(Q.arbitraryBoundedEnum(bool)) in (True, False)  #75 (line in Coconut source)
    assert (isinstance)(run_gen(Q.arbitraryBoundedIntegral(Int8)), Int8)  #76 (line in Coconut source)
    assert run_gen(Q.arbitraryASCIIChar) < chr(128)  #77 (line in Coconut source)
    assert run_gen(Q.arbitraryPrintableChar).isprintable()  #78 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_generators)  #62 (line in Coconut source)


def test_modifiers() -> None:  #81 (line in Coconut source)
    @_coconut_tco  #82 (line in Coconut source)
    def prop_modifiers(a: Q.Negative[int], b: Q.NonPositive[int], c: Q.OrderedList[int], d: Q.ASCIIString) -> bool:  #82 (line in Coconut source)
        if TYPE_CHECKING:  #82 (line in Coconut source)
            return (a.getNegative < 0 and b.getNonPositive <= 0  #83 (line in Coconut source)
                and c.getOrdered == sorted(c.getOrdered) and d.getASCIIString.isascii())  #84 (line in Coconut source)
        else:  #83 (line in Coconut source)
            _coconut_tail_operand_0 = a.getNegative < 0  #83 (line in Coconut source)
            if not _coconut_tail_operand_0:  #83 (line in Coconut source)
                return _coconut_tail_operand_0  #83 (line in Coconut source)
            _coconut_tail_operand_0 = b.getNonPositive <= 0  #83 (line in Coconut source)
            if not _coconut_tail_operand_0:  #84 (line in Coconut source)
                return _coconut_tail_operand_0  #84 (line in Coconut source)
            _coconut_tail_operand_0 = c.getOrdered == sorted(c.getOrdered)  #84 (line in Coconut source)
            if not _coconut_tail_operand_0:  #84 (line in Coconut source)
                return _coconut_tail_operand_0  #84 (line in Coconut source)
            return _coconut_tail_call_of(d.getASCIIString.isascii)()  #84 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(prop_modifiers, None, lambda: {"Q": lambda: Q, "int": lambda: int, "bool": lambda: bool})  #82 (line in Coconut source)


    assert Q.isSuccess(check(prop_modifiers))  #86 (line in Coconut source)
    def prop_blind(x: Q.Blind[int], y: Q.Fixed[int], z: Q.Large[int]) -> bool:  #87 (line in Coconut source)
        return False  #87 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(prop_blind, None, lambda: {"Q": lambda: Q, "int": lambda: int, "bool": lambda: bool})  #87 (line in Coconut source)


    assert check(prop_blind).failingTestCase[0] == "(*)"  #88 (line in Coconut source)
    assert check(prop_blind).failingTestCase[2] == "Large 0"  #89 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_modifiers)  #81 (line in Coconut source)


def test_shrinking() -> None:  #92 (line in Coconut source)
    assert Q.shrinkNothing(3) == []  #93 (line in Coconut source)
    assert (list)(Q.shrinkMap(str, int, int, "4")) == ["0", "2", "3"]  #94 (line in Coconut source)
    assert Q.shrinkBoundedEnum(True) == [False,]  #95 (line in Coconut source)
    assert Q.shrinkBoundedEnum(False) == []  #96 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_shrinking)  #92 (line in Coconut source)


def test_options() -> None:  #99 (line in Coconut source)
    assert check(Q.withMaxSuccess(7, True)).numTests == 7  #100 (line in Coconut source)
    assert (  #101 (line in Coconut source)
        check(Q.forAll(Q.arbitrary(int), lambda _: Q.withMaxSuccess(5, True))).numTests == 5)  #102 (line in Coconut source)
    assert check(Q.again(Q.once(True))).numTests == 100  #104 (line in Coconut source)
    assert check(Q.withDiscardRatio(1, Q.implies(False, True))).numDiscarded == 100  #105 (line in Coconut source)
    assert (  #106 (line in Coconut source)
        check(  #107 (line in Coconut source)
            Q.withMaxShrinks(0, Q.forAllShrink(Q.arbitrary(int), _coconut_partial(Q.shrink, int), (_coconut_complex_partial(_coconut.operator.lt, {1: 5}, 2, ()))))  #108 (line in Coconut source)
        ).numShrinks  #109 (line in Coconut source)
        == 0)  #110 (line in Coconut source)
    small = Q.withMaxSize(3, Q.forAll(Q.arbitrary(int), lambda x: abs(x) <= 3))  #112 (line in Coconut source)
    assert Q.isSuccess(check(small))  #113 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_options)  #99 (line in Coconut source)


def test_expect_failure() -> None:  #116 (line in Coconut source)
    def prop_small(x: int) -> bool:  #117 (line in Coconut source)
        return x < 5  #117 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(prop_small, None, lambda: {"int": lambda: int, "bool": lambda: bool})  #117 (line in Coconut source)


    assert Q.isSuccess(check(Q.expectFailure(prop_small)))  #118 (line in Coconut source)
    assert "failed as expected" in check(Q.expectFailure(prop_small)).output  #119 (line in Coconut source)
    assert (isinstance)(check(Q.expectFailure(True)), Q.NoExpectedFailure)  #120 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_expect_failure)  #116 (line in Coconut source)


def test_replay() -> None:  #123 (line in Coconut source)
    def prop_small(xs: list[int]) -> bool:  #124 (line in Coconut source)
        return sum(xs) < 100  #124 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(prop_small, None, lambda: {"list": lambda: list, "int": lambda: int, "bool": lambda: bool})  #124 (line in Coconut source)


    failure = check(Q.noShrinking(prop_small))  #125 (line in Coconut source)
    again = check(  #126 (line in Coconut source)
        Q.noShrinking(prop_small),  #127 (line in Coconut source)
        quiet._replace(replay=(failure.usedSeed, failure.usedSize), maxSuccess=1))  #128 (line in Coconut source)
    assert again.failingTestCase == failure.failingTestCase, _coconut_assert_msg('again.failingTestCase == failure.failingTestCase', 'again.failingTestCase', again.failingTestCase, 'failure.failingTestCase', failure.failingTestCase)  #130 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_replay)  #123 (line in Coconut source)


def test_discard_and_exceptions() -> None:  #133 (line in Coconut source)
    @_coconut_tco  #134 (line in Coconut source)
    def prop_discard(x: int) -> bool:  #134 (line in Coconut source)
        if x < 0:  #134 (line in Coconut source)
            return _coconut_tail_call_of(Q.discard)()  #134 (line in Coconut source)
        return x >= 0  #134 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(prop_discard, None, lambda: {"int": lambda: int, "bool": lambda: bool})  #134 (line in Coconut source)


    assert Q.isSuccess(check(prop_discard))  #135 (line in Coconut source)
    assert check(prop_discard).numDiscarded > 0  #136 (line in Coconut source)
    assert Q.isSuccess(check(Q.total([1, 2])))  #137 (line in Coconut source)
    assert (isinstance)(check(Q.total(lambda: 1 // 0)).theException, ZeroDivisionError)  #138 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_discard_and_exceptions)  #133 (line in Coconut source)


def test_timeouts() -> None:  #141 (line in Coconut source)
    from time import sleep  #142 (line in Coconut source)
    slow = lambda: ident(True, side_effect=lambda _: [sleep(0.001) for _ in range(1000)])  #143 (line in Coconut source)
    late = check(Q.within(10000, slow))  #144 (line in Coconut source)
    assert late.reason == "Timeout of 10000 microseconds exceeded.", _coconut_assert_msg('late.reason == "Timeout of 10000 microseconds exceeded."', 'late.reason', late.reason)  #145 (line in Coconut source)
    assert Q.isSuccess(check(Q.withMaxSuccess(3, Q.within(10**6, True))))  #146 (line in Coconut source)
    assert (  #147 (line in Coconut source)
        (isinstance)(  #149 (line in Coconut source)
        check(Q.withMaxSuccess(1, Q.withDiscardRatio(1, Q.discardAfter(1000, slow)))),  #148 (line in Coconut source)
        Q.GaveUp))  #149 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_timeouts)  #141 (line in Coconut source)


def test_io() -> None:  #153 (line in Coconut source)
    ref = unIO(newIORef([]))  #154 (line in Coconut source)
    note = (lambda x: modifyIORef(ref, (_coconut_complex_partial(_coconut.operator.add, {1: [x,]}, 2, ()))))  #155 (line in Coconut source)
    failure = check(  #156 (line in Coconut source)
        Q.ioProperty((bind)(note(1), (lambda _: pure(Q.whenFail(note("failed"), False))))))  #157 (line in Coconut source)
    assert not Q.isSuccess(failure)  #159 (line in Coconut source)
    assert unIO(readIORef(ref))[-1] == "failed"  #160 (line in Coconut source)
    assert unIO(readIORef(ref)).count("failed") == 1  #161 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_io)  #153 (line in Coconut source)


def test_tables() -> None:  #164 (line in Coconut source)
    @_coconut_tco  #165 (line in Coconut source)
    def prop_table(xs: list[int]) -> Q.Property:  #165 (line in Coconut source)
        return _coconut_tail_call_of(Q.tabulate)(  #165 (line in Coconut source)
            "Signs", ["neg" if x < 0 else "pos" for x in xs], True)  #166 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(prop_table, None, lambda: {"list": lambda: list, "int": lambda: int, "Q": lambda: Q})  #165 (line in Coconut source)


    result = check(prop_table)  #168 (line in Coconut source)
    assert set(result.tables["Signs"]) == {"neg", "pos"}  #169 (line in Coconut source)
    assert f"Signs ({sum(result.tables['Signs'].values())} in total):" in result.output, _coconut_assert_msg('f"Signs ({sum(result.tables[\'Signs\'].values())} in total):" in result.output', 'result.output', result.output)  #170 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_tables)  #164 (line in Coconut source)


def test_coverage() -> None:  #173 (line in Coconut source)
    @_coconut_tco  #174 (line in Coconut source)
    def prop_cover(x: int) -> Q.Property:  #174 (line in Coconut source)
        return _coconut_tail_call_of(Q.cover)(90, x > 0, "positive", True)  #174 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(prop_cover, None, lambda: {"int": lambda: int, "Q": lambda: Q})  #174 (line in Coconut source)


    assert "% positive, but expected 90%" in check(prop_cover).output  #175 (line in Coconut source)
    insufficient = check(Q.checkCoverage(prop_cover))  #176 (line in Coconut source)
    assert insufficient.reason == "Insufficient coverage", _coconut_assert_msg('insufficient.reason == "Insufficient coverage"', 'insufficient.reason', insufficient.reason)  #177 (line in Coconut source)
    @_coconut_tco  #178 (line in Coconut source)
    def prop_enough(x: int) -> Q.Property:  #178 (line in Coconut source)
        return _coconut_tail_call_of(Q.cover)(30, x > 0, "positive", True)  #178 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(prop_enough, None, lambda: {"int": lambda: int, "Q": lambda: Q})  #178 (line in Coconut source)


    enough = check(Q.checkCoverage(prop_enough))  #179 (line in Coconut source)
    assert Q.isSuccess(enough)  #180 (line in Coconut source)
    assert enough.numTests > 100, _coconut_assert_msg('enough.numTests > 100', 'enough.numTests', enough.numTests)  #181 (line in Coconut source)
    @_coconut_tco  #182 (line in Coconut source)
    def prop_coin(b: bool) -> Q.Property:  #182 (line in Coconut source)
        return _coconut_tail_call_of(Q.tabulate)(  #182 (line in Coconut source)
            "Coin", [str(b),], Q.coverTable("Coin", [("True", 40),], True))  #183 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(prop_coin, None, lambda: {"bool": lambda: bool, "Q": lambda: Q})  #182 (line in Coconut source)


    assert Q.isSuccess(check(Q.checkCoverage(prop_coin)))  #185 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_coverage)  #173 (line in Coconut source)


def test_property_operators() -> None:  #188 (line in Coconut source)
    assert Q.isSuccess(check((_coconut_op_U2e_U26_U26_U2e)(((_coconut_op_U3d_U2f_U3d)(1, 2)), True)))  #189 (line in Coconut source)
    assert Q.isSuccess(check((_coconut_op_U2e_U7c_U7c_U2e)(False, True)))  #190 (line in Coconut source)
    assert not Q.isSuccess(check((_coconut_op_U2e_U26_U2e)(False, True)))  #191 (line in Coconut source)
    assert "1 == 1" in check((_coconut_op_U3d_U2f_U3d)(1, 1)).output  #192 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_property_operators)  #188 (line in Coconut source)


def test_verbose_and_examples(capsys: T.Any) -> None:  #195 (line in Coconut source)
    @_coconut_tco  #196 (line in Coconut source)
    def prop_size(xs: list[int]) -> Q.Property:  #196 (line in Coconut source)
        return _coconut_tail_call_of(Q.label)(  #196 (line in Coconut source)
            "long" if len(xs) > 2 else "short", True)  #197 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(prop_size, None, lambda: {"list": lambda: list, "int": lambda: int, "Q": lambda: Q})  #196 (line in Coconut source)


    unIO(Q.verboseCheckWithResult(quiet, Q.once(prop_size)))  #199 (line in Coconut source)
    assert capsys.readouterr().out == "Passed:\n[]\n\n"  #200 (line in Coconut source)
    unIO(Q.labelledExamplesWith(quiet, prop_size))  #201 (line in Coconut source)
    out = capsys.readouterr().out  #202 (line in Coconut source)
    assert "*** Found example of short\n[]\n" in out, _coconut_assert_msg('"*** Found example of short\\n[]\\n" in out', 'out', out)  #203 (line in Coconut source)
    assert "*** Found example of long\n[0,0,0]\n" in out, _coconut_assert_msg('"*** Found example of long\\n[0,0,0]\\n" in out', 'out', out)  #204 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_verbose_and_examples)  #195 (line in Coconut source)


def test_quick_check_all(capsys: T.Any) -> None:  #207 (line in Coconut source)
    assert unIO(Q.quickCheckAll({"prop_good": True, "other": False}))  #208 (line in Coconut source)
    assert not unIO(Q.quickCheckAll({"prop_good": True, "prop_bad": False}, quiet))  #209 (line in Coconut source)
    assert "=== prop_bad ===" in capsys.readouterr().out  #210 (line in Coconut source)


# Test.QuickCheck.Monadic:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_quick_check_all)  #207 (line in Coconut source)


@do  #216 (line in Coconut source)
async def check_ref() -> QM.PropertyM[T.Any]:  #217 (line in Coconut source)
    x = await QM.pick(Q.arbitrary(int))  #218 (line in Coconut source)
    await QM.pre(x != 0)  #219 (line in Coconut source)
    ref = await QM.run(newIORef(x))  #220 (line in Coconut source)
    await QM.run(modifyIORef(ref, (_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ()))))  #221 (line in Coconut source)
    y = await QM.run(readIORef(ref))  #222 (line in Coconut source)
    return QM.assert_(y == x + 1)  #223 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(check_ref)  #216 (line in Coconut source)


@do  #226 (line in Coconut source)
async def check_wrong() -> QM.PropertyM[T.Any]:  #227 (line in Coconut source)
    x = await QM.pick(Q.arbitrary(int))  #228 (line in Coconut source)
    y = await QM.run(IO(lambda: abs(x)))  #229 (line in Coconut source)
    await QM.monitor(_coconut_partial(Q.counterexample, f"y = {y}"))  #230 (line in Coconut source)
    return QM.assert_(y == x)  #231 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(check_wrong)  #226 (line in Coconut source)


@do  #234 (line in Coconut source)
async def check_state() -> QM.PropertyM[T.Any]:  #235 (line in Coconut source)
    n = await QM.pick(Q.arbitrarySizedNatural)  #236 (line in Coconut source)
    await QM.run(modify((_coconut_complex_partial(_coconut.operator.add, {1: n}, 2, ()))))  #237 (line in Coconut source)
    total = await QM.run(get)  #238 (line in Coconut source)
    return QM.assertWith(total == n + 1, "added")  #239 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(check_state)  #234 (line in Coconut source)


def test_monadic() -> None:  #242 (line in Coconut source)
    assert Q.isSuccess(check(QM.monadicIO(check_ref())))  #243 (line in Coconut source)
    assert check(QM.monadicIO(check_ref())).numDiscarded > 0  #244 (line in Coconut source)
    failure = check(QM.monadicIO(check_wrong()))  #245 (line in Coconut source)
    assert int(failure.failingTestCase[0].strip("()")) < 0  #246 (line in Coconut source)
    assert "\ny = " in failure.output, _coconut_assert_msg('"\\ny = " in failure.output', 'failure.output', failure.output)  #247 (line in Coconut source)
    assert Q.isSuccess(check(QM.monadic(_coconut_complex_partial(evalState, {1: 1}, 2, ()), check_state())))  #248 (line in Coconut source)
    assert "Failed: added" in check(QM.monadic(_coconut_complex_partial(evalState, {1: 2}, 2, ()), check_state())).output  #249 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_monadic)  #242 (line in Coconut source)


def test_monadic_exceptions() -> None:  #252 (line in Coconut source)
    raising = QM.assertException(_coconut_base_compose(((lambda _coconut_obj: _coconut_obj.__class__) if TYPE_CHECKING else _coconut.operator.attrgetter("__class__")), (_coconut_partial((_coconut.operator.eq), ZeroDivisionError), 0, False)), lambda: 1 // 0)  #253 (line in Coconut source)
    assert Q.isSuccess(check(QM.monadicIO(raising)))  #254 (line in Coconut source)
    assert not Q.isSuccess(check(QM.monadicIO(QM.assertException(const(True), lambda: 1))))  #255 (line in Coconut source)
    assert not Q.isSuccess(check(QM.monadicIO(QM.stop(False))))  #256 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_monadic_exceptions)  #252 (line in Coconut source)


class Tree(_coconut.typing.NamedTuple("Tree", [("branches", '_coconut.typing.Sequence[Branch]')])):  #259 (line in Coconut source)
    __slots__ = ()  #259 (line in Coconut source)
    _coconut_is_data = True  #259 (line in Coconut source)
    __match_args__ = ('branches',)  #259 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #259 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #259 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #259 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #259 (line in Coconut source)
    def __eq__(self, other):  #259 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #259 (line in Coconut source)
    def __hash__(self):  #259 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #259 (line in Coconut source)
    if not TYPE_CHECKING:  #259 (line in Coconut source)
        branches: _coconut.typing.Sequence[Branch]  #259 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #259 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #259 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #259 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #259 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #259 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (branches,) = _coconut.data_field_getters(1)  #259 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #259 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('branches',))  #259 (line in Coconut source)


class _coconut_union_Branch(_coconut.union_base):  #262 (line in Coconut source)
    __slots__ = ()  #262 (line in Coconut source)
    if TYPE_CHECKING:  #262 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Leaf], _coconut.typing.Type[Under], _coconut.typing.Type[Both]], ...]]'  #262 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Branch]]'  #262 (line in Coconut source)
    else:  #262 (line in Coconut source)
        _coconut_union_variants = ('Leaf', 'Under', 'Both')  #262 (line in Coconut source)
_coconut.class_named(_coconut_py_str('Branch'))(_coconut_union_Branch)  #262 (line in Coconut source)
class Leaf(_coconut_union_Branch, _coconut.collections.namedtuple("Leaf", ()), _coconut.union_variant):  #263 (line in Coconut source)
    __slots__ = ()  #263 (line in Coconut source)
    _coconut_is_data = True  #263 (line in Coconut source)
    __match_args__ = ()  #263 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #263 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #263 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #263 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #263 (line in Coconut source)
    def __eq__(self, other):  #263 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #263 (line in Coconut source)
    def __hash__(self):  #263 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #263 (line in Coconut source)
    if not TYPE_CHECKING:  #263 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #263 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #263 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #263 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #263 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #263 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #263 (line in Coconut source)

class Under(_coconut_union_Branch, _coconut.typing.NamedTuple("Under", [("tree", 'Tree')]), _coconut.union_variant):  #264 (line in Coconut source)
    __slots__ = ()  #264 (line in Coconut source)
    _coconut_is_data = True  #264 (line in Coconut source)
    __match_args__ = ('tree',)  #264 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #264 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #264 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #264 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #264 (line in Coconut source)
    def __eq__(self, other):  #264 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #264 (line in Coconut source)
    def __hash__(self):  #264 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #264 (line in Coconut source)
    if not TYPE_CHECKING:  #264 (line in Coconut source)
        tree: Tree  #264 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #264 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #264 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #264 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #264 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #264 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (tree,) = _coconut.data_field_getters(1)  #264 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #264 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('tree',))  #264 (line in Coconut source)
class Both(_coconut_union_Branch, _coconut.typing.NamedTuple("Both", [("left", 'Tree'), ("right", 'Tree')]), _coconut.union_variant):  #265 (line in Coconut source)
    __slots__ = ()  #265 (line in Coconut source)
    _coconut_is_data = True  #265 (line in Coconut source)
    __match_args__ = ('left', 'right')  #265 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #265 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #265 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #265 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #265 (line in Coconut source)
    def __eq__(self, other):  #265 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #265 (line in Coconut source)
    def __hash__(self):  #265 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #265 (line in Coconut source)
    if not TYPE_CHECKING:  #265 (line in Coconut source)
        left: Tree  #265 (line in Coconut source)
        right: Tree  #265 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #265 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #265 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #265 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #265 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #265 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (left, right,) = _coconut.data_field_getters(2)  #265 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #265 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('left', 'right'))  #265 (line in Coconut source)


if TYPE_CHECKING:  #262 (line in Coconut source)
    Branch = Leaf | Under | Both  #262 (line in Coconut source)
else:  #262 (line in Coconut source)
    _coconut_union_Branch.__union_variants__ = (Leaf, Under, Both)  #262 (line in Coconut source)
    _coconut_union_Branch.__union__ = _coconut_union_Branch  #262 (line in Coconut source)
    Branch = _coconut_union_Branch  #262 (line in Coconut source)

def _count(tree: Tree) -> int:  #268 (line in Coconut source)
    return 1 + sum(  #268 (line in Coconut source)
        (_count(field) for branch in tree.branches for field in branch))  #269 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_count)  #268 (line in Coconut source)


def test_mutually_recursive_types() -> None:  #273 (line in Coconut source)
    sizes = [_count(run_gen(Q.arbitrary(Tree), seed)) for seed in range(200)]  #274 (line in Coconut source)
    assert 10 < max(sizes) < 500  #275 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_mutually_recursive_types)  #273 (line in Coconut source)


def test_placeholders_are_generators() -> None:  #278 (line in Coconut source)
    gens = [  #279 (line in Coconut source)
        Q.resize(3, pure(1)),  #280 (line in Coconut source)
        Q.scale((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())), pure(1)),  #281 (line in Coconut source)
        (fmap)(_coconut.operator.itemgetter((0)),  #282 (line in Coconut source)
        Q.  #283 (line in Coconut source)
        vectorOf(1, pure(1))),  #282 (line in Coconut source)
        Q.suchThat(pure(1), bool)]  #283 (line in Coconut source)
    assert [run_gen(gen) for gen in gens] == [1, 1, 1, 1]  #285 (line in Coconut source)
    assert Q.isSuccess(check(Q.forAll(pure(1), _coconut_partial((_coconut.operator.eq), 1))))  #286 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_placeholders_are_generators)  #278 (line in Coconut source)
