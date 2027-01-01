#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xd6568d66

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../prelude-source/tests/test_machines.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Data.Machine."""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev142', '39', True)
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
    from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, count, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, starmap, reiterable, groupsof, memoize, zip_longest, override, flatten, ident, call, safe_call, flip, const, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, py_isinstance, py_issubclass, MatchError, CoconutWarning, MYPY, enumerate, filter, isinstance, issubclass, map, max, min, reversed, zip, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
else:
    from __coconut__ import *
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _coconut_unionable, _coconut_except_star, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_iter, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_lazy_list, _coconut_isinstance, _coconut_checkable, _coconut_matched_class, _coconut_self_match_types, _coconut_self_match, _coconut_iterable_types, _coconut_match_take, _coconut_match_rest, _coconut_match_iterators, _coconut_pattern_iterators, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_fields_eq, _coconut_fields_hash, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_chain, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotated, _coconut_lazy_annotated_method, _coconut_lazy_annotated_in, _coconut_lazy_annotate_namespace, _coconut_type_alias, _coconut_star_import, _coconut_header_vars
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

import prelude.Data.Machine.Group.General as General  #5 (line in Coconut source)
import prelude.Data.Machine.MooreT as MooreT  #6 (line in Coconut source)
import prelude.Data.Machine.Pipe as Pipe  #7 (line in Coconut source)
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
from prelude.base.do_notation import do  #23 (line in Coconut source)
from prelude.base.types import Unit  #24 (line in Coconut source)
from prelude.Control.Arrow import Kleisli  #25 (line in Coconut source)
from prelude.Control.Arrow import first  #25 (line in Coconut source)
from prelude.Control.Arrow import left  #25 (line in Coconut source)
from prelude.Control.Category import andThen  #26 (line in Coconut source)
from prelude.Control.Comonad import extend  #27 (line in Coconut source)
from prelude.Control.Comonad import extract  #27 (line in Coconut source)
from prelude.Control.Monad.Except import throwError  #28 (line in Coconut source)
from prelude.Control.Monad.IO.Class import liftIO  #29 (line in Coconut source)
from prelude.Control.Monad.Reader import asks  #30 (line in Coconut source)
from prelude.Control.Monad.State import get  #31 (line in Coconut source)
from prelude.Control.Monad.State import modify  #31 (line in Coconut source)
from prelude.Control.Monad.State import put  #31 (line in Coconut source)
from prelude.Control.Monad.State import runState  #31 (line in Coconut source)
from prelude.Control.Monad.Trans.Class import lift  #32 (line in Coconut source)
from prelude.Control.Monad.Trans.Except import runExceptT  #33 (line in Coconut source)
from prelude.Control.Monad.Trans.Reader import runReaderT  #34 (line in Coconut source)
from prelude.Control.Monad.Trans.State import runStateT  #35 (line in Coconut source)
from prelude.Data.IORef import modifyIORef  #36 (line in Coconut source)
from prelude.Data.IORef import newIORef  #36 (line in Coconut source)
from prelude.Data.IORef import readIORef  #36 (line in Coconut source)
from prelude.Data.Machine import PlanT  #37 (line in Coconut source)
from prelude.Data.Machine import Await  #37 (line in Coconut source)
from prelude.Data.Machine import X  #37 (line in Coconut source)
from prelude.Data.Machine import Y  #37 (line in Coconut source)
from prelude.Data.Machine import Yield  #37 (line in Coconut source)
from prelude.Data.Machine import Z  #37 (line in Coconut source)
from prelude.Data.Machine import scan  #37 (line in Coconut source)
from prelude.Data.Machine import tee  #37 (line in Coconut source)
from prelude.Data.Machine import unfold  #37 (line in Coconut source)
from prelude.Data.Machine import addL  #37 (line in Coconut source)
from prelude.Data.Machine import addR  #37 (line in Coconut source)
from prelude.Data.Machine import addX  #37 (line in Coconut source)
from prelude.Data.Machine import addY  #37 (line in Coconut source)
from prelude.Data.Machine import asParts  #37 (line in Coconut source)
from prelude.Data.Machine import auto  #37 (line in Coconut source)
from prelude.Data.Machine import autoM  #37 (line in Coconut source)
from prelude.Data.Machine import autoT  #37 (line in Coconut source)
from prelude.Data.Machine import await_  #37 (line in Coconut source)
from prelude.Data.Machine import awaits  #37 (line in Coconut source)
from prelude.Data.Machine import before  #37 (line in Coconut source)
from prelude.Data.Machine import buffered  #37 (line in Coconut source)
from prelude.Data.Machine import cap  #37 (line in Coconut source)
from prelude.Data.Machine import capL  #37 (line in Coconut source)
from prelude.Data.Machine import capR  #37 (line in Coconut source)
from prelude.Data.Machine import capT  #37 (line in Coconut source)
from prelude.Data.Machine import capWye  #37 (line in Coconut source)
from prelude.Data.Machine import capX  #37 (line in Coconut source)
from prelude.Data.Machine import capY  #37 (line in Coconut source)
from prelude.Data.Machine import construct  #37 (line in Coconut source)
from prelude.Data.Machine import cycled  #37 (line in Coconut source)
from prelude.Data.Machine import deconstruct  #37 (line in Coconut source)
from prelude.Data.Machine import driveMealy  #37 (line in Coconut source)
from prelude.Data.Machine import dropping  #37 (line in Coconut source)
from prelude.Data.Machine import droppingWhile  #37 (line in Coconut source)
from prelude.Data.Machine import echo  #37 (line in Coconut source)
from prelude.Data.Machine import encased  #37 (line in Coconut source)
from prelude.Data.Machine import enumerateFromTo  #37 (line in Coconut source)
from prelude.Data.Machine import exhaust  #37 (line in Coconut source)
from prelude.Data.Machine import filtered  #37 (line in Coconut source)
from prelude.Data.Machine import final  #37 (line in Coconut source)
from prelude.Data.Machine import finalOr  #37 (line in Coconut source)
from prelude.Data.Machine import finishWith  #37 (line in Coconut source)
from prelude.Data.Machine import fit  #37 (line in Coconut source)
from prelude.Data.Machine import fold  #37 (line in Coconut source)
from prelude.Data.Machine import fold1  #37 (line in Coconut source)
from prelude.Data.Machine import intersperse  #37 (line in Coconut source)
from prelude.Data.Machine import iterated  #37 (line in Coconut source)
from prelude.Data.Machine import L  #37 (line in Coconut source)
from prelude.Data.Machine import largest  #37 (line in Coconut source)
from prelude.Data.Machine import logMealy  #37 (line in Coconut source)
from prelude.Data.Machine import logMoore  #37 (line in Coconut source)
from prelude.Data.Machine import mapping  #37 (line in Coconut source)
from prelude.Data.Machine import maybeYield  #37 (line in Coconut source)
from prelude.Data.Machine import plug  #37 (line in Coconut source)
from prelude.Data.Machine import prepended  #37 (line in Coconut source)
from prelude.Data.Machine import preplan  #37 (line in Coconut source)
from prelude.Data.Machine import process  #37 (line in Coconut source)
from prelude.Data.Machine import R  #37 (line in Coconut source)
from prelude.Data.Machine import reading  #37 (line in Coconut source)
from prelude.Data.Machine import repeated  #37 (line in Coconut source)
from prelude.Data.Machine import repeatedly  #37 (line in Coconut source)
from prelude.Data.Machine import replicated  #37 (line in Coconut source)
from prelude.Data.Machine import run  #37 (line in Coconut source)
from prelude.Data.Machine import runMachine  #37 (line in Coconut source)
from prelude.Data.Machine import runPlan  #37 (line in Coconut source)
from prelude.Data.Machine import runT  #37 (line in Coconut source)
from prelude.Data.Machine import runT_  #37 (line in Coconut source)
from prelude.Data.Machine import scan1  #37 (line in Coconut source)
from prelude.Data.Machine import scanMap  #37 (line in Coconut source)
from prelude.Data.Machine import sequencing  #37 (line in Coconut source)
from prelude.Data.Machine import showing  #37 (line in Coconut source)
from prelude.Data.Machine import sinkPart_  #37 (line in Coconut source)
from prelude.Data.Machine import smallest  #37 (line in Coconut source)
from prelude.Data.Machine import source  #37 (line in Coconut source)
from prelude.Data.Machine import starve  #37 (line in Coconut source)
from prelude.Data.Machine import stop  #37 (line in Coconut source)
from prelude.Data.Machine import stopped  #37 (line in Coconut source)
from prelude.Data.Machine import strippingPrefix  #37 (line in Coconut source)
from prelude.Data.Machine import supply  #37 (line in Coconut source)
from prelude.Data.Machine import tagDone  #37 (line in Coconut source)
from prelude.Data.Machine import taking  #37 (line in Coconut source)
from prelude.Data.Machine import takingJusts  #37 (line in Coconut source)
from prelude.Data.Machine import takingWhile  #37 (line in Coconut source)
from prelude.Data.Machine import teeT  #37 (line in Coconut source)
from prelude.Data.Machine import unfoldMealy  #37 (line in Coconut source)
from prelude.Data.Machine import unfoldMoore  #37 (line in Coconut source)
from prelude.Data.Machine import unfoldPlan  #37 (line in Coconut source)
from prelude.Data.Machine import unfoldT  #37 (line in Coconut source)
from prelude.Data.Machine import wye  #37 (line in Coconut source)
from prelude.Data.Machine import yield_  #37 (line in Coconut source)
from prelude.Data.Machine import zipping  #37 (line in Coconut source)
from prelude.Data.Machine import zipWith  #37 (line in Coconut source)
from prelude.Data.Machine import _coconut_op_U3c_U7e  #131 (line in Coconut source)
from prelude.Data.Machine import _coconut_op_U7e_U3e  #131 (line in Coconut source)
from prelude.Data.Machine.Fanout import fanout  #132 (line in Coconut source)
from prelude.Data.Machine.Fanout import fanoutSteps  #132 (line in Coconut source)
from prelude.Data.Machine.Group import awaitUntil  #133 (line in Coconut source)
from prelude.Data.Machine.Group import groupingOn  #133 (line in Coconut source)
from prelude.Data.Machine.Group import taggedBy  #133 (line in Coconut source)
from prelude.Data.Machine.Lift import catchExcept  #134 (line in Coconut source)
from prelude.Data.Machine.Lift import execStateM  #134 (line in Coconut source)
from prelude.Data.Machine.Lift import runReaderM  #134 (line in Coconut source)
from prelude.Data.Machine.Mealy import Mealy  #135 (line in Coconut source)
from prelude.Data.Machine.MealyT import MealyT  #136 (line in Coconut source)
from prelude.Data.Machine.MealyT import arrM  #136 (line in Coconut source)
from prelude.Data.Machine.MealyT import arrPure  #136 (line in Coconut source)
from prelude.Data.Machine.MealyT import scanMealyT  #136 (line in Coconut source)
from prelude.Data.Machine.MealyT import scanMealyTM  #136 (line in Coconut source)
from prelude.Data.Machine.MealyT import upgrade  #136 (line in Coconut source)
from prelude.Data.Machine.Moore import Moore  #144 (line in Coconut source)
from prelude.Data.Machine.MooreT import couple  #145 (line in Coconut source)
from prelude.Data.Machine.MooreT import firstM  #145 (line in Coconut source)
from prelude.Data.Machine.MooreT import secondM  #145 (line in Coconut source)
from prelude.Data.Machine.MooreT import unfoldMooreT  #145 (line in Coconut source)
from prelude.Data.Machine.Runner import foldMapT  #146 (line in Coconut source)
from prelude.Data.Machine.Runner import foldrT  #146 (line in Coconut source)
from prelude.Data.Machine.Runner import foldT  #146 (line in Coconut source)
from prelude.Data.Machine.Runner import runT1  #146 (line in Coconut source)
from prelude.Data.Machine.Stack import peek  #147 (line in Coconut source)
from prelude.Data.Machine.Stack import pop  #147 (line in Coconut source)
from prelude.Data.Machine.Stack import push  #147 (line in Coconut source)
from prelude.Data.Machine.Stack import stack  #147 (line in Coconut source)
from prelude.Data.Profunctor import dimap  #148 (line in Coconut source)
from prelude.tests.helpers import raised  #149 (line in Coconut source)


def test_docs() -> None:  #152 (line in Coconut source)
    assert (  #153 (line in Coconut source)
        run((_coconut_op_U7e_U3e)((_coconut_op_U7e_U3e)((_coconut_op_U7e_U3e)(source(range(10**9)), filtered(even)), mapping(_coconut_partial((_coconut.operator.add), 1))), taking(3)))  #154 (line in Coconut source)
        == [1, 3, 5])  #155 (line in Coconut source)
    assert run((_coconut_op_U7e_U3e)((_coconut_op_U7e_U3e)((_coconut_op_U7e_U3e)(source(count()), filtered(even)), mapping(lambda x: x**2)), taking(3))) == [  #157 (line in Coconut source)
        0, 4, 16]  #158 (line in Coconut source)
    assert run((_coconut_op_U3c_U7e)(taking(2), source("abc"))) == ["a", "b"]  #160 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_docs)  #152 (line in Coconut source)


@do  #163 (line in Coconut source)
@_coconut_lazy_annotated  #164 (line in Coconut source)
async def pairs() -> PlanT[T.Any, T.Any, Unit]:  #164 (line in Coconut source)
    x = await await_  #165 (line in Coconut source)
    y = await await_  #166 (line in Coconut source)
    return yield_((x, y))  #167 (line in Coconut source)



def test_plans() -> None:  #170 (line in Coconut source)
    assert run((_coconut_op_U7e_U3e)(source("abcd"), repeatedly(pairs()))) == [("a", "b"), ("c", "d")]  #171 (line in Coconut source)
    # (an input that never comes stops the plan)
    assert run((_coconut_op_U7e_U3e)(source("abc"), repeatedly(pairs()))) == [("a", "b"),]  #173 (line in Coconut source)
    assert run(construct((bind)((bind)(yield_(1), (lambda _: stop)), (lambda _: yield_(2))))) == [1,]  #174 (line in Coconut source)
    # alt goes on with something else when there isn't another input
    assert run((_coconut_op_U7e_U3e)(source([]), construct((bind)((alt)(await_, pure(0)), yield_)))) == [0,]  #176 (line in Coconut source)
    assert run((_coconut_op_U7e_U3e)(source([5,]), construct((bind)((alt)(await_, pure(0)), yield_)))) == [5,]  #177 (line in Coconut source)
    assert run(before(source([2, 3]), yield_(1))) == [1, 2, 3]  #178 (line in Coconut source)
    assert run(preplan(fmap(source, pure([1, 2])))) == [1, 2]  #179 (line in Coconut source)
    assert run((_coconut_op_U3c_U7e)(taking(4), unfoldPlan(1, lambda n: fmap(lambda _: n * 2, yield_(n))))) == [  #180 (line in Coconut source)
        1, 2, 4, 8]  #181 (line in Coconut source)
    assert (  #183 (line in Coconut source)
        run(  #184 (line in Coconut source)
            construct(  #185 (line in Coconut source)
                (bind)(  #188 (line in Coconut source)
                (bind)(  #187 (line in Coconut source)
                maybeYield(Just(1)),  #186 (line in Coconut source)
                (lambda _: maybeYield(nothing))),  #187 (line in Coconut source)
                (lambda _: yield_(2))))) == [1,])  #188 (line in Coconut source)

    folded = _coconut_complex_partial(runPlan, {1:  #194 (line in Coconut source)
        lambda x: ("done", x), 2:  #196 (line in Coconut source)
        lambda o, rest: ("yield", o, rest), 3:  #197 (line in Coconut source)
        lambda _k, _request, otherwise: ("await", otherwise), 4:  #198 (line in Coconut source)
        "failed"}, 5, ())  #199 (line in Coconut source)
    assert folded((bind)(yield_(1), (lambda _: pure(2)))) == ("yield", 1, ("done", 2))  #201 (line in Coconut source)
    assert folded(await_) == ("await", "failed")  #202 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_plans)  #170 (line in Coconut source)


def test_plan_effects() -> None:  #205 (line in Coconut source)
    @do  #206 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"IO": lambda: not TYPE_CHECKING and IO, "int": lambda: not TYPE_CHECKING and int})  #207 (line in Coconut source)
    async def counting() -> IO[int]:  #207 (line in Coconut source)
        ref = await newIORef(0)  #208 (line in Coconut source)

        @do  #210 (line in Coconut source)
        @_coconut_lazy_annotated_in(None, lambda: {"PlanT": lambda: not TYPE_CHECKING and PlanT, "T": lambda: not TYPE_CHECKING and T, "Unit": lambda: not TYPE_CHECKING and Unit})  #211 (line in Coconut source)
        async def step() -> PlanT[T.Any, T.Any, Unit]:  #211 (line in Coconut source)
            await liftIO(modifyIORef(ref, _coconut_partial((_coconut.operator.add), 1)))  #212 (line in Coconut source)
            n = await liftIO(readIORef(ref))  #213 (line in Coconut source)
            return yield_(n)  #214 (line in Coconut source)


        out = await runT((_coconut_op_U7e_U3e)(repeatedly(step()), taking(3)))  #216 (line in Coconut source)
        assert out == [1, 2, 3]  #217 (line in Coconut source)
        # (taking doesn't ask for another one)
        return readIORef(ref)  #219 (line in Coconut source)


    assert unIO(counting()) == 3  #221 (line in Coconut source)

    pops: T.Any = (bind)(get,  #223 (line in Coconut source)
        (lambda xs: fmap(lambda _: Just(xs[0]), put(xs[1:])) if xs else pure(nothing)))  #224 (line in Coconut source)
    assert runState(runT(construct(exhaust(pops))), [1, 2, 3]) == ([1, 2, 3], [])  #226 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_plan_effects)  #205 (line in Coconut source)


def test_deconstruct() -> None:  #229 (line in Coconut source)
    until_three = finishWith((lambda x: Just(x) if x == 3 else nothing), source([1, 2, 3, 4]))  #230 (line in Coconut source)
    assert run(construct((bind)(deconstruct(until_three), (lambda x: yield_(x * 100))))) == [  #231 (line in Coconut source)
        1, 2, 300]  #232 (line in Coconut source)
    tagged = tagDone((lambda x: x > 1), source([1, 2, 3]))  #234 (line in Coconut source)
    assert run(construct((bind)(deconstruct(tagged), (lambda x: yield_(("done", x)))))) == [  #235 (line in Coconut source)
        1, ("done", 2)]  #236 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_deconstruct)  #229 (line in Coconut source)


def test_types() -> None:  #240 (line in Coconut source)
    m = source([1, 2, 3])  #241 (line in Coconut source)
    assert run(fmap(_coconut_partial((_coconut.operator.mul), 2), m)) == [2, 4, 6]  #242 (line in Coconut source)
    assert run((mappend)(source([1,]), source([2,]))) == [1, 2]  #243 (line in Coconut source)
    assert run(stopped) == []  #244 (line in Coconut source)
    _coconut_case_match_to_0 = runMachine(m)  #245 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #246 (line in Coconut source)
    if TYPE_CHECKING:  #246 (line in Coconut source)
        _coconut_match_set_name_x = _coconut.unmatched  #246 (line in Coconut source)
        _coconut_match_set_name_rest = _coconut.unmatched  #246 (line in Coconut source)
        x = _coconut.unmatched  #246 (line in Coconut source)
        rest = _coconut.unmatched  #246 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Yield if TYPE_CHECKING or _coconut_type(Yield) is _coconut_type else _coconut_checkable(Yield)):  #246 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, Yield, 'Yield', 2)  # type: _coconut_matched_fields  #246 (line in Coconut source)
        if _coconut_match_temp_0 is not None:  #246 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_match_temp_0[0]  #246 (line in Coconut source)
            _coconut_match_set_name_rest = _coconut_match_temp_0[1]  #246 (line in Coconut source)
            _coconut_case_match_check_0 = True  #246 (line in Coconut source)
    if _coconut_case_match_check_0:  #246 (line in Coconut source)
        x = _coconut_match_set_name_x  #246 (line in Coconut source)
        rest = _coconut_match_set_name_rest  #246 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #246 (line in Coconut source)
        assert x == 1, TYPE_CHECKING or _coconut_assert_msg('x == 1', 'x', x)  #247 (line in Coconut source)
        assert run(rest) == [2, 3]  #248 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #249 (line in Coconut source)
        assert False  #250 (line in Coconut source)
    assert isinstance(runMachine(echo), Await)  #251 (line in Coconut source)
    assert run(encased(Yield(1, stopped))) == [1,]  #252 (line in Coconut source)
    assert run(starve(construct((bind)((alt)(await_, pure(9)), yield_)), source([1,]))) == [  #253 (line in Coconut source)
        9, 1]  #254 (line in Coconut source)
    assert run(plug(echo)) == []  #256 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_types)  #240 (line in Coconut source)


def test_processes() -> None:  #259 (line in Coconut source)
    xs = source([1, 2, 3, 4, 5])  #260 (line in Coconut source)
    cases = [  #261 (line in Coconut source)
        (echo, [1, 2, 3, 4, 5]),  #262 (line in Coconut source)
        (mapping(_coconut_partial((_coconut.operator.mul), 2)), [2, 4, 6, 8, 10]),  #263 (line in Coconut source)
        (filtered(even), [2, 4]),  #264 (line in Coconut source)
        (taking(2), [1, 2]),  #265 (line in Coconut source)
        (taking(0), []),  #266 (line in Coconut source)
        (dropping(3), [4, 5]),  #267 (line in Coconut source)
        (dropping(9), []),  #268 (line in Coconut source)
        (takingWhile(_coconut_partial((_coconut.operator.gt), 3)), [1, 2]),  #269 (line in Coconut source)
        (droppingWhile(_coconut_partial((_coconut.operator.gt), 3)), [3, 4, 5]),  #270 (line in Coconut source)
        (buffered(2), [[1, 2], [3, 4], [5,]]),  #271 (line in Coconut source)
        (prepended([8, 9]), [8, 9, 1, 2, 3, 4, 5]),  #272 (line in Coconut source)
        (scan((_coconut.operator.add), 0), [0, 1, 3, 6, 10, 15]),  #273 (line in Coconut source)
        (scan1((_coconut.operator.add)), [1, 3, 6, 10, 15]),  #274 (line in Coconut source)
        (fold((_coconut.operator.add), 0), [15,]),  #275 (line in Coconut source)
        (fold1((_coconut.operator.mul)), [120,]),  #276 (line in Coconut source)
        (final, [5,]),  #277 (line in Coconut source)
        (finalOr(0), [5,]),  #278 (line in Coconut source)
        (largest, [5,]),  #279 (line in Coconut source)
        (smallest, [1,]),  #280 (line in Coconut source)
        (intersperse(0), [1, 0, 2, 0, 3, 0, 4, 0, 5]),  #281 (line in Coconut source)
        (showing, ["1", "2", "3", "4", "5"]),  #282 (line in Coconut source)
        (supply([0, 0], buffered(3)), [[0, 0, 1], [2, 3, 4], [5,]]),  #283 (line in Coconut source)
        (auto(_coconut_partial((_coconut.operator.add), 1)), [2, 3, 4, 5, 6]), (  #284 (line in Coconut source)
            process(lambda f, x: f(x), Await(_coconut_base_compose(source, ((lambda m: m), 0, False)), (lambda x: [x, x]), stopped)),  #286 (line in Coconut source)
            [1, 1])]  #287 (line in Coconut source)
    assert [run((_coconut_op_U7e_U3e)(xs, p)) for p, _ in cases] == [expected for _, expected in cases]  #290 (line in Coconut source)
    assert run((_coconut_op_U7e_U3e)(source([]), finalOr(0))) == [0,]  #291 (line in Coconut source)
    assert run((_coconut_op_U7e_U3e)(source([]), final)) == []  #292 (line in Coconut source)
    assert run((_coconut_op_U7e_U3e)(source(["ab", "", "c"]), asParts)) == ["a", "b", "c"]  #293 (line in Coconut source)
    assert run((_coconut_op_U7e_U3e)(source([Just(1), nothing, Just(2)]), takingJusts)) == [1,]  #294 (line in Coconut source)
    assert run((_coconut_op_U7e_U3e)(source(["1", "2", "x", "3"]), reading(int))) == [1, 2]  #295 (line in Coconut source)
    assert run((_coconut_op_U7e_U3e)(source("ab"), scanMap(lambda x: [x,])))[1:] == [["a",], ["a", "b"]]  #296 (line in Coconut source)
    assert run(strippingPrefix(source([1, 2]), xs)) == [3, 4, 5]  #297 (line in Coconut source)
    assert run(strippingPrefix(source([1, 3]), xs)) == []  #298 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_processes)  #259 (line in Coconut source)


def test_effects() -> None:  #301 (line in Coconut source)
    @do  #302 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"IO": lambda: not TYPE_CHECKING and IO, "T": lambda: not TYPE_CHECKING and T})  #303 (line in Coconut source)
    async def program() -> IO[T.Any]:  #303 (line in Coconut source)
        seen = await newIORef([])  #304 (line in Coconut source)

        @_coconut_tco  #306 (line in Coconut source)
        def note(x: T.Any) -> IO[T.Any]:  #306 (line in Coconut source)
            return _coconut_tail_call_of(fmap)(  #306 (line in Coconut source)
                lambda _: x * 10, modifyIORef(seen, (_coconut_complex_partial(_coconut.operator.add, {1: [x,]}, 2, ()))))  #307 (line in Coconut source)

        if not TYPE_CHECKING: _coconut_lazy_annotate_def(note, None, lambda: {"T": lambda: T, "IO": lambda: IO})  #306 (line in Coconut source)


        out = await runT((_coconut_op_U7e_U3e)((_coconut_op_U7e_U3e)(source([1, 2, 3]), autoM(note)), taking(2)))  #310 (line in Coconut source)
        await runT_((_coconut_op_U7e_U3e)(source([4,]), autoT(Kleisli(note))))  #311 (line in Coconut source)
        more = await runT((_coconut_op_U7e_U3e)(source([note(5),]), sequencing))  #312 (line in Coconut source)
        sunk = await runT((_coconut_op_U7e_U3e)(  #313 (line in Coconut source)
            source([6, 7]),  #314 (line in Coconut source)
            sinkPart_(lambda x: (-x, x), (_coconut_op_U7e_U3e)(autoM(note), filtered(const(False))))))  #315 (line in Coconut source)
        return pure((out, more, sunk, await readIORef(seen)))  #317 (line in Coconut source)


    assert unIO(program()) == ([10, 20], [50,], [-6, -7], [1, 2, 4, 5, 6, 7])  #319 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_effects)  #301 (line in Coconut source)


def test_sources() -> None:  #322 (line in Coconut source)
    first_four: T.Any = lambda m: run((_coconut_op_U3c_U7e)(taking(4), m))  #323 (line in Coconut source)
    assert first_four(repeated("x")) == ["x",] * 4  #324 (line in Coconut source)
    assert first_four(cycled([1, 2, 3])) == [1, 2, 3, 1]  #325 (line in Coconut source)
    assert first_four(iterated(_coconut_partial((_coconut.operator.mul), 2), 1)) == [1, 2, 4, 8]  #326 (line in Coconut source)
    assert first_four(replicated(2, "x")) == ["x", "x"]  #327 (line in Coconut source)
    assert first_four(enumerateFromTo("a", "c")) == ["a", "b", "c"]  #328 (line in Coconut source)
    assert first_four(unfold((lambda n: Just((n, n + 1)) if n < 3 else nothing), 0)) == [  #329 (line in Coconut source)
        0, 1, 2]  #330 (line in Coconut source)
    assert run(cap(taking(1), source("ab"))) == ["a",]  #332 (line in Coconut source)
    countdown: T.Any = unfoldT((lambda n: IO(lambda: Just((n, n - 1)) if n else nothing)), 3)  #333 (line in Coconut source)
    assert unIO(runT(countdown)) == [3, 2, 1]  #334 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_sources)  #322 (line in Coconut source)


def test_a_source_can_be_run_again() -> None:  #337 (line in Coconut source)
    once = source(iter([1, 2, 3]))  #338 (line in Coconut source)
    assert run(once) == [1, 2, 3]  #339 (line in Coconut source)
    assert run(once) == [1, 2, 3]  #340 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_a_source_can_be_run_again)  #337 (line in Coconut source)


def test_tees() -> None:  #343 (line in Coconut source)
    abc = source("abc")  #344 (line in Coconut source)
    ns = source([1, 2])  #345 (line in Coconut source)
    assert run(capT(abc, ns, zipping)) == [("a", 1), ("b", 2)]  #346 (line in Coconut source)
    assert run(capT(ns, ns, zipWith((_coconut.operator.add)))) == [2, 4]  #347 (line in Coconut source)
    assert run((_coconut_op_U7e_U3e)(abc, capL(ns, zipping))) == [(1, "a"), (2, "b")]  #348 (line in Coconut source)
    assert run((_coconut_op_U7e_U3e)(abc, capR(ns, zipping))) == [("a", 1), ("b", 2)]  #349 (line in Coconut source)
    assert run(teeT(zipping, abc, ns)) == [("a", 1), ("b", 2)]  #350 (line in Coconut source)
    doubled = mapping(_coconut_partial((_coconut.operator.mul), 2))  #351 (line in Coconut source)
    assert run(capT(ns, ns, addL(doubled, addR(dropping(1), zipping)))) == [(2, 2),]  #352 (line in Coconut source)
    assert run(capT(ns, abc, tee(doubled, echo, zipping))) == [(2, "a"), (4, "b")]  #353 (line in Coconut source)

    alternating = repeatedly(  #355 (line in Coconut source)
        (bind)((bind)((bind)(awaits(L), yield_), (lambda _: awaits(R))), yield_))  #356 (line in Coconut source)
    assert run(capT(abc, ns, alternating)) == ["a", 1, "b", 2, "c"]  #358 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_tees)  #343 (line in Coconut source)


def test_wyes() -> None:  #361 (line in Coconut source)
    abc = source("abc")  #362 (line in Coconut source)
    ns = source([1, 2])  #363 (line in Coconut source)
    either_one = repeatedly((bind)(awaits(Z), yield_))  #364 (line in Coconut source)
    lefts = [Left("a"), Left("b"), Left("c")]  #365 (line in Coconut source)
    assert run(capWye(abc, ns, either_one)) == [*lefts, Right(1), Right(2)]  #366 (line in Coconut source)
    assert run((_coconut_op_U7e_U3e)(ns, capX(abc, either_one))) == [*lefts, Right(1), Right(2)]  #367 (line in Coconut source)
    assert run((_coconut_op_U7e_U3e)(abc, capY(ns, either_one))) == [Right(1), Right(2), *lefts]  #368 (line in Coconut source)
    in_turn = repeatedly((bind)((bind)((bind)(awaits(X), yield_), (lambda _: awaits(Y))), yield_))  #369 (line in Coconut source)
    assert run(capWye(abc, ns, in_turn)) == ["a", 1, "b", 2, "c"]  #370 (line in Coconut source)
    assert run(capWye(ns, ns, addX(mapping(_coconut_partial((_coconut.operator.mul), 2)), addY(taking(1), either_one)))) == [  #371 (line in Coconut source)
        Left(2), Left(4), Right(1)]  #372 (line in Coconut source)
    assert run(capWye(abc, stopped, wye(taking(1), echo, either_one))) == [Left("a"),]  #374 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_wyes)  #361 (line in Coconut source)


def test_stack() -> None:  #377 (line in Coconut source)
    @do  #378 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"PlanT": lambda: not TYPE_CHECKING and PlanT, "T": lambda: not TYPE_CHECKING and T, "Unit": lambda: not TYPE_CHECKING and Unit})  #379 (line in Coconut source)
    async def twice() -> PlanT[T.Any, T.Any, Unit]:  #379 (line in Coconut source)
        x = await pop  #380 (line in Coconut source)
        await push(x)  #381 (line in Coconut source)
        y = await peek  #382 (line in Coconut source)
        z = await pop  #383 (line in Coconut source)
        return yield_((x, y, z))  #384 (line in Coconut source)


    assert run(stack(source([1, 2]), repeatedly(twice()))) == [(1, 1, 1), (2, 2, 2)]  #386 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_stack)  #377 (line in Coconut source)


def test_mealy() -> None:  #389 (line in Coconut source)
    counted = unfoldMealy(lambda n, x: ((n, x), n + 1), 0)  #390 (line in Coconut source)
    total = unfoldMealy(lambda n, x: (n + x, n + x), 0)  #391 (line in Coconut source)
    through: T.Any = lambda m, xs: run((_coconut_op_U7e_U3e)(source(xs), auto(m)))  #392 (line in Coconut source)
    assert through(counted, "ab") == [(0, "a"), (1, "b")]  #393 (line in Coconut source)
    assert through(fmap(_coconut_partial((_coconut.operator.mul), 2), total), [1, 2, 3]) == [2, 6, 12]  #394 (line in Coconut source)
    assert through(dimap(len, str, total), ["a", "bc"]) == ["1", "3"]  #395 (line in Coconut source)
    assert through((andThen)(total, total), [1, 2, 3]) == [1, 4, 10]  #396 (line in Coconut source)
    assert through((andThen)(total, str), [1, 2]) == ["1", "3"]  #397 (line in Coconut source)
    assert through(first(total), [(1, "a"), (2, "b")]) == [(1, "a"), (3, "b")]  #398 (line in Coconut source)
    assert through(left(total), [Left(1), Right("x"), Left(2)]) == [  #399 (line in Coconut source)
        Left(1), Right("x"), Left(3)]  #400 (line in Coconut source)
    assert through((ap)(fmap(lambda x: lambda y: (x, y), total), counted), [5,]) == [(5, (0, 5)),]  #402 (line in Coconut source)
    assert through(logMealy, ["a", "b", "c"]) == ["a", "ab", "abc"]  #403 (line in Coconut source)
    assert driveMealy(total, [1, 2], 3)[0] == 6  #404 (line in Coconut source)
    # bind's machine has had all of the inputs so far
    assert through((bind)(total, (lambda n: fmap(lambda x: (n, x), total))), [1, 2, 3]) == [  #406 (line in Coconut source)
        (1, 1), (3, 3), (6, 6)]  #407 (line in Coconut source)
    assert through(Mealy.__pure__(1), "ab") == [1, 1]  #409 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_mealy)  #389 (line in Coconut source)


def test_moore() -> None:  #412 (line in Coconut source)
    total = unfoldMoore(lambda n: (n, _coconut_partial((_coconut.operator.add), n)), 0)  #413 (line in Coconut source)
    through: T.Any = lambda m, xs: run((_coconut_op_U7e_U3e)(source(xs), auto(m)))  #414 (line in Coconut source)
    assert through(total, [1, 2, 3]) == [0, 1, 3, 6]  #415 (line in Coconut source)
    assert extract(total) == 0  #416 (line in Coconut source)
    assert through(extend((lambda m: m.step(10).value), total), [1, 2]) == [10, 11, 13]  #417 (line in Coconut source)
    assert through(fmap(str, total), [1,]) == ["0", "1"]  #418 (line in Coconut source)
    assert through(dimap(len, _coconut_partial((_coconut.operator.mul), 2), total), ["abc",]) == [0, 6]  #419 (line in Coconut source)
    assert through((ap)(fmap(lambda x: lambda y: (x, y), total), total), [1,]) == [(0, 0), (1, 1)]  #420 (line in Coconut source)
    assert through((bind)(total, (lambda n: fmap(lambda x: (n, x), total))), [1, 2]) == [  #421 (line in Coconut source)
        (0, 0), (1, 1), (3, 3)]  #422 (line in Coconut source)
    assert through(logMoore, ["a", "b"])[1:] == ["a", "ab"]  #424 (line in Coconut source)
    assert through(Moore.__pure__(1), "ab") == [1, 1, 1]  #425 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_moore)  #412 (line in Coconut source)


def test_transformed_machines() -> None:  #428 (line in Coconut source)
    @do  #429 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"IO": lambda: not TYPE_CHECKING and IO, "T": lambda: not TYPE_CHECKING and T})  #430 (line in Coconut source)
    async def program() -> IO[T.Any]:  #430 (line in Coconut source)
        seen = await newIORef([])  #431 (line in Coconut source)

        @_coconut_tco  #433 (line in Coconut source)
        def note(x: T.Any) -> IO[T.Any]:  #433 (line in Coconut source)
            return _coconut_tail_call_of(fmap)(  #433 (line in Coconut source)
                lambda _: x * 10, modifyIORef(seen, (_coconut_complex_partial(_coconut.operator.add, {1: [x,]}, 2, ()))))  #434 (line in Coconut source)

        if not TYPE_CHECKING: _coconut_lazy_annotate_def(note, None, lambda: {"T": lambda: T, "IO": lambda: IO})  #433 (line in Coconut source)


        through: T.Any = lambda m, xs: runT((_coconut_op_U7e_U3e)(source(xs), autoT(m)))  #437 (line in Coconut source)
        noted = await through(arrM(note), [1, 2])  #438 (line in Coconut source)
        then = await through((andThen)(arrM(note), arrPure(str)), [3,])  #439 (line in Coconut source)
        total = await through(upgrade(unfoldMealy(lambda n, x: (n + x, n + x), 0)), [1, 2])  #440 (line in Coconut source)
        scanned = await through(scanMealyT((_coconut.operator.add), 0), [1, 2, 3])  #441 (line in Coconut source)
        scanned_m = await through(scanMealyTM(lambda x, y: note(x + y), 0), [1, 2])  #442 (line in Coconut source)
        applied = await through(  #443 (line in Coconut source)
            (ap)(fmap(lambda x: lambda y: (x, y), arrM(note)), MealyT.__pure__(0)), [4,])  #444 (line in Coconut source)
        moore = unfoldMooreT((lambda n: fmap(lambda x: (x, _coconut_partial((_coconut.operator.add), n)), note(n))), 0)  #446 (line in Coconut source)
        states = await through(moore, [1, 2])  #447 (line in Coconut source)
        firsts = await through(  #448 (line in Coconut source)
            firstM(note, MooreT.upgrade(unfoldMoore(lambda n: (n, _coconut_partial((_coconut.operator.add), n)), 0))), [5,])  #449 (line in Coconut source)
        seconds = await through(  #451 (line in Coconut source)
            secondM(note, MooreT.upgrade(unfoldMoore(lambda n: (n, _coconut_partial((_coconut.operator.add), n)), 0))), [6,])  #452 (line in Coconut source)
        return pure((  #454 (line in Coconut source)
                noted,  #456 (line in Coconut source)
                then,  #457 (line in Coconut source)
                total,  #458 (line in Coconut source)
                scanned,  #459 (line in Coconut source)
                scanned_m,  #460 (line in Coconut source)
                applied,  #461 (line in Coconut source)
                states,  #462 (line in Coconut source)
                firsts,  #463 (line in Coconut source)
                seconds,  #464 (line in Coconut source)
                await readIORef(seen)))  #465 (line in Coconut source)


    assert unIO(program()) == (  #469 (line in Coconut source)
        [10, 20],  #470 (line in Coconut source)
        ["30",],  #471 (line in Coconut source)
        [1, 3],  #472 (line in Coconut source)
        [0, 1, 3],  #473 (line in Coconut source)
        [0, 10],  #474 (line in Coconut source)
        [(40, 0),],  #475 (line in Coconut source)
        [0, 10, 30],  #476 (line in Coconut source)
        [0, 50],  #477 (line in Coconut source)
        [0, 60],  #478 (line in Coconut source)
        [1, 2, 3, 1, 12, 4, 0, 1, 3, 5, 0, 6])  #479 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_transformed_machines)  #428 (line in Coconut source)


def test_couple() -> None:  #483 (line in Coconut source)
    ticking = unfoldMooreT((lambda n: Right((n, lambda _: n + 1))), 0)  #484 (line in Coconut source)
    until_three = arrM(lambda n: Left("done") if n == 3 else Right(()))  #485 (line in Coconut source)
    assert couple(ticking, until_three) == Left("done")  #486 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_couple)  #483 (line in Coconut source)


def test_pipe() -> None:  #489 (line in Coconut source)
    @do  #490 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"int": lambda: not TYPE_CHECKING and int, "PlanT": lambda: not TYPE_CHECKING and PlanT, "T": lambda: not TYPE_CHECKING and T})  #491 (line in Coconut source)
    async def server(x: int) -> PlanT[T.Any, T.Any, T.Any]:  #491 (line in Coconut source)
        await liftIO(IO(lambda: None))  #492 (line in Coconut source)
        y = await Pipe.respond(x * 2)  #493 (line in Coconut source)
        return server(y)  #494 (line in Coconut source)


    @do  #496 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"int": lambda: not TYPE_CHECKING and int, "PlanT": lambda: not TYPE_CHECKING and PlanT, "T": lambda: not TYPE_CHECKING and T})  #497 (line in Coconut source)
    async def client(n: int) -> PlanT[T.Any, T.Any, T.Any]:  #497 (line in Coconut source)
        x = await Pipe.request(n)  #498 (line in Coconut source)
        await yield_(x)  #499 (line in Coconut source)
        return stop if x > 10 else client(x + 1)  #500 (line in Coconut source)


    effect = Pipe.pullFrom(lambda n: construct(server(n)), construct(client(1)))  #502 (line in Coconut source)
    assert unIO(Pipe.runEffect(effect)) == [2, 6, 14]  #503 (line in Coconut source)
    passed = Pipe.composePull(  #504 (line in Coconut source)
        Pipe.composePull(lambda n: construct(server(n)), Pipe.pull), lambda n: construct(client(n)))  #505 (line in Coconut source)
    assert unIO(Pipe.runEffect(passed(1))) == [2, 6, 14]  #507 (line in Coconut source)
    assert _coconut.isinstance(  #508 (line in Coconut source)
        raised(lambda: run((Pipe._closed)(construct(Pipe.request(1))))), TypeError)  #509 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_pipe)  #489 (line in Coconut source)


def test_fanout() -> None:  #513 (line in Coconut source)
    ns = source([1, 2, 3])  #514 (line in Coconut source)
    listed: T.Any = lambda p: (_coconut_op_U7e_U3e)(p, mapping(lambda x: [x,]))  #515 (line in Coconut source)
    assert run((_coconut_op_U7e_U3e)(ns, fanout([listed(echo), listed(filtered(even))]))) == [[1,]  #516 (line in Coconut source)
        , [2, 2], [3,]]  #517 (line in Coconut source)
    assert run((_coconut_op_U7e_U3e)(ns, fanout([listed(filtered(even)),]))) == [[2,],]  #519 (line in Coconut source)
    assert run((_coconut_op_U7e_U3e)(ns, fanoutSteps([listed(filtered(even)),])))[-1:] != [[3,],]  #520 (line in Coconut source)
    assert run((_coconut_op_U7e_U3e)(ns, fanout([listed(taking(1)), listed(final)]))) == [[1,], [3,]]  #521 (line in Coconut source)
    assert run((_coconut_op_U7e_U3e)(ns, fanout([]))) == []  #522 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_fanout)  #513 (line in Coconut source)


def test_group() -> None:  #525 (line in Coconut source)
    xs = source([1, 1, 2, 2, 2, 3])  #526 (line in Coconut source)
    counted = fold(lambda n, _: n + 1, 0)  #527 (line in Coconut source)
    assert run((_coconut_op_U7e_U3e)(xs, groupingOn((_coconut.operator.eq), counted))) == [2, 3, 1]  #528 (line in Coconut source)
    assert run((_coconut_op_U7e_U3e)(xs, groupingOn((_coconut.operator.eq), taking(1)))) == [1, 2, 3]  #529 (line in Coconut source)
    assert run((_coconut_op_U7e_U3e)(source([]), groupingOn((_coconut.operator.eq), final))) == []  #530 (line in Coconut source)
    assert run((_coconut_op_U7e_U3e)(source([1, 2]), taggedBy((_coconut.operator.eq)))) == [Right(1), Left(()), Right(2)]  #531 (line in Coconut source)
    assert run((_coconut_op_U7e_U3e)(xs, awaitUntil(_coconut_partial((_coconut.operator.eq), 2), lambda x: prepended([x,])))) == [2, 2, 2, 3]  #532 (line in Coconut source)
    assert run((_coconut_op_U7e_U3e)(source(range(5)), General.groupingN(2, lambda n: mapping(lambda x: (n, x))))) == [  #533 (line in Coconut source)
        (0, 0), (0, 1), (1, 2), (1, 3), (2, 4)]  #534 (line in Coconut source)
    assert run((_coconut_op_U7e_U3e)(source(range(4)), General.taggedCount(2))) == [  #536 (line in Coconut source)
        Right(0), Right(1), Left(1), Right(2), Right(3)]  #537 (line in Coconut source)
    changed: T.Any = lambda x, y: nothing if x == y else Just(y)  #539 (line in Coconut source)
    assert run((_coconut_op_U7e_U3e)(xs, General.groupingOn(1, changed, lambda i: fold(lambda n, _: (i, n[1] + 1), (i, 0))))) == [  #540 (line in Coconut source)
        (1, 2), (2, 3), (3, 1)]  #541 (line in Coconut source)
    assert unIO(runT((_coconut_op_U7e_U3e)((_coconut_op_U7e_U3e)(xs, General.taggedOnM(lambda x, y: IO(lambda: changed(x, y)))), filtered(_coconut_complex_partial(isinstance, {1: Left}, 2, ()))))) == [  #543 (line in Coconut source)
        Left(2), Left(3)]  #544 (line in Coconut source)
    assert unIO(runT((_coconut_op_U7e_U3e)(source([1, 2]), General.taggedM(lambda x: IO(lambda: Just(0) if x > 1 else nothing))))) == [  #546 (line in Coconut source)
        Right(1), Left(0), Right(2)]  #547 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_group)  #525 (line in Coconut source)


def test_lift() -> None:  #551 (line in Coconut source)
    @do  #552 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"PlanT": lambda: not TYPE_CHECKING and PlanT, "T": lambda: not TYPE_CHECKING and T, "Unit": lambda: not TYPE_CHECKING and Unit})  #553 (line in Coconut source)
    async def adding() -> PlanT[T.Any, T.Any, Unit]:  #553 (line in Coconut source)
        x = await await_  #554 (line in Coconut source)
        await lift(modify(_coconut_partial((_coconut.operator.add), x)))  #555 (line in Coconut source)
        n = await lift(get)  #556 (line in Coconut source)
        return yield_(n)  #557 (line in Coconut source)


    m = (_coconut_op_U7e_U3e)(source([1, 2, 3]), repeatedly(adding()))  #559 (line in Coconut source)
    assert unIO(runT(execStateM(10, m))) == [11, 13, 16]  #560 (line in Coconut source)
    assert unIO(runStateT(runT(m), 0)) == ([1, 3, 6], 6)  #561 (line in Coconut source)

    asked = construct((bind)(lift(asks(_coconut_partial((_coconut.operator.add), 1))), yield_))  #563 (line in Coconut source)
    assert unIO(runT(runReaderM(1, asked))) == [2,]  #564 (line in Coconut source)
    assert unIO(runReaderT(runT(asked), 5)) == [6,]  #565 (line in Coconut source)

    failing = construct((bind)(yield_(1), (lambda _: lift(throwError("bad")))))  #567 (line in Coconut source)
    assert unIO(runExceptT(runT(failing))) == Left("bad")  #568 (line in Coconut source)
    assert unIO(runExceptT(runT(catchExcept(failing, lambda e: source([e,]))))) == Right(  #569 (line in Coconut source)
        [1, "bad"])  #570 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_lift)  #551 (line in Coconut source)


def test_runner() -> None:  #574 (line in Coconut source)
    ns = source([1, 2, 3])  #575 (line in Coconut source)
    assert unIO(foldrT(lambda x, acc: [x, *acc], [], ns)) == [1, 2, 3]  #576 (line in Coconut source)
    assert unIO(foldMapT(lambda x: [x,], ns)) == [1, 2, 3]  #577 (line in Coconut source)
    assert unIO(foldT(source(["a", "b"]))) == "ab"  #578 (line in Coconut source)
    assert unIO(runT1(source(count()))) == Just(0)  #579 (line in Coconut source)
    assert unIO(runT1(stopped)) == nothing  #580 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_runner)  #574 (line in Coconut source)


def test_long_machines() -> None:  #583 (line in Coconut source)
    n = 20000  #584 (line in Coconut source)
    assert run((_coconut_op_U7e_U3e)(source(range(n)), filtered(lambda x: x == n - 1))) == [n - 1,]  #585 (line in Coconut source)
    assert run((_coconut_op_U7e_U3e)(source(range(n)), fold((_coconut.operator.add), 0))) == [sum(range(n)),]  #586 (line in Coconut source)
    assert unIO(runT((_coconut_op_U7e_U3e)((_coconut_op_U7e_U3e)(source(range(n)), autoM(lambda x: IO(lambda: x))), fold((_coconut.operator.add), 0)))) == [  #587 (line in Coconut source)
        sum(range(n)),]  #588 (line in Coconut source)
    assert len(run(capT(source(range(n)), source(range(n)), zipping))) == n  #590 (line in Coconut source)
    assert run((_coconut_op_U7e_U3e)((_coconut_op_U7e_U3e)(source(range(n)), groupingOn((_coconut.operator.eq), final)), final)) == [n - 1,]  #591 (line in Coconut source)
    assert run((_coconut_op_U7e_U3e)((_coconut_op_U7e_U3e)(source(range(n)), auto(unfoldMealy((lambda s, x: (s + x, s + x)), 0))), final)) == [  #592 (line in Coconut source)
        sum(range(n)),]  #593 (line in Coconut source)
    assert run(fit(ident, source([1,]))) == [1,]  #595 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_long_machines)  #583 (line in Coconut source)
