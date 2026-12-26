#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x91fe2989

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../prelude-source/tests/test_comonad_stm.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Tests for Control.Comonad (+ Store, Env, Traced) and the stm package's channels, bounded queues, and semaphores."""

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



import threading  #3 (line in Coconut source)
import time  #4 (line in Coconut source)
if TYPE_CHECKING:  #5 (line in Coconut source)
    import typing as T  #5 (line in Coconut source)
else:  #5 (line in Coconut source)
    try:  #5 (line in Coconut source)
        T = _coconut.typing  #5 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #5 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #5 (line in Coconut source)

import pytest  #7 (line in Coconut source)

from prelude.base.classes import pure  #9 (line in Coconut source)
from prelude.base.classes import seqM  #9 (line in Coconut source)
from prelude.base.classes import bind  #9 (line in Coconut source)
from prelude.base.classes import fmap  #9 (line in Coconut source)
from prelude.base.types import Just  #10 (line in Coconut source)
from prelude.base.types import nothing  #10 (line in Coconut source)
from prelude.base.types import ErrorCall  #10 (line in Coconut source)
from prelude.base.io import unIO  #11 (line in Coconut source)
from prelude.base.foldable import toList  #12 (line in Coconut source)
from prelude.base.foldable import mapM_  #12 (line in Coconut source)
from prelude.Data.List.NonEmpty import NonEmpty  #13 (line in Coconut source)
from prelude.Data.Tree import Node  #14 (line in Coconut source)
from prelude.Data.Functor.Identity import Identity  #15 (line in Coconut source)
from prelude.Data.Monoid import Sum  #16 (line in Coconut source)
from prelude.Control.Comonad import extract  #17 (line in Coconut source)
from prelude.Control.Comonad import duplicate  #17 (line in Coconut source)
from prelude.Control.Comonad import extend  #17 (line in Coconut source)
from prelude.Control.Comonad import liftW  #17 (line in Coconut source)
from prelude.Control.Comonad import cokleisli  #17 (line in Coconut source)
from prelude.Control.Comonad import _coconut_op_U3d_U3e_U3e  #18 (line in Coconut source)
from prelude.Control.Comonad import _coconut_op_U3d_U3e_U3d  #18 (line in Coconut source)
from prelude.Control.Comonad import _coconut_op_U3c_U3c_U3c_U3d  #18 (line in Coconut source)
import prelude.Control.Comonad.Store as St  #19 (line in Coconut source)
import prelude.Control.Comonad.Env as E  #20 (line in Coconut source)
import prelude.Control.Comonad.Traced as Tr  #21 (line in Coconut source)
import prelude.Control.Concurrent.STM as S  #22 (line in Coconut source)
from prelude.Control.Concurrent.STM.TChan import newTChanIO  #23 (line in Coconut source)
from prelude.Control.Concurrent.STM.TChan import writeTChan  #23 (line in Coconut source)
from prelude.Control.Concurrent.STM.TChan import readTChan  #23 (line in Coconut source)
from prelude.Control.Monad.STM import atomically  #24 (line in Coconut source)


# Control.Comonad:


def test_comonad_instances() -> None:  #30 (line in Coconut source)
    ne = NonEmpty(1, [2, 3])  #31 (line in Coconut source)
    assert extract(ne) == 1  #32 (line in Coconut source)
    assert duplicate(ne) == NonEmpty(ne, [NonEmpty(2, [3,]), NonEmpty(3)])  #33 (line in Coconut source)
    assert extend(lambda w: sum(toList(w)), ne) == NonEmpty(6, [5, 3])  #34 (line in Coconut source)
    assert ((_coconut_op_U3d_U3e_U3e)(ne, (lambda w: len(list(toList(w)))))) == NonEmpty(3, [2, 1])  #35 (line in Coconut source)
    assert liftW((_coconut_complex_partial(_coconut.operator.mul, {1: 10}, 2, ())), ne) == fmap((_coconut_complex_partial(_coconut.operator.mul, {1: 10}, 2, ())), ne)  #36 (line in Coconut source)
    with pytest.raises(TypeError):  #37 (line in Coconut source)
        extract(("env", 5))  #38 (line in Coconut source)
    assert extract(Identity(7)) == 7 and duplicate(Identity(7)) == Identity(Identity(7))  #39 (line in Coconut source)
    tree = Node(1, [Node(2, [Node(3),]), Node(4)])  #40 (line in Coconut source)
    sizes = extend(lambda t: len(list(toList(t))), tree)  #41 (line in Coconut source)
    assert sizes == Node(4, [Node(2, [Node(1),]), Node(1)])  #42 (line in Coconut source)
    assert extract(duplicate(tree)) == tree  #43 (line in Coconut source)
    with pytest.raises(TypeError):  #44 (line in Coconut source)
        extract(5)  #45 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_comonad_instances)  #30 (line in Coconut source)


