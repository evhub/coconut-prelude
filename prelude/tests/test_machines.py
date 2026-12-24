#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x3bc6f167

# Compiled with Coconut version 3.4.0-post_dev37
# This file was compiled from ../../prelude-source/tests/test_machines.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Data.Machine."""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev37', '39', True)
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

from prelude.Data.Machine.Group import General  #5 (line in Coconut source)
from prelude.Data.Machine import MooreT  #6 (line in Coconut source)
from prelude.Data.Machine import Pipe  #7 (line in Coconut source)
from prelude import IO  #8 (line in Coconut source)
from prelude import Just  #8 (line in Coconut source)
from prelude import Left  #8 (line in Coconut source)
from prelude import Right  #8 (line in Coconut source)
from prelude import fmap  #8 (line in Coconut source)
from prelude import alt  #8 (line in Coconut source)
from prelude import ap  #8 (line in Coconut source)
from prelude import bind  #8 (line in Coconut source)
from prelude import even  #8 (line in Coconut source)
from prelude import mappend  #8 (line in Coconut source)
from prelude import nothing  #8 (line in Coconut source)
from prelude import pure  #8 (line in Coconut source)
from prelude import unIO  #8 (line in Coconut source)
from prelude.base.do_notation import do  #9 (line in Coconut source)
from prelude.base.types import Unit  #10 (line in Coconut source)
from prelude.Control.Arrow import Kleisli  #11 (line in Coconut source)
from prelude.Control.Arrow import first  #11 (line in Coconut source)
from prelude.Control.Arrow import left  #11 (line in Coconut source)
from prelude.Control.Category import andThen  #12 (line in Coconut source)
from prelude.Control.Comonad import extend  #13 (line in Coconut source)
from prelude.Control.Comonad import extract  #13 (line in Coconut source)
from prelude.Control.Monad.Except import throwError  #14 (line in Coconut source)
from prelude.Control.Monad.IO.Class import liftIO  #15 (line in Coconut source)
from prelude.Control.Monad.Reader import asks  #16 (line in Coconut source)
from prelude.Control.Monad.State import get  #17 (line in Coconut source)
from prelude.Control.Monad.State import modify  #17 (line in Coconut source)
from prelude.Control.Monad.State import put  #17 (line in Coconut source)
from prelude.Control.Monad.State import runState  #17 (line in Coconut source)
from prelude.Control.Monad.Trans.Class import lift  #18 (line in Coconut source)
from prelude.Control.Monad.Trans.Except import runExceptT  #19 (line in Coconut source)
from prelude.Control.Monad.Trans.Reader import runReaderT  #20 (line in Coconut source)
from prelude.Control.Monad.Trans.State import runStateT  #21 (line in Coconut source)
from prelude.Data.IORef import modifyIORef  #22 (line in Coconut source)
from prelude.Data.IORef import newIORef  #22 (line in Coconut source)
from prelude.Data.IORef import readIORef  #22 (line in Coconut source)
from prelude.Data.Machine import PlanT  #23 (line in Coconut source)
from prelude.Data.Machine import Await  #23 (line in Coconut source)
from prelude.Data.Machine import X  #23 (line in Coconut source)
from prelude.Data.Machine import Y  #23 (line in Coconut source)
from prelude.Data.Machine import Yield  #23 (line in Coconut source)
from prelude.Data.Machine import Z  #23 (line in Coconut source)
from prelude.Data.Machine import scan  #23 (line in Coconut source)
from prelude.Data.Machine import tee  #23 (line in Coconut source)
from prelude.Data.Machine import unfold  #23 (line in Coconut source)
from prelude.Data.Machine import addL  #23 (line in Coconut source)
from prelude.Data.Machine import addR  #23 (line in Coconut source)
from prelude.Data.Machine import addX  #23 (line in Coconut source)
from prelude.Data.Machine import addY  #23 (line in Coconut source)
from prelude.Data.Machine import asParts  #23 (line in Coconut source)
from prelude.Data.Machine import auto  #23 (line in Coconut source)
from prelude.Data.Machine import autoM  #23 (line in Coconut source)
from prelude.Data.Machine import autoT  #23 (line in Coconut source)
from prelude.Data.Machine import await_  #23 (line in Coconut source)
from prelude.Data.Machine import awaits  #23 (line in Coconut source)
from prelude.Data.Machine import before  #23 (line in Coconut source)
from prelude.Data.Machine import buffered  #23 (line in Coconut source)
from prelude.Data.Machine import cap  #23 (line in Coconut source)
from prelude.Data.Machine import capL  #23 (line in Coconut source)
from prelude.Data.Machine import capR  #23 (line in Coconut source)
from prelude.Data.Machine import capT  #23 (line in Coconut source)
from prelude.Data.Machine import capWye  #23 (line in Coconut source)
from prelude.Data.Machine import capX  #23 (line in Coconut source)
from prelude.Data.Machine import capY  #23 (line in Coconut source)
from prelude.Data.Machine import construct  #23 (line in Coconut source)
from prelude.Data.Machine import cycled  #23 (line in Coconut source)
from prelude.Data.Machine import deconstruct  #23 (line in Coconut source)
from prelude.Data.Machine import driveMealy  #23 (line in Coconut source)
from prelude.Data.Machine import dropping  #23 (line in Coconut source)
from prelude.Data.Machine import droppingWhile  #23 (line in Coconut source)
from prelude.Data.Machine import echo  #23 (line in Coconut source)
from prelude.Data.Machine import encased  #23 (line in Coconut source)
from prelude.Data.Machine import enumerateFromTo  #23 (line in Coconut source)
from prelude.Data.Machine import exhaust  #23 (line in Coconut source)
from prelude.Data.Machine import filtered  #23 (line in Coconut source)
from prelude.Data.Machine import final  #23 (line in Coconut source)
from prelude.Data.Machine import finalOr  #23 (line in Coconut source)
from prelude.Data.Machine import finishWith  #23 (line in Coconut source)
from prelude.Data.Machine import fit  #23 (line in Coconut source)
from prelude.Data.Machine import fold  #23 (line in Coconut source)
from prelude.Data.Machine import fold1  #23 (line in Coconut source)
from prelude.Data.Machine import intersperse  #23 (line in Coconut source)
from prelude.Data.Machine import iterated  #23 (line in Coconut source)
from prelude.Data.Machine import L  #23 (line in Coconut source)
from prelude.Data.Machine import largest  #23 (line in Coconut source)
from prelude.Data.Machine import logMealy  #23 (line in Coconut source)
from prelude.Data.Machine import logMoore  #23 (line in Coconut source)
from prelude.Data.Machine import mapping  #23 (line in Coconut source)
from prelude.Data.Machine import maybeYield  #23 (line in Coconut source)
from prelude.Data.Machine import plug  #23 (line in Coconut source)
from prelude.Data.Machine import prepended  #23 (line in Coconut source)
from prelude.Data.Machine import preplan  #23 (line in Coconut source)
from prelude.Data.Machine import process  #23 (line in Coconut source)
from prelude.Data.Machine import R  #23 (line in Coconut source)
from prelude.Data.Machine import reading  #23 (line in Coconut source)
from prelude.Data.Machine import repeated  #23 (line in Coconut source)
from prelude.Data.Machine import repeatedly  #23 (line in Coconut source)
from prelude.Data.Machine import replicated  #23 (line in Coconut source)
from prelude.Data.Machine import run  #23 (line in Coconut source)
from prelude.Data.Machine import runMachine  #23 (line in Coconut source)
from prelude.Data.Machine import runPlan  #23 (line in Coconut source)
from prelude.Data.Machine import runT  #23 (line in Coconut source)
from prelude.Data.Machine import runT_  #23 (line in Coconut source)
from prelude.Data.Machine import scan1  #23 (line in Coconut source)
from prelude.Data.Machine import scanMap  #23 (line in Coconut source)
from prelude.Data.Machine import sequencing  #23 (line in Coconut source)
from prelude.Data.Machine import showing  #23 (line in Coconut source)
from prelude.Data.Machine import sinkPart_  #23 (line in Coconut source)
from prelude.Data.Machine import smallest  #23 (line in Coconut source)
from prelude.Data.Machine import source  #23 (line in Coconut source)
from prelude.Data.Machine import starve  #23 (line in Coconut source)
from prelude.Data.Machine import stop  #23 (line in Coconut source)
from prelude.Data.Machine import stopped  #23 (line in Coconut source)
from prelude.Data.Machine import strippingPrefix  #23 (line in Coconut source)
from prelude.Data.Machine import supply  #23 (line in Coconut source)
from prelude.Data.Machine import tagDone  #23 (line in Coconut source)
from prelude.Data.Machine import taking  #23 (line in Coconut source)
from prelude.Data.Machine import takingJusts  #23 (line in Coconut source)
from prelude.Data.Machine import takingWhile  #23 (line in Coconut source)
from prelude.Data.Machine import teeT  #23 (line in Coconut source)
from prelude.Data.Machine import unfoldMealy  #23 (line in Coconut source)
from prelude.Data.Machine import unfoldMoore  #23 (line in Coconut source)
from prelude.Data.Machine import unfoldPlan  #23 (line in Coconut source)
from prelude.Data.Machine import unfoldT  #23 (line in Coconut source)
from prelude.Data.Machine import wye  #23 (line in Coconut source)
from prelude.Data.Machine import yield_  #23 (line in Coconut source)
from prelude.Data.Machine import zipping  #23 (line in Coconut source)
from prelude.Data.Machine import zipWith  #23 (line in Coconut source)
from prelude.Data.Machine import _coconut_op_U3c_U7e  #117 (line in Coconut source)
from prelude.Data.Machine import _coconut_op_U7e_U3e  #117 (line in Coconut source)
from prelude.Data.Machine.Fanout import fanout  #118 (line in Coconut source)
from prelude.Data.Machine.Fanout import fanoutSteps  #118 (line in Coconut source)
from prelude.Data.Machine.Group import awaitUntil  #119 (line in Coconut source)
from prelude.Data.Machine.Group import groupingOn  #119 (line in Coconut source)
from prelude.Data.Machine.Group import taggedBy  #119 (line in Coconut source)
from prelude.Data.Machine.Lift import catchExcept  #120 (line in Coconut source)
from prelude.Data.Machine.Lift import execStateM  #120 (line in Coconut source)
from prelude.Data.Machine.Lift import runReaderM  #120 (line in Coconut source)
from prelude.Data.Machine.Mealy import Mealy  #121 (line in Coconut source)
from prelude.Data.Machine.MealyT import MealyT  #122 (line in Coconut source)
from prelude.Data.Machine.MealyT import arrM  #122 (line in Coconut source)
from prelude.Data.Machine.MealyT import arrPure  #122 (line in Coconut source)
from prelude.Data.Machine.MealyT import scanMealyT  #122 (line in Coconut source)
from prelude.Data.Machine.MealyT import scanMealyTM  #122 (line in Coconut source)
from prelude.Data.Machine.MealyT import upgrade  #122 (line in Coconut source)
from prelude.Data.Machine.Moore import Moore  #123 (line in Coconut source)
from prelude.Data.Machine.MooreT import couple  #124 (line in Coconut source)
from prelude.Data.Machine.MooreT import firstM  #124 (line in Coconut source)
from prelude.Data.Machine.MooreT import secondM  #124 (line in Coconut source)
from prelude.Data.Machine.MooreT import unfoldMooreT  #124 (line in Coconut source)
from prelude.Data.Machine.Runner import foldMapT  #125 (line in Coconut source)
from prelude.Data.Machine.Runner import foldrT  #125 (line in Coconut source)
from prelude.Data.Machine.Runner import foldT  #125 (line in Coconut source)
from prelude.Data.Machine.Runner import runT1  #125 (line in Coconut source)
from prelude.Data.Machine.Stack import peek  #126 (line in Coconut source)
from prelude.Data.Machine.Stack import pop  #126 (line in Coconut source)
from prelude.Data.Machine.Stack import push  #126 (line in Coconut source)
from prelude.Data.Machine.Stack import stack  #126 (line in Coconut source)
from prelude.Data.Profunctor import dimap  #127 (line in Coconut source)
from prelude.tests.helpers import raised  #128 (line in Coconut source)


