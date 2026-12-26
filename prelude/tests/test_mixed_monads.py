#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xa15f0ce3

# Compiled with Coconut version 3.4.0-post_dev75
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



if TYPE_CHECKING:  #7 (line in Coconut source)
    import typing as T  #7 (line in Coconut source)
else:  #7 (line in Coconut source)
    try:  #7 (line in Coconut source)
        T = _coconut.typing  #7 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #7 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #7 (line in Coconut source)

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
from prelude.Control.Monad.Trans.Maybe import runMaybeT  #49 (line in Coconut source)
from prelude.Control.Monad.Writer import censor  #50 (line in Coconut source)
from prelude.Control.Monad.Writer import listen  #50 (line in Coconut source)
from prelude.Control.Monad.Writer import runWriter  #50 (line in Coconut source)
from prelude.Control.Monad.Writer import tell  #50 (line in Coconut source)
from prelude.Data.Foldable import asum  #51 (line in Coconut source)
from prelude.Pipes import each  #52 (line in Coconut source)
from prelude.Pipes import runEffect  #52 (line in Coconut source)
from prelude.Pipes import _coconut_op_U3e_U2d_U3e  #52 (line in Coconut source)
from prelude.tests.helpers import raised  #53 (line in Coconut source)
import prelude.Control.Exception as E  #54 (line in Coconut source)
import prelude.Control.Monad.Catch as C  #55 (line in Coconut source)
import prelude.Pipes.Prelude as PP  #56 (line in Coconut source)


def test_pure_first() -> None:  #59 (line in Coconut source)
    @do  #60 (line in Coconut source)
    async def m() -> T.Any:  #61 (line in Coconut source)
        x = await pure(5)  #62 (line in Coconut source)
        await modify((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())))  #63 (line in Coconut source)
        return pure(x)  #64 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(m, None, lambda: {"T": lambda: T})  #60 (line in Coconut source)


    assert unIO(runStateT(m(), 0)) == (5, 1)  #66 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_pure_first)  #59 (line in Coconut source)


def test_when() -> None:  #69 (line in Coconut source)
    @do  #70 (line in Coconut source)
    async def m(b: T.Any) -> T.Any:  #71 (line in Coconut source)
        await when(b, put(3))  #72 (line in Coconut source)
        await liftIO(IO(lambda: None))  #73 (line in Coconut source)
        return pure(())  #74 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(m, None, lambda: {"T": lambda: T})  #70 (line in Coconut source)


    assert unIO(runStateT(m(True), 0)) == ((), 3)  #76 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_when)  #69 (line in Coconut source)


def test_forM_() -> None:  #79 (line in Coconut source)
    out: T.List[T.Any] = []  #80 (line in Coconut source)

    @do  #82 (line in Coconut source)
    async def m() -> T.Any:  #83 (line in Coconut source)
        await forM_([1, 2, 3], lambda x: modify((_coconut_complex_partial(_coconut.operator.add, {1: x}, 2, ()))))  #84 (line in Coconut source)
        await forM_([1, 2, 3], lambda x: liftIO(IO(lambda: out.append(x))))  #85 (line in Coconut source)
        return pure(out)  #86 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(m, None, lambda: {"T": lambda: T})  #82 (line in Coconut source)


    assert unIO(runStateT(m(), 0)) == ([1, 2, 3], 6)  #88 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_forM_)  #79 (line in Coconut source)


def test_three_effects() -> None:  #91 (line in Coconut source)
    @do  #92 (line in Coconut source)
    async def m() -> T.Any:  #93 (line in Coconut source)
        r = await ask  #94 (line in Coconut source)
        s = await get  #95 (line in Coconut source)
        await when(s > 5, throwError("big"))  #96 (line in Coconut source)
        await put(s + 1)  #97 (line in Coconut source)
        return pure(r + s + 1)  #98 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(m, None, lambda: {"T": lambda: T})  #92 (line in Coconut source)


    assert unIO(runStateT(runExceptT(runReaderT(m(), 10)), 1)) == (Right(12), 2)  #100 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_three_effects)  #91 (line in Coconut source)


