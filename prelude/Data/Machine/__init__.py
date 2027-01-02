#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x31e3a0f6

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../prelude-source/Data/Machine/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Machine: networked stream transducers (the machines package).

A machine is a program that asks for inputs and gives outputs, one step at a
time. ~> connects a source, or any other machine, to a process, and nothing
is computed until something later needs it:

    from prelude.Data.Machine import *
    from prelude.Data.Machine import operator ~>

    run(source(count()) ~> filtered(even) ~> mapping(x => x ** 2) ~> taking(3)) == [0, 4, 16]

Machines come from plans, which are Monads with await_ and yield_:

    @do
    async def pairs() -> PlanT[T.Any, T.Any, Unit]:
        x = await await_
        y = await await_
        return yield_((x, y))

    run(source("abcd") ~> repeatedly(pairs())) == [("a", "b"), ("c", "d")]

If a machine's plan has effects (from lift and liftIO), runT(m) and runT_(m)
are the actions that run it. A Tee has two inputs, and a Wye does too, and can
wait for whichever comes first. A Mealy or a Moore is a process that's a
state machine: auto(m) makes a machine of it. Fanout, Group, Lift, Pipe,
Runner, and Stack are modules to import by themselves, and so are Is, Mealy,
Moore, Plan, Process, Source, Tee, and Wye for the types that have their names
(from prelude.Data.Machine.Mealy import Mealy).
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev144', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__))))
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
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-2])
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
    from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, count, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, fmap, starmap, reiterable, groupsof, memoize, zip_longest, override, flatten, ident, call, safe_call, flip, const, lift, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, py_isinstance, py_issubclass, MatchError, CoconutWarning, MYPY, enumerate, filter, isinstance, issubclass, map, max, min, reversed, zip, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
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