def test_docs() -> None:  #131 (line in Coconut source)
    assert run((_coconut_op_U7e_U3e)((_coconut_op_U7e_U3e)((_coconut_op_U7e_U3e)(source(range(10**9)), filtered(even)), mapping(_coconut_partial((_coconut.operator.add), 1))), taking(3))) == [1, 3, 5]  #132 (line in Coconut source)
    assert run((_coconut_op_U7e_U3e)((_coconut_op_U7e_U3e)((_coconut_op_U7e_U3e)(source(count()), filtered(even)), mapping(lambda x: x**2)), taking(3))) == [0, 4, 16]  #133 (line in Coconut source)
    assert run((_coconut_op_U3c_U7e)(taking(2), source("abc"))) == ["a", "b"]  #134 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_docs)  #131 (line in Coconut source)


@do  #137 (line in Coconut source)
async def pairs() -> PlanT[T.Any, T.Any, Unit]:  #138 (line in Coconut source)
    x = await await_  #139 (line in Coconut source)
    y = await await_  #140 (line in Coconut source)
    return yield_((x, y))  #141 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(pairs)  #137 (line in Coconut source)


def test_plans() -> None:  #144 (line in Coconut source)
    assert run((_coconut_op_U7e_U3e)(source("abcd"), repeatedly(pairs()))) == [("a", "b"), ("c", "d")]  #145 (line in Coconut source)
