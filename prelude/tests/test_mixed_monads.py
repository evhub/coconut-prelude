#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xc1d00d55

# Compiled with Coconut version 3.4.0-post_dev14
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
import os as _coconut_os
_coconut_header_info = ('3.4.0-post_dev14', '39', True)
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
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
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
from prelude import traverse  #9 (line in Coconut source)
from prelude import unIO  #9 (line in Coconut source)
from prelude import asTypeOf  #9 (line in Coconut source)
from prelude import do  #9 (line in Coconut source)
from prelude import _coconut_op_U3c_U7c_U3e  #9 (line in Coconut source)
from prelude import _coconut_op_U2a_U3e  #9 (line in Coconut source)
from prelude import _coconut_op_U3c_U24_U3e  #9 (line in Coconut source)
from prelude import _coconut_op_U3c_U2a_U3e  #9 (line in Coconut source)
from prelude.base.classes import liftIO  #27 (line in Coconut source)
from prelude.Control.Applicative import many  #28 (line in Coconut source)
from prelude.Control.Concurrent.STM.TVar import newTVarIO  #29 (line in Coconut source)
from prelude.Control.Concurrent.STM.TVar import readTVar  #29 (line in Coconut source)
from prelude.Control.Monad import filterM  #30 (line in Coconut source)
from prelude.Control.Monad import foldM  #30 (line in Coconut source)
from prelude.Control.Monad import forM_  #30 (line in Coconut source)
from prelude.Control.Monad import forever  #30 (line in Coconut source)
from prelude.Control.Monad import guard  #30 (line in Coconut source)
from prelude.Control.Monad import when  #30 (line in Coconut source)
from prelude.Control.Monad.Catch import bracket  #31 (line in Coconut source)
from prelude.Control.Monad.Catch import throwM  #31 (line in Coconut source)
from prelude.Control.Monad.Catch import try_  #31 (line in Coconut source)
from prelude.Control.Monad.Cont import callCC  #32 (line in Coconut source)
from prelude.Control.Monad.Cont import evalContT  #32 (line in Coconut source)
from prelude.Control.Monad.Except import catchError  #33 (line in Coconut source)
from prelude.Control.Monad.Except import runExceptT  #33 (line in Coconut source)
from prelude.Control.Monad.Except import throwError  #33 (line in Coconut source)
from prelude.Control.Monad.Logic import observeAllT  #34 (line in Coconut source)
from prelude.Control.Monad.RWS import runRWS  #35 (line in Coconut source)
from prelude.Control.Monad.Reader import ask  #36 (line in Coconut source)
from prelude.Control.Monad.Reader import asks  #36 (line in Coconut source)
from prelude.Control.Monad.Reader import local  #36 (line in Coconut source)
from prelude.Control.Monad.Reader import runReader  #36 (line in Coconut source)
from prelude.Control.Monad.Reader import runReaderT  #36 (line in Coconut source)
from prelude.Control.Monad.STM import atomically  #37 (line in Coconut source)
from prelude.Control.Monad.State import evalStateT  #38 (line in Coconut source)
from prelude.Control.Monad.State import execState  #38 (line in Coconut source)
from prelude.Control.Monad.State import get  #38 (line in Coconut source)
from prelude.Control.Monad.State import gets  #38 (line in Coconut source)
from prelude.Control.Monad.State import modify  #38 (line in Coconut source)
from prelude.Control.Monad.State import put  #38 (line in Coconut source)
from prelude.Control.Monad.State import runState  #38 (line in Coconut source)
from prelude.Control.Monad.State import runStateT  #38 (line in Coconut source)
from prelude.Control.Monad.Trans.Maybe import runMaybeT  #39 (line in Coconut source)
from prelude.Control.Monad.Writer import censor  #40 (line in Coconut source)
from prelude.Control.Monad.Writer import listen  #40 (line in Coconut source)
from prelude.Control.Monad.Writer import runWriter  #40 (line in Coconut source)
from prelude.Control.Monad.Writer import tell  #40 (line in Coconut source)
from prelude.Data.Foldable import asum  #41 (line in Coconut source)
from prelude.Pipes import each  #42 (line in Coconut source)
from prelude.Pipes import runEffect  #42 (line in Coconut source)
from prelude.Pipes import _coconut_op_U3e_U2d_U3e  #42 (line in Coconut source)
from prelude.tests.helpers import raised  #43 (line in Coconut source)
import prelude.Pipes.Prelude as PP  #44 (line in Coconut source)


