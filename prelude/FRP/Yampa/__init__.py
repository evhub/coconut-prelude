#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xc70c8602

# Compiled with Coconut version 3.4.0-post_dev75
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
    _coconut_header_info = ('3.4.0-post_dev75', '39', True)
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
    from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, fmap, starmap, reiterable, scan, groupsof, memoize, zip_longest, override, flatten, ident, call, safe_call, flip, const, lift, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, unfold, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, MatchError, CoconutWarning, MYPY, enumerate, filter, map, max, min, reversed, zip, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType]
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



from prelude.FRP.Yampa.Time import localTime  # NOQA (re-exported)  #27 (line in Coconut source)
from prelude.FRP.Yampa.Time import time  # NOQA (re-exported)  #27 (line in Coconut source)
from prelude.FRP.Yampa.InternalCore import Time  # NOQA (re-exported)  #31 (line in Coconut source)
from prelude.FRP.Yampa.InternalCore import DTime  # NOQA (re-exported)  #31 (line in Coconut source)
from prelude.FRP.Yampa.InternalCore import SF  # NOQA (re-exported)  #31 (line in Coconut source)
from prelude.FRP.Yampa.InternalCore import asSF  # NOQA (re-exported)  #31 (line in Coconut source)
from prelude.FRP.Yampa.InternalCore import proc  # NOQA (re-exported)  #31 (line in Coconut source)
from prelude.FRP.Yampa.Event import MaybeEvent  # NOQA (re-exported)  #38 (line in Coconut source)
from prelude.FRP.Yampa.Event import NoEvent  # NOQA (re-exported)  #38 (line in Coconut source)
from prelude.FRP.Yampa.Event import Event  # NOQA (re-exported)  #38 (line in Coconut source)
from prelude.FRP.Yampa.Event import noEvent  # NOQA (re-exported)  #38 (line in Coconut source)
from prelude.FRP.Yampa.Event import noEventFst  # NOQA (re-exported)  #38 (line in Coconut source)
from prelude.FRP.Yampa.Event import noEventSnd  # NOQA (re-exported)  #38 (line in Coconut source)
from prelude.FRP.Yampa.Event import event  # NOQA (re-exported)  #38 (line in Coconut source)
from prelude.FRP.Yampa.Event import fromEvent  # NOQA (re-exported)  #38 (line in Coconut source)
from prelude.FRP.Yampa.Event import isEvent  # NOQA (re-exported)  #38 (line in Coconut source)
from prelude.FRP.Yampa.Event import isNoEvent  # NOQA (re-exported)  #38 (line in Coconut source)
from prelude.FRP.Yampa.Event import tag  # NOQA (re-exported)  #38 (line in Coconut source)
from prelude.FRP.Yampa.Event import tagWith  # NOQA (re-exported)  #38 (line in Coconut source)
from prelude.FRP.Yampa.Event import attach  # NOQA (re-exported)  #38 (line in Coconut source)
from prelude.FRP.Yampa.Event import lMerge  # NOQA (re-exported)  #38 (line in Coconut source)
from prelude.FRP.Yampa.Event import rMerge  # NOQA (re-exported)  #38 (line in Coconut source)
from prelude.FRP.Yampa.Event import merge  # NOQA (re-exported)  #38 (line in Coconut source)
from prelude.FRP.Yampa.Event import mergeBy  # NOQA (re-exported)  #38 (line in Coconut source)
from prelude.FRP.Yampa.Event import mapMerge  # NOQA (re-exported)  #38 (line in Coconut source)
from prelude.FRP.Yampa.Event import mergeEvents  # NOQA (re-exported)  #38 (line in Coconut source)
from prelude.FRP.Yampa.Event import catEvents  # NOQA (re-exported)  #38 (line in Coconut source)
from prelude.FRP.Yampa.Event import joinE  # NOQA (re-exported)  #38 (line in Coconut source)
from prelude.FRP.Yampa.Event import splitE  # NOQA (re-exported)  #38 (line in Coconut source)
from prelude.FRP.Yampa.Event import filterE  # NOQA (re-exported)  #38 (line in Coconut source)
from prelude.FRP.Yampa.Event import mapFilterE  # NOQA (re-exported)  #38 (line in Coconut source)
from prelude.FRP.Yampa.Event import gate  # NOQA (re-exported)  #38 (line in Coconut source)
from prelude.FRP.Yampa.Event import maybeToEvent  # NOQA (re-exported)  #38 (line in Coconut source)
from prelude.FRP.Yampa.Arrow import dup  # NOQA (re-exported)  #66 (line in Coconut source)
from prelude.FRP.Yampa.Arrow import arr2  # NOQA (re-exported)  #66 (line in Coconut source)
from prelude.FRP.Yampa.Arrow import arr3  # NOQA (re-exported)  #66 (line in Coconut source)
from prelude.FRP.Yampa.Arrow import arr4  # NOQA (re-exported)  #66 (line in Coconut source)
from prelude.FRP.Yampa.Arrow import arr5  # NOQA (re-exported)  #66 (line in Coconut source)
from prelude.FRP.Yampa.Basic import identity  # NOQA (re-exported)  #73 (line in Coconut source)
from prelude.FRP.Yampa.Basic import constant  # NOQA (re-exported)  #73 (line in Coconut source)
from prelude.FRP.Yampa.Basic import startingWith  # NOQA (re-exported)  #73 (line in Coconut source)
from prelude.FRP.Yampa.Basic import startingBefore  # NOQA (re-exported)  #73 (line in Coconut source)
from prelude.FRP.Yampa.Basic import startingFrom  # NOQA (re-exported)  #73 (line in Coconut source)
from prelude.FRP.Yampa.Basic import changingFirst  # NOQA (re-exported)  #73 (line in Coconut source)
from prelude.FRP.Yampa.Basic import changingFirstInput  # NOQA (re-exported)  #73 (line in Coconut source)
from prelude.FRP.Yampa.Basic import initially  # NOQA (re-exported)  #73 (line in Coconut source)
from prelude.FRP.Yampa.Basic import _coconut_op_U2d_U2d_U3e  # NOQA (re-exported)  #83 (line in Coconut source)
from prelude.FRP.Yampa.Basic import _coconut_op_U3e_U2d_U2d  # NOQA (re-exported)  #83 (line in Coconut source)
from prelude.FRP.Yampa.Basic import _coconut_op_U2d_U3d_U3e  # NOQA (re-exported)  #83 (line in Coconut source)
from prelude.FRP.Yampa.Basic import _coconut_op_U3e_U3d_U2d  # NOQA (re-exported)  #83 (line in Coconut source)
from prelude.FRP.Yampa.Scan import sscan  # NOQA (re-exported)  #84 (line in Coconut source)
from prelude.FRP.Yampa.Scan import sscanPrim  # NOQA (re-exported)  #84 (line in Coconut source)
from prelude.FRP.Yampa.Scan import stateful  # NOQA (re-exported)  #84 (line in Coconut source)
from prelude.FRP.Yampa.EventS import never  # NOQA (re-exported)  #89 (line in Coconut source)
from prelude.FRP.Yampa.EventS import now  # NOQA (re-exported)  #89 (line in Coconut source)
from prelude.FRP.Yampa.EventS import after  # NOQA (re-exported)  #89 (line in Coconut source)
from prelude.FRP.Yampa.EventS import repeatedly  # NOQA (re-exported)  #89 (line in Coconut source)
from prelude.FRP.Yampa.EventS import afterEach  # NOQA (re-exported)  #89 (line in Coconut source)
from prelude.FRP.Yampa.EventS import afterEachCat  # NOQA (re-exported)  #89 (line in Coconut source)
from prelude.FRP.Yampa.EventS import delayEvent  # NOQA (re-exported)  #89 (line in Coconut source)
from prelude.FRP.Yampa.EventS import delayEventCat  # NOQA (re-exported)  #89 (line in Coconut source)
from prelude.FRP.Yampa.EventS import iEdge  # NOQA (re-exported)  #89 (line in Coconut source)
from prelude.FRP.Yampa.EventS import edge  # NOQA (re-exported)  #89 (line in Coconut source)
from prelude.FRP.Yampa.EventS import edgeTag  # NOQA (re-exported)  #89 (line in Coconut source)
from prelude.FRP.Yampa.EventS import edgeBy  # NOQA (re-exported)  #89 (line in Coconut source)
from prelude.FRP.Yampa.EventS import edgeJust  # NOQA (re-exported)  #89 (line in Coconut source)
from prelude.FRP.Yampa.EventS import notYet  # NOQA (re-exported)  #89 (line in Coconut source)
from prelude.FRP.Yampa.EventS import takeEvents  # NOQA (re-exported)  #89 (line in Coconut source)
from prelude.FRP.Yampa.EventS import dropEvents  # NOQA (re-exported)  #89 (line in Coconut source)
from prelude.FRP.Yampa.EventS import once  # NOQA (re-exported)  #89 (line in Coconut source)
from prelude.FRP.Yampa.EventS import snap  # NOQA (re-exported)  #89 (line in Coconut source)
from prelude.FRP.Yampa.EventS import snapAfter  # NOQA (re-exported)  #89 (line in Coconut source)
from prelude.FRP.Yampa.EventS import sample  # NOQA (re-exported)  #89 (line in Coconut source)
from prelude.FRP.Yampa.EventS import sampleWindow  # NOQA (re-exported)  #89 (line in Coconut source)
from prelude.FRP.Yampa.EventS import recur  # NOQA (re-exported)  #89 (line in Coconut source)
from prelude.FRP.Yampa.EventS import andThenE  # NOQA (re-exported)  #89 (line in Coconut source)
from prelude.FRP.Yampa.Switches import switch  # NOQA (re-exported)  #114 (line in Coconut source)
from prelude.FRP.Yampa.Switches import dSwitch  # NOQA (re-exported)  #114 (line in Coconut source)
from prelude.FRP.Yampa.Switches import rSwitch  # NOQA (re-exported)  #114 (line in Coconut source)
from prelude.FRP.Yampa.Switches import drSwitch  # NOQA (re-exported)  #114 (line in Coconut source)
from prelude.FRP.Yampa.Switches import kSwitch  # NOQA (re-exported)  #114 (line in Coconut source)
from prelude.FRP.Yampa.Switches import dkSwitch  # NOQA (re-exported)  #114 (line in Coconut source)
from prelude.FRP.Yampa.Switches import par  # NOQA (re-exported)  #114 (line in Coconut source)
from prelude.FRP.Yampa.Switches import pSwitch  # NOQA (re-exported)  #114 (line in Coconut source)
from prelude.FRP.Yampa.Switches import dpSwitch  # NOQA (re-exported)  #114 (line in Coconut source)
from prelude.FRP.Yampa.Switches import rpSwitch  # NOQA (re-exported)  #114 (line in Coconut source)
from prelude.FRP.Yampa.Switches import drpSwitch  # NOQA (re-exported)  #114 (line in Coconut source)
from prelude.FRP.Yampa.Switches import parB  # NOQA (re-exported)  #114 (line in Coconut source)
from prelude.FRP.Yampa.Switches import pSwitchB  # NOQA (re-exported)  #114 (line in Coconut source)
from prelude.FRP.Yampa.Switches import dpSwitchB  # NOQA (re-exported)  #114 (line in Coconut source)
from prelude.FRP.Yampa.Switches import rpSwitchB  # NOQA (re-exported)  #114 (line in Coconut source)
from prelude.FRP.Yampa.Switches import drpSwitchB  # NOQA (re-exported)  #114 (line in Coconut source)
from prelude.FRP.Yampa.Switches import parZ  # NOQA (re-exported)  #114 (line in Coconut source)
from prelude.FRP.Yampa.Switches import pSwitchZ  # NOQA (re-exported)  #114 (line in Coconut source)
from prelude.FRP.Yampa.Switches import dpSwitchZ  # NOQA (re-exported)  #114 (line in Coconut source)
from prelude.FRP.Yampa.Switches import rpSwitchZ  # NOQA (re-exported)  #114 (line in Coconut source)
from prelude.FRP.Yampa.Switches import drpSwitchZ  # NOQA (re-exported)  #114 (line in Coconut source)
from prelude.FRP.Yampa.Switches import parC  # NOQA (re-exported)  #114 (line in Coconut source)
from prelude.FRP.Yampa.Hybrid import hold  # NOQA (re-exported)  #138 (line in Coconut source)
from prelude.FRP.Yampa.Hybrid import dHold  # NOQA (re-exported)  #138 (line in Coconut source)
from prelude.FRP.Yampa.Hybrid import trackAndHold  # NOQA (re-exported)  #138 (line in Coconut source)
from prelude.FRP.Yampa.Hybrid import dTrackAndHold  # NOQA (re-exported)  #138 (line in Coconut source)
from prelude.FRP.Yampa.Hybrid import accum  # NOQA (re-exported)  #138 (line in Coconut source)
from prelude.FRP.Yampa.Hybrid import accumHold  # NOQA (re-exported)  #138 (line in Coconut source)
from prelude.FRP.Yampa.Hybrid import dAccumHold  # NOQA (re-exported)  #138 (line in Coconut source)
from prelude.FRP.Yampa.Hybrid import accumBy  # NOQA (re-exported)  #138 (line in Coconut source)
from prelude.FRP.Yampa.Hybrid import accumHoldBy  # NOQA (re-exported)  #138 (line in Coconut source)
from prelude.FRP.Yampa.Hybrid import dAccumHoldBy  # NOQA (re-exported)  #138 (line in Coconut source)
from prelude.FRP.Yampa.Hybrid import accumFilter  # NOQA (re-exported)  #138 (line in Coconut source)
from prelude.FRP.Yampa.Delays import pre  # NOQA (re-exported)  #151 (line in Coconut source)
from prelude.FRP.Yampa.Delays import iPre  # NOQA (re-exported)  #151 (line in Coconut source)
from prelude.FRP.Yampa.Delays import fby  # NOQA (re-exported)  #151 (line in Coconut source)
from prelude.FRP.Yampa.Delays import delay  # NOQA (re-exported)  #151 (line in Coconut source)
from prelude.FRP.Yampa.Conditional import provided  # NOQA (re-exported)  #157 (line in Coconut source)
from prelude.FRP.Yampa.Conditional import pause  # NOQA (re-exported)  #157 (line in Coconut source)
from prelude.FRP.Yampa.Integration import iterFrom  # NOQA (re-exported)  #161 (line in Coconut source)
from prelude.FRP.Yampa.Integration import integral  # NOQA (re-exported)  #161 (line in Coconut source)
from prelude.FRP.Yampa.Integration import trapezoidIntegral  # NOQA (re-exported)  #161 (line in Coconut source)
from prelude.FRP.Yampa.Integration import derivative  # NOQA (re-exported)  #161 (line in Coconut source)
from prelude.FRP.Yampa.Integration import imIntegral  # NOQA (re-exported)  #161 (line in Coconut source)
from prelude.FRP.Yampa.Integration import impulseIntegral  # NOQA (re-exported)  #161 (line in Coconut source)
from prelude.FRP.Yampa.Integration import count  # NOQA (re-exported)  #161 (line in Coconut source)
from prelude.FRP.Yampa.Loop import loopPre  # NOQA (re-exported)  #170 (line in Coconut source)
from prelude.FRP.Yampa.Loop import loopIntegral  # NOQA (re-exported)  #170 (line in Coconut source)
from prelude.FRP.Yampa.Random import noise  # NOQA (re-exported)  #174 (line in Coconut source)
from prelude.FRP.Yampa.Random import noiseR  # NOQA (re-exported)  #174 (line in Coconut source)
from prelude.FRP.Yampa.Random import occasionally  # NOQA (re-exported)  #174 (line in Coconut source)
from prelude.FRP.Yampa.Simulation import reactimate  # NOQA (re-exported)  #179 (line in Coconut source)
from prelude.FRP.Yampa.Simulation import ReactHandle  # NOQA (re-exported)  #179 (line in Coconut source)
from prelude.FRP.Yampa.Simulation import reactInit  # NOQA (re-exported)  #179 (line in Coconut source)
from prelude.FRP.Yampa.Simulation import react  # NOQA (re-exported)  #179 (line in Coconut source)
from prelude.FRP.Yampa.Simulation import embed  # NOQA (re-exported)  #179 (line in Coconut source)
from prelude.FRP.Yampa.Simulation import embedSynch  # NOQA (re-exported)  #179 (line in Coconut source)
from prelude.FRP.Yampa.Simulation import deltaEncode  # NOQA (re-exported)  #179 (line in Coconut source)
from prelude.FRP.Yampa.Simulation import deltaEncodeBy  # NOQA (re-exported)  #179 (line in Coconut source)
from prelude.FRP.Yampa.Simulation import FutureSF  # NOQA (re-exported)  #179 (line in Coconut source)
from prelude.FRP.Yampa.Simulation import evalAtZero  # NOQA (re-exported)  #179 (line in Coconut source)
from prelude.FRP.Yampa.Simulation import evalAt  # NOQA (re-exported)  #179 (line in Coconut source)
from prelude.FRP.Yampa.Simulation import evalFuture  # NOQA (re-exported)  #179 (line in Coconut source)
from prelude.FRP.Yampa.Task import Task  # NOQA (re-exported)  #193 (line in Coconut source)
from prelude.FRP.Yampa.Task import mkTask  # NOQA (re-exported)  #193 (line in Coconut source)
from prelude.FRP.Yampa.Task import runTask  # NOQA (re-exported)  #193 (line in Coconut source)
from prelude.FRP.Yampa.Task import runTask_  # NOQA (re-exported)  #193 (line in Coconut source)
from prelude.FRP.Yampa.Task import taskToSF  # NOQA (re-exported)  #193 (line in Coconut source)
from prelude.FRP.Yampa.Task import constT  # NOQA (re-exported)  #193 (line in Coconut source)
from prelude.FRP.Yampa.Task import sleepT  # NOQA (re-exported)  #193 (line in Coconut source)
from prelude.FRP.Yampa.Task import snapT  # NOQA (re-exported)  #193 (line in Coconut source)
from prelude.FRP.Yampa.Task import timeOut  # NOQA (re-exported)  #193 (line in Coconut source)
from prelude.FRP.Yampa.Task import abortWhen  # NOQA (re-exported)  #193 (line in Coconut source)
from prelude.Control.Arrow import runKleisli  # NOQA (re-exported)  #205 (line in Coconut source)
from prelude.Control.Arrow import Kleisli  # NOQA (re-exported)  #205 (line in Coconut source)
from prelude.Control.Arrow import andThen  # NOQA (re-exported)  #205 (line in Coconut source)
from prelude.Control.Arrow import dot  # NOQA (re-exported)  #205 (line in Coconut source)
from prelude.Control.Arrow import arr  # NOQA (re-exported)  #205 (line in Coconut source)
from prelude.Control.Arrow import first  # NOQA (re-exported)  #205 (line in Coconut source)
from prelude.Control.Arrow import second  # NOQA (re-exported)  #205 (line in Coconut source)
from prelude.Control.Arrow import split  # NOQA (re-exported)  #205 (line in Coconut source)
from prelude.Control.Arrow import fanout  # NOQA (re-exported)  #205 (line in Coconut source)
from prelude.Control.Arrow import returnA  # NOQA (re-exported)  #205 (line in Coconut source)
from prelude.Control.Arrow import left  # NOQA (re-exported)  #205 (line in Coconut source)
from prelude.Control.Arrow import right  # NOQA (re-exported)  #205 (line in Coconut source)
from prelude.Control.Arrow import choose  # NOQA (re-exported)  #205 (line in Coconut source)
from prelude.Control.Arrow import fanin  # NOQA (re-exported)  #205 (line in Coconut source)
from prelude.Control.Arrow import app  # NOQA (re-exported)  #205 (line in Coconut source)
from prelude.Control.Arrow import ArrowMonad  # NOQA (re-exported)  #205 (line in Coconut source)
from prelude.Control.Arrow import zeroArrow  # NOQA (re-exported)  #205 (line in Coconut source)
from prelude.Control.Arrow import plusArrow  # NOQA (re-exported)  #205 (line in Coconut source)
from prelude.Control.Arrow import loop  # NOQA (re-exported)  #205 (line in Coconut source)
from prelude.Control.Arrow import preArrow  # NOQA (re-exported)  #205 (line in Coconut source)
from prelude.Control.Arrow import postArrow  # NOQA (re-exported)  #205 (line in Coconut source)
from prelude.Control.Arrow import _coconut_op_U2a_U2a_U2a  # NOQA (re-exported)  #228 (line in Coconut source)
from prelude.Control.Arrow import _coconut_op_U26_U26_U26  # NOQA (re-exported)  #228 (line in Coconut source)
from prelude.Control.Arrow import _coconut_op_U2b_U2b_U2b  # NOQA (re-exported)  #228 (line in Coconut source)
from prelude.Control.Arrow import _coconut_op_U7c_U7c_U7c  # NOQA (re-exported)  #228 (line in Coconut source)
from prelude.Control.Arrow import _coconut_op_U5e_U3e_U3e  # NOQA (re-exported)  #228 (line in Coconut source)
from prelude.Control.Arrow import _coconut_op_U3e_U3e_U5e  # NOQA (re-exported)  #228 (line in Coconut source)
from prelude.Control.Arrow import _coconut_op_U5e_U3c_U3c  # NOQA (re-exported)  #228 (line in Coconut source)
from prelude.Control.Arrow import _coconut_op_U3c_U3c_U5e  # NOQA (re-exported)  #228 (line in Coconut source)