# (an input that never comes stops the plan)
    assert run((_coconut_op_U7e_U3e)(source("abc"), repeatedly(pairs()))) == [("a", "b"),]  #147 (line in Coconut source)
    assert run(construct((bind)((bind)(yield_(1), (lambda _: stop)), (lambda _: yield_(2))))) == [1,]  #148 (line in Coconut source)
# alt goes on with something else when there isn't another input
    assert run((_coconut_op_U7e_U3e)(source([]), construct((bind)((alt)(await_, pure(0)), yield_)))) == [0,]  #150 (line in Coconut source)
    assert run((_coconut_op_U7e_U3e)(source([5,]), construct((bind)((alt)(await_, pure(0)), yield_)))) == [5,]  #151 (line in Coconut source)
    assert run(before(source([2, 3]), yield_(1))) == [1, 2, 3]  #152 (line in Coconut source)
    assert run(preplan(fmap(source, pure([1, 2])))) == [1, 2]  #153 (line in Coconut source)
    assert run((_coconut_op_U3c_U7e)(taking(4), unfoldPlan(1, lambda n: fmap(lambda _: n * 2, yield_(n))))) == [1, 2, 4, 8]  #154 (line in Coconut source)
    assert run(construct((bind)((bind)(maybeYield(Just(1)), (lambda _: maybeYield(nothing))), (lambda _: yield_(2))))) == [1,]  #155 (line in Coconut source)

    folded = _coconut_complex_partial(runPlan, {1:  #157 (line in Coconut source)
        lambda x: ("done", x), 2:  #159 (line in Coconut source)
        lambda o, rest: ("yield", o, rest), 3:  #160 (line in Coconut source)
        lambda _k, _request, otherwise: ("await", otherwise), 4:  #161 (line in Coconut source)
        "failed"}, 5, ())  #162 (line in Coconut source)
    assert folded((bind)(yield_(1), (lambda _: pure(2)))) == ("yield", 1, ("done", 2))  #164 (line in Coconut source)
    assert folded(await_) == ("await", "failed")  #165 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_plans)  #144 (line in Coconut source)


def test_plan_effects() -> None:  #168 (line in Coconut source)
    @do  #169 (line in Coconut source)
    async def counting() -> IO[int]:  #170 (line in Coconut source)
        ref = await newIORef(0)  #171 (line in Coconut source)

        @do  #173 (line in Coconut source)
        async def step() -> PlanT[T.Any, T.Any, Unit]:  #174 (line in Coconut source)
            await liftIO(modifyIORef(ref, _coconut_partial((_coconut.operator.add), 1)))  #175 (line in Coconut source)
            n = await liftIO(readIORef(ref))  #176 (line in Coconut source)
            return yield_(n)  #177 (line in Coconut source)


        if not TYPE_CHECKING: _coconut_lazy_annotate_def(step, None, lambda: {"PlanT": lambda: PlanT, "T": lambda: T, "Unit": lambda: Unit})  #173 (line in Coconut source)


        out = await runT((_coconut_op_U7e_U3e)(repeatedly(step()), taking(3)))  #179 (line in Coconut source)
        assert out == [1, 2, 3]  #180 (line in Coconut source)
# (taking doesn't ask for another one)
        return readIORef(ref)  #182 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(counting, None, lambda: {"IO": lambda: IO, "int": lambda: int})  #169 (line in Coconut source)


    assert unIO(counting()) == 3  #184 (line in Coconut source)

    pops: T.Any = (bind)(get, (lambda xs: fmap(lambda _: Just(xs[0]), put(xs[1:])) if xs else pure(nothing)))  #186 (line in Coconut source)
    assert runState(runT(construct(exhaust(pops))), [1, 2, 3]) == ([1, 2, 3], [])  #187 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_plan_effects)  #168 (line in Coconut source)


def test_deconstruct() -> None:  #190 (line in Coconut source)
    until_three = finishWith((lambda x: Just(x) if x == 3 else nothing), source([1, 2, 3, 4]))  #191 (line in Coconut source)
    assert run(construct((bind)(deconstruct(until_three), (lambda x: yield_(x * 100))))) == [1, 2, 300]  #192 (line in Coconut source)
    tagged = tagDone((lambda x: x > 1), source([1, 2, 3]))  #193 (line in Coconut source)
    assert run(construct((bind)(deconstruct(tagged), (lambda x: yield_(("done", x)))))) == [1, ("done", 2)]  #194 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_deconstruct)  #190 (line in Coconut source)


