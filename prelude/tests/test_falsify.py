#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x56246ffb

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../prelude-source/tests/test_falsify.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Tests of Test.Falsify, mostly from falsify's own. What they test is how things
shrink, which is done with falsify's properties too.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev142', '39', True)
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



import os  #6 (line in Coconut source)
if TYPE_CHECKING:  #7 (line in Coconut source)
    import typing as T  #7 (line in Coconut source)
else:  #7 (line in Coconut source)
    try:  #7 (line in Coconut source)
        T = _coconut.typing  #7 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #7 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #7 (line in Coconut source)

import pytest  #9 (line in Coconut source)

from prelude.base.classes import liftA2  #11 (line in Coconut source)
from prelude.base.classes import pure  #11 (line in Coconut source)
from prelude.base.do_notation import do  #12 (line in Coconut source)
from prelude.base.foldable import toList  #13 (line in Coconut source)
from prelude.base.foldable import traverse  #13 (line in Coconut source)
from prelude.base.io import unIO  #14 (line in Coconut source)
from prelude.base.num import even  #15 (line in Coconut source)
from prelude.base.num import odd  #15 (line in Coconut source)
from prelude.base.show import show  #16 (line in Coconut source)
from prelude.base.types import Either  #17 (line in Coconut source)
from prelude.base.types import Just  #17 (line in Coconut source)
from prelude.base.types import Left  #17 (line in Coconut source)
from prelude.base.types import Maybe  #17 (line in Coconut source)
from prelude.base.types import Nothing  #17 (line in Coconut source)
from prelude.base.types import Right  #17 (line in Coconut source)
from prelude.base.types import maybe  #17 (line in Coconut source)
from prelude.base.types import nothing  #17 (line in Coconut source)
from prelude.Control.Monad import replicateM  #18 (line in Coconut source)
from prelude.Control.Selective import ifS  #19 (line in Coconut source)
from prelude.Data.Falsify.Tree import Branch  #20 (line in Coconut source)
from prelude.Data.Falsify.Tree import Leaf  #20 (line in Coconut source)
from prelude.Data.Falsify.Tree import Tree  #20 (line in Coconut source)
from prelude.Data.Falsify.Tree import isHeightBalanced  #20 (line in Coconut source)
from prelude.Data.Falsify.Tree import isWeightBalanced  #20 (line in Coconut source)
from prelude.Data.Falsify.ProperFraction import ProperFraction  #27 (line in Coconut source)
from prelude.Data.Int import Int  #28 (line in Coconut source)
from prelude.Data.Int import Int8  #28 (line in Coconut source)
from prelude.Data.Int import Int16  #28 (line in Coconut source)
from prelude.Data.Int import Int32  #28 (line in Coconut source)
from prelude.Data.Int import Int64  #28 (line in Coconut source)
from prelude.Data.Word import Word  #29 (line in Coconut source)
from prelude.Data.Word import Word8  #29 (line in Coconut source)
from prelude.Data.Word import Word16  #29 (line in Coconut source)
from prelude.Data.Word import Word32  #29 (line in Coconut source)
from prelude.Data.Word import Word64  #29 (line in Coconut source)
from prelude.Test.Falsify import Fun  #30 (line in Coconut source)
from prelude.Test.Falsify import Property  #30 (line in Coconut source)
from prelude.Test.Falsify import Std  #30 (line in Coconut source)
from prelude.Test.Falsify import applyFun  #30 (line in Coconut source)
from prelude.Test.Falsify import applyFun2  #30 (line in Coconut source)
from prelude.Test.Falsify import assert_  #30 (line in Coconut source)
from prelude.Test.Falsify import collect  #30 (line in Coconut source)
from prelude.Test.Falsify import discard  #30 (line in Coconut source)
from prelude.Test.Falsify import gen  #30 (line in Coconut source)
from prelude.Test.Falsify import genDefault  #30 (line in Coconut source)
from prelude.Test.Falsify import genWith  #30 (line in Coconut source)
from prelude.Test.Falsify import info  #30 (line in Coconut source)
from prelude.Test.Falsify import sized  #30 (line in Coconut source)
from prelude.Test.Falsify.Context import Final  #45 (line in Coconut source)
from prelude.Test.Falsify.Context import Initial  #45 (line in Coconut source)
from prelude.Test.Falsify.Context import Shrinking  #45 (line in Coconut source)
from prelude.Test.Falsify.Driver import Options  #46 (line in Coconut source)
from prelude.Test.Falsify.Driver import ReplaySeed  #46 (line in Coconut source)
from prelude.Test.Falsify.Driver import falsify  #46 (line in Coconut source)
from prelude.Test.Falsify.Driver import parseReplaySeed  #46 (line in Coconut source)
from prelude.Test.Falsify.Driver import renderTestOutcome  #46 (line in Coconut source)
from prelude.Test.Falsify.Marked import Drop  #49 (line in Coconut source)
from prelude.Test.Falsify.Marked import selectAllKept  #49 (line in Coconut source)
from prelude.Test.Falsify.SampleTree import NotShrunk  #50 (line in Coconut source)
from prelude.Test.Falsify.SampleTree import Shrunk  #50 (line in Coconut source)
from prelude.Test.Falsify.SampleTree import fromSeed  #50 (line in Coconut source)
from prelude.Test.Falsify.ShrinkTree import ShrinkTree  #51 (line in Coconut source)
from prelude.Test.QuickCheck import shrinkList  #52 (line in Coconut source)
from prelude.System.Environment import withArgs  #53 (line in Coconut source)
from prelude.tests.helpers import raised  #54 (line in Coconut source)
import prelude.Data.Falsify.ConcreteFun as ConcreteFun  #55 (line in Coconut source)
import prelude.Data.Falsify.Permutation as Permutation  #56 (line in Coconut source)
import prelude.Data.Falsify.Tree as Trees  #57 (line in Coconut source)
import prelude.Data.Falsify.WordN as WordN  #58 (line in Coconut source)
import prelude.Test.Falsify as Falsify  #59 (line in Coconut source)
import prelude.Test.Falsify.Generator as Gen  #60 (line in Coconut source)
import prelude.Test.Falsify.Interactive as Interactive  #61 (line in Coconut source)
import prelude.Test.Falsify.Predicate as P  #62 (line in Coconut source)
import prelude.Test.Falsify.Range as Range  #63 (line in Coconut source)
import prelude.Test.Falsify.ShrinkTree as ShrinkTrees  #64 (line in Coconut source)
import prelude.Test.Tasty as Tasty  #65 (line in Coconut source)
import prelude.Test.Tasty.Falsify as TF  #66 (line in Coconut source)


# The tests are the same each time, unless this says which ones to run.
_seed = ReplaySeed(int(os.environ.get("FALSIFY_SEED", 2027)), 0x9e3779b97f4a7c15)  #70 (line in Coconut source)


@_coconut_tco  #73 (line in Coconut source)
def outcome(prop: Property[T.Any], **options: T.Any) -> T.Any:  #73 (line in Coconut source)
    return _coconut_tail_call_of(unIO)(falsify(Options(**T.cast(T.Any, {"replay": Just(_seed)} | options)), prop))  #74 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(outcome)  #73 (line in Coconut source)


def check(prop: Property[T.Any], tests: int=25, **options: T.Any) -> None:  #77 (line in Coconut source)
    """Whether a property holds."""  #78 (line in Coconut source)
    result = renderTestOutcome(False, False, outcome(prop, tests=tests, **options))  #79 (line in Coconut source)
    assert result.testPassed, result.testOutput  #80 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(check)  #77 (line in Coconut source)


def check_fails(prop: Property[T.Any]) -> None:  #83 (line in Coconut source)
    """Whether a property fails, for enough tests."""  #84 (line in Coconut source)
    result = renderTestOutcome(False, True, outcome(prop, tests=10000))  #85 (line in Coconut source)
    assert result.testPassed, result.testOutput  #86 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(check_fails)  #83 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #90 (line in Coconut source)

@do  #89 (line in Coconut source)
@_coconut_lazy_annotated  #90 (line in Coconut source)
async def failing_if(pred: _coconut.typing.Callable[[_coconut_typevar_A_0], bool], g: Gen.Gen[_coconut_typevar_A_0]) -> Property[None]:  #90 (line in Coconut source)
    """Fails with each value that pred is true for."""  #91 (line in Coconut source)
    x = await gen(g)  #92 (line in Coconut source)
    return Falsify.testFailed(x) if pred(x) else pure(None)  #93 (line in Coconut source)



@_coconut_tco  #96 (line in Coconut source)
def minimum(p: P.Predicate, pred: _coconut.typing.Callable[[T.Any], bool], g: Gen.Gen[T.Any]) -> Property[None]:  #96 (line in Coconut source)
    return _coconut_tail_call_of(Falsify.testMinimum)(p, failing_if(pred, g))  #97 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(minimum)  #96 (line in Coconut source)


always = const(True)  #100 (line in Coconut source)


def pairwise_all(op: _coconut.typing.Callable[[T.Any, T.Any], bool], xs: _coconut.typing.Iterable[T.Any]) -> bool:  #103 (line in Coconut source)
    return all((op(x, y) for x, y in windowsof(2, xs)))  #104 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pairwise_all)  #103 (line in Coconut source)


def is_decreasing(xs: _coconut.typing.Iterable[T.Any]) -> bool:  #107 (line in Coconut source)
    return not pairwise_all((_coconut.operator.le), xs)  #107 (line in Coconut source)


# Single values:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(is_decreasing)  #107 (line in Coconut source)


def test_prim() -> None:  #113 (line in Coconut source)
    check(Falsify.testShrinkingOfGen(P.gt, Gen.prim))  #114 (line in Coconut source)
    check_fails(minimum(P.expect(1), always, Gen.prim))  #115 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_prim)  #113 (line in Coconut source)


@pytest.mark.parametrize("target", [0, 1, 2, 3, 4])  #118 (line in Coconut source)
@_coconut_lazy_annotated  #119 (line in Coconut source)
def test_prim_minimum(target: int) -> None:  #119 (line in Coconut source)
    check(minimum(P.expect(1 if target == 0 else 0), lambda x: x != target, Gen.prim))  #120 (line in Coconut source)



@pytest.mark.parametrize("target", [False, True])  #123 (line in Coconut source)
@_coconut_lazy_annotated  #124 (line in Coconut source)
def test_bool(target: bool) -> None:  #124 (line in Coconut source)
    check(Falsify.testShrinkingOfGen(P.le if target else P.ge, Gen.bool(target)))  #125 (line in Coconut source)
    check(minimum(P.expect(target), always, Gen.bool(target)))  #126 (line in Coconut source)



@pytest.mark.parametrize("y", [0, 10, 100])  #129 (line in Coconut source)
@pytest.mark.parametrize("x", [0, 10, 100])  #130 (line in Coconut source)
@_coconut_lazy_annotated  #131 (line in Coconut source)
def test_int(x: int, y: int) -> None:  #131 (line in Coconut source)
    g = Gen.int(Range.inclusive((x, y)))  #132 (line in Coconut source)
    check(Falsify.testShrinkingOfGen(P.ge if x <= y else P.le, g))  #133 (line in Coconut source)
    if x == y:  #134 (line in Coconut source)
        check(minimum(P.expect(x), always, g))  #135 (line in Coconut source)
    else:  #136 (line in Coconut source)
        next_to_x = x + 1 if x < y else x - 1  #137 (line in Coconut source)
        consume(  #138 (line in Coconut source)
            (check(minimum(P.expect(next_to_x if n == x else x), (_coconut_complex_partial(_coconut.operator.ne, {1: n}, 2, ())), g))  #139 (line in Coconut source)
            for n in [0, 1, 99, 100]))  #140 (line in Coconut source)



@pytest.mark.parametrize("tp", [int, Word])  #144 (line in Coconut source)
@pytest.mark.parametrize(  #145 (line in Coconut source)
    "hi, o", [(10, 0), (10, 10), (10, 5), (100, 0), (100, 100), (100, 50)])  #146 (line in Coconut source)
@_coconut_lazy_annotated  #148 (line in Coconut source)
def test_int_with_origin(tp: T.Any, hi: int, o: int) -> None:  #148 (line in Coconut source)
    g = Gen.inRange(Range.withOrigin((tp(0), tp(hi)), tp(o)))  #149 (line in Coconut source)
    check(Falsify.testShrinkingOfGen(P.towards(o), g))  #150 (line in Coconut source)
    consume(  #151 (line in Coconut source)
        (check(minimum(  #152 (line in Coconut source)
            P.elem(expected=[o + 1, o - 1] if n == o else [o,]), (_coconut_complex_partial(_coconut.operator.ne, {1: n}, 2, ())), g))  #153 (line in Coconut source)
        for n in [0, 1, 49, 50, 51, 99, 100]))  #155 (line in Coconut source)



def test_enum() -> None:  #159 (line in Coconut source)
    check(Falsify.testShrinkingOfGen(P.ge, Gen.inRange(Range.enum(("a", "z")))))  #160 (line in Coconut source)
    check(Falsify.testShrinkingOfGen(P.le, Gen.inRange(Range.enum(("z", "a")))))  #161 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_enum)  #159 (line in Coconut source)


@pytest.mark.parametrize("tp", [  #164 (line in Coconut source)
    Word8, Word16, Word32, Word64, Word, Int8, Int16, Int32, Int64, Int])  #165 (line in Coconut source)
@_coconut_lazy_annotated  #167 (line in Coconut source)
def test_uniform(tp: T.Any) -> None:  #167 (line in Coconut source)
    check(Falsify.testShrinkingOfGen(  #168 (line in Coconut source)
        P.relatedBy("validShrink", lambda x, y: y < x if x >= 0 else y > x),  #169 (line in Coconut source)
        Gen.inRange(Range.uniform(tp))))  #170 (line in Coconut source)



def test_shrinking_to_values() -> None:  #174 (line in Coconut source)
    to_one_of = Gen.shrinkToOneOf(3, range(3))  #175 (line in Coconut source)
    check(  #176 (line in Coconut source)
        Falsify.testShrinkingOfGen(  #177 (line in Coconut source)
            P.relatedBy("valid", lambda x, y: x == 3 and y < 3), to_one_of))  #178 (line in Coconut source)
    check(minimum(P.expect(1), odd, to_one_of))  #181 (line in Coconut source)
    first_then = Gen.firstThen(True, False)  #182 (line in Coconut source)
    check(  #183 (line in Coconut source)
        Falsify.testShrinkingOfGen(  #184 (line in Coconut source)
            P.relatedBy("valid", lambda x, y: x and not y), first_then))  #185 (line in Coconut source)
    check(minimum(P.expect(False), always, first_then))  #188 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_shrinking_to_values)  #174 (line in Coconut source)


def shrink_word(n: int) -> _coconut.typing.Iterable[int]:  #191 (line in Coconut source)
    return takewhile((_coconut_complex_partial(_coconut.operator.lt, {1: n}, 2, ())), range(101))  #191 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(shrink_word)  #191 (line in Coconut source)


@pytest.mark.parametrize("n", [20, 100])  #194 (line in Coconut source)
@_coconut_lazy_annotated  #195 (line in Coconut source)
def test_shrink_with(n: int) -> None:  #195 (line in Coconut source)
    check(minimum(P.expect(1), odd, Gen.shrinkWith(shrink_word, Gen.prim)))  #196 (line in Coconut source)
    check(tests=5, prop=minimum(  #197 (line in Coconut source)
        P.expect([1, 0]),  #198 (line in Coconut source)
        is_decreasing,  #199 (line in Coconut source)
        Gen.shrinkWith(_coconut_partial(shrinkList, shrink_word), replicateM(n, Gen.prim))))  #200 (line in Coconut source)



@pytest.mark.parametrize("p", [0, 1, 2, 3, 63, 64])  #204 (line in Coconut source)
@_coconut_lazy_annotated  #205 (line in Coconut source)
def test_word_n(p: int) -> None:  #205 (line in Coconut source)
    check(Falsify.testShrinkingOfGen(P.ge, Gen.wordN(p)))  #206 (line in Coconut source)
    check(minimum(P.expect(WordN.zero(p)), always, Gen.wordN(p)))  #207 (line in Coconut source)



@pytest.mark.parametrize(  #210 (line in Coconut source)
    "p, expected", [(2, 75), (3, 62), (4, 56), (5, 53), (63, 51), (64, 51)])  #211 (line in Coconut source)
@_coconut_lazy_annotated  #213 (line in Coconut source)
def test_proper_fraction(p: int, expected: int) -> None:  #213 (line in Coconut source)
    def percent(x: ProperFraction) -> int:  #214 (line in Coconut source)
        return round(x.getProperFraction * 100)  #214 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(percent, None, lambda: {"ProperFraction": lambda: ProperFraction, "int": lambda: int})  #214 (line in Coconut source)


    check(Falsify.testShrinkingOfGen(P.ge, Gen.properFraction(p)))  #215 (line in Coconut source)
    check(tests=10, prop=minimum(  #216 (line in Coconut source)
        (P.dot)(P.expect(expected), P.fn("pct", percent)),  #217 (line in Coconut source)
        lambda x: percent(x) > 50,  #218 (line in Coconut source)
        Gen.properFraction(p)))  #219 (line in Coconut source)


# Monads, applicatives, and selective functors:



