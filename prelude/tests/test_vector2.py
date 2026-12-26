#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x226b9634

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../prelude-source/tests/test_vector2.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Tests for the rest of the vector package, and split's and unordered-containers' last functions."""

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
from __coconut__ import *  # pyright: ignore[reportAssignmentType]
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



import prelude.Data.HashMap.Strict as HM  #3 (line in Coconut source)
import prelude.Data.HashSet as HS  #4 (line in Coconut source)
import prelude.Data.Vector as V  #5 (line in Coconut source)
import prelude.Data.Vector.Mutable as MV  #6 (line in Coconut source)
import prelude.Data.Vector.Unboxed as VU  #7 (line in Coconut source)
import prelude.Data.Vector.Unboxed.Mutable as VUM  #8 (line in Coconut source)
from prelude import Just  #9 (line in Coconut source)
from prelude import nothing  #9 (line in Coconut source)
from prelude import Left  #9 (line in Coconut source)
from prelude import Right  #9 (line in Coconut source)
from prelude import IO  #9 (line in Coconut source)
from prelude import bind  #9 (line in Coconut source)
from prelude import compare  #9 (line in Coconut source)
from prelude import lt  #9 (line in Coconut source)
from prelude import eq  #9 (line in Coconut source)
from prelude import gt  #9 (line in Coconut source)
from prelude.Data.Ord import comparing  #10 (line in Coconut source)
from prelude.base.io import unIO  #11 (line in Coconut source)
from prelude.Control.Monad.ST import runST  #12 (line in Coconut source)
from prelude.Data.List.Split import split  #13 (line in Coconut source)
from prelude.Data.List.Split import splitOn  #13 (line in Coconut source)
from prelude.Data.List.Split import onSublist  #13 (line in Coconut source)
from prelude.Data.List.Split import oneOf  #13 (line in Coconut source)
from prelude.Data.List.Split import dropDelims  #13 (line in Coconut source)
from prelude.Data.List.Split import mapSplitter  #13 (line in Coconut source)
from prelude.Data.List.Split import startsWithOneOf  #13 (line in Coconut source)
from prelude.Data.List.Split import endsWithOneOf  #13 (line in Coconut source)
from prelude.Data.List.Split import chop  #13 (line in Coconut source)


def _coconut_lambda_0(x: int) -> int:  #26 (line in Coconut source)
    return abs(x)  #26 (line in Coconut source)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_0)  #26 (line in Coconut source)



_by_size = _coconut_partial(comparing, _coconut_lambda_0)  #26 (line in Coconut source)


def test_monadic_construction() -> None:  #29 (line in Coconut source)
    assert V.replicateM(2, [0, 1]) == [(0, 0), (0, 1), (1, 0), (1, 1)]  #30 (line in Coconut source)
    assert V.generateM(3, lambda i: Just(i * i)) == Just((0, 1, 4))  #31 (line in Coconut source)
    assert V.generateM(3, lambda i: Just(i) if i < 2 else nothing) == nothing  #32 (line in Coconut source)
    assert V.iterateNM(4, lambda x: Just(x * 2), 1) == Just((1, 2, 4, 8))  #33 (line in Coconut source)
    assert unIO(V.iterateNM(0, lambda x: IO(lambda: x), 1)) == ()  #34 (line in Coconut source)
    assert V.unfoldrM(lambda n: Just(Just((n, n - 1)) if n > 0 else nothing), 3) == Just(  #35 (line in Coconut source)
        (3, 2, 1))  #36 (line in Coconut source)
    assert V.unfoldrNM(2, lambda n: Just(Just((n, n - 1))), 3) == Just((3, 2))  #38 (line in Coconut source)
    assert V.unfoldrExactNM(3, lambda n: Just((n, n * 2)), 1) == Just((1, 2, 4))  #39 (line in Coconut source)
    assert V.constructrN(3, len) == (2, 1, 0)  #40 (line in Coconut source)
    assert ((bind)(V.indexM((1, 2), 1), (lambda x: Just(x + 1)))) == Just(3)  #41 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_monadic_construction)  #29 (line in Coconut source)


def test_monadic_construction_is_stack_safe() -> None:  #44 (line in Coconut source)
    assert (  #45 (line in Coconut source)
        unIO(V.unfoldrM(lambda n: IO(lambda: Just((n, n + 1)) if n < 5000 else nothing), 0))  #46 (line in Coconut source)
        == tuple(range(5000)))  #47 (line in Coconut source)
    assert len(unIO(V.iterateNM(5000, lambda x: IO(lambda: x + 1), 0))) == 5000  #49 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_monadic_construction_is_stack_safe)  #44 (line in Coconut source)


def test_updates_and_zips() -> None:  #52 (line in Coconut source)
    assert V.update_((1, 2, 3), (0, 2), (10, 30)) == (10, 2, 30)  #53 (line in Coconut source)
    assert V.accumulate_((_coconut.operator.add), (1, 2, 3), (0, 0, 2), (1, 1, 5)) == (3, 2, 8)  #54 (line in Coconut source)
    assert V.zipWith4(lambda a, b, c, d: a + b + c + d, (1, 2), (3, 4), (5, 6), (7, 8)) == (  #55 (line in Coconut source)
        16, 20)  #56 (line in Coconut source)
    assert V.izipWith3(lambda i, a, b, c: i * (a + b + c), (1, 1), (1, 1), (1, 1)) == (0, 3)  #58 (line in Coconut source)
    assert V.unzip4(V.zip4((1, 2), (3, 4), (5, 6), (7, 8))) == (  #59 (line in Coconut source)
        (1, 2), (3, 4), (5, 6), (7, 8))  #60 (line in Coconut source)
    assert V.unzip4(()) == ((), (), (), ())  #62 (line in Coconut source)
    assert V.zipWithM(lambda x, y: Just(x / y) if y else nothing, (1, 2), (1, 2)) == Just(  #63 (line in Coconut source)
        (1, 1))  #64 (line in Coconut source)
    assert (  #66 (line in Coconut source)
        V.izipWithM(lambda _, x, y: Just(x / y) if y else nothing, (1, 2), (1, 0))  #67 (line in Coconut source)
        == nothing)  #68 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_updates_and_zips)  #52 (line in Coconut source)


def test_filters() -> None:  #72 (line in Coconut source)
    assert V.filterM(lambda _: [True, False], (1, 2)) == [(1, 2), (1,), (2,), ()]  #73 (line in Coconut source)
    assert V.mapMaybeM(lambda x: Just(Just(x) if x > 1 else nothing), (1, 2)) == Just((2,))  #74 (line in Coconut source)
    assert V.partitionWith(lambda x: Left(x) if x % 2 else Right(str(x)), (1, 2, 3)) == (  #75 (line in Coconut source)
        (1, 3), ("2",))  #76 (line in Coconut source)
    assert V.spanR((_coconut_complex_partial(_coconut.operator.gt, {1: 4}, 2, ())), tuple(range(10))) == ((5, 6, 7, 8, 9), (0, 1, 2, 3, 4))  #78 (line in Coconut source)
    assert V.breakR((_coconut_complex_partial(_coconut.operator.lt, {1: 5}, 2, ())), tuple(range(10))) == ((5, 6, 7, 8, 9), (0, 1, 2, 3, 4))  #79 (line in Coconut source)
    assert V.group((1, 1, 2, 1)) == [(1, 1), (2,), (1,)]  #80 (line in Coconut source)
    assert V.findIndexR((_coconut_complex_partial(_coconut.operator.lt, {1: 3}, 2, ())), (1, 2, 3, 1)) == Just(3)  #81 (line in Coconut source)
    assert V.findIndexR((_coconut_complex_partial(_coconut.operator.gt, {1: 3}, 2, ())), (1, 2, 3, 1)) == nothing  #82 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_filters)  #72 (line in Coconut source)


def test_folds_and_scans() -> None:  #85 (line in Coconut source)
    assert V.foldMap(lambda x: [x, x], (1, 2)) == [1, 1, 2, 2]  #86 (line in Coconut source)
    assert V.maximumOn(abs, (1, -3, 3)) == -3  #87 (line in Coconut source)
    assert V.minimumOn(abs, (2, -1, 1)) == -1  #88 (line in Coconut source)
    assert V.maxIndexBy(_by_size, (1, -3, 3)) == 1  #89 (line in Coconut source)
    assert V.minIndexBy(_by_size, (2, -1, 1)) == 1  #90 (line in Coconut source)
    assert V.ifoldM(lambda acc, i, x: Just(acc + i * x), 0, (5, 6, 7)) == Just(20)  #91 (line in Coconut source)
    assert V.fold1M(lambda x, y: Just(x - y), (10, 2, 3)) == Just(5)  #92 (line in Coconut source)
    assert V.foldM_(lambda x, y: Just(x + y), 0, (1, 2)) == Just(())  #93 (line in Coconut source)
    assert V.scanr((_coconut.operator.add), 0, (1, 2, 3)) == (6, 5, 3, 0)  #94 (line in Coconut source)
    assert V.prescanr((_coconut.operator.add), 0, (1, 2, 3)) == (5, 3, 0)  #95 (line in Coconut source)
    assert V.postscanr((_coconut.operator.add), 0, (1, 2, 3)) == (6, 5, 3)  #96 (line in Coconut source)
    assert V.iscanr(lambda i, x, acc: i * x + acc, 0, (1, 2, 3)) == (8, 8, 6, 0)  #97 (line in Coconut source)
    assert V.eqBy(lambda x, y: str(x) == y, (1, 2), ("1", "2"))  #98 (line in Coconut source)
    assert not V.eqBy((_coconut.operator.eq), (1, 2), (1,))  #99 (line in Coconut source)
    assert [V.cmpBy(compare, (1, 2), v) for v in [(1, 3), (1,), (1, 2)]] == [lt, gt, eq]  #100 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_folds_and_scans)  #85 (line in Coconut source)


def test_mutable() -> None:  #103 (line in Coconut source)
    mv = runST(MV.generateM(4, lambda i: IO(lambda: i)))  #104 (line in Coconut source)
    runST(MV.modifyM(mv, lambda x: IO(lambda: x * 10), 1))  #105 (line in Coconut source)
    assert runST(MV.freeze(mv)) == (0, 10, 2, 3)  #106 (line in Coconut source)
    assert runST(MV.foldr(lambda x, acc: [x,] + acc, [], mv)) == [0, 10, 2, 3]  #107 (line in Coconut source)
    assert runST(MV.ifoldr(lambda i, x, acc: i * x + acc, 0, mv)) == 23  #108 (line in Coconut source)
    assert runST(MV.foldM(lambda acc, x: IO(lambda: acc - x), 0, mv)) == -15  #109 (line in Coconut source)
    assert runST(MV.foldrM(lambda x, acc: IO(lambda: x - acc), 0, mv)) == -11  #110 (line in Coconut source)
    assert MV.overlaps(MV.take(2, mv), MV.drop(1, mv))  #111 (line in Coconut source)
    assert not MV.overlaps(MV.take(2, mv), MV.drop(2, mv))  #112 (line in Coconut source)
    assert not MV.overlaps(mv, runST(MV.clone(mv)))  #113 (line in Coconut source)
    runST(MV.clear(mv))  #114 (line in Coconut source)
    assert runST(MV.freeze(mv)) == (None,) * 4  #115 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_mutable)  #103 (line in Coconut source)


def test_permutations() -> None:  #118 (line in Coconut source)
    mv = runST(MV.thaw((1, 3, 2)))  #119 (line in Coconut source)
    assert runST(MV.prevPermutation(mv))  #120 (line in Coconut source)
    assert runST(MV.freeze(mv)) == (1, 2, 3)  #121 (line in Coconut source)
    assert not runST(MV.prevPermutation(mv))  #122 (line in Coconut source)
    assert runST(MV.nextPermutationBy(lambda x, y: compare(y, x), mv)) is False  #123 (line in Coconut source)
    assert runST(MV.prevPermutationBy(lambda x, y: compare(y, x), mv))  #124 (line in Coconut source)
    assert runST(MV.freeze(mv)) == (1, 3, 2)  #125 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_permutations)  #118 (line in Coconut source)


def test_other_vectors() -> None:  #128 (line in Coconut source)
    assert VU.map((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())), VU.fromList([1, 2])) == (2, 3)  #129 (line in Coconut source)
    assert runST((fmap)(VUM.length, VUM.replicate(2, 0))) == 2  #130 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_other_vectors)  #128 (line in Coconut source)


def test_split() -> None:  #133 (line in Coconut source)
    assert split(startsWithOneOf("ABC"), "xAyBz") == ["x", "Ay", "Bz"]  #134 (line in Coconut source)
    assert split(endsWithOneOf(",;"), "a,b;c") == ["a,", "b;", "c"]  #135 (line in Coconut source)
    assert split(dropDelims(mapSplitter(abs, onSublist([1, 2]))), [5, -1, 2, 6]) == [  #136 (line in Coconut source)
        [5,], [6,]]  #137 (line in Coconut source)
    assert split(dropDelims(mapSplitter(str.lower, oneOf("x"))), "aXbxc") == [  #139 (line in Coconut source)
        "a", "b", "c"]  #140 (line in Coconut source)
    assert chop(lambda xs: (sum(xs[:2]), xs[2:]), [1, 2, 3, 4, 5]) == [3, 7, 5]  #142 (line in Coconut source)
    assert splitOn("..", "a..b") == ["a", "b"]  #143 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_split)  #133 (line in Coconut source)


def test_hash_containers() -> None:  #146 (line in Coconut source)
    m = HM.fromList([(1, "a"), (2, "b")])  #147 (line in Coconut source)
    assert HM.lookupKey(True, m) == Just(1)  #148 (line in Coconut source)
    assert HM.lookupKey(3, m) == nothing  #149 (line in Coconut source)
    assert (  #150 (line in Coconut source)
        HM.differenceWithKey(  #151 (line in Coconut source)
            lambda k, x, y: Just(x + y) if k == 1 else nothing, m, {1: "!", 2: "?"})  #152 (line in Coconut source)
        == {1: "a!"})  #154 (line in Coconut source)
    assert HM.disjoint(m, {3: 0})  #156 (line in Coconut source)
    assert HS.disjoint(HS.fromList([1,]), HS.fromList([2,]))  #157 (line in Coconut source)
    assert HS.lookupElement(1.0, HS.fromList([1,])) == Just(1)  #158 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_hash_containers)  #146 (line in Coconut source)