def test_writer_first() -> None:  #103 (line in Coconut source)
    @do  #104 (line in Coconut source)
    async def m() -> T.Any:  #105 (line in Coconut source)
        await tell(["a",])  #106 (line in Coconut source)
        s = await get  #107 (line in Coconut source)
        r = await ask  #108 (line in Coconut source)
        await put(s + r)  #109 (line in Coconut source)
        return pure(s)  #110 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(m, None, lambda: {"T": lambda: T})  #104 (line in Coconut source)


    assert runRWS(m(), 1, 3) == (3, 4, ["a",])  #112 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_writer_first)  #103 (line in Coconut source)


def test_guard() -> None:  #115 (line in Coconut source)
    @do  #116 (line in Coconut source)
    async def m() -> T.Any:  #117 (line in Coconut source)
        n = await get  #118 (line in Coconut source)
        await guard(n > 5)  #119 (line in Coconut source)
        return pure(n)  #120 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(m, None, lambda: {"T": lambda: T})  #116 (line in Coconut source)


    assert unIO(evalStateT(runMaybeT(m()), 1)) == nothing  #122 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_guard)  #115 (line in Coconut source)


def test_guard_alt() -> None:  #125 (line in Coconut source)
    @do  #126 (line in Coconut source)
    async def m() -> T.Any:  #127 (line in Coconut source)
        n = await get  #128 (line in Coconut source)
        await ((_coconut_op_U3c_U7c_U3e)(guard(n > 5), put(7)))  #129 (line in Coconut source)
        return get  #130 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(m, None, lambda: {"T": lambda: T})  #126 (line in Coconut source)


    assert unIO(evalStateT(runMaybeT(m()), 1)) == Just(7)  #132 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_guard_alt)  #125 (line in Coconut source)


def test_callCC() -> None:  #135 (line in Coconut source)
    @do  #136 (line in Coconut source)
    async def body(k: T.Any) -> T.Any:  #137 (line in Coconut source)
        await forM_(range(10), lambda i: (_coconut_op_U2a_U3e)(modify((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ()))), when(i == 3, k(i))))  #138 (line in Coconut source)
        return pure(-1)  #139 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(body, None, lambda: {"T": lambda: T})  #136 (line in Coconut source)


    assert unIO(evalContT(runStateT(callCC(body), 0))) == (3, 4)  #141 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_callCC)  #135 (line in Coconut source)


def test_logicT() -> None:  #144 (line in Coconut source)
    @do  #145 (line in Coconut source)
    async def m() -> T.Any:  #146 (line in Coconut source)
        x = await asum(map(pure, range(1, 4)))  #147 (line in Coconut source)
        y = await asum(map(pure, range(3, 6)))  #148 (line in Coconut source)
        await guard(x + y == 6)  #149 (line in Coconut source)
        await liftIO(IO(lambda: None))  #150 (line in Coconut source)
        return pure((x, y))  #151 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(m, None, lambda: {"T": lambda: T})  #145 (line in Coconut source)


    assert unIO(observeAllT(m())) == [(1, 5), (2, 4), (3, 3)]  #153 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_logicT)  #144 (line in Coconut source)


def test_stm() -> None:  #156 (line in Coconut source)
    v = unIO(newTVarIO(5))  #157 (line in Coconut source)

    @do  #159 (line in Coconut source)
    async def m() -> T.Any:  #160 (line in Coconut source)
        await modify((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())))  #161 (line in Coconut source)
        x = await liftIO(atomically(readTVar(v)))  #162 (line in Coconut source)
        return pure(x)  #163 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(m, None, lambda: {"T": lambda: T})  #159 (line in Coconut source)


    assert unIO(runStateT(m(), 0)) == (5, 1)  #165 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_stm)  #156 (line in Coconut source)


