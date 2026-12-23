#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x1fe6e6b7

# Compiled with Coconut version 3.4.0-post_dev36
# This file was compiled from ../../prelude-source/tests/test_containers2.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Tests for the newer parts of containers, array, stm, and deepseq (most of the examples are from their docs)."""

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
import io as _io  #4 (line in Coconut source)

import prelude.Control.Concurrent.STM.TArray as TA  #6 (line in Coconut source)
import prelude.Data.Array.IArray as A  #7 (line in Coconut source)
import prelude.Data.IntMap as IM  #8 (line in Coconut source)
import prelude.Data.IntSet as IS  #9 (line in Coconut source)
import prelude.Data.Map as M  #10 (line in Coconut source)
import prelude.Data.Map.Merge.Set.Strict as MSet  #11 (line in Coconut source)
import prelude.Data.Map.Merge.Strict as MM  #12 (line in Coconut source)
import prelude.Data.Sequence as Seq  #13 (line in Coconut source)
import prelude.Data.Set as S  #14 (line in Coconut source)
import prelude.Data.Set.Merge as SM  #15 (line in Coconut source)
from prelude import Just  #16 (line in Coconut source)
from prelude import Maybe  #16 (line in Coconut source)
from prelude import nothing  #16 (line in Coconut source)
from prelude import maybe  #16 (line in Coconut source)
from prelude import show  #16 (line in Coconut source)
from prelude import unIO  #16 (line in Coconut source)
from prelude import IO  #16 (line in Coconut source)
from prelude import toList  #16 (line in Coconut source)
from prelude import foldMap  #16 (line in Coconut source)
from prelude import seqM  #16 (line in Coconut source)
from prelude import fmap  #16 (line in Coconut source)
from prelude import lt  #16 (line in Coconut source)
from prelude import eq  #16 (line in Coconut source)
from prelude import _coconut_op_U21  #17 (line in Coconut source)
from prelude import _coconut_op_U21_U3f  #17 (line in Coconut source)
from prelude import _coconut_op_U21_U21  #17 (line in Coconut source)
from prelude.Control.Concurrent.STM import atomically  #18 (line in Coconut source)
from prelude.Control.Concurrent.STM import newTBQueueIO  #18 (line in Coconut source)
from prelude.Control.Concurrent.STM import newTVarIO  #18 (line in Coconut source)
from prelude.Control.Concurrent.STM import newTMVarIO  #18 (line in Coconut source)
from prelude.Control.Concurrent.STM.TBQueue import capacityTBQueue  #19 (line in Coconut source)
from prelude.Control.Concurrent.STM.TMVar import mkWeakTMVar  #20 (line in Coconut source)
from prelude.Control.Concurrent.STM.TVar import mkWeakTVar  #21 (line in Coconut source)
from prelude.Control.DeepSeq import rnf1  #22 (line in Coconut source)
from prelude.Control.DeepSeq import liftRnf  #22 (line in Coconut source)
from prelude.Control.DeepSeq import liftRnf2  #22 (line in Coconut source)
from prelude.Control.DeepSeq import Unit  #22 (line in Coconut source)
from prelude.Control.DeepSeq import _coconut_op_U3c_U24_U21_U21_U3e  #22 (line in Coconut source)
from prelude.Control.Monad.State import State  #23 (line in Coconut source)
from prelude.Control.Monad.State import get  #23 (line in Coconut source)
from prelude.Control.Monad.State import put  #23 (line in Coconut source)
from prelude.Control.Monad.State import runState  #23 (line in Coconut source)
from prelude.Data.Array.IO import newListArray  #24 (line in Coconut source)
from prelude.Data.Array.IO import hGetArray  #24 (line in Coconut source)
from prelude.Data.Array.IO import hPutArray  #24 (line in Coconut source)
from prelude.Data.Array.IO import getElems  #24 (line in Coconut source)
from prelude.Data.Array.IO import foldlMArray_  #24 (line in Coconut source)
from prelude.Data.Array.IO import foldrMArrayM_  #24 (line in Coconut source)
from prelude.Data.Array.IO import mapMArrayM_  #24 (line in Coconut source)
from prelude.Data.Graph import bcc  #33 (line in Coconut source)
from prelude.Data.Graph import buildG  #33 (line in Coconut source)
from prelude.Data.Graph import NECyclicSCC  #33 (line in Coconut source)
from prelude.Data.Graph import CyclicSCC  #33 (line in Coconut source)
from prelude.Data.Graph import AcyclicSCC  #33 (line in Coconut source)
from prelude.Data.Graph import flattenSCC1  #33 (line in Coconut source)
from prelude.Data.IORef import newIORef  #34 (line in Coconut source)
from prelude.Data.IORef import readIORef  #34 (line in Coconut source)
from prelude.Data.IORef import modifyIORef  #34 (line in Coconut source)
from prelude.Data.List.NonEmpty import NonEmpty  #35 (line in Coconut source)
from prelude.Data.Semigroup import Arg  #36 (line in Coconut source)
from prelude.Data.Sequence import _coconut_op_U3e_U3c  #37 (line in Coconut source)
from prelude.Data.Tree import Node  #38 (line in Coconut source)
from prelude.Data.Tree import PostOrder  #38 (line in Coconut source)
from prelude.Data.Tree import unfoldTreeM  #38 (line in Coconut source)
from prelude.Data.Tree import unfoldTreeM_BF  #38 (line in Coconut source)
from prelude.Data.Tree import levels  #38 (line in Coconut source)
from prelude.System.Mem.Weak import deRefWeak  #39 (line in Coconut source)
from prelude.tests.helpers import raised  #40 (line in Coconut source)


