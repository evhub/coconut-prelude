#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x9af28666

# Compiled with Coconut version 3.4.0-post_dev44
# This file was compiled from ../../prelude-source/tests/test_stm_containers.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Tests for StmContainers, and Focus, ListT, and DeferredFolds.UnfoldlM, which they're built on."""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev44', '39', True)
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
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _coconut_except_star, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_SupportsLt, _coconut_SupportsLe, _coconut_SupportsGt, _coconut_SupportsGe, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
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



import random  #3 (line in Coconut source)
if TYPE_CHECKING:  #4 (line in Coconut source)
    import typing as T  #4 (line in Coconut source)
else:  #4 (line in Coconut source)
    try:  #4 (line in Coconut source)
        T = _coconut.typing  #4 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #4 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #4 (line in Coconut source)

import pytest  #6 (line in Coconut source)

import prelude.Control.Foldl as L  #8 (line in Coconut source)
import prelude.DeferredFolds.UnfoldlM as U  #9 (line in Coconut source)
import prelude.Focus as F  #10 (line in Coconut source)
from prelude import ListT  #11 (line in Coconut source)
from prelude.StmContainers import Bimap  #12 (line in Coconut source)
from prelude.StmContainers import Map  #13 (line in Coconut source)
from prelude.StmContainers import Multimap  #14 (line in Coconut source)
from prelude.StmContainers import Set  #15 (line in Coconut source)
from prelude import IO  #16 (line in Coconut source)
from prelude import Just  #16 (line in Coconut source)
from prelude import alt  #16 (line in Coconut source)
from prelude import empty  #16 (line in Coconut source)
from prelude import nothing  #16 (line in Coconut source)
from prelude import pure  #16 (line in Coconut source)
from prelude import unIO  #16 (line in Coconut source)
from prelude import _coconut_op_U3c_U2a  #17 (line in Coconut source)
from prelude import _coconut_op_U3e_U3e_U3e  #17 (line in Coconut source)
from prelude import _coconut_op_U3e_U3e_U3e_U3d  #17 (line in Coconut source)
from prelude.base.do_notation import do  #18 (line in Coconut source)
from prelude.Control.Concurrent import forkIO  #19 (line in Coconut source)
from prelude.Control.Concurrent.MVar import newEmptyMVar  #20 (line in Coconut source)
from prelude.Control.Concurrent.MVar import newMVar  #20 (line in Coconut source)
from prelude.Control.Concurrent.MVar import putMVar  #20 (line in Coconut source)
from prelude.Control.Concurrent.MVar import takeMVar  #20 (line in Coconut source)
from prelude.Control.Monad.Morph import embed  #21 (line in Coconut source)
from prelude.Control.Monad.Morph import hoist  #21 (line in Coconut source)
from prelude.Control.Monad.STM import STM  #22 (line in Coconut source)
from prelude.Control.Monad.STM import atomically  #22 (line in Coconut source)
from prelude.Control.Monad.STM import newTVar  #22 (line in Coconut source)
from prelude.Control.Monad.STM import readTVar  #22 (line in Coconut source)
from prelude.Control.Monad.STM import retry  #22 (line in Coconut source)
from prelude.Control.Monad.Trans import lift  #23 (line in Coconut source)
from prelude.Control.Monad.State import state  #24 (line in Coconut source)
from prelude.Data.Functor.Identity import Identity  #25 (line in Coconut source)
from prelude.Data.Functor.Identity import runIdentity  #25 (line in Coconut source)
from prelude.Data.IORef import modifyIORef  #26 (line in Coconut source)
from prelude.Data.IORef import newIORef  #26 (line in Coconut source)
from prelude.Data.IORef import readIORef  #26 (line in Coconut source)


@_coconut_tco  #29 (line in Coconut source)
def run(stm: T.Any) -> T.Any:  #29 (line in Coconut source)
    return _coconut_tail_call_of(unIO)(atomically(stm))  #29 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(run)  #29 (line in Coconut source)


@_coconut_tco  #32 (line in Coconut source)
def listed(xs: T.Any) -> T.List[T.Any]:  #32 (line in Coconut source)
    return _coconut_tail_call_of(unIO)((_coconut_op_U3e_U3e_U3e_U3d)(ListT.toList(xs), (lambda ys: IO(lambda: ys))))  #32 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(listed)  #32 (line in Coconut source)