def test_types() -> None:  #197 (line in Coconut source)
    m = source([1, 2, 3])  #198 (line in Coconut source)
    assert run(fmap(_coconut_partial((_coconut.operator.mul), 2), m)) == [2, 4, 6]  #199 (line in Coconut source)
    assert run((mappend)(source([1,]), source([2,]))) == [1, 2]  #200 (line in Coconut source)
    assert run(stopped) == []  #201 (line in Coconut source)
    _coconut_case_match_to_0 = runMachine(m)  #202 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #203 (line in Coconut source)
    if TYPE_CHECKING:  #203 (line in Coconut source)
        _coconut_match_set_name_x = _coconut_sentinel  #203 (line in Coconut source)
        _coconut_match_set_name_rest = _coconut_sentinel  #203 (line in Coconut source)
        x = _coconut_sentinel  #203 (line in Coconut source)
        rest = _coconut_sentinel  #203 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Yield):  #203 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, Yield, 'Yield', 2)  # type: _coconut_matched_fields  #203 (line in Coconut source)
        if _coconut_match_temp_0 is not None:  #203 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_match_temp_0[0]  #203 (line in Coconut source)
            _coconut_match_set_name_rest = _coconut_match_temp_0[1]  #203 (line in Coconut source)
            _coconut_case_match_check_0 = True  #203 (line in Coconut source)
    if _coconut_case_match_check_0:  #203 (line in Coconut source)
        x = _coconut_match_set_name_x  #203 (line in Coconut source)
        rest = _coconut_match_set_name_rest  #203 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #203 (line in Coconut source)
        assert x == 1, _coconut_assert_msg('x == 1', 'x', x)  #204 (line in Coconut source)
        assert run(rest) == [2, 3]  #205 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #206 (line in Coconut source)
        assert False  #207 (line in Coconut source)
    assert isinstance(runMachine(echo), Await)  #208 (line in Coconut source)
    assert run(encased(Yield(1, stopped))) == [1,]  #209 (line in Coconut source)
    assert run(starve(construct((bind)((alt)(await_, pure(9)), yield_)), source([1,]))) == [9, 1]  #210 (line in Coconut source)
    assert run(plug(echo)) == []  #211 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_types)  #197 (line in Coconut source)


def test_processes() -> None:  #214 (line in Coconut source)
    xs = source([1, 2, 3, 4, 5])  #215 (line in Coconut source)
    cases = [  #216 (line in Coconut source)
        (echo, [1, 2, 3, 4, 5]),  #217 (line in Coconut source)
        (mapping(_coconut_partial((_coconut.operator.mul), 2)), [2, 4, 6, 8, 10]),  #218 (line in Coconut source)
        (filtered(even), [2, 4]),  #219 (line in Coconut source)
        (taking(2), [1, 2]),  #220 (line in Coconut source)
        (taking(0), []),  #221 (line in Coconut source)
        (dropping(3), [4, 5]),  #222 (line in Coconut source)
        (dropping(9), []),  #223 (line in Coconut source)
        (takingWhile(_coconut_partial((_coconut.operator.gt), 3)), [1, 2]),  #224 (line in Coconut source)
        (droppingWhile(_coconut_partial((_coconut.operator.gt), 3)), [3, 4, 5]),  #225 (line in Coconut source)
        (buffered(2), [[1, 2], [3, 4], [5,]]),  #226 (line in Coconut source)
        (prepended([8, 9]), [8, 9, 1, 2, 3, 4, 5]),  #227 (line in Coconut source)
        (scan((_coconut.operator.add), 0), [0, 1, 3, 6, 10, 15]),  #228 (line in Coconut source)
        (scan1((_coconut.operator.add)), [1, 3, 6, 10, 15]),  #229 (line in Coconut source)
        (fold((_coconut.operator.add), 0), [15,]),  #230 (line in Coconut source)
        (fold1((_coconut.operator.mul)), [120,]),  #231 (line in Coconut source)
        (final, [5,]),  #232 (line in Coconut source)
        (finalOr(0), [5,]),  #233 (line in Coconut source)
        (largest, [5,]),  #234 (line in Coconut source)
        (smallest, [1,]),  #235 (line in Coconut source)
        (intersperse(0), [1, 0, 2, 0, 3, 0, 4, 0, 5]),  #236 (line in Coconut source)
        (showing, ["1", "2", "3", "4", "5"]),  #237 (line in Coconut source)
        (supply([0, 0], buffered(3)), [[0, 0, 1], [2, 3, 4], [5,]]),  #238 (line in Coconut source)
        (auto(_coconut_partial((_coconut.operator.add), 1)), [2, 3, 4, 5, 6]),  #239 (line in Coconut source)
        (process(lambda f, x: f(x), Await(_coconut_base_compose(source, ((lambda m: m), 0, False)), (lambda x: [x, x]), stopped)), [1, 1])]  #240 (line in Coconut source)
    assert [run((_coconut_op_U7e_U3e)(xs, p)) for p, _ in cases] == [expected for _, expected in cases]  #242 (line in Coconut source)
    assert run((_coconut_op_U7e_U3e)(source([]), finalOr(0))) == [0,]  #243 (line in Coconut source)
    assert run((_coconut_op_U7e_U3e)(source([]), final)) == []  #244 (line in Coconut source)
    assert run((_coconut_op_U7e_U3e)(source(["ab", "", "c"]), asParts)) == ["a", "b", "c"]  #245 (line in Coconut source)
    assert run((_coconut_op_U7e_U3e)(source([Just(1), nothing, Just(2)]), takingJusts)) == [1,]  #246 (line in Coconut source)
    assert run((_coconut_op_U7e_U3e)(source(["1", "2", "x", "3"]), reading(int))) == [1, 2]  #247 (line in Coconut source)
    assert run((_coconut_op_U7e_U3e)(source("ab"), scanMap(lambda x: [x,])))[1:] == [["a",], ["a", "b"]]  #248 (line in Coconut source)
    assert run(strippingPrefix(source([1, 2]), xs)) == [3, 4, 5]  #249 (line in Coconut source)
    assert run(strippingPrefix(source([1, 3]), xs)) == []  #250 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_processes)  #214 (line in Coconut source)