def test_pure_first() -> None:  #47 (line in Coconut source)
    @do  #48 (line in Coconut source)
    async def m() -> T.Any:  #49 (line in Coconut source)
        x = await pure(5)  #50 (line in Coconut source)
        await modify((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())))  #51 (line in Coconut source)
        return pure(x)  #52 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(m, None, {"T": lambda: T})  #48 (line in Coconut source)


    assert unIO(runStateT(m(), 0)) == (5, 1)  #54 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_pure_first)  #47 (line in Coconut source)


def test_when() -> None:  #57 (line in Coconut source)
    @do  #58 (line in Coconut source)
    async def m(b: T.Any) -> T.Any:  #59 (line in Coconut source)
        await when(b, put(3))  #60 (line in Coconut source)
        await liftIO(IO(lambda: None))  #61 (line in Coconut source)
        return pure(())  #62 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(m, None, {"T": lambda: T})  #58 (line in Coconut source)


    assert unIO(runStateT(m(True), 0)) == ((), 3)  #64 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_when)  #57 (line in Coconut source)


def test_forM_() -> None:  #67 (line in Coconut source)
    out: T.List[T.Any] = []  #68 (line in Coconut source)

    @do  #70 (line in Coconut source)
    async def m() -> T.Any:  #71 (line in Coconut source)
        await forM_([1, 2, 3], lambda x: modify((_coconut_complex_partial(_coconut.operator.add, {1: x}, 2, ()))))  #72 (line in Coconut source)
        await forM_([1, 2, 3], lambda x: liftIO(IO(lambda: out.append(x))))  #73 (line in Coconut source)
        return pure(out)  #74 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(m, None, {"T": lambda: T})  #70 (line in Coconut source)


    assert unIO(runStateT(m(), 0)) == ([1, 2, 3], 6)  #76 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_forM_)  #67 (line in Coconut source)


def test_three_effects() -> None:  #79 (line in Coconut source)
    @do  #80 (line in Coconut source)
    async def m() -> T.Any:  #81 (line in Coconut source)
        r = await ask  #82 (line in Coconut source)
        s = await get  #83 (line in Coconut source)
        await when(s > 5, throwError("big"))  #84 (line in Coconut source)
        await put(s + 1)  #85 (line in Coconut source)
        return pure(r + s + 1)  #86 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(m, None, {"T": lambda: T})  #80 (line in Coconut source)


    assert unIO(runStateT(runExceptT(runReaderT(m(), 10)), 1)) == (Right(12), 2)  #88 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_three_effects)  #79 (line in Coconut source)


def test_writer_first() -> None:  #91 (line in Coconut source)
    @do  #92 (line in Coconut source)
    async def m() -> T.Any:  #93 (line in Coconut source)
        await tell(["a",])  #94 (line in Coconut source)
        s = await get  #95 (line in Coconut source)
        r = await ask  #96 (line in Coconut source)
        await put(s + r)  #97 (line in Coconut source)
        return pure(s)  #98 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(m, None, {"T": lambda: T})  #92 (line in Coconut source)


    assert runRWS(m(), 1, 3) == (3, 4, ["a",])  #100 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_writer_first)  #91 (line in Coconut source)


def test_guard() -> None:  #103 (line in Coconut source)
    @do  #104 (line in Coconut source)
    async def m() -> T.Any:  #105 (line in Coconut source)
        n = await get  #106 (line in Coconut source)
        await guard(n > 5)  #107 (line in Coconut source)
        return pure(n)  #108 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(m, None, {"T": lambda: T})  #104 (line in Coconut source)


    assert unIO(evalStateT(runMaybeT(m()), 1)) == nothing  #110 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_guard)  #103 (line in Coconut source)


