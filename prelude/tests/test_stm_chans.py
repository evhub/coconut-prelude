#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x44513505

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../prelude-source/tests/test_stm_chans.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Tests for the closable and bounded channels of the stm-chans package."""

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
    from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, count, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, fmap, starmap, reiterable, scan, groupsof, memoize, zip_longest, override, flatten, ident, call, safe_call, flip, const, lift, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, unfold, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, MatchError, CoconutWarning, MYPY, enumerate, filter, map, max, min, reversed, zip, concurrent_map, datamaker, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType]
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

import pytest  #5 (line in Coconut source)

from prelude import IO  #7 (line in Coconut source)
from prelude import Just  #7 (line in Coconut source)
from prelude import do  #7 (line in Coconut source)
from prelude import maybe  #7 (line in Coconut source)
from prelude import nothing  #7 (line in Coconut source)
from prelude import pure  #7 (line in Coconut source)
from prelude import seqM  #7 (line in Coconut source)
from prelude import unIO  #7 (line in Coconut source)
from prelude import bind  #7 (line in Coconut source)
from prelude.Control.Concurrent import forkIO  #8 (line in Coconut source)
from prelude.Control.Concurrent.Async import withAsync  #9 (line in Coconut source)
from prelude.Control.Concurrent.Async import wait  #9 (line in Coconut source)
from prelude.Control.Monad import forM_  #10 (line in Coconut source)
from prelude.Control.Monad import replicateM  #10 (line in Coconut source)
from prelude.Control.Monad.STM import atomically  #11 (line in Coconut source)
import prelude.Control.Concurrent.STM.TBChan as TBChan  #12 (line in Coconut source)
import prelude.Control.Concurrent.STM.TBMChan as TBMChan  #13 (line in Coconut source)
import prelude.Control.Concurrent.STM.TBMQueue as TBMQueue  #14 (line in Coconut source)
import prelude.Control.Concurrent.STM.TMChan as TMChan  #15 (line in Coconut source)
import prelude.Control.Concurrent.STM.TMQueue as TMQueue  #16 (line in Coconut source)


@_coconut_tco  #19 (line in Coconut source)
def run(stm: T.Any) -> T.Any:  #19 (line in Coconut source)
    return _coconut_tail_call_of(unIO)(atomically(stm))  #19 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(run)  #19 (line in Coconut source)


@_coconut_tco  #22 (line in Coconut source)
def of(module: T.Any, name: str) -> T.Any:  #22 (line in Coconut source)
    """E.g. of(TMQueue, "read_") is readTMQueue."""  #23 (line in Coconut source)
    return _coconut_tail_call_of(getattr)(module, name.replace("_", module.__name__.rsplit(".", 1)[1]))  #24 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(of)  #22 (line in Coconut source)


CLOSABLE = [TMQueue, TMChan, TBMQueue, TBMChan]  #27 (line in Coconut source)
BOUNDED = [TBMQueue, TBMChan, TBChan]  #28 (line in Coconut source)


@_coconut_tco  #31 (line in Coconut source)
def new(module: T.Any, capacity: int=10) -> T.Any:  #31 (line in Coconut source)
    if module in BOUNDED:  #34 (line in Coconut source)
        return _coconut_tail_call_of(unIO)(of(module, "new_IO")(capacity))  #33 (line in Coconut source)
    return _coconut_tail_call_of(unIO)(of(module, "new_IO"))  #35 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(new)  #31 (line in Coconut source)


@pytest.mark.parametrize("module", CLOSABLE)  #39 (line in Coconut source)
def test_closing(module: T.Any) -> None:  #40 (line in Coconut source)
    q = new(module)  #41 (line in Coconut source)
    assert (  #42 (line in Coconut source)
        run(of(module, "tryRead_")(q)) == Just(nothing) == run(of(module, "tryPeek_")(q)))  #43 (line in Coconut source)
    assert run((seqM)(of(module, "write_")(q, 1), of(module, "write_")(q, 2))) == ()  #45 (line in Coconut source)
    assert run(of(module, "read_")(q)) == Just(1)  #46 (line in Coconut source)
    assert run((seqM)(of(module, "unGet_")(q, 0), of(module, "peek_")(q))) == Just(0)  #47 (line in Coconut source)
    assert run(of(module, "isClosed_")(q)) is False  #48 (line in Coconut source)
    run(of(module, "close_")(q))  #49 (line in Coconut source)
    run(of(module, "write_")(q, 3))  #50 (line in Coconut source)
    assert run(of(module, "isClosed_")(q)) is True  #51 (line in Coconut source)
    # what was there can still be read
    assert run(of(module, "tryRead_")(q)) == Just(Just(0))  #53 (line in Coconut source)
    assert run(of(module, "tryPeek_")(q)) == Just(Just(2))  #54 (line in Coconut source)
    assert run(of(module, "isEmpty_")(q)) is False  #55 (line in Coconut source)
    assert run(of(module, "read_")(q)) == Just(2)  #56 (line in Coconut source)
    assert run(of(module, "read_")(q)) == nothing == run(of(module, "peek_")(q))  #57 (line in Coconut source)
    assert run(of(module, "tryRead_")(q)) == nothing == run(of(module, "tryPeek_")(q))  #58 (line in Coconut source)
    assert run(of(module, "isEmpty_")(q)) is True  #59 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_closing)  #39 (line in Coconut source)


@pytest.mark.parametrize("module", CLOSABLE)  #62 (line in Coconut source)
def test_consumers_stop_when_it_closes(module: T.Any) -> None:  #63 (line in Coconut source)
    @do  #64 (line in Coconut source)
    async def drained(q, total) -> IO[int]:  #65 (line in Coconut source)
        item: T.Any = await atomically(of(module, "read_")(q))  #66 (line in Coconut source)
        return maybe(pure(total), lambda x: drained(q, total + x), item)  #67 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(drained, None, lambda: {"IO": lambda: IO, "int": lambda: int})  #64 (line in Coconut source)


    @do  #69 (line in Coconut source)
    async def go() -> IO[int]:  #70 (line in Coconut source)
        q = await IO(lambda: new(module, 2))  #71 (line in Coconut source)
        await forkIO(  #72 (line in Coconut source)
            (seqM)(  #74 (line in Coconut source)
            forM_(range(100), lambda x: atomically(of(module, "write_")(q, x))),  #73 (line in Coconut source)
            atomically(of(module, "close_")(q))))  #74 (line in Coconut source)
        totals = await withAsync(  #76 (line in Coconut source)
            drained(q, 0),  #77 (line in Coconut source)
            lambda a: (bind)(drained(q, 0), (lambda n: (bind)(wait(a), (lambda m: pure(n + m))))))  #78 (line in Coconut source)
        return pure(totals)  #80 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(go, None, lambda: {"IO": lambda: IO, "int": lambda: int})  #69 (line in Coconut source)


    assert unIO(go()) == sum(range(100))  #82 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_consumers_stop_when_it_closes)  #62 (line in Coconut source)


@pytest.mark.parametrize("module", BOUNDED)  #85 (line in Coconut source)
def test_bounds(module: T.Any) -> None:  #86 (line in Coconut source)
    just = Just if module in CLOSABLE else ident  #87 (line in Coconut source)
    q = new(module, 2)  #88 (line in Coconut source)
    try_write = of(module, "tryWrite_")  #89 (line in Coconut source)
    free = of(module, "freeSlots_")  #90 (line in Coconut source)
    assert [run(try_write(q, x)) for x in "abc"] == [just(True), just(True), just(False)]  #91 (line in Coconut source)
    assert run(of(module, "isFull_")(q)) is True and run(free(q)) == 0  #92 (line in Coconut source)
    assert run(of(module, "read_")(q)) == just("a")  #93 (line in Coconut source)
    assert run(free(q)) == 1  #94 (line in Coconut source)
    run((seqM)(of(module, "unGet_")(q, "z"), of(module, "unGet_")(q, "y")))  #95 (line in Coconut source)
    assert run(free(q)) == -1 and run(of(module, "isFull_")(q)) is True  #96 (line in Coconut source)
    assert unIO(atomically(replicateM(3, of(module, "read_")(q)))) == [  #97 (line in Coconut source)
        just("y"), just("z"), just("b")]  #98 (line in Coconut source)
    assert run(free(q)) == 2 == run(of(module, "estimateFreeSlots_")(q))  #100 (line in Coconut source)
    if module in CLOSABLE:  #101 (line in Coconut source)
        run(of(module, "close_")(q))  #102 (line in Coconut source)
        assert run(try_write(q, "x")) == nothing  #103 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_bounds)  #85 (line in Coconut source)


def test_broadcasts() -> None:  #106 (line in Coconut source)
    q = unIO(TMChan.newBroadcastTMChanIO)  #107 (line in Coconut source)
    readers = [run(TMChan.dupTMChan(q)) for _ in range(2)]  #108 (line in Coconut source)
    run((seqM)(TMChan.writeTMChan(q, 1), TMChan.closeTMChan(q)))  #109 (line in Coconut source)
    assert [run(TMChan.readTMChan(r)) for r in readers] == [Just(1),] * 2  #110 (line in Coconut source)
    assert [run(TMChan.readTMChan(r)) for r in readers] == [nothing,] * 2  #111 (line in Coconut source)
    assert unIO(TMChan.isClosedTMChanIO(readers[0])) is True  #112 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_broadcasts)  #106 (line in Coconut source)