def test_indexing_operators() -> None:  #43 (line in Coconut source)
    m = M.fromList([(1, "a"), (2, "b")])  #44 (line in Coconut source)
    arr = A.listArray((1, 3), "xyz")  #45 (line in Coconut source)
    assert ((_coconut_op_U21)(m, 1), (_coconut_op_U21_U3f)(m, 2), (_coconut_op_U21_U3f)(m, 3)) == ("a", Just("b"), nothing)  #46 (line in Coconut source)
    assert ((_coconut_op_U21)(arr, 2), (_coconut_op_U21_U3f)(arr, 3), (_coconut_op_U21_U3f)(arr, 4)) == ("y", Just("z"), nothing)  #47 (line in Coconut source)
    assert ((_coconut_op_U21)([5, 6], 1), (_coconut_op_U21_U21)([5, 6], 1), (_coconut_op_U21_U3f)([5, 6], 2), (_coconut_op_U21_U3f)([5, 6], -1)) == (6, 6, nothing, nothing)  #48 (line in Coconut source)
    assert ((_coconut_op_U21)(count(), 10), (_coconut_op_U21_U3f)(Seq.fromList("ab"), 0)) == (10, Just("a"))  #49 (line in Coconut source)
    grid = A.listArray(((0, 0), (1, 1)), [1, 2, 3, 4])  #50 (line in Coconut source)
    assert ((_coconut_op_U21)(grid, (1, 0)), (_coconut_op_U21_U3f)(grid, (1, 0)), (_coconut_op_U21_U3f)(grid, (2, 0))) == (3, Just(3), nothing)  #51 (line in Coconut source)
    assert "Map.!" in str(raised(_coconut_implicit_lambda(lambda _=None: (_coconut_op_U21)(m, 3))))  #52 (line in Coconut source)
    assert (isinstance)(raised(_coconut_implicit_lambda(lambda _=None: (_coconut_op_U21)([1,], -1))), IndexError)  #53 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_indexing_operators)  #43 (line in Coconut source)