def test_guard_alt() -> None:  #113 (line in Coconut source)
    @do  #114 (line in Coconut source)
    async def m() -> T.Any:  #115 (line in Coconut source)
        n = await get  #116 (line in Coconut source)
        await ((_coconut_op_U3c_U7c_U3e)(guard(n > 5), put(7)))  #117 (line in Coconut source)
        return get  #118 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(m, None, {"T": lambda: T})  #114 (line in Coconut source)


    assert unIO(evalStateT(runMaybeT(m()), 1)) == Just(7)  #120 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_guard_alt)  #113 (line in Coconut source)


def test_callCC() -> None:  #123 (line in Coconut source)
    @do  #124 (line in Coconut source)
    async def body(k: T.Any) -> T.Any:  #125 (line in Coconut source)
        await forM_(range(10), lambda i: (_coconut_op_U2a_U3e)(modify((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ()))), when(i == 3, k(i))))  #126 (line in Coconut source)
        return pure(-1)  #127 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(body, None, {"T": lambda: T})  #124 (line in Coconut source)


    assert unIO(evalContT(runStateT(callCC(body), 0))) == (3, 4)  #129 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_callCC)  #123 (line in Coconut source)


def test_logicT() -> None:  #132 (line in Coconut source)
    @do  #133 (line in Coconut source)
    async def m() -> T.Any:  #134 (line in Coconut source)
        x = await asum(map(pure, range(1, 4)))  #135 (line in Coconut source)
        y = await asum(map(pure, range(3, 6)))  #136 (line in Coconut source)
        await guard(x + y == 6)  #137 (line in Coconut source)
        await liftIO(IO(lambda: None))  #138 (line in Coconut source)
        return pure((x, y))  #139 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(m, None, {"T": lambda: T})  #133 (line in Coconut source)


    assert unIO(observeAllT(m())) == [(1, 5), (2, 4), (3, 3)]  #141 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_logicT)  #132 (line in Coconut source)


def test_stm() -> None:  #144 (line in Coconut source)
    v = unIO(newTVarIO(5))  #145 (line in Coconut source)

    @do  #147 (line in Coconut source)
    async def m() -> T.Any:  #148 (line in Coconut source)
        await modify((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())))  #149 (line in Coconut source)
        x = await liftIO(atomically(readTVar(v)))  #150 (line in Coconut source)
        return pure(x)  #151 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(m, None, {"T": lambda: T})  #147 (line in Coconut source)


    assert unIO(runStateT(m(), 0)) == (5, 1)  #153 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_stm)  #144 (line in Coconut source)


def test_listen() -> None:  #156 (line in Coconut source)
    @do  #157 (line in Coconut source)
    async def inner() -> T.Any:  #158 (line in Coconut source)
        r = await ask  #159 (line in Coconut source)
        await tell(["x",])  #160 (line in Coconut source)
        return pure(r)  #161 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(inner, None, {"T": lambda: T})  #157 (line in Coconut source)


    assert runWriter(runReaderT(listen(inner()), 3)) == ((3, ["x",]), ["x",])  #163 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_listen)  #156 (line in Coconut source)


def test_local_state() -> None:  #166 (line in Coconut source)
    @do  #167 (line in Coconut source)
    async def inner() -> T.Any:  #168 (line in Coconut source)
        s = await get  #169 (line in Coconut source)
        r = await ask  #170 (line in Coconut source)
        return pure((r, s))  #171 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(inner, None, {"T": lambda: T})  #167 (line in Coconut source)


    @do  #173 (line in Coconut source)
    async def m() -> T.Any:  #174 (line in Coconut source)
        a = await ask  #175 (line in Coconut source)
        b = await local((_coconut_complex_partial(_coconut.operator.add, {1: 10}, 2, ())), inner())  #176 (line in Coconut source)
        return pure(b)  #177 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(m, None, {"T": lambda: T})  #173 (line in Coconut source)


    assert runState(runReaderT(m(), 1), 1) == ((11, 1), 1)  #179 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_local_state)  #166 (line in Coconut source)