def test_comonad_laws() -> None:  #48 (line in Coconut source)
    ne = NonEmpty(1, [2, 3, 4])  #49 (line in Coconut source)
    f = lambda w: sum(toList(w))  #50 (line in Coconut source)
    g = lambda w: extract(w) * 2  #51 (line in Coconut source)
    assert extend(extract, ne) == ne  #52 (line in Coconut source)
    assert extract(extend(f, ne)) == f(ne)  #53 (line in Coconut source)
    assert extend(f, extend(g, ne)) == extend(lambda w: f(extend(g, w)), ne)  #54 (line in Coconut source)
    assert ((_coconut_op_U3d_U3e_U3d)(f, g))(ne) == g(extend(f, ne)) == cokleisli(f, g)(ne)  #55 (line in Coconut source)
    assert ((_coconut_op_U3c_U3c_U3c_U3d)(f, ne)) == extend(f, ne)  #56 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_comonad_laws)  #48 (line in Coconut source)


def test_store_life() -> None:  #59 (line in Coconut source)
    # rule 90 on a ring of 7 cells, as a Store from positions to cells
    cells = (False, False, False, True, False, False, False)  #61 (line in Coconut source)
    rule = lambda w: St.peeks(lambda i: (i - 1) % 7, w) != St.peeks(lambda i: (i + 1) % 7, w)  #62 (line in Coconut source)
    after = extend(rule, St.store(lambda i: cells[i], 3))  #63 (line in Coconut source)
    assert [St.peek(i, after) for i in range(7)] == [  #64 (line in Coconut source)
        False, False, True, False, True, False, False]  #65 (line in Coconut source)
    assert extract(St.seek(2, after)) and St.pos(after) == 3  #67 (line in Coconut source)
    assert St.experiment(lambda i: [i - 1, i, i + 1], St.store((_coconut_complex_partial(_coconut.operator.mul, {1: 10}, 2, ())), 5)) == [40, 50, 60]  #68 (line in Coconut source)
    w = St.store(str, 1)  #69 (line in Coconut source)
    assert extract(St.seeks((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())), w)) == "2"  #70 (line in Coconut source)
    assert extract(extract(duplicate(w))) == "1"  #71 (line in Coconut source)
    assert St.peek(4, extract(fmap(_coconut_partial(St.seek, 4), duplicate(w)))) == "4"  #72 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_store_life)  #59 (line in Coconut source)


def test_env_and_traced() -> None:  #75 (line in Coconut source)
    w = E.env(10, 5)  #76 (line in Coconut source)
    assert extract(w) == 5 and E.ask(w) == 10 and E.asks((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())), w) == 11  #77 (line in Coconut source)
    assert extend(lambda v: E.ask(v) + extract(v), w) == E.Env(10, 15)  #78 (line in Coconut source)
    assert E.runEnv(E.local((_coconut_complex_partial(_coconut.operator.mul, {1: 2}, 2, ())), w)) == (20, 5)  #79 (line in Coconut source)
    def _coconut_lambda_0(m: T.List[int]):  #80 (line in Coconut source)
        return sum(m)  #80 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_0, None, lambda: {"T": lambda: T, "int": lambda: int})  #80 (line in Coconut source)



    t = Tr.traced((_coconut_lambda_0))  #80 (line in Coconut source)
    assert extract(t) == 0  #81 (line in Coconut source)
    assert Tr.trace([1, 2], t) == 3  #82 (line in Coconut source)
    assert Tr.trace([4,], Tr.trace([1,], duplicate(t))) == 5  #83 (line in Coconut source)
    assert Tr.trace([2,], Tr.listen(t)) == (2, [2,])  #84 (line in Coconut source)
    assert Tr.trace([1,], Tr.censor(lambda m: m * 3, t)) == 3  #85 (line in Coconut source)
    def _coconut_lambda_1(m: Sum[int]):  #86 (line in Coconut source)
        return m.getSum  #86 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_1, None, lambda: {"Sum": lambda: Sum, "int": lambda: int})  #86 (line in Coconut source)



    counter = Tr.traced((_coconut_lambda_1))  #86 (line in Coconut source)
    assert Tr.trace(Sum(3), extend(lambda v: Tr.trace(Sum(2), v), counter)) == 5  #87 (line in Coconut source)