from prelude.Data.Machine.Is import Refl  #32 (line in Coconut source)
from prelude.Data.Machine.Mealy import driveMealy  #35 (line in Coconut source)
from prelude.Data.Machine.Mealy import unfoldMealy  #35 (line in Coconut source)
from prelude.Data.Machine.Mealy import logMealy  #35 (line in Coconut source)
from prelude.Data.Machine.Moore import unfoldMoore  #40 (line in Coconut source)
from prelude.Data.Machine.Moore import logMoore  #40 (line in Coconut source)
from prelude.Data.Machine.Plan import repeatedly  #44 (line in Coconut source)
from prelude.Data.Machine.Plan import PlanT  #44 (line in Coconut source)
from prelude.Data.Machine.Plan import yield_  #44 (line in Coconut source)
from prelude.Data.Machine.Plan import maybeYield  #44 (line in Coconut source)
from prelude.Data.Machine.Plan import await_  #44 (line in Coconut source)
from prelude.Data.Machine.Plan import awaits  #44 (line in Coconut source)
from prelude.Data.Machine.Plan import stop  #44 (line in Coconut source)
from prelude.Data.Machine.Plan import exhaust  #44 (line in Coconut source)
from prelude.Data.Machine.Plan import runPlan  #44 (line in Coconut source)
from prelude.Data.Machine.Plan import construct  #44 (line in Coconut source)
from prelude.Data.Machine.Plan import unfoldPlan  #44 (line in Coconut source)
from prelude.Data.Machine.Plan import before  #44 (line in Coconut source)
from prelude.Data.Machine.Plan import preplan  #44 (line in Coconut source)
from prelude.Data.Machine.Plan import deconstruct  #44 (line in Coconut source)
from prelude.Data.Machine.Process import feedTo  #60 (line in Coconut source)
from prelude.Data.Machine.Process import feedFrom  #60 (line in Coconut source)
from prelude.Data.Machine.Process import supply  #60 (line in Coconut source)
from prelude.Data.Machine.Process import process  #60 (line in Coconut source)
from prelude.Data.Machine.Process import echo  #60 (line in Coconut source)
from prelude.Data.Machine.Process import mapping  #60 (line in Coconut source)
from prelude.Data.Machine.Process import autoM  #60 (line in Coconut source)
from prelude.Data.Machine.Process import traversing  #60 (line in Coconut source)
from prelude.Data.Machine.Process import sequencing  #60 (line in Coconut source)
from prelude.Data.Machine.Process import filtered  #60 (line in Coconut source)
from prelude.Data.Machine.Process import taking  #60 (line in Coconut source)
from prelude.Data.Machine.Process import dropping  #60 (line in Coconut source)
from prelude.Data.Machine.Process import takingWhile  #60 (line in Coconut source)
from prelude.Data.Machine.Process import droppingWhile  #60 (line in Coconut source)
from prelude.Data.Machine.Process import takingJusts  #60 (line in Coconut source)
from prelude.Data.Machine.Process import buffered  #60 (line in Coconut source)
from prelude.Data.Machine.Process import prepended  #60 (line in Coconut source)
from prelude.Data.Machine.Process import asParts  #60 (line in Coconut source)
from prelude.Data.Machine.Process import flattened  #60 (line in Coconut source)
from prelude.Data.Machine.Process import sinkPart_  #60 (line in Coconut source)
from prelude.Data.Machine.Process import scan  #60 (line in Coconut source)
from prelude.Data.Machine.Process import scan1  #60 (line in Coconut source)
from prelude.Data.Machine.Process import scanMap  #60 (line in Coconut source)
from prelude.Data.Machine.Process import fold  #60 (line in Coconut source)
from prelude.Data.Machine.Process import fold1  #60 (line in Coconut source)
from prelude.Data.Machine.Process import final  #60 (line in Coconut source)
from prelude.Data.Machine.Process import finalOr  #60 (line in Coconut source)
from prelude.Data.Machine.Process import largest  #60 (line in Coconut source)
from prelude.Data.Machine.Process import smallest  #60 (line in Coconut source)
from prelude.Data.Machine.Process import intersperse  #60 (line in Coconut source)
from prelude.Data.Machine.Process import reading  #60 (line in Coconut source)
from prelude.Data.Machine.Process import showing  #60 (line in Coconut source)
from prelude.Data.Machine.Process import strippingPrefix  #60 (line in Coconut source)
from prelude.Data.Machine.Process import auto  #60 (line in Coconut source)
from prelude.Data.Machine.Process import autoT  #60 (line in Coconut source)
from prelude.Data.Machine.Process import ProcessT  #60 (line in Coconut source)
from prelude.Data.Machine.Process import _coconut_op_U7e_U3e  #98 (line in Coconut source)
from prelude.Data.Machine.Process import _coconut_op_U3c_U7e  #98 (line in Coconut source)
from prelude.Data.Machine.Source import source  #99 (line in Coconut source)
from prelude.Data.Machine.Source import repeated  #99 (line in Coconut source)
from prelude.Data.Machine.Source import cycled  #99 (line in Coconut source)
from prelude.Data.Machine.Source import cap  #99 (line in Coconut source)
from prelude.Data.Machine.Source import plug  #99 (line in Coconut source)
from prelude.Data.Machine.Source import iterated  #99 (line in Coconut source)
from prelude.Data.Machine.Source import replicated  #99 (line in Coconut source)
from prelude.Data.Machine.Source import enumerateFromTo  #99 (line in Coconut source)
from prelude.Data.Machine.Source import unfold  #99 (line in Coconut source)
from prelude.Data.Machine.Source import unfoldT  #99 (line in Coconut source)
from prelude.Data.Machine.Source import SourceT  #99 (line in Coconut source)
from prelude.Data.Machine.Tee import T_  #112 (line in Coconut source)
from prelude.Data.Machine.Tee import L  #112 (line in Coconut source)
from prelude.Data.Machine.Tee import R  #112 (line in Coconut source)
from prelude.Data.Machine.Tee import tee  #112 (line in Coconut source)
from prelude.Data.Machine.Tee import teeT  #112 (line in Coconut source)
from prelude.Data.Machine.Tee import addL  #112 (line in Coconut source)
from prelude.Data.Machine.Tee import addR  #112 (line in Coconut source)
from prelude.Data.Machine.Tee import capL  #112 (line in Coconut source)
from prelude.Data.Machine.Tee import capR  #112 (line in Coconut source)
from prelude.Data.Machine.Tee import capT  #112 (line in Coconut source)
from prelude.Data.Machine.Tee import zipWithT  #112 (line in Coconut source)
from prelude.Data.Machine.Tee import zipWith  #112 (line in Coconut source)
from prelude.Data.Machine.Tee import zipping  #112 (line in Coconut source)
from prelude.Data.Machine.Tee import TeeT  #112 (line in Coconut source)
from prelude.Data.Machine.Type import MachineT  #128 (line in Coconut source)
from prelude.Data.Machine.Type import runMachineT  #128 (line in Coconut source)
from prelude.Data.Machine.Type import runMachine  #128 (line in Coconut source)
from prelude.Data.Machine.Type import foldlT  #128 (line in Coconut source)
from prelude.Data.Machine.Type import runT_  #128 (line in Coconut source)
from prelude.Data.Machine.Type import runT  #128 (line in Coconut source)
from prelude.Data.Machine.Type import run  #128 (line in Coconut source)
from prelude.Data.Machine.Type import encased  #128 (line in Coconut source)
from prelude.Data.Machine.Type import stopped  #128 (line in Coconut source)
from prelude.Data.Machine.Type import stepMachine  #128 (line in Coconut source)
from prelude.Data.Machine.Type import pass_  #128 (line in Coconut source)
from prelude.Data.Machine.Type import starve  #128 (line in Coconut source)
from prelude.Data.Machine.Type import fit  #128 (line in Coconut source)
from prelude.Data.Machine.Type import fitM  #128 (line in Coconut source)
from prelude.Data.Machine.Type import tagDone  #128 (line in Coconut source)
from prelude.Data.Machine.Type import finishWith  #128 (line in Coconut source)
from prelude.Data.Machine.Type import Machine  #128 (line in Coconut source)
from prelude.Data.Machine.Type import Stop  #128 (line in Coconut source)
from prelude.Data.Machine.Type import Yield  #128 (line in Coconut source)
from prelude.Data.Machine.Type import Await  #128 (line in Coconut source)
from prelude.Data.Machine.Type import Later  #128 (line in Coconut source)
from prelude.Data.Machine.Type import Acting  #128 (line in Coconut source)
from prelude.Data.Machine.Wye import Y_  #152 (line in Coconut source)
from prelude.Data.Machine.Wye import X  #152 (line in Coconut source)
from prelude.Data.Machine.Wye import Y  #152 (line in Coconut source)
from prelude.Data.Machine.Wye import Z  #152 (line in Coconut source)
from prelude.Data.Machine.Wye import wye  #152 (line in Coconut source)
from prelude.Data.Machine.Wye import addX  #152 (line in Coconut source)
from prelude.Data.Machine.Wye import addY  #152 (line in Coconut source)
from prelude.Data.Machine.Wye import capX  #152 (line in Coconut source)
from prelude.Data.Machine.Wye import capY  #152 (line in Coconut source)
from prelude.Data.Machine.Wye import capWye  #152 (line in Coconut source)
from prelude.Data.Machine.Wye import WyeT  #152 (line in Coconut source)