class Clash():  #35 (line in Coconut source)
    """Something whose hash is the same as many others'."""  #36 (line in Coconut source)

    def __init__(self, n: int) -> None:  #38 (line in Coconut source)
        self.n = n  # NOQA (initialization)  #39 (line in Coconut source)


    def __eq__(self, other: object) -> bool:  #41 (line in Coconut source)
        return ((isinstance)(other, Clash) and self.n == other.n)  #42 (line in Coconut source)


    def __hash__(self) -> int:  #45 (line in Coconut source)
        return self.n % 3  #45 (line in Coconut source)


# Focus:


    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #45 (line in Coconut source)

@_coconut_tco  #50 (line in Coconut source)
def on(focus: T.Any, element: T.Any) -> T.Any:  #50 (line in Coconut source)
    return _coconut_tail_call_of(runIdentity)((_coconut_op_U3e_U3e_U3e_U3d)(  #50 (line in Coconut source)
        F.focusMaybe(focus, element), Identity))  #51 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(on)  #50 (line in Coconut source)


def test_focus() -> None:  #55 (line in Coconut source)
    here, gone = Just(3), nothing  #56 (line in Coconut source)
    assert [on(F.member, x) for x in (here, gone)] == [(True, here), (False, gone)]  #57 (line in Coconut source)
    assert [on(F.lookup, x) for x in (here, gone)] == [(here, here), (gone, gone)]  #58 (line in Coconut source)
    assert [on(F.lookupWithDefault(0), x)[0] for x in (here, gone)] == [3, 0]  #59 (line in Coconut source)
    assert [on(F.lookupWithDefaultM(pure(0)), x)[0] for x in (here, gone)] == [3, 0]  #60 (line in Coconut source)
    assert [on(F.delete, x) for x in (here, gone)] == [((), gone), ((), gone)]  #61 (line in Coconut source)
    assert [on(F.lookupAndDelete, x) for x in (here, gone)] == [  #62 (line in Coconut source)
        (here, gone), (gone, gone)]  #63 (line in Coconut source)
    inserts = [F.insert(5), F.insertM(pure(5))]  #65 (line in Coconut source)
    assert [on(f, x)[1] for f in inserts for x in (here, gone)] == [Just(5),] * 4  #66 (line in Coconut source)
    merges = [  #67 (line in Coconut source)
        F.insertOrMerge((_coconut_minus), 10), F.insertOrMergeM(lambda x, y: pure(x - y), pure(10))]  #68 (line in Coconut source)
    assert [on(f, x)[1] for f in merges for x in (here, gone)] == [Just(7), Just(10)] * 2  #70 (line in Coconut source)
    adjusts = [F.adjust((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ()))), F.adjustM(lambda x: pure(x + 1))]  #71 (line in Coconut source)
    assert [on(f, x)[1] for f in adjusts for x in (here, gone)] == [Just(4), gone] * 2  #72 (line in Coconut source)
    small = lambda x: Just(x * 2) if x < 3 else nothing  #73 (line in Coconut source)
    updates = [F.update(small), F.updateM(_coconut_base_compose(small, (pure, 0, False)))]  #74 (line in Coconut source)
    assert (  #75 (line in Coconut source)
        [on(f, x)[1] for f in updates for x in (Just(1), here, gone)]  #76 (line in Coconut source)
        == [Just(2), gone, gone] * 2)  #77 (line in Coconut source)
    swapped = lambda m: nothing if (isinstance)(m, Just) else Just(0)  #79 (line in Coconut source)
    alters = [F.alter(swapped), F.alterM(_coconut_base_compose(swapped, (pure, 0, False)))]  #80 (line in Coconut source)
    assert [on(f, x)[1] for f in alters for x in (here, gone)] == [gone, Just(0)] * 2  #81 (line in Coconut source)
    assert [on(F.accessAndAdjust(str, (_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ()))), x) for x in (here, gone)] == [  #82 (line in Coconut source)
        (Just("3"), Just(4)), (gone, gone)]  #83 (line in Coconut source)
    assert on(F.liftState(state(lambda s: (s * 2, s + 1))), here) == (Just(6), Just(4))  #85 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_focus)  #55 (line in Coconut source)


def test_focus_do() -> None:  #88 (line in Coconut source)
    @do  #89 (line in Coconut source)
    async def pop_or(default: int) -> F.Focus[int, int]:  #90 (line in Coconut source)
        found = await F.lookupAndDelete  #91 (line in Coconut source)
        return pure(found.x if (isinstance)(found, Just) else default)  #92 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(pop_or, None, lambda: {"int": lambda: int, "F": lambda: F})  #89 (line in Coconut source)


    assert [on(pop_or(0), x) for x in (Just(3), nothing)] == [(3, nothing), (0, nothing)]  #94 (line in Coconut source)