def test_effects() -> None:  #253 (line in Coconut source)
    @do  #254 (line in Coconut source)
    async def program() -> IO[T.Any]:  #255 (line in Coconut source)
        seen = await newIORef([])  #256 (line in Coconut source)
        @_coconut_tco  #257 (line in Coconut source)
        def note(x: T.Any) -> IO[T.Any]:  #257 (line in Coconut source)
            return _coconut_tail_call_of(fmap)(lambda _: x * 10, modifyIORef(seen, (_coconut_complex_partial(_coconut.operator.add, {1: [x,]}, 2, ()))))  #257 (line in Coconut source)

        if not TYPE_CHECKING: _coconut_lazy_annotate_def(note, None, lambda: {"T": lambda: T, "IO": lambda: IO})  #257 (line in Coconut source)


        out = await runT((_coconut_op_U7e_U3e)((_coconut_op_U7e_U3e)(source([1, 2, 3]), autoM(note)), taking(2)))  #258 (line in Coconut source)
        await runT_((_coconut_op_U7e_U3e)(source([4,]), autoT(Kleisli(note))))  #259 (line in Coconut source)
        more = await runT((_coconut_op_U7e_U3e)(source([note(5),]), sequencing))  #260 (line in Coconut source)
        sunk = await runT((_coconut_op_U7e_U3e)(source([6, 7]), sinkPart_(lambda x: (-x, x), (_coconut_op_U7e_U3e)(autoM(note), filtered(const(False))))))  #261 (line in Coconut source)
        return pure((out, more, sunk, await readIORef(seen)))  #262 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(program, None, lambda: {"IO": lambda: IO, "T": lambda: T})  #254 (line in Coconut source)


    assert unIO(program()) == ([10, 20], [50,], [-6, -7], [1, 2, 4, 5, 6, 7])  #264 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_effects)  #253 (line in Coconut source)


def test_sources() -> None:  #267 (line in Coconut source)
    first_four: T.Any = lambda m: run((_coconut_op_U3c_U7e)(taking(4), m))  #268 (line in Coconut source)
    assert first_four(repeated("x")) == ["x",] * 4  #269 (line in Coconut source)
    assert first_four(cycled([1, 2, 3])) == [1, 2, 3, 1]  #270 (line in Coconut source)
    assert first_four(iterated(_coconut_partial((_coconut.operator.mul), 2), 1)) == [1, 2, 4, 8]  #271 (line in Coconut source)
    assert first_four(replicated(2, "x")) == ["x", "x"]  #272 (line in Coconut source)
    assert first_four(enumerateFromTo("a", "c")) == ["a", "b", "c"]  #273 (line in Coconut source)
    assert first_four(unfold((lambda n: Just((n, n + 1)) if n < 3 else nothing), 0)) == [0, 1, 2]  #274 (line in Coconut source)
    assert run(cap(taking(1), source("ab"))) == ["a",]  #275 (line in Coconut source)
    countdown: T.Any = unfoldT((lambda n: IO(lambda: Just((n, n - 1)) if n else nothing)), 3)  #276 (line in Coconut source)
    assert unIO(runT(countdown)) == [3, 2, 1]  #277 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_sources)  #267 (line in Coconut source)


def test_a_source_can_be_run_again() -> None:  #280 (line in Coconut source)
    once = source(iter([1, 2, 3]))  #281 (line in Coconut source)
    assert run(once) == [1, 2, 3]  #282 (line in Coconut source)
    assert run(once) == [1, 2, 3]  #283 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_a_source_can_be_run_again)  #280 (line in Coconut source)


def test_tees() -> None:  #286 (line in Coconut source)
    abc = source("abc")  #287 (line in Coconut source)
    ns = source([1, 2])  #288 (line in Coconut source)
    assert run(capT(abc, ns, zipping)) == [("a", 1), ("b", 2)]  #289 (line in Coconut source)
    assert run(capT(ns, ns, zipWith((_coconut.operator.add)))) == [2, 4]  #290 (line in Coconut source)
    assert run((_coconut_op_U7e_U3e)(abc, capL(ns, zipping))) == [(1, "a"), (2, "b")]  #291 (line in Coconut source)
    assert run((_coconut_op_U7e_U3e)(abc, capR(ns, zipping))) == [("a", 1), ("b", 2)]  #292 (line in Coconut source)
    assert run(teeT(zipping, abc, ns)) == [("a", 1), ("b", 2)]  #293 (line in Coconut source)
    doubled = mapping(_coconut_partial((_coconut.operator.mul), 2))  #294 (line in Coconut source)
    assert run(capT(ns, ns, addL(doubled, addR(dropping(1), zipping)))) == [(2, 2),]  #295 (line in Coconut source)
    assert run(capT(ns, abc, tee(doubled, echo, zipping))) == [(2, "a"), (4, "b")]  #296 (line in Coconut source)

    alternating = repeatedly((bind)((bind)((bind)(awaits(L), yield_), (lambda _: awaits(R))), yield_))  #298 (line in Coconut source)
    assert run(capT(abc, ns, alternating)) == ["a", 1, "b", 2, "c"]  #299 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_tees)  #286 (line in Coconut source)


def test_wyes() -> None:  #302 (line in Coconut source)
    abc = source("abc")  #303 (line in Coconut source)
    ns = source([1, 2])  #304 (line in Coconut source)
    either_one = repeatedly((bind)(awaits(Z), yield_))  #305 (line in Coconut source)
    lefts = [Left("a"), Left("b"), Left("c")]  #306 (line in Coconut source)
    assert run(capWye(abc, ns, either_one)) == [*lefts, Right(1), Right(2)]  #307 (line in Coconut source)
    assert run((_coconut_op_U7e_U3e)(ns, capX(abc, either_one))) == [*lefts, Right(1), Right(2)]  #308 (line in Coconut source)
    assert run((_coconut_op_U7e_U3e)(abc, capY(ns, either_one))) == [Right(1), Right(2), *lefts]  #309 (line in Coconut source)
    in_turn = repeatedly((bind)((bind)((bind)(awaits(X), yield_), (lambda _: awaits(Y))), yield_))  #310 (line in Coconut source)
    assert run(capWye(abc, ns, in_turn)) == ["a", 1, "b", 2, "c"]  #311 (line in Coconut source)
    assert run(capWye(ns, ns, addX(mapping(_coconut_partial((_coconut.operator.mul), 2)), addY(taking(1), either_one)))) == [Left(2), Left(4), Right(1)]  #312 (line in Coconut source)
    assert run(capWye(abc, stopped, wye(taking(1), echo, either_one))) == [Left("a"),]  #313 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_wyes)  #302 (line in Coconut source)