def test_catchError() -> None:  #182 (line in Coconut source)
    @do  #183 (line in Coconut source)
    async def bad() -> T.Any:  #184 (line in Coconut source)
        await modify((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())))  #185 (line in Coconut source)
        await throwError("no")  #186 (line in Coconut source)
        return pure("yes")  #187 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(bad, None, {"T": lambda: T})  #183 (line in Coconut source)


    assert runState(runExceptT(catchError(bad(), pure)), 0) == (Right("no"), 1)  #189 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_catchError)  #182 (line in Coconut source)


def test_catchError_after_get() -> None:  #192 (line in Coconut source)
    @do  #193 (line in Coconut source)
    async def bad() -> T.Any:  #194 (line in Coconut source)
        await modify((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())))  #195 (line in Coconut source)
        await throwError("no")  #196 (line in Coconut source)
        return pure("yes")  #197 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(bad, None, {"T": lambda: T})  #193 (line in Coconut source)


    @do  #199 (line in Coconut source)
    async def m() -> T.Any:  #200 (line in Coconut source)
        s = await get  #201 (line in Coconut source)
        r = await catchError(bad(), pure)  #202 (line in Coconut source)
        return pure(r)  #203 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(m, None, {"T": lambda: T})  #199 (line in Coconut source)


    assert runState(runExceptT(m()), 0) == (Right("no"), 1)  #205 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_catchError_after_get)  #192 (line in Coconut source)


def test_traverse() -> None:  #208 (line in Coconut source)
    @do  #209 (line in Coconut source)
    async def acc(x: T.Any) -> T.Any:  #210 (line in Coconut source)
        s = await get  #211 (line in Coconut source)
        await put(s + x)  #212 (line in Coconut source)
        await liftIO(IO(lambda: None))  #213 (line in Coconut source)
        return pure(s + x)  #214 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(acc, None, {"T": lambda: T})  #209 (line in Coconut source)


    assert unIO(runStateT(traverse(acc, [1, 2, 3]), 0)) == ([1, 3, 6], 6)  #216 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_traverse)  #208 (line in Coconut source)


def test_applicative() -> None:  #219 (line in Coconut source)
    f = (_coconut_op_U3c_U2a_U3e)((_coconut_op_U3c_U24_U3e)((lambda x: lambda y: x + y), gets((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())))), asks((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ()))))  #220 (line in Coconut source)
    assert runState(runReaderT(f, 0), 1) == (3, 1)  #221 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_applicative)  #219 (line in Coconut source)


def test_pipes() -> None:  #224 (line in Coconut source)
    assert execState(runEffect((_coconut_op_U3e_U2d_U3e)(each([1, 2, 3]), PP.mapM_(lambda x: modify((_coconut_complex_partial(_coconut.operator.add, {1: x}, 2, ())))))), 0) == 6  #225 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_pipes)  #224 (line in Coconut source)


def test_local_lift() -> None:  #228 (line in Coconut source)
    @do  #229 (line in Coconut source)
    async def inner() -> T.Any:  #230 (line in Coconut source)
        r = await ask  #231 (line in Coconut source)
        await liftIO(IO(lambda: None))  #232 (line in Coconut source)
        r2 = await ask  #233 (line in Coconut source)
        return pure((r, r2))  #234 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(inner, None, {"T": lambda: T})  #229 (line in Coconut source)


    assert unIO(runReaderT(local((_coconut_complex_partial(_coconut.operator.add, {1: 10}, 2, ())), inner()), 1)) == (11, 11)  #236 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_local_lift)  #228 (line in Coconut source)