# each sees what the ones before it did
    assert on((_coconut_op_U3e_U3e_U3e)((_coconut_op_U3e_U3e_U3e)(F.insert(1), F.adjust((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())))), F.lookup), nothing) == (  #96 (line in Coconut source)
        Just(2), Just(2))  #97 (line in Coconut source)
    assert on((_coconut_op_U3e_U3e_U3e)(F.delete, F.member), Just(1)) == (False, nothing)  #99 (line in Coconut source)
    assert on(fmap(str, F.lookup), Just(1)) == ("Just(x=1)", Just(1))  #100 (line in Coconut source)
    log = unIO(newIORef([]))  #101 (line in Coconut source)
    noisy = (_coconut_op_U3e_U3e_U3e)(F.adjust((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ()))), lift(modifyIORef(log, (_coconut_complex_partial(_coconut.operator.add, {1: ["here",]}, 2, ())))))  #102 (line in Coconut source)
    assert unIO(F.focusMaybe(noisy, Just(1))) == ((), Just(2))  #103 (line in Coconut source)
    assert unIO(readIORef(log)) == ["here",]  #104 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_focus_do)  #88 (line in Coconut source)


def test_focus_changes() -> None:  #107 (line in Coconut source)
    focuses = [F.insert(5), F.delete, F.lookup]  #108 (line in Coconut source)
    results = lambda test: [on(test(f), x)[0][1] for f in focuses for x in (Just(3), nothing)]  #109 (line in Coconut source)
    assert results(F.testingIfModifies) == [True, True, True, False, False, False]  #110 (line in Coconut source)
    assert results(F.testingIfRemoves) == [False, False, True, False, False, False]  #111 (line in Coconut source)
    assert results(F.testingIfInserts) == [False, True, False, False, False, False]  #112 (line in Coconut source)
    assert results(_coconut_partial(F.testingSizeChange, -1, 0, 1)) == [0, 1, -1, 0, 0, 0]  #113 (line in Coconut source)
    assert results(F.extractingInput) == [Just(3), nothing] * 3  #114 (line in Coconut source)
    assert on(F.extractingChange(F.insert(5)), nothing)[0] == ((), F.Set(5))  #115 (line in Coconut source)
    assert on(F.mappingInput(str, int, F.adjust((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())))), Just("3")) == ((), Just("4"))  #116 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_focus_changes)  #107 (line in Coconut source)


def test_focus_tvar() -> None:  #119 (line in Coconut source)
    tvar = run(newTVar(1))  #120 (line in Coconut source)
    result, after = run(  #121 (line in Coconut source)
        F.focusMaybe(F.onTVarValue(F.accessAndAdjust(ident, (_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())))), Just(tvar)))  #122 (line in Coconut source)
    assert (result, after) == (Just(1), Just(tvar))  #124 (line in Coconut source)
    assert run(readTVar(tvar)) == 2  #125 (line in Coconut source)
    _, made = run(F.focusMaybe(F.onTVarValue(F.insert(7)), nothing))  #126 (line in Coconut source)
    assert run(readTVar(made.x)) == 7  #127 (line in Coconut source)
    assert run(F.focusMaybe(F.onTVarValue(F.delete), Just(tvar))) == ((), nothing)  #128 (line in Coconut source)


# ListT:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_focus_tvar)  #119 (line in Coconut source)


