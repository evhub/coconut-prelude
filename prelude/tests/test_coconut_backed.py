#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xa19650e1

# Compiled with Coconut version 3.3.1-post_dev8
# This file was compiled from ../../prelude-source/tests/test_coconut_backed.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Tests for the parts of the prelude backed directly by Coconut built-ins
(thread_map concurrency, frozendict maps, Expected, lift/lift_apart)."""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
import os as _coconut_os
_coconut_header_info = ('3.3.1-post_dev8', '39', True)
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
from __coconut__ import _coconut_tail_call, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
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



import time  #4 (line in Coconut source)

from prelude.base.types import Just  #6 (line in Coconut source)
from prelude.base.types import nothing  #6 (line in Coconut source)
from prelude.base.types import Left  #6 (line in Coconut source)
from prelude.base.types import Right  #6 (line in Coconut source)
from prelude.base.classes import bind  #7 (line in Coconut source)
from prelude.base.classes import pure  #7 (line in Coconut source)
from prelude.base.classes import fmap  #7 (line in Coconut source)
from prelude.base.classes import seqM  #7 (line in Coconut source)
from prelude.base.foldable import traverse  #8 (line in Coconut source)
from prelude.base.io import IO  #9 (line in Coconut source)
from prelude.base.io import unIO  #9 (line in Coconut source)
from prelude.base.show import show  #10 (line in Coconut source)
from prelude.Control.Concurrent import threadDelay  #11 (line in Coconut source)
from prelude.Control.Concurrent.Async import mapConcurrently  #12 (line in Coconut source)
from prelude.Control.Concurrent.Async import mapConcurrently_  #12 (line in Coconut source)
from prelude.Control.Concurrent.Async import forConcurrently  #12 (line in Coconut source)
from prelude.Control.Concurrent.Async import replicateConcurrently  #12 (line in Coconut source)
from prelude.Control.Concurrent.Async import concurrently  #12 (line in Coconut source)
from prelude.Control.Concurrent.Async import race  #12 (line in Coconut source)
from prelude.Control.Concurrent.Async import Concurrently  #12 (line in Coconut source)
from prelude.Control.Concurrent.Async import runConcurrently  #12 (line in Coconut source)
from prelude.Control.Parallel.Strategies import parMap  #22 (line in Coconut source)
from prelude.Control.Parallel.Strategies import rpar  #22 (line in Coconut source)
from prelude.Control.Parallel.Strategies import rseq  #22 (line in Coconut source)
from prelude.Control.Parallel.Strategies import using  #22 (line in Coconut source)
from prelude.Control.Parallel.Strategies import parListChunk  #22 (line in Coconut source)
from prelude.Control.Exception import try_  #23 (line in Coconut source)
from prelude.Control.Exception import catch  #23 (line in Coconut source)
from prelude.Control.Exception import tryJust  #23 (line in Coconut source)
from prelude.Control.Arrow import split  #24 (line in Coconut source)
from prelude.Control.Arrow import fanout  #24 (line in Coconut source)
from prelude.Data.Either import fromExpected  #25 (line in Coconut source)
from prelude.Data.Either import toExpected  #25 (line in Coconut source)
from prelude.Data.Either import tryEither  #25 (line in Coconut source)
from prelude.Data.List.NonEmpty import NonEmpty  #26 (line in Coconut source)
from prelude.Data.List.NonEmpty import groupAllWith  #26 (line in Coconut source)
import prelude.Data.Map as M  #27 (line in Coconut source)
import prelude.Data.Set as S  #28 (line in Coconut source)
from prelude import _coconut_op_U3c_U7c_U3e  #29 (line in Coconut source)


@_coconut_tco  #32 (line in Coconut source)
def _slow(n: int) -> IO:  #32 (line in Coconut source)
    return _coconut_tail_call((seqM), threadDelay(n * 5 * 10**4), IO(lambda: n))  #32 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_slow)  #32 (line in Coconut source)


def test_map_concurrently_runs_at_once() -> None:  #35 (line in Coconut source)
    start = time.time()  #36 (line in Coconut source)
    assert unIO(mapConcurrently(_slow, [3, 1, 2])) == [3, 1, 2]  #37 (line in Coconut source)
    assert time.time() - start < 0.25  #38 (line in Coconut source)
    assert unIO(mapConcurrently(_slow, (1, 2))) == (1, 2)  #39 (line in Coconut source)
    assert unIO(mapConcurrently(_slow, {"a": 1, "b": 2})) == {"a": 1, "b": 2}  #40 (line in Coconut source)
    assert unIO(mapConcurrently(_slow, Just(1))) == Just(1)  #41 (line in Coconut source)
    assert unIO(forConcurrently(NonEmpty(1, [2,]), _slow)) == NonEmpty(1, [2,])  #42 (line in Coconut source)
    assert unIO(replicateConcurrently(3, IO(lambda: 7))) == [7, 7, 7]  #43 (line in Coconut source)
    assert unIO(mapConcurrently_(_slow, [1, 2])) == ()  #44 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_map_concurrently_runs_at_once)  #35 (line in Coconut source)


def test_concurrently_and_race() -> None:  #47 (line in Coconut source)
    assert unIO(concurrently(_slow(2), _slow(1))) == (2, 1)  #48 (line in Coconut source)
    assert unIO(race(_slow(4), _slow(1))) == Right(1)  #49 (line in Coconut source)
    assert unIO(race(_slow(1), _slow(4))) == Left(1)  #50 (line in Coconut source)
    start = time.time()  #51 (line in Coconut source)
    assert unIO(runConcurrently(traverse(_coconut_base_compose(_slow, (Concurrently, 0, False)), [3, 3, 3]))) == [3, 3, 3]  #52 (line in Coconut source)
    assert time.time() - start < 0.4  #53 (line in Coconut source)
    assert unIO(runConcurrently((_coconut_op_U3c_U7c_U3e)(Concurrently(_slow(4)), Concurrently(_slow(1))))) == 1  #54 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_concurrently_and_race)  #47 (line in Coconut source)


def test_exceptions_propagate_from_threads() -> None:  #57 (line in Coconut source)
    def boom() -> int:  #58 (line in Coconut source)
        raise KeyError("k")  #59 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(boom, None, {"int": lambda: int})  #58 (line in Coconut source)


    assert (isinstance)(unIO(try_(mapConcurrently(lambda x: IO(boom), [1,]))), Left)  #61 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_exceptions_propagate_from_threads)  #57 (line in Coconut source)


def test_strategies() -> None:  #64 (line in Coconut source)
    assert parMap(rpar, (_coconut_complex_partial(_coconut.operator.mul, {1: 2}, 2, ())), [1, 2, 3]) == [2, 4, 6]  #65 (line in Coconut source)
    assert parMap(rseq, (_coconut_complex_partial(_coconut.operator.mul, {1: 2}, 2, ())), (1, 2)) == (2, 4)  #66 (line in Coconut source)
    assert parMap(parListChunk(2, rpar), (_coconut_complex_partial(_coconut.operator.pow, {1: 2}, 2, ())), [1, 2, 3, 4]) == [1, 4, 9, 16]  #67 (line in Coconut source)
    assert list(using(map((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())), range(4)), rpar)) == [1, 2, 3, 4]  #68 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_strategies)  #64 (line in Coconut source)


def test_expected_is_a_monad() -> None:  #71 (line in Coconut source)
    assert bind(Expected(2), lambda x: pure(x + 1)) == Expected(3)  # type: ignore  #72 (line in Coconut source)
    err = KeyError("k")  #73 (line in Coconut source)
    assert bind(Expected(error=err), lambda x: pure(1)) == Expected(error=err)  #74 (line in Coconut source)
    assert fmap((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())), Expected(1)) == Expected(2)  #75 (line in Coconut source)
    assert fromExpected(Expected(1)) == Right(1)  #76 (line in Coconut source)
    assert fromExpected(Expected(error=err)) == Left(err)  #77 (line in Coconut source)
    assert toExpected(Right(1)) == Expected(1)  #78 (line in Coconut source)
    assert (isinstance)(tryEither(lambda: 1 // 0), Left)  #79 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_expected_is_a_monad)  #71 (line in Coconut source)


def test_exceptions_via_safe_call() -> None:  #82 (line in Coconut source)
    def boom() -> int:  #83 (line in Coconut source)
        raise KeyError("k")  #84 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(boom, None, {"int": lambda: int})  #83 (line in Coconut source)


    @_coconut_tco  #86 (line in Coconut source)
    def on_key_error(e: KeyError) -> IO:  #86 (line in Coconut source)
        return _coconut_tail_call(IO, lambda: "handled")  #86 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(on_key_error, None, {"KeyError": lambda: KeyError, "IO": lambda: IO})  #86 (line in Coconut source)


    assert (isinstance)(unIO(try_(IO(boom))), Left)  #88 (line in Coconut source)
    assert unIO(try_(IO(lambda: 5))) == Right(5)  #89 (line in Coconut source)
    assert unIO(catch(IO(boom), on_key_error)) == "handled"  #90 (line in Coconut source)
    try:  #91 (line in Coconut source)
        unIO(catch(IO(lambda: 1 // 0), on_key_error))  #92 (line in Coconut source)
    except ZeroDivisionError:  #93 (line in Coconut source)
        pass  #94 (line in Coconut source)
    else:  #95 (line in Coconut source)
        assert False  #96 (line in Coconut source)
    assert unIO(tryJust(lambda e: Just("key") if (isinstance)(e, KeyError) else nothing, IO(boom))) == Left("key")  #97 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_exceptions_via_safe_call)  #82 (line in Coconut source)


def test_maps_are_frozendicts() -> None:  #100 (line in Coconut source)
    m = M.fromList([(2, "b"), (1, "a")])  #101 (line in Coconut source)
    assert (isinstance)(m, frozendict)  #102 (line in Coconut source)
    assert show(m) == 'fromList [(1,"a"),(2,"b")]'  #103 (line in Coconut source)
    assert hash(m) == hash(M.fromList([(1, "a"), (2, "b")]))  #104 (line in Coconut source)
    assert fmap(str.upper, m) == {1: "A", 2: "B"}  #105 (line in Coconut source)
    assert (isinstance)(fmap(str.upper, m), frozendict)  #106 (line in Coconut source)
    assert (isinstance)(M.insert(0, "z", m), frozendict)  #107 (line in Coconut source)
    assert M.fromListWith(lambda new, old: new + old, [("x", "a"), ("x", "c")]) == {"x": "ca"}  #108 (line in Coconut source)
    assert M.fromListWithKey(lambda k, new, old: k + new + old, [("x", "a"), ("x", "c")]) == {"x": "xca"}  #109 (line in Coconut source)
    assert S.size(S.fromList([m, M.fromList([(1, "a"), (2, "b")])])) == 1  #110 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_maps_are_frozendicts)  #100 (line in Coconut source)


def test_arrow_and_grouping() -> None:  #113 (line in Coconut source)
    assert split((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())), str)((1, 2)) == (2, "2")  #114 (line in Coconut source)
    assert fanout((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())), str)(1) == (2, "1")  #115 (line in Coconut source)
    assert groupAllWith(len, ["ab", "c", "de", "f"]) == [NonEmpty("c", ["f",]), NonEmpty("ab", ["de",])]  #116 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_arrow_and_grouping)  #113 (line in Coconut source)