def test_stack() -> None:  #316 (line in Coconut source)
    @do  #317 (line in Coconut source)
    async def twice() -> PlanT[T.Any, T.Any, Unit]:  #318 (line in Coconut source)
        x = await pop  #319 (line in Coconut source)
        await push(x)  #320 (line in Coconut source)
        y = await peek  #321 (line in Coconut source)
        z = await pop  #322 (line in Coconut source)
        return yield_((x, y, z))  #323 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(twice, None, lambda: {"PlanT": lambda: PlanT, "T": lambda: T, "Unit": lambda: Unit})  #317 (line in Coconut source)


    assert run(stack(source([1, 2]), repeatedly(twice()))) == [(1, 1, 1), (2, 2, 2)]  #325 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_stack)  #316 (line in Coconut source)


def test_mealy() -> None:  #328 (line in Coconut source)
    counted = unfoldMealy(lambda n, x: ((n, x), n + 1), 0)  #329 (line in Coconut source)
    total = unfoldMealy(lambda n, x: (n + x, n + x), 0)  #330 (line in Coconut source)
    through: T.Any = lambda m, xs: run((_coconut_op_U7e_U3e)(source(xs), auto(m)))  #331 (line in Coconut source)
    assert through(counted, "ab") == [(0, "a"), (1, "b")]  #332 (line in Coconut source)
    assert through(fmap(_coconut_partial((_coconut.operator.mul), 2), total), [1, 2, 3]) == [2, 6, 12]  #333 (line in Coconut source)
    assert through(dimap(len, str, total), ["a", "bc"]) == ["1", "3"]  #334 (line in Coconut source)
    assert through((andThen)(total, total), [1, 2, 3]) == [1, 4, 10]  #335 (line in Coconut source)
    assert through((andThen)(total, str), [1, 2]) == ["1", "3"]  #336 (line in Coconut source)
    assert through(first(total), [(1, "a"), (2, "b")]) == [(1, "a"), (3, "b")]  #337 (line in Coconut source)
    assert through(left(total), [Left(1), Right("x"), Left(2)]) == [Left(1), Right("x"), Left(3)]  #338 (line in Coconut source)
    assert through((ap)(fmap(lambda x: lambda y: (x, y), total), counted), [5,]) == [(5, (0, 5)),]  #339 (line in Coconut source)
    assert through(logMealy, ["a", "b", "c"]) == ["a", "ab", "abc"]  #340 (line in Coconut source)
    assert driveMealy(total, [1, 2], 3)[0] == 6  #341 (line in Coconut source)
# bind's machine has had all of the inputs so far
    assert through((bind)(total, (lambda n: fmap(lambda x: (n, x), total))), [1, 2, 3]) == [(1, 1), (3, 3), (6, 6)]  #343 (line in Coconut source)
    assert through(Mealy.__pure__(1), "ab") == [1, 1]  #344 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_mealy)  #328 (line in Coconut source)


def test_moore() -> None:  #347 (line in Coconut source)
    total = unfoldMoore(lambda n: (n, _coconut_partial((_coconut.operator.add), n)), 0)  #348 (line in Coconut source)
    through: T.Any = lambda m, xs: run((_coconut_op_U7e_U3e)(source(xs), auto(m)))  #349 (line in Coconut source)
    assert through(total, [1, 2, 3]) == [0, 1, 3, 6]  #350 (line in Coconut source)
    assert extract(total) == 0  #351 (line in Coconut source)
    assert through(extend((lambda m: m.step(10).value), total), [1, 2]) == [10, 11, 13]  #352 (line in Coconut source)
    assert through(fmap(str, total), [1,]) == ["0", "1"]  #353 (line in Coconut source)
    assert through(dimap(len, _coconut_partial((_coconut.operator.mul), 2), total), ["abc",]) == [0, 6]  #354 (line in Coconut source)
    assert through((ap)(fmap(lambda x: lambda y: (x, y), total), total), [1,]) == [(0, 0), (1, 1)]  #355 (line in Coconut source)
    assert through((bind)(total, (lambda n: fmap(lambda x: (n, x), total))), [1, 2]) == [(0, 0), (1, 1), (3, 3)]  #356 (line in Coconut source)
    assert through(logMoore, ["a", "b"])[1:] == ["a", "ab"]  #357 (line in Coconut source)
    assert through(Moore.__pure__(1), "ab") == [1, 1, 1]  #358 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_moore)  #347 (line in Coconut source)