def test_listen() -> None:  #168 (line in Coconut source)
    @do  #169 (line in Coconut source)
    async def inner() -> T.Any:  #170 (line in Coconut source)
        r = await ask  #171 (line in Coconut source)
        await tell(["x",])  #172 (line in Coconut source)
        return pure(r)  #173 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(inner, None, lambda: {"T": lambda: T})  #169 (line in Coconut source)


    assert runWriter(runReaderT(listen(inner()), 3)) == ((3, ["x",]), ["x",])  #175 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_listen)  #168 (line in Coconut source)


def test_local_state() -> None:  #178 (line in Coconut source)
    @do  #179 (line in Coconut source)
    async def inner() -> T.Any:  #180 (line in Coconut source)
        s = await get  #181 (line in Coconut source)
        r = await ask  #182 (line in Coconut source)
        return pure((r, s))  #183 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(inner, None, lambda: {"T": lambda: T})  #179 (line in Coconut source)


    @do  #185 (line in Coconut source)
    async def m() -> T.Any:  #186 (line in Coconut source)
        a = await ask  #187 (line in Coconut source)
        b = await local((_coconut_complex_partial(_coconut.operator.add, {1: 10}, 2, ())), inner())  #188 (line in Coconut source)
        return pure(b)  #189 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(m, None, lambda: {"T": lambda: T})  #185 (line in Coconut source)


    assert runState(runReaderT(m(), 1), 1) == ((11, 1), 1)  #191 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_local_state)  #178 (line in Coconut source)


def test_catchError() -> None:  #194 (line in Coconut source)
    @do  #195 (line in Coconut source)
    async def bad() -> T.Any:  #196 (line in Coconut source)
        await modify((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())))  #197 (line in Coconut source)
        await throwError("no")  #198 (line in Coconut source)
        return pure("yes")  #199 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(bad, None, lambda: {"T": lambda: T})  #195 (line in Coconut source)


    assert runState(runExceptT(catchError(bad(), pure)), 0) == (Right("no"), 1)  #201 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_catchError)  #194 (line in Coconut source)


def test_catchError_after_get() -> None:  #204 (line in Coconut source)
    @do  #205 (line in Coconut source)
    async def bad() -> T.Any:  #206 (line in Coconut source)
        await modify((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())))  #207 (line in Coconut source)
        await throwError("no")  #208 (line in Coconut source)
        return pure("yes")  #209 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(bad, None, lambda: {"T": lambda: T})  #205 (line in Coconut source)


    @do  #211 (line in Coconut source)
    async def m() -> T.Any:  #212 (line in Coconut source)
        s = await get  #213 (line in Coconut source)
        r = await catchError(bad(), pure)  #214 (line in Coconut source)
        return pure(r)  #215 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(m, None, lambda: {"T": lambda: T})  #211 (line in Coconut source)


    assert runState(runExceptT(m()), 0) == (Right("no"), 1)  #217 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_catchError_after_get)  #204 (line in Coconut source)


def test_traverse() -> None:  #220 (line in Coconut source)
    @do  #221 (line in Coconut source)
    async def acc(x: T.Any) -> T.Any:  #222 (line in Coconut source)
        s = await get  #223 (line in Coconut source)
        await put(s + x)  #224 (line in Coconut source)
        await liftIO(IO(lambda: None))  #225 (line in Coconut source)
        return pure(s + x)  #226 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(acc, None, lambda: {"T": lambda: T})  #221 (line in Coconut source)


    assert unIO(runStateT(traverse(acc, [1, 2, 3]), 0)) == ([1, 3, 6], 6)  #228 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_traverse)  #220 (line in Coconut source)


def test_applicative() -> None:  #231 (line in Coconut source)
    f = (_coconut_op_U3c_U2a_U3e)((_coconut_op_U3c_U24_U3e)((lambda x: lambda y: x + y), gets((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())))), asks((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ()))))  #232 (line in Coconut source)
    assert runState(runReaderT(f, 0), 1) == (3, 1)  #233 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_applicative)  #231 (line in Coconut source)


