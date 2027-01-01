#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x7ddb4e03

# Compiled with Coconut version 3.4.0-post_dev141
# This file was compiled from ../../../prelude-source/FRP/Yampa/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
FRP.Yampa: functional reactive programming (the Yampa package): programs, like
games and simulations, made of functions whose inputs and outputs change over
time.

    @proc
    async def falling(gravity: float) -> (float; float):
        speed = await integral(gravity)
        height = await integral(speed)
        return (10 + height, speed)

    embed(falling, (-9.8, [(0.5, nothing)] * 3))  # four moments, half a second apart

An SF[A, B] is a signal function. integral, delay(1, x), and hold(x) are some,
which depend on the time or on earlier inputs, and so is any function, which
doesn't. proc makes one from an async function that describes one moment,
in which y = await sf(x) is what sf gives for x (Haskell's y <- sf -< x).
Without it, they're put together as arrows, with andThen, &&&, and so on.
An Event is something that happens at a moment, like a click, and switch
changes from one signal function to another when one does.

reactimate runs one, and embed tries one out on a list of inputs. FRP.Yampa.Task
has tasks, which are signal functions that end, and are put together in do
notation.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev141', '39', True)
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
    from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, fmap, starmap, reiterable, scan, groupsof, memoize, zip_longest, override, flatten, ident, call, safe_call, flip, const, lift, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, unfold, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, py_isinstance, py_issubclass, MatchError, CoconutWarning, MYPY, enumerate, filter, isinstance, issubclass, map, max, min, reversed, zip, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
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



from prelude.FRP.Yampa.Time import localTime  #27 (line in Coconut source)
from prelude.FRP.Yampa.Time import time  #27 (line in Coconut source)
from prelude.FRP.Yampa.InternalCore import Time  #31 (line in Coconut source)
from prelude.FRP.Yampa.InternalCore import DTime  #31 (line in Coconut source)
from prelude.FRP.Yampa.InternalCore import SF  #31 (line in Coconut source)
from prelude.FRP.Yampa.InternalCore import asSF  #31 (line in Coconut source)
from prelude.FRP.Yampa.InternalCore import proc  #31 (line in Coconut source)
from prelude.FRP.Yampa.Event import MaybeEvent  #38 (line in Coconut source)
from prelude.FRP.Yampa.Event import NoEvent  #38 (line in Coconut source)
from prelude.FRP.Yampa.Event import Event  #38 (line in Coconut source)
from prelude.FRP.Yampa.Event import noEvent  #38 (line in Coconut source)
from prelude.FRP.Yampa.Event import noEventFst  #38 (line in Coconut source)
from prelude.FRP.Yampa.Event import noEventSnd  #38 (line in Coconut source)
from prelude.FRP.Yampa.Event import event  #38 (line in Coconut source)
from prelude.FRP.Yampa.Event import fromEvent  #38 (line in Coconut source)
from prelude.FRP.Yampa.Event import isEvent  #38 (line in Coconut source)
from prelude.FRP.Yampa.Event import isNoEvent  #38 (line in Coconut source)
from prelude.FRP.Yampa.Event import tag  #38 (line in Coconut source)
from prelude.FRP.Yampa.Event import tagWith  #38 (line in Coconut source)
from prelude.FRP.Yampa.Event import attach  #38 (line in Coconut source)
from prelude.FRP.Yampa.Event import lMerge  #38 (line in Coconut source)
from prelude.FRP.Yampa.Event import rMerge  #38 (line in Coconut source)
from prelude.FRP.Yampa.Event import merge  #38 (line in Coconut source)
from prelude.FRP.Yampa.Event import mergeBy  #38 (line in Coconut source)
from prelude.FRP.Yampa.Event import mapMerge  #38 (line in Coconut source)
from prelude.FRP.Yampa.Event import mergeEvents  #38 (line in Coconut source)
from prelude.FRP.Yampa.Event import catEvents  #38 (line in Coconut source)
from prelude.FRP.Yampa.Event import joinE  #38 (line in Coconut source)
from prelude.FRP.Yampa.Event import splitE  #38 (line in Coconut source)
from prelude.FRP.Yampa.Event import filterE  #38 (line in Coconut source)
from prelude.FRP.Yampa.Event import mapFilterE  #38 (line in Coconut source)
from prelude.FRP.Yampa.Event import gate  #38 (line in Coconut source)
from prelude.FRP.Yampa.Event import maybeToEvent  #38 (line in Coconut source)
from prelude.FRP.Yampa.Arrow import dup  #66 (line in Coconut source)
from prelude.FRP.Yampa.Arrow import arr2  #66 (line in Coconut source)
from prelude.FRP.Yampa.Arrow import arr3  #66 (line in Coconut source)
from prelude.FRP.Yampa.Arrow import arr4  #66 (line in Coconut source)
from prelude.FRP.Yampa.Arrow import arr5  #66 (line in Coconut source)
from prelude.FRP.Yampa.Basic import identity  #73 (line in Coconut source)
from prelude.FRP.Yampa.Basic import constant  #73 (line in Coconut source)
from prelude.FRP.Yampa.Basic import startingWith  #73 (line in Coconut source)
from prelude.FRP.Yampa.Basic import startingBefore  #73 (line in Coconut source)
from prelude.FRP.Yampa.Basic import startingFrom  #73 (line in Coconut source)
from prelude.FRP.Yampa.Basic import changingFirst  #73 (line in Coconut source)
from prelude.FRP.Yampa.Basic import changingFirstInput  #73 (line in Coconut source)
from prelude.FRP.Yampa.Basic import initially  #73 (line in Coconut source)
from prelude.FRP.Yampa.Basic import _coconut_op_U2d_U2d_U3e  #83 (line in Coconut source)
from prelude.FRP.Yampa.Basic import _coconut_op_U3e_U2d_U2d  #83 (line in Coconut source)
from prelude.FRP.Yampa.Basic import _coconut_op_U2d_U3d_U3e  #83 (line in Coconut source)
from prelude.FRP.Yampa.Basic import _coconut_op_U3e_U3d_U2d  #83 (line in Coconut source)
from prelude.FRP.Yampa.Scan import sscan  #89 (line in Coconut source)
from prelude.FRP.Yampa.Scan import sscanPrim  #89 (line in Coconut source)
from prelude.FRP.Yampa.Scan import stateful  #89 (line in Coconut source)
from prelude.FRP.Yampa.EventS import never  #94 (line in Coconut source)
from prelude.FRP.Yampa.EventS import now  #94 (line in Coconut source)
from prelude.FRP.Yampa.EventS import after  #94 (line in Coconut source)
from prelude.FRP.Yampa.EventS import repeatedly  #94 (line in Coconut source)
from prelude.FRP.Yampa.EventS import afterEach  #94 (line in Coconut source)
from prelude.FRP.Yampa.EventS import afterEachCat  #94 (line in Coconut source)
from prelude.FRP.Yampa.EventS import delayEvent  #94 (line in Coconut source)
from prelude.FRP.Yampa.EventS import delayEventCat  #94 (line in Coconut source)
from prelude.FRP.Yampa.EventS import iEdge  #94 (line in Coconut source)
from prelude.FRP.Yampa.EventS import edge  #94 (line in Coconut source)
from prelude.FRP.Yampa.EventS import edgeTag  #94 (line in Coconut source)
from prelude.FRP.Yampa.EventS import edgeBy  #94 (line in Coconut source)
from prelude.FRP.Yampa.EventS import edgeJust  #94 (line in Coconut source)
from prelude.FRP.Yampa.EventS import notYet  #94 (line in Coconut source)
from prelude.FRP.Yampa.EventS import takeEvents  #94 (line in Coconut source)
from prelude.FRP.Yampa.EventS import dropEvents  #94 (line in Coconut source)
from prelude.FRP.Yampa.EventS import once  #94 (line in Coconut source)
from prelude.FRP.Yampa.EventS import snap  #94 (line in Coconut source)
from prelude.FRP.Yampa.EventS import snapAfter  #94 (line in Coconut source)
from prelude.FRP.Yampa.EventS import sample  #94 (line in Coconut source)
from prelude.FRP.Yampa.EventS import sampleWindow  #94 (line in Coconut source)
from prelude.FRP.Yampa.EventS import recur  #94 (line in Coconut source)
from prelude.FRP.Yampa.EventS import andThenE  #94 (line in Coconut source)
from prelude.FRP.Yampa.Switches import switch  #119 (line in Coconut source)
from prelude.FRP.Yampa.Switches import dSwitch  #119 (line in Coconut source)
from prelude.FRP.Yampa.Switches import rSwitch  #119 (line in Coconut source)
from prelude.FRP.Yampa.Switches import drSwitch  #119 (line in Coconut source)
from prelude.FRP.Yampa.Switches import kSwitch  #119 (line in Coconut source)
from prelude.FRP.Yampa.Switches import dkSwitch  #119 (line in Coconut source)
from prelude.FRP.Yampa.Switches import par  #119 (line in Coconut source)
from prelude.FRP.Yampa.Switches import pSwitch  #119 (line in Coconut source)
from prelude.FRP.Yampa.Switches import dpSwitch  #119 (line in Coconut source)
from prelude.FRP.Yampa.Switches import rpSwitch  #119 (line in Coconut source)
from prelude.FRP.Yampa.Switches import drpSwitch  #119 (line in Coconut source)
from prelude.FRP.Yampa.Switches import parB  #119 (line in Coconut source)
from prelude.FRP.Yampa.Switches import pSwitchB  #119 (line in Coconut source)
from prelude.FRP.Yampa.Switches import dpSwitchB  #119 (line in Coconut source)
from prelude.FRP.Yampa.Switches import rpSwitchB  #119 (line in Coconut source)
from prelude.FRP.Yampa.Switches import drpSwitchB  #119 (line in Coconut source)
from prelude.FRP.Yampa.Switches import parZ  #119 (line in Coconut source)
from prelude.FRP.Yampa.Switches import pSwitchZ  #119 (line in Coconut source)
from prelude.FRP.Yampa.Switches import dpSwitchZ  #119 (line in Coconut source)
from prelude.FRP.Yampa.Switches import rpSwitchZ  #119 (line in Coconut source)
from prelude.FRP.Yampa.Switches import drpSwitchZ  #119 (line in Coconut source)
from prelude.FRP.Yampa.Switches import parC  #119 (line in Coconut source)
from prelude.FRP.Yampa.Hybrid import hold  #143 (line in Coconut source)
from prelude.FRP.Yampa.Hybrid import dHold  #143 (line in Coconut source)
from prelude.FRP.Yampa.Hybrid import trackAndHold  #143 (line in Coconut source)
from prelude.FRP.Yampa.Hybrid import dTrackAndHold  #143 (line in Coconut source)
from prelude.FRP.Yampa.Hybrid import accum  #143 (line in Coconut source)
from prelude.FRP.Yampa.Hybrid import accumHold  #143 (line in Coconut source)
from prelude.FRP.Yampa.Hybrid import dAccumHold  #143 (line in Coconut source)
from prelude.FRP.Yampa.Hybrid import accumBy  #143 (line in Coconut source)
from prelude.FRP.Yampa.Hybrid import accumHoldBy  #143 (line in Coconut source)
from prelude.FRP.Yampa.Hybrid import dAccumHoldBy  #143 (line in Coconut source)
from prelude.FRP.Yampa.Hybrid import accumFilter  #143 (line in Coconut source)
from prelude.FRP.Yampa.Delays import pre  #156 (line in Coconut source)
from prelude.FRP.Yampa.Delays import iPre  #156 (line in Coconut source)
from prelude.FRP.Yampa.Delays import fby  #156 (line in Coconut source)
from prelude.FRP.Yampa.Delays import delay  #156 (line in Coconut source)
from prelude.FRP.Yampa.Conditional import provided  #162 (line in Coconut source)
from prelude.FRP.Yampa.Conditional import pause  #162 (line in Coconut source)
from prelude.FRP.Yampa.Integration import iterFrom  #166 (line in Coconut source)
from prelude.FRP.Yampa.Integration import integral  #166 (line in Coconut source)
from prelude.FRP.Yampa.Integration import trapezoidIntegral  #166 (line in Coconut source)
from prelude.FRP.Yampa.Integration import derivative  #166 (line in Coconut source)
from prelude.FRP.Yampa.Integration import imIntegral  #166 (line in Coconut source)
from prelude.FRP.Yampa.Integration import impulseIntegral  #166 (line in Coconut source)
from prelude.FRP.Yampa.Integration import count  #166 (line in Coconut source)
from prelude.FRP.Yampa.Loop import loopPre  #175 (line in Coconut source)
from prelude.FRP.Yampa.Loop import loopIntegral  #175 (line in Coconut source)
from prelude.FRP.Yampa.Random import noise  #179 (line in Coconut source)
from prelude.FRP.Yampa.Random import noiseR  #179 (line in Coconut source)
from prelude.FRP.Yampa.Random import occasionally  #179 (line in Coconut source)
from prelude.FRP.Yampa.Simulation import reactimate  #184 (line in Coconut source)
from prelude.FRP.Yampa.Simulation import ReactHandle  #184 (line in Coconut source)
from prelude.FRP.Yampa.Simulation import reactInit  #184 (line in Coconut source)
from prelude.FRP.Yampa.Simulation import react  #184 (line in Coconut source)
from prelude.FRP.Yampa.Simulation import embed  #184 (line in Coconut source)
from prelude.FRP.Yampa.Simulation import embedSynch  #184 (line in Coconut source)
from prelude.FRP.Yampa.Simulation import deltaEncode  #184 (line in Coconut source)
from prelude.FRP.Yampa.Simulation import deltaEncodeBy  #184 (line in Coconut source)
from prelude.FRP.Yampa.Simulation import FutureSF  #184 (line in Coconut source)
from prelude.FRP.Yampa.Simulation import evalAtZero  #184 (line in Coconut source)
from prelude.FRP.Yampa.Simulation import evalAt  #184 (line in Coconut source)
from prelude.FRP.Yampa.Simulation import evalFuture  #184 (line in Coconut source)
from prelude.FRP.Yampa.Task import Task  #198 (line in Coconut source)
from prelude.FRP.Yampa.Task import mkTask  #198 (line in Coconut source)
from prelude.FRP.Yampa.Task import runTask  #198 (line in Coconut source)
from prelude.FRP.Yampa.Task import runTask_  #198 (line in Coconut source)
from prelude.FRP.Yampa.Task import taskToSF  #198 (line in Coconut source)
from prelude.FRP.Yampa.Task import constT  #198 (line in Coconut source)
from prelude.FRP.Yampa.Task import sleepT  #198 (line in Coconut source)
from prelude.FRP.Yampa.Task import snapT  #198 (line in Coconut source)
from prelude.FRP.Yampa.Task import timeOut  #198 (line in Coconut source)
from prelude.FRP.Yampa.Task import abortWhen  #198 (line in Coconut source)
from prelude.Control.Arrow import runKleisli  #210 (line in Coconut source)
from prelude.Control.Arrow import Kleisli  #210 (line in Coconut source)
from prelude.Control.Arrow import andThen  #210 (line in Coconut source)
from prelude.Control.Arrow import dot  #210 (line in Coconut source)
from prelude.Control.Arrow import arr  #210 (line in Coconut source)
from prelude.Control.Arrow import first  #210 (line in Coconut source)
from prelude.Control.Arrow import second  #210 (line in Coconut source)
from prelude.Control.Arrow import split  #210 (line in Coconut source)
from prelude.Control.Arrow import fanout  #210 (line in Coconut source)
from prelude.Control.Arrow import returnA  #210 (line in Coconut source)
from prelude.Control.Arrow import left  #210 (line in Coconut source)
from prelude.Control.Arrow import right  #210 (line in Coconut source)
from prelude.Control.Arrow import choose  #210 (line in Coconut source)
from prelude.Control.Arrow import fanin  #210 (line in Coconut source)
from prelude.Control.Arrow import app  #210 (line in Coconut source)
from prelude.Control.Arrow import ArrowMonad  #210 (line in Coconut source)
from prelude.Control.Arrow import zeroArrow  #210 (line in Coconut source)
from prelude.Control.Arrow import plusArrow  #210 (line in Coconut source)
from prelude.Control.Arrow import loop  #210 (line in Coconut source)
from prelude.Control.Arrow import preArrow  #210 (line in Coconut source)
from prelude.Control.Arrow import postArrow  #210 (line in Coconut source)
from prelude.Control.Arrow import _coconut_op_U2a_U2a_U2a  #233 (line in Coconut source)
from prelude.Control.Arrow import _coconut_op_U26_U26_U26  #233 (line in Coconut source)
from prelude.Control.Arrow import _coconut_op_U2b_U2b_U2b  #233 (line in Coconut source)
from prelude.Control.Arrow import _coconut_op_U7c_U7c_U7c  #233 (line in Coconut source)
from prelude.Control.Arrow import _coconut_op_U5e_U3e_U3e  #233 (line in Coconut source)
from prelude.Control.Arrow import _coconut_op_U3e_U3e_U5e  #233 (line in Coconut source)
from prelude.Control.Arrow import _coconut_op_U5e_U3c_U3c  #233 (line in Coconut source)
from prelude.Control.Arrow import _coconut_op_U3c_U3c_U5e  #233 (line in Coconut source)


__all__ = [  #245 (line in Coconut source)
    "localTime",  #246 (line in Coconut source)
    "time",  #247 (line in Coconut source)
    "Time",  #248 (line in Coconut source)
    "DTime",  #249 (line in Coconut source)
    "SF",  #250 (line in Coconut source)
    "asSF",  #251 (line in Coconut source)
    "proc",  #252 (line in Coconut source)
    "MaybeEvent",  #253 (line in Coconut source)
    "NoEvent",  #254 (line in Coconut source)
    "Event",  #255 (line in Coconut source)
    "noEvent",  #256 (line in Coconut source)
    "noEventFst",  #257 (line in Coconut source)
    "noEventSnd",  #258 (line in Coconut source)
    "event",  #259 (line in Coconut source)
    "fromEvent",  #260 (line in Coconut source)
    "isEvent",  #261 (line in Coconut source)
    "isNoEvent",  #262 (line in Coconut source)
    "tag",  #263 (line in Coconut source)
    "tagWith",  #264 (line in Coconut source)
    "attach",  #265 (line in Coconut source)
    "lMerge",  #266 (line in Coconut source)
    "rMerge",  #267 (line in Coconut source)
    "merge",  #268 (line in Coconut source)
    "mergeBy",  #269 (line in Coconut source)
    "mapMerge",  #270 (line in Coconut source)
    "mergeEvents",  #271 (line in Coconut source)
    "catEvents",  #272 (line in Coconut source)
    "joinE",  #273 (line in Coconut source)
    "splitE",  #274 (line in Coconut source)
    "filterE",  #275 (line in Coconut source)
    "mapFilterE",  #276 (line in Coconut source)
    "gate",  #277 (line in Coconut source)
    "maybeToEvent",  #278 (line in Coconut source)
    "dup",  #279 (line in Coconut source)
    "arr2",  #280 (line in Coconut source)
    "arr3",  #281 (line in Coconut source)
    "arr4",  #282 (line in Coconut source)
    "arr5",  #283 (line in Coconut source)
    "identity",  #284 (line in Coconut source)
    "constant",  #285 (line in Coconut source)
    "startingWith",  #286 (line in Coconut source)
    "startingBefore",  #287 (line in Coconut source)
    "startingFrom",  #288 (line in Coconut source)
    "changingFirst",  #289 (line in Coconut source)
    "changingFirstInput",  #290 (line in Coconut source)
    "initially",  #291 (line in Coconut source)
    "sscan",  #292 (line in Coconut source)
    "sscanPrim",  #293 (line in Coconut source)
    "stateful",  #294 (line in Coconut source)
    "never",  #295 (line in Coconut source)
    "now",  #296 (line in Coconut source)
    "after",  #297 (line in Coconut source)
    "repeatedly",  #298 (line in Coconut source)
    "afterEach",  #299 (line in Coconut source)
    "afterEachCat",  #300 (line in Coconut source)
    "delayEvent",  #301 (line in Coconut source)
    "delayEventCat",  #302 (line in Coconut source)
    "iEdge",  #303 (line in Coconut source)
    "edge",  #304 (line in Coconut source)
    "edgeTag",  #305 (line in Coconut source)
    "edgeBy",  #306 (line in Coconut source)
    "edgeJust",  #307 (line in Coconut source)
    "notYet",  #308 (line in Coconut source)
    "takeEvents",  #309 (line in Coconut source)
    "dropEvents",  #310 (line in Coconut source)
    "once",  #311 (line in Coconut source)
    "snap",  #312 (line in Coconut source)
    "snapAfter",  #313 (line in Coconut source)
    "sample",  #314 (line in Coconut source)
    "sampleWindow",  #315 (line in Coconut source)
    "recur",  #316 (line in Coconut source)
    "andThenE",  #317 (line in Coconut source)
    "switch",  #318 (line in Coconut source)
    "dSwitch",  #319 (line in Coconut source)
    "rSwitch",  #320 (line in Coconut source)
    "drSwitch",  #321 (line in Coconut source)
    "kSwitch",  #322 (line in Coconut source)
    "dkSwitch",  #323 (line in Coconut source)
    "par",  #324 (line in Coconut source)
    "pSwitch",  #325 (line in Coconut source)
    "dpSwitch",  #326 (line in Coconut source)
    "rpSwitch",  #327 (line in Coconut source)
    "drpSwitch",  #328 (line in Coconut source)
    "parB",  #329 (line in Coconut source)
    "pSwitchB",  #330 (line in Coconut source)
    "dpSwitchB",  #331 (line in Coconut source)
    "rpSwitchB",  #332 (line in Coconut source)
    "drpSwitchB",  #333 (line in Coconut source)
    "parZ",  #334 (line in Coconut source)
    "pSwitchZ",  #335 (line in Coconut source)
    "dpSwitchZ",  #336 (line in Coconut source)
    "rpSwitchZ",  #337 (line in Coconut source)
    "drpSwitchZ",  #338 (line in Coconut source)
    "parC",  #339 (line in Coconut source)
    "hold",  #340 (line in Coconut source)
    "dHold",  #341 (line in Coconut source)
    "trackAndHold",  #342 (line in Coconut source)
    "dTrackAndHold",  #343 (line in Coconut source)
    "accum",  #344 (line in Coconut source)
    "accumHold",  #345 (line in Coconut source)
    "dAccumHold",  #346 (line in Coconut source)
    "accumBy",  #347 (line in Coconut source)
    "accumHoldBy",  #348 (line in Coconut source)
    "dAccumHoldBy",  #349 (line in Coconut source)
    "accumFilter",  #350 (line in Coconut source)
    "pre",  #351 (line in Coconut source)
    "iPre",  #352 (line in Coconut source)
    "fby",  #353 (line in Coconut source)
    "delay",  #354 (line in Coconut source)
    "provided",  #355 (line in Coconut source)
    "pause",  #356 (line in Coconut source)
    "iterFrom",  #357 (line in Coconut source)
    "integral",  #358 (line in Coconut source)
    "trapezoidIntegral",  #359 (line in Coconut source)
    "derivative",  #360 (line in Coconut source)
    "imIntegral",  #361 (line in Coconut source)
    "impulseIntegral",  #362 (line in Coconut source)
    "count",  #363 (line in Coconut source)
    "loopPre",  #364 (line in Coconut source)
    "loopIntegral",  #365 (line in Coconut source)
    "noise",  #366 (line in Coconut source)
    "noiseR",  #367 (line in Coconut source)
    "occasionally",  #368 (line in Coconut source)
    "reactimate",  #369 (line in Coconut source)
    "ReactHandle",  #370 (line in Coconut source)
    "reactInit",  #371 (line in Coconut source)
    "react",  #372 (line in Coconut source)
    "embed",  #373 (line in Coconut source)
    "embedSynch",  #374 (line in Coconut source)
    "deltaEncode",  #375 (line in Coconut source)
    "deltaEncodeBy",  #376 (line in Coconut source)
    "FutureSF",  #377 (line in Coconut source)
    "evalAtZero",  #378 (line in Coconut source)
    "evalAt",  #379 (line in Coconut source)
    "evalFuture",  #380 (line in Coconut source)
    "Task",  #381 (line in Coconut source)
    "mkTask",  #382 (line in Coconut source)
    "runTask",  #383 (line in Coconut source)
    "runTask_",  #384 (line in Coconut source)
    "taskToSF",  #385 (line in Coconut source)
    "constT",  #386 (line in Coconut source)
    "sleepT",  #387 (line in Coconut source)
    "snapT",  #388 (line in Coconut source)
    "timeOut",  #389 (line in Coconut source)
    "abortWhen",  #390 (line in Coconut source)
    "runKleisli",  #391 (line in Coconut source)
    "Kleisli",  #392 (line in Coconut source)
    "andThen",  #393 (line in Coconut source)
    "dot",  #394 (line in Coconut source)
    "arr",  #395 (line in Coconut source)
    "first",  #396 (line in Coconut source)
    "second",  #397 (line in Coconut source)
    "split",  #398 (line in Coconut source)
    "fanout",  #399 (line in Coconut source)
    "returnA",  #400 (line in Coconut source)
    "left",  #401 (line in Coconut source)
    "right",  #402 (line in Coconut source)
    "choose",  #403 (line in Coconut source)
    "fanin",  #404 (line in Coconut source)
    "app",  #405 (line in Coconut source)
    "ArrowMonad",  #406 (line in Coconut source)
    "zeroArrow",  #407 (line in Coconut source)
    "plusArrow",  #408 (line in Coconut source)
    "loop",  #409 (line in Coconut source)
    "preArrow",  #410 (line in Coconut source)
    "postArrow", "_coconut_op_U2d_U2d_U3e", "_coconut_op_U3e_U2d_U2d", "_coconut_op_U2d_U3d_U3e", "_coconut_op_U3e_U3d_U2d", "_coconut_op_U2a_U2a_U2a", "_coconut_op_U26_U26_U26", "_coconut_op_U2b_U2b_U2b", "_coconut_op_U7c_U7c_U7c", "_coconut_op_U5e_U3e_U3e", "_coconut_op_U3e_U3e_U5e", "_coconut_op_U5e_U3c_U3c", "_coconut_op_U3c_U3c_U5e"]  #411 (line in Coconut source)