def test_transformed_machines() -> None:  #361 (line in Coconut source)
    @do  #362 (line in Coconut source)
    async def program() -> IO[T.Any]:  #363 (line in Coconut source)
        seen = await newIORef([])  #364 (line in Coconut source)
        @_coconut_tco  #365 (line in Coconut source)
        def note(x: T.Any) -> IO[T.Any]:  #365 (line in Coconut source)
            return _coconut_tail_call_of(fmap)(lambda _: x * 10, modifyIORef(seen, (_coconut_complex_partial(_coconut.operator.add, {1: [x,]}, 2, ()))))  #365 (line in Coconut source)

        if not TYPE_CHECKING: _coconut_lazy_annotate_def(note, None, lambda: {"T": lambda: T, "IO": lambda: IO})  #365 (line in Coconut source)


        through: T.Any = lambda m, xs: runT((_coconut_op_U7e_U3e)(source(xs), autoT(m)))  #366 (line in Coconut source)
        noted = await through(arrM(note), [1, 2])  #367 (line in Coconut source)
        then = await through((andThen)(arrM(note), arrPure(str)), [3,])  #368 (line in Coconut source)
        total = await through(upgrade(unfoldMealy(lambda n, x: (n + x, n + x), 0)), [1, 2])  #369 (line in Coconut source)
        scanned = await through(scanMealyT((_coconut.operator.add), 0), [1, 2, 3])  #370 (line in Coconut source)
        scanned_m = await through(scanMealyTM(lambda x, y: note(x + y), 0), [1, 2])  #371 (line in Coconut source)
        applied = await through((ap)(fmap(lambda x: lambda y: (x, y), arrM(note)), MealyT.__pure__(0)), [4,])  #372 (line in Coconut source)
        moore = unfoldMooreT((lambda n: fmap(lambda x: (x, _coconut_partial((_coconut.operator.add), n)), note(n))), 0)  #373 (line in Coconut source)
        states = await through(moore, [1, 2])  #374 (line in Coconut source)
        firsts = await through(firstM(note, MooreT.upgrade(unfoldMoore(lambda n: (n, _coconut_partial((_coconut.operator.add), n)), 0))), [5,])  #375 (line in Coconut source)
        seconds = await through(secondM(note, MooreT.upgrade(unfoldMoore(lambda n: (n, _coconut_partial((_coconut.operator.add), n)), 0))), [6,])  #376 (line in Coconut source)
        return pure((noted, then, total, scanned, scanned_m, applied, states, firsts, seconds, await readIORef(seen)))  #377 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(program, None, lambda: {"IO": lambda: IO, "T": lambda: T})  #362 (line in Coconut source)


    assert unIO(program()) == (  #379 (line in Coconut source)
        [10, 20], ["30",], [1, 3], [0, 1, 3], [0, 10], [(40, 0),], [0, 10, 30], [0, 50], [0, 60],  #380 (line in Coconut source)
        [1, 2, 3, 1, 12, 4, 0, 1, 3, 5, 0, 6])  #381 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_transformed_machines)  #361 (line in Coconut source)


def test_couple() -> None:  #385 (line in Coconut source)
    ticking = unfoldMooreT((lambda n: Right((n, lambda _: n + 1))), 0)  #386 (line in Coconut source)
    until_three = arrM(lambda n: Left("done") if n == 3 else Right(()))  #387 (line in Coconut source)
    assert couple(ticking, until_three) == Left("done")  #388 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_couple)  #385 (line in Coconut source)


def test_pipe() -> None:  #391 (line in Coconut source)
    @do  #392 (line in Coconut source)
    async def server(x: int) -> PlanT[T.Any, T.Any, T.Any]:  #393 (line in Coconut source)
        await liftIO(IO(lambda: None))  #394 (line in Coconut source)
        y = await Pipe.respond(x * 2)  #395 (line in Coconut source)
        return server(y)  #396 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(server, None, lambda: {"int": lambda: int, "PlanT": lambda: PlanT, "T": lambda: T})  #392 (line in Coconut source)


    @do  #398 (line in Coconut source)
    async def client(n: int) -> PlanT[T.Any, T.Any, T.Any]:  #399 (line in Coconut source)
        x = await Pipe.request(n)  #400 (line in Coconut source)
        await yield_(x)  #401 (line in Coconut source)
        return stop if x > 10 else client(x + 1)  #402 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(client, None, lambda: {"int": lambda: int, "PlanT": lambda: PlanT, "T": lambda: T})  #398 (line in Coconut source)


    effect = Pipe.pullFrom(lambda n: construct(server(n)), construct(client(1)))  #404 (line in Coconut source)
    assert unIO(Pipe.runEffect(effect)) == [2, 6, 14]  #405 (line in Coconut source)
    passed = Pipe.composePull(Pipe.composePull(lambda n: construct(server(n)), Pipe.pull), lambda n: construct(client(n)))  #406 (line in Coconut source)
    assert unIO(Pipe.runEffect(passed(1))) == [2, 6, 14]  #407 (line in Coconut source)
    assert isinstance(raised(lambda: run((Pipe._closed)(construct(Pipe.request(1))))), TypeError)  #408 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_pipe)  #391 (line in Coconut source)


def test_fanout() -> None:  #411 (line in Coconut source)
    ns = source([1, 2, 3])  #412 (line in Coconut source)
    listed: T.Any = lambda p: (_coconut_op_U7e_U3e)(p, mapping(lambda x: [x,]))  #413 (line in Coconut source)
    assert run((_coconut_op_U7e_U3e)(ns, fanout([listed(echo), listed(filtered(even))]))) == [[1,], [2, 2], [3,]]  #414 (line in Coconut source)
    assert run((_coconut_op_U7e_U3e)(ns, fanout([listed(filtered(even)),]))) == [[2,],]  #415 (line in Coconut source)
    assert run((_coconut_op_U7e_U3e)(ns, fanoutSteps([listed(filtered(even)),])))[-1:] != [[3,],]  #416 (line in Coconut source)
    assert run((_coconut_op_U7e_U3e)(ns, fanout([listed(taking(1)), listed(final)]))) == [[1,], [3,]]  #417 (line in Coconut source)
    assert run((_coconut_op_U7e_U3e)(ns, fanout([]))) == []  #418 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_fanout)  #411 (line in Coconut source)