def test_list_t() -> None:  #134 (line in Coconut source)
    xs = ListT.fromFoldable([1, 2, 3])  #135 (line in Coconut source)
    assert listed(xs) == listed(xs) == [1, 2, 3]  #136 (line in Coconut source)
    assert unIO(ListT.toReverseList(xs)) == [3, 2, 1]  #137 (line in Coconut source)
    assert listed(fmap((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())), xs)) == [2, 3, 4]  #138 (line in Coconut source)
    assert listed((_coconut_op_U3e_U3e_U3e_U3d)(xs, (lambda x: ListT.fromFoldable([x,] * x)))) == [1, 2, 2, 3, 3, 3]  #139 (line in Coconut source)
    assert listed((alt)(xs, ListT.cons(4, empty))) == [1, 2, 3, 4]  #140 (line in Coconut source)
    assert unIO(ListT.head(xs)) == Just(1)  #141 (line in Coconut source)
    assert listed(unIO(ListT.tail(xs)).x) == [2, 3]  #142 (line in Coconut source)
    assert (unIO(ListT.null(xs)), unIO(ListT.null(ListT.fromFoldable([])))) == (  #143 (line in Coconut source)
        False, True)  #144 (line in Coconut source)
    assert unIO(ListT.fold(lambda acc, x: IO(lambda: acc * 10 + x), 0, xs)) == 123  #146 (line in Coconut source)
    assert (  #147 (line in Coconut source)
        unIO(  #148 (line in Coconut source)
            ListT.foldMaybe(lambda acc, x: pure(Just(acc + x) if x < 3 else nothing), 0, xs))  #149 (line in Coconut source)
        == 3)  #151 (line in Coconut source)
    assert unIO(ListT.applyFoldM(L.generalize(L.sum), xs)) == 6  #153 (line in Coconut source)
    front, rest = unIO(ListT.splitAt(2, xs))  #154 (line in Coconut source)
    assert (front, listed(rest)) == ([1, 2], [3,])  #155 (line in Coconut source)
    assert listed(ListT.traverse(lambda x: IO(lambda: x * 2), xs)) == [2, 4, 6]  #156 (line in Coconut source)
    assert (  #157 (line in Coconut source)
        (listed(ListT.take(2, xs)), listed(ListT.drop(2, xs)), listed(ListT.drop(5, xs)))  #158 (line in Coconut source)
        == ([1, 2], [3,], []))  #159 (line in Coconut source)
    assert listed(ListT.slice(2, xs)) == [[1, 2], [3,]]  #161 (line in Coconut source)
    assert listed(ListT.take(3, ListT.repeat(1))) == [1, 1, 1]  #162 (line in Coconut source)
    assert listed(ListT.take(3, ListT.fromFoldable(count()))) == [0, 1, 2]  #163 (line in Coconut source)
    assert listed(ListT.unfold(lambda n: Just((n, n - 1)) if n else nothing, 3)) == [3, 2, 1]  #164 (line in Coconut source)
    assert listed(hoist(ident, xs)) == listed(embed(lift, xs)) == [1, 2, 3]  #165 (line in Coconut source)
    assert list(ListT.alternateHoisting(lambda m: [runIdentity((_coconut_op_U3e_U3e_U3e_U3d)(m, Identity)),], xs)) == [  #166 (line in Coconut source)
        1, 2, 3]  #167 (line in Coconut source)
    var = unIO(newMVar(Just(1)))  #169 (line in Coconut source)
    assert unIO(ListT.head(ListT.fromMVar(var))) == Just(1)  #170 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_list_t)  #134 (line in Coconut source)


def test_list_t_do() -> None:  #173 (line in Coconut source)
    log = unIO(newIORef([]))  #174 (line in Coconut source)

    @do  #176 (line in Coconut source)
    async def pairs(n: int) -> ListT.ListT[IO, (_coconut.typing.Tuple[int, int])]:  #177 (line in Coconut source)
        x = await ListT.fromFoldable(range(n))  #178 (line in Coconut source)
        y = await ListT.fromFoldable(range(x))  #179 (line in Coconut source)
        await lift(modifyIORef(log, (_coconut_complex_partial(_coconut.operator.add, {1: [(x, y),]}, 2, ()))))  #180 (line in Coconut source)
        return pure((x, y))  #181 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(pairs, None, lambda: {"int": lambda: int, "ListT": lambda: ListT, "IO": lambda: IO, "_coconut": lambda: _coconut})  #176 (line in Coconut source)


    assert listed(ListT.take(3, pairs(1000))) == [(1, 0), (2, 0), (2, 1)]  #183 (line in Coconut source)
    assert unIO(readIORef(log)) == [(1, 0), (2, 0), (2, 1)]  #184 (line in Coconut source)
    front, rest = unIO(ListT.splitAt(2, pairs(1000)))  #185 (line in Coconut source)
    assert front == unIO(readIORef(log))[3:] == [(1, 0), (2, 0)]  #186 (line in Coconut source)
    assert unIO(ListT.head(rest)) == Just((2, 1))  #187 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_list_t_do)  #173 (line in Coconut source)


