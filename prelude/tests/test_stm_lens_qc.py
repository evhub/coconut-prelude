#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x723672ea

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../prelude-source/tests/test_stm_lens_qc.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Tests for Control.Concurrent.STM, Control.Lens, and Test.QuickCheck."""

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
from prelude.base.classes import alt  #9 (line in Coconut source)
from prelude.base.classes import seqM  #9 (line in Coconut source)
from prelude.base.classes import bind  #9 (line in Coconut source)
from prelude.base.show import show  #10 (line in Coconut source)
from prelude.base.types import Just  #11 (line in Coconut source)
from prelude.base.types import nothing  #11 (line in Coconut source)
from prelude.base.types import Left  #11 (line in Coconut source)
from prelude.base.types import Right  #11 (line in Coconut source)
from prelude.base.types import Maybe  #11 (line in Coconut source)
from prelude.base.types import Either  #11 (line in Coconut source)
from prelude.base.io import unIO  #12 (line in Coconut source)
from prelude.base.foldable import mapM_  #13 (line in Coconut source)
from prelude.base.do_notation import do  #14 (line in Coconut source)
import prelude.Control.Concurrent.STM as S  #15 (line in Coconut source)
import prelude.Control.Lens as L  #16 (line in Coconut source)
from prelude.Control.Lens import _coconut_op_U5e_U2e  #17 (line in Coconut source)
from prelude.Control.Lens import _coconut_op_U5e_U2e_U2e  #17 (line in Coconut source)
from prelude.Control.Lens import _coconut_op_U5e_U3f  #17 (line in Coconut source)
from prelude.Control.Lens import _coconut_op_U25_U7e  #17 (line in Coconut source)
from prelude.Control.Lens import _coconut_op_U2e_U7e  #17 (line in Coconut source)
from prelude.Control.Lens import _coconut_op_U2b_U7e  #17 (line in Coconut source)
from prelude.Control.Lens import _coconut_op_U3f_U7e  #17 (line in Coconut source)
from prelude.Control.Lens import _coconut_op_U3c_U3e_U7e  #17 (line in Coconut source)
import prelude.Test.QuickCheck as Q  #27 (line in Coconut source)
from prelude.Test.QuickCheck import _coconut_op_U3d_U3d_U3e  #28 (line in Coconut source)
from prelude.Test.QuickCheck import _coconut_op_U3d_U3d_U3d  #28 (line in Coconut source)


# Control.Concurrent.STM:


@do  #34 (line in Coconut source)
def transfer(src: S.TVar, dst: S.TVar, n: int) -> T.Generator[T.Any, T.Any, T.Any]:  #35 (line in Coconut source)
    balance = yield S.readTVar(src)  #36 (line in Coconut source)
    yield S.check(balance >= n)  #37 (line in Coconut source)
    yield S.modifyTVar(src, (_coconut_complex_partial(_coconut_minus, {1: n}, 2, ())))  #38 (line in Coconut source)
    yield S.modifyTVar(dst, (_coconut_complex_partial(_coconut.operator.add, {1: n}, 2, ())))  #39 (line in Coconut source)
    return balance - n  #40 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(transfer)  #34 (line in Coconut source)


def test_stm_transactions() -> None:  #43 (line in Coconut source)
    a = unIO(S.newTVarIO(100))  #44 (line in Coconut source)
    b = unIO(S.newTVarIO(0))  #45 (line in Coconut source)
    assert unIO(S.atomically(transfer(a, b, 30))) == 70  #46 (line in Coconut source)
    assert (unIO(S.readTVarIO(a)), unIO(S.readTVarIO(b))) == (70, 30)  #47 (line in Coconut source)
    assert unIO(S.atomically(S.swapTVar(a, 1))) == 70  #48 (line in Coconut source)
    assert unIO(S.atomically(S.stateTVar(a, lambda s: ("old", s + 1)))) == "old"  #49 (line in Coconut source)
    assert unIO(S.readTVarIO(a)) == 2  #50 (line in Coconut source)
    assert unIO(S.atomically((bind)(S.newTVar(5), S.readTVar))) == 5  #51 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_stm_transactions)  #43 (line in Coconut source)


def test_stm_retry_blocks() -> None:  #54 (line in Coconut source)
    a = unIO(S.newTVarIO(0))  #55 (line in Coconut source)
    b = unIO(S.newTVarIO(0))  #56 (line in Coconut source)
    results: T.List[T.Any] = []  #57 (line in Coconut source)
    worker = threading.Thread(  #58 (line in Coconut source)
        target=lambda: results.append(unIO(S.atomically(transfer(a, b, 50)))))  #59 (line in Coconut source)
    worker.start()  #61 (line in Coconut source)
    time.sleep(0.1)  #62 (line in Coconut source)
    assert worker.is_alive() and results == []  #63 (line in Coconut source)
    unIO(S.atomically(S.writeTVar(a, 80)))  #64 (line in Coconut source)
    worker.join(5)  #65 (line in Coconut source)
    assert results == [30,]  #66 (line in Coconut source)
    assert unIO(S.readTVarIO(b)) == 50  #67 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_stm_retry_blocks)  #54 (line in Coconut source)


def test_stm_orElse_and_exceptions() -> None:  #70 (line in Coconut source)
    c = unIO(S.newTVarIO(0))  #71 (line in Coconut source)
    assert unIO(S.atomically(S.orElse(S.retry, pure(1)))) == 1  #72 (line in Coconut source)
    assert unIO(S.atomically(alt(S.retry, pure(2)))) == 2  #73 (line in Coconut source)
    assert (  #74 (line in Coconut source)
        unIO(S.atomically(S.orElse((seqM)(S.writeTVar(c, 9), S.retry), S.readTVar(c))))  #75 (line in Coconut source)
        == 0)  #76 (line in Coconut source)
    with pytest.raises(ValueError):  #78 (line in Coconut source)
        unIO(S.atomically((seqM)(S.writeTVar(c, 5), S.throwSTM(ValueError()))))  #79 (line in Coconut source)
    assert unIO(S.readTVarIO(c)) == 0  #80 (line in Coconut source)
    assert (  #81 (line in Coconut source)
        unIO(  #82 (line in Coconut source)
            S.atomically(  #83 (line in Coconut source)
                S.catchSTM(  #84 (line in Coconut source)
                    (seqM)(S.writeTVar(c, 5), S.throwSTM(ValueError())), lambda _: S.readTVar(c))))  #85 (line in Coconut source)
        == 0)  #89 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_stm_orElse_and_exceptions)  #70 (line in Coconut source)


def test_stm_concurrency_and_stack() -> None:  #93 (line in Coconut source)
    d = unIO(S.newTVarIO(0))  #94 (line in Coconut source)
    unIO(S.atomically(mapM_(lambda _: S.modifyTVar(d, (_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ()))), range(20000))))  #95 (line in Coconut source)
    assert unIO(S.readTVarIO(d)) == 20000  #96 (line in Coconut source)
    threads = [  #97 (line in Coconut source)
        threading.Thread(  #98 (line in Coconut source)
            target=lambda: [unIO(S.atomically(S.modifyTVar(d, (_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ()))))) for _ in range(200)])  #99 (line in Coconut source)
        for _ in range(8)]  #101 (line in Coconut source)
    (  #103 (line in Coconut source)
        (consume)(  #106 (line in Coconut source)
        (map)(((lambda _coconut_obj: _coconut_obj.start()) if TYPE_CHECKING else _coconut.operator.methodcaller("start")), threads)))  #105 (line in Coconut source)
    (  #108 (line in Coconut source)
        (consume)(  #111 (line in Coconut source)
        (map)(((lambda _coconut_obj: _coconut_obj.join()) if TYPE_CHECKING else _coconut.operator.methodcaller("join")), threads)))  #110 (line in Coconut source)
    assert unIO(S.readTVarIO(d)) == 20000 + 8 * 200  #113 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_stm_concurrency_and_stack)  #93 (line in Coconut source)


def test_tmvar_tqueue() -> None:  #116 (line in Coconut source)
    m = unIO(S.newEmptyTMVarIO)  #117 (line in Coconut source)
    assert unIO(S.atomically(S.tryTakeTMVar(m))) == nothing  #118 (line in Coconut source)
    assert unIO(S.atomically(S.tryPutTMVar(m, 1)))  #119 (line in Coconut source)
    assert not unIO(S.atomically(S.tryPutTMVar(m, 2)))  #120 (line in Coconut source)
    assert unIO(S.atomically(S.readTMVar(m))) == 1  #121 (line in Coconut source)
    assert unIO(S.atomically(S.takeTMVar(m))) == 1  #122 (line in Coconut source)
    assert unIO(S.atomically(S.isEmptyTMVar(m)))  #123 (line in Coconut source)
    q = unIO(S.newTQueueIO)  #124 (line in Coconut source)
    unIO(  #125 (line in Coconut source)
        S.atomically(  #126 (line in Coconut source)
            (seqM)((seqM)(S.writeTQueue(q, 1), S.writeTQueue(q, 2)), S.writeTQueue(q, 3))))  #127 (line in Coconut source)
    assert unIO(S.atomically(S.readTQueue(q))) == 1  #130 (line in Coconut source)
    assert unIO(S.atomically(S.peekTQueue(q))) == 2  #131 (line in Coconut source)
    assert unIO(S.atomically(S.flushTQueue(q))) == [2, 3]  #132 (line in Coconut source)
    assert unIO(S.atomically(S.tryReadTQueue(q))) == nothing  #133 (line in Coconut source)
    out: T.List[T.Any] = []  #134 (line in Coconut source)
    consumer = threading.Thread(  #135 (line in Coconut source)
        target=lambda: out.append(unIO(S.atomically(S.readTQueue(q)))))  #136 (line in Coconut source)
    consumer.start()  #138 (line in Coconut source)
    time.sleep(0.05)  #139 (line in Coconut source)
    unIO(S.atomically(S.writeTQueue(q, "late")))  #140 (line in Coconut source)
    consumer.join(5)  #141 (line in Coconut source)
    assert out == ["late",]  #142 (line in Coconut source)


# Control.Lens:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_tmvar_tqueue)  #116 (line in Coconut source)


class Point(_coconut.NamedTuple("Point", [("x", 'int'), ("y", 'int')])):  #148 (line in Coconut source)
    __slots__ = ()  #148 (line in Coconut source)
    _coconut_is_data = True  #148 (line in Coconut source)
    __match_args__ = ('x', 'y')  #148 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #148 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #148 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #148 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #148 (line in Coconut source)
    def __eq__(self, other):  #148 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #148 (line in Coconut source)
    def __hash__(self):  #148 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #148 (line in Coconut source)
    if not TYPE_CHECKING:  #148 (line in Coconut source)
        x: int  #148 (line in Coconut source)
        y: int  #148 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #148 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #148 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #148 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #148 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #148 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (x, y,) = _coconut.data_field_getters(2)  #148 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #148 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('x', 'y'))  #148 (line in Coconut source)

P = L.makeLenses(Point)  #150 (line in Coconut source)


def test_lens_basics() -> None:  #153 (line in Coconut source)
    assert (_coconut_op_U5e_U2e)((1, (2, 3)), _coconut_forward_compose(L._1, L._2)) == 2  #154 (line in Coconut source)
    assert ((_coconut_op_U2e_U7e)((_coconut_forward_compose(L._1, L._2)), 5))((1, (2, 3))) == (1, (5, 3))  #155 (line in Coconut source)
    assert ((_coconut_op_U2e_U7e)(L._3, "c"))((1, 2, 3)) == (1, 2, "c")  #156 (line in Coconut source)
    assert L.view(L._1, ("a", "b")) == "a"  #157 (line in Coconut source)
    assert L.over(L._2, (_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())), (1, 2)) == (1, 3)  #158 (line in Coconut source)
    assert L.set(L._1, 0, [5, 6]) == [0, 6]  #159 (line in Coconut source)
    assert (_coconut_op_U5e_U2e)(Point(1, 2), P.x) == 1  #160 (line in Coconut source)
    assert ((_coconut_op_U2b_U7e)(P.y, 10))(Point(1, 2)) == Point(1, 12)  #161 (line in Coconut source)
    assert ((_coconut_op_U2e_U7e)(L.field("x"), 7))(Point(1, 2)) == Point(7, 2)  #162 (line in Coconut source)
    assert (_coconut_op_U5e_U2e)((1, 2), L.to(sum)) == 3  #163 (line in Coconut source)
    assert ((_coconut_op_U3c_U3e_U7e)(L._2, [2,]))(("x", [1,])) == ("x", [1, 2])  #164 (line in Coconut source)
    assert L.views(L._1, str, (1, 2)) == "1"  #165 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_lens_basics)  #153 (line in Coconut source)


def test_lens_traversals() -> None:  #168 (line in Coconut source)
    assert ((_coconut_op_U25_U7e)(L.traversed, (_coconut_complex_partial(_coconut.operator.mul, {1: 10}, 2, ()))))([1, 2, 3]) == [10, 20, 30]  #169 (line in Coconut source)
    assert (_coconut_op_U5e_U2e_U2e)([(1, "a"), (2, "b")], _coconut_forward_compose(L._2, L.traversed)) == ["a", "b"]  #170 (line in Coconut source)
    assert ((_coconut_op_U25_U7e)(_coconut_forward_compose(P.x, L.traversed), (_coconut_complex_partial(_coconut.operator.mul, {1: 2}, 2, ()))))([Point(1, 2), Point(3, 4)]) == [  #171 (line in Coconut source)
        Point(2, 2), Point(6, 4)]  #172 (line in Coconut source)
    assert ((_coconut_op_U25_U7e)(L.both, (_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ()))))((1, 2)) == (2, 3)  #174 (line in Coconut source)
    assert (_coconut_op_U5e_U2e)(("ab", "cd"), L.both) == "abcd"  #175 (line in Coconut source)
    assert ((_coconut_op_U25_U7e)(_coconut_forward_compose(L.mapped, L.mapped), str))([[1, 2], [3,]]) == [["1", "2"], ["3",]]  #176 (line in Coconut source)
    assert ((_coconut_op_U25_U7e)(_coconut_forward_compose(L.filtered(lambda x: x % 2 == 0), L.traversed), (_coconut_complex_partial(_coconut.operator.mul, {1: 10}, 2, ()))))([1, 2, 3, 4]) == [  #177 (line in Coconut source)
        1, 20, 3, 40]  #178 (line in Coconut source)
    assert (_coconut_op_U5e_U2e_U2e)([], L.traversed) == []  #180 (line in Coconut source)
    assert (_coconut_op_U5e_U3f)([], L.traversed) == nothing  #181 (line in Coconut source)
    assert L.traverseOf(L.traversed, lambda x: Just(x + 1), [1, 2]) == Just([2, 3])  #182 (line in Coconut source)
    assert (  #183 (line in Coconut source)
        L.traverseOf(L.traversed, lambda x: nothing if x > 1 else Just(x), [1, 2]) == nothing)  #184 (line in Coconut source)
    assert L.sumOf(_coconut_forward_compose(L._1, L.traversed), [(1, "a"), (2, "b")]) == 3  #186 (line in Coconut source)
    assert L.lengthOf(L.traversed, [1, 2, 3]) == 3  #187 (line in Coconut source)
    assert L.maximumOf(L.traversed, [3, 1, 2]) == Just(3)  #188 (line in Coconut source)
    assert L.anyOf(L.traversed, (_coconut_complex_partial(_coconut.operator.gt, {1: 2}, 2, ())), [1, 3]) and not L.allOf(  #189 (line in Coconut source)
        L.traversed, (_coconut_complex_partial(_coconut.operator.gt, {1: 2}, 2, ())), [1, 3])  #190 (line in Coconut source)
    assert L.elemOf(L.both, 2, (1, 2))  #192 (line in Coconut source)
    assert L.lastOf(L.traversed, [1, 2]) == Just(2)  #193 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_lens_traversals)  #168 (line in Coconut source)


def test_lens_indexing_and_prisms() -> None:  #196 (line in Coconut source)
    assert (_coconut_op_U5e_U2e)({"a": 1}, L.at("a")) == Just(1)  #197 (line in Coconut source)
    assert (_coconut_op_U5e_U2e)({"a": 1}, L.at("b")) == nothing  #198 (line in Coconut source)
    assert ((_coconut_op_U3f_U7e)(L.at("b"), 2))({"a": 1}) == {"a": 1, "b": 2}  #199 (line in Coconut source)
    assert ((_coconut_op_U2e_U7e)(L.at("a"), nothing))({"a": 1}) == {}  #200 (line in Coconut source)
    assert (_coconut_op_U5e_U3f)([1, 2, 3], L.ix(1)) == Just(2)  #201 (line in Coconut source)
    assert (_coconut_op_U5e_U3f)([1, 2, 3], L.ix(5)) == nothing  #202 (line in Coconut source)
    assert ((_coconut_op_U2e_U7e)(L.ix(1), 20))([1, 2, 3]) == [1, 20, 3]  #203 (line in Coconut source)
    assert ((_coconut_op_U2e_U7e)(L.ix(7), 20))([1, 2, 3]) == [1, 2, 3]  #204 (line in Coconut source)
    assert ((_coconut_op_U2b_U7e)(_coconut_forward_compose(L.ix(0), L.ix("k")), 100))({"k": [1, 2]}) == {"k": [101, 2]}  #205 (line in Coconut source)
    assert (_coconut_op_U5e_U2e_U2e)([Just(1), nothing, Just(3)], _coconut_forward_compose(L._Just, L.traversed)) == [1, 3]  #206 (line in Coconut source)
    assert ((_coconut_op_U25_U7e)(_coconut_forward_compose(L._Right, L.traversed), (_coconut_complex_partial(_coconut.operator.mul, {1: 10}, 2, ()))))([Left(1), Right(2)]) == [  #207 (line in Coconut source)
        Left(1), Right(20)]  #208 (line in Coconut source)
    assert L.has(L._Left, Left(0)) and not L.has(L._Just, nothing)  #210 (line in Coconut source)


# Test.QuickCheck:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_lens_indexing_and_prisms)  #196 (line in Coconut source)


quiet = Q.stdArgs._replace(chatty=False, seed=1234)  #216 (line in Coconut source)


@_coconut_tco  #219 (line in Coconut source)
def check(prop: T.Any, args: Q.Args=quiet) -> Q.Result:  #219 (line in Coconut source)
    return _coconut_tail_call_of(unIO)(Q.quickCheckWithResult(args, prop))  #220 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(check)  #219 (line in Coconut source)


def failure(prop: T.Any, args: Q.Args=quiet) -> Q.Failure:  #223 (line in Coconut source)
    result = check(prop, args)  #224 (line in Coconut source)
    assert (isinstance)(result, Q.Failure), result  #225 (line in Coconut source)
    return result  #226 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(failure)  #223 (line in Coconut source)


def success(prop: T.Any, args: Q.Args=quiet) -> Q.Success:  #229 (line in Coconut source)
    result = check(prop, args)  #230 (line in Coconut source)
    assert (isinstance)(result, Q.Success), result  #231 (line in Coconut source)
    return result  #232 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(success)  #229 (line in Coconut source)


def prop_reverse(xs: list[int]) -> bool:  #235 (line in Coconut source)
    return xs[::-1][::-1] == xs  #236 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(prop_reverse)  #235 (line in Coconut source)


def test_quickcheck_passes() -> None:  #239 (line in Coconut source)
    result = check(prop_reverse)  #240 (line in Coconut source)
    assert Q.isSuccess(result) and result.numTests == 100  #241 (line in Coconut source)
    def _coconut_lambda_0(d: dict[str, int], t: tuple[int, str], m: Maybe[int], e: Either[str, bool]):  #245 (line in Coconut source)
        return True  #245 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_0, None,  #242 (line in Coconut source)
                lambda: {"dict": lambda: dict, "str": lambda: str, "int": lambda: int, "tuple": lambda: tuple, "Maybe": lambda: Maybe, "Either": lambda: Either, "bool": lambda: bool})  #245 (line in Coconut source)



    assert Q.isSuccess(  #242 (line in Coconut source)
        check(  #243 (line in Coconut source)
            (_coconut_lambda_0)))  #244 (line in Coconut source)
    @_coconut_tco  #249 (line in Coconut source)
    def _coconut_lambda_1(x: int):  #249 (line in Coconut source)
        return _coconut_tail_call_of((_coconut_op_U3d_U3d_U3e))((x > 0), (x * 2 > x))  #249 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_1, None, lambda: {"int": lambda: int})  #249 (line in Coconut source)



    assert Q.isSuccess(check((_coconut_lambda_1)))  #249 (line in Coconut source)
    assert Q.isSuccess(check(Q.forAll(Q.choose((1, 6)), lambda x: 1 <= x <= 6)))  #250 (line in Coconut source)
    def _coconut_lambda_2(p: Q.Positive[int], n: Q.NonNegative[int], ne: Q.NonEmptyList[int]):  #254 (line in Coconut source)
        return p.getPositive > 0 and n.getNonNegative >= 0 and len(  #254 (line in Coconut source)
                        ne.getNonEmpty  #255 (line in Coconut source)
                    ) > 0  #256 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_2, None, lambda: {"Q": lambda: Q,  #251 (line in Coconut source)
                "int": lambda: int})  #254 (line in Coconut source)



    assert Q.isSuccess(  #251 (line in Coconut source)
        check(  #252 (line in Coconut source)
            (_coconut_lambda_2)))  #253 (line in Coconut source)
    assert Q.isSuccess(check(Q.disjoin([False, True])))  #260 (line in Coconut source)
    assert Q.assertProperty(prop_reverse) == ()  #261 (line in Coconut source)
    assert check(Q.withMaxSuccess(7, True)).numTests == 7  #262 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_quickcheck_passes)  #239 (line in Coconut source)


def test_quickcheck_shrinks() -> None:  #265 (line in Coconut source)
    def prop_lt(x: int, y: int) -> bool:  #266 (line in Coconut source)
        return x < 50 or y < 7  #266 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(prop_lt, None, lambda: {"int": lambda: int, "bool": lambda: bool})  #266 (line in Coconut source)


    assert failure(prop_lt, quiet._replace(maxSuccess=1000)).failingTestCase == [  #267 (line in Coconut source)
        "50", "7"]  #268 (line in Coconut source)

    def _coconut_lambda_3(xs: list[int]):  #271 (line in Coconut source)
        return xs[::-1] == xs  #271 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_3, None, lambda: {"list": lambda: list, "int": lambda: int})  #271 (line in Coconut source)



    assert failure((_coconut_lambda_3)).failingTestCase == ["[0,1]",]  #271 (line in Coconut source)
    def _coconut_lambda_4(s: str):  #272 (line in Coconut source)
        return len(s) < 3  #272 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_4, None, lambda: {"str": lambda: str})  #272 (line in Coconut source)



    assert failure((_coconut_lambda_4)).failingTestCase == ['"aaa"',]  #272 (line in Coconut source)
    def _coconut_lambda_5(x: int):  #273 (line in Coconut source)
        return x < 30  #273 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_5, None, lambda: {"int": lambda: int})  #273 (line in Coconut source)



    assert failure(Q.conjoin([True, (_coconut_lambda_5)])).failingTestCase == ["30",]  #273 (line in Coconut source)
    def _coconut_lambda_6(p: Point):  #274 (line in Coconut source)
        return p.x < 5 or p.y < 3  #274 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_6, None, lambda: {"Point": lambda: Point})  #274 (line in Coconut source)



    assert failure((_coconut_lambda_6)).failingTestCase == [  #274 (line in Coconut source)
        show(Point(5, 3)),]  #275 (line in Coconut source)
    @_coconut_tco  #277 (line in Coconut source)
    def _coconut_lambda_7(xs: list[int]):  #277 (line in Coconut source)
        return _coconut_tail_call_of((_coconut_op_U3d_U3d_U3d))(sorted(xs), xs)  #277 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_7, None, lambda: {"list": lambda: list, "int": lambda: int})  #277 (line in Coconut source)



    failed = failure((_coconut_lambda_7))  #277 (line in Coconut source)
    assert failed.failingTestCase in (["[1,0]",], ["[0,-1]",]) and " /= " in failed.output  #278 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_quickcheck_shrinks)  #265 (line in Coconut source)


def test_quickcheck_exceptions_and_discards() -> None:  #281 (line in Coconut source)
    def prop_raises(x: int) -> None:  #282 (line in Coconut source)
        assert abs(x) < 5, "too big"  #283 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(prop_raises, None, lambda: {"int": lambda: int})  #282 (line in Coconut source)


    failed = failure(prop_raises)  #285 (line in Coconut source)
    assert failed.failingTestCase == ["5",]  #286 (line in Coconut source)
    assert (isinstance)(failed.theException, AssertionError)  #287 (line in Coconut source)
    assert "Exception thrown" in failed.output, TYPE_CHECKING or _coconut_assert_msg('"Exception thrown" in failed.output', 'failed.output', failed.output)  #288 (line in Coconut source)
    @_coconut_tco  #289 (line in Coconut source)
    def _coconut_lambda_8(x: int):  #289 (line in Coconut source)
        return _coconut_tail_call_of((_coconut_op_U3d_U3d_U3e))((x > 1000), True)  #289 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_8, None, lambda: {"int": lambda: int})  #289 (line in Coconut source)



    gave_up = check((_coconut_lambda_8))  #289 (line in Coconut source)
    assert (isinstance)(gave_up, Q.GaveUp)  #290 (line in Coconut source)
    with pytest.raises(AssertionError, match="Falsified"):  #291 (line in Coconut source)
        def _coconut_lambda_9(x: int):  #292 (line in Coconut source)
            return x < 10  #292 (line in Coconut source)
        if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_9, None, lambda: {"int": lambda: int})  #292 (line in Coconut source)



        Q.assertProperty((_coconut_lambda_9))  #292 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_quickcheck_exceptions_and_discards)  #281 (line in Coconut source)


def test_quickcheck_labels_and_generators() -> None:  #295 (line in Coconut source)
    @_coconut_tco  #296 (line in Coconut source)
    def _coconut_lambda_10(xs: list[int]):  #297 (line in Coconut source)
        return _coconut_tail_call_of(Q.classify)(not xs, "empty", Q.label("lists", True))  #297 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_10, None,  #296 (line in Coconut source)
        lambda: {"list": lambda: list, "int": lambda: int})  #297 (line in Coconut source)



    result = success(  #296 (line in Coconut source)
        (_coconut_lambda_10))  #297 (line in Coconut source)
    assert result.labels["lists"] == 100 and 0 < result.labels["empty"] < 100  #299 (line in Coconut source)
    assert "% lists" in result.output, TYPE_CHECKING or _coconut_assert_msg('"% lists" in result.output', 'result.output', result.output)  #300 (line in Coconut source)
    assert list(Q.shrinkIntegral(100)) == [0, 50, 75, 88, 94, 97, 99]  #301 (line in Coconut source)
    assert list(Q.shrinkIntegral(-5)) == [5, 0, -3, -4]  #302 (line in Coconut source)
    assert list(Q.shrink(list[int], [3, 1])) == [[], [1,], [3,], [0, 1], [2, 1], [3, 0]]  #303 (line in Coconut source)
    samples = unIO(Q.sample_(Q.arbitrary(list[bool])))  #304 (line in Coconut source)
    assert len(samples) == 11 and all((isinstance(b, bool) for xs in samples for b in xs))  #305 (line in Coconut source)
    assert len(unIO(Q.generate(Q.vectorOf(4, Q.elements("ab"))))) == 4  #306 (line in Coconut source)
    assert unIO(Q.generate(Q.listOf1(Q.arbitrary(int))))  #307 (line in Coconut source)
    assert unIO(Q.generate(Q.suchThat(Q.arbitrary(int), (_coconut_complex_partial(_coconut.operator.gt, {1: 5}, 2, ()))))) > 5  #308 (line in Coconut source)
    assert unIO(Q.generate(Q.frequency([(1, pure("x")), (0, pure("y"))]))) == "x"  #309 (line in Coconut source)
    assert unIO(Q.generate(Q.resize(0, Q.arbitrary(list[int])))) == []  #310 (line in Coconut source)
    assert unIO(Q.generate((Q.resize)(7, Q.sized(lambda n: pure(n))))) == 7  #311 (line in Coconut source)
    assert sorted(unIO(Q.generate(Q.shuffle([1, 2, 3])))) == [1, 2, 3]  #312 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_quickcheck_labels_and_generators)  #295 (line in Coconut source)
