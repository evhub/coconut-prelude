#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x89010669

# Compiled with Coconut version 3.4.0-post_dev36
# This file was compiled from ../../prelude-source/tests/test_mixed_monads.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Tests of do blocks and class methods that mix the actions of different monads
in one stack: each uses plain State, Reader, and Writer actions (what get, ask,
and tell are) where the type of the whole stack isn't known until it's run.
"""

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



if TYPE_CHECKING:  #7 (line in Coconut source)
    import typing as T  #7 (line in Coconut source)
else:  #7 (line in Coconut source)
    try:  #7 (line in Coconut source)
        T = _coconut.typing  #7 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #7 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #7 (line in Coconut source)

from prelude import IO  #9 (line in Coconut source)
from prelude import Just  #9 (line in Coconut source)
from prelude import Left  #9 (line in Coconut source)
from prelude import Right  #9 (line in Coconut source)
from prelude import bind  #9 (line in Coconut source)
from prelude import mapM_  #9 (line in Coconut source)
from prelude import nothing  #9 (line in Coconut source)
from prelude import pure  #9 (line in Coconut source)
from prelude import putStr  #9 (line in Coconut source)
from prelude import traverse  #9 (line in Coconut source)
from prelude import unIO  #9 (line in Coconut source)
from prelude import asTypeOf  #9 (line in Coconut source)
from prelude import do  #9 (line in Coconut source)
from prelude import _coconut_op_U3c_U7c_U3e  #9 (line in Coconut source)
from prelude import _coconut_op_U2a_U3e  #9 (line in Coconut source)
from prelude import _coconut_op_U3c_U24_U3e  #9 (line in Coconut source)
from prelude import _coconut_op_U3c_U2a_U3e  #9 (line in Coconut source)
from prelude.base.classes import liftIO  #28 (line in Coconut source)
from prelude.Control.Applicative import many  #29 (line in Coconut source)
from prelude.Control.Concurrent.STM.TVar import newTVarIO  #30 (line in Coconut source)
from prelude.Control.Concurrent.STM.TVar import readTVar  #30 (line in Coconut source)
from prelude.Control.Monad import filterM  #31 (line in Coconut source)
from prelude.Control.Monad import foldM  #31 (line in Coconut source)
from prelude.Control.Monad import forM_  #31 (line in Coconut source)
from prelude.Control.Monad import forever  #31 (line in Coconut source)
from prelude.Control.Monad import guard  #31 (line in Coconut source)
from prelude.Control.Monad import when  #31 (line in Coconut source)
from prelude.Control.Monad.Catch import bracket  #32 (line in Coconut source)
from prelude.Control.Monad.Catch import throwM  #32 (line in Coconut source)
from prelude.Control.Monad.Catch import try_  #32 (line in Coconut source)
from prelude.Control.Monad.Cont import callCC  #33 (line in Coconut source)
from prelude.Control.Monad.Cont import evalContT  #33 (line in Coconut source)
from prelude.Control.Monad.Except import catchError  #34 (line in Coconut source)
from prelude.Control.Monad.Except import runExceptT  #34 (line in Coconut source)
from prelude.Control.Monad.Except import throwError  #34 (line in Coconut source)
from prelude.Control.Monad.Logic import observeAllT  #35 (line in Coconut source)
from prelude.Control.Monad.RWS import runRWS  #36 (line in Coconut source)
from prelude.Control.Monad.Reader import ask  #37 (line in Coconut source)
from prelude.Control.Monad.Reader import asks  #37 (line in Coconut source)
from prelude.Control.Monad.Reader import local  #37 (line in Coconut source)
from prelude.Control.Monad.Reader import runReader  #37 (line in Coconut source)
from prelude.Control.Monad.Reader import runReaderT  #37 (line in Coconut source)
from prelude.Control.Monad.STM import atomically  #38 (line in Coconut source)
from prelude.Control.Monad.State import evalStateT  #39 (line in Coconut source)
from prelude.Control.Monad.State import execState  #39 (line in Coconut source)
from prelude.Control.Monad.State import get  #39 (line in Coconut source)
from prelude.Control.Monad.State import gets  #39 (line in Coconut source)
from prelude.Control.Monad.State import modify  #39 (line in Coconut source)
from prelude.Control.Monad.State import put  #39 (line in Coconut source)
from prelude.Control.Monad.State import runState  #39 (line in Coconut source)
from prelude.Control.Monad.State import runStateT  #39 (line in Coconut source)
from prelude.Control.Monad.Trans.Maybe import runMaybeT  #40 (line in Coconut source)
from prelude.Control.Monad.Writer import censor  #41 (line in Coconut source)
from prelude.Control.Monad.Writer import listen  #41 (line in Coconut source)
from prelude.Control.Monad.Writer import runWriter  #41 (line in Coconut source)
from prelude.Control.Monad.Writer import tell  #41 (line in Coconut source)
from prelude.Data.Foldable import asum  #42 (line in Coconut source)
from prelude.Pipes import each  #43 (line in Coconut source)
from prelude.Pipes import runEffect  #43 (line in Coconut source)
from prelude.Pipes import _coconut_op_U3e_U2d_U3e  #43 (line in Coconut source)
from prelude.tests.helpers import raised  #44 (line in Coconut source)
import prelude.Control.Exception as E  #45 (line in Coconut source)
import prelude.Control.Monad.Catch as C  #46 (line in Coconut source)
import prelude.Pipes.Prelude as PP  #47 (line in Coconut source)


def test_pure_first() -> None:  #50 (line in Coconut source)
    @do  #51 (line in Coconut source)
    async def m() -> T.Any:  #52 (line in Coconut source)
        x = await pure(5)  #53 (line in Coconut source)
        await modify((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())))  #54 (line in Coconut source)
        return pure(x)  #55 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(m, None, lambda: {"T": lambda: T})  #51 (line in Coconut source)


    assert unIO(runStateT(m(), 0)) == (5, 1)  #57 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_pure_first)  #50 (line in Coconut source)


def test_when() -> None:  #60 (line in Coconut source)
    @do  #61 (line in Coconut source)
    async def m(b: T.Any) -> T.Any:  #62 (line in Coconut source)
        await when(b, put(3))  #63 (line in Coconut source)
        await liftIO(IO(lambda: None))  #64 (line in Coconut source)
        return pure(())  #65 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(m, None, lambda: {"T": lambda: T})  #61 (line in Coconut source)


    assert unIO(runStateT(m(True), 0)) == ((), 3)  #67 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_when)  #60 (line in Coconut source)


def test_forM_() -> None:  #70 (line in Coconut source)
    out: T.List[T.Any] = []  #71 (line in Coconut source)

    @do  #73 (line in Coconut source)
    async def m() -> T.Any:  #74 (line in Coconut source)
        await forM_([1, 2, 3], lambda x: modify((_coconut_complex_partial(_coconut.operator.add, {1: x}, 2, ()))))  #75 (line in Coconut source)
        await forM_([1, 2, 3], lambda x: liftIO(IO(lambda: out.append(x))))  #76 (line in Coconut source)
        return pure(out)  #77 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(m, None, lambda: {"T": lambda: T})  #73 (line in Coconut source)


    assert unIO(runStateT(m(), 0)) == ([1, 2, 3], 6)  #79 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_forM_)  #70 (line in Coconut source)


def test_three_effects() -> None:  #82 (line in Coconut source)
    @do  #83 (line in Coconut source)
    async def m() -> T.Any:  #84 (line in Coconut source)
        r = await ask  #85 (line in Coconut source)
        s = await get  #86 (line in Coconut source)
        await when(s > 5, throwError("big"))  #87 (line in Coconut source)
        await put(s + 1)  #88 (line in Coconut source)
        return pure(r + s + 1)  #89 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(m, None, lambda: {"T": lambda: T})  #83 (line in Coconut source)


    assert unIO(runStateT(runExceptT(runReaderT(m(), 10)), 1)) == (Right(12), 2)  #91 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_three_effects)  #82 (line in Coconut source)


def test_writer_first() -> None:  #94 (line in Coconut source)
    @do  #95 (line in Coconut source)
    async def m() -> T.Any:  #96 (line in Coconut source)
        await tell(["a",])  #97 (line in Coconut source)
        s = await get  #98 (line in Coconut source)
        r = await ask  #99 (line in Coconut source)
        await put(s + r)  #100 (line in Coconut source)
        return pure(s)  #101 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(m, None, lambda: {"T": lambda: T})  #95 (line in Coconut source)


    assert runRWS(m(), 1, 3) == (3, 4, ["a",])  #103 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_writer_first)  #94 (line in Coconut source)


def test_guard() -> None:  #106 (line in Coconut source)
    @do  #107 (line in Coconut source)
    async def m() -> T.Any:  #108 (line in Coconut source)
        n = await get  #109 (line in Coconut source)
        await guard(n > 5)  #110 (line in Coconut source)
        return pure(n)  #111 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(m, None, lambda: {"T": lambda: T})  #107 (line in Coconut source)


    assert unIO(evalStateT(runMaybeT(m()), 1)) == nothing  #113 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_guard)  #106 (line in Coconut source)


def test_guard_alt() -> None:  #116 (line in Coconut source)
    @do  #117 (line in Coconut source)
    async def m() -> T.Any:  #118 (line in Coconut source)
        n = await get  #119 (line in Coconut source)
        await ((_coconut_op_U3c_U7c_U3e)(guard(n > 5), put(7)))  #120 (line in Coconut source)
        return get  #121 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(m, None, lambda: {"T": lambda: T})  #117 (line in Coconut source)


    assert unIO(evalStateT(runMaybeT(m()), 1)) == Just(7)  #123 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_guard_alt)  #116 (line in Coconut source)


def test_callCC() -> None:  #126 (line in Coconut source)
    @do  #127 (line in Coconut source)
    async def body(k: T.Any) -> T.Any:  #128 (line in Coconut source)
        await forM_(range(10), lambda i: (_coconut_op_U2a_U3e)(modify((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ()))), when(i == 3, k(i))))  #129 (line in Coconut source)
        return pure(-1)  #130 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(body, None, lambda: {"T": lambda: T})  #127 (line in Coconut source)


    assert unIO(evalContT(runStateT(callCC(body), 0))) == (3, 4)  #132 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_callCC)  #126 (line in Coconut source)


def test_logicT() -> None:  #135 (line in Coconut source)
    @do  #136 (line in Coconut source)
    async def m() -> T.Any:  #137 (line in Coconut source)
        x = await asum(map(pure, range(1, 4)))  #138 (line in Coconut source)
        y = await asum(map(pure, range(3, 6)))  #139 (line in Coconut source)
        await guard(x + y == 6)  #140 (line in Coconut source)
        await liftIO(IO(lambda: None))  #141 (line in Coconut source)
        return pure((x, y))  #142 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(m, None, lambda: {"T": lambda: T})  #136 (line in Coconut source)


    assert unIO(observeAllT(m())) == [(1, 5), (2, 4), (3, 3)]  #144 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_logicT)  #135 (line in Coconut source)


def test_stm() -> None:  #147 (line in Coconut source)
    v = unIO(newTVarIO(5))  #148 (line in Coconut source)

    @do  #150 (line in Coconut source)
    async def m() -> T.Any:  #151 (line in Coconut source)
        await modify((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())))  #152 (line in Coconut source)
        x = await liftIO(atomically(readTVar(v)))  #153 (line in Coconut source)
        return pure(x)  #154 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(m, None, lambda: {"T": lambda: T})  #150 (line in Coconut source)


    assert unIO(runStateT(m(), 0)) == (5, 1)  #156 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_stm)  #147 (line in Coconut source)


def test_listen() -> None:  #159 (line in Coconut source)
    @do  #160 (line in Coconut source)
    async def inner() -> T.Any:  #161 (line in Coconut source)
        r = await ask  #162 (line in Coconut source)
        await tell(["x",])  #163 (line in Coconut source)
        return pure(r)  #164 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(inner, None, lambda: {"T": lambda: T})  #160 (line in Coconut source)


    assert runWriter(runReaderT(listen(inner()), 3)) == ((3, ["x",]), ["x",])  #166 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_listen)  #159 (line in Coconut source)


def test_local_state() -> None:  #169 (line in Coconut source)
    @do  #170 (line in Coconut source)
    async def inner() -> T.Any:  #171 (line in Coconut source)
        s = await get  #172 (line in Coconut source)
        r = await ask  #173 (line in Coconut source)
        return pure((r, s))  #174 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(inner, None, lambda: {"T": lambda: T})  #170 (line in Coconut source)


    @do  #176 (line in Coconut source)
    async def m() -> T.Any:  #177 (line in Coconut source)
        a = await ask  #178 (line in Coconut source)
        b = await local((_coconut_complex_partial(_coconut.operator.add, {1: 10}, 2, ())), inner())  #179 (line in Coconut source)
        return pure(b)  #180 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(m, None, lambda: {"T": lambda: T})  #176 (line in Coconut source)


    assert runState(runReaderT(m(), 1), 1) == ((11, 1), 1)  #182 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_local_state)  #169 (line in Coconut source)


def test_catchError() -> None:  #185 (line in Coconut source)
    @do  #186 (line in Coconut source)
    async def bad() -> T.Any:  #187 (line in Coconut source)
        await modify((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())))  #188 (line in Coconut source)
        await throwError("no")  #189 (line in Coconut source)
        return pure("yes")  #190 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(bad, None, lambda: {"T": lambda: T})  #186 (line in Coconut source)


    assert runState(runExceptT(catchError(bad(), pure)), 0) == (Right("no"), 1)  #192 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_catchError)  #185 (line in Coconut source)


def test_catchError_after_get() -> None:  #195 (line in Coconut source)
    @do  #196 (line in Coconut source)
    async def bad() -> T.Any:  #197 (line in Coconut source)
        await modify((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())))  #198 (line in Coconut source)
        await throwError("no")  #199 (line in Coconut source)
        return pure("yes")  #200 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(bad, None, lambda: {"T": lambda: T})  #196 (line in Coconut source)


    @do  #202 (line in Coconut source)
    async def m() -> T.Any:  #203 (line in Coconut source)
        s = await get  #204 (line in Coconut source)
        r = await catchError(bad(), pure)  #205 (line in Coconut source)
        return pure(r)  #206 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(m, None, lambda: {"T": lambda: T})  #202 (line in Coconut source)


    assert runState(runExceptT(m()), 0) == (Right("no"), 1)  #208 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_catchError_after_get)  #195 (line in Coconut source)


def test_traverse() -> None:  #211 (line in Coconut source)
    @do  #212 (line in Coconut source)
    async def acc(x: T.Any) -> T.Any:  #213 (line in Coconut source)
        s = await get  #214 (line in Coconut source)
        await put(s + x)  #215 (line in Coconut source)
        await liftIO(IO(lambda: None))  #216 (line in Coconut source)
        return pure(s + x)  #217 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(acc, None, lambda: {"T": lambda: T})  #212 (line in Coconut source)


    assert unIO(runStateT(traverse(acc, [1, 2, 3]), 0)) == ([1, 3, 6], 6)  #219 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_traverse)  #211 (line in Coconut source)


def test_applicative() -> None:  #222 (line in Coconut source)
    f = (_coconut_op_U3c_U2a_U3e)((_coconut_op_U3c_U24_U3e)((lambda x: lambda y: x + y), gets((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())))), asks((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ()))))  #223 (line in Coconut source)
    assert runState(runReaderT(f, 0), 1) == (3, 1)  #224 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_applicative)  #222 (line in Coconut source)


def test_pipes() -> None:  #227 (line in Coconut source)
    assert execState(runEffect((_coconut_op_U3e_U2d_U3e)(each([1, 2, 3]), PP.mapM_(lambda x: modify((_coconut_complex_partial(_coconut.operator.add, {1: x}, 2, ())))))), 0) == 6  #228 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_pipes)  #227 (line in Coconut source)


def test_local_lift() -> None:  #231 (line in Coconut source)
    @do  #232 (line in Coconut source)
    async def inner() -> T.Any:  #233 (line in Coconut source)
        r = await ask  #234 (line in Coconut source)
        await liftIO(IO(lambda: None))  #235 (line in Coconut source)
        r2 = await ask  #236 (line in Coconut source)
        return pure((r, r2))  #237 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(inner, None, lambda: {"T": lambda: T})  #232 (line in Coconut source)


    assert unIO(runReaderT(local((_coconut_complex_partial(_coconut.operator.add, {1: 10}, 2, ())), inner()), 1)) == (11, 11)  #239 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_local_lift)  #231 (line in Coconut source)


def test_nested_local() -> None:  #242 (line in Coconut source)
    @do  #243 (line in Coconut source)
    async def innermost() -> T.Any:  #244 (line in Coconut source)
        r = await ask  #245 (line in Coconut source)
        await put(5)  #246 (line in Coconut source)
        return pure(r)  #247 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(innermost, None, lambda: {"T": lambda: T})  #243 (line in Coconut source)


    @do  #249 (line in Coconut source)
    async def inner() -> T.Any:  #250 (line in Coconut source)
        r = await ask  #251 (line in Coconut source)
        r2 = await local((_coconut_complex_partial(_coconut.operator.add, {1: 100}, 2, ())), innermost())  #252 (line in Coconut source)
        r3 = await ask  #253 (line in Coconut source)
        return pure((r2, r3))  #254 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(inner, None, lambda: {"T": lambda: T})  #249 (line in Coconut source)


    @do  #256 (line in Coconut source)
    async def m() -> T.Any:  #257 (line in Coconut source)
        a, b = await local((_coconut_complex_partial(_coconut.operator.add, {1: 10}, 2, ())), inner())  #258 (line in Coconut source)
        c = await ask  #259 (line in Coconut source)
        return pure((a, b, c))  #260 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(m, None, lambda: {"T": lambda: T})  #256 (line in Coconut source)


    assert runState(runReaderT(m(), 1), 0) == ((111, 11, 1), 5)  #262 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_nested_local)  #242 (line in Coconut source)


def test_bracket() -> None:  #265 (line in Coconut source)
    log: T.List[T.Any] = []  #266 (line in Coconut source)
    say = lambda s: liftIO(IO(lambda: log.append(s)))  #267 (line in Coconut source)

    @do  #269 (line in Coconut source)
    async def acquire() -> T.Any:  #270 (line in Coconut source)
        await modify((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())))  #271 (line in Coconut source)
        await say("get")  #272 (line in Coconut source)
        return pure(1)  #273 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(acquire, None, lambda: {"T": lambda: T})  #269 (line in Coconut source)


    @do  #275 (line in Coconut source)
    async def m() -> T.Any:  #276 (line in Coconut source)
        await bracket(acquire(), lambda _: say("free"), lambda _: (_coconut_op_U2a_U3e)(modify((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ()))), say("use")))  #277 (line in Coconut source)
        return pure(log)  #278 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(m, None, lambda: {"T": lambda: T})  #275 (line in Coconut source)


    assert unIO(runStateT(m(), 0)) == (["get", "use", "free"], 2)  #280 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_bracket)  #265 (line in Coconut source)


def test_try() -> None:  #283 (line in Coconut source)
    @do  #284 (line in Coconut source)
    async def bad() -> T.Any:  #285 (line in Coconut source)
        await modify((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())))  #286 (line in Coconut source)
        await throwM(KeyError("k"))  #287 (line in Coconut source)
        return pure(1)  #288 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(bad, None, lambda: {"T": lambda: T})  #284 (line in Coconut source)


    @do  #290 (line in Coconut source)
    async def m() -> T.Any:  #291 (line in Coconut source)
        await get  #292 (line in Coconut source)
        r = await try_(bad())  #293 (line in Coconut source)
        return pure(Left(type(r.x).__name__))  #294 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(m, None, lambda: {"T": lambda: T})  #290 (line in Coconut source)


    assert unIO(runStateT(m(), 0)) == (Left("KeyError"), 0)  #296 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_try)  #283 (line in Coconut source)


def test_alt() -> None:  #299 (line in Coconut source)
    r = unIO(runStateT(runMaybeT((_coconut_op_U3c_U7c_U3e)(((bind)(gets((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ()))), (lambda x: (_coconut_op_U2a_U3e)(guard(x > 5), pure(x))))), gets((_coconut_complex_partial(_coconut.operator.add, {1: 2}, 2, ()))))), 0))  #300 (line in Coconut source)
    assert (r[0].x, r[1]) == (2, 0)  #301 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_alt)  #299 (line in Coconut source)


def test_many() -> None:  #304 (line in Coconut source)
    @do  #305 (line in Coconut source)
    async def char(c: T.Any) -> T.Any:  #306 (line in Coconut source)
        s = await get  #307 (line in Coconut source)
        await guard(s.startswith(c))  #308 (line in Coconut source)
        await put(s[1:])  #309 (line in Coconut source)
        return pure(c)  #310 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(char, None, lambda: {"T": lambda: T})  #305 (line in Coconut source)


    assert ((asTypeOf)(runStateT(many(char("a")), "aab"), nothing)).x == (["a", "a"], "b")  #312 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_many)  #304 (line in Coconut source)


def test_traverse_seqAr() -> None:  #315 (line in Coconut source)
    assert unIO(runStateT(traverse(lambda x: (_coconut_op_U2a_U3e)(modify((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ()))), liftIO(IO(lambda: None))), [1, 2]), 0)) == ([None, None], 2)  #316 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_traverse_seqAr)  #315 (line in Coconut source)


def test_foldM() -> None:  #319 (line in Coconut source)
    assert unIO(runStateT(foldM(lambda acc, x: (_coconut_op_U2a_U3e)(modify((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ()))), liftIO(IO(lambda: acc + x))), 0, [1, 2, 3]), 0)) == (6, 3)  #320 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_foldM)  #319 (line in Coconut source)


def test_filterM() -> None:  #323 (line in Coconut source)
    assert unIO(runStateT(filterM(lambda x: (_coconut_op_U2a_U3e)(modify((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ()))), liftIO(IO(lambda: x == 2))), [1, 2, 3]), 0)) == ([2,], 3)  #324 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_filterM)  #323 (line in Coconut source)


def test_mapM_() -> None:  #327 (line in Coconut source)
    assert runWriter(runStateT(mapM_(lambda x: (_coconut_op_U2a_U3e)(tell([x,]), modify((_coconut_complex_partial(_coconut.operator.add, {1: x}, 2, ())))), [1, 2]), 0)) == (((), 3), [1, 2])  #328 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_mapM_)  #327 (line in Coconut source)


def test_censor() -> None:  #331 (line in Coconut source)
    assert runWriter(runStateT(censor(lambda ws: [w.upper() for w in ws], (_coconut_op_U2a_U3e)(modify((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ()))), tell(["x",]))), 0)) == (  #332 (line in Coconut source)
        ((), 1), ["X",])  #333 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_censor)  #331 (line in Coconut source)


def test_forever() -> None:  #337 (line in Coconut source)
    @do  #338 (line in Coconut source)
    async def m() -> T.Any:  #339 (line in Coconut source)
        n = await get  #340 (line in Coconut source)
        await when(n == 5, throwError("done"))  #341 (line in Coconut source)
        await put(n + 1)  #342 (line in Coconut source)
        return pure(())  #343 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(m, None, lambda: {"T": lambda: T})  #338 (line in Coconut source)


    assert runState(runExceptT(forever(m())), 0) == (Left("done"), 5)  #345 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_forever)  #337 (line in Coconut source)


def test_deep_local() -> None:  #348 (line in Coconut source)
    @do  #349 (line in Coconut source)
    async def go(n: T.Any) -> T.Any:  #350 (line in Coconut source)
        r = await ask  #351 (line in Coconut source)
        return pure(r) if n == 0 else local((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())), go(n - 1))  #352 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(go, None, lambda: {"T": lambda: T})  #349 (line in Coconut source)


    assert runReader(go(100), 2900) == 3000  #354 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_deep_local)  #348 (line in Coconut source)


def test_wrong_monads() -> None:  #357 (line in Coconut source)
# what isn't in the stack is still an error
    assert (isinstance)(raised(lambda: runWriter((_coconut_op_U2a_U3e)(tell(["a",]), liftIO(IO(lambda: None))))), TypeError)  #359 (line in Coconut source)
    assert (isinstance)(raised(lambda: runState((_coconut_op_U2a_U3e)(modify((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ()))), tell(["a",])), 0)), TypeError)  #360 (line in Coconut source)
    assert (isinstance)(raised(lambda: runReader(local((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())), (bind)(ask, (lambda _: get))), 0)), TypeError)  #361 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_wrong_monads)  #357 (line in Coconut source)


def test_await_without_parentheses() -> None:  #364 (line in Coconut source)
# await m `catch` f is (await m) `catch` f, whose result would otherwise be silently dropped
    @do  #366 (line in Coconut source)
    async def forgot(then: T.Any) -> T.Any:  #367 (line in Coconut source)
        x: T.Any = await putStr("")  #368 (line in Coconut source)
        then(x)  #369 (line in Coconut source)
        return pure(1)  #370 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(forgot, None, lambda: {"T": lambda: T})  #366 (line in Coconut source)


    combinators: T.List[T.Any] = [  #372 (line in Coconut source)
        lambda x: (E.catch)(x, (lambda _: pure(None))),  #373 (line in Coconut source)
        lambda x: (E.finally_)(x, pure(None)),  #374 (line in Coconut source)
        lambda x: (E.onException)(x, pure(None)),  #375 (line in Coconut source)
        lambda x: (C.finally_)(x, pure(None)),  #376 (line in Coconut source)
        lambda x: (C.onException)(x, pure(None))]  #377 (line in Coconut source)
    errors = [raised(lambda: unIO(forgot(c))) for c in combinators]  #379 (line in Coconut source)
    assert [type(e) for e in errors] == [TypeError,] * len(combinators), errors  #380 (line in Coconut source)
    assert "await (m `catch` f)" in str(errors[0])  #381 (line in Coconut source)
    assert (isinstance)(raised(lambda: (_coconut_op_U3c_U24_U3e)((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())), T.cast(T.Any, None))), TypeError)  #382 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_await_without_parentheses)  #364 (line in Coconut source)
