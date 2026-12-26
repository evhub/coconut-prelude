#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xb7fcc109

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../prelude-source/tests/test_data.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Tests for the Data.* modules."""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev75', '39', True)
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
if TYPE_CHECKING:
    from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, count, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, starmap, reiterable, scan, groupsof, memoize, zip_longest, override, flatten, ident, call, safe_call, flip, const, lift, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, unfold, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, MatchError, CoconutWarning, MYPY, enumerate, filter, map, max, min, reversed, zip, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType]
else:
    from __coconut__ import *
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _coconut_except_star, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_SupportsLt, _coconut_SupportsLe, _coconut_SupportsGt, _coconut_SupportsGe, _coconut_StdlibProtocol, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_iterable_types, _coconut_match_take, _coconut_match_rest, _coconut_match_iterators, _coconut_pattern_iterators, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_fields_eq, _coconut_fields_hash, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias, _coconut_star_import, _coconut_header_vars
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
        raise _coconut.missing_package(_coconut_imp_err)  #3 (line in Coconut source)
from fractions import Fraction  #4 (line in Coconut source)

from prelude.base.show import show  #6 (line in Coconut source)
from prelude.base.read import read  #7 (line in Coconut source)
from prelude.base.classes import fmap  #8 (line in Coconut source)
from prelude.base.classes import pure  #8 (line in Coconut source)
from prelude.base.classes import mappend  #8 (line in Coconut source)
from prelude.base.classes import mconcat  #8 (line in Coconut source)
from prelude.base.classes import asTypeOf  #8 (line in Coconut source)
from prelude.base.foldable import foldMap  #9 (line in Coconut source)
from prelude.base.foldable import traverse  #9 (line in Coconut source)
from prelude.base.foldable import toList  #9 (line in Coconut source)
from prelude.base.foldable import sum  #9 (line in Coconut source)
from prelude.base.foldable import mapM_  #9 (line in Coconut source)
from prelude.base.enum import minBound  #10 (line in Coconut source)
from prelude.base.enum import maxBound  #10 (line in Coconut source)
from prelude.base.enum import fromEnum  #10 (line in Coconut source)
from prelude.base.enum import enumFrom  #10 (line in Coconut source)
_coconut_star_import_0 = _coconut_star_import(_coconut.globals(), "prelude.Data.Maybe")  # NOQA  #11 (line in Coconut source)
from prelude.Data.Maybe import *  # NOQA  #11 (line in Coconut source)
_coconut_star_import_0.finish()  # NOQA  #11 (line in Coconut source)
_coconut_star_import_1 = _coconut_star_import(_coconut.globals(), "prelude.Data.Either")  # NOQA  #12 (line in Coconut source)
from prelude.Data.Either import *  # NOQA  #12 (line in Coconut source)
_coconut_star_import_1.finish()  # NOQA  #12 (line in Coconut source)
from prelude.Data.Function import on  #13 (line in Coconut source)
from prelude.Data.Function import fix  #13 (line in Coconut source)
from prelude.Data.Function import applyWhen  #13 (line in Coconut source)
from prelude.Data.Function import amp  #13 (line in Coconut source)
from prelude.Data.Ord import comparing  #14 (line in Coconut source)
from prelude.Data.Ord import Down  #14 (line in Coconut source)
from prelude.Data.Ord import clamp  #14 (line in Coconut source)
from prelude.Data.Ord import compare  #14 (line in Coconut source)
from prelude.Data.Ord import gt  #14 (line in Coconut source)
from prelude.Data.List import sortOn  #15 (line in Coconut source)
from prelude.Data.List import sortBy  #15 (line in Coconut source)
from prelude.Data.Monoid import Sum  #16 (line in Coconut source)
from prelude.Data.Monoid import Product  #16 (line in Coconut source)
from prelude.Data.Monoid import Min  #16 (line in Coconut source)
from prelude.Data.Monoid import Max  #16 (line in Coconut source)
from prelude.Data.Monoid import Any  #16 (line in Coconut source)
from prelude.Data.Monoid import All  #16 (line in Coconut source)
from prelude.Data.Monoid import First  #16 (line in Coconut source)
from prelude.Data.Monoid import Last  #16 (line in Coconut source)
from prelude.Data.Monoid import Endo  #16 (line in Coconut source)
from prelude.Data.Monoid import Dual  #16 (line in Coconut source)
from prelude.Data.Monoid import Ap  #16 (line in Coconut source)
from prelude.Data.Monoid import Alt  #16 (line in Coconut source)
from prelude.Data.Monoid import getSum  #16 (line in Coconut source)
from prelude.Data.Monoid import appEndo  #16 (line in Coconut source)
from prelude.Data import Semigroup as S  #32 (line in Coconut source)
from prelude.Data.Functor import unzip as funzip  #33 (line in Coconut source)
from prelude.Data.Functor.Identity import Identity  #34 (line in Coconut source)
from prelude.Data.Functor.Identity import runIdentity  #34 (line in Coconut source)
from prelude.Data.Functor.Const import Const  #35 (line in Coconut source)
from prelude.Data.Functor.Compose import Compose  #36 (line in Coconut source)
from prelude.Data.Bool import bool_  #37 (line in Coconut source)
_coconut_star_import_2 = _coconut_star_import(_coconut.globals(), "prelude.Data.Char")  # NOQA  #38 (line in Coconut source)
from prelude.Data.Char import *  # NOQA  #38 (line in Coconut source)
_coconut_star_import_2.finish()  # NOQA  #38 (line in Coconut source)
from prelude.Data.Ratio import numerator  #39 (line in Coconut source)
from prelude.Data.Ratio import denominator  #39 (line in Coconut source)
from prelude.Data.Ratio import approxRational  #39 (line in Coconut source)
from prelude.Data import Bits as B  #40 (line in Coconut source)
from prelude.Data.Bits import _coconut_op_U2e_U26_U2e  #41 (line in Coconut source)
from prelude.Data.Bits import _coconut_op_U2e_U7c_U2e  #41 (line in Coconut source)
from prelude.Data.Complex import mkComplex  #42 (line in Coconut source)
from prelude.Data.Complex import magnitude  #42 (line in Coconut source)
from prelude.Data.Complex import realPart  #42 (line in Coconut source)
from prelude.Data.Complex import imagPart  #42 (line in Coconut source)
from prelude.Data.Complex import conjugate  #42 (line in Coconut source)
from prelude.Data.Complex import mkPolar  #42 (line in Coconut source)
from prelude.Data.Complex import polar  #42 (line in Coconut source)
from prelude.Data.IORef import newIORef  #51 (line in Coconut source)
from prelude.Data.IORef import readIORef  #51 (line in Coconut source)
from prelude.Data.IORef import modifyIORef  #51 (line in Coconut source)
from prelude.Data.IORef import writeIORef  #51 (line in Coconut source)
from prelude.Data.IORef import atomicModifyIORef  #51 (line in Coconut source)
from prelude.Data.Void import absurd  #58 (line in Coconut source)
from prelude.Data.Tree import Node  #59 (line in Coconut source)
from prelude.Data.Traversable import forA  #60 (line in Coconut source)
from prelude.Data.Traversable import mapAccumL  #60 (line in Coconut source)
from prelude.Data.Traversable import mapAccumR  #60 (line in Coconut source)
from prelude.base.io import unIO  #61 (line in Coconut source)
from prelude import _coconut_op_U3e_U3e_U3e_U3d  #62 (line in Coconut source)
from prelude import _coconut_op_U3e_U3e_U3e  #62 (line in Coconut source)
from prelude import _coconut_op_U3c_U2a_U3e  #62 (line in Coconut source)
from prelude import _coconut_op_U3c_U3e  #62 (line in Coconut source)


def test_Maybe() -> None:  #65 (line in Coconut source)
    assert isJust(Just(1)) and not isJust(nothing)  #66 (line in Coconut source)
    assert isNothing(nothing) and not isNothing(Just(1))  #67 (line in Coconut source)
    assert fromJust(Just(1)) == 1  #68 (line in Coconut source)
    try:  #69 (line in Coconut source)
        fromJust(nothing)  #70 (line in Coconut source)
    except Exception as err:  #71 (line in Coconut source)
        assert "fromJust" in str(err)  #72 (line in Coconut source)
    else:  #73 (line in Coconut source)
        assert False  #74 (line in Coconut source)
    assert fromMaybe(0, Just(1)) == 1 and fromMaybe(0, nothing) == 0  #75 (line in Coconut source)
    assert maybeToList(Just(1)) == [1,] and maybeToList(nothing) == []  #76 (line in Coconut source)
    assert listToMaybe([1, 2]) == Just(1) and listToMaybe([]) == nothing  #77 (line in Coconut source)
    assert listToMaybe(enumFrom(1)) == Just(1)  #78 (line in Coconut source)
    assert (list)(catMaybes([Just(1), nothing, Just(3)])) == [1, 3]  #79 (line in Coconut source)
    assert (list)(mapMaybe(lambda x: Just(x * 2) if x > 1 else nothing, [1, 2, 3])) == [4, 6]  #80 (line in Coconut source)
    assert toMaybe(None) == nothing and toMaybe(0) == Just(0)  #81 (line in Coconut source)
    assert fromMaybeNone(nothing) is None and fromMaybeNone(Just(1)) == 1  #82 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_Maybe)  #65 (line in Coconut source)


def test_Either() -> None:  #85 (line in Coconut source)
    es = [Left("a"), Right(1), Left("b"), Right(2)]  #86 (line in Coconut source)
    assert (list)(lefts(es)) == ["a", "b"]  #87 (line in Coconut source)
    assert (list)(rights(es)) == [1, 2]  #88 (line in Coconut source)
    assert partitionEithers(es) == (["a", "b"], [1, 2])  #89 (line in Coconut source)
    assert isLeft(Left(1)) and isRight(Right(1)) and not isLeft(Right(1))  #90 (line in Coconut source)
    assert fromLeft(0, Left(1)) == 1 and fromLeft(0, Right(1)) == 0  #91 (line in Coconut source)
    assert fromRight(0, Right(1)) == 1 and fromRight(0, Left(1)) == 0  #92 (line in Coconut source)
    assert (isLeft)(tryEither(_coconut_implicit_lambda(lambda _=None: 1 / 0)))  #93 (line in Coconut source)
    assert tryEither(_coconut_implicit_lambda(lambda _=None: 1)) == Right(1)  #94 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_Either)  #85 (line in Coconut source)


def test_Function() -> None:  #97 (line in Coconut source)
    assert ((on)((_coconut.operator.eq), len))("ab", "cd")  #98 (line in Coconut source)
    assert sortBy((on)(compare, (_coconut.operator.itemgetter((1)))), [(1, "b"), (2, "a")]) == [(2, "a"), (1, "b")]  #99 (line in Coconut source)
    fact = fix(lambda rec: lambda n: 1 if n == 0 else n * rec()(n - 1))  #100 (line in Coconut source)
    assert fact(5) == 120  #101 (line in Coconut source)
    assert applyWhen(True, (_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())), 1) == 2 and applyWhen(False, (_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())), 1) == 1  #102 (line in Coconut source)
    assert amp(1, (_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ()))) == 2  #103 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_Function)  #97 (line in Coconut source)


def test_Ord() -> None:  #106 (line in Coconut source)
    assert comparing(len, "ab", "c") == gt == comparing(len)("ab", "c")  #107 (line in Coconut source)
    assert sortBy((_coconut_op_U3c_U3e)(comparing(len), comparing(toUpper)), ["b", "aa", "a"]) == [  #108 (line in Coconut source)
        "a", "b", "aa"]  #109 (line in Coconut source)
    assert sortOn(Down, [1, 3, 2]) == [3, 2, 1]  #111 (line in Coconut source)
    assert Down(1) > Down(2)  #112 (line in Coconut source)
    # (<=, >, and >= are derived from __lt__ by derive_data_methods)
    assert (  #114 (line in Coconut source)
        Down(1) >= Down(2)  #115 (line in Coconut source)
        and Down(2) <= Down(1)  #116 (line in Coconut source)
        and Down(1) <= Down(1)  #117 (line in Coconut source)
        and not Down(2) > Down(1))  #118 (line in Coconut source)
    assert sortBy(_coconut_partial(comparing, Down), [1, 3, 2]) == [3, 2, 1]  #120 (line in Coconut source)
    assert show(Down(1)) == "Down 1"  #121 (line in Coconut source)
    assert read("Down 1") == Down(1)  #122 (line in Coconut source)
    assert (  #123 (line in Coconut source)
        clamp((0, 10), 11) == 10 and clamp((0, 10), -1) == 0 and clamp((0, 10), 5) == 5)  #124 (line in Coconut source)
    assert fmap((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())), Down(1)) == Down(2)  #126 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_Ord)  #106 (line in Coconut source)


def test_Monoid() -> None:  #129 (line in Coconut source)
    assert mconcat([Sum(1), Sum(2)]) == Sum(3)  #130 (line in Coconut source)
    assert (getSum)(foldMap(Sum, [1, 2, 3])) == 6  #131 (line in Coconut source)
    assert foldMap(Product, [1, 2, 3, 4]) == Product(24)  #132 (line in Coconut source)
    assert mconcat([Min(3), Min(1), Min(2)]) == Min(1)  #133 (line in Coconut source)
    assert mconcat([Max(3), Max(1), Max(2)]) == Max(3)  #134 (line in Coconut source)
    assert mappend(Min(2), Min(2).__mempty__()) == Min(2)  #135 (line in Coconut source)
    assert foldMap(lambda x: Any(x > 2), [1, 2, 3]) == Any(True)  #136 (line in Coconut source)
    assert foldMap(lambda x: All(x > 2), [1, 2, 3]) == All(False)  #137 (line in Coconut source)
    assert (asTypeOf)(mconcat([]), Any(False)) == Any(False)  #138 (line in Coconut source)
    assert mconcat([First(nothing), First(Just(1)), First(Just(2))]) == First(Just(1))  #139 (line in Coconut source)
    assert mconcat([Last(Just(1)), Last(Just(2)), Last(nothing)]) == Last(Just(2))  #140 (line in Coconut source)
    assert appEndo((_coconut_op_U3c_U3e)(Endo((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ()))), Endo((_coconut_complex_partial(_coconut.operator.mul, {1: 2}, 2, ())))))(5) == 11  #141 (line in Coconut source)
    assert mconcat([Dual([1,]), Dual([2,])]) == Dual([2, 1])  #142 (line in Coconut source)
    assert (_coconut_op_U3c_U3e)(Ap(Just([1,])), Ap(Just([2,]))) == Ap(Just([1, 2]))  #143 (line in Coconut source)
    assert (_coconut_op_U3c_U3e)(Alt(nothing), Alt(Just(1))) == Alt(Just(1))  #144 (line in Coconut source)
    assert show(Sum(1)) == "Sum {getSum = 1}"  #145 (line in Coconut source)
    assert show(Just(Sum(-1))) == "Just (Sum {getSum = -1})"  #146 (line in Coconut source)
    assert read("Just (Product {getProduct = 2})") == Just(Product(2))  #147 (line in Coconut source)
    assert fmap((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())), Sum(1)) == Sum(2)  #148 (line in Coconut source)
    assert (_coconut_op_U3e_U3e_U3e_U3d)(Sum(1), (lambda x: pure(x + 1))) == Sum(2)  #149 (line in Coconut source)
    assert traverse(lambda x: [x, -x], Sum(1)) == [Sum(1), Sum(-1)]  #150 (line in Coconut source)
    assert Sum(1) < Sum(2)  #151 (line in Coconut source)
    assert sum(Sum(3)) == 3  #152 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_Monoid)  #129 (line in Coconut source)


def test_Semigroup() -> None:  #155 (line in Coconut source)
    assert (_coconut_op_U3c_U3e)(S.First(1), S.First(2)) == S.First(1)  #156 (line in Coconut source)
    assert (_coconut_op_U3c_U3e)(S.Last(1), S.Last(2)) == S.Last(2)  #157 (line in Coconut source)
    assert S.sconcat([S.Max(1), S.Max(3)]) == S.Max(3)  #158 (line in Coconut source)
    assert S.stimes(3, [1,]) == [1, 1, 1]  #159 (line in Coconut source)
    assert (asTypeOf)(S.mtimesDefault(0, [1,]), [0,]) == []  #160 (line in Coconut source)
    assert appEndo(S.diff([1,]))([2,]) == [1, 2]  #161 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_Semigroup)  #155 (line in Coconut source)


def test_Functor() -> None:  #164 (line in Coconut source)
    assert funzip(Just((1, "a"))) == (Just(1), Just("a"))  #165 (line in Coconut source)
    assert fmap((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())), Identity(1)) == Identity(2)  #166 (line in Coconut source)
    assert runIdentity((_coconut_op_U3e_U3e_U3e_U3d)(Identity(1), (lambda x: pure(x + 1)))) == 2  #167 (line in Coconut source)
    assert fmap((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())), Const("a")) == Const("a")  #168 (line in Coconut source)
    assert (_coconut_op_U3c_U2a_U3e)(Const("a"), Const("b")) == Const("ab")  #169 (line in Coconut source)
    assert (asTypeOf)(traverse(lambda x: Const([x,]), [1, 2]), Const([])) == Const([1, 2])  #170 (line in Coconut source)
    assert not hasattr(Const(1), "__bind__")  #171 (line in Coconut source)
    c = Compose([Just(1), nothing])  #172 (line in Coconut source)
    assert fmap((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())), c) == Compose([Just(2), nothing])  #173 (line in Coconut source)
    assert (list)(toList(c)) == [1,]  #174 (line in Coconut source)
    assert (_coconut_op_U3c_U2a_U3e)(Compose([Just((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ()))),]), Compose([Just(1), Just(2)])) == Compose(  #175 (line in Coconut source)
        [Just(2), Just(3)])  #176 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_Functor)  #164 (line in Coconut source)


def test_Bool() -> None:  #180 (line in Coconut source)
    assert bool_("f", "t", True) == "t" and bool_("f", "t", False) == "f"  #181 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_Bool)  #180 (line in Coconut source)


def test_Char() -> None:  #184 (line in Coconut source)
    assert generalCategory("a") == LowercaseLetter()  #185 (line in Coconut source)
    assert (  #186 (line in Coconut source)
        show(list(map(generalCategory, "aA1 ,+")))  #187 (line in Coconut source)
        == "[LowercaseLetter,UppercaseLetter,DecimalNumber,Space,OtherPunctuation,MathSymbol]")  #188 (line in Coconut source)
    assert minBound(GeneralCategory) == UppercaseLetter()  #190 (line in Coconut source)
    assert maxBound(GeneralCategory) == NotAssigned()  #191 (line in Coconut source)
    assert fromEnum(Space()) == 22  #192 (line in Coconut source)
    assert isSpace("\xa0") and isSpace("\t") and not isSpace("a")  #193 (line in Coconut source)
    assert isUpper("A") and isLower("a") and isAlpha("é") and not isAlpha("1")  #194 (line in Coconut source)
    assert isDigit("1") and not isDigit("٣") and isNumber("٣")  #195 (line in Coconut source)
    assert (  #196 (line in Coconut source)
        isHexDigit("f")  #197 (line in Coconut source)
        and not isHexDigit("g")  #198 (line in Coconut source)
        and isOctDigit("7")  #199 (line in Coconut source)
        and not isOctDigit("8"))  #200 (line in Coconut source)
    assert (  #202 (line in Coconut source)
        isPunctuation("!")  #203 (line in Coconut source)
        and isSymbol("+")  #204 (line in Coconut source)
        and isPrint(" ")  #205 (line in Coconut source)
        and not isPrint("\n")  #206 (line in Coconut source)
        and isControl("\n"))  #207 (line in Coconut source)
    assert toUpper("a") == "A" and toUpper("ß") == "ß" and toLower("A") == "a"  #209 (line in Coconut source)
    assert digitToInt("F") == 15 and intToDigit(11) == "b"  #210 (line in Coconut source)
    assert ord("a") == 97 and chr(97) == "a"  #211 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_Char)  #184 (line in Coconut source)


def test_Ratio() -> None:  #214 (line in Coconut source)
    assert numerator(Fraction(2, 4)) == 1 and denominator(Fraction(2, 4)) == 2  #215 (line in Coconut source)
    assert approxRational(3.14159, 0.001) == Fraction(201, 64)  #216 (line in Coconut source)
    assert approxRational(0.333, 0.01) == Fraction(1, 3)  #217 (line in Coconut source)
    assert approxRational(-0.5, 0.1) == Fraction(-1, 2)  #218 (line in Coconut source)
    assert approxRational(0.0, 0.1) == 0  #219 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_Ratio)  #214 (line in Coconut source)


def test_Bits() -> None:  #222 (line in Coconut source)
    assert (_coconut_op_U2e_U26_U2e)(12, 10) == 8 and (_coconut_op_U2e_U7c_U2e)(12, 3) == 15 and B.xor(5, 3) == 6  #223 (line in Coconut source)
    assert B.complement(0) == -1 and B.shift(1, 3) == 8 and B.shift(8, -2) == 2  #224 (line in Coconut source)
    assert B.shiftL(1, 4) == 16 and B.shiftR(-16, 2) == -4  #225 (line in Coconut source)
    assert (  #226 (line in Coconut source)
        B.rotate(0b10000001, 1, 8) == 3  #227 (line in Coconut source)
        and B.rotate(1, -1, 8) == -128  #228 (line in Coconut source)
        and B.rotateR(1, 1, 8) == -128)  #229 (line in Coconut source)
    assert (  #231 (line in Coconut source)
        B.bit(3) == 8  #232 (line in Coconut source)
        and B.setBit(0, 2) == 4  #233 (line in Coconut source)
        and B.clearBit(7, 0) == 6  #234 (line in Coconut source)
        and B.complementBit(5, 0) == 4)  #235 (line in Coconut source)
    assert B.testBit(5, 2) and not B.testBit(5, 1)  #237 (line in Coconut source)
    assert B.popCount(255) == 8 and B.popCount(-1) == -1 and B.popCount(-2) == -1  #238 (line in Coconut source)
    assert (  #239 (line in Coconut source)
        B.countLeadingZeros(1) == 63  #240 (line in Coconut source)
        and B.countTrailingZeros(8) == 3  #241 (line in Coconut source)
        and B.countTrailingZeros(0) == 64)  #242 (line in Coconut source)
    assert B.zeroBits == 0 and B.finiteBitSize(0) == 64  #244 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_Bits)  #222 (line in Coconut source)


def test_Complex() -> None:  #247 (line in Coconut source)
    z = mkComplex(3, 4)  #248 (line in Coconut source)
    assert magnitude(z) == 5 and realPart(z) == 3 and imagPart(z) == 4  #249 (line in Coconut source)
    assert conjugate(z) == mkComplex(3, -4)  #250 (line in Coconut source)
    assert abs(mkPolar(*polar(z)) - z) < 1e-9  #251 (line in Coconut source)
    assert show(mkComplex(1, -2)) == "1.0 :+ (-2.0)"  #252 (line in Coconut source)
    assert read("1.0 :+ 2.0") == mkComplex(1, 2)  #253 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_Complex)  #247 (line in Coconut source)


def test_IORef() -> None:  #256 (line in Coconut source)
    prog = (_coconut_op_U3e_U3e_U3e_U3d)(newIORef(0), (lambda ref: (_coconut_op_U3e_U3e_U3e_U3d)((_coconut_op_U3e_U3e_U3e)(  #257 (line in Coconut source)
        mapM_(lambda i: modifyIORef(ref, (_coconut_complex_partial(_coconut.operator.add, {1: i}, 2, ()))), range(10)),  #258 (line in Coconut source)
        atomicModifyIORef(ref, lambda x: (x * 2, x))),  #259 (line in Coconut source)
        (lambda old: (_coconut_op_U3e_U3e_U3e_U3d)((_coconut_op_U3e_U3e_U3e)(writeIORef(ref, 1000), readIORef(ref)), (lambda new: pure((old, new))))))))  #260 (line in Coconut source)
    assert unIO(prog) == (45, 1000)  #261 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_IORef)  #256 (line in Coconut source)


def test_Void() -> None:  #264 (line in Coconut source)
    try:  #265 (line in Coconut source)
        absurd(T.cast(T.NoReturn, None))  #266 (line in Coconut source)
    except TypeError:  #267 (line in Coconut source)
        pass  #268 (line in Coconut source)
    else:  #269 (line in Coconut source)
        assert False  #270 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_Void)  #264 (line in Coconut source)


def test_Traversable() -> None:  #273 (line in Coconut source)
    assert forA([1, 2], lambda x: Just(x)) == Just([1, 2])  #274 (line in Coconut source)
    assert mapAccumL(lambda acc, x: (acc + x, acc * x), 0, [1, 2, 3]) == (6, [0, 2, 9])  #275 (line in Coconut source)
    count_up = lambda i, x: (i + 1, (i, x))  #276 (line in Coconut source)
    assert mapAccumL(count_up, 0, Node("a", [Node("b"), Node("c")])) == (  #277 (line in Coconut source)
        3, T.cast(T.Any, Node)((0, "a"), [Node((1, "b")), Node((2, "c"))]))  #278 (line in Coconut source)
    assert mapAccumR(count_up, 0, {"a": 1, "b": 2}) == (2, {"a": (1, 1), "b": (0, 2)})  #280 (line in Coconut source)
    assert (mapAccumL(count_up, 0, Just("x")), mapAccumR(count_up, 0, (5, 6))) == (  #281 (line in Coconut source)
        (1, Just((0, "x"))), (2, ((1, 5), (0, 6))))  #282 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_Traversable)  #273 (line in Coconut source)