__all__ = ["_coconut_op_U7e_U3e", "_coconut_op_U3c_U7e",  #166 (line in Coconut source)
    "Refl",  #169 (line in Coconut source)
    "driveMealy",  #170 (line in Coconut source)
    "unfoldMealy",  #171 (line in Coconut source)
    "logMealy",  #172 (line in Coconut source)
    "unfoldMoore",  #173 (line in Coconut source)
    "logMoore",  #174 (line in Coconut source)
    "repeatedly",  #175 (line in Coconut source)
    "PlanT",  #176 (line in Coconut source)
    "yield_",  #177 (line in Coconut source)
    "maybeYield",  #178 (line in Coconut source)
    "await_",  #179 (line in Coconut source)
    "awaits",  #180 (line in Coconut source)
    "stop",  #181 (line in Coconut source)
    "exhaust",  #182 (line in Coconut source)
    "runPlan",  #183 (line in Coconut source)
    "construct",  #184 (line in Coconut source)
    "unfoldPlan",  #185 (line in Coconut source)
    "before",  #186 (line in Coconut source)
    "preplan",  #187 (line in Coconut source)
    "deconstruct",  #188 (line in Coconut source)
    "feedTo",  #189 (line in Coconut source)
    "feedFrom",  #190 (line in Coconut source)
    "supply",  #191 (line in Coconut source)
    "process",  #192 (line in Coconut source)
    "echo",  #193 (line in Coconut source)
    "mapping",  #194 (line in Coconut source)
    "autoM",  #195 (line in Coconut source)
    "traversing",  #196 (line in Coconut source)
    "sequencing",  #197 (line in Coconut source)
    "filtered",  #198 (line in Coconut source)
    "taking",  #199 (line in Coconut source)
    "dropping",  #200 (line in Coconut source)
    "takingWhile",  #201 (line in Coconut source)
    "droppingWhile",  #202 (line in Coconut source)
    "takingJusts",  #203 (line in Coconut source)
    "buffered",  #204 (line in Coconut source)
    "prepended",  #205 (line in Coconut source)
    "asParts",  #206 (line in Coconut source)
    "flattened",  #207 (line in Coconut source)
    "sinkPart_",  #208 (line in Coconut source)
    "scan",  #209 (line in Coconut source)
    "scan1",  #210 (line in Coconut source)
    "scanMap",  #211 (line in Coconut source)
    "fold",  #212 (line in Coconut source)
    "fold1",  #213 (line in Coconut source)
    "final",  #214 (line in Coconut source)
    "finalOr",  #215 (line in Coconut source)
    "largest",  #216 (line in Coconut source)
    "smallest",  #217 (line in Coconut source)
    "intersperse",  #218 (line in Coconut source)
    "reading",  #219 (line in Coconut source)
    "showing",  #220 (line in Coconut source)
    "strippingPrefix",  #221 (line in Coconut source)
    "auto",  #222 (line in Coconut source)
    "autoT",  #223 (line in Coconut source)
    "ProcessT",  #224 (line in Coconut source)
    "source",  #225 (line in Coconut source)
    "repeated",  #226 (line in Coconut source)
    "cycled",  #227 (line in Coconut source)
    "cap",  #228 (line in Coconut source)
    "plug",  #229 (line in Coconut source)
    "iterated",  #230 (line in Coconut source)
    "replicated",  #231 (line in Coconut source)
    "enumerateFromTo",  #232 (line in Coconut source)
    "unfold",  #233 (line in Coconut source)
    "unfoldT",  #234 (line in Coconut source)
    "SourceT",  #235 (line in Coconut source)
    "T_",  #236 (line in Coconut source)
    "L",  #237 (line in Coconut source)
    "R",  #238 (line in Coconut source)
    "tee",  #239 (line in Coconut source)
    "teeT",  #240 (line in Coconut source)
    "addL",  #241 (line in Coconut source)
    "addR",  #242 (line in Coconut source)
    "capL",  #243 (line in Coconut source)
    "capR",  #244 (line in Coconut source)
    "capT",  #245 (line in Coconut source)
    "zipWithT",  #246 (line in Coconut source)
    "zipWith",  #247 (line in Coconut source)
    "zipping",  #248 (line in Coconut source)
    "TeeT",  #249 (line in Coconut source)
    "MachineT",  #250 (line in Coconut source)
    "runMachineT",  #251 (line in Coconut source)
    "runMachine",  #252 (line in Coconut source)
    "foldlT",  #253 (line in Coconut source)
    "runT_",  #254 (line in Coconut source)
    "runT",  #255 (line in Coconut source)
    "run",  #256 (line in Coconut source)
    "encased",  #257 (line in Coconut source)
    "stopped",  #258 (line in Coconut source)
    "stepMachine",  #259 (line in Coconut source)
    "pass_",  #260 (line in Coconut source)
    "starve",  #261 (line in Coconut source)
    "fit",  #262 (line in Coconut source)
    "fitM",  #263 (line in Coconut source)
    "tagDone",  #264 (line in Coconut source)
    "finishWith",  #265 (line in Coconut source)
    "Machine",  #266 (line in Coconut source)
    "Stop",  #267 (line in Coconut source)
    "Yield",  #268 (line in Coconut source)
    "Await",  #269 (line in Coconut source)
    "Later",  #270 (line in Coconut source)
    "Acting",  #271 (line in Coconut source)
    "Y_",  #272 (line in Coconut source)
    "X",  #273 (line in Coconut source)
    "Y",  #274 (line in Coconut source)
    "Z",  #275 (line in Coconut source)
    "wye",  #276 (line in Coconut source)
    "addX",  #277 (line in Coconut source)
    "addY",  #278 (line in Coconut source)
    "capX",  #279 (line in Coconut source)
    "capY",  #280 (line in Coconut source)
    "capWye",  #281 (line in Coconut source)
    "WyeT"]  #282 (line in Coconut source)