def test_map_construction() -> None:  #56 (line in Coconut source)
    collect = lambda x, old: maybe([x,], ([x,]).__add__, old)  #57 (line in Coconut source)
    assert M.fromListUpsert(collect, [(5, "a"), (5, "b"), (3, "c"), (3, "d"), (5, "e")]) == M.fromList(  #58 (line in Coconut source)
        [(3, ["d", "c"]), (5, ["e", "b", "a"])])  #59 (line in Coconut source)
    div6: _coconut.typing.Callable[[int], Maybe[int]] = lambda k: nothing if k == 0 else Just(6 // k)  #61 (line in Coconut source)
    assert M.fromSetA(div6, S.fromList([1, 2, 3, 4])) == Just(M.fromList([(1, 6), (2, 3), (3, 2), (4, 1)]))  #62 (line in Coconut source)
    assert M.fromSetA(div6, S.fromList([0, 1, 2])) == nothing  #63 (line in Coconut source)
    evens: _coconut.typing.Callable[[int], Maybe[str]] = lambda k: Just("a" * k) if k % 2 == 0 else nothing  #64 (line in Coconut source)
    assert M.fromSetMaybe(evens, S.fromList([1, 2, 3, 4])) == M.fromList([(2, "aa"), (4, "aaaa")])  #65 (line in Coconut source)
    assert M.fromSetMaybeA(lambda k: Just(evens(k)), S.fromList([1, 2])) == Just(M.fromList([(2, "aa"),]))  #66 (line in Coconut source)
    assert M.fromArgSet(S.fromList([Arg(3, "aaa"), Arg(5, "aaaaa")])) == M.fromList([(3, "aaa"), (5, "aaaaa")])  #67 (line in Coconut source)
    assert M.fromDescListWith((_coconut.operator.add), [(5, "a"), (5, "b"), (3, "b")]) == M.fromList([(3, "b"), (5, "ba")])  #68 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_map_construction)  #56 (line in Coconut source)


def test_map_updates() -> None:  #71 (line in Coconut source)
    inc = lambda n: maybe(1, (_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())), n)  #72 (line in Coconut source)
    m = M.fromList([("a", 1), ("c", 2)])  #73 (line in Coconut source)
    assert M.upsert(inc, "a", m) == M.fromList([("a", 2), ("c", 2)])  #74 (line in Coconut source)
    assert M.toList(M.upsert(inc, "b", m)) == [("a", 1), ("b", 1), ("c", 2)]  #75 (line in Coconut source)
    assert M.pop("a", m) == Just((1, M.fromList([("c", 2),]))) and M.pop("b", m) == nothing  #76 (line in Coconut source)
    diff = M.differenceWithKey(  #77 (line in Coconut source)
        lambda k, x, y: Just(f"{k}:{x}|{y}") if x == "b" else nothing,  #78 (line in Coconut source)
        M.fromList([(5, "a"), (3, "b")]),  #79 (line in Coconut source)
        M.fromList([(5, "A"), (3, "B"), (10, "C")]))  #80 (line in Coconut source)
    assert diff == M.singleton(3, "3:b|B")  #82 (line in Coconut source)
    sym = M.symmetricDifference(M.fromList(zip([0, 2, 4, 6], "qbwo")), M.fromList(zip([0, 3, 6, 9], "erts")))  #83 (line in Coconut source)
    assert M.toList(sym) == [(2, "b"), (3, "r"), (4, "w"), (9, "s")]  #84 (line in Coconut source)
    assert (  #85 (line in Coconut source)
        M.traverseMaybeWithKey(lambda k, x: Just(Just(k) if x else nothing), M.fromList([(1, True), (2, False)]))  #86 (line in Coconut source)
        == Just(M.fromList([(1, 1),])))  #87 (line in Coconut source)
    assert M.filterKeys((_coconut_complex_partial(_coconut.operator.gt, {1: 4}, 2, ())), M.fromList([(5, "a"), (3, "b")])) == M.singleton(5, "a")  #89 (line in Coconut source)
    assert M.mapAssocsMonotonic(lambda k, x: (k + 1, x * 2), M.fromList([(1, "a"),])) == M.singleton(2, "aa")  #90 (line in Coconut source)
    assert M.isProperSubmapOfBy((_coconut.operator.le), M.fromList([(1, 1),]), M.fromList([(1, 1), (2, 2)]))  #91 (line in Coconut source)
    assert not M.isProperSubmapOfBy((_coconut.operator.eq), M.fromList([(1, 1),]), M.fromList([(1, 1),]))  #92 (line in Coconut source)
    assert M.valid(M.fromAscList([(5, "a"), (3, "b")])) and not M.valid({5: "a", 3: "b"})  #93 (line in Coconut source)
    assert IM.compareSize(IM.fromList([(1, 1),]), 2) == lt and IM.pop(1, IM.fromList([(1, 2),])) == Just((2, IM.empty))  #94 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_map_updates)  #71 (line in Coconut source)