def test_list_t_stack_safe() -> None:  #190 (line in Coconut source)
    n = 20000  #191 (line in Coconut source)
    xs = ListT.fromFoldable(range(n))  #192 (line in Coconut source)
    assert len(listed(xs)) == n  #193 (line in Coconut source)
    assert len(listed(fmap((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())), xs))) == n  #194 (line in Coconut source)
    assert listed((_coconut_op_U3e_U3e_U3e_U3d)(xs, (lambda x: pure(x) if x == n - 1 else empty))) == [n - 1,]  #195 (line in Coconut source)
    assert listed(ListT.drop(n - 1, xs)) == [n - 1,]  #196 (line in Coconut source)
    assert len(listed(ListT.traverse(lambda x: IO(lambda: x), xs))) == n  #197 (line in Coconut source)


# UnfoldlM:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_list_t_stack_safe)  #190 (line in Coconut source)


def test_unfoldl_m() -> None:  #203 (line in Coconut source)
    xs = U.foldable([1, 2, 3])  #204 (line in Coconut source)
    add = lambda acc, x: IO(lambda: acc + [x,])  #205 (line in Coconut source)
    elems = lambda us: unIO(U.foldlM_(add, [], us))  #206 (line in Coconut source)
    assert elems(xs) == list(xs) == [1, 2, 3] or elems(xs) == [1, 2, 3]  #207 (line in Coconut source)
    assert elems(fmap((_coconut_complex_partial(_coconut.operator.mul, {1: 2}, 2, ())), xs)) == [2, 4, 6]  #208 (line in Coconut source)
    assert elems((_coconut_op_U3e_U3e_U3e_U3d)(xs, (lambda x: U.foldable([x,] * x)))) == [1, 2, 2, 3, 3, 3]  #209 (line in Coconut source)
    assert elems((alt)(xs, U.intsInRange(4, 5))) == [1, 2, 3, 4, 5]  #210 (line in Coconut source)
    assert elems(U.filter(lambda x: pure(x != 2), xs)) == [1, 3]  #211 (line in Coconut source)
    assert elems(U.foldlRunner(lambda step, acc: reduce(step, [1, 2], acc))) == [1, 2]  #212 (line in Coconut source)
    assert elems(U.foldrRunner(lambda step, end: step(1, step(2, end)))) == [1, 2]  #213 (line in Coconut source)
    assert elems(U.hoist(ident, ident, U.byteStringBytes(b"ab"))) == [97, 98]  #214 (line in Coconut source)
    assert U.fold(L.sum, xs) == 6  #215 (line in Coconut source)
    assert unIO(U.foldM(L.generalize(L.sum), xs)) == 6  #216 (line in Coconut source)
    assert elems(U.mapFoldMInput(_coconut_lambda_partial(L.premapM, lambda x: pure(x + 1)), xs)) == [2, 3, 4]  #217 (line in Coconut source)
    assert (unIO(U.null(xs)), unIO(U.null(U.foldable([])))) == (False, True)  #218 (line in Coconut source)
    assert (  #219 (line in Coconut source)
        run((_coconut_op_U3e_U3e_U3e_U3d)(  #220 (line in Coconut source)
            newTVar(5),  #221 (line in Coconut source)
            (lambda tvar: U.foldlM_(lambda acc, x: pure(acc + x), 1, U.tVarValue(tvar)))))  #222 (line in Coconut source)
        == 6)  #224 (line in Coconut source)


# The containers:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_unfoldl_m)  #203 (line in Coconut source)


def test_map() -> None:  #231 (line in Coconut source)
    m = unIO(Map.newIO())  #232 (line in Coconut source)
    assert run(Map.null(m)) is True  #233 (line in Coconut source)
    run((_coconut_op_U3e_U3e_U3e)((_coconut_op_U3e_U3e_U3e)(Map.insert("one", 1, m), Map.insert("two", 2, m)), Map.insert("ONE", 1, m)))  #234 (line in Coconut source)
    assert (run(Map.size(m)), run(Map.null(m))) == (2, False)  #235 (line in Coconut source)
    assert [run(Map.lookup(k, m)) for k in (1, 2, 3)] == [  #236 (line in Coconut source)
        Just("ONE"), Just("two"), nothing]  #237 (line in Coconut source)
    assert run(Map.focus(F.lookupAndDelete, 2, m)) == Just("two")  #239 (line in Coconut source)
    run((_coconut_op_U3e_U3e_U3e)(  #240 (line in Coconut source)
        Map.focus(F.insertOrMerge((_coconut.operator.add), "!"), 1, m),  #241 (line in Coconut source)
        Map.focus(F.insertOrMerge((_coconut.operator.add), "?"), 5, m)))  #242 (line in Coconut source)
    assert (  #244 (line in Coconut source)
        dict(run(ListT.toList(Map.listT(m))))  #245 (line in Coconut source)
        == dict(listed(Map.listTNonAtomic(m)))  #246 (line in Coconut source)
        == {1: "!ONE", 5: "?"})  #247 (line in Coconut source)
    assert run(U.foldlM_(lambda acc, kv: pure(acc + kv[0]), 0, Map.unfoldlM(m))) == 6  #249 (line in Coconut source)
    run((_coconut_op_U3e_U3e_U3e)(Map.delete(9, m), Map.reset(m)))  #250 (line in Coconut source)
    assert run(Map.size(m)) == 0  #251 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_map)  #231 (line in Coconut source)


