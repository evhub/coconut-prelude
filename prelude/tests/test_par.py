#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x5cbd04f

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../prelude-source/tests/test_par.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Tests for the parallel and monad-par packages."""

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

from prelude import Just  #7 (line in Coconut source)
from prelude import nothing  #7 (line in Coconut source)
from prelude import bind  #7 (line in Coconut source)
from prelude import seqM  #7 (line in Coconut source)
from prelude import pure  #7 (line in Coconut source)
from prelude import do  #7 (line in Coconut source)
from prelude.Control.Monad.Par import Par  #8 (line in Coconut source)
from prelude.Control.Monad.Par import IVar  #8 (line in Coconut source)
from prelude.Control.Monad.Par import fork  #8 (line in Coconut source)
from prelude.Control.Monad.Par import get  #8 (line in Coconut source)
from prelude.Control.Monad.Par import new  #8 (line in Coconut source)
from prelude.Control.Monad.Par import newFull  #8 (line in Coconut source)
from prelude.Control.Monad.Par import parMap  #8 (line in Coconut source)
from prelude.Control.Monad.Par import parMapM  #8 (line in Coconut source)
from prelude.Control.Monad.Par import parMapReduceRange  #8 (line in Coconut source)
from prelude.Control.Monad.Par import put  #8 (line in Coconut source)
from prelude.Control.Monad.Par import runPar  #8 (line in Coconut source)
from prelude.Control.Monad.Par import spawn  #8 (line in Coconut source)
from prelude.Control.Monad.Par import spawnP  #8 (line in Coconut source)
from prelude.Control.Parallel import par  #23 (line in Coconut source)
from prelude.Control.Parallel import pseq  #23 (line in Coconut source)
from prelude.Control.Parallel.Strategies import parBuffer  #24 (line in Coconut source)
from prelude.Control.Parallel.Strategies import parFmap  #24 (line in Coconut source)
from prelude.Control.Parallel.Strategies import parListN  #24 (line in Coconut source)
from prelude.Control.Parallel.Strategies import parListSplitAt  #24 (line in Coconut source)
from prelude.Control.Parallel.Strategies import parTraversable  #24 (line in Coconut source)
from prelude.Control.Parallel.Strategies import rpar  #24 (line in Coconut source)
from prelude.Control.Parallel.Strategies import rseq  #24 (line in Coconut source)
from prelude.Control.Parallel.Strategies import using  #24 (line in Coconut source)
from prelude.Data.Tree import Node  #27 (line in Coconut source)
from prelude.tests.helpers import raised  #28 (line in Coconut source)


def test_strategies() -> None:  #31 (line in Coconut source)
    assert (par(1, 2), pseq(1, 2)) == (2, 2)  #32 (line in Coconut source)
    double = lambda x: x * 2  #33 (line in Coconut source)
    assert parFmap(rpar, double, Node(1, [Node(2), Node(3)])) == Node(  #34 (line in Coconut source)
        2, [Node(4), Node(6)])  #35 (line in Coconut source)
    assert ((  #37 (line in Coconut source)
            parFmap(rpar, double, {"a": 1}),  #39 (line in Coconut source)
            parFmap(rseq, double, Just(1)),  #40 (line in Coconut source)
            parTraversable(rpar)(double, nothing))  #41 (line in Coconut source)
        == ({"a": 2}, Just(2), nothing))  #43 (line in Coconut source)
    assert list(parListN(1, rpar)(double, [1, 2, 3])) == [2, 4, 6]  #45 (line in Coconut source)
    assert using([1, 2, 3], parListSplitAt(2, rpar, rseq)) == [1, 2, 3]  #46 (line in Coconut source)
    assert list(_coconut_iter_getitem(parBuffer(4, rpar)(double, count()), _coconut.slice(None, 6))) == [0, 2, 4, 6, 8, 10]  #47 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_strategies)  #31 (line in Coconut source)


@do  #50 (line in Coconut source)
async def fib(n: int) -> Par[int]:  #51 (line in Coconut source)
    if n < 2:  #52 (line in Coconut source)
        return pure(n)  #53 (line in Coconut source)
    left = await spawn(fib(n - 1))  #54 (line in Coconut source)
    right = await fib(n - 2)  #55 (line in Coconut source)
    return pure(await get(left) + right)  #56 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(fib)  #50 (line in Coconut source)


def test_par() -> None:  #59 (line in Coconut source)
    assert runPar(fib(8)) == 21  #60 (line in Coconut source)
    @_coconut_tco  #61 (line in Coconut source)
    def _coconut_lambda_0(v: IVar):  #61 (line in Coconut source)
        return _coconut_tail_call_of((seqM))(fork(put(v, 5)), get(v))  #61 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_0, None, lambda: {"IVar": lambda: IVar})  #61 (line in Coconut source)



    assert runPar((bind)(new, (_coconut_lambda_0))) == 5  #61 (line in Coconut source)
    assert runPar((bind)(newFull(1), get)) == 1  #62 (line in Coconut source)
    assert runPar(parMap((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())), [1, 2, 3])) == [2, 3, 4]  #63 (line in Coconut source)
    assert runPar(parMapM(lambda x: pure(x * 2), {"a": 1})) == {"a": 2}  #64 (line in Coconut source)
    assert (  #65 (line in Coconut source)
        runPar(parMapReduceRange(10, (1, 100), lambda i: pure(i), lambda x, y: pure(x + y), 0))  #66 (line in Coconut source)
        == 5050)  #67 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_par)  #59 (line in Coconut source)


def test_par_runs_in_parallel() -> None:  #71 (line in Coconut source)
    start = time.monotonic()  #72 (line in Coconut source)
    slow = lambda x: time.sleep(0.05) or x  #73 (line in Coconut source)
    assert runPar(parMap(slow, list(range(20)))) == list(range(20))  #74 (line in Coconut source)
    assert time.monotonic() - start < 0.7  #75 (line in Coconut source)
    assert runPar((bind)(spawnP(lambda: slow(3)), get)) == 3  #76 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_par_runs_in_parallel)  #71 (line in Coconut source)


def test_par_errors_among_threads() -> None:  #79 (line in Coconut source)
    # (a thread that has nothing to do with it, so that this isn't a deadlock)
    done = threading.Event()  #81 (line in Coconut source)
    threading.Thread(target=done.wait, daemon=True).start()  #82 (line in Coconut source)

    def boom() -> T.Any:  #84 (line in Coconut source)
        raise KeyError("boom")  #85 (line in Coconut source)

    # the main thread waits for the fork that fails, or one of the others does
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(boom, None, lambda: {"T": lambda: T})  #84 (line in Coconut source)


    assert (isinstance)(raised(lambda: runPar((bind)(spawnP(boom), get))), KeyError)  #88 (line in Coconut source)
    waiting = (bind)(new,  #89 (line in Coconut source)
        (lambda ivar: (seqM)((seqM)(fork((bind)(get(ivar), (lambda _: pure(())))), spawnP(boom)), pure(1))))  #90 (line in Coconut source)
    assert (isinstance)(raised(lambda: runPar(waiting)), KeyError)  #92 (line in Coconut source)
    # or the main thread does
    failing = (bind)(new,  #94 (line in Coconut source)
        (lambda ivar: (bind)((seqM)(fork((bind)(get(ivar), (lambda _: pure(())))), newFull(1)), _coconut_complex_partial(put, {1: 2}, 2, ()))))  #95 (line in Coconut source)
    assert "already full" in str(raised(lambda: runPar(failing)))  #99 (line in Coconut source)
    done.set()  #100 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_par_errors_among_threads)  #79 (line in Coconut source)


def test_par_errors() -> None:  #103 (line in Coconut source)
    def boom() -> T.Any:  #104 (line in Coconut source)
        raise KeyError("boom")  #105 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(boom, None, lambda: {"T": lambda: T})  #104 (line in Coconut source)


    assert (isinstance)(raised(lambda: runPar((bind)(spawnP(boom), get))), KeyError)  #107 (line in Coconut source)
    assert (isinstance)(raised(lambda: runPar((seqM)(spawnP(boom), pure(1)))), KeyError)  #108 (line in Coconut source)
    def _coconut_lambda_builder_0():  #109 (line in Coconut source)
        @_coconut_tco  #109 (line in Coconut source)
        def _coconut_lambda_1(v: IVar):  #110 (line in Coconut source)
            return _coconut_tail_call_of(put)(v, 2)  #110 (line in Coconut source)
        if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_1, None,  #109 (line in Coconut source)
            lambda: {"IVar": lambda: IVar})  #110 (line in Coconut source)




        return _coconut_lambda_1  #109 (line in Coconut source)
    assert "already full" in str(  #109 (line in Coconut source)
        raised(lambda: runPar((bind)(newFull(1), (_coconut_lambda_builder_0())))))  #110 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_par_errors)  #103 (line in Coconut source)