def test_pair() -> None:  #226 (line in Coconut source)
    pair = liftA2((_coconut_comma_op), Gen.prim, Gen.prim)  #227 (line in Coconut source)
    if TYPE_CHECKING:  #228 (line in Coconut source)
        _coconut_lambda_0 = (lambda _coconut_lambda_arg_0, _coconut_lambda_arg_1: ([(x >= a and y >= b) for [x, y] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ()) for [a, b] in ((_coconut_lambda_arg_1,) if _coconut.isinstance(_coconut_lambda_arg_1, _coconut.abc.Iterable) else ())][0]))  #229 (line in Coconut source)
    else:  #228 (line in Coconut source)
        @_coconut_match_params('2 _coconut_match_arg_0, _coconut_match_arg_1')  #228 (line in Coconut source)
        def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #228 (line in Coconut source)
            if TYPE_CHECKING:  #228 (line in Coconut source)
                _coconut_match_set_name_x = _coconut.unmatched  #228 (line in Coconut source)
                _coconut_match_set_name_y = _coconut.unmatched  #228 (line in Coconut source)
                _coconut_match_set_name_a = _coconut.unmatched  #228 (line in Coconut source)
                _coconut_match_set_name_b = _coconut.unmatched  #228 (line in Coconut source)
                x = _coconut.unmatched  #229 (line in Coconut source)
                y = _coconut.unmatched  #229 (line in Coconut source)
                a = _coconut.unmatched  #229 (line in Coconut source)
                b = _coconut.unmatched  #229 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #228 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #228 (line in Coconut source)
            if not (_coconut_match_args_len == 2):  #228 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((x, y), (a, b))', _coconut_match_args, _coconut_match_kwargs)  #228 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_match_args[0]  #228 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_match_args[1]  #228 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_0) == 2)):  #228 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((x, y), (a, b))', _coconut_match_args, _coconut_match_kwargs)  #228 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list) or _coconut.isinstance(_coconut_match_temp_1, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_1, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_1) == 2)):  #228 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((x, y), (a, b))', _coconut_match_args, _coconut_match_kwargs)  #228 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_match_temp_0[0]  #228 (line in Coconut source)
            _coconut_match_set_name_y = _coconut_match_temp_0[1]  #228 (line in Coconut source)
            _coconut_match_set_name_a = _coconut_match_temp_1[0]  #228 (line in Coconut source)
            _coconut_match_set_name_b = _coconut_match_temp_1[1]  #228 (line in Coconut source)
            if _coconut_match_kwargs:  #228 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((x, y), (a, b))', _coconut_match_args, _coconut_match_kwargs)  #228 (line in Coconut source)
            x = _coconut_match_set_name_x  #228 (line in Coconut source)
            y = _coconut_match_set_name_y  #228 (line in Coconut source)
            a = _coconut_match_set_name_a  #228 (line in Coconut source)
            b = _coconut_match_set_name_b  #228 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_1, _coconut.str_like_types)):  #228 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((x, y), (a, b))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #228 (line in Coconut source)
            return x >= a and y >= b  #229 (line in Coconut source)

    check(Falsify.testShrinkingOfGen(  #228 (line in Coconut source)
        P.relatedBy("valid", ((lambda _coconut_lambda_arg_0, _coconut_lambda_arg_1: ([(x >= a and y >= b) for [x, y] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ()) for [a, b] in ((_coconut_lambda_arg_1,) if _coconut.isinstance(_coconut_lambda_arg_1, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0)), pair))  #229 (line in Coconut source)
    if TYPE_CHECKING:  #231 (line in Coconut source)
        _coconut_lambda_1 = (lambda _coconut_lambda_arg_0: ([(x != 0 and x >= y) for [x, y] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #231 (line in Coconut source)
    else:  #231 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #231 (line in Coconut source)
        def _coconut_lambda_1(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #231 (line in Coconut source)
            if TYPE_CHECKING:  #231 (line in Coconut source)
                _coconut_match_set_name_x = _coconut.unmatched  #231 (line in Coconut source)
                _coconut_match_set_name_y = _coconut.unmatched  #231 (line in Coconut source)
                x = _coconut.unmatched  #231 (line in Coconut source)
                y = _coconut.unmatched  #231 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #231 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #231 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #231 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((x, y))', _coconut_match_args, _coconut_match_kwargs)  #231 (line in Coconut source)
            _coconut_match_temp_2 = _coconut_match_args[0]  #231 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list) or _coconut.isinstance(_coconut_match_temp_2, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_2, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_2) == 2)):  #231 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((x, y))', _coconut_match_args, _coconut_match_kwargs)  #231 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_match_temp_2[0]  #231 (line in Coconut source)
            _coconut_match_set_name_y = _coconut_match_temp_2[1]  #231 (line in Coconut source)
            if _coconut_match_kwargs:  #231 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((x, y))', _coconut_match_args, _coconut_match_kwargs)  #231 (line in Coconut source)
            x = _coconut_match_set_name_x  #231 (line in Coconut source)
            y = _coconut_match_set_name_y  #231 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_2, _coconut.str_like_types)):  #231 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((x, y))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #231 (line in Coconut source)
            return x != 0 and x >= y  #231 (line in Coconut source)

    check(minimum(P.expect((1, 0)), (((lambda _coconut_lambda_arg_0: ([(x != 0 and x >= y) for [x, y] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_1)), pair))  #231 (line in Coconut source)
    if TYPE_CHECKING:  #232 (line in Coconut source)
        _coconut_lambda_2 = (lambda _coconut_lambda_arg_0: ([(x != 0 and x <= y) for [x, y] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #232 (line in Coconut source)
    else:  #232 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #232 (line in Coconut source)
        def _coconut_lambda_2(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #232 (line in Coconut source)
            if TYPE_CHECKING:  #232 (line in Coconut source)
                _coconut_match_set_name_x = _coconut.unmatched  #232 (line in Coconut source)
                _coconut_match_set_name_y = _coconut.unmatched  #232 (line in Coconut source)
                x = _coconut.unmatched  #232 (line in Coconut source)
                y = _coconut.unmatched  #232 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #232 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #232 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #232 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((x, y))', _coconut_match_args, _coconut_match_kwargs)  #232 (line in Coconut source)
            _coconut_match_temp_3 = _coconut_match_args[0]  #232 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_3, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_3, _coconut.list) or _coconut.isinstance(_coconut_match_temp_3, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_3, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_3) == 2)):  #232 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((x, y))', _coconut_match_args, _coconut_match_kwargs)  #232 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_match_temp_3[0]  #232 (line in Coconut source)
            _coconut_match_set_name_y = _coconut_match_temp_3[1]  #232 (line in Coconut source)
            if _coconut_match_kwargs:  #232 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((x, y))', _coconut_match_args, _coconut_match_kwargs)  #232 (line in Coconut source)
            x = _coconut_match_set_name_x  #232 (line in Coconut source)
            y = _coconut_match_set_name_y  #232 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_3, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_3, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_3, _coconut.str_like_types)):  #232 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((x, y))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #232 (line in Coconut source)
            return x != 0 and x <= y  #232 (line in Coconut source)

    check(minimum(P.expect((1, 1)), (((lambda _coconut_lambda_arg_0: ([(x != 0 and x <= y) for [x, y] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_2)), pair))  #232 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_pair)  #226 (line in Coconut source)


@do  #235 (line in Coconut source)
@_coconut_lazy_annotated  #236 (line in Coconut source)
async def gen_list() -> Gen.Gen[T.List[int]]:  #236 (line in Coconut source)
    n = await Gen.prim  #237 (line in Coconut source)
    return replicateM(min(n, 10), Gen.prim)  #238 (line in Coconut source)



def test_list_from_bind() -> None:  #241 (line in Coconut source)
    check(Falsify.testShrinkingOfGen(  #242 (line in Coconut source)
        P.relatedBy("valid", lambda xs, ys: len(xs) >= len(ys) and all(map((_coconut.operator.ge), xs, ys))),  #243 (line in Coconut source)
        gen_list()))  #244 (line in Coconut source)
    check(minimum(P.expect([0, 1]), lambda xs: not pairwise_all((_coconut.operator.eq), xs), gen_list()))  #246 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_list_from_bind)  #241 (line in Coconut source)


@do  #249 (line in Coconut source)
@_coconut_lazy_annotated  #250 (line in Coconut source)
async def gen_small() -> Gen.Gen[int]:  #250 (line in Coconut source)
    start_with_even = await Gen.prim  #251 (line in Coconut source)
    return Gen.exhaustive(100 if start_with_even >= 2**63 else 99)  #252 (line in Coconut source)



@do  #255 (line in Coconut source)
@_coconut_lazy_annotated  #256 (line in Coconut source)
async def gen_maybe(target_just: bool) -> Gen.Gen[(_coconut.typing.Tuple[Maybe[int], int])]:  #256 (line in Coconut source)
    """A Just or Nothing, whichever is the target once it has shrunk."""  #257 (line in Coconut source)
    choice = await Gen.prim  #258 (line in Coconut source)
    if (choice == 0) == target_just:  #259 (line in Coconut source)
        x = await gen_small()  #260 (line in Coconut source)
        y = await gen_small()  #261 (line in Coconut source)
        return pure((Just(x), y))  #262 (line in Coconut source)
    else:  #263 (line in Coconut source)
        # (which draws this from other samples than x and y, as a bind wouldn't)
        return gen_small().__fmap__(_coconut_partial((_coconut_comma_op), nothing))  #265 (line in Coconut source)



if TYPE_CHECKING:  #268 (line in Coconut source)
    def no_larger(x: Maybe[int], y: Maybe[int]) -> bool:  #268 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #270 (line in Coconut source)
        if _coconut.isinstance(x, Just) and _coconut.isinstance(y, Just):  #270 (line in Coconut source)
            _coconut_case_x_0 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(x))[0]  #270 (line in Coconut source)
            _coconut_case_y_0 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(y))[0]  #270 (line in Coconut source)
            return _coconut_case_x_0 >= _coconut_case_y_0  #270 (line in Coconut source)
        return True  #271 (line in Coconut source)


else:  #268 (line in Coconut source)
    @_coconut_match_params('2 x, y', {"x": 'Maybe[int]', "y": 'Maybe[int]', "return": 'bool'})  #268 (line in Coconut source)
    def no_larger(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #268 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #268 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #268 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #268 (line in Coconut source)
        if not _coconut_match_check_0:  #270 (line in Coconut source)
            if _coconut_match_args_len == 2:  #270 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0]  #270 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[1]  #270 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_4, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just))) and (_coconut.isinstance(_coconut_match_temp_5, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just))):  #270 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_fields(_coconut_match_temp_4, Just, 'Just', 1)  # type: _coconut_matched_fields  #270 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_fields(_coconut_match_temp_5, Just, 'Just', 1)  # type: _coconut_matched_fields  #270 (line in Coconut source)
                    if (_coconut_match_temp_6 is not None) and (_coconut_match_temp_7 is not None):  #270 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_6[0]  #270 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_7[0]  #270 (line in Coconut source)
                        if not _coconut_match_kwargs:  #270 (line in Coconut source)
                            _coconut_match_check_0 = True  #270 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_6 is None:  #270 (line in Coconut source)
                        _coconut_match_check_0 = None  #270 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_4, Just, 'Just', 1, ())  #270 (line in Coconut source)
            if _coconut_match_check_0:  #270 (line in Coconut source)
                x = _coconut_match_set_name_x  #270 (line in Coconut source)
                y = _coconut_match_set_name_y  #270 (line in Coconut source)

                return x >= y  #270 (line in Coconut source)

        if not _coconut_match_check_0:  #271 (line in Coconut source)
            if _coconut_match_args_len == 2:  #271 (line in Coconut source)
                if not _coconut_match_kwargs:  #271 (line in Coconut source)
                    _coconut_match_check_0 = True  #271 (line in Coconut source)
            if _coconut_match_check_0:  #271 (line in Coconut source)

                return True  #271 (line in Coconut source)



        if not _coconut_match_check_0:  #268 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def no_larger', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #268 (line in Coconut source)




def test_maybe_towards_nothing() -> None:  #274 (line in Coconut source)
    @_coconut_match_params('2 _coconut_match_arg_0, _coconut_match_arg_1, within')  #275 (line in Coconut source)
    def valid(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  # pyright: ignore[reportRedeclaration]  #275 (line in Coconut source)
        if TYPE_CHECKING:  #275 (line in Coconut source)
            _coconut_match_set_name_x = _coconut.unmatched  #275 (line in Coconut source)
            _coconut_match_set_name_y = _coconut.unmatched  #275 (line in Coconut source)
            _coconut_match_set_name_a = _coconut.unmatched  #275 (line in Coconut source)
            _coconut_match_set_name_b = _coconut.unmatched  #275 (line in Coconut source)
            _coconut_match_set_name_within = _coconut.unmatched  #275 (line in Coconut source)
            x = _coconut.unmatched  #278 (line in Coconut source)
            y = _coconut.unmatched  #278 (line in Coconut source)
            a = _coconut.unmatched  #278 (line in Coconut source)
            b = _coconut.unmatched  #278 (line in Coconut source)
            within = _coconut.unmatched  #278 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #275 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #275 (line in Coconut source)
        if not (_coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("within" in _coconut_match_kwargs))):  #275 (line in Coconut source)
            raise _coconut_FunctionMatchError('def valid((x, y), (a, b), within)', _coconut_match_args, _coconut_match_kwargs)  #275 (line in Coconut source)
        _coconut_match_temp_8 = _coconut_match_args[0]  #275 (line in Coconut source)
        _coconut_match_temp_9 = _coconut_match_args[1]  #275 (line in Coconut source)
        _coconut_match_temp_10 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("within")  #275 (line in Coconut source)
        if not (((_coconut.isinstance(_coconut_match_temp_8, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_8, _coconut.list) or _coconut.isinstance(_coconut_match_temp_8, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_8, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_8) == 2)):  #275 (line in Coconut source)
            raise _coconut_FunctionMatchError('def valid((x, y), (a, b), within)', _coconut_match_args, _coconut_match_kwargs)  #275 (line in Coconut source)
        if not (((_coconut.isinstance(_coconut_match_temp_9, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_9, _coconut.list) or _coconut.isinstance(_coconut_match_temp_9, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_9, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_9) == 2)):  #275 (line in Coconut source)
            raise _coconut_FunctionMatchError('def valid((x, y), (a, b), within)', _coconut_match_args, _coconut_match_kwargs)  #275 (line in Coconut source)
        _coconut_match_set_name_x = _coconut_match_temp_8[0]  #275 (line in Coconut source)
        _coconut_match_set_name_y = _coconut_match_temp_8[1]  #275 (line in Coconut source)
        _coconut_match_set_name_a = _coconut_match_temp_9[0]  #275 (line in Coconut source)
        _coconut_match_set_name_b = _coconut_match_temp_9[1]  #275 (line in Coconut source)
        _coconut_match_set_name_within = _coconut_match_temp_10  #275 (line in Coconut source)
        if _coconut_match_kwargs:  #275 (line in Coconut source)
            raise _coconut_FunctionMatchError('def valid((x, y), (a, b), within)', _coconut_match_args, _coconut_match_kwargs)  #275 (line in Coconut source)
        x = _coconut_match_set_name_x  #275 (line in Coconut source)
        y = _coconut_match_set_name_y  #275 (line in Coconut source)
        a = _coconut_match_set_name_a  #275 (line in Coconut source)
        b = _coconut_match_set_name_b  #275 (line in Coconut source)
        within = _coconut_match_set_name_within  #275 (line in Coconut source)
        if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_8, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_8, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_8, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_9, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_9, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_9, _coconut.str_like_types)):  #275 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def valid((x, y), (a, b), within)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #275 (line in Coconut source)

        return (not ((isinstance)(x, Nothing) and (isinstance)(a, Just))  #276 (line in Coconut source)
            and no_larger(x, a)  #277 (line in Coconut source)
            and (y >= b or not within and (isinstance)(x, Just) and (isinstance)(a, Nothing)))  #278 (line in Coconut source)

    if TYPE_CHECKING:  #275 (line in Coconut source)
        @_coconut_match_signature(valid)  # type: ignore  #275 (line in Coconut source)
        def valid(_coconut_match_arg_0: _coconut.typing.Any, _coconut_match_arg_1: _coconut.typing.Any, /, within: _coconut.typing.Any): ...  #275 (line in Coconut source)


    check(  #281 (line in Coconut source)
        Falsify.testShrinkingOfGen(  #282 (line in Coconut source)
            P.relatedBy("valid", _coconut_complex_partial(valid, {2: False}, 3, ())), gen_maybe(False)))  #283 (line in Coconut source)
    check_fails(  #286 (line in Coconut source)
        Falsify.testShrinkingOfGen(  #287 (line in Coconut source)
            P.relatedBy("valid", _coconut_complex_partial(valid, {2: True}, 3, ())), gen_maybe(False)))  #288 (line in Coconut source)
    if TYPE_CHECKING:  #291 (line in Coconut source)
        _coconut_lambda_3 = (lambda _coconut_lambda_arg_0: ([(odd(y)) for [_coconut_wildcard, y] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #291 (line in Coconut source)
    else:  #291 (line in Coconut source)
        @_coconut_tco  #291 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #291 (line in Coconut source)
        def _coconut_lambda_3(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #291 (line in Coconut source)
            if TYPE_CHECKING:  #291 (line in Coconut source)
                _coconut_match_set_name_y = _coconut.unmatched  #291 (line in Coconut source)
                y = _coconut.unmatched  #291 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #291 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #291 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #291 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((_, y))', _coconut_match_args, _coconut_match_kwargs)  #291 (line in Coconut source)
            _coconut_match_temp_11 = _coconut_match_args[0]  #291 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_11, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_11, _coconut.list) or _coconut.isinstance(_coconut_match_temp_11, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_11, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_11) == 2)):  #291 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((_, y))', _coconut_match_args, _coconut_match_kwargs)  #291 (line in Coconut source)
            _coconut_match_set_name_y = _coconut_match_temp_11[1]  #291 (line in Coconut source)
            if _coconut_match_kwargs:  #291 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((_, y))', _coconut_match_args, _coconut_match_kwargs)  #291 (line in Coconut source)
            y = _coconut_match_set_name_y  #291 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_11, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_11, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_11, _coconut.str_like_types)):  #291 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((_, y))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #291 (line in Coconut source)
            return _coconut_tail_call_of(odd)(y)  #291 (line in Coconut source)

    check(minimum(P.expect((nothing, 1)), (((lambda _coconut_lambda_arg_0: ([(odd(y)) for [_coconut_wildcard, y] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_3)), gen_maybe(False)))  #291 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_maybe_towards_nothing)  #274 (line in Coconut source)


def test_maybe_towards_just() -> None:  #294 (line in Coconut source)
    @_coconut_match_params('2 _coconut_match_arg_0, _coconut_match_arg_1')  #295 (line in Coconut source)
    def valid(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  # pyright: ignore[reportRedeclaration]  #295 (line in Coconut source)
        if TYPE_CHECKING:  #295 (line in Coconut source)
            _coconut_match_set_name_x = _coconut.unmatched  #295 (line in Coconut source)
            _coconut_match_set_name_y = _coconut.unmatched  #295 (line in Coconut source)
            _coconut_match_set_name_a = _coconut.unmatched  #295 (line in Coconut source)
            _coconut_match_set_name_b = _coconut.unmatched  #295 (line in Coconut source)
            x = _coconut.unmatched  #299 (line in Coconut source)
            y = _coconut.unmatched  #299 (line in Coconut source)
            a = _coconut.unmatched  #299 (line in Coconut source)
            b = _coconut.unmatched  #299 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #295 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #295 (line in Coconut source)
        if not (_coconut_match_args_len == 2):  #295 (line in Coconut source)
            raise _coconut_FunctionMatchError('def valid((x, y), (a, b))', _coconut_match_args, _coconut_match_kwargs)  #295 (line in Coconut source)
        _coconut_match_temp_12 = _coconut_match_args[0]  #295 (line in Coconut source)
        _coconut_match_temp_13 = _coconut_match_args[1]  #295 (line in Coconut source)
        if not (((_coconut.isinstance(_coconut_match_temp_12, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_12, _coconut.list) or _coconut.isinstance(_coconut_match_temp_12, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_12, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_12) == 2)):  #295 (line in Coconut source)
            raise _coconut_FunctionMatchError('def valid((x, y), (a, b))', _coconut_match_args, _coconut_match_kwargs)  #295 (line in Coconut source)
        if not (((_coconut.isinstance(_coconut_match_temp_13, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_13, _coconut.list) or _coconut.isinstance(_coconut_match_temp_13, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_13, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_13) == 2)):  #295 (line in Coconut source)
            raise _coconut_FunctionMatchError('def valid((x, y), (a, b))', _coconut_match_args, _coconut_match_kwargs)  #295 (line in Coconut source)
        _coconut_match_set_name_x = _coconut_match_temp_12[0]  #295 (line in Coconut source)
        _coconut_match_set_name_y = _coconut_match_temp_12[1]  #295 (line in Coconut source)
        _coconut_match_set_name_a = _coconut_match_temp_13[0]  #295 (line in Coconut source)
        _coconut_match_set_name_b = _coconut_match_temp_13[1]  #295 (line in Coconut source)
        if _coconut_match_kwargs:  #295 (line in Coconut source)
            raise _coconut_FunctionMatchError('def valid((x, y), (a, b))', _coconut_match_args, _coconut_match_kwargs)  #295 (line in Coconut source)
        x = _coconut_match_set_name_x  #295 (line in Coconut source)
        y = _coconut_match_set_name_y  #295 (line in Coconut source)
        a = _coconut_match_set_name_a  #295 (line in Coconut source)
        b = _coconut_match_set_name_b  #295 (line in Coconut source)
        if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_12, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_12, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_12, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_13, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_13, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_13, _coconut.str_like_types)):  #295 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def valid((x, y), (a, b))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #295 (line in Coconut source)

        return ((isinstance)(a, Just) if (isinstance)(x, Nothing) and (isinstance)(a, Just) else  #296 (line in Coconut source)
            not ((isinstance)(x, Just) and (isinstance)(a, Nothing)) and no_larger(  #297 (line in Coconut source)
                x, a  #298 (line in Coconut source)
            ) and y >= b)  #299 (line in Coconut source)

    if TYPE_CHECKING:  #295 (line in Coconut source)
        @_coconut_match_signature(valid)  # type: ignore  #295 (line in Coconut source)
        def valid(_coconut_match_arg_0: _coconut.typing.Any, _coconut_match_arg_1: _coconut.typing.Any, /): ...  #295 (line in Coconut source)


    if TYPE_CHECKING:  #302 (line in Coconut source)
        _coconut_lambda_4 = (lambda _coconut_lambda_arg_0: ([(odd(y)) for [_coconut_wildcard, y] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #302 (line in Coconut source)
    else:  #302 (line in Coconut source)
        @_coconut_tco  #302 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #302 (line in Coconut source)
        def _coconut_lambda_4(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #302 (line in Coconut source)
            if TYPE_CHECKING:  #302 (line in Coconut source)
                _coconut_match_set_name_y = _coconut.unmatched  #302 (line in Coconut source)
                y = _coconut.unmatched  #302 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #302 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #302 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #302 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((_, y))', _coconut_match_args, _coconut_match_kwargs)  #302 (line in Coconut source)
            _coconut_match_temp_14 = _coconut_match_args[0]  #302 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_14, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_14, _coconut.list) or _coconut.isinstance(_coconut_match_temp_14, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_14, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_14) == 2)):  #302 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((_, y))', _coconut_match_args, _coconut_match_kwargs)  #302 (line in Coconut source)
            _coconut_match_set_name_y = _coconut_match_temp_14[1]  #302 (line in Coconut source)
            if _coconut_match_kwargs:  #302 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((_, y))', _coconut_match_args, _coconut_match_kwargs)  #302 (line in Coconut source)
            y = _coconut_match_set_name_y  #302 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_14, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_14, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_14, _coconut.str_like_types)):  #302 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((_, y))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #302 (line in Coconut source)
            return _coconut_tail_call_of(odd)(y)  #302 (line in Coconut source)

    prop = failing_if((((lambda _coconut_lambda_arg_0: ([(odd(y)) for [_coconut_wildcard, y] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_4)), gen_maybe(True))  #302 (line in Coconut source)
    check(Falsify.testShrinkingOfGen(P.relatedBy("valid", valid), gen_maybe(True)))  #303 (line in Coconut source)
    if TYPE_CHECKING:  #304 (line in Coconut source)
        _coconut_lambda_5 = (lambda _coconut_lambda_arg_0: ([((isinstance)(x, Nothing) or y == 1) for [x, y] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #305 (line in Coconut source)
    else:  #304 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #304 (line in Coconut source)
        def _coconut_lambda_5(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #304 (line in Coconut source)
            if TYPE_CHECKING:  #304 (line in Coconut source)
                _coconut_match_set_name_x = _coconut.unmatched  #304 (line in Coconut source)
                _coconut_match_set_name_y = _coconut.unmatched  #304 (line in Coconut source)
                x = _coconut.unmatched  #305 (line in Coconut source)
                y = _coconut.unmatched  #305 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #305 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #304 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #304 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((x, y))', _coconut_match_args, _coconut_match_kwargs)  #304 (line in Coconut source)
            _coconut_match_temp_15 = _coconut_match_args[0]  #304 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_15, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_15, _coconut.list) or _coconut.isinstance(_coconut_match_temp_15, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_15, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_15) == 2)):  #304 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((x, y))', _coconut_match_args, _coconut_match_kwargs)  #304 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_match_temp_15[0]  #304 (line in Coconut source)
            _coconut_match_set_name_y = _coconut_match_temp_15[1]  #304 (line in Coconut source)
            if _coconut_match_kwargs:  #304 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((x, y))', _coconut_match_args, _coconut_match_kwargs)  #304 (line in Coconut source)
            x = _coconut_match_set_name_x  #304 (line in Coconut source)
            y = _coconut_match_set_name_y  #304 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_15, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_15, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_15, _coconut.str_like_types)):  #304 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((x, y))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #304 (line in Coconut source)
            return (isinstance)(x, Nothing) or y == 1  #305 (line in Coconut source)

    check(Falsify.testMinimum(  #304 (line in Coconut source)
        P.satisfies("expected", ((lambda _coconut_lambda_arg_0: ([((isinstance)(x, Nothing) or y == 1) for [x, y] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_5)), prop))  #305 (line in Coconut source)
    check_fails(Falsify.testMinimum(P.expect((Just(0), 1)), prop))  #307 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_maybe_towards_just)  #294 (line in Coconut source)


if TYPE_CHECKING:  #310 (line in Coconut source)
    def valid_either(x: Either[int, int], y: Either[int, int]) -> bool:  #310 (line in Coconut source)
        """Whether a Right only shrinks to a Left with the same number."""  #310 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #310 (line in Coconut source)
            if _coconut.isinstance(y, _coconut.unhandled_data_type(Left, 1)[0] or Left) and _coconut.isinstance(y, _coconut.unhandled_data_type(Right, 1)[0] or Right):  #310 (line in Coconut source)
                pass  #310 (line in Coconut source)
            elif _coconut.isinstance(y, _coconut.unhandled_data_type(Left, 1)[0] or Left):  #310 (line in Coconut source)
                _coconut.match_unhandled(y)  #310 (line in Coconut source)
                _coconut_exhaustiveness_field_0 = _coconut.data_fields_tuple(_coconut.fields_of(Left)(y))[0]  #310 (line in Coconut source)
                if _coconut_exhaustiveness_field_0 == 0:  #310 (line in Coconut source)
                    pass  #310 (line in Coconut source)
                else:  #310 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_exhaustiveness_field_0)  #310 (line in Coconut source)
                    if _coconut.isinstance(x, _coconut.unhandled_data_type(Left, 1)[0] or Left) or _coconut.isinstance(x, _coconut.unhandled_data_type(Right, 1)[0] or Right):  #310 (line in Coconut source)
                        pass  #310 (line in Coconut source)
                    else:  #310 (line in Coconut source)
                        _coconut.match_must_be_total(x)  #310 (line in Coconut source)
            elif _coconut.isinstance(y, _coconut.unhandled_data_type(Right, 1)[0] or Right):  #310 (line in Coconut source)
                _coconut.match_unhandled(y)  #310 (line in Coconut source)
                if _coconut.isinstance(x, _coconut.unhandled_data_type(Left, 1)[0] or Left) or _coconut.isinstance(x, _coconut.unhandled_data_type(Right, 1)[0] or Right):  #310 (line in Coconut source)
                    pass  #310 (line in Coconut source)
                else:  #310 (line in Coconut source)
                    _coconut.match_must_be_total(x)  #310 (line in Coconut source)
            else:  #310 (line in Coconut source)
                _coconut.match_must_be_total(y)  #310 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Left, 'Left', 1)  # type: _coconut_matched_fields  #313 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, Left, 'Left', 1)  # type: _coconut_matched_fields  #314 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, Left, 'Left', 1)  # type: _coconut_matched_fields  #315 (line in Coconut source)
        _coconut_case_fields_4 = _coconut_match_fields(None, Right, 'Right', 1)  # type: _coconut_matched_fields  #315 (line in Coconut source)
        _coconut_case_fields_5 = _coconut_match_fields(None, Right, 'Right', 1)  # type: _coconut_matched_fields  #316 (line in Coconut source)
        _coconut_case_fields_6 = _coconut_match_fields(None, Left, 'Left', 1)  # type: _coconut_matched_fields  #316 (line in Coconut source)
        _coconut_case_fields_7 = _coconut_match_fields(None, Right, 'Right', 1)  # type: _coconut_matched_fields  #317 (line in Coconut source)
        if _coconut.isinstance(y, Left) and _coconut.bool():  #313 (line in Coconut source)
            _coconut_case_item_0 = _coconut.data_fields_tuple(_coconut.fields_of(Left)(y))[0]  #313 (line in Coconut source)
            assert _coconut_case_item_0 == 0  #313 (line in Coconut source)
            return True  #313 (line in Coconut source)
        if _coconut.isinstance(x, Left) and _coconut.isinstance(y, Left):  #314 (line in Coconut source)
            _coconut_case_x_1 = _coconut.data_fields_tuple(_coconut.fields_of(Left)(x))[0]  #314 (line in Coconut source)
            _coconut_case_y_1 = _coconut.data_fields_tuple(_coconut.fields_of(Left)(y))[0]  #314 (line in Coconut source)
            return _coconut_case_x_1 >= _coconut_case_y_1  #314 (line in Coconut source)
        if _coconut.isinstance(x, Left) and _coconut.isinstance(y, Right):  #315 (line in Coconut source)
            return False  #315 (line in Coconut source)
        if _coconut.isinstance(x, Right) and _coconut.isinstance(y, Left):  #316 (line in Coconut source)
            _coconut_case_x_2 = _coconut.data_fields_tuple(_coconut.fields_of(Right)(x))[0]  #316 (line in Coconut source)
            _coconut_case_y_2 = _coconut.data_fields_tuple(_coconut.fields_of(Left)(y))[0]  #316 (line in Coconut source)
            return _coconut_case_x_2 == _coconut_case_y_2  #316 (line in Coconut source)
        if _coconut.isinstance(x, Right) and _coconut.isinstance(y, Right):  #317 (line in Coconut source)
            _coconut_case_x_3 = _coconut.data_fields_tuple(_coconut.fields_of(Right)(x))[0]  #317 (line in Coconut source)
            _coconut_case_y_3 = _coconut.data_fields_tuple(_coconut.fields_of(Right)(y))[0]  #317 (line in Coconut source)
            return _coconut_case_x_3 >= _coconut_case_y_3  #317 (line in Coconut source)


        raise _coconut.NotImplementedError  #310 (line in Coconut source)
else:  #310 (line in Coconut source)
    @_coconut_match_params('2 x, y', {"x": 'Either[int, int]', "y": 'Either[int, int]', "return": 'bool'})  #310 (line in Coconut source)
    def valid_either(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #310 (line in Coconut source)
        """Whether a Right only shrinks to a Left with the same number."""  #310 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #310 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #310 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #310 (line in Coconut source)
        if not TYPE_CHECKING:  #310 (line in Coconut source)
            _coconut_match_temp_16 = _coconut_match_temp_17 = _coconut_match_temp_18 = _coconut_match_temp_19 = _coconut_sentinel  #310 (line in Coconut source)
        if not _coconut_match_check_1:  #313 (line in Coconut source)
            if _coconut_match_args_len == 2:  #313 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[1]  #313 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_20, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #313 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_match_fields(_coconut_match_temp_20, Left, 'Left', 1)  # type: _coconut_matched_fields  #313 (line in Coconut source)
                    if (_coconut_match_temp_16 is not None) and (_coconut_match_temp_16[0] == 0):  #313 (line in Coconut source)
                        if not _coconut_match_kwargs:  #313 (line in Coconut source)
                            _coconut_match_check_1 = True  #313 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_16 is None:  #313 (line in Coconut source)
                        _coconut_match_check_1 = None  #313 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_20, Left, 'Left', 1, ())  #313 (line in Coconut source)
            if _coconut_match_check_1:  #313 (line in Coconut source)

                return True  #313 (line in Coconut source)

        if not _coconut_match_check_1:  #314 (line in Coconut source)
            if not TYPE_CHECKING:  #314 (line in Coconut source)
                _coconut_case_fact_0 = (_coconut.isinstance(_coconut_match_args[0], Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left))) if _coconut_match_args_len == 2 else False  #314 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #314 (line in Coconut source)
                if _coconut_match_args_len == 2:  #314 (line in Coconut source)
                    _coconut_match_temp_21 = _coconut_match_args[0]  #314 (line in Coconut source)
                    _coconut_match_temp_22 = _coconut_match_args[1]  #314 (line in Coconut source)
                    if ((not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_21, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)))) and ((not TYPE_CHECKING and _coconut_match_temp_16 is _coconut_match_temp_22 or _coconut.isinstance(_coconut_match_temp_22, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)))):  #314 (line in Coconut source)
                        _coconut_match_temp_17 = _coconut_match_fields(_coconut_match_temp_21, Left, 'Left', 1)  # type: _coconut_matched_fields  #314 (line in Coconut source)
                        _coconut_match_temp_23 = _coconut_match_fields(_coconut_match_temp_22, Left, 'Left', 1) if TYPE_CHECKING or _coconut_match_temp_16 is not _coconut_match_temp_22 else _coconut_match_temp_22  # type: _coconut_matched_fields  #314 (line in Coconut source)
                        if (_coconut_match_temp_17 is not None) and (_coconut_match_temp_23 is not None):  #314 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_17[0]  #314 (line in Coconut source)
                            _coconut_match_set_name_y = _coconut_match_temp_23[0]  #314 (line in Coconut source)
                            if not _coconut_match_kwargs:  #314 (line in Coconut source)
                                _coconut_match_check_1 = True  #314 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_17 is None:  #314 (line in Coconut source)
                            _coconut_match_check_1 = None  #314 (line in Coconut source)
                            _coconut_match_left_out_1 = (_coconut_match_temp_21, Left, 'Left', 1, ())  #314 (line in Coconut source)
                if _coconut_match_check_1:  #314 (line in Coconut source)
                    x = _coconut_match_set_name_x  #314 (line in Coconut source)
                    y = _coconut_match_set_name_y  #314 (line in Coconut source)

                    return x >= y  #314 (line in Coconut source)

        if not _coconut_match_check_1:  #315 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #315 (line in Coconut source)
                if _coconut_match_args_len == 2:  #315 (line in Coconut source)
                    _coconut_match_temp_24 = _coconut_match_args[0]  #315 (line in Coconut source)
                    _coconut_match_temp_25 = _coconut_match_args[1]  #315 (line in Coconut source)
                    if ((not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_24, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)))) and (_coconut.isinstance(_coconut_match_temp_25, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right))):  #315 (line in Coconut source)
                        _coconut_match_temp_26 = _coconut_match_fields(_coconut_match_temp_24, Left, 'Left', 1) if TYPE_CHECKING or _coconut_match_temp_17 is not _coconut_match_temp_24 else _coconut_match_temp_24  # type: _coconut_matched_fields  #315 (line in Coconut source)
                        _coconut_match_temp_19 = _coconut_match_fields(_coconut_match_temp_25, Right, 'Right', 1)  # type: _coconut_matched_fields  #315 (line in Coconut source)
                        if (_coconut_match_temp_26 is not None) and (_coconut_match_temp_19 is not None):  #315 (line in Coconut source)
                            if not _coconut_match_kwargs:  #315 (line in Coconut source)
                                _coconut_match_check_1 = True  #315 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_26 is None:  #315 (line in Coconut source)
                            _coconut_match_check_1 = None  #315 (line in Coconut source)
                            _coconut_match_left_out_1 = (_coconut_match_temp_24, Left, 'Left', 1, ())  #315 (line in Coconut source)
                if _coconut_match_check_1:  #315 (line in Coconut source)

                    return False  #315 (line in Coconut source)

        if not _coconut_match_check_1:  #316 (line in Coconut source)
            if not TYPE_CHECKING:  #316 (line in Coconut source)
                _coconut_case_fact_1 = (_coconut.isinstance(_coconut_match_args[0], Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right))) if _coconut_match_args_len == 2 else False  #316 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_1:  #316 (line in Coconut source)
                if _coconut_match_args_len == 2:  #316 (line in Coconut source)
                    _coconut_match_temp_27 = _coconut_match_args[0]  #316 (line in Coconut source)
                    _coconut_match_temp_28 = _coconut_match_args[1]  #316 (line in Coconut source)
                    if ((not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_27, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)))) and ((not TYPE_CHECKING and _coconut_match_temp_16 is _coconut_match_temp_28 or _coconut.isinstance(_coconut_match_temp_28, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)))):  #316 (line in Coconut source)
                        _coconut_match_temp_18 = _coconut_match_fields(_coconut_match_temp_27, Right, 'Right', 1)  # type: _coconut_matched_fields  #316 (line in Coconut source)
                        _coconut_match_temp_29 = _coconut_match_fields(_coconut_match_temp_28, Left, 'Left', 1) if TYPE_CHECKING or _coconut_match_temp_16 is not _coconut_match_temp_28 else _coconut_match_temp_28  # type: _coconut_matched_fields  #316 (line in Coconut source)
                        if (_coconut_match_temp_18 is not None) and (_coconut_match_temp_29 is not None):  #316 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_18[0]  #316 (line in Coconut source)
                            _coconut_match_set_name_y = _coconut_match_temp_29[0]  #316 (line in Coconut source)
                            if not _coconut_match_kwargs:  #316 (line in Coconut source)
                                _coconut_match_check_1 = True  #316 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_18 is None:  #316 (line in Coconut source)
                            _coconut_match_check_1 = None  #316 (line in Coconut source)
                            _coconut_match_left_out_1 = (_coconut_match_temp_27, Right, 'Right', 1, ())  #316 (line in Coconut source)
                if _coconut_match_check_1:  #316 (line in Coconut source)
                    x = _coconut_match_set_name_x  #316 (line in Coconut source)
                    y = _coconut_match_set_name_y  #316 (line in Coconut source)

                    return x == y  #316 (line in Coconut source)

        if not _coconut_match_check_1:  #317 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_1:  #317 (line in Coconut source)
                if _coconut_match_args_len == 2:  #317 (line in Coconut source)
                    _coconut_match_temp_30 = _coconut_match_args[0]  #317 (line in Coconut source)
                    _coconut_match_temp_31 = _coconut_match_args[1]  #317 (line in Coconut source)
                    if ((not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_30, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)))) and ((not TYPE_CHECKING and _coconut_match_temp_19 is _coconut_match_temp_31 or _coconut.isinstance(_coconut_match_temp_31, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)))):  #317 (line in Coconut source)
                        _coconut_match_temp_32 = _coconut_match_fields(_coconut_match_temp_30, Right, 'Right', 1) if TYPE_CHECKING or _coconut_match_temp_18 is not _coconut_match_temp_30 else _coconut_match_temp_30  # type: _coconut_matched_fields  #317 (line in Coconut source)
                        _coconut_match_temp_33 = _coconut_match_fields(_coconut_match_temp_31, Right, 'Right', 1) if TYPE_CHECKING or _coconut_match_temp_19 is not _coconut_match_temp_31 else _coconut_match_temp_31  # type: _coconut_matched_fields  #317 (line in Coconut source)
                        if (_coconut_match_temp_32 is not None) and (_coconut_match_temp_33 is not None):  #317 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_32[0]  #317 (line in Coconut source)
                            _coconut_match_set_name_y = _coconut_match_temp_33[0]  #317 (line in Coconut source)
                            if not _coconut_match_kwargs:  #317 (line in Coconut source)
                                _coconut_match_check_1 = True  #317 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_32 is None:  #317 (line in Coconut source)
                            _coconut_match_check_1 = None  #317 (line in Coconut source)
                            _coconut_match_left_out_1 = (_coconut_match_temp_30, Right, 'Right', 1, ())  #317 (line in Coconut source)
                if _coconut_match_check_1:  #317 (line in Coconut source)
                    x = _coconut_match_set_name_x  #317 (line in Coconut source)
                    y = _coconut_match_set_name_y  #317 (line in Coconut source)

                    return x >= y  #317 (line in Coconut source)



        if not _coconut_match_check_1:  #310 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def valid_either', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_1 is None and _coconut_match_left_out_1)  #310 (line in Coconut source)




@do  #320 (line in Coconut source)
@_coconut_lazy_annotated  #321 (line in Coconut source)
async def gen_monad_either() -> Gen.Gen[Either[int, int]]:  #321 (line in Coconut source)
    n = await Gen.prim  #322 (line in Coconut source)
    return Gen.prim.__fmap__(Left if n == 0 else Right)  #323 (line in Coconut source)



def test_either() -> None:  #326 (line in Coconut source)
    check(  #327 (line in Coconut source)
        Falsify.testShrinkingOfGen(  #328 (line in Coconut source)
            P.relatedBy("valid", valid_either), gen_monad_either()))  #329 (line in Coconut source)
    # (a selective functor runs each side on its own part of the tree)
    check_fails(Falsify.testShrinkingOfGen(P.relatedBy("valid", valid_either), ifS(  #333 (line in Coconut source)
        Gen.prim.__fmap__((_coconut_complex_partial(_coconut.operator.eq, {1: 0}, 2, ()))), Gen.prim.__fmap__(Left), Gen.prim.__fmap__(Right))))  #334 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_either)  #326 (line in Coconut source)


if TYPE_CHECKING:  #338 (line in Coconut source)
    IfThenElse = _coconut.TypeAliasType("IfThenElse", '_coconut.typing.Callable[[Gen.Gen[bool], Gen.Gen[T.Any], Gen.Gen[T.Any]], Gen.Gen[T.Any]]')  # type: _coconut.typing.TypeAlias  #338 (line in Coconut source)
else:  #338 (line in Coconut source)
    IfThenElse = _coconut_type_alias('IfThenElse', '_coconut.typing.Callable[[Gen.Gen[bool], Gen.Gen[T.Any], Gen.Gen[T.Any]], Gen.Gen[T.Any]]', _coconut.globals())  #338 (line in Coconut source)



@_coconut_tco  #341 (line in Coconut source)
def if_m(cond: Gen.Gen[bool], t: Gen.Gen[T.Any], f: Gen.Gen[T.Any]) -> Gen.Gen[T.Any]:  #341 (line in Coconut source)
    return _coconut_tail_call_of((Gen.bindWithoutShortcut))(cond, (lambda b: t if b else f))  #342 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(if_m)  #341 (line in Coconut source)


@_coconut_tco  #345 (line in Coconut source)
def if_both(  #345 (line in Coconut source)
    cond: Gen.Gen[bool],  #346 (line in Coconut source)
    t: Gen.Gen[T.Any],  #347 (line in Coconut source)
    f: Gen.Gen[T.Any]  #348 (line in Coconut source)
    ) -> Gen.Gen[T.Any]:  #349 (line in Coconut source)
    return _coconut_tail_call_of((Gen.bindWithoutShortcut))(t,  #350 (line in Coconut source)
        (lambda x: (Gen.bindWithoutShortcut)(f,  #351 (line in Coconut source)
            (lambda y: (Gen.bindWithoutShortcut)(cond, (lambda b: pure(x if b else y)))))))  #352 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(if_both)  #345 (line in Coconut source)


@_coconut_tco  #357 (line in Coconut source)
def gen_pair(if_: IfThenElse) -> Gen.Gen[(_coconut.typing.Tuple[int, Either[int, int]])]:  #357 (line in Coconut source)
    return _coconut_tail_call_of(liftA2)((_coconut_comma_op), Gen.prim, if_(  #358 (line in Coconut source)
        Gen.prim.__fmap__((_coconut_complex_partial(_coconut.operator.eq, {1: 0}, 2, ()))),  #359 (line in Coconut source)
        Gen.exhaustive(100).__fmap__(Left),  #360 (line in Coconut source)
        Gen.exhaustive(100).__fmap__(Right)))  #361 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(gen_pair)  #357 (line in Coconut source)


def test_selective() -> None:  #365 (line in Coconut source)
    @_coconut_match_params('2 _coconut_match_arg_0, _coconut_match_arg_1')  #366 (line in Coconut source)
    def prop_either(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  # pyright: ignore[reportRedeclaration]  #366 (line in Coconut source)
        if TYPE_CHECKING:  #366 (line in Coconut source)
            _coconut_match_set_name_x = _coconut.unmatched  #366 (line in Coconut source)
            _coconut_match_set_name_y = _coconut.unmatched  #366 (line in Coconut source)
            x = _coconut.unmatched  #367 (line in Coconut source)
            y = _coconut.unmatched  #367 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #366 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #366 (line in Coconut source)
        if not (_coconut_match_args_len == 2):  #366 (line in Coconut source)
            raise _coconut_FunctionMatchError('def prop_either((_, x), (_, y))', _coconut_match_args, _coconut_match_kwargs)  #366 (line in Coconut source)
        _coconut_match_temp_34 = _coconut_match_args[0]  #366 (line in Coconut source)
        _coconut_match_temp_35 = _coconut_match_args[1]  #366 (line in Coconut source)
        if not (((_coconut.isinstance(_coconut_match_temp_34, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_34, _coconut.list) or _coconut.isinstance(_coconut_match_temp_34, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_34, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_34) == 2)):  #366 (line in Coconut source)
            raise _coconut_FunctionMatchError('def prop_either((_, x), (_, y))', _coconut_match_args, _coconut_match_kwargs)  #366 (line in Coconut source)
        if not (((_coconut.isinstance(_coconut_match_temp_35, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_35, _coconut.list) or _coconut.isinstance(_coconut_match_temp_35, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_35, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_35) == 2)):  #366 (line in Coconut source)
            raise _coconut_FunctionMatchError('def prop_either((_, x), (_, y))', _coconut_match_args, _coconut_match_kwargs)  #366 (line in Coconut source)
        _coconut_match_set_name_x = _coconut_match_temp_34[1]  #366 (line in Coconut source)
        _coconut_match_set_name_y = _coconut_match_temp_35[1]  #366 (line in Coconut source)
        if _coconut_match_kwargs:  #366 (line in Coconut source)
            raise _coconut_FunctionMatchError('def prop_either((_, x), (_, y))', _coconut_match_args, _coconut_match_kwargs)  #366 (line in Coconut source)
        x = _coconut_match_set_name_x  #366 (line in Coconut source)
        y = _coconut_match_set_name_y  #366 (line in Coconut source)
        if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_34, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_34, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_34, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_35, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_35, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_35, _coconut.str_like_types)):  #366 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def prop_either((_, x), (_, y))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #366 (line in Coconut source)

        return (y == Left(0) or not ((isinstance)(x, Right) and (isinstance)(y, Left)) or x.x == y.x)  #367 (line in Coconut source)

    if TYPE_CHECKING:  #366 (line in Coconut source)
        @_coconut_match_signature(prop_either)  # type: ignore  #366 (line in Coconut source)
        def prop_either(_coconut_match_arg_0: _coconut.typing.Any, _coconut_match_arg_1: _coconut.typing.Any, /): ...  #366 (line in Coconut source)


    valid = P.relatedBy("propEither", prop_either)  #370 (line in Coconut source)
    check(Falsify.testShrinkingOfGen(valid, gen_pair(if_m)))  #371 (line in Coconut source)
    check_fails(Falsify.testShrinkingOfGen(valid, gen_pair(ifS)))  #372 (line in Coconut source)

    @_coconut_match_params('2 _coconut_match_arg_0, _coconut_match_arg_1')  #374 (line in Coconut source)
    def stays_right(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  # pyright: ignore[reportRedeclaration]  #374 (line in Coconut source)
        if TYPE_CHECKING:  #374 (line in Coconut source)
            _coconut_match_set_name_x = _coconut.unmatched  #374 (line in Coconut source)
            _coconut_match_set_name_y = _coconut.unmatched  #374 (line in Coconut source)
            x = _coconut.unmatched  #375 (line in Coconut source)
            y = _coconut.unmatched  #375 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #374 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #374 (line in Coconut source)
        if not (_coconut_match_args_len == 2):  #374 (line in Coconut source)
            raise _coconut_FunctionMatchError('def stays_right((_, x), (_, y))', _coconut_match_args, _coconut_match_kwargs)  #374 (line in Coconut source)
        _coconut_match_temp_36 = _coconut_match_args[0]  #374 (line in Coconut source)
        _coconut_match_temp_37 = _coconut_match_args[1]  #374 (line in Coconut source)
        if not (((_coconut.isinstance(_coconut_match_temp_36, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_36, _coconut.list) or _coconut.isinstance(_coconut_match_temp_36, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_36, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_36) == 2)):  #374 (line in Coconut source)
            raise _coconut_FunctionMatchError('def stays_right((_, x), (_, y))', _coconut_match_args, _coconut_match_kwargs)  #374 (line in Coconut source)
        if not (((_coconut.isinstance(_coconut_match_temp_37, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_37, _coconut.list) or _coconut.isinstance(_coconut_match_temp_37, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_37, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_37) == 2)):  #374 (line in Coconut source)
            raise _coconut_FunctionMatchError('def stays_right((_, x), (_, y))', _coconut_match_args, _coconut_match_kwargs)  #374 (line in Coconut source)
        _coconut_match_set_name_x = _coconut_match_temp_36[1]  #374 (line in Coconut source)
        _coconut_match_set_name_y = _coconut_match_temp_37[1]  #374 (line in Coconut source)
        if _coconut_match_kwargs:  #374 (line in Coconut source)
            raise _coconut_FunctionMatchError('def stays_right((_, x), (_, y))', _coconut_match_args, _coconut_match_kwargs)  #374 (line in Coconut source)
        x = _coconut_match_set_name_x  #374 (line in Coconut source)
        y = _coconut_match_set_name_y  #374 (line in Coconut source)
        if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_36, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_36, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_36, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_37, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_37, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_37, _coconut.str_like_types)):  #374 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def stays_right((_, x), (_, y))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #374 (line in Coconut source)

        return (y == Left(0) or not ((isinstance)(x, Right) and (isinstance)(y, Left)))  #375 (line in Coconut source)

    if TYPE_CHECKING:  #374 (line in Coconut source)
        @_coconut_match_signature(stays_right)  # type: ignore  #374 (line in Coconut source)
        def stays_right(_coconut_match_arg_0: _coconut.typing.Any, _coconut_match_arg_1: _coconut.typing.Any, /): ...  #374 (line in Coconut source)


    @_coconut_match_params('1 _coconut_match_arg_0')  #378 (line in Coconut source)
    def fails(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  # pyright: ignore[reportRedeclaration]  #378 (line in Coconut source)
        if TYPE_CHECKING:  #378 (line in Coconut source)
            _coconut_match_set_name_x = _coconut.unmatched  #378 (line in Coconut source)
            _coconut_match_set_name_y = _coconut.unmatched  #378 (line in Coconut source)
            x = _coconut.unmatched  #379 (line in Coconut source)
            y = _coconut.unmatched  #379 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #379 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #378 (line in Coconut source)
        if not (_coconut_match_args_len == 1):  #378 (line in Coconut source)
            raise _coconut_FunctionMatchError('def fails((x, y))', _coconut_match_args, _coconut_match_kwargs)  #378 (line in Coconut source)
        _coconut_match_temp_38 = _coconut_match_args[0]  #378 (line in Coconut source)
        if not (((_coconut.isinstance(_coconut_match_temp_38, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_38, _coconut.list) or _coconut.isinstance(_coconut_match_temp_38, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_38, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_38) == 2)):  #378 (line in Coconut source)
            raise _coconut_FunctionMatchError('def fails((x, y))', _coconut_match_args, _coconut_match_kwargs)  #378 (line in Coconut source)
        _coconut_match_set_name_x = _coconut_match_temp_38[0]  #378 (line in Coconut source)
        _coconut_match_set_name_y = _coconut_match_temp_38[1]  #378 (line in Coconut source)
        if _coconut_match_kwargs:  #378 (line in Coconut source)
            raise _coconut_FunctionMatchError('def fails((x, y))', _coconut_match_args, _coconut_match_kwargs)  #378 (line in Coconut source)
        x = _coconut_match_set_name_x  #378 (line in Coconut source)
        y = _coconut_match_set_name_y  #378 (line in Coconut source)
        if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_38, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_38, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_38, _coconut.str_like_types)):  #378 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def fails((x, y))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #378 (line in Coconut source)

        return (x < 10 or y.x > x if (isinstance)(y, Right) else x < 1 or y.x < x)  #379 (line in Coconut source)

    if TYPE_CHECKING:  #378 (line in Coconut source)
        @_coconut_match_signature(fails)  # type: ignore  #378 (line in Coconut source)
        def fails(_coconut_match_arg_0: _coconut.typing.Any, /): ...  #378 (line in Coconut source)


    check(Falsify.testShrinking(  #382 (line in Coconut source)
        P.relatedBy("staysRight", stays_right), failing_if(fails, gen_pair(if_both))))  #383 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_selective)  #365 (line in Coconut source)


@_coconut_tco  #387 (line in Coconut source)
def biased_tree(if_: IfThenElse, depth: int) -> Gen.Gen[T.Any]:  #387 (line in Coconut source)
    if depth == 0:  #388 (line in Coconut source)
        return _coconut_tail_call_of(Gen.inRange)(Range.constant(Leaf()))  #388 (line in Coconut source)
    return _coconut_tail_call_of((Gen.bindWithoutShortcut))(Gen.prim,  #388 (line in Coconut source)
        (lambda x: if_(  #389 (line in Coconut source)
            Gen.prim.__fmap__((_coconut_complex_partial(_coconut.operator.eq, {1: 0}, 2, ()))),  #390 (line in Coconut source)
            biased_tree(if_, depth - 1).__fmap__(_coconut_complex_partial(Branch, {0: x, 2: Leaf()}, 3, ())),  #391 (line in Coconut source)
            biased_tree(if_, depth - 1).__fmap__(_coconut_complex_partial(Branch, {0: x, 1: Leaf()}, 3, ())))))  #392 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(biased_tree)  #387 (line in Coconut source)


if TYPE_CHECKING:  #397 (line in Coconut source)
    @_coconut_tco  #397 (line in Coconut source)
    def is_biased(t: Tree[T.Any]) -> bool:  #397 (line in Coconut source)

        _coconut_case_fields_8 = _coconut_match_fields(None, Leaf, 'Leaf', 0)  # type: _coconut_matched_fields  #399 (line in Coconut source)
        _coconut_case_fields_9 = _coconut_match_fields(None, Branch, 'Branch', 3)  # type: _coconut_matched_fields  #400 (line in Coconut source)
        _coconut_case_fields_10 = _coconut_match_fields(None, Leaf, 'Leaf', 0)  # type: _coconut_matched_fields  #400 (line in Coconut source)
        _coconut_case_fields_11 = _coconut_match_fields(None, Branch, 'Branch', 3)  # type: _coconut_matched_fields  #401 (line in Coconut source)
        _coconut_case_fields_12 = _coconut_match_fields(None, Leaf, 'Leaf', 0)  # type: _coconut_matched_fields  #401 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(Leaf, _coconut.typing.cast(Leaf, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #399 (line in Coconut source)
        if _coconut.is_instance(t, _coconut_case_instance_0):  #399 (line in Coconut source)
            return True  #399 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(Leaf, _coconut.typing.cast(Leaf, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #400 (line in Coconut source)
        if _coconut.isinstance(t, Branch) and _coconut.bool():  #400 (line in Coconut source)
            _coconut_case_item_1 = _coconut.data_fields_tuple(_coconut.fields_of(Branch)(t))[1]  #400 (line in Coconut source)
            assert _coconut.is_instance(_coconut_case_item_1, _coconut_case_instance_1)  #400 (line in Coconut source)
            _coconut_case_t_0 = _coconut.data_fields_tuple(_coconut.fields_of(Branch)(t))[2]  #400 (line in Coconut source)
            return is_biased(_coconut_case_t_0)  #400 (line in Coconut source)
        _coconut_case_instance_2 = _coconut.instance_of(Leaf, _coconut.typing.cast(Leaf, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #401 (line in Coconut source)
        if _coconut.isinstance(t, Branch) and _coconut.bool():  #401 (line in Coconut source)
            _coconut_case_t_1 = _coconut_sentinel  #401 (line in Coconut source)
            _coconut_case_item_2 = _coconut.data_fields_tuple(_coconut.fields_of(Branch)(t))[2]  #401 (line in Coconut source)
            assert _coconut.is_instance(_coconut_case_item_2, _coconut_case_instance_2)  #401 (line in Coconut source)
            return is_biased(_coconut_case_t_1)  #401 (line in Coconut source)
        return False  #402 (line in Coconut source)


else:  #397 (line in Coconut source)
    @_coconut_tco  #397 (line in Coconut source)
    @_coconut_match_params('1 t', {"t": 'Tree[T.Any]', "return": 'bool'})  #397 (line in Coconut source)
    def is_biased(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #397 (line in Coconut source)

        while True:  #397 (line in Coconut source)
            _coconut_match_check_2 = False  # type: _coconut.bool  #397 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #397 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #397 (line in Coconut source)
            if not TYPE_CHECKING:  #397 (line in Coconut source)
                _coconut_match_temp_39 = _coconut_sentinel  #397 (line in Coconut source)
            if not _coconut_match_check_2:  #399 (line in Coconut source)
                if _coconut_match_args_len == 1:  #399 (line in Coconut source)
                    _coconut_match_temp_40 = _coconut_match_args[0]  #399 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_40, Leaf if TYPE_CHECKING or _coconut_type(Leaf) is _coconut_type else _coconut_checkable(Leaf)):  #399 (line in Coconut source)
                        _coconut_match_temp_41 = _coconut_match_fields(_coconut_match_temp_40, Leaf, 'Leaf', 0)  # type: _coconut_matched_fields  #399 (line in Coconut source)
                        if _coconut_match_temp_41 is not None:  #399 (line in Coconut source)
                            if not _coconut_match_kwargs:  #399 (line in Coconut source)
                                _coconut_match_check_2 = True  #399 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_41 is None:  #399 (line in Coconut source)
                            _coconut_match_check_2 = None  #399 (line in Coconut source)
                            _coconut_match_left_out_2 = (_coconut_match_temp_40, Leaf, 'Leaf', 0, ())  #399 (line in Coconut source)
                if _coconut_match_check_2:  #399 (line in Coconut source)

                    return True  #399 (line in Coconut source)

            if not _coconut_match_check_2:  #400 (line in Coconut source)
                if not TYPE_CHECKING:  #400 (line in Coconut source)
                    _coconut_case_fact_2 = (_coconut.isinstance(_coconut_match_args[0], Branch if TYPE_CHECKING or _coconut_type(Branch) is _coconut_type else _coconut_checkable(Branch))) if _coconut_match_args_len == 1 else False  #400 (line in Coconut source)
                if TYPE_CHECKING or _coconut_case_fact_2:  #400 (line in Coconut source)
                    if _coconut_match_args_len == 1:  #400 (line in Coconut source)
                        _coconut_match_temp_42 = _coconut_match_args[0]  #400 (line in Coconut source)
                        if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_42, Branch if TYPE_CHECKING or _coconut_type(Branch) is _coconut_type else _coconut_checkable(Branch))):  #400 (line in Coconut source)
                            _coconut_match_temp_39 = _coconut_match_fields(_coconut_match_temp_42, Branch, 'Branch', 3)  # type: _coconut_matched_fields  #400 (line in Coconut source)
                            if _coconut_match_temp_39 is not None:  #400 (line in Coconut source)
                                _coconut_match_temp_43 = _coconut_match_temp_39[1]  #400 (line in Coconut source)
                                _coconut_match_set_name_t = _coconut_match_temp_39[2]  #400 (line in Coconut source)
                                if _coconut.isinstance(_coconut_match_temp_43, Leaf if TYPE_CHECKING or _coconut_type(Leaf) is _coconut_type else _coconut_checkable(Leaf)):  #400 (line in Coconut source)
                                    _coconut_match_temp_44 = _coconut_match_fields(_coconut_match_temp_43, Leaf, 'Leaf', 0)  # type: _coconut_matched_fields  #400 (line in Coconut source)
                                    if _coconut_match_temp_44 is not None:  #400 (line in Coconut source)
                                        if not _coconut_match_kwargs:  #400 (line in Coconut source)
                                            _coconut_match_check_2 = True  #400 (line in Coconut source)
                                    elif not TYPE_CHECKING and _coconut_match_temp_44 is None:  #400 (line in Coconut source)
                                        _coconut_match_check_2 = None  #400 (line in Coconut source)
                                        _coconut_match_left_out_2 = (_coconut_match_temp_43, Leaf, 'Leaf', 0, ())  #400 (line in Coconut source)
                            elif not TYPE_CHECKING and _coconut_match_temp_39 is None:  #400 (line in Coconut source)
                                _coconut_match_check_2 = None  #400 (line in Coconut source)
                                _coconut_match_left_out_2 = (_coconut_match_temp_42, Branch, 'Branch', 3, ())  #400 (line in Coconut source)
                    if _coconut_match_check_2:  #400 (line in Coconut source)
                        t = _coconut_match_set_name_t  #400 (line in Coconut source)

                        try:  #400 (line in Coconut source)
                            _coconut_tre_check_0 = is_biased is _coconut_recursive_func_0  #400 (line in Coconut source)
                        except _coconut.NameError:  #400 (line in Coconut source)
                            _coconut_tre_check_0 = False  #400 (line in Coconut source)
                        if not TYPE_CHECKING and _coconut_tre_check_0:  #400 (line in Coconut source)
                            (_coconut_match_args, _coconut_match_kwargs,) = (t,), {}  #400 (line in Coconut source)
                            continue  #400 (line in Coconut source)
                        else:  #400 (line in Coconut source)
                            return _coconut_tail_call_of(is_biased)(t)  #400 (line in Coconut source)


            if not _coconut_match_check_2:  #401 (line in Coconut source)
                if TYPE_CHECKING or _coconut_case_fact_2:  #401 (line in Coconut source)
                    if _coconut_match_args_len == 1:  #401 (line in Coconut source)
                        _coconut_match_temp_45 = _coconut_match_args[0]  #401 (line in Coconut source)
                        if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_45, Branch if TYPE_CHECKING or _coconut_type(Branch) is _coconut_type else _coconut_checkable(Branch))):  #401 (line in Coconut source)
                            _coconut_match_temp_46 = _coconut_match_fields(_coconut_match_temp_45, Branch, 'Branch', 3) if TYPE_CHECKING or _coconut_match_temp_39 is not _coconut_match_temp_45 else _coconut_match_temp_45  # type: _coconut_matched_fields  #401 (line in Coconut source)
                            if _coconut_match_temp_46 is not None:  #401 (line in Coconut source)
                                _coconut_match_set_name_t = _coconut_match_temp_46[1]  #401 (line in Coconut source)
                                _coconut_match_temp_47 = _coconut_match_temp_46[2]  #401 (line in Coconut source)
                                if _coconut.isinstance(_coconut_match_temp_47, Leaf if TYPE_CHECKING or _coconut_type(Leaf) is _coconut_type else _coconut_checkable(Leaf)):  #401 (line in Coconut source)
                                    _coconut_match_temp_48 = _coconut_match_fields(_coconut_match_temp_47, Leaf, 'Leaf', 0)  # type: _coconut_matched_fields  #401 (line in Coconut source)
                                    if _coconut_match_temp_48 is not None:  #401 (line in Coconut source)
                                        if not _coconut_match_kwargs:  #401 (line in Coconut source)
                                            _coconut_match_check_2 = True  #401 (line in Coconut source)
                                    elif not TYPE_CHECKING and _coconut_match_temp_48 is None:  #401 (line in Coconut source)
                                        _coconut_match_check_2 = None  #401 (line in Coconut source)
                                        _coconut_match_left_out_2 = (_coconut_match_temp_47, Leaf, 'Leaf', 0, ())  #401 (line in Coconut source)
                            elif not TYPE_CHECKING and _coconut_match_temp_46 is None:  #401 (line in Coconut source)
                                _coconut_match_check_2 = None  #401 (line in Coconut source)
                                _coconut_match_left_out_2 = (_coconut_match_temp_45, Branch, 'Branch', 3, ())  #401 (line in Coconut source)
                    if _coconut_match_check_2:  #401 (line in Coconut source)
                        t = _coconut_match_set_name_t  #401 (line in Coconut source)

                        try:  #401 (line in Coconut source)
                            _coconut_tre_check_0 = is_biased is _coconut_recursive_func_0  #401 (line in Coconut source)
                        except _coconut.NameError:  #401 (line in Coconut source)
                            _coconut_tre_check_0 = False  #401 (line in Coconut source)
                        if not TYPE_CHECKING and _coconut_tre_check_0:  #401 (line in Coconut source)
                            (_coconut_match_args, _coconut_match_kwargs,) = (t,), {}  #401 (line in Coconut source)
                            continue  #401 (line in Coconut source)
                        else:  #401 (line in Coconut source)
                            return _coconut_tail_call_of(is_biased)(t)  #401 (line in Coconut source)


            if not _coconut_match_check_2:  #402 (line in Coconut source)
                if _coconut_match_args_len == 1:  #402 (line in Coconut source)
                    if not _coconut_match_kwargs:  #402 (line in Coconut source)
                        _coconut_match_check_2 = True  #402 (line in Coconut source)
                if _coconut_match_check_2:  #402 (line in Coconut source)

                    return False  #402 (line in Coconut source)



            if not _coconut_match_check_2:  #397 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def is_biased', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_2 is None and _coconut_match_left_out_2)  #397 (line in Coconut source)
            return None  #397 (line in Coconut source)

    _coconut_recursive_func_0 = is_biased  #397 (line in Coconut source)



@pytest.mark.parametrize("depth", [5, 10])  #405 (line in Coconut source)
@_coconut_lazy_annotated  #406 (line in Coconut source)
def test_selective_tree(depth: int) -> None:  #406 (line in Coconut source)
    """Only shrinks the branches that are there, which would otherwise take 2^depth steps."""  #407 (line in Coconut source)
    history = unIO(Interactive.shrink_(Just, biased_tree(ifS, depth)))  #408 (line in Coconut source)
    assert maybe(False, lambda ts: all(map(is_biased, ts)), history)  #409 (line in Coconut source)



def test_capture_local_tree() -> None:  #412 (line in Coconut source)
    check(Falsify.testShrinkingOfGen(P.fail("Fail"), Gen.captureLocalTree))  #413 (line in Coconut source)
    check(Falsify.testShrinkingOfGen(  #414 (line in Coconut source)
        P.fail("Fail"), liftA2((_coconut_comma_op), Gen.captureLocalTree, Gen.captureLocalTree)))  #415 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_capture_local_tree)  #412 (line in Coconut source)


def test_perturb() -> None:  #419 (line in Coconut source)
    by_number = [  #420 (line in Coconut source)
        Interactive.sampleUsing(_seed, Gen.perturb(n, Gen.prim)) for n in range(-50, 50)]  #421 (line in Coconut source)
    assert len(set(by_number)) == 100  #423 (line in Coconut source)
    if TYPE_CHECKING:  #424 (line in Coconut source)
        _coconut_lambda_6 = (lambda _coconut_lambda_arg_0: ([(odd(y)) for [_coconut_wildcard, y] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #426 (line in Coconut source)
    else:  #424 (line in Coconut source)
        @_coconut_tco  #424 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #424 (line in Coconut source)
        def _coconut_lambda_6(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #424 (line in Coconut source)
            if TYPE_CHECKING:  #424 (line in Coconut source)
                _coconut_match_set_name_y = _coconut.unmatched  #424 (line in Coconut source)
                y = _coconut.unmatched  #426 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #426 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #424 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #424 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((_, y))', _coconut_match_args, _coconut_match_kwargs)  #424 (line in Coconut source)
            _coconut_match_temp_49 = _coconut_match_args[0]  #424 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_49, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_49, _coconut.list) or _coconut.isinstance(_coconut_match_temp_49, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_49, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_49) == 2)):  #424 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((_, y))', _coconut_match_args, _coconut_match_kwargs)  #424 (line in Coconut source)
            _coconut_match_set_name_y = _coconut_match_temp_49[1]  #424 (line in Coconut source)
            if _coconut_match_kwargs:  #424 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((_, y))', _coconut_match_args, _coconut_match_kwargs)  #424 (line in Coconut source)
            y = _coconut_match_set_name_y  #424 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_49, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_49, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_49, _coconut.str_like_types)):  #424 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((_, y))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #424 (line in Coconut source)
            return _coconut_tail_call_of(odd)(y)  #426 (line in Coconut source)

    check(minimum(  #424 (line in Coconut source)
        P.expect((0, 1)),  #425 (line in Coconut source)
        (((lambda _coconut_lambda_arg_0: ([(odd(y)) for [_coconut_wildcard, y] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_6)),  #426 (line in Coconut source)
        Gen.bindIntegral(Gen.exhaustive(5), lambda n: Gen.exhaustive(9).__fmap__(_coconut_partial((_coconut_comma_op), n)))))  #427 (line in Coconut source)


# Infinite values:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_perturb)  #419 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #434 (line in Coconut source)
if TYPE_CHECKING:  #434 (line in Coconut source)
    class _coconut_data_fields_Stream(_coconut.typing.Tuple['_coconut_typevar_A_1', '_coconut.typing.Callable[[], Stream[_coconut_typevar_A_1]]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_1]):  #434 (line in Coconut source)
        __match_args__ = ('head', 'tail')  #434 (line in Coconut source)
        def __new__(cls, head: '_coconut_typevar_A_1', tail: '_coconut.typing.Callable[[], Stream[_coconut_typevar_A_1]]'):  #434 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #434 (line in Coconut source)
        @_coconut.property  #434 (line in Coconut source)
        def head(self) -> '_coconut_typevar_A_1':  #434 (line in Coconut source)
            raise _coconut.NotImplementedError()  #434 (line in Coconut source)
        @_coconut.property  #434 (line in Coconut source)
        def tail(self) -> '_coconut.typing.Callable[[], Stream[_coconut_typevar_A_1]]':  #434 (line in Coconut source)
            raise _coconut.NotImplementedError()  #434 (line in Coconut source)
else:  #434 (line in Coconut source)
    class _coconut_data_fields_Stream(_coconut.NamedTuple("Stream", [("head", '_coconut_typevar_A_1'), ("tail", '_coconut.typing.Callable[[], Stream[_coconut_typevar_A_1]]')]), _coconut.typing.Generic[_coconut_typevar_A_1]):  #434 (line in Coconut source)
        __slots__ = ()  #434 (line in Coconut source)
class Stream(_coconut_data_fields_Stream[_coconut_typevar_A_1], _coconut.typing.Generic[_coconut_typevar_A_1]):  #434 (line in Coconut source)
    __slots__ = ()  #434 (line in Coconut source)
    _coconut_is_data = True  #434 (line in Coconut source)
    __match_args__ = ('head', 'tail')  #434 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #434 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #434 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #434 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #434 (line in Coconut source)
    def __eq__(self, other):  #434 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #434 (line in Coconut source)
    def __hash__(self):  #434 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #434 (line in Coconut source)
    if not TYPE_CHECKING:  #434 (line in Coconut source)
        head: _coconut_typevar_A_1  #434 (line in Coconut source)
        tail: _coconut.typing.Callable[[], Stream[_coconut_typevar_A_1]]  #434 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #434 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #434 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #434 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #434 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #434 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #434 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (head, tail,) = _coconut.data_field_getters(2)  #434 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #434 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('head', 'tail'))  #434 (line in Coconut source)


@do  #437 (line in Coconut source)
@_coconut_lazy_annotated  #438 (line in Coconut source)
async def gen_stream() -> Gen.Gen[Stream[int]]:  #438 (line in Coconut source)
    x = await Gen.exhaustive(10)  #439 (line in Coconut source)
    xs = await Gen.lazily(gen_stream())  #440 (line in Coconut source)
    return pure(Stream(x, xs))  #441 (line in Coconut source)



def prefix(s: Stream[int], n: int) -> T.List[int]:  #444 (line in Coconut source)
    if TYPE_CHECKING:  #445 (line in Coconut source)
        _coconut_lambda_7 = (lambda _coconut_lambda_arg_0: ([((s.head, (s.tail(), k - 1)) if k > 0 else None) for [s, k] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #446 (line in Coconut source)
    else:  #445 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #445 (line in Coconut source)
        def _coconut_lambda_7(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #445 (line in Coconut source)
            if TYPE_CHECKING:  #445 (line in Coconut source)
                _coconut_match_set_name_s = _coconut.unmatched  #445 (line in Coconut source)
                _coconut_match_set_name_k = _coconut.unmatched  #445 (line in Coconut source)
                s = _coconut.unmatched  #446 (line in Coconut source)
                k = _coconut.unmatched  #446 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #446 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #445 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #445 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((s, k))', _coconut_match_args, _coconut_match_kwargs)  #445 (line in Coconut source)
            _coconut_match_temp_50 = _coconut_match_args[0]  #445 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_50, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_50, _coconut.list) or _coconut.isinstance(_coconut_match_temp_50, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_50, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_50) == 2)):  #445 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((s, k))', _coconut_match_args, _coconut_match_kwargs)  #445 (line in Coconut source)
            _coconut_match_set_name_s = _coconut_match_temp_50[0]  #445 (line in Coconut source)
            _coconut_match_set_name_k = _coconut_match_temp_50[1]  #445 (line in Coconut source)
            if _coconut_match_kwargs:  #445 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((s, k))', _coconut_match_args, _coconut_match_kwargs)  #445 (line in Coconut source)
            s = _coconut_match_set_name_s  #445 (line in Coconut source)
            k = _coconut_match_set_name_k  #445 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_50, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_50, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_50, _coconut.str_like_types)):  #445 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((s, k))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #445 (line in Coconut source)
            return (s.head, (s.tail(), k - 1)) if k > 0 else None  #446 (line in Coconut source)

    return list(  #445 (line in Coconut source)
        unfold((((lambda _coconut_lambda_arg_0: ([((s.head, (s.tail(), k - 1)) if k > 0 else None) for [s, k] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_7)), (s, n)))  #446 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(prefix)  #444 (line in Coconut source)


def test_stream() -> None:  #450 (line in Coconut source)
    g = liftA2(prefix, gen_stream(), Gen.exhaustive(10))  #451 (line in Coconut source)
    check(Falsify.testShrinkingOfGen(P.pass_, g))  #452 (line in Coconut source)
    check(Falsify.testShrinkingOfGen(  #453 (line in Coconut source)
        P.on(P.ge, P.fn("length", len))  #454 (line in Coconut source)
        + P.relatedBy("elemsRelated", lambda xs, ys: all(map((_coconut.operator.ge), xs, ys))),  #455 (line in Coconut source)
        g))  #456 (line in Coconut source)
    check(minimum(P.expect([0, 0]), lambda xs: not pairwise_all((_coconut.operator.lt), xs), g))  #458 (line in Coconut source)


# Shrink trees:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_stream)  #450 (line in Coconut source)


def test_shrink_tree_with_context() -> None:  #464 (line in Coconut source)
    def shrinker(s):  #465 (line in Coconut source)
        return (range(3) if (isinstance)(s, NotShrunk)  #466 (line in Coconut source)
            else () if s.sample == 0  #467 (line in Coconut source)
            else (0,) if s.sample == 1  #468 (line in Coconut source)
            else (0, s.sample - 1))  #469 (line in Coconut source)


    @_coconut_tco  #472 (line in Coconut source)
    def sampled(shrink):  #472 (line in Coconut source)
        return _coconut_tail_call_of(as_lists)(Interactive.sampleUsing(  #472 (line in Coconut source)
            _seed, Gen.toShrinkTreeWithContext(True, lambda _: Gen.primWith(shrink))))  #473 (line in Coconut source)


    def as_lists(t):  #476 (line in Coconut source)
        return (t.value[0],  #477 (line in Coconut source)
            t.value[1].sample if (isinstance)(t.value[1], Shrunk) else None,  #478 (line in Coconut source)
            [as_lists(x) for x in t.shrinks()])  #479 (line in Coconut source)


    def zero(k):  #482 (line in Coconut source)
        return (Shrinking(k), 0, [(Final(k + 1), 0, []),])  #482 (line in Coconut source)


    assert sampled(const(())) == (Initial(), None, [(Final(0), None, []),])  #484 (line in Coconut source)
    assert sampled(shrinker) == (Initial(), None, [  #485 (line in Coconut source)
        zero(0),  #486 (line in Coconut source)
        (Shrinking(0), 1, [zero(1),]),  #487 (line in Coconut source)
        (Shrinking(0), 2, [zero(1), (Shrinking(1), 1, [zero(2),])])])  #488 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_shrink_tree_with_context)  #464 (line in Coconut source)


def test_shrink_tree_paths() -> None:  #492 (line in Coconut source)
    letters = ShrinkTrees.unfold(  #493 (line in Coconut source)
        "", lambda xs: (c + xs for c in "abcdefghijklmnopqrstuvwxyz"))  #494 (line in Coconut source)
    check(tests=30, prop=minimum(  #496 (line in Coconut source)
        P.expect(["", "a", "aa"]),  #497 (line in Coconut source)
        lambda xs: len(xs) >= 3,  #498 (line in Coconut source)
        Gen.pathAny(letters).__fmap__(toList)))  #499 (line in Coconut source)
    percent = Gen.prim.__fmap__((_coconut_complex_partial(_coconut.operator.mod, {1: 100}, 2, ())))  #501 (line in Coconut source)
    check(tests=30, prop=minimum(  #502 (line in Coconut source)
        P.satisfies("expected", lambda xs: len(xs) >= 2 and xs[-1] >= xs[-2]),  #503 (line in Coconut source)
        lambda xs: not pairwise_all((_coconut.operator.gt), xs),  #504 (line in Coconut source)
        Gen.toShrinkTree(percent).__bind__(Gen.pathAny).__fmap__(toList)))  #505 (line in Coconut source)
    drawn = show(  #507 (line in Coconut source)
        ShrinkTree(1, lambda: [ShrinkTree(0), ShrinkTree(2, lambda: [ShrinkTree(3),])]))  #508 (line in Coconut source)
    assert drawn.split("\n") == ["1", "|", "+- 0", "|", "`- 2", "   |", "   `- 3", ""]  #510 (line in Coconut source)


# Compound generators:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_shrink_tree_paths)  #492 (line in Coconut source)


small = Gen.int(Range.inclusive((0, 1)))  #516 (line in Coconut source)


def test_list() -> None:  #519 (line in Coconut source)
    shorter = Gen.list(Range.inclusive((10, 20)), small)  #520 (line in Coconut source)
    longer = Gen.list(Range.inclusive((10, 0)), small)  #521 (line in Coconut source)
    of_length = lambda n: (P.dot)(P.expect(n), P.fn("length", len))  #522 (line in Coconut source)
    check(Falsify.testShrinkingOfGen(P.on(P.ge, P.fn("length", len)), shorter))  #523 (line in Coconut source)
    check(tests=10, prop=minimum(of_length(10), is_decreasing, shorter))  #524 (line in Coconut source)
    check(Falsify.testShrinkingOfGen(P.on(P.le, P.fn("length", len)), longer))  #525 (line in Coconut source)
    check(tests=10, prop=minimum(of_length(10), is_decreasing, longer))  #526 (line in Coconut source)
    check(tests=10, prop=minimum(  #527 (line in Coconut source)
        of_length(5), is_decreasing, Gen.list(Range.withOrigin((0, 10), 5), small)))  #528 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_list)  #519 (line in Coconut source)


def test_filtered_list() -> None:  #532 (line in Coconut source)
    evens = Gen.list(  #533 (line in Coconut source)
        Range.inclusive((10, 20)), Gen.int(Range.withOrigin((0, 10), 5))  #534 (line in Coconut source)
        ).__fmap__(lambda xs: [x for x in xs if even(x)])  #535 (line in Coconut source)
    check_fails(Falsify.testShrinkingOfGen(P.on(P.ge, P.fn("length", len)), evens))  #536 (line in Coconut source)
    check(  #537 (line in Coconut source)
        tests=10, prop=minimum(P.elem(expected=[[6, 4], [8, 6]]), is_decreasing, evens))  #538 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_filtered_list)  #532 (line in Coconut source)


def test_long_list() -> None:  #542 (line in Coconut source)
    g = Gen.list(Range.constant(3000), Gen.prim)  #543 (line in Coconut source)
    assert len(unIO(Interactive.sample(g))) == 3000  #544 (line in Coconut source)
    assert len(unIO(Interactive.sample(replicateM(3000, Gen.prim)))) == 3000  #545 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_long_list)  #542 (line in Coconut source)


def test_marked() -> None:  #548 (line in Coconut source)
    def kept(x):  #549 (line in Coconut source)
        return (isinstance)(x, Just)  #549 (line in Coconut source)

    marked = traverse(  #550 (line in Coconut source)
        (lambda i: Gen.mark(Gen.int(Range.inclusive((0, 20))).__fmap__(_coconut_partial((_coconut_comma_op), i)))),  #551 (line in Coconut source)
        list(range(10))  #552 (line in Coconut source)
        ).__bind__(selectAllKept).__fmap__(lambda xs: [x.x for x in xs if kept(x)])  #553 (line in Coconut source)
    check(Falsify.testShrinkingOfGen(  #554 (line in Coconut source)
        P.relatedBy("shrunk", lambda xs, ys: all((dict(xs).get(k, -1) >= v for k, v in ys))),  #555 (line in Coconut source)
        marked))  #556 (line in Coconut source)
    if TYPE_CHECKING:  #558 (line in Coconut source)
        _coconut_lambda_8 = (lambda _coconut_lambda_arg_0: ([(i < j and {x, y} == {0, 1}) for [_coconut_lambda_arg_0_0, _coconut_lambda_arg_0_1] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ()) for [i,  #559 (line in Coconut source)
            x] in ((_coconut_lambda_arg_0_0,) if _coconut.isinstance(_coconut_lambda_arg_0_0, _coconut.abc.Iterable) else ()) for [j, y] in ((_coconut_lambda_arg_0_1,) if _coconut.isinstance(_coconut_lambda_arg_0_1, _coconut.abc.Iterable) else ())][0]))  #560 (line in Coconut source)
    else:  #558 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #558 (line in Coconut source)
        def _coconut_lambda_8(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #558 (line in Coconut source)
            if TYPE_CHECKING:  #558 (line in Coconut source)
                _coconut_match_set_name_i = _coconut.unmatched  #558 (line in Coconut source)
                _coconut_match_set_name_x = _coconut.unmatched  #558 (line in Coconut source)
                _coconut_match_set_name_j = _coconut.unmatched  #558 (line in Coconut source)
                _coconut_match_set_name_y = _coconut.unmatched  #558 (line in Coconut source)
                i = _coconut.unmatched  #559 (line in Coconut source)
                x = _coconut.unmatched  #559 (line in Coconut source)
                j = _coconut.unmatched  #559 (line in Coconut source)
                y = _coconut.unmatched  #559 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #558 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #558 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #558 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ([(i, x), (j, y)])', _coconut_match_args, _coconut_match_kwargs)  #558 (line in Coconut source)
            _coconut_match_temp_51 = _coconut_match_args[0]  #558 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_51, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_51, _coconut.list) or _coconut.isinstance(_coconut_match_temp_51, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_51, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_51) == 2)):  #558 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ([(i, x), (j, y)])', _coconut_match_args, _coconut_match_kwargs)  #558 (line in Coconut source)
            _coconut_match_temp_52 = _coconut_match_temp_51[0]  #558 (line in Coconut source)
            _coconut_match_temp_53 = _coconut_match_temp_51[1]  #558 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_52, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_52, _coconut.list) or _coconut.isinstance(_coconut_match_temp_52, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_52, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_52) == 2) and ((_coconut.isinstance(_coconut_match_temp_53, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_53, _coconut.list) or _coconut.isinstance(_coconut_match_temp_53, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_53, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_53) == 2)):  #558 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ([(i, x), (j, y)])', _coconut_match_args, _coconut_match_kwargs)  #558 (line in Coconut source)
            _coconut_match_set_name_i = _coconut_match_temp_52[0]  #558 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_match_temp_52[1]  #558 (line in Coconut source)
            _coconut_match_set_name_j = _coconut_match_temp_53[0]  #558 (line in Coconut source)
            _coconut_match_set_name_y = _coconut_match_temp_53[1]  #558 (line in Coconut source)
            if _coconut_match_kwargs:  #558 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ([(i, x), (j, y)])', _coconut_match_args, _coconut_match_kwargs)  #558 (line in Coconut source)
            i = _coconut_match_set_name_i  #558 (line in Coconut source)
            x = _coconut_match_set_name_x  #558 (line in Coconut source)
            j = _coconut_match_set_name_j  #558 (line in Coconut source)
            y = _coconut_match_set_name_y  #558 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_51, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_51, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_51, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_52, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_52, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_52, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_53, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_53, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_53, _coconut.str_like_types)):  #558 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ([(i, x), (j, y)])\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #558 (line in Coconut source)
            return i < j and {x, y} == {0, 1}  #559 (line in Coconut source)

    def _coconut_lambda_builder_0(_coconut_lambda_locals_0, _coconut_lambda_refs_0):  #558 (line in Coconut source)
        if TYPE_CHECKING:  #558 (line in Coconut source)
            xs = _coconut.typing.cast(_coconut.typing.Any, None)  #560 (line in Coconut source)
        else:  #558 (line in Coconut source)
            try: xs = _coconut_lambda_locals_0['xs'] if 'xs' in _coconut_lambda_locals_0 else _coconut_lambda_refs_0()[0]()  #558 (line in Coconut source)
            except _coconut.NameError: pass  #558 (line in Coconut source)
        if TYPE_CHECKING:  #558 (line in Coconut source)
            _coconut_lambda_9 = (lambda _coconut_lambda_arg_0, _coconut_lambda_arg_1: ([(x == y) for [_coconut_wildcard, x] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ()) for [_coconut_wildcard, y] in ((_coconut_lambda_arg_1,) if _coconut.isinstance(_coconut_lambda_arg_1, _coconut.abc.Iterable) else ())][0]))  #560 (line in Coconut source)
        else:  #558 (line in Coconut source)
            @_coconut_match_params('2 _coconut_match_arg_0, _coconut_match_arg_1')  #558 (line in Coconut source)
            def _coconut_lambda_9(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #558 (line in Coconut source)
                if TYPE_CHECKING:  #558 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut.unmatched  #558 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut.unmatched  #558 (line in Coconut source)
                    x = _coconut.unmatched  #558 (line in Coconut source)
                    y = _coconut.unmatched  #558 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #558 (line in Coconut source)

                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #558 (line in Coconut source)
                if not (_coconut_match_args_len == 2):  #558 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((_, x), (_, y))', _coconut_match_args, _coconut_match_kwargs)  #558 (line in Coconut source)
                _coconut_match_temp_54 = _coconut_match_args[0]  #558 (line in Coconut source)
                _coconut_match_temp_55 = _coconut_match_args[1]  #558 (line in Coconut source)
                if not (((_coconut.isinstance(_coconut_match_temp_54, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_54, _coconut.list) or _coconut.isinstance(_coconut_match_temp_54, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_54, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_54) == 2)):  #558 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((_, x), (_, y))', _coconut_match_args, _coconut_match_kwargs)  #558 (line in Coconut source)
                if not (((_coconut.isinstance(_coconut_match_temp_55, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_55, _coconut.list) or _coconut.isinstance(_coconut_match_temp_55, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_55, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_55) == 2)):  #558 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((_, x), (_, y))', _coconut_match_args, _coconut_match_kwargs)  #558 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_54[1]  #558 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_match_temp_55[1]  #558 (line in Coconut source)
                if _coconut_match_kwargs:  #558 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((_, x), (_, y))', _coconut_match_args, _coconut_match_kwargs)  #558 (line in Coconut source)
                x = _coconut_match_set_name_x  #558 (line in Coconut source)
                y = _coconut_match_set_name_y  #558 (line in Coconut source)
                if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_54, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_54, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_54, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_55, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_55, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_55, _coconut.str_like_types)):  #558 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((_, x), (_, y))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #558 (line in Coconut source)
                return x == y  #560 (line in Coconut source)

        return _coconut_lambda_9  #558 (line in Coconut source)
    check(tests=30, prop=minimum(  #558 (line in Coconut source)
        P.satisfies("expected", ((lambda _coconut_lambda_arg_0: ([(i < j and {x, y} == {0, 1}) for [_coconut_lambda_arg_0_0, _coconut_lambda_arg_0_1] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ()) for [i, x] in ((_coconut_lambda_arg_0_0,) if _coconut.isinstance(_coconut_lambda_arg_0_0, _coconut.abc.Iterable) else ()) for [j,  #559 (line in Coconut source)
        y] in ((_coconut_lambda_arg_0_1,) if _coconut.isinstance(_coconut_lambda_arg_0_1, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_8)), lambda xs: not pairwise_all((((lambda _coconut_lambda_arg_0, _coconut_lambda_arg_1: ([(x == y) for [_coconut_wildcard, x] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ()) for [_coconut_wildcard, y] in ((_coconut_lambda_arg_1,) if _coconut.isinstance(_coconut_lambda_arg_1, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_builder_0(_coconut.locals(), TYPE_CHECKING or (lambda: (lambda: xs, ))))), xs),  #560 (line in Coconut source)
        marked))  #561 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_marked)  #548 (line in Coconut source)


def test_marks() -> None:  #565 (line in Coconut source)
    check(minimum(P.expect(Drop()), always, Gen.mark(Gen.prim).__fmap__(((lambda _coconut_obj: _coconut_obj.getMark) if TYPE_CHECKING else _coconut.operator.attrgetter("getMark")))))  #566 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_marks)  #565 (line in Coconut source)


def test_permutation() -> None:  #569 (line in Coconut source)
    def distance(p):  #570 (line in Coconut source)
        return sum((10**i * (i - j) for i, j in p.toSwaps))  #570 (line in Coconut source)

    perm = Gen.permutation(10)  #571 (line in Coconut source)
    check(Falsify.testGen(P.satisfies("invariant", Permutation.invariant), perm))  #572 (line in Coconut source)
    check(Falsify.testShrinkingOfGen(  #573 (line in Coconut source)
        P.on(P.ge, P.fn("numSwaps", Permutation.size)) + P.on(  #574 (line in Coconut source)
            P.ge, P.fn("distance", distance)),  #575 (line in Coconut source)
        perm))  #577 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_permutation)  #569 (line in Coconut source)


@pytest.mark.parametrize("n", [0, 4, 9])  #581 (line in Coconut source)
@_coconut_lazy_annotated  #582 (line in Coconut source)
def test_permutation_minimum(n: int) -> None:  #582 (line in Coconut source)
    def suffix_is_unchanged(p):  #583 (line in Coconut source)
        _coconut_case_match_to_0 = p.toSwaps  #584 (line in Coconut source)
        _coconut_case_match_check_0 = False  # type: _coconut.bool  #585 (line in Coconut source)
        if TYPE_CHECKING:  #585 (line in Coconut source)
            _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_0,)))  #585 (line in Coconut source)
            _coconut_match_set_name_i = _coconut.unmatched  #585 (line in Coconut source)
            _coconut_match_set_name_j = _coconut.unmatched  #585 (line in Coconut source)
            i = _coconut.unmatched  #585 (line in Coconut source)
            j = _coconut.unmatched  #585 (line in Coconut source)
        if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_0) == 1):  #585 (line in Coconut source)
            _coconut_match_temp_56 = _coconut_case_match_to_0[0]  #585 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_match_temp_56, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_56, _coconut.list) or _coconut.isinstance(_coconut_match_temp_56, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_56, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_56) == 2):  #585 (line in Coconut source)
                _coconut_match_set_name_i = _coconut_match_temp_56[0]  #585 (line in Coconut source)
                _coconut_match_set_name_j = _coconut_match_temp_56[1]  #585 (line in Coconut source)
                _coconut_case_match_check_0 = True  #585 (line in Coconut source)
        if _coconut_case_match_check_0:  #585 (line in Coconut source)
            i = _coconut_match_set_name_i  #585 (line in Coconut source)
            j = _coconut_match_set_name_j  #585 (line in Coconut source)
        if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_56, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_56, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_56, _coconut.str_like_types)):  #585 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case ((i, j),)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #585 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #585 (line in Coconut source)
            return i == j + 1 and n in (i, j)  #586 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #587 (line in Coconut source)
            return False  #588 (line in Coconut source)


    check(maxRatio=1000, tests=10, prop=minimum(  #590 (line in Coconut source)
        P.satisfies("suffixIsUnchanged", suffix_is_unchanged),  #591 (line in Coconut source)
        lambda p: Permutation.apply(p, range(10))[n] != n,  #592 (line in Coconut source)
        Gen.permutation(10)))  #593 (line in Coconut source)



def test_shuffle() -> None:  #597 (line in Coconut source)
    check(Falsify.testGen(  #598 (line in Coconut source)
        (P.dot)(P.expect([1, 2, 3, 4]), P.fn("sorted", sorted)), Gen.shuffle([3, 1, 2, 4])))  #599 (line in Coconut source)
    check(minimum(P.expect([3, 1, 2]), always, Gen.shuffle([3, 1, 2])))  #601 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_shuffle)  #597 (line in Coconut source)


def test_picking() -> None:  #604 (line in Coconut source)
    check(minimum(P.expect("b"), (_coconut_complex_partial(_coconut.operator.ne, {1: "a"}, 2, ())), Gen.elem("abc")))  #605 (line in Coconut source)
    if TYPE_CHECKING:  #606 (line in Coconut source)
        _coconut_lambda_10 = (lambda _coconut_lambda_arg_0: ([([*before, x, *after] == [1, 2, 3]) for [before, x, after] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #608 (line in Coconut source)
    else:  #606 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #606 (line in Coconut source)
        def _coconut_lambda_10(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #606 (line in Coconut source)
            if TYPE_CHECKING:  #606 (line in Coconut source)
                _coconut_match_set_name_before = _coconut.unmatched  #606 (line in Coconut source)
                _coconut_match_set_name_x = _coconut.unmatched  #606 (line in Coconut source)
                _coconut_match_set_name_after = _coconut.unmatched  #606 (line in Coconut source)
                before = _coconut.unmatched  #608 (line in Coconut source)
                x = _coconut.unmatched  #608 (line in Coconut source)
                after = _coconut.unmatched  #608 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #606 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #606 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #606 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((before, x, after))', _coconut_match_args, _coconut_match_kwargs)  #606 (line in Coconut source)
            _coconut_match_temp_57 = _coconut_match_args[0]  #606 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_57, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_57, _coconut.list) or _coconut.isinstance(_coconut_match_temp_57, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_57, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_57) == 3)):  #606 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((before, x, after))', _coconut_match_args, _coconut_match_kwargs)  #606 (line in Coconut source)
            _coconut_match_set_name_before = _coconut_match_temp_57[0]  #606 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_match_temp_57[1]  #606 (line in Coconut source)
            _coconut_match_set_name_after = _coconut_match_temp_57[2]  #606 (line in Coconut source)
            if _coconut_match_kwargs:  #606 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((before, x, after))', _coconut_match_args, _coconut_match_kwargs)  #606 (line in Coconut source)
            before = _coconut_match_set_name_before  #606 (line in Coconut source)
            x = _coconut_match_set_name_x  #606 (line in Coconut source)
            after = _coconut_match_set_name_after  #606 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_57, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_57, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_57, _coconut.str_like_types)):  #606 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((before, x, after))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #606 (line in Coconut source)
            return [*before, x, *after] == [1, 2, 3]  #608 (line in Coconut source)

    check(Falsify.testGen(  #606 (line in Coconut source)
        P.satisfies(  #607 (line in Coconut source)
            "whole", ((lambda _coconut_lambda_arg_0: ([([*before, x, *after] == [1, 2, 3]) for [before, x, after] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_10)),  #608 (line in Coconut source)
        Gen.pick([1, 2, 3])))  #610 (line in Coconut source)
    _, x, _ = unIO(Interactive.sample(Gen.pickBiased(count())))  #612 (line in Coconut source)
    assert x >= 0, TYPE_CHECKING or _coconut_assert_msg('x >= 0', 'x', x)  #613 (line in Coconut source)
    assert (_coconut.isinstance)(raised(lambda: Gen.elem([])), ValueError)  #614 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_picking)  #604 (line in Coconut source)


@pytest.mark.parametrize("is_balanced, expected", [  #617 (line in Coconut source)
    (isHeightBalanced, [  #618 (line in Coconut source)
        "Branch 0 (Branch 0 Leaf (Branch 0 Leaf Leaf)) Leaf",  #619 (line in Coconut source)
        "Branch 0 Leaf (Branch 0 Leaf (Branch 0 Leaf Leaf))"]),  #620 (line in Coconut source)
    (isWeightBalanced, [  #622 (line in Coconut source)
        "Branch 0 (Branch 0 (Branch 0 Leaf Leaf) (Branch 0 Leaf Leaf)) Leaf",  #623 (line in Coconut source)
        "Branch 0 (Branch 0 Leaf (Branch 0 Leaf (Branch 0 Leaf Leaf))) Leaf",  #624 (line in Coconut source)
        "Branch 0 Leaf (Branch 0 (Branch 0 Leaf Leaf) (Branch 0 Leaf Leaf))",  #625 (line in Coconut source)
        "Branch 0 Leaf (Branch 0 Leaf (Branch 0 Leaf (Branch 0 Leaf Leaf)))"])])  #626 (line in Coconut source)
@_coconut_lazy_annotated  #629 (line in Coconut source)
def test_tree(is_balanced: _coconut.typing.Callable[[Tree[T.Any]], bool], expected: _coconut.typing.Sequence[str]) -> None:  #629 (line in Coconut source)
    check(tests=4, prop=minimum(  #630 (line in Coconut source)
        (P.dot)(P.elem(expected=expected), P.fn("show", show)),  #631 (line in Coconut source)
        lambda t: not is_balanced(t),  #632 (line in Coconut source)
        Gen.tree(Range.inclusive((0, 100)), small)))  #633 (line in Coconut source)
    check(tests=4, prop=minimum(  #635 (line in Coconut source)
        (P.dot)(P.between(8, 10), P.fn("size", Trees.size)),  #636 (line in Coconut source)
        lambda t: not is_balanced(t),  #637 (line in Coconut source)
        Gen.tree(Range.withOrigin((0, 100), 10), small)))  #638 (line in Coconut source)



def test_bst() -> None:  #642 (line in Coconut source)
    def keys(t):  #643 (line in Coconut source)
        return ([] if (isinstance)(t, Leaf) else [*keys(t.left), t.value[0], *keys(t.right)])  #644 (line in Coconut source)


    t = unIO(Interactive.sample(Gen.bst(const(Gen.prim), (0, 20))))  #647 (line in Coconut source)
    assert keys(t) == list(range(21))  #648 (line in Coconut source)
    assert isWeightBalanced(t)  #649 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_bst)  #642 (line in Coconut source)


def test_frequency() -> None:  #652 (line in Coconut source)
    digits = lambda n: replicateM(n, Gen.int(Range.inclusive((0, 10))))  #653 (line in Coconut source)
    by_frequency = Gen.frequency([(n, digits(n)) for n in (1, 2, 3)])  #654 (line in Coconut source)
    by_bind = Gen.int(Range.inclusive((1, 3))).__bind__(digits)  #655 (line in Coconut source)
    @_coconut_tco  #656 (line in Coconut source)
    def shorter(xs, ys):  #656 (line in Coconut source)
        if TYPE_CHECKING:  #656 (line in Coconut source)
            return len(ys) < len(xs) or len(xs) == len(ys) and elems(xs, ys)  #656 (line in Coconut source)
        else:  #656 (line in Coconut source)
            _coconut_tail_operand_0 = len(ys) < len(xs)  #656 (line in Coconut source)
            if _coconut_tail_operand_0:  #656 (line in Coconut source)
                return _coconut_tail_operand_0  #656 (line in Coconut source)
            _coconut_tail_operand_0 = len(xs) == len(ys)  #656 (line in Coconut source)
            if not _coconut_tail_operand_0:  #656 (line in Coconut source)
                return _coconut_tail_operand_0  #656 (line in Coconut source)
            return _coconut_tail_call_of(elems)(xs, ys)  #656 (line in Coconut source)


    def elems(xs, ys):  #657 (line in Coconut source)
        return len(ys) <= len(xs) and all(map((_coconut.operator.ge), xs, ys))  #657 (line in Coconut source)

    check(Falsify.testShrinkingOfGen(P.relatedBy("shorter", shorter), by_frequency))  #658 (line in Coconut source)
    check_fails(Falsify.testShrinkingOfGen(P.relatedBy("elems", elems), by_frequency))  #659 (line in Coconut source)
    check(Falsify.testShrinkingOfGen(P.relatedBy("elems", elems), by_bind))  #660 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_frequency)  #652 (line in Coconut source)


def test_choosing() -> None:  #663 (line in Coconut source)
    check(minimum(P.expect(1), always, Gen.oneof([pure(n) for n in (1, 2, 3)])))  #664 (line in Coconut source)
    chosen = [  #665 (line in Coconut source)
        Interactive.sampleUsing(  #666 (line in Coconut source)
            ReplaySeed(n, 1), Gen.oneof([pure(n) for n in (1, 2, 3)]))  #667 (line in Coconut source)
        for n in range(300)]  #669 (line in Coconut source)
    assert all((chosen.count(n) > 50 for n in (1, 2, 3)))  #671 (line in Coconut source)


# Functions:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_choosing)  #663 (line in Coconut source)


@_coconut_tco  #677 (line in Coconut source)
def shown_as(*options: str) -> P.Predicate:  #677 (line in Coconut source)
    return _coconut_tail_call_of((P.dot))(P.elem(options=options), P.fn("show", show))  #678 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(shown_as)  #677 (line in Coconut source)


@pytest.mark.parametrize("tp, results, fails, expected, tests", [  #681 (line in Coconut source)
    (bool, Gen.bool(False), lambda f: f(False) == f(True), ("{_->False}",), 50), (  #682 (line in Coconut source)
        bool,  #684 (line in Coconut source)
        Gen.bool(False),  #685 (line in Coconut source)
        lambda f: f(False) != f(True),  #686 (line in Coconut source)
        ("{True->True, _->False}", "{False->True, _->False}"),  #687 (line in Coconut source)
        50), (  #688 (line in Coconut source)
        Word8,  #691 (line in Coconut source)
        Gen.bool(False),  #692 (line in Coconut source)
        lambda f: len({f(x) for x in map(Word8, range(256))}) > 1,  #693 (line in Coconut source)
        [f"{{{n}->True, _->False}}" for n in range(256)],  #694 (line in Coconut source)
        2), (  #695 (line in Coconut source)
        int,  #698 (line in Coconut source)
        Gen.bool(False),  #699 (line in Coconut source)
        lambda f: f(3142) != f(1618),  #700 (line in Coconut source)
        ("{1618->True, _->False}", "{3142->True, _->False}"),  #701 (line in Coconut source)
        3), (  #702 (line in Coconut source)
        int,  #705 (line in Coconut source)
        Gen.int(Range.inclusive((0, 100))),  #706 (line in Coconut source)
        lambda f: f(0) != 0 or f(1) != 0,  #707 (line in Coconut source)
        ("{1->1, _->0}", "{0->1, _->0}"),  #708 (line in Coconut source)
        5), (  #709 (line in Coconut source)
        str,  #712 (line in Coconut source)
        Gen.bool(False),  #713 (line in Coconut source)
        lambda f: f("ab") and not f("de"),  #714 (line in Coconut source)
        ('{"ab"->True, _->False}', '{"de"->True, _->False}'),  #715 (line in Coconut source)
        2), (  #716 (line in Coconut source)
        Maybe[bool],  #719 (line in Coconut source)
        Gen.bool(False),  #720 (line in Coconut source)
        lambda f: f(Just(True)) != f(nothing),  #721 (line in Coconut source)
        ("{Just True->True, _->False}", "{Nothing->True, _->False}"),  #722 (line in Coconut source)
        20)])  #723 (line in Coconut source)
@_coconut_lazy_annotated  #726 (line in Coconut source)
def test_functions(  #726 (line in Coconut source)
    tp: T.Any,  #727 (line in Coconut source)
    results: Gen.Gen[T.Any],  #728 (line in Coconut source)
    fails: _coconut.typing.Callable[[Fun[T.Any, T.Any]], bool],  #729 (line in Coconut source)
    expected: _coconut.typing.Sequence[str],  #730 (line in Coconut source)
    tests: int  #731 (line in Coconut source)
    ) -> None:  #732 (line in Coconut source)
    check(tests=tests, prop=minimum(shown_as(*expected), fails, Gen.fun(tp, results)))  #733 (line in Coconut source)



if TYPE_CHECKING:  #736 (line in Coconut source)
    IntPair = _coconut.TypeAliasType("IntPair", '(_coconut.typing.Tuple[int, int])')  # type: _coconut.typing.TypeAlias  #736 (line in Coconut source)
else:  #736 (line in Coconut source)
    IntPair = _coconut_type_alias('IntPair', '(_coconut.typing.Tuple[int, int])', _coconut.globals())  #736 (line in Coconut source)

if TYPE_CHECKING:  #737 (line in Coconut source)
    Ints = _coconut.TypeAliasType("Ints", '_coconut.typing.Sequence[int]')  # type: _coconut.typing.TypeAlias  #737 (line in Coconut source)
else:  #737 (line in Coconut source)
    Ints = _coconut_type_alias('Ints', '_coconut.typing.Sequence[int]', _coconut.globals())  #737 (line in Coconut source)

if TYPE_CHECKING:  #738 (line in Coconut source)
    Counts = _coconut.TypeAliasType("Counts", 'T.Mapping[str, int]')  # type: _coconut.typing.TypeAlias  #738 (line in Coconut source)
else:  #738 (line in Coconut source)
    Counts = _coconut_type_alias('Counts', 'T.Mapping[str, int]', _coconut.globals())  #738 (line in Coconut source)

if TYPE_CHECKING:  #739 (line in Coconut source)
    Flags = _coconut.TypeAliasType("Flags", 'frozenset[bool]')  # type: _coconut.typing.TypeAlias  #739 (line in Coconut source)
else:  #739 (line in Coconut source)
    Flags = _coconut_type_alias('Flags', 'frozenset[bool]', _coconut.globals())  #739 (line in Coconut source)

if TYPE_CHECKING:  #740 (line in Coconut source)
    IntOrStr = _coconut.TypeAliasType("IntOrStr", '_coconut.typing.Union[int, str]')  # type: _coconut.typing.TypeAlias  #740 (line in Coconut source)
else:  #740 (line in Coconut source)
    IntOrStr = _coconut_type_alias('IntOrStr', '_coconut.typing.Union[int, str]', _coconut.globals())  #740 (line in Coconut source)



@pytest.mark.parametrize("tp, args", [  #743 (line in Coconut source)
    (int, [0, 1, -1, 255, 256, -256, 2**70, -2**70]),  #744 (line in Coconut source)
    (float, [0.0, 0.1, -2.5, float("inf"), float("-inf")]),  #745 (line in Coconut source)
    (str, ["", "a", "ab", "b", "\U0010ffff"]),  #746 (line in Coconut source)
    (bytes, [b"", b"\0", b"ab"]),  #747 (line in Coconut source)
    (IntPair, [(0, 0), (0, 1), (1, 0)]),  #748 (line in Coconut source)
    (Ints, [[], [0,], [0, 0], [1,]]),  #749 (line in Coconut source)
    (Counts, [{}, {"a": 1}, {"a": 2}]),  #750 (line in Coconut source)
    (Flags, [frozenset(), frozenset([True,]), frozenset([True, False])]),  #751 (line in Coconut source)
    (IntOrStr, [0, "", 1, "a"]),  #752 (line in Coconut source)
    (Either[int, bool], [Left(0), Right(False), Left(1), Right(True)]), (  #753 (line in Coconut source)
        Tree[int], [  #755 (line in Coconut source)
            Leaf(),  #757 (line in Coconut source)
            Branch(0, Leaf(), Leaf()),  #758 (line in Coconut source)
            Branch(0, Leaf(), Branch(1, Leaf(), Leaf()))]),  #759 (line in Coconut source)
    (type(None), [None,])])  #762 (line in Coconut source)
@_coconut_lazy_annotated  #764 (line in Coconut source)
def test_function_arguments(tp: T.Any, args: _coconut.typing.Sequence[T.Any]) -> None:  #764 (line in Coconut source)
    """A function can tell its arguments apart, and gives the same for the same one."""  #765 (line in Coconut source)
    f = unIO(Interactive.sample(Gen.fun(tp, Gen.prim)))  #766 (line in Coconut source)
    results = [f(x) for x in args]  #767 (line in Coconut source)
    assert len(set(results)) == len(args)  #768 (line in Coconut source)
    assert [f(x) for x in args] == results  #769 (line in Coconut source)



def test_fun() -> None:  #772 (line in Coconut source)
    f = unIO(Interactive.sample(Gen.fun(IntPair, Gen.int(Range.inclusive((1, 9))))))  #773 (line in Coconut source)
    assert show(f) == "<fun>"  #774 (line in Coconut source)
    assert f(1, 2) == f((1, 2)) == applyFun(f, (1, 2)) == applyFun2(f, 1, 2)  #775 (line in Coconut source)
    assert f.__fmap__((_coconut_complex_partial(_coconut.operator.mul, {1: 10}, 2, ())))(1, 2) == f(1, 2) * 10  #776 (line in Coconut source)
    assert ((_coconut.isinstance)(  #777 (line in Coconut source)
        raised(lambda: unIO(Interactive.sample(Gen.fun(object, Gen.prim)))(1)),  #778 (line in Coconut source)
        TypeError))  #779 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_fun)  #772 (line in Coconut source)


def test_concrete_fun() -> None:  #783 (line in Coconut source)
    by_sign = ConcreteFun.Table(  #784 (line in Coconut source)
        0,  #785 (line in Coconut source)
        Just("zero"),  #786 (line in Coconut source)
        ConcreteFun.Table(-1, Just("one less"), ConcreteFun.Nil(), ConcreteFun.Nil()),  #787 (line in Coconut source)
        ConcreteFun.Nil())  #788 (line in Coconut source)
    assert ConcreteFun.render(by_sign, "?") == '{-1->"one less", 0->"zero", _->"?"}'  #790 (line in Coconut source)
    assert [ConcreteFun.apply(by_sign, "?", n) for n in (-2, -1, 0, 1)] == [  #791 (line in Coconut source)
        "?",  #792 (line in Coconut source)
        "one less",  #793 (line in Coconut source)
        "zero",  #794 (line in Coconut source)
        "?"]  #795 (line in Coconut source)
    as_strs = ConcreteFun.map(int, str, by_sign.__fmap__(len))  #797 (line in Coconut source)
    assert ConcreteFun.lookup(as_strs, "0") == Just(4)  #798 (line in Coconut source)
    assert ConcreteFun.render(as_strs, 0) == '{"-1"->8, "0"->4, _->0}'  #799 (line in Coconut source)


# Default generators:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_concrete_fun)  #783 (line in Coconut source)


class Choice(_coconut.collections.namedtuple("Choice", ())):  #805 (line in Coconut source)
    """A type with no fields."""  #806 (line in Coconut source)


    __slots__ = ()  #805 (line in Coconut source)
    _coconut_is_data = True  #805 (line in Coconut source)
    __match_args__ = ()  #805 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #805 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #805 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #805 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #805 (line in Coconut source)
    def __eq__(self, other):  #805 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #805 (line in Coconut source)
    def __hash__(self):  #805 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #805 (line in Coconut source)
    if not TYPE_CHECKING:  #805 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #805 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #805 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #805 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #805 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #805 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #805 (line in Coconut source)

class _coconut_union_Shape(_coconut.union_base):  #809 (line in Coconut source)
    __slots__ = ()  #809 (line in Coconut source)
    if TYPE_CHECKING:  #809 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Circle], _coconut.typing.Type[Square]], ...]]'  #809 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Shape]]'  #809 (line in Coconut source)
    else:  #809 (line in Coconut source)
        _coconut_union_variants = ('Circle', 'Square')  #809 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_Shape = _coconut.class_named(_coconut_py_str('Shape'))(_coconut_union_Shape)  #809 (line in Coconut source)
class Circle(_coconut_union_Shape, _coconut.NamedTuple("Circle", [("radius", 'int')]), _coconut.union_variant):  #810 (line in Coconut source)
    __slots__ = ()  #810 (line in Coconut source)
    _coconut_is_data = True  #810 (line in Coconut source)
    __match_args__ = ('radius',)  #810 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #810 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #810 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #810 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #810 (line in Coconut source)
    def __eq__(self, other):  #810 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #810 (line in Coconut source)
    def __hash__(self):  #810 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #810 (line in Coconut source)
    if not TYPE_CHECKING:  #810 (line in Coconut source)
        radius: int  #810 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #810 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #810 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #810 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #810 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #810 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (radius,) = _coconut.data_field_getters(1)  #810 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #810 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('radius',))  #810 (line in Coconut source)
class Square(_coconut_union_Shape, _coconut.NamedTuple("Square", [("side", 'int'), ("label", 'str')]), _coconut.union_variant):  #811 (line in Coconut source)
    __slots__ = ()  #811 (line in Coconut source)
    _coconut_is_data = True  #811 (line in Coconut source)
    __match_args__ = ('side', 'label')  #811 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #811 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #811 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #811 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #811 (line in Coconut source)
    def __eq__(self, other):  #811 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #811 (line in Coconut source)
    def __hash__(self):  #811 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #811 (line in Coconut source)
    if not TYPE_CHECKING:  #811 (line in Coconut source)
        side: int  #811 (line in Coconut source)
        label: str  #811 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #811 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #811 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #811 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #811 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #811 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (side, label,) = _coconut.data_field_getters(2)  #811 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #811 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('side', 'label'))  #811 (line in Coconut source)


if TYPE_CHECKING:  #809 (line in Coconut source)
    Shape: _coconut.typing.TypeAlias = Circle | Square  #809 (line in Coconut source)
else:  #809 (line in Coconut source)
    _coconut_union_Shape.__union_variants__ = (Circle, Square)  #809 (line in Coconut source)
    _coconut_union_Shape.__union__ = _coconut_union_Shape  #809 (line in Coconut source)
    Shape = _coconut_union_Shape  #809 (line in Coconut source)

class Record(_coconut.NamedTuple("Record", [("number", 'int'), ("inner", 'Maybe[bool]')])):  #814 (line in Coconut source)
    __slots__ = ()  #814 (line in Coconut source)
    _coconut_is_data = True  #814 (line in Coconut source)
    __match_args__ = ('number', 'inner')  #814 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #814 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #814 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #814 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #814 (line in Coconut source)
    def __eq__(self, other):  #814 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #814 (line in Coconut source)
    def __hash__(self):  #814 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #814 (line in Coconut source)
    if not TYPE_CHECKING:  #814 (line in Coconut source)
        number: int  #814 (line in Coconut source)
        inner: Maybe[bool]  #814 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #814 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #814 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #814 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #814 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #814 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (number, inner,) = _coconut.data_field_getters(2)  #814 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #814 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('number', 'inner'))  #814 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #817 (line in Coconut source)
if TYPE_CHECKING:  #817 (line in Coconut source)
    class _coconut_data_fields_WithOwn(_coconut.typing.Tuple['_coconut_typevar_A_2'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_2]):  #817 (line in Coconut source)
        __match_args__ = ('value',)  #817 (line in Coconut source)
        def __new__(cls, value: '_coconut_typevar_A_2'):  #817 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #817 (line in Coconut source)
        @_coconut.property  #817 (line in Coconut source)
        def value(self) -> '_coconut_typevar_A_2':  #817 (line in Coconut source)
            raise _coconut.NotImplementedError()  #817 (line in Coconut source)
else:  #817 (line in Coconut source)
    class _coconut_data_fields_WithOwn(_coconut.NamedTuple("WithOwn", [("value", '_coconut_typevar_A_2')]), _coconut.typing.Generic[_coconut_typevar_A_2]):  #817 (line in Coconut source)
        __slots__ = ()  #817 (line in Coconut source)
class WithOwn(_coconut_data_fields_WithOwn[_coconut_typevar_A_2], _coconut.typing.Generic[_coconut_typevar_A_2]):  #817 (line in Coconut source)
    __slots__ = ()  #817 (line in Coconut source)
    _coconut_is_data = True  #817 (line in Coconut source)
    __match_args__ = ('value',)  #817 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #817 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #817 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #817 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #817 (line in Coconut source)
    def __eq__(self, other):  #817 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #817 (line in Coconut source)
    def __hash__(self):  #817 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #817 (line in Coconut source)
    if not TYPE_CHECKING:  #817 (line in Coconut source)
        value: _coconut_typevar_A_2  #817 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #817 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #817 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #817 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #817 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #817 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #817 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (value,) = _coconut.data_field_getters(1)  #817 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #817 (line in Coconut source)

    @staticmethod  #818 (line in Coconut source)
    @_coconut_tco  #819 (line in Coconut source)
    def __genDefault__(tag: T.Any, a: T.Any) -> Gen.Gen[T.Any]:  #819 (line in Coconut source)
        return _coconut_tail_call_of(genDefault(tag, a).__fmap__)(WithOwn)  #820 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('value',))  #820 (line in Coconut source)

def defaults(tp: T.Any, tag: T.Any=Std) -> T.List[T.Any]:  #823 (line in Coconut source)
    return [Interactive.sampleUsing(ReplaySeed(n, 1), genDefault(tag, tp)) for n in range(30)]  #824 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(defaults)  #823 (line in Coconut source)


def test_gen_default() -> None:  #828 (line in Coconut source)
    assert defaults(None) == [None,] * 30  #829 (line in Coconut source)
    assert set(defaults(bool)) == {False, True}  #830 (line in Coconut source)
    assert defaults(Choice) == [Choice(),] * 30  #831 (line in Coconut source)
    assert {type(x) for x in defaults(Shape)} == {Circle, Square}  #832 (line in Coconut source)
    assert all(((_coconut.isinstance)(r.number, int) for r in defaults(Record)))  #833 (line in Coconut source)
    assert all(((_coconut.isinstance)(x.value, str) for x in defaults(WithOwn[str])))  #834 (line in Coconut source)
    assert {type(x) for x in defaults(IntOrStr)} == {int, str}  #835 (line in Coconut source)
    assert all((-128 <= x <= 127 for x in defaults(Int8)))  #836 (line in Coconut source)
    assert max(_coconut.map(len, defaults(Ints))) <= 10  #837 (line in Coconut source)
    assert all(((_coconut.isinstance)(x, dict) for x in defaults(Counts)))  #838 (line in Coconut source)
    assert all((type(x) is int and -2**63 <= x < 2**63 for x in defaults(int)))  #839 (line in Coconut source)
    assert sum(map(odd, defaults(int))) > 5  #840 (line in Coconut source)
    assert (_coconut.isinstance)(raised(lambda: defaults(object)), TypeError)  #841 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_gen_default)  #828 (line in Coconut source)


def test_gen_default_instances() -> None:  #844 (line in Coconut source)
    mine = Std.instance(int, lambda _: Gen.int(Range.inclusive((1, 3))))  #845 (line in Coconut source)
    assert set(defaults(int, mine)) == {1, 2, 3}  #846 (line in Coconut source)
    assert all((set(xs) <= {1, 2, 3} for xs in defaults(Ints, mine)))  #847 (line in Coconut source)


# Ranges:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_gen_default_instances)  #844 (line in Coconut source)


def _all_words(p: int) -> T.List[WordN.WordN]:  #853 (line in Coconut source)
    return [WordN.unsafeFromWord64(p, x) for x in range(2**p)]  #854 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_all_words)  #853 (line in Coconut source)


@pytest.mark.parametrize("size", [2, 3, 4, 10, 100, 1000])  #858 (line in Coconut source)
@_coconut_lazy_annotated  #859 (line in Coconut source)
def test_range_is_even(size: int) -> None:  #859 (line in Coconut source)
    def every(p):  #860 (line in Coconut source)
        return Every(_all_words(p))  #860 (line in Coconut source)

    found = collectby(  #861 (line in Coconut source)
        ident,  #862 (line in Coconut source)
        Range.eval(every, Range.inclusive((0, size - 1))).values,  #863 (line in Coconut source)
        value_func=const(1),  #864 (line in Coconut source)
        reduce_func=(_coconut.operator.add))  #865 (line in Coconut source)
    total = sum(found.values())  #867 (line in Coconut source)
    assert sorted(found) == list(range(size))  #868 (line in Coconut source)
    assert all((abs(n / total - 1 / size) < 0.01 for n in found.values()))  #869 (line in Coconut source)



_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #872 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #875 (line in Coconut source)
if TYPE_CHECKING:  #872 (line in Coconut source)
    class _coconut_data_fields_Every(_coconut.typing.Tuple['T.List[_coconut_typevar_A_3]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_3]):  #872 (line in Coconut source)
        __match_args__ = ('values',)  #872 (line in Coconut source)
        def __new__(cls, values: 'T.List[_coconut_typevar_A_3]'):  #872 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #872 (line in Coconut source)
        @_coconut.property  #872 (line in Coconut source)
        def values(self) -> 'T.List[_coconut_typevar_A_3]':  #872 (line in Coconut source)
            raise _coconut.NotImplementedError()  #872 (line in Coconut source)
else:  #872 (line in Coconut source)
    class _coconut_data_fields_Every(_coconut.NamedTuple("Every", [("values", 'T.List[_coconut_typevar_A_3]')]), _coconut.typing.Generic[_coconut_typevar_A_3]):  #872 (line in Coconut source)
        __slots__ = ()  #872 (line in Coconut source)
class Every(_coconut_data_fields_Every[_coconut_typevar_A_3], _coconut.typing.Generic[_coconut_typevar_A_3]):  #872 (line in Coconut source)
    """All of the values that a generator could make, as a functor and an applicative."""  #873 (line in Coconut source)

    __slots__ = ()  #872 (line in Coconut source)
    _coconut_is_data = True  #872 (line in Coconut source)
    __match_args__ = ('values',)  #872 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #872 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #872 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #872 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #872 (line in Coconut source)
    def __eq__(self, other):  #872 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #872 (line in Coconut source)
    def __hash__(self):  #872 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #872 (line in Coconut source)
    if not TYPE_CHECKING:  #872 (line in Coconut source)
        values: T.List[_coconut_typevar_A_3]  #872 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #872 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #872 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #872 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #872 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #872 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #872 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (values,) = _coconut.data_field_getters(1)  #872 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #872 (line in Coconut source)

    def __fmap__(  #875 (line in Coconut source)
        self, func: _coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0]) -> Every[_coconut_typevar_B_0]:  #876 (line in Coconut source)
        return Every(  #875 (line in Coconut source)
            [func(x) for x in self.values])  #876 (line in Coconut source)


    def __ap__(self, other: T.Any) -> Every[T.Any]:  #879 (line in Coconut source)
        return Every(list(starmap(call, cartesian_product(self.values, other.values))))  #880 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('values',))  #880 (line in Coconut source)

def test_ranges() -> None:  #883 (line in Coconut source)
    assert Range.origin(Range.withOrigin((0, 10), 4)) == 4  #884 (line in Coconut source)
    assert Range.origin(Range.skewedBy(5, (3, 10))) == 3  #885 (line in Coconut source)
    assert Range.origin(Range.enum(("z", "a"))) == "z"  #886 (line in Coconut source)
    values = lambda s: [  #887 (line in Coconut source)
        Interactive.sampleUsing(ReplaySeed(n, 1), Gen.int(Range.skewedBy(s, (0, 100))))  #888 (line in Coconut source)
        for n in range(200)]  #889 (line in Coconut source)
    assert sum(values(5)) < sum(values(0)) < sum(values(-5))  #891 (line in Coconut source)


# Predicates:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_ranges)  #883 (line in Coconut source)


def failure(p: P.Predicate) -> T.List[str]:  #897 (line in Coconut source)
    return T.cast(T.Any, P.eval(p)).x.splitlines()  #898 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(failure)  #897 (line in Coconut source)


def test_predicates() -> None:  #901 (line in Coconut source)
    by_ord = P.on(P.eq, P.fn("ord", ord))  #902 (line in Coconut source)
    assert P.eval(by_ord(x="a", y="a")) == Right(None)  #903 (line in Coconut source)
    assert failure(by_ord(x="a", y="b")) == [  #904 (line in Coconut source)
        "(ord x) /= (ord y)", 'x    : "a"', 'y    : "b"', "ord x: 97", "ord y: 98"]  #905 (line in Coconut source)
    assert failure(P.on(P.eq, P.transparent(ord))(x="a", y="b")) == [  #907 (line in Coconut source)
        "x /= y", 'x: "a"', 'y: "b"']  #908 (line in Coconut source)
    assert (  #910 (line in Coconut source)
        failure(P.on(P.eq, P.fnWith("ord", hex, ord))(x="a", y="b"))[-1] == "ord y: 0x62")  #911 (line in Coconut source)
    assert failure(P.pairwise(P.lt)(xs=[1, 2, 2])) == [  #913 (line in Coconut source)
        "(xs !! 1) >= (xs !! 2)", "xs     : [1,2,2]", "xs !! 1: 2", "xs !! 2: 2"]  #914 (line in Coconut source)
    assert failure(P.lt(("length xs", 3), ("n", 3))) == [  #916 (line in Coconut source)
        "length xs >= n",  #917 (line in Coconut source)
        "length xs: 3",  #918 (line in Coconut source)
        "n        : 3"]  #919 (line in Coconut source)
    assert failure(P.at(P.even, "n", "three", 3)) == ["not (even n)", "n: three"]  #921 (line in Coconut source)
    assert failure(P.fail("no")) == ["no",]  #922 (line in Coconut source)
    assert (_coconut.isinstance)(raised(lambda: P.eval(P.eq(x=1))), TypeError)  #923 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_predicates)  #901 (line in Coconut source)


@pytest.mark.parametrize("p, good, bad", [  #926 (line in Coconut source)
    (P.eq, (1, 1), (1, 2)),  #927 (line in Coconut source)
    (P.ne, (1, 2), (1, 1)),  #928 (line in Coconut source)
    (P.lt, (1, 2), (1, 1)),  #929 (line in Coconut source)
    (P.le, (1, 1), (2, 1)),  #930 (line in Coconut source)
    (P.gt, (2, 1), (1, 1)),  #931 (line in Coconut source)
    (P.ge, (1, 1), (1, 2)),  #932 (line in Coconut source)
    (P.flip(P.gt), (1, 2), (1, 1)),  #933 (line in Coconut source)
    (P.elem, ([1, 2], 2), ([1, 2], 3)),  #934 (line in Coconut source)
    (P.towards(5), (1, 9), (4, 9)),  #935 (line in Coconut source)
    (P.expect(3), (3,), (4,)),  #936 (line in Coconut source)
    (P.between(1, 3), (3,), (4,)),  #937 (line in Coconut source)
    (P.between(1, 3), (1,), (0,)),  #938 (line in Coconut source)
    (P.even, (2,), (3,)),  #939 (line in Coconut source)
    (P.odd, (3,), (2,)),  #940 (line in Coconut source)
    (P.pairwise(P.le), ([1, 1, 2],), ([1, 0],)),  #941 (line in Coconut source)
    (P.even + P.expect(4), (4,), (2,)),  #942 (line in Coconut source)
    (P.even + P.expect(4), (4,), (3,)),  #943 (line in Coconut source)
    (P.matchEither(P.even, P.odd), (Left(2),), (Left(3),)),  #944 (line in Coconut source)
    (P.matchEither(P.even, P.odd), (Right(3),), (Right(2),)),  #945 (line in Coconut source)
    (P.matchBool(P.even, P.odd), (True, 2), (False, 2)),  #946 (line in Coconut source)
    (P.split(P.eq, (P.transparent(len), P.transparent(ident))), ("ab", 2), ("ab", 3)),  #947 (line in Coconut source)
    (P.lam(lambda x: P.expect(x + 1)), (1, 2), (1, 3)),  #948 (line in Coconut source)
    (P.lam(lambda x: P.lam(lambda y: P.pass_ if x < y else P.fail("no"))), (1, 2), (2, 1))])  #949 (line in Coconut source)
@_coconut_lazy_annotated  #951 (line in Coconut source)
def test_predicate(p: P.Predicate, good: T.Any, bad: T.Any) -> None:  #951 (line in Coconut source)
    @_coconut_tco  #952 (line in Coconut source)
    def given(xs):  #952 (line in Coconut source)
        return _coconut_tail_call_of(P.eval)(p(*((f"x{i}", x) for i, x in enumerate(xs))))  #952 (line in Coconut source)

    assert given(good) == Right(None)  #953 (line in Coconut source)
    assert (isinstance)(given(bad), Left)  #954 (line in Coconut source)


# Properties:



@do  #960 (line in Coconut source)
@_coconut_lazy_annotated  #961 (line in Coconut source)
async def prop_sorted() -> Property[None]:  #961 (line in Coconut source)
    n = await gen(Gen.int(Range.inclusive((1, 10))))  #962 (line in Coconut source)
    xs = await gen(Gen.list(Range.inclusive((n, 20)), Gen.int(Range.inclusive((0, 9)))))  #963 (line in Coconut source)
    return assert_(P.pairwise(P.le)(xs=xs))  #964 (line in Coconut source)



def test_failure() -> None:  #967 (line in Coconut source)
    result = outcome(prop_sorted())  #968 (line in Coconut source)
    lines = renderTestOutcome(False, False, result).testOutput.splitlines()  #969 (line in Coconut source)
    assert lines[0].startswith("failed after ")  #970 (line in Coconut source)
    assert lines[1:5] == [  #971 (line in Coconut source)
        "(xs !! 0) > (xs !! 1)",  #972 (line in Coconut source)
        "xs     : [1,0]",  #973 (line in Coconut source)
        "xs !! 0: 1",  #974 (line in Coconut source)
        "xs !! 1: 0"]  #975 (line in Coconut source)
    assert lines[5:7] == ["", "Logs for failed test run:"]  #977 (line in Coconut source)
    assert lines[7].startswith("generated 1 at ") and "test_falsify.coco:" in lines[7]  #978 (line in Coconut source)
    seed = lines[-1].removeprefix("Use --falsify-replay=").removesuffix(" to replay.")  #979 (line in Coconut source)
    again = outcome(prop_sorted(), replay=Just(parseReplaySeed(seed).x))  #980 (line in Coconut source)
    assert again.testSuccesses == ()  #981 (line in Coconut source)
    assert [  #982 (line in Coconut source)
        x.testFailure.x.failureRun.final.counterexampleError for x in (result, again)  #983 (line in Coconut source)
        ] == ["\n".join(lines[1:5]) + "\n",] * 2  #984 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_failure)  #967 (line in Coconut source)


def test_verbose() -> None:  #987 (line in Coconut source)
    text = renderTestOutcome(True, False, outcome(prop_sorted())).testOutput  #988 (line in Coconut source)
    assert "Logs for complete shrink history:\n\nInitial counter-example\n" in text, TYPE_CHECKING or _coconut_assert_msg('"Logs for complete shrink history:\\n\\nInitial counter-example\\n" in text', 'text', text)  #989 (line in Coconut source)
    assert "\nShrinking step 0\n" in text, TYPE_CHECKING or _coconut_assert_msg('"\\nShrinking step 0\\n" in text', 'text', text)  #990 (line in Coconut source)
    assert "\nFinal counter-example after " in text, TYPE_CHECKING or _coconut_assert_msg('"\\nFinal counter-example after " in text', 'text', text)  #991 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_verbose)  #987 (line in Coconut source)


def test_expected_failure() -> None:  #994 (line in Coconut source)
    assert renderTestOutcome(False, True, outcome(prop_sorted())).testPassed  #995 (line in Coconut source)
    passed = renderTestOutcome(False, True, outcome(gen(Gen.prim)))  #996 (line in Coconut source)
    assert not passed.testPassed  #997 (line in Coconut source)
    assert passed.testOutput.startswith("Expected failure, but all 100 tests passed\n")  #998 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_expected_failure)  #994 (line in Coconut source)


def test_max_shrinks() -> None:  #1001 (line in Coconut source)
    steps = lambda n: outcome(  #1002 (line in Coconut source)
        prop_sorted(), maxShrinks=Just(n)  #1003 (line in Coconut source)
        ).testFailure.x.failureRun.steps  #1004 (line in Coconut source)
    assert [len(steps(n)) for n in (0, 1, 2)] == [0, 1, 2]  #1005 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_max_shrinks)  #1001 (line in Coconut source)


@do  #1008 (line in Coconut source)
@_coconut_lazy_annotated  #1009 (line in Coconut source)
async def prop_labels() -> Property[None]:  #1009 (line in Coconut source)
    x = await genWith(const(nothing), Gen.int(Range.inclusive((0, 9))))  #1010 (line in Coconut source)
    await collect("parity", ["even" if even(x) else "odd",])  #1011 (line in Coconut source)
    await info(f"x is {x}")  #1012 (line in Coconut source)
    return discard if x == 3 else pure(None)  #1013 (line in Coconut source)



def test_labels() -> None:  #1016 (line in Coconut source)
    result = outcome(prop_labels())  #1017 (line in Coconut source)
    lines = renderTestOutcome(False, False, result).testOutput.splitlines()  #1018 (line in Coconut source)
    assert lines[0] == f"100 successful tests (discarded {result.testDiscarded})", TYPE_CHECKING or _coconut_assert_msg('lines[0] == f"100 successful tests (discarded {result.testDiscarded})"', 'lines[0]', lines[0])  #1019 (line in Coconut source)
    assert lines[2] == 'Label "parity":', TYPE_CHECKING or _coconut_assert_msg('lines[2] == \'Label "parity":\'', 'lines[2]', lines[2])  #1020 (line in Coconut source)
    assert [line.split("% ")[1] for line in lines[3:5]] == ['"even"', '"odd"']  #1021 (line in Coconut source)
    assert sum((float(line.split("%")[0]) for line in lines[3:5])) == 100  #1022 (line in Coconut source)
    assert "x is 3\n" not in renderTestOutcome(True, False, result).testOutput  #1023 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_labels)  #1016 (line in Coconut source)


def test_discarding() -> None:  #1026 (line in Coconut source)
    result = outcome(discard, maxRatio=10)  #1027 (line in Coconut source)
    assert result.testDiscarded == 11 - 1  #1028 (line in Coconut source)
    assert renderTestOutcome(False, False, result).testOutput == (  #1029 (line in Coconut source)
        "All tests discarded (discarded 10)\n")  #1030 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_discarding)  #1026 (line in Coconut source)


def test_deterministic() -> None:  #1034 (line in Coconut source)
    """A property that doesn't generate anything is only tested once."""  #1035 (line in Coconut source)
    assert len(outcome(info("once")).testSuccesses) == 1  #1036 (line in Coconut source)
    assert len(outcome(gen(Gen.prim)).testSuccesses) == 100  #1037 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_deterministic)  #1034 (line in Coconut source)


def test_sized() -> None:  #1040 (line in Coconut source)
    result = outcome(sized(((lambda _coconut_obj: _coconut_obj.getProperFraction) if TYPE_CHECKING else _coconut.operator.attrgetter("getProperFraction"))).__bind__(  #1041 (line in Coconut source)
        lambda x: gen(Gen.prim).__fmap__(const(x)))  #1042 (line in Coconut source)
        , tests=4)  #1043 (line in Coconut source)
    assert [x.successResult for x in result.testSuccesses] == [0, 0.25, 0.5, 0.75]  #1044 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_sized)  #1040 (line in Coconut source)


def test_long_property() -> None:  #1047 (line in Coconut source)
    @do  #1048 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"int": lambda: not TYPE_CHECKING and int, "Property": lambda: not TYPE_CHECKING and Property})  #1049 (line in Coconut source)
    async def countdown(n: int) -> Property[None]:  #1049 (line in Coconut source)
        if n == 0:  #1050 (line in Coconut source)
            return pure(None)  #1051 (line in Coconut source)
        else:  #1052 (line in Coconut source)
            await info("x")  #1053 (line in Coconut source)
            return countdown(n - 1)  #1054 (line in Coconut source)


    assert len(outcome(countdown(3000)).testSuccesses[0].successRun.runLog) == 3000  #1056 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_long_property)  #1047 (line in Coconut source)


def test_replay_seed() -> None:  #1059 (line in Coconut source)
    assert show(ReplaySeed(1, 3)) == "01" + "0" * 15 + "1" + "0" * 15 + "3"  #1060 (line in Coconut source)
    assert parseReplaySeed(show(_seed)) == Right(_seed)  #1061 (line in Coconut source)
    assert ([  #1062 (line in Coconut source)
            (isinstance)(parseReplaySeed(s), Left)  #1064 (line in Coconut source)
            for s in ("", "xy", "01", show(ReplaySeed(1, 2)))]  #1065 (line in Coconut source)
        == [True,] * 4)  #1067 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_replay_seed)  #1059 (line in Coconut source)


def test_interactive() -> None:  #1071 (line in Coconut source)
    assert unIO(Interactive.shrink((_coconut_complex_partial(_coconut.operator.lt, {1: 100}, 2, ())), Gen.prim)) == Just(100)  #1072 (line in Coconut source)
    assert unIO(Interactive.shrink(always, Gen.prim)) == nothing  #1073 (line in Coconut source)
    history = T.cast(  #1074 (line in Coconut source)
        T.Any,  #1075 (line in Coconut source)
        unIO(Interactive.shrink_((lambda x: Just(x) if x >= 100 else nothing), Gen.prim))  #1076 (line in Coconut source)
        ).x  #1077 (line in Coconut source)
    assert history[-1] == 100 and history == sorted(history, reverse=True)  #1078 (line in Coconut source)
    found = unIO(Interactive.falsify(prop_sorted()))  #1079 (line in Coconut source)
    # (from any seed, so it can end with [0, 1, 0], which only changing two things shrinks)
    assert T.cast(T.Any, found).x.startswith("(xs !! ")  #1081 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_interactive)  #1071 (line in Coconut source)


def test_samples() -> None:  #1084 (line in Coconut source)
    """The values are the ones that falsify has for the same tree, whatever else changes."""  #1085 (line in Coconut source)
    assert Gen.minimalValue(Gen.list(Range.inclusive((2, 5)), Gen.prim)) == [0, 0]  #1086 (line in Coconut source)
    assert fromSeed(5) == fromSeed(5)  #1087 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_samples)  #1084 (line in Coconut source)


def tasty(capsys: T.Any, *args: str) -> str:  #1090 (line in Coconut source)
    """What tasty says about a few properties."""  #1091 (line in Coconut source)
    raised(lambda: unIO(withArgs(list(args), Tasty.defaultMain(Tasty.testGroup("all", [  #1092 (line in Coconut source)
        TF.testProperty("sorted", prop_sorted()),  #1093 (line in Coconut source)
        TF.testProperty("labels", prop_labels()),  #1094 (line in Coconut source)
        TF.testPropertyWith(  #1095 (line in Coconut source)
            TF.TestOptions(expectFailure=True, overrideNumTests=Just(500)),  #1096 (line in Coconut source)
            "fails",  #1097 (line in Coconut source)
            prop_sorted())])))))  #1098 (line in Coconut source)
    return capsys.readouterr().out  #1101 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tasty)  #1090 (line in Coconut source)


def test_tasty(capsys: T.Any) -> None:  #1104 (line in Coconut source)
    out = tasty(capsys, "--falsify-tests=50")  #1105 (line in Coconut source)
    assert "sorted: FAIL" in out and "labels: OK" in out and "fails:  OK" in out  #1106 (line in Coconut source)
    assert "50 successful tests" in out, TYPE_CHECKING or _coconut_assert_msg('"50 successful tests" in out', 'out', out)  #1107 (line in Coconut source)
    seed = out.split("--falsify-replay=")[1].split()[0]  #1108 (line in Coconut source)
    again = tasty(  #1109 (line in Coconut source)
        capsys,  #1110 (line in Coconut source)
        "--falsify-replay=" + seed,  #1111 (line in Coconut source)
        "--falsify-shrinks=0",  #1112 (line in Coconut source)
        "--falsify-verbose=true")  #1113 (line in Coconut source)
    assert "Use --falsify-replay=" + seed in again  #1115 (line in Coconut source)
    assert "Final counter-example after 0 shrink steps" in again, TYPE_CHECKING or _coconut_assert_msg('"Final counter-example after 0 shrink steps" in again', 'again', again)  #1116 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_tasty)  #1104 (line in Coconut source)