def test_nested_local() -> None:  #239 (line in Coconut source)
    @do  #240 (line in Coconut source)
    async def innermost() -> T.Any:  #241 (line in Coconut source)
        r = await ask  #242 (line in Coconut source)
        await put(5)  #243 (line in Coconut source)
        return pure(r)  #244 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(innermost, None, {"T": lambda: T})  #240 (line in Coconut source)


    @do  #246 (line in Coconut source)
    async def inner() -> T.Any:  #247 (line in Coconut source)
        r = await ask  #248 (line in Coconut source)
        r2 = await local((_coconut_complex_partial(_coconut.operator.add, {1: 100}, 2, ())), innermost())  #249 (line in Coconut source)
        r3 = await ask  #250 (line in Coconut source)
        return pure((r2, r3))  #251 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(inner, None, {"T": lambda: T})  #246 (line in Coconut source)


    @do  #253 (line in Coconut source)
    async def m() -> T.Any:  #254 (line in Coconut source)
        a, b = await local((_coconut_complex_partial(_coconut.operator.add, {1: 10}, 2, ())), inner())  #255 (line in Coconut source)
        c = await ask  #256 (line in Coconut source)
        return pure((a, b, c))  #257 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(m, None, {"T": lambda: T})  #253 (line in Coconut source)


    assert runState(runReaderT(m(), 1), 0) == ((111, 11, 1), 5)  #259 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_nested_local)  #239 (line in Coconut source)


def test_bracket() -> None:  #262 (line in Coconut source)
    log: T.List[T.Any] = []  #263 (line in Coconut source)
    say = lambda s: liftIO(IO(lambda: log.append(s)))  #264 (line in Coconut source)

    @do  #266 (line in Coconut source)
    async def acquire() -> T.Any:  #267 (line in Coconut source)
        await modify((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())))  #268 (line in Coconut source)
        await say("get")  #269 (line in Coconut source)
        return pure(1)  #270 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(acquire, None, {"T": lambda: T})  #266 (line in Coconut source)


    @do  #272 (line in Coconut source)
    async def m() -> T.Any:  #273 (line in Coconut source)
        await bracket(acquire(), lambda _: say("free"), lambda _: (_coconut_op_U2a_U3e)(modify((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ()))), say("use")))  #274 (line in Coconut source)
        return pure(log)  #275 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(m, None, {"T": lambda: T})  #272 (line in Coconut source)


    assert unIO(runStateT(m(), 0)) == (["get", "use", "free"], 2)  #277 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_bracket)  #262 (line in Coconut source)


def test_try() -> None:  #280 (line in Coconut source)
    @do  #281 (line in Coconut source)
    async def bad() -> T.Any:  #282 (line in Coconut source)
        await modify((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())))  #283 (line in Coconut source)
        await throwM(KeyError("k"))  #284 (line in Coconut source)
        return pure(1)  #285 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(bad, None, {"T": lambda: T})  #281 (line in Coconut source)


    @do  #287 (line in Coconut source)
    async def m() -> T.Any:  #288 (line in Coconut source)
        await get  #289 (line in Coconut source)
        r = await try_(bad())  #290 (line in Coconut source)
        return pure(Left(type(r.x).__name__))  #291 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(m, None, {"T": lambda: T})  #287 (line in Coconut source)


    assert unIO(runStateT(m(), 0)) == (Left("KeyError"), 0)  #293 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_try)  #280 (line in Coconut source)


def test_alt() -> None:  #296 (line in Coconut source)
    r = unIO(runStateT(runMaybeT((_coconut_op_U3c_U7c_U3e)(((bind)(gets((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ()))), (lambda x: (_coconut_op_U2a_U3e)(guard(x > 5), pure(x))))), gets((_coconut_complex_partial(_coconut.operator.add, {1: 2}, 2, ()))))), 0))  #297 (line in Coconut source)
    assert (r[0].x, r[1]) == (2, 0)  #298 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_alt)  #296 (line in Coconut source)