__all__ = [  #231 (line in Coconut source)
    "localTime",  #232 (line in Coconut source)
    "time",  #233 (line in Coconut source)
    "Time",  #234 (line in Coconut source)
    "DTime",  #235 (line in Coconut source)
    "SF",  #236 (line in Coconut source)
    "asSF",  #237 (line in Coconut source)
    "proc",  #238 (line in Coconut source)
    "MaybeEvent",  #239 (line in Coconut source)
    "NoEvent",  #240 (line in Coconut source)
    "Event",  #241 (line in Coconut source)
    "noEvent",  #242 (line in Coconut source)
    "noEventFst",  #243 (line in Coconut source)
    "noEventSnd",  #244 (line in Coconut source)
    "event",  #245 (line in Coconut source)
    "fromEvent",  #246 (line in Coconut source)
    "isEvent",  #247 (line in Coconut source)
    "isNoEvent",  #248 (line in Coconut source)
    "tag",  #249 (line in Coconut source)
    "tagWith",  #250 (line in Coconut source)
    "attach",  #251 (line in Coconut source)
    "lMerge",  #252 (line in Coconut source)
    "rMerge",  #253 (line in Coconut source)
    "merge",  #254 (line in Coconut source)
    "mergeBy",  #255 (line in Coconut source)
    "mapMerge",  #256 (line in Coconut source)
    "mergeEvents",  #257 (line in Coconut source)
    "catEvents",  #258 (line in Coconut source)
    "joinE",  #259 (line in Coconut source)
    "splitE",  #260 (line in Coconut source)
    "filterE",  #261 (line in Coconut source)
    "mapFilterE",  #262 (line in Coconut source)
    "gate",  #263 (line in Coconut source)
    "maybeToEvent",  #264 (line in Coconut source)
    "dup",  #265 (line in Coconut source)
    "arr2",  #266 (line in Coconut source)
    "arr3",  #267 (line in Coconut source)
    "arr4",  #268 (line in Coconut source)
    "arr5",  #269 (line in Coconut source)
    "identity",  #270 (line in Coconut source)
    "constant",  #271 (line in Coconut source)
    "startingWith",  #272 (line in Coconut source)
    "startingBefore",  #273 (line in Coconut source)
    "startingFrom",  #274 (line in Coconut source)
    "changingFirst",  #275 (line in Coconut source)
    "changingFirstInput",  #276 (line in Coconut source)
    "initially",  #277 (line in Coconut source)
    "sscan",  #278 (line in Coconut source)
    "sscanPrim",  #279 (line in Coconut source)
    "stateful",  #280 (line in Coconut source)
    "never",  #281 (line in Coconut source)
    "now",  #282 (line in Coconut source)
    "after",  #283 (line in Coconut source)
    "repeatedly",  #284 (line in Coconut source)
    "afterEach",  #285 (line in Coconut source)
    "afterEachCat",  #286 (line in Coconut source)
    "delayEvent",  #287 (line in Coconut source)
    "delayEventCat",  #288 (line in Coconut source)
    "iEdge",  #289 (line in Coconut source)
    "edge",  #290 (line in Coconut source)
    "edgeTag",  #291 (line in Coconut source)
    "edgeBy",  #292 (line in Coconut source)
    "edgeJust",  #293 (line in Coconut source)
    "notYet",  #294 (line in Coconut source)
    "takeEvents",  #295 (line in Coconut source)
    "dropEvents",  #296 (line in Coconut source)
    "once",  #297 (line in Coconut source)
    "snap",  #298 (line in Coconut source)
    "snapAfter",  #299 (line in Coconut source)
    "sample",  #300 (line in Coconut source)
    "sampleWindow",  #301 (line in Coconut source)
    "recur",  #302 (line in Coconut source)
    "andThenE",  #303 (line in Coconut source)
    "switch",  #304 (line in Coconut source)
    "dSwitch",  #305 (line in Coconut source)
    "rSwitch",  #306 (line in Coconut source)
    "drSwitch",  #307 (line in Coconut source)
    "kSwitch",  #308 (line in Coconut source)
    "dkSwitch",  #309 (line in Coconut source)
    "par",  #310 (line in Coconut source)
    "pSwitch",  #311 (line in Coconut source)
    "dpSwitch",  #312 (line in Coconut source)
    "rpSwitch",  #313 (line in Coconut source)
    "drpSwitch",  #314 (line in Coconut source)
    "parB",  #315 (line in Coconut source)
    "pSwitchB",  #316 (line in Coconut source)
    "dpSwitchB",  #317 (line in Coconut source)
    "rpSwitchB",  #318 (line in Coconut source)
    "drpSwitchB",  #319 (line in Coconut source)
    "parZ",  #320 (line in Coconut source)
    "pSwitchZ",  #321 (line in Coconut source)
    "dpSwitchZ",  #322 (line in Coconut source)
    "rpSwitchZ",  #323 (line in Coconut source)
    "drpSwitchZ",  #324 (line in Coconut source)
    "parC",  #325 (line in Coconut source)
    "hold",  #326 (line in Coconut source)
    "dHold",  #327 (line in Coconut source)
    "trackAndHold",  #328 (line in Coconut source)
    "dTrackAndHold",  #329 (line in Coconut source)
    "accum",  #330 (line in Coconut source)
    "accumHold",  #331 (line in Coconut source)
    "dAccumHold",  #332 (line in Coconut source)
    "accumBy",  #333 (line in Coconut source)
    "accumHoldBy",  #334 (line in Coconut source)
    "dAccumHoldBy",  #335 (line in Coconut source)
    "accumFilter",  #336 (line in Coconut source)
    "pre",  #337 (line in Coconut source)
    "iPre",  #338 (line in Coconut source)
    "fby",  #339 (line in Coconut source)
    "delay",  #340 (line in Coconut source)
    "provided",  #341 (line in Coconut source)
    "pause",  #342 (line in Coconut source)
    "iterFrom",  #343 (line in Coconut source)
    "integral",  #344 (line in Coconut source)
    "trapezoidIntegral",  #345 (line in Coconut source)
    "derivative",  #346 (line in Coconut source)
    "imIntegral",  #347 (line in Coconut source)
    "impulseIntegral",  #348 (line in Coconut source)
    "count",  #349 (line in Coconut source)
    "loopPre",  #350 (line in Coconut source)
    "loopIntegral",  #351 (line in Coconut source)
    "noise",  #352 (line in Coconut source)
    "noiseR",  #353 (line in Coconut source)
    "occasionally",  #354 (line in Coconut source)
    "reactimate",  #355 (line in Coconut source)
    "ReactHandle",  #356 (line in Coconut source)
    "reactInit",  #357 (line in Coconut source)
    "react",  #358 (line in Coconut source)
    "embed",  #359 (line in Coconut source)
    "embedSynch",  #360 (line in Coconut source)
    "deltaEncode",  #361 (line in Coconut source)
    "deltaEncodeBy",  #362 (line in Coconut source)
    "FutureSF",  #363 (line in Coconut source)
    "evalAtZero",  #364 (line in Coconut source)
    "evalAt",  #365 (line in Coconut source)
    "evalFuture",  #366 (line in Coconut source)
    "Task",  #367 (line in Coconut source)
    "mkTask",  #368 (line in Coconut source)
    "runTask",  #369 (line in Coconut source)
    "runTask_",  #370 (line in Coconut source)
    "taskToSF",  #371 (line in Coconut source)
    "constT",  #372 (line in Coconut source)
    "sleepT",  #373 (line in Coconut source)
    "snapT",  #374 (line in Coconut source)
    "timeOut",  #375 (line in Coconut source)
    "abortWhen",  #376 (line in Coconut source)
    "runKleisli",  #377 (line in Coconut source)
    "Kleisli",  #378 (line in Coconut source)
    "andThen",  #379 (line in Coconut source)
    "dot",  #380 (line in Coconut source)
    "arr",  #381 (line in Coconut source)
    "first",  #382 (line in Coconut source)
    "second",  #383 (line in Coconut source)
    "split",  #384 (line in Coconut source)
    "fanout",  #385 (line in Coconut source)
    "returnA",  #386 (line in Coconut source)
    "left",  #387 (line in Coconut source)
    "right",  #388 (line in Coconut source)
    "choose",  #389 (line in Coconut source)
    "fanin",  #390 (line in Coconut source)
    "app",  #391 (line in Coconut source)
    "ArrowMonad",  #392 (line in Coconut source)
    "zeroArrow",  #393 (line in Coconut source)
    "plusArrow",  #394 (line in Coconut source)
    "loop",  #395 (line in Coconut source)
    "preArrow",  #396 (line in Coconut source)
    "postArrow", "_coconut_op_U2d_U2d_U3e", "_coconut_op_U3e_U2d_U2d", "_coconut_op_U2d_U3d_U3e", "_coconut_op_U3e_U3d_U2d", "_coconut_op_U2a_U2a_U2a", "_coconut_op_U26_U26_U26", "_coconut_op_U2b_U2b_U2b", "_coconut_op_U7c_U7c_U7c", "_coconut_op_U5e_U3e_U3e", "_coconut_op_U3e_U3e_U5e", "_coconut_op_U5e_U3c_U3c", "_coconut_op_U3c_U3c_U5e"]  #397 (line in Coconut source)