def test_map_changes_undone() -> None:  #254 (line in Coconut source)
    m = unIO(Map.newIO())  #255 (line in Coconut source)
    run(Map.insert(1, 1, m))  #256 (line in Coconut source)
    changes = reduce((_coconut_op_U3e_U3e_U3e), [Map.insert(i, i, m) for i in range(40)])  #257 (line in Coconut source)
    assert run((alt)(((_coconut_op_U3e_U3e_U3e)((_coconut_op_U3e_U3e_U3e)(changes, Map.delete(1, m)), retry)), Map.size(m))) == 1  #258 (line in Coconut source)
    assert run(Map.lookup(1, m)) == Just(1)  #259 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_map_changes_undone)  #254 (line in Coconut source)


@pytest.mark.parametrize("key", [ident, Clash, (lambda x: x * 2**20), str])  #262 (line in Coconut source)
def test_map_random(key: T.Any) -> None:  #263 (line in Coconut source)
    rand = random.Random(1)  #264 (line in Coconut source)
    m = unIO(Map.newIO())  #265 (line in Coconut source)

    def step(expected: T.Any, _: int) -> T.Any:  #267 (line in Coconut source)
        k = rand.randrange(80)  #268 (line in Coconut source)
        kind = rand.randrange(4)  #269 (line in Coconut source)
        if kind == 0:  #270 (line in Coconut source)
            run(Map.delete(key(k), m))  #271 (line in Coconut source)
            return {i: v for i, v in expected.items() if i != k}  #272 (line in Coconut source)
        if kind == 1:  #273 (line in Coconut source)
            assert run(Map.focus(F.lookupAndDelete, key(k), m)) == (  #274 (line in Coconut source)
                Just(expected[k]) if k in expected else nothing)  #275 (line in Coconut source)
            return {i: v for i, v in expected.items() if i != k}  #277 (line in Coconut source)
        v = rand.random()  #278 (line in Coconut source)
        run(Map.insert(v, key(k), m))  #279 (line in Coconut source)
        assert run(Map.lookup(key(k), m)) == Just(v)  #280 (line in Coconut source)
        return {**expected, k: v}  #281 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(step, None, lambda: {"T": lambda: T, "int": lambda: int})  #267 (line in Coconut source)


    def check(expected: T.Any) -> bool:  #283 (line in Coconut source)
        assert dict(run(ListT.toList(Map.listT(m)))) == {  #284 (line in Coconut source)
            key(k): v for k, v in expected.items()}  #285 (line in Coconut source)
        return True  #287 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(check, None, lambda: {"T": lambda: T, "bool": lambda: bool})  #283 (line in Coconut source)


    assert all((check(expected) for expected in scan(step, range(600), {})))  #289 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_map_random)  #262 (line in Coconut source)


def test_waiting_for_a_key() -> None:  #292 (line in Coconut source)
    m = unIO(Map.newIO())  #293 (line in Coconut source)
    tries = unIO(newIORef(0))  #294 (line in Coconut source)
    run(reduce((_coconut_op_U3e_U3e_U3e), [Map.insert(i, i, m) for i in range(100)]))  #295 (line in Coconut source)

    @_coconut_tco  #297 (line in Coconut source)
    def waiting() -> T.Any:  #297 (line in Coconut source)
        return _coconut_tail_call_of((_coconut_op_U3e_U3e_U3e))(STM(lambda log: (unIO(modifyIORef(tries, (_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())))), log)), ((_coconut_op_U3e_U3e_U3e_U3d)(  #298 (line in Coconut source)
            Map.lookup("key", m),  #299 (line in Coconut source)
            (lambda found: pure(found.x) if (isinstance)(found, Just) else retry))))  #300 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(waiting, None, lambda: {"T": lambda: T})  #297 (line in Coconut source)


    done = unIO(newEmptyMVar)  #303 (line in Coconut source)
    unIO(forkIO((_coconut_op_U3e_U3e_U3e_U3d)(atomically(waiting()), _coconut_partial(putMVar, done))))  #304 (line in Coconut source)
    consume(map(lambda i: run(Map.insert(-1, i, m)), range(100)))  #305 (line in Coconut source)
    run(Map.insert("value", "key", m))  #306 (line in Coconut source)
    assert unIO(takeMVar(done)) == "value"  #307 (line in Coconut source)