def test_pipes() -> None:  #236 (line in Coconut source)
    assert execState(runEffect((_coconut_op_U3e_U2d_U3e)(each([1, 2, 3]), PP.mapM_(lambda x: modify((_coconut_complex_partial(_coconut.operator.add, {1: x}, 2, ())))))), 0) == 6  #237 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_pipes)  #236 (line in Coconut source)


def test_local_lift() -> None:  #240 (line in Coconut source)
    @do  #241 (line in Coconut source)
    async def inner() -> T.Any:  #242 (line in Coconut source)
        r = await ask  #243 (line in Coconut source)
        await liftIO(IO(lambda: None))  #244 (line in Coconut source)
        r2 = await ask  #245 (line in Coconut source)
        return pure((r, r2))  #246 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(inner, None, lambda: {"T": lambda: T})  #241 (line in Coconut source)


    assert unIO(runReaderT(local((_coconut_complex_partial(_coconut.operator.add, {1: 10}, 2, ())), inner()), 1)) == (11, 11)  #248 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_local_lift)  #240 (line in Coconut source)


def test_nested_local() -> None:  #251 (line in Coconut source)
    @do  #252 (line in Coconut source)
    async def innermost() -> T.Any:  #253 (line in Coconut source)
        r = await ask  #254 (line in Coconut source)
        await put(5)  #255 (line in Coconut source)
        return pure(r)  #256 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(innermost, None, lambda: {"T": lambda: T})  #252 (line in Coconut source)


    @do  #258 (line in Coconut source)
    async def inner() -> T.Any:  #259 (line in Coconut source)
        r = await ask  #260 (line in Coconut source)
        r2 = await local((_coconut_complex_partial(_coconut.operator.add, {1: 100}, 2, ())), innermost())  #261 (line in Coconut source)
        r3 = await ask  #262 (line in Coconut source)
        return pure((r2, r3))  #263 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(inner, None, lambda: {"T": lambda: T})  #258 (line in Coconut source)


    @do  #265 (line in Coconut source)
    async def m() -> T.Any:  #266 (line in Coconut source)
        a, b = await local((_coconut_complex_partial(_coconut.operator.add, {1: 10}, 2, ())), inner())  #267 (line in Coconut source)
        c = await ask  #268 (line in Coconut source)
        return pure((a, b, c))  #269 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(m, None, lambda: {"T": lambda: T})  #265 (line in Coconut source)


    assert runState(runReaderT(m(), 1), 0) == ((111, 11, 1), 5)  #271 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_nested_local)  #251 (line in Coconut source)


def test_bracket() -> None:  #274 (line in Coconut source)
    log: T.List[T.Any] = []  #275 (line in Coconut source)
    say = lambda s: liftIO(IO(lambda: log.append(s)))  #276 (line in Coconut source)

    @do  #278 (line in Coconut source)
    async def acquire() -> T.Any:  #279 (line in Coconut source)
        await modify((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())))  #280 (line in Coconut source)
        await say("get")  #281 (line in Coconut source)
        return pure(1)  #282 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(acquire, None, lambda: {"T": lambda: T})  #278 (line in Coconut source)


    @do  #284 (line in Coconut source)
    async def m() -> T.Any:  #285 (line in Coconut source)
        await bracket(acquire(), lambda _: say("free"), lambda _: (_coconut_op_U2a_U3e)(modify((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ()))), say("use")))  #286 (line in Coconut source)
        return pure(log)  #287 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(m, None, lambda: {"T": lambda: T})  #284 (line in Coconut source)


    assert unIO(runStateT(m(), 0)) == (["get", "use", "free"], 2)  #289 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_bracket)  #274 (line in Coconut source)