# stm:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_env_and_traced)  #75 (line in Coconut source)


def test_tqueue_and_tbqueue() -> None:  #93 (line in Coconut source)
    q = unIO(S.newTQueueIO)  #94 (line in Coconut source)
    unIO(S.atomically(mapM_(_coconut_partial(S.writeTQueue, q), range(5))))  #95 (line in Coconut source)
    assert unIO(S.atomically(S.readTQueue(q))) == 0  #96 (line in Coconut source)
    unIO(S.atomically(S.unGetTQueue(q, -1)))  #97 (line in Coconut source)
    assert unIO(S.atomically(S.tryPeekTQueue(q))) == Just(-1)  #98 (line in Coconut source)
    unIO(S.atomically(S.writeTQueue(q, 5)))  #99 (line in Coconut source)
    assert unIO(S.atomically(S.flushTQueue(q))) == [-1, 1, 2, 3, 4, 5]  #100 (line in Coconut source)
    assert unIO(S.atomically(S.tryReadTQueue(q))) == nothing  #101 (line in Coconut source)
    assert unIO(S.atomically(S.isEmptyTQueue(q)))  #102 (line in Coconut source)
    big = unIO(S.newTQueueIO)  #103 (line in Coconut source)
    unIO(S.atomically(mapM_(_coconut_partial(S.writeTQueue, big), range(50000))))  #104 (line in Coconut source)
    assert unIO(S.atomically(S.flushTQueue(big))) == list(range(50000))  #105 (line in Coconut source)

    b = unIO(S.newTBQueueIO(2))  #107 (line in Coconut source)
    unIO(S.atomically((seqM)(S.writeTBQueue(b, "x"), S.writeTBQueue(b, "y"))))  #108 (line in Coconut source)
    assert (  #109 (line in Coconut source)
        unIO(S.atomically(S.isFullTBQueue(b)))  #110 (line in Coconut source)
        and unIO(S.atomically(S.lengthTBQueue(b))) == 2)  #111 (line in Coconut source)
    assert (  #113 (line in Coconut source)
        unIO(  #114 (line in Coconut source)
            S.atomically(S.orElse((seqM)(S.writeTBQueue(b, "z"), pure(True)), pure(False))))  #115 (line in Coconut source)
        is False)  #117 (line in Coconut source)
    assert unIO(S.atomically(S.readTBQueue(b))) == "x"  #119 (line in Coconut source)
    assert unIO(S.atomically(S.tryReadTBQueue(b))) == Just("y")  #120 (line in Coconut source)
    assert unIO(S.atomically(S.tryReadTBQueue(b))) == nothing  #121 (line in Coconut source)
    assert unIO(S.atomically(S.lengthTBQueue(b))) == 0  #122 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_tqueue_and_tbqueue)  #93 (line in Coconut source)


def test_tbqueue_blocks_writers() -> None:  #125 (line in Coconut source)
    b = unIO(S.newTBQueueIO(1))  #126 (line in Coconut source)
    unIO(S.atomically(S.writeTBQueue(b, 1)))  #127 (line in Coconut source)
    writer = threading.Thread(target=lambda: unIO(S.atomically(S.writeTBQueue(b, 2))))  #128 (line in Coconut source)
    writer.start()  #129 (line in Coconut source)
    time.sleep(0.1)  #130 (line in Coconut source)
    assert writer.is_alive()  #131 (line in Coconut source)
    assert unIO(S.atomically(S.readTBQueue(b))) == 1  #132 (line in Coconut source)
    writer.join(5)  #133 (line in Coconut source)
    assert unIO(S.atomically(S.readTBQueue(b))) == 2  #134 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_tbqueue_blocks_writers)  #125 (line in Coconut source)