# (it isn't tried again for each of them)
    assert unIO(readIORef(tries)) < 60  #309 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_waiting_for_a_key)  #292 (line in Coconut source)


def test_set() -> None:  #312 (line in Coconut source)
    s = unIO(Set.newIO())  #313 (line in Coconut source)
    run((_coconut_op_U3e_U3e_U3e)((_coconut_op_U3e_U3e_U3e)(Set.insert("a", s), Set.insert("b", s)), Set.insert("a", s)))  #314 (line in Coconut source)
    assert (run(Set.size(s)), run(Set.null(s))) == (2, False)  #315 (line in Coconut source)
    assert [run(Set.lookup(x, s)) for x in "abc"] == [True, True, False]  #316 (line in Coconut source)
    assert run(Set.focus((_coconut_op_U3c_U2a)(F.member, F.delete), "a", s)) is True  #317 (line in Coconut source)
    assert (  #318 (line in Coconut source)
        sorted(run(ListT.toList(Set.listT(s)))) == listed(Set.listTNonAtomic(s)) == ["b",])  #319 (line in Coconut source)
    run((_coconut_op_U3e_U3e_U3e)(Set.focus(F.insert(()), "c", s), Set.delete("b", s)))  #321 (line in Coconut source)
    assert run(U.foldlM_(lambda acc, x: pure(acc + x), "", Set.unfoldlM(s))) == "c"  #322 (line in Coconut source)
    run(Set.reset(s))  #323 (line in Coconut source)
    assert run(Set.null(s)) is True  #324 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_set)  #312 (line in Coconut source)


def test_multimap() -> None:  #327 (line in Coconut source)
    m = unIO(Multimap.newIO())  #328 (line in Coconut source)
    run((_coconut_op_U3e_U3e_U3e)((_coconut_op_U3e_U3e_U3e)(  #329 (line in Coconut source)
        Multimap.insert("x", 1, m),  #330 (line in Coconut source)
        Multimap.insert("y", 1, m)),  #331 (line in Coconut source)
        Multimap.insert("x", 2, m)))  #332 (line in Coconut source)
    assert (  #334 (line in Coconut source)
        [run(Multimap.lookup(v, k, m)) for v, k in (("x", 1), ("y", 2), ("x", 3))]  #335 (line in Coconut source)
        == [True, False, False])  #336 (line in Coconut source)
    pairs = [(1, "x"), (1, "y"), (2, "x")]  #338 (line in Coconut source)
    assert sorted(run(ListT.toList(Multimap.listT(m)))) == pairs  #339 (line in Coconut source)
    assert (  #340 (line in Coconut source)
        sorted(run(U.foldlM_(lambda acc, x: pure(acc + [x,]), [], Multimap.unfoldlM(m))))  #341 (line in Coconut source)
        == pairs)  #342 (line in Coconut source)
    assert sorted(run(ListT.toList(Multimap.listTKeys(m)))) == [1, 2]  #344 (line in Coconut source)
    assert (  #345 (line in Coconut source)
        sorted(run(U.foldlM_(lambda acc, x: pure(acc + [x,]), [], Multimap.unfoldlMKeys(m))))  #346 (line in Coconut source)
        == [1, 2])  #347 (line in Coconut source)
    assert sorted(run(ListT.toList(Multimap.listTByKey(1, m)))) == ["x", "y"]  #349 (line in Coconut source)
    assert run(ListT.toList(Multimap.listTByKey(3, m))) == []  #350 (line in Coconut source)
    assert (  #351 (line in Coconut source)
        run(U.foldlM_(lambda acc, x: pure(acc + 1), 0, Multimap.unfoldlMByKey(1, m))) == 2)  #352 (line in Coconut source)