def test_sets() -> None:  #97 (line in Coconut source)
    evens, threes = S.fromList([0, 2, 4, 6]), S.fromList([0, 3, 6, 9])  #98 (line in Coconut source)
    assert S.symmetricDifference(evens, threes) == S.fromList([2, 3, 4, 9])  #99 (line in Coconut source)
    assert S.pop(2, evens) == Just(S.fromList([0, 4, 6])) and S.pop(1, evens) == nothing  #100 (line in Coconut source)
    assert S.intersections([evens, threes, {6, 7}]) == S.fromList([6,])  #101 (line in Coconut source)
    both = S.Intersection(evens).__mappend__(S.Intersection(threes))  #102 (line in Coconut source)
    assert both == S.Intersection(S.fromList([0, 6]))  #103 (line in Coconut source)
    assert S.filterA(lambda x: Just(x > 2), evens) == Just(S.fromList([4, 6]))  #104 (line in Coconut source)
    assert S.filterA(lambda x: [True, False], {1}) == [S.fromList([1,]), S.empty]  #105 (line in Coconut source)
    assert S.mapMaybe(lambda x: Just(x // 2) if x else nothing, evens) == S.fromList([1, 2, 3])  #106 (line in Coconut source)
    assert IS.fromRange((3, 6)) == IS.fromList([3, 4, 5, 6]) and IS.fromRange((3, 2)) == IS.empty  #107 (line in Coconut source)
    assert IS.compareSize(IS.fromRange((1, 3)), 3) == eq and IS.deleteFindMin(IS.fromList([2, 1])) == (  #108 (line in Coconut source)
        1, IS.fromList([2,]))  #109 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_sets)  #97 (line in Coconut source)


def test_merging_sets() -> None:  #113 (line in Coconut source)
    s1, s2 = S.fromList(range(2, 13, 2)), S.fromList([3, 6, 9, 12])  #114 (line in Coconut source)
    assert (  #115 (line in Coconut source)
        SM.merge(SM.filterMissing(_coconut_partial((_coconut.operator.eq), 2)), SM.filterMissing(_coconut_partial((_coconut.operator.eq), 3)), SM.filterMatched(_coconut_partial((_coconut.operator.eq), 6)), s1, s2)  #116 (line in Coconut source)
        == S.fromList([2, 3, 6]))  #117 (line in Coconut source)
    assert SM.merge(SM.dropMissing, SM.preserveMissing, SM.dropMatched, s1, s2) == S.difference(s2, s1)  #119 (line in Coconut source)
    seen = unIO(newIORef([]))  #120 (line in Coconut source)
    keep = lambda k: modifyIORef(seen, (_coconut_complex_partial(_coconut.operator.add, {1: [k,]}, 2, ()))).__fmap__(_coconut_implicit_lambda(lambda _=None: k % 3 == 0))  #121 (line in Coconut source)
    assert (  #122 (line in Coconut source)
        unIO(SM.mergeA(SM.filterAMissing(keep), SM.dropMissing, SM.filterAMatched(keep), {4, 9, 6}, {6, 1}))  #123 (line in Coconut source)
        == S.fromList([6, 9]))  #124 (line in Coconut source)
    assert unIO(readIORef(seen)) == [4, 6, 9]  #126 (line in Coconut source)
    assert SM.runWhenMissing(SM.filterAMissing(lambda x: Just(x > 1)), 1) == Just(False)  #127 (line in Coconut source)
    m = M.fromList([(1, "a"), (2, "b")])  #128 (line in Coconut source)
    assert MSet.merge(MSet.dropMissing, MSet.generateMissingSet(show), MSet.preserveMatched, m, {2, 3}) == M.fromList(  #129 (line in Coconut source)
        [(2, "b"), (3, "3")])  #130 (line in Coconut source)
    assert MSet.mergeA(MSet.preserveMissing, MSet.generateAMissingSet(lambda k: Just("new")), MSet.traverseMatched(lambda k, x: Just(x * k)), m, {2, 3}) == Just(  #132 (line in Coconut source)
        M.fromList([(1, "a"), (2, "bb"), (3, "new")]))  #133 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_merging_sets)  #113 (line in Coconut source)


def test_merge_tactics() -> None:  #137 (line in Coconut source)
    m1, m2 = M.fromList([(1, 1), (2, 2)]), M.fromList([(2, 10), (3, 30)])  #138 (line in Coconut source)
    add = MM.zipWithMatched(lambda k, x, y: x + y)  #139 (line in Coconut source)
    assert MM.merge(MM.preserveMissing, fmap((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())), MM.preserveMissing), fmap((_coconut_minus), add), m1, m2) == M.fromList(  #140 (line in Coconut source)
        [(1, 1), (2, -12), (3, 31)])  #141 (line in Coconut source)
    assert MM.merge(MM.preserveMissing, MM.preserveMissing, MM.dropMatched, m1, m2) == M.symmetricDifference(m1, m2)  #143 (line in Coconut source)
    assert (  #144 (line in Coconut source)
        MM.merge(  #145 (line in Coconut source)
            MM.lmapWhenMissing((_coconut_complex_partial(_coconut.operator.mul, {1: 2}, 2, ())), MM.preserveMissing),  #146 (line in Coconut source)
            MM.dropMissing,  #147 (line in Coconut source)
            MM.contramapFirstWhenMatched((_coconut_complex_partial(_coconut.operator.mul, {1: 3}, 2, ())), MM.contramapSecondWhenMatched((_coconut_minus), add)),  #148 (line in Coconut source)
            m1,  #149 (line in Coconut source)
            m2)  #150 (line in Coconut source)
        == M.fromList([(1, 2), (2, -4)]))  #152 (line in Coconut source)
    halves = MM.whenMissing(lambda k, x: Just(Just(x // 2) if x % 2 == 0 else nothing))  #154 (line in Coconut source)
    assert (  #155 (line in Coconut source)
        MM.mergeA(  #156 (line in Coconut source)
            MM.mapWhenMissing(show, halves), MM.dropMissing, MM.dropMatched, M.fromList([(1, 4), (2, 5)]), M.empty)  #157 (line in Coconut source)
        == Just(M.fromList([(1, "2"),])))  #159 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_merge_tactics)  #137 (line in Coconut source)


def test_sequences() -> None:  #163 (line in Coconut source)
    s = Seq.fromList(range(5))  #164 (line in Coconut source)
    assert (Seq.takeR(2, s), Seq.dropR(2, s)) == (Seq.Seq(3, 4), Seq.Seq(0, 1, 2)) == Seq.splitAtR(2, s)[::-1]  #165 (line in Coconut source)
    assert (Seq.takeR(-1, s), Seq.dropR(9, s), Seq.takeR(9, s)) == (Seq.empty, Seq.empty, s)  #166 (line in Coconut source)
    assert (_coconut_op_U3e_U3c)(Seq.Seq(1), Seq.Seq(2, 3)) == Seq.Seq(1, 2, 3)  #167 (line in Coconut source)
    assert Seq.mapMaybe(lambda x: Just(-x) if x > 2 else nothing, s) == Seq.Seq(-3, -4)  #168 (line in Coconut source)
    assert Seq.zipWith4(lambda a, b, c, d: a + b + c + d, s, s, s, Seq.Seq(1, 1)) == Seq.Seq(1, 4)  #169 (line in Coconut source)
    assert Seq.fromArray(A.listArray((1, 2), "ab")) == Seq.Seq("a", "b")  #170 (line in Coconut source)
    assert Seq.unstableSortOn(len, Seq.Seq("alligator", "monkey", "zebra")) == Seq.Seq("zebra", "monkey", "alligator")  #171 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_sequences)  #163 (line in Coconut source)


@_coconut_tco  #174 (line in Coconut source)
def numbered(depth: int) -> State[int, (_coconut.typing.Tuple[int, T.List[int]])]:  #174 (line in Coconut source)
    """Labels a node with the order it was reached in."""  #175 (line in Coconut source)
    return _coconut_tail_call_of(get.__bind__)(lambda n: put(n + 1).__fmap__(_coconut_implicit_lambda(lambda _=None: (n, [depth - 1,] * 2 if depth else []))))  #176 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(numbered)  #174 (line in Coconut source)


def test_trees() -> None:  #179 (line in Coconut source)
    deep, broad = (runState(build(numbered, 2), 0) for build in (unfoldTreeM, unfoldTreeM_BF))  #180 (line in Coconut source)
    assert levels(deep[0]) == [[0,], [1, 4], [2, 3, 5, 6]]  #181 (line in Coconut source)
    assert levels(broad[0]) == [[0,], [1, 2], [3, 4, 5, 6]] and broad[1] == 7  #182 (line in Coconut source)
    tree = Node(1, [Node(2, [Node(3),]), Node(4)])  #183 (line in Coconut source)
    assert toList(PostOrder(tree)) == [3, 2, 4, 1]  #184 (line in Coconut source)
    seen = unIO(newIORef([]))  #185 (line in Coconut source)
    visit = lambda x: modifyIORef(seen, (_coconut_complex_partial(_coconut.operator.add, {1: [x,]}, 2, ()))).__fmap__(_coconut_implicit_lambda(lambda _=None: x * 2))  #186 (line in Coconut source)
    assert unIO(PostOrder(tree).__traverse__(visit)) == PostOrder(fmap((_coconut_complex_partial(_coconut.operator.mul, {1: 2}, 2, ())), tree))  #187 (line in Coconut source)
    assert unIO(readIORef(seen)) == [3, 2, 4, 1]  #188 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_trees)  #179 (line in Coconut source)


@_coconut_tco  #191 (line in Coconut source)
def undirected(bounds: (_coconut.typing.Tuple[int, int]), edges: _coconut.typing.Sequence[(_coconut.typing.Tuple[int, int])]) -> T.Any:  #191 (line in Coconut source)
    return _coconut_tail_call_of(buildG)(bounds, [e for v, w in edges for e in ((v, w), (w, v))])  #191 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(undirected)  #191 (line in Coconut source)


def test_biconnected_components() -> None:  #194 (line in Coconut source)
# two triangles that share vertex 2, and an edge hanging off vertex 4
    g = undirected((0, 6), [(0, 1), (1, 2), (2, 0), (2, 3), (3, 4), (4, 2), (4, 5)])  #196 (line in Coconut source)
    trees = bcc(g)  #197 (line in Coconut source)
    comps = [sorted(vs) for t in trees for vs in toList(t)]  #198 (line in Coconut source)
    assert sorted(comps) == [[0, 1, 2], [2, 3, 4], [4, 5]]  #199 (line in Coconut source)
    assert len(trees) == 1 and sorted(trees[0].rootLabel) == [0, 1, 2]  #200 (line in Coconut source)
# a long path is a component per edge (and doesn't overflow the stack)
    path = undirected((0, 3000), [(n, n + 1) for n in range(3000)])  #202 (line in Coconut source)
    assert sum((len(list(toList(t))) for t in bcc(path))) == 3000  #203 (line in Coconut source)
    assert NECyclicSCC(NonEmpty(1, [2,])) == CyclicSCC([1, 2])  #204 (line in Coconut source)
    assert flattenSCC1(CyclicSCC([1, 2])) == NonEmpty(1, [2,]) and flattenSCC1(AcyclicSCC(3)) == NonEmpty(3, [])  #205 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_biconnected_components)  #194 (line in Coconut source)


def test_arrays() -> None:  #208 (line in Coconut source)
    squares = A.genArray((1, 4), (_coconut_complex_partial(_coconut.operator.pow, {1: 2}, 2, ())))  #209 (line in Coconut source)
    assert A.elems(squares) == [1, 4, 9, 16]  #210 (line in Coconut source)
    assert A.foldrArray((_coconut_minus), 0, squares) == 1 - (4 - (9 - 16)) and A.foldlArray((_coconut_minus), 0, squares) == -30  #211 (line in Coconut source)
    assert A.foldlArrayM_(lambda acc, x: Just(acc + x) if x < 10 else nothing, 0, squares) == nothing  #212 (line in Coconut source)
    assert A.traverseArray_(lambda x: Just(x), squares) == Just(())  #213 (line in Coconut source)
    arr = unIO(newListArray((0, 3), [1, 2, 3, 4]))  #214 (line in Coconut source)
    assert unIO(foldlMArray_((_coconut.operator.add), 0, arr)) == 10  #215 (line in Coconut source)
    total = unIO(newIORef(0))  #216 (line in Coconut source)
    unIO(mapMArrayM_(lambda x: modifyIORef(total, (_coconut_complex_partial(_coconut.operator.add, {1: x}, 2, ()))), arr))  #217 (line in Coconut source)
    assert unIO(readIORef(total)) == 10  #218 (line in Coconut source)
    assert unIO(foldrMArrayM_(lambda x, acc: IO.__pure__(acc + [x,]), [], arr)) == [4, 3, 2, 1]  #219 (line in Coconut source)
    out = _io.BytesIO()  #220 (line in Coconut source)
    unIO(hPutArray(out, arr, 3))  #221 (line in Coconut source)
    assert out.getvalue() == b"\x01\x02\x03"  #222 (line in Coconut source)
    assert unIO(hGetArray(_io.BytesIO(b"\xff\xfe"), arr, 4)) == 2  #223 (line in Coconut source)
    assert unIO(getElems(arr)) == [255, 254, 3, 4]  #224 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_arrays)  #208 (line in Coconut source)


def test_stm_arrays() -> None:  #227 (line in Coconut source)
    arr = unIO(atomically(TA.newListArray((1, 3), [1, 2, 3])))  #228 (line in Coconut source)
    unIO(atomically((seqM)(TA.writeArray(arr, 1, 10), TA.modifyArray(arr, 3, (_coconut_complex_partial(_coconut.operator.mul, {1: 2}, 2, ()))))))  #229 (line in Coconut source)
    assert unIO(atomically(TA.getElems(arr))) == [10, 2, 6]  #230 (line in Coconut source)
    assert unIO(atomically(TA.getAssocs(arr))) == [(1, 10), (2, 2), (3, 6)]  #231 (line in Coconut source)
    assert unIO(atomically(TA.freeze(arr))) == A.listArray((1, 3), [10, 2, 6])  #232 (line in Coconut source)
    unset = unIO(atomically(TA.newArray_((0, 1))))  #233 (line in Coconut source)
    assert "undefined array element" in str(raised(_coconut_implicit_lambda(lambda _=None: unIO(atomically(TA.readArray(unset, 0))))))  #234 (line in Coconut source)
# a transaction that fails changes nothing
    raised(_coconut_implicit_lambda(lambda _=None: unIO(atomically((seqM)(TA.writeArray(arr, 1, 0), TA.writeArray(arr, 9, 0))))))  #236 (line in Coconut source)
    assert unIO(atomically(TA.readArray(arr, 1))) == 10  #237 (line in Coconut source)
    assert capacityTBQueue(unIO(newTBQueueIO(5))) == 5  #238 (line in Coconut source)
    tvar, tmvar = unIO(newTVarIO(1)), unIO(newTMVarIO(1))  #239 (line in Coconut source)
    assert unIO(deRefWeak(unIO(mkWeakTVar(tvar, IO.__pure__(()))))) == Just(tvar)  #240 (line in Coconut source)
    assert unIO(deRefWeak(unIO(mkWeakTMVar(tmvar, IO.__pure__(()))))) == Just(tmvar)  #241 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_stm_arrays)  #227 (line in Coconut source)


def test_deepseq() -> None:  #244 (line in Coconut source)
    log: T.List[T.Any] = []  #245 (line in Coconut source)
    liftRnf(log.append, Just(1))  #246 (line in Coconut source)
    liftRnf2(log.append, (lambda x: log.append(-x)), (1, 2))  #247 (line in Coconut source)
    assert log == [1, 1, -2]  #248 (line in Coconut source)
    assert rnf1([map(log.append, [5,]),]) is None and log[-1] == 5  #249 (line in Coconut source)
    assert foldMap(const(Unit()), [1, 2]) == Unit()  #250 (line in Coconut source)
# <$!!> maps over a dict's values, as the prelude's fmap does
    assert ((_coconut_op_U3c_U24_U21_U21_U3e)((lambda x: map((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())), x)), {"a": [1,]})) == {"a": [2,]}  #252 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_deepseq)  #244 (line in Coconut source)