def test_tchan() -> None:  #137 (line in Coconut source)
    chan = unIO(newTChanIO)  #138 (line in Coconut source)
    unIO(atomically(writeTChan(chan, 1)))  #139 (line in Coconut source)
    dup = unIO(S.atomically(S.dupTChan(chan)))  #140 (line in Coconut source)
    clone = unIO(S.atomically(S.cloneTChan(chan)))  #141 (line in Coconut source)
    unIO(S.atomically((seqM)(writeTChan(chan, 2), writeTChan(chan, 3))))  #142 (line in Coconut source)
    assert [unIO(atomically(readTChan(chan))) for _ in range(3)] == [1, 2, 3]  #143 (line in Coconut source)
    assert [unIO(S.atomically(S.readTChan(dup))) for _ in range(2)] == [2, 3]  #144 (line in Coconut source)
    assert [unIO(S.atomically(S.readTChan(clone))) for _ in range(3)] == [1, 2, 3]  #145 (line in Coconut source)
    assert unIO(S.atomically(S.tryReadTChan(chan))) == nothing  #146 (line in Coconut source)
    assert unIO(S.atomically(S.isEmptyTChan(dup)))  #147 (line in Coconut source)
    unIO(S.atomically(S.unGetTChan(chan, 0)))  #148 (line in Coconut source)
    assert unIO(S.atomically(S.peekTChan(chan))) == 0  #149 (line in Coconut source)
    assert unIO(S.atomically(S.tryPeekTChan(chan))) == Just(0)  #150 (line in Coconut source)
    assert unIO(S.atomically(S.readTChan(chan))) == 0  #151 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_tchan)  #137 (line in Coconut source)


def test_broadcast_tchan() -> None:  #154 (line in Coconut source)
    bc = unIO(S.newBroadcastTChanIO)  #155 (line in Coconut source)
    listener = unIO(S.atomically(S.dupTChan(bc)))  #156 (line in Coconut source)
    unIO(S.atomically(S.writeTChan(bc, "hi")))  #157 (line in Coconut source)
    assert unIO(S.atomically(S.readTChan(listener))) == "hi"  #158 (line in Coconut source)
    with pytest.raises(ErrorCall):  #159 (line in Coconut source)
        unIO(S.atomically(S.readTChan(bc)))  #160 (line in Coconut source)
    fresh = unIO(S.atomically((bind)(S.newBroadcastTChan, S.dupTChan)))  #161 (line in Coconut source)
    assert unIO(S.atomically(S.isEmptyTChan(fresh)))  #162 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_broadcast_tchan)  #154 (line in Coconut source)


def test_tchan_between_threads() -> None:  #165 (line in Coconut source)
    chan = unIO(S.newTChanIO)  #166 (line in Coconut source)
    received: T.List[T.Any] = []  #167 (line in Coconut source)
    reader = threading.Thread(  #168 (line in Coconut source)
        target=lambda: [  #169 (line in Coconut source)
            received.append(unIO(S.atomically(S.readTChan(chan)))) for _ in range(100)])  #170 (line in Coconut source)
    reader.start()  #173 (line in Coconut source)
    unIO(mapM_(lambda x: S.atomically(S.writeTChan(chan, x)), range(100)))  #174 (line in Coconut source)
    reader.join(5)  #175 (line in Coconut source)
    assert received == list(range(100))  #176 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_tchan_between_threads)  #165 (line in Coconut source)


def test_tsem_tmvar_and_registerDelay() -> None:  #179 (line in Coconut source)
    sem = unIO(S.newTSemIO(1))  #180 (line in Coconut source)
    unIO(S.atomically(S.waitTSem(sem)))  #181 (line in Coconut source)
    assert (  #182 (line in Coconut source)
        unIO(S.atomically(S.orElse((seqM)(S.waitTSem(sem), pure(True)), pure(False))))  #183 (line in Coconut source)
        is False)  #184 (line in Coconut source)
    unIO(S.atomically(S.signalTSemN(2, sem)))  #186 (line in Coconut source)
    unIO(S.atomically((seqM)(S.waitTSem(sem), S.waitTSem(sem))))  #187 (line in Coconut source)
    m = unIO(S.newTMVarIO("a"))  #188 (line in Coconut source)
    assert unIO(S.atomically(S.swapTMVar(m, "b"))) == "a"  #189 (line in Coconut source)
    unIO(S.atomically(S.writeTMVar(m, "c")))  #190 (line in Coconut source)
    assert unIO(S.atomically(S.takeTMVar(m))) == "c"  #191 (line in Coconut source)
    unIO(S.atomically(S.writeTMVar(m, "d")))  #192 (line in Coconut source)
    assert unIO(S.atomically(S.readTMVar(m))) == "d"  #193 (line in Coconut source)
    flag = unIO(S.registerDelay(20000))  #194 (line in Coconut source)
    assert unIO(S.readTVarIO(flag)) is False  #195 (line in Coconut source)
    unIO(S.atomically((bind)(S.readTVar(flag), S.check)))  #196 (line in Coconut source)
    assert unIO(S.readTVarIO(flag)) is True  #197 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_tsem_tmvar_and_registerDelay)  #179 (line in Coconut source)