# a key with no values left isn't there anymore
    run((_coconut_op_U3e_U3e_U3e)((_coconut_op_U3e_U3e_U3e)(  #355 (line in Coconut source)
        Multimap.delete("x", 2, m),  #356 (line in Coconut source)
        Multimap.delete("z", 1, m)),  #357 (line in Coconut source)
        Multimap.delete("z", 4, m)))  #358 (line in Coconut source)
    assert run(Multimap.lookupByKey(2, m)) == nothing  #360 (line in Coconut source)
    assert run(ListT.toList(Multimap.listTKeys(m))) == [1,]  #361 (line in Coconut source)
    run(Multimap.deleteByKey(1, m))  #362 (line in Coconut source)
    assert run(Multimap.null(m)) is True  #363 (line in Coconut source)
    run((_coconut_op_U3e_U3e_U3e)(Multimap.insert("x", 1, m), Multimap.reset(m)))  #364 (line in Coconut source)
    assert run(Multimap.null(m)) is True  #365 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_multimap)  #327 (line in Coconut source)


def test_bimap() -> None:  #368 (line in Coconut source)
    m = unIO(Bimap.newIO())  #369 (line in Coconut source)
    run((_coconut_op_U3e_U3e_U3e)(Bimap.insertLeft("a", 1, m), Bimap.insertRight(2, "b", m)))  #370 (line in Coconut source)
    pairs = lambda: sorted(run(ListT.toList(Bimap.listT(m))))  #371 (line in Coconut source)
    lefts = lambda: [run(Bimap.lookupRight(r, m)) for r in "abc"]  #372 (line in Coconut source)
    assert pairs() == [(1, "a"), (2, "b")]  #373 (line in Coconut source)
    assert lefts() == [Just(1), Just(2), nothing]  #374 (line in Coconut source)
    assert run(Bimap.lookupLeft(1, m)) == Just("a")  #375 (line in Coconut source)
# this takes the place of both
    run(Bimap.insertLeft("b", 1, m))  #377 (line in Coconut source)
    assert (pairs(), lefts()) == ([(1, "b"),], [nothing, Just(1), nothing])  #378 (line in Coconut source)
    run((_coconut_op_U3e_U3e_U3e)(Bimap.insertLeft("b", 1, m), Bimap.insertRight(3, "c", m)))  #379 (line in Coconut source)
    assert (pairs(), lefts()) == ([(1, "b"), (3, "c")], [nothing, Just(1), Just(3)])  #380 (line in Coconut source)
    assert run(Bimap.focusLeft(F.lookupAndDelete, 1, m)) == Just("b")  #381 (line in Coconut source)
    assert run(Bimap.focusRight(F.member, "c", m)) is True  #382 (line in Coconut source)
    assert run(U.foldlM_(lambda acc, x: pure(acc + [x,]), [], Bimap.unfoldlM(m))) == [  #383 (line in Coconut source)
        (3, "c"),]  #384 (line in Coconut source)
    assert run(Bimap.size(m)) == 1  #386 (line in Coconut source)
    run((_coconut_op_U3e_U3e_U3e)(Bimap.deleteRight("c", m), Bimap.deleteLeft(1, m)))  #387 (line in Coconut source)
    assert (run(Bimap.null(m)), lefts()) == (True, [nothing,] * 3)  #388 (line in Coconut source)
    run((_coconut_op_U3e_U3e_U3e)(Bimap.insertLeft("a", 1, m), Bimap.reset(m)))  #389 (line in Coconut source)
    assert (run(Bimap.null(m)), lefts()) == (True, [nothing,] * 3)  #390 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_bimap)  #368 (line in Coconut source)


def test_types() -> None:  #393 (line in Coconut source)
    @do  #394 (line in Coconut source)
    async def transfer(accounts: Map.Map[str, int], n: int) -> STM[int]:  #395 (line in Coconut source)
        await Map.focus(F.adjust((_coconut_complex_partial(_coconut_minus, {1: n}, 2, ()))), "from", accounts)  #396 (line in Coconut source)
        await Map.focus(F.insertOrMerge((_coconut.operator.add), n), "to", accounts)  #397 (line in Coconut source)
        return Map.size(accounts)  #398 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(transfer, None, lambda: {"Map": lambda: Map, "str": lambda: str, "int": lambda: int, "STM": lambda: STM})  #394 (line in Coconut source)


    m = unIO(Map.newIO())  #400 (line in Coconut source)
    assert run((_coconut_op_U3e_U3e_U3e)(Map.insert(10, "from", m), transfer(m, 3))) == 2  #401 (line in Coconut source)
    assert dict(run(ListT.toList(Map.listT(m)))) == {"from": 7, "to": 3}  #402 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_types)  #393 (line in Coconut source)