def test_try() -> None:  #292 (line in Coconut source)
    @do  #293 (line in Coconut source)
    async def bad() -> T.Any:  #294 (line in Coconut source)
        await modify((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())))  #295 (line in Coconut source)
        await throwM(KeyError("k"))  #296 (line in Coconut source)
        return pure(1)  #297 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(bad, None, lambda: {"T": lambda: T})  #293 (line in Coconut source)


    @do  #299 (line in Coconut source)
    async def m() -> T.Any:  #300 (line in Coconut source)
        await get  #301 (line in Coconut source)
        r = await try_(bad())  #302 (line in Coconut source)
        return pure(Left(type(r.x).__name__))  #303 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(m, None, lambda: {"T": lambda: T})  #299 (line in Coconut source)


    assert unIO(runStateT(m(), 0)) == (Left("KeyError"), 0)  #305 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_try)  #292 (line in Coconut source)


def test_alt() -> None:  #308 (line in Coconut source)
    r = unIO(  #309 (line in Coconut source)
        runStateT(  #310 (line in Coconut source)
            runMaybeT(  #311 (line in Coconut source)
                (_coconut_op_U3c_U7c_U3e)(((bind)(gets((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ()))), (lambda x: (_coconut_op_U2a_U3e)(guard(x > 5), pure(x))))), gets((_coconut_complex_partial(_coconut.operator.add, {1: 2}, 2, ()))))), 0))  #312 (line in Coconut source)
    assert (r[0].x, r[1]) == (2, 0)  #317 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_alt)  #308 (line in Coconut source)


def test_many() -> None:  #320 (line in Coconut source)
    @do  #321 (line in Coconut source)
    async def char(c: T.Any) -> T.Any:  #322 (line in Coconut source)
        s = await get  #323 (line in Coconut source)
        await guard(s.startswith(c))  #324 (line in Coconut source)
        await put(s[1:])  #325 (line in Coconut source)
        return pure(c)  #326 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(char, None, lambda: {"T": lambda: T})  #321 (line in Coconut source)


    assert ((asTypeOf)(runStateT(many(char("a")), "aab"), nothing)).x == (["a", "a"], "b")  #328 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_many)  #320 (line in Coconut source)


def test_traverse_seqAr() -> None:  #331 (line in Coconut source)
    assert (  #332 (line in Coconut source)
        unIO(  #333 (line in Coconut source)
            runStateT(traverse(lambda x: (_coconut_op_U2a_U3e)(modify((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ()))), liftIO(IO(lambda: None))), [1, 2]), 0))  #334 (line in Coconut source)
        == ([None, None], 2))  #336 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_traverse_seqAr)  #331 (line in Coconut source)


def test_foldM() -> None:  #340 (line in Coconut source)
    assert (  #341 (line in Coconut source)
        unIO(  #342 (line in Coconut source)
            runStateT(  #343 (line in Coconut source)
                foldM(  #344 (line in Coconut source)
                    lambda acc, x: (_coconut_op_U2a_U3e)(modify((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ()))), liftIO(IO(lambda: acc + x))), 0, [1, 2, 3]),  #345 (line in Coconut source)
                0))  #347 (line in Coconut source)
        == (6, 3))  #350 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_foldM)  #340 (line in Coconut source)


def test_filterM() -> None:  #354 (line in Coconut source)
    assert (  #355 (line in Coconut source)
        unIO(  #356 (line in Coconut source)
            runStateT(  #357 (line in Coconut source)
                filterM(lambda x: (_coconut_op_U2a_U3e)(modify((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ()))), liftIO(IO(lambda: x == 2))), [1, 2, 3]), 0))  #358 (line in Coconut source)
        == ([2,], 3))  #361 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_filterM)  #354 (line in Coconut source)


def test_mapM_() -> None:  #365 (line in Coconut source)
    assert runWriter(runStateT(mapM_(lambda x: (_coconut_op_U2a_U3e)(tell([x,]), modify((_coconut_complex_partial(_coconut.operator.add, {1: x}, 2, ())))), [1, 2]), 0)) == (  #366 (line in Coconut source)
        ((), 3), [1, 2])  #367 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_mapM_)  #365 (line in Coconut source)