def test_many() -> None:  #301 (line in Coconut source)
    @do  #302 (line in Coconut source)
    async def char(c: T.Any) -> T.Any:  #303 (line in Coconut source)
        s = await get  #304 (line in Coconut source)
        await guard(s.startswith(c))  #305 (line in Coconut source)
        await put(s[1:])  #306 (line in Coconut source)
        return pure(c)  #307 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(char, None, {"T": lambda: T})  #302 (line in Coconut source)


    assert ((asTypeOf)(runStateT(many(char("a")), "aab"), nothing)).x == (["a", "a"], "b")  #309 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_many)  #301 (line in Coconut source)


def test_traverse_seqAr() -> None:  #312 (line in Coconut source)
    assert unIO(runStateT(traverse(lambda x: (_coconut_op_U2a_U3e)(modify((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ()))), liftIO(IO(lambda: None))), [1, 2]), 0)) == ([None, None], 2)  #313 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_traverse_seqAr)  #312 (line in Coconut source)


def test_foldM() -> None:  #316 (line in Coconut source)
    assert unIO(runStateT(foldM(lambda acc, x: (_coconut_op_U2a_U3e)(modify((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ()))), liftIO(IO(lambda: acc + x))), 0, [1, 2, 3]), 0)) == (6, 3)  #317 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_foldM)  #316 (line in Coconut source)


def test_filterM() -> None:  #320 (line in Coconut source)
    assert unIO(runStateT(filterM(lambda x: (_coconut_op_U2a_U3e)(modify((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ()))), liftIO(IO(lambda: x == 2))), [1, 2, 3]), 0)) == ([2,], 3)  #321 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_filterM)  #320 (line in Coconut source)


def test_mapM_() -> None:  #324 (line in Coconut source)
    assert runWriter(runStateT(mapM_(lambda x: (_coconut_op_U2a_U3e)(tell([x,]), modify((_coconut_complex_partial(_coconut.operator.add, {1: x}, 2, ())))), [1, 2]), 0)) == (((), 3), [1, 2])  #325 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_mapM_)  #324 (line in Coconut source)


def test_censor() -> None:  #328 (line in Coconut source)
    assert runWriter(runStateT(censor(lambda ws: [w.upper() for w in ws], (_coconut_op_U2a_U3e)(modify((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ()))), tell(["x",]))), 0)) == (((), 1), ["X",])  #329 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_censor)  #328 (line in Coconut source)


def test_forever() -> None:  #334 (line in Coconut source)
    @do  #335 (line in Coconut source)
    async def m() -> T.Any:  #336 (line in Coconut source)
        n = await get  #337 (line in Coconut source)
        await when(n == 5, throwError("done"))  #338 (line in Coconut source)
        await put(n + 1)  #339 (line in Coconut source)
        return pure(())  #340 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(m, None, {"T": lambda: T})  #335 (line in Coconut source)


    assert runState(runExceptT(forever(m())), 0) == (Left("done"), 5)  #342 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_forever)  #334 (line in Coconut source)


def test_deep_local() -> None:  #345 (line in Coconut source)
    @do  #346 (line in Coconut source)
    async def go(n: T.Any) -> T.Any:  #347 (line in Coconut source)
        r = await ask  #348 (line in Coconut source)
        return pure(r) if n == 0 else local((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())), go(n - 1))  #349 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(go, None, {"T": lambda: T})  #346 (line in Coconut source)


    assert runReader(go(100), 2900) == 3000  #351 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_deep_local)  #345 (line in Coconut source)


def test_wrong_monads() -> None:  #354 (line in Coconut source)
# what isn't in the stack is still an error
    assert (isinstance)(raised(lambda: runWriter((_coconut_op_U2a_U3e)(tell(["a",]), liftIO(IO(lambda: None))))), TypeError)  #356 (line in Coconut source)
    assert (isinstance)(raised(lambda: runState((_coconut_op_U2a_U3e)(modify((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ()))), tell(["a",])), 0)), TypeError)  #357 (line in Coconut source)
    assert (isinstance)(raised(lambda: runReader(local((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())), (bind)(ask, (lambda _: get))), 0)), TypeError)  #358 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_wrong_monads)  #354 (line in Coconut source)