def test_group() -> None:  #421 (line in Coconut source)
    xs = source([1, 1, 2, 2, 2, 3])  #422 (line in Coconut source)
    counted = fold(lambda n, _: n + 1, 0)  #423 (line in Coconut source)
    assert run((_coconut_op_U7e_U3e)(xs, groupingOn((_coconut.operator.eq), counted))) == [2, 3, 1]  #424 (line in Coconut source)
    assert run((_coconut_op_U7e_U3e)(xs, groupingOn((_coconut.operator.eq), taking(1)))) == [1, 2, 3]  #425 (line in Coconut source)
    assert run((_coconut_op_U7e_U3e)(source([]), groupingOn((_coconut.operator.eq), final))) == []  #426 (line in Coconut source)
    assert run((_coconut_op_U7e_U3e)(source([1, 2]), taggedBy((_coconut.operator.eq)))) == [Right(1), Left(()), Right(2)]  #427 (line in Coconut source)
    assert run((_coconut_op_U7e_U3e)(xs, awaitUntil(_coconut_partial((_coconut.operator.eq), 2), lambda x: prepended([x,])))) == [2, 2, 2, 3]  #428 (line in Coconut source)
    assert run((_coconut_op_U7e_U3e)(source(range(5)), General.groupingN(2, lambda n: mapping(lambda x: (n, x))))) == [  #429 (line in Coconut source)
        (0, 0), (0, 1), (1, 2), (1, 3), (2, 4)]  #430 (line in Coconut source)
    assert run((_coconut_op_U7e_U3e)(source(range(4)), General.taggedCount(2))) == [Right(0), Right(1), Left(1), Right(2), Right(3)]  #432 (line in Coconut source)
    changed: T.Any = lambda x, y: nothing if x == y else Just(y)  #433 (line in Coconut source)
    assert run((_coconut_op_U7e_U3e)(xs, General.groupingOn(1, changed, lambda i: fold(lambda n, _: (i, n[1] + 1), (i, 0))))) == [  #434 (line in Coconut source)
        (1, 2), (2, 3), (3, 1)]  #435 (line in Coconut source)
    assert unIO(runT((_coconut_op_U7e_U3e)((_coconut_op_U7e_U3e)(xs, General.taggedOnM(lambda x, y: IO(lambda: changed(x, y)))), filtered(_coconut_complex_partial(isinstance, {1: Left}, 2, ()))))) == [  #437 (line in Coconut source)
        Left(2), Left(3)]  #438 (line in Coconut source)
    assert unIO(runT((_coconut_op_U7e_U3e)(source([1, 2]), General.taggedM(lambda x: IO(lambda: Just(0) if x > 1 else nothing))))) == [  #440 (line in Coconut source)
        Right(1), Left(0), Right(2)]  #441 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_group)  #421 (line in Coconut source)


def test_lift() -> None:  #445 (line in Coconut source)
    @do  #446 (line in Coconut source)
    async def adding() -> PlanT[T.Any, T.Any, Unit]:  #447 (line in Coconut source)
        x = await await_  #448 (line in Coconut source)
        await lift(modify(_coconut_partial((_coconut.operator.add), x)))  #449 (line in Coconut source)
        n = await lift(get)  #450 (line in Coconut source)
        return yield_(n)  #451 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(adding, None, lambda: {"PlanT": lambda: PlanT, "T": lambda: T, "Unit": lambda: Unit})  #446 (line in Coconut source)


    m = (_coconut_op_U7e_U3e)(source([1, 2, 3]), repeatedly(adding()))  #453 (line in Coconut source)
    assert unIO(runT(execStateM(10, m))) == [11, 13, 16]  #454 (line in Coconut source)
    assert unIO(runStateT(runT(m), 0)) == ([1, 3, 6], 6)  #455 (line in Coconut source)

    asked = construct((bind)(lift(asks(_coconut_partial((_coconut.operator.add), 1))), yield_))  #457 (line in Coconut source)
    assert unIO(runT(runReaderM(1, asked))) == [2,]  #458 (line in Coconut source)
    assert unIO(runReaderT(runT(asked), 5)) == [6,]  #459 (line in Coconut source)

    failing = construct((bind)(yield_(1), (lambda _: lift(throwError("bad")))))  #461 (line in Coconut source)
    assert unIO(runExceptT(runT(failing))) == Left("bad")  #462 (line in Coconut source)
    assert unIO(runExceptT(runT(catchExcept(failing, lambda e: source([e,]))))) == Right([1, "bad"])  #463 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_lift)  #445 (line in Coconut source)


def test_runner() -> None:  #466 (line in Coconut source)
    ns = source([1, 2, 3])  #467 (line in Coconut source)
    assert unIO(foldrT(lambda x, acc: [x, *acc], [], ns)) == [1, 2, 3]  #468 (line in Coconut source)
    assert unIO(foldMapT(lambda x: [x,], ns)) == [1, 2, 3]  #469 (line in Coconut source)
    assert unIO(foldT(source(["a", "b"]))) == "ab"  #470 (line in Coconut source)
    assert unIO(runT1(source(count()))) == Just(0)  #471 (line in Coconut source)
    assert unIO(runT1(stopped)) == nothing  #472 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_runner)  #466 (line in Coconut source)


def test_long_machines() -> None:  #475 (line in Coconut source)
    n = 20000  #476 (line in Coconut source)
    assert run((_coconut_op_U7e_U3e)(source(range(n)), filtered(lambda x: x == n - 1))) == [n - 1,]  #477 (line in Coconut source)
    assert run((_coconut_op_U7e_U3e)(source(range(n)), fold((_coconut.operator.add), 0))) == [sum(range(n)),]  #478 (line in Coconut source)
    assert unIO(runT((_coconut_op_U7e_U3e)((_coconut_op_U7e_U3e)(source(range(n)), autoM(lambda x: IO(lambda: x))), fold((_coconut.operator.add), 0)))) == [sum(range(n)),]  #479 (line in Coconut source)
    assert len(run(capT(source(range(n)), source(range(n)), zipping))) == n  #480 (line in Coconut source)
    assert run((_coconut_op_U7e_U3e)((_coconut_op_U7e_U3e)(source(range(n)), groupingOn((_coconut.operator.eq), final)), final)) == [n - 1,]  #481 (line in Coconut source)
    assert run((_coconut_op_U7e_U3e)((_coconut_op_U7e_U3e)(source(range(n)), auto(unfoldMealy((lambda s, x: (s + x, s + x)), 0))), final)) == [  #482 (line in Coconut source)
        sum(range(n)),]  #483 (line in Coconut source)
    assert run(fit(ident, source([1,]))) == [1,]  #485 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_long_machines)  #475 (line in Coconut source)