def test_censor() -> None:  #371 (line in Coconut source)
    assert runWriter(runStateT(censor(lambda ws: [w.upper() for w in ws], (_coconut_op_U2a_U3e)(modify((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ()))), tell(["x",]))), 0)) == (  #372 (line in Coconut source)
        ((), 1), ["X",])  #373 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_censor)  #371 (line in Coconut source)


def test_forever() -> None:  #377 (line in Coconut source)
    @do  #378 (line in Coconut source)
    async def m() -> T.Any:  #379 (line in Coconut source)
        n = await get  #380 (line in Coconut source)
        await when(n == 5, throwError("done"))  #381 (line in Coconut source)
        await put(n + 1)  #382 (line in Coconut source)
        return pure(())  #383 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(m, None, lambda: {"T": lambda: T})  #378 (line in Coconut source)


    assert runState(runExceptT(forever(m())), 0) == (Left("done"), 5)  #385 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_forever)  #377 (line in Coconut source)


def test_deep_local() -> None:  #388 (line in Coconut source)
    @do  #389 (line in Coconut source)
    async def go(n: T.Any) -> T.Any:  #390 (line in Coconut source)
        r = await ask  #391 (line in Coconut source)
        return pure(r) if n == 0 else local((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())), go(n - 1))  #392 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(go, None, lambda: {"T": lambda: T})  #389 (line in Coconut source)


    assert runReader(go(100), 2900) == 3000  #394 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_deep_local)  #388 (line in Coconut source)


def test_wrong_monads() -> None:  #397 (line in Coconut source)
    # what isn't in the stack is still an error
    assert (  #399 (line in Coconut source)
        (isinstance)(  #401 (line in Coconut source)
        raised(lambda: runWriter((_coconut_op_U2a_U3e)(tell(["a",]), liftIO(IO(lambda: None))))),  #400 (line in Coconut source)
        TypeError))  #401 (line in Coconut source)
    assert (isinstance)(raised(lambda: runState((_coconut_op_U2a_U3e)(modify((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ()))), tell(["a",])), 0)), TypeError)  #403 (line in Coconut source)
    assert (  #404 (line in Coconut source)
        (isinstance)(  #406 (line in Coconut source)
        raised(lambda: runReader(local((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())), (bind)(ask, (lambda _: get))), 0)),  #405 (line in Coconut source)
        TypeError))  #406 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_wrong_monads)  #397 (line in Coconut source)


def test_await_without_parentheses() -> None:  #410 (line in Coconut source)
    # await m `catch` f is (await m) `catch` f, whose result would otherwise be silently dropped
    @do  #412 (line in Coconut source)
    async def forgot(then: T.Any) -> T.Any:  #413 (line in Coconut source)
        x: T.Any = await putStr("")  #414 (line in Coconut source)
        then(x)  #415 (line in Coconut source)
        return pure(1)  #416 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(forgot, None, lambda: {"T": lambda: T})  #412 (line in Coconut source)


    combinators: T.List[T.Any] = [  #418 (line in Coconut source)
        lambda x: (E.catch)(x, (lambda _: pure(None))),  #419 (line in Coconut source)
        lambda x: (E.finally_)(x, pure(None)),  #420 (line in Coconut source)
        lambda x: (E.onException)(x, pure(None)),  #421 (line in Coconut source)
        lambda x: (C.finally_)(x, pure(None)),  #422 (line in Coconut source)
        lambda x: (C.onException)(x, pure(None))]  #423 (line in Coconut source)
    errors = [raised(lambda: unIO(forgot(c))) for c in combinators]  #425 (line in Coconut source)
    assert [type(e) for e in errors] == [TypeError,] * len(combinators), errors  #426 (line in Coconut source)
    assert "await (m `catch` f)" in str(errors[0])  #427 (line in Coconut source)
    assert (isinstance)(raised(lambda: (_coconut_op_U3c_U24_U3e)((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())), T.cast(T.Any, None))), TypeError)  #428 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_await_without_parentheses)  #410 (line in Coconut source)
