#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x20f9f2c3

# Compiled with Coconut version 3.4.0-post_dev36
# This file was compiled from ../../prelude-source/tests/test_yampa.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Tests for FRP.Yampa."""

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



if TYPE_CHECKING:  #3 (line in Coconut source)
    import typing as T  #3 (line in Coconut source)
else:  #3 (line in Coconut source)
    try:  #3 (line in Coconut source)
        T = _coconut.typing  #3 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #3 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #3 (line in Coconut source)
from itertools import islice as _islice  #4 (line in Coconut source)
from itertools import repeat as _repeat  #4 (line in Coconut source)

from prelude import asTypeOf  #6 (line in Coconut source)
from prelude import do  #6 (line in Coconut source)
from prelude import IO  #6 (line in Coconut source)
from prelude import Just  #6 (line in Coconut source)
from prelude import Left  #6 (line in Coconut source)
from prelude import nothing  #6 (line in Coconut source)
from prelude import pure  #6 (line in Coconut source)
from prelude import Right  #6 (line in Coconut source)
from prelude import show  #6 (line in Coconut source)
from prelude import unIO  #6 (line in Coconut source)
from prelude.Data.IORef import modifyIORef  #7 (line in Coconut source)
from prelude.Data.IORef import newIORef  #7 (line in Coconut source)
from prelude.Data.IORef import readIORef  #7 (line in Coconut source)
from prelude.FRP.Yampa import *  # NOQA  #8 (line in Coconut source)
from prelude.FRP.Yampa import _coconut_op_U26_U26_U26  #9 (line in Coconut source)
from prelude.FRP.Yampa import _coconut_op_U2a_U2a_U2a  #9 (line in Coconut source)
from prelude.FRP.Yampa import _coconut_op_U2d_U2d_U3e  #9 (line in Coconut source)
from prelude.FRP.Yampa import _coconut_op_U3e_U2d_U2d  #9 (line in Coconut source)
from prelude.FRP.Yampa import _coconut_op_U2d_U3d_U3e  #9 (line in Coconut source)
from prelude.FRP.Yampa import _coconut_op_U3e_U3d_U2d  #9 (line in Coconut source)
from prelude.FRP.Yampa import _coconut_op_U7c_U7c_U7c  #9 (line in Coconut source)
from prelude.tests.helpers import raised  #18 (line in Coconut source)
from prelude.Linear.V2 import V2  #19 (line in Coconut source)
from prelude.System.Random import mkStdGen  #20 (line in Coconut source)


@_coconut_tco  #23 (line in Coconut source)
def outputs(sf: T.Any, xs: _coconut.typing.Iterable[T.Any], dt: float=1) -> T.List[T.Any]:  #23 (line in Coconut source)
    """What a signal function gives for inputs at regular times."""  #24 (line in Coconut source)
    return _coconut_tail_call_of(list)(embed(sf, deltaEncode(dt, xs)))  #25 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(outputs)  #23 (line in Coconut source)


def happened(sf: T.Any, xs: _coconut.typing.Iterable[T.Any], dt: float=1) -> T.List[T.Any]:  #28 (line in Coconut source)
    """When there were events, and what was in them."""  #29 (line in Coconut source)
    return [(i * dt, fromEvent(e)) for i, e in enumerate(outputs(sf, xs, dt)) if isEvent(e)]  #30 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(happened)  #28 (line in Coconut source)


def test_events() -> None:  #33 (line in Coconut source)
    e: MaybeEvent[int] = Event(1)  #34 (line in Coconut source)
    assert fmap((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())), e) == Event(2) and show(e) == "Event 1"  #35 (line in Coconut source)
    assert event(0, (_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())), e) == 2 and event(0, (_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())), noEvent) == 0 and NoEvent() < Event(0) < Event(1)  #36 (line in Coconut source)
    assert ((tag)(e, "a"), (attach)(e, "a")) == (Event("a"), Event((1, "a"))) and (tag)(noEvent, 1) == noEvent  #37 (line in Coconut source)
    assert (lMerge(e, Event(2)), rMerge(e, Event(2)), lMerge(noEvent, e)) == (Event(1), Event(2), e)  #38 (line in Coconut source)
    assert merge(e, noEvent) == e and mergeBy((_coconut.operator.add), e, Event(5)) == Event(6)  #39 (line in Coconut source)
    assert "Simultaneous" in str(raised(lambda: merge(e, e))) and "Not an event" in str(raised(lambda: fromEvent(noEvent)))  #40 (line in Coconut source)
    assert mergeEvents([noEvent, Event(3), e]) == Event(3) and mergeEvents([]) == noEvent  #41 (line in Coconut source)
    assert catEvents([noEvent, Event(3), e]) == Event([3, 1]) and catEvents([noEvent,]) == noEvent  #42 (line in Coconut source)
    assert (  #43 (line in Coconut source)
        joinE(e, Event(2)) == Event((1, 2))  #44 (line in Coconut source)
        and joinE(e, noEvent) == noEvent  #45 (line in Coconut source)
        and splitE(Event((1, 2))) == (Event(1), Event(2)))  #46 (line in Coconut source)
    assert filterE((_coconut_complex_partial(_coconut.operator.gt, {1: 1}, 2, ())), e) == noEvent == gate(e, False) and gate(e, True) == e == filterE((_coconut_complex_partial(_coconut.operator.gt, {1: 0}, 2, ())), e)  #48 (line in Coconut source)
    assert mapFilterE(lambda x: Just(x * 2) if x else nothing, e) == Event(2) and maybeToEvent(nothing) == noEvent  #49 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_events)  #33 (line in Coconut source)


def test_basic() -> None:  #52 (line in Coconut source)
    assert outputs((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())), [1, 2]) == [2, 3] and outputs(constant(5), "ab") == [5, 5]  #53 (line in Coconut source)
    assert outputs((andThen)((andThen)(identity, (_coconut_complex_partial(_coconut.operator.mul, {1: 2}, 2, ()))), integral), [1, 1, 1]) == [0, 2, 4]  #54 (line in Coconut source)
    assert outputs((_coconut_op_U2d_U2d_U3e)(0, identity), [1, 2, 3]) == [0, 2, 3] == outputs(startingBefore(0, identity), [1, 2, 3])  #55 (line in Coconut source)
    assert outputs((_coconut_op_U3e_U2d_U2d)(5, integral), [1, 1, 1]) == [0, 5, 6]  #56 (line in Coconut source)
    assert outputs((_coconut_op_U2d_U3d_U3e)((_coconut_complex_partial(_coconut.operator.mul, {1: 10}, 2, ())), identity), [1, 2]) == [10, 2] == outputs((_coconut_op_U3e_U3d_U2d)((_coconut_complex_partial(_coconut.operator.mul, {1: 10}, 2, ())), identity), [1, 2])  #57 (line in Coconut source)
    assert outputs((_coconut_op_U26_U26_U26)(integral, identity), [1, 2]) == [(0, 1), (1, 2)]  #58 (line in Coconut source)
    assert outputs((_coconut_op_U2a_U2a_U2a)(integral, (_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ()))), [(1, 1), (2, 2)]) == [(0, 2), (1, 3)]  #59 (line in Coconut source)
    assert outputs(first(integral), [(1, "a"), (2, "b")]) == [(0, "a"), (1, "b")]  #60 (line in Coconut source)
    assert outputs((asTypeOf)(pure(3), integral), [1, 2]) == [3, 3] and outputs(fmap((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())), integral), [1, 2]) == [1, 2]  #61 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_basic)  #52 (line in Coconut source)


def test_choice() -> None:  #64 (line in Coconut source)
# no time passes for the side that isn't chosen
    xs = [Left(1), Right("a"), Left(1), Left(1)]  #66 (line in Coconut source)
    assert outputs(left(integral), xs) == [Left(0), Right("a"), Left(1), Left(2)]  #67 (line in Coconut source)
    assert outputs((_coconut_op_U7c_U7c_U7c)(integral, len), xs) == [0, 1, 1, 2]  #68 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_choice)  #64 (line in Coconut source)


def test_time_and_delays() -> None:  #71 (line in Coconut source)
    assert outputs(time, "abc", 0.5) == [0, 0.5, 1]  #72 (line in Coconut source)
    assert outputs(iPre(0), [1, 2, 3]) == [0, 1, 2] and outputs(fby(9, (_coconut_complex_partial(_coconut.operator.mul, {1: 2}, 2, ()))), [1, 2, 3]) == [9, 2, 4]  #73 (line in Coconut source)
    assert outputs(pre, [1, 2])[1] == 1  #74 (line in Coconut source)
    assert outputs(delay(2, 0), [1, 2, 3, 4, 5]) == [0, 0, 1, 2, 3] == outputs(delay(1.5, 0), [1, 2, 3, 4, 5])  #75 (line in Coconut source)
    assert outputs(delay(0, 9), [1, 2]) == [1, 2] and "Negative" in str(raised(lambda: delay(-1, 0)))  #76 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_time_and_delays)  #71 (line in Coconut source)


def adding(_: int, x: int, dt: float, y: float) -> float:  #79 (line in Coconut source)
    return y + x * dt  #79 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(adding)  #79 (line in Coconut source)


def test_integration() -> None:  #82 (line in Coconut source)
    assert outputs(integral, [1, 2, 3], 0.5) == [0, 0.5, 1.5] and outputs(imIntegral(10), [1, 2, 3], 0.5) == [  #83 (line in Coconut source)
        10, 11, 12.5]  #84 (line in Coconut source)
    assert outputs(trapezoidIntegral, [0, 1, 2]) == [0, 0.5, 2] and outputs(derivative, [0, 1, 4], 0.5) == [0, 2, 6]  #86 (line in Coconut source)
    assert outputs(integral, [V2(1, 2), V2(3, 4), V2(0, 0)]) == [V2(0, 0), V2(1, 2), V2(4, 6)]  #87 (line in Coconut source)
    assert outputs(integral, [(1, V2(1, 2)),] * 2) == [(0, V2(0, 0)), (1, V2(1, 2))]  #88 (line in Coconut source)
    assert outputs(impulseIntegral, [(1, noEvent), (1, Event(10)), (1, noEvent)]) == [0, 11, 12]  #89 (line in Coconut source)
    assert happened(count, [noEvent, Event("a"), Event("b")]) == [(1, 1), (2, 2)]  #90 (line in Coconut source)
    assert outputs(iterFrom(adding, 0), [1, 2, 3]) == [0, 2, 5]  #91 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_integration)  #82 (line in Coconut source)


def test_event_sources() -> None:  #94 (line in Coconut source)
    assert happened(now("a"), range(3)) == [(0, "a"),] and happened(never, range(3)) == []  #95 (line in Coconut source)
    assert happened(after(1.2, "a"), range(5)) == [(2, "a"),] and happened(after(0, "a"), range(2)) == [(0, "a"),]  #96 (line in Coconut source)
    assert happened(repeatedly(2, "a"), range(7)) == [(2, "a"), (4, "a"), (6, "a")]  #97 (line in Coconut source)
    assert happened(afterEach([(1, "a"), (0.2, "b"), (1, "c")]), range(5)) == [(1, "a"), (2, "b"), (3, "c")]  #98 (line in Coconut source)
    assert happened(afterEachCat([(1.1, "a"), (0.2, "b"), (1, "c")]), range(5)) == [(2, ["a", "b"]), (3, ["c",])]  #99 (line in Coconut source)
    assert "Non-positive" in str(raised(lambda: repeatedly(0, "a")))  #100 (line in Coconut source)
    assert "Negative" in str(raised(lambda: outputs(after(-1, "a"), [1, 2])))  #101 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_event_sources)  #94 (line in Coconut source)


def test_event_functions() -> None:  #104 (line in Coconut source)
    events = [Event(1), Event(2), noEvent, Event(3), noEvent, noEvent]  #105 (line in Coconut source)
    assert happened(delayEvent(2), events) == [(2, 1), (3, 2), (5, 3)]  #106 (line in Coconut source)
    assert happened(delayEventCat(1.5), events, 0.5) == [(1.5, [1,]), (2, [2,])]  #107 (line in Coconut source)
    assert happened(edge, [True, False, True, True]) == [(2, ()),] and happened(iEdge(False), [True, False]) == [  #108 (line in Coconut source)
        (0, ()),]  #109 (line in Coconut source)
    assert happened(edgeTag("up"), [False, True]) == [(1, "up"),]  #111 (line in Coconut source)
    assert happened(edgeJust, [Just(1), nothing, Just(2), Just(3)]) == [(2, 2),]  #112 (line in Coconut source)
    assert happened(edgeBy(lambda x, y: Just(y - x) if y > x else nothing, 0), [1, 1, 3]) == [(0, 1), (2, 2)]  #113 (line in Coconut source)
    assert happened(notYet, events) == [(1, 2), (3, 3)] and happened(once, events) == [(0, 1),]  #114 (line in Coconut source)
    assert happened(takeEvents(2), events) == [(0, 1), (1, 2)] and happened(dropEvents(2), events) == [(3, 3),]  #115 (line in Coconut source)
    assert happened(snap, "abc") == [(0, "a"),] and happened(snapAfter(1), "abc") == [(1, "b"),]  #116 (line in Coconut source)
    assert happened(sample(2), "abcde") == [(2, "c"), (4, "e")]  #117 (line in Coconut source)
    assert happened(sampleWindow(2, 1), "abcd") == [(1, ["b",]), (2, ["b", "c"]), (3, ["c", "d"])]  #118 (line in Coconut source)
    assert happened(recur(after(2, "a")), range(7)) == [(2, "a"), (4, "a"), (6, "a")]  #119 (line in Coconut source)
    assert happened((andThenE)(after(1, "a"), after(2, "b")), range(6)) == [(1, "a"), (3, "b")]  #120 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_event_functions)  #104 (line in Coconut source)


def test_holding() -> None:  #123 (line in Coconut source)
    events = [noEvent, Event(1), noEvent, Event(5)]  #124 (line in Coconut source)
    changes = [e.__fmap__(lambda x: (_coconut_complex_partial(_coconut.operator.add, {1: x}, 2, ()))) for e in events]  #125 (line in Coconut source)
    assert outputs(hold(0), events) == [0, 1, 1, 5] and outputs(dHold(0), events) == [0, 0, 1, 1]  #126 (line in Coconut source)
    assert outputs(trackAndHold(0), [nothing, Just(2), nothing]) == [0, 2, 2]  #127 (line in Coconut source)
    assert outputs(dTrackAndHold(0), [nothing, Just(2), nothing]) == [0, 0, 2]  #128 (line in Coconut source)
    assert happened(accum(10), changes) == [(1, 11), (3, 16)] and outputs(accumHold(10), changes) == [10, 11, 11, 16]  #129 (line in Coconut source)
    assert outputs(dAccumHold(10), changes) == [10, 10, 11, 11] and outputs(accumHoldBy((_coconut_minus), 0), events) == [  #130 (line in Coconut source)
        0, -1, -1, -6]  #131 (line in Coconut source)
    assert happened(accumBy((_coconut.operator.add), 0), events) == [(1, 1), (3, 6)] and outputs(dAccumHoldBy((_coconut.operator.add), 0), events) == [  #133 (line in Coconut source)
        0, 0, 1, 1]  #134 (line in Coconut source)
    def _coconut_lambda_0(n: int, x: int):  #136 (line in Coconut source)
        return (n + x, Just(n) if x > 1 else nothing)  #136 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_0, None, lambda: {"int": lambda: int})  #136 (line in Coconut source)



    assert happened(accumFilter((_coconut_lambda_0), 0), events) == [  #136 (line in Coconut source)
        (3, 1),]  #137 (line in Coconut source)
    assert outputs(sscan((_coconut.operator.add), 1), [1, 2]) == [2, 4]  #139 (line in Coconut source)
    @_coconut_tco  #140 (line in Coconut source)
    def _coconut_lambda_1(n: int, x: int):  #141 (line in Coconut source)
        if x > n:  #141 (line in Coconut source)
            return _coconut_tail_call_of(Just)((n + 1, x))  #141 (line in Coconut source)
        return nothing  #141 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_1, None,  #140 (line in Coconut source)
        lambda: {"int": lambda: int})  #141 (line in Coconut source)



    assert (  #140 (line in Coconut source)
        outputs(sscanPrim((_coconut_lambda_1), 0, -1), [0, 1, 1, 2])  #141 (line in Coconut source)
        == [-1, 1, 1, 2])  #142 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_holding)  #123 (line in Coconut source)


def test_switches() -> None:  #146 (line in Coconut source)
    until_two = (_coconut_op_U26_U26_U26)(integral, after(2, 100))  #147 (line in Coconut source)
    from_there = lambda x: (andThen)((_coconut_op_U26_U26_U26)(constant(x), identity), (lambda pair: pair))  #148 (line in Coconut source)
    assert outputs(switch(until_two, constant), [1,] * 5) == [0, 1, 100, 100, 100]  #149 (line in Coconut source)
    assert outputs(dSwitch(until_two, constant), [1,] * 5) == [0, 1, 2, 100, 100]  #150 (line in Coconut source)
# what it's switched to starts with the input of that moment
    assert outputs(switch(until_two, const(integral)), [1, 2, 3, 4, 5]) == [0, 1, 0, 3, 7]  #152 (line in Coconut source)
    assert outputs(from_there(1), [2,]) == [(1, 2),]  #153 (line in Coconut source)
    replaced = [(1, noEvent), (1, noEvent), (1, Event((_coconut_complex_partial(_coconut.operator.mul, {1: 10}, 2, ())))), (2, noEvent)]  #154 (line in Coconut source)
    assert outputs(rSwitch(integral), replaced) == [0, 1, 10, 20] and outputs(drSwitch(integral), replaced) == [  #155 (line in Coconut source)
        0, 1, 2, 20]  #156 (line in Coconut source)
# going on with what was there, twice as fast
    if TYPE_CHECKING:  #159 (line in Coconut source)
        _coconut_lambda_2 = (lambda _coconut_lambda_arg_0: ([(Event("big") if y == 2 else noEvent) for [_coconut_wildcard, y] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #159 (line in Coconut source)
    else:  #159 (line in Coconut source)
        @_coconut_tco  #159 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #159 (line in Coconut source)
        def _coconut_lambda_2(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #159 (line in Coconut source)
            _coconut_match_check_0 = False  #159 (line in Coconut source)
            if TYPE_CHECKING:  #159 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_sentinel  #159 (line in Coconut source)
                y = _coconut_sentinel  #159 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #159 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #159 (line in Coconut source)
            if _coconut_match_args_len == 1:  #159 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #159 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_0) == 2):  #159 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_0[1]  #159 (line in Coconut source)
                    if not _coconut_match_kwargs:  #159 (line in Coconut source)
                        _coconut_match_check_0 = True  #159 (line in Coconut source)
            if _coconut_match_check_0:  #159 (line in Coconut source)
                y = _coconut_match_set_name_y  #159 (line in Coconut source)
            if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #159 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'big = SF.__arr__((def ((_, y)) => Event("big") if y == 2 else noEvent))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #159 (line in Coconut source)
            if _coconut_match_check_0 is False:  #159 (line in Coconut source)
                raise _coconut_FunctionMatchError('big = SF.__arr__((def ((_, y)) => Event("big") if y == 2 else noEvent))', _coconut_match_args, _coconut_match_kwargs)  #159 (line in Coconut source)
            if y == 2:  #159 (line in Coconut source)
                return _coconut_tail_call_of(Event)("big")  #159 (line in Coconut source)
            return noEvent  #159 (line in Coconut source)

    big = SF.__arr__((((lambda _coconut_lambda_arg_0: ([(Event("big") if y == 2 else noEvent) for [_coconut_wildcard, y] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_2)))  #159 (line in Coconut source)
    doubled = lambda sf, _: (andThen)(sf, (_coconut_complex_partial(_coconut.operator.mul, {1: 2}, 2, ())))  #160 (line in Coconut source)
    assert outputs(kSwitch(integral, big, doubled), [1,] * 5) == [0, 1, 4, 6, 8]  #161 (line in Coconut source)
    assert outputs(dkSwitch(integral, big, doubled), [1,] * 5) == [0, 1, 2, 6, 8]  #162 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_switches)  #146 (line in Coconut source)


def test_collections() -> None:  #165 (line in Coconut source)
    assert outputs(parB([integral, identity]), [1, 2]) == [[0, 1], [1, 2]]  #166 (line in Coconut source)
    assert outputs(parB({"a": integral, "b": (_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ()))}), [1, 2]) == [{"a": 0, "b": 2}, {"a": 1, "b": 3}]  #167 (line in Coconut source)
    assert outputs(parZ([integral, identity]), [[1, 2], [3, 4]]) == [[0, 2], [1, 4]]  #168 (line in Coconut source)
    assert outputs(parC(integral), [[1, 2], [1, 2]]) == [[0, 0], [1, 2]]  #169 (line in Coconut source)
    assert "too short" in str(raised(lambda: outputs(parZ([identity, identity]), [[1,],])))  #170 (line in Coconut source)
# what's over 1 is taken out, and the others go on
    if TYPE_CHECKING:  #172 (line in Coconut source)
        _coconut_lambda_3 = (lambda _coconut_lambda_arg_0: ([(Event([y < 2 for y in ys]) if any((y >= 2 for y in ys)) else noEvent) for [_coconut_wildcard, ys] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #172 (line in Coconut source)
    else:  #172 (line in Coconut source)
        @_coconut_tco  #172 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #172 (line in Coconut source)
        def _coconut_lambda_3(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #172 (line in Coconut source)
            _coconut_match_check_1 = False  #172 (line in Coconut source)
            if TYPE_CHECKING:  #172 (line in Coconut source)
                _coconut_match_set_name_ys = _coconut_sentinel  #172 (line in Coconut source)
                ys = _coconut_sentinel  #172 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #172 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #172 (line in Coconut source)
            if _coconut_match_args_len == 1:  #172 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0]  #172 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list) or _coconut.isinstance(_coconut_match_temp_1, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_1) == 2):  #172 (line in Coconut source)
                    _coconut_match_set_name_ys = _coconut_match_temp_1[1]  #172 (line in Coconut source)
                    if not _coconut_match_kwargs:  #172 (line in Coconut source)
                        _coconut_match_check_1 = True  #172 (line in Coconut source)
            if _coconut_match_check_1:  #172 (line in Coconut source)
                ys = _coconut_match_set_name_ys  #172 (line in Coconut source)
            if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_1, _coconut.str_like_types)):  #172 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'any_big = SF.__arr__((def ((_, ys)) => Event([y < 2 for y in ys]) if any(y >= 2 for y in ys) else noEvent))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #172 (line in Coconut source)
            if _coconut_match_check_1 is False:  #172 (line in Coconut source)
                raise _coconut_FunctionMatchError('any_big = SF.__arr__((def ((_, ys)) => Event([y < 2 for y in ys]) if any(y >= 2 for y in ys) else noEvent))', _coconut_match_args, _coconut_match_kwargs)  #172 (line in Coconut source)
            if any((y >= 2 for y in ys)):  #172 (line in Coconut source)
                return _coconut_tail_call_of(Event)([y < 2 for y in ys])  #172 (line in Coconut source)
            return noEvent  #172 (line in Coconut source)

    any_big = SF.__arr__((((lambda _coconut_lambda_arg_0: ([(Event([y < 2 for y in ys]) if any((y >= 2 for y in ys)) else noEvent) for [_coconut_wildcard, ys] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_3)))  #172 (line in Coconut source)
    remaining = lambda sfs, keep: parB([sf for sf, kept in zip(sfs, keep) if kept])  #173 (line in Coconut source)
    speeds = [integral, (andThen)(integral, (_coconut_complex_partial(_coconut.operator.mul, {1: 2}, 2, ())))]  #174 (line in Coconut source)
    assert outputs(pSwitchB(speeds, any_big, remaining), [1,] * 3) == [[0, 0], [1,], [2,]]  #175 (line in Coconut source)
    assert outputs(dpSwitchB(speeds, any_big, remaining), [1,] * 3) == [[0, 0], [1, 2], [2,]]  #176 (line in Coconut source)
    added = [(1, noEvent), (1, Event(lambda sfs: [*sfs, integral])), (1, noEvent)]  #177 (line in Coconut source)
    assert outputs(rpSwitchB([integral,]), added) == [[0,], [1, 0], [2, 1]]  #178 (line in Coconut source)
    assert outputs(drpSwitchB([integral,]), added) == [[0,], [1,], [2, 1]]  #179 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_collections)  #165 (line in Coconut source)


def test_conditional() -> None:  #182 (line in Coconut source)
    xs = [1, 1, -1, 1, 1]  #183 (line in Coconut source)
    assert outputs(provided((_coconut_complex_partial(_coconut.operator.gt, {1: 0}, 2, ())), integral, constant("no")), xs) == [0, 1, "no", 0, 1]  #184 (line in Coconut source)
    assert outputs(pause("not yet", (_coconut_complex_partial(_coconut.operator.lt, {1: 0}, 2, ())), integral), [-1, 1, 1, -1, 1]) == ["not yet", 0, 1, 1, 2]  #185 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_conditional)  #182 (line in Coconut source)


def test_loops() -> None:  #188 (line in Coconut source)
    if TYPE_CHECKING:  #189 (line in Coconut source)
        _coconut_lambda_4 = (lambda _coconut_lambda_arg_0: ([((x + n, n + 1)) for [x, n] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #189 (line in Coconut source)
    else:  #189 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #189 (line in Coconut source)
        def _coconut_lambda_4(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #189 (line in Coconut source)
            _coconut_match_check_2 = False  #189 (line in Coconut source)
            if TYPE_CHECKING:  #189 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #189 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_sentinel  #189 (line in Coconut source)
                x = _coconut_sentinel  #189 (line in Coconut source)
                n = _coconut_sentinel  #189 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #189 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #189 (line in Coconut source)
            if _coconut_match_args_len == 1:  #189 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0]  #189 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list) or _coconut.isinstance(_coconut_match_temp_2, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_2) == 2):  #189 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_2[0]  #189 (line in Coconut source)
                    _coconut_match_set_name_n = _coconut_match_temp_2[1]  #189 (line in Coconut source)
                    if not _coconut_match_kwargs:  #189 (line in Coconut source)
                        _coconut_match_check_2 = True  #189 (line in Coconut source)
            if _coconut_match_check_2:  #189 (line in Coconut source)
                x = _coconut_match_set_name_x  #189 (line in Coconut source)
                n = _coconut_match_set_name_n  #189 (line in Coconut source)
            if _coconut_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_2, _coconut.str_like_types)):  #189 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'counting = SF.__arr__(def ((x, n)) => (x + n, n + 1))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #189 (line in Coconut source)
            if _coconut_match_check_2 is False:  #189 (line in Coconut source)
                raise _coconut_FunctionMatchError('counting = SF.__arr__(def ((x, n)) => (x + n, n + 1))', _coconut_match_args, _coconut_match_kwargs)  #189 (line in Coconut source)
            return (x + n, n + 1)  #189 (line in Coconut source)

    counting = SF.__arr__(((lambda _coconut_lambda_arg_0: ([((x + n, n + 1)) for [x, n] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_4))  #189 (line in Coconut source)
    assert outputs(loopPre(0, counting), [10, 10, 10]) == [10, 11, 12]  #190 (line in Coconut source)
    if TYPE_CHECKING:  #191 (line in Coconut source)
        _coconut_lambda_5 = (lambda _coconut_lambda_arg_0: ([((size, rate * (1 + size))) for [rate, size] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #191 (line in Coconut source)
    else:  #191 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #191 (line in Coconut source)
        def _coconut_lambda_5(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #191 (line in Coconut source)
            _coconut_match_check_3 = False  #191 (line in Coconut source)
            if TYPE_CHECKING:  #191 (line in Coconut source)
                _coconut_match_set_name_rate = _coconut_sentinel  #191 (line in Coconut source)
                _coconut_match_set_name_size = _coconut_sentinel  #191 (line in Coconut source)
                rate = _coconut_sentinel  #191 (line in Coconut source)
                size = _coconut_sentinel  #191 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #191 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #191 (line in Coconut source)
            if _coconut_match_args_len == 1:  #191 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0]  #191 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_3, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_3, _coconut.list) or _coconut.isinstance(_coconut_match_temp_3, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_3) == 2):  #191 (line in Coconut source)
                    _coconut_match_set_name_rate = _coconut_match_temp_3[0]  #191 (line in Coconut source)
                    _coconut_match_set_name_size = _coconut_match_temp_3[1]  #191 (line in Coconut source)
                    if not _coconut_match_kwargs:  #191 (line in Coconut source)
                        _coconut_match_check_3 = True  #191 (line in Coconut source)
            if _coconut_match_check_3:  #191 (line in Coconut source)
                rate = _coconut_match_set_name_rate  #191 (line in Coconut source)
                size = _coconut_match_set_name_size  #191 (line in Coconut source)
            if _coconut_match_check_3 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_3, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_3, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_3, _coconut.str_like_types)):  #191 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'growing = SF.__arr__(def ((rate, size)) => (size, rate * (1 + size)))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #191 (line in Coconut source)
            if _coconut_match_check_3 is False:  #191 (line in Coconut source)
                raise _coconut_FunctionMatchError('growing = SF.__arr__(def ((rate, size)) => (size, rate * (1 + size)))', _coconut_match_args, _coconut_match_kwargs)  #191 (line in Coconut source)
            return (size, rate * (1 + size))  #191 (line in Coconut source)

    growing = SF.__arr__(((lambda _coconut_lambda_arg_0: ([((size, rate * (1 + size))) for [rate, size] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_5))  #191 (line in Coconut source)
    assert outputs(loopIntegral(growing), [1,] * 4) == [0, 1, 3, 7]  #192 (line in Coconut source)
    if TYPE_CHECKING:  #193 (line in Coconut source)
        _coconut_lambda_6 = (lambda _coconut_lambda_arg_0: ([(((lambda: again() + x), 10)) for [x, again] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #193 (line in Coconut source)
    else:  #193 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #193 (line in Coconut source)
        def _coconut_lambda_6(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #193 (line in Coconut source)
            _coconut_match_check_4 = False  #193 (line in Coconut source)
            if TYPE_CHECKING:  #193 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #193 (line in Coconut source)
                _coconut_match_set_name_again = _coconut_sentinel  #193 (line in Coconut source)
                x = _coconut_sentinel  #193 (line in Coconut source)
                again = _coconut_sentinel  #193 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #193 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #193 (line in Coconut source)
            if _coconut_match_args_len == 1:  #193 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0]  #193 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_4, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_4, _coconut.list) or _coconut.isinstance(_coconut_match_temp_4, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_4) == 2):  #193 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_4[0]  #193 (line in Coconut source)
                    _coconut_match_set_name_again = _coconut_match_temp_4[1]  #193 (line in Coconut source)
                    if not _coconut_match_kwargs:  #193 (line in Coconut source)
                        _coconut_match_check_4 = True  #193 (line in Coconut source)
            if _coconut_match_check_4:  #193 (line in Coconut source)
                x = _coconut_match_set_name_x  #193 (line in Coconut source)
                again = _coconut_match_set_name_again  #193 (line in Coconut source)
            if _coconut_match_check_4 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_4, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_4, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_4, _coconut.str_like_types)):  #193 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'assert outputs(loop(SF.__arr__(def ((x, again)) => ((() => again() + x), 10))), [1, 2]) |> map$(f => f()) |> list == [11, 12]\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #193 (line in Coconut source)
            if _coconut_match_check_4 is False:  #193 (line in Coconut source)
                raise _coconut_FunctionMatchError('assert outputs(loop(SF.__arr__(def ((x, again)) => ((() => again() + x), 10))), [1, 2]) |> map$(f => f()) |> list == [11, 12]', _coconut_match_args, _coconut_match_kwargs)  #193 (line in Coconut source)
            return ((lambda: again() + x), 10)  #193 (line in Coconut source)

    assert (list)((map)(lambda f: f(), outputs(loop(SF.__arr__(((lambda _coconut_lambda_arg_0: ([(((lambda: again() + x), 10)) for [x, again] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_6))), [1, 2]))) == [11, 12]  #193 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_loops)  #188 (line in Coconut source)


def test_random() -> None:  #196 (line in Coconut source)
    values = outputs(noise(float, mkStdGen(1)), range(100))  #197 (line in Coconut source)
    assert len(set(values)) == 100 and all((0 <= x < 1 for x in values))  #198 (line in Coconut source)
# it can be run again, for the same values
    assert outputs(noiseR((1, 6), mkStdGen(1)), range(20)) == outputs(noiseR((1, 6), mkStdGen(1)), range(20))  #200 (line in Coconut source)
    assert 150 < len(happened(occasionally(mkStdGen(1), 5, ()), range(1000))) < 210  #201 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_random)  #196 (line in Coconut source)


def test_proc() -> None:  #204 (line in Coconut source)
    @proc  #205 (line in Coconut source)
    async def falling(gravity: float) -> (_coconut.typing.Tuple[float, float]):  #206 (line in Coconut source)
        speed = await integral(gravity)  #207 (line in Coconut source)
        height = await integral(speed)  #208 (line in Coconut source)
        return (height, speed)  #209 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(falling, None, lambda: {"float": lambda: float, "_coconut": lambda: _coconut})  #205 (line in Coconut source)


    assert outputs(falling, [2,] * 4) == [(0, 0), (0, 2), (2, 4), (6, 6)]  #211 (line in Coconut source)
# it's a signal function like any other, and can be used again
    assert outputs((_coconut_op_U26_U26_U26)((andThen)(falling, (_coconut.operator.itemgetter((0)))), falling), [2,] * 3)[-1] == (2, (2, 4))  #213 (line in Coconut source)

    @proc  #215 (line in Coconut source)
    async def outer(x: int) -> float:  #216 (line in Coconut source)
        return (await falling(x))[1] + await iPre(0)(x)  #216 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(outer, None, lambda: {"int": lambda: int, "float": lambda: float})  #215 (line in Coconut source)


    assert outputs(outer, [2,] * 3) == [0, 4, 6]  #217 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_proc)  #204 (line in Coconut source)


def test_proc_control() -> None:  #220 (line in Coconut source)
    @proc  #221 (line in Coconut source)
    async def branching(x: int) -> T.Any:  #222 (line in Coconut source)
        if x > 0:  #223 (line in Coconut source)
            return await integral(x)  #224 (line in Coconut source)
        return "no"  #225 (line in Coconut source)

# (like left, no time passes for a branch that isn't taken)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(branching, None, lambda: {"int": lambda: int, "T": lambda: T})  #221 (line in Coconut source)


    assert outputs(branching, [1, 0, 1, 1]) == [0, "no", 1, 2]  #228 (line in Coconut source)

    @proc  #230 (line in Coconut source)
    async def each(xs: _coconut.typing.Sequence[int]) -> T.List[int]:  #231 (line in Coconut source)
        return [await integral(x) for x in xs]  #231 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(each, None, lambda: {"_coconut": lambda: _coconut, "int": lambda: int, "T": lambda: T})  #230 (line in Coconut source)


    assert outputs(each, [[1, 2], [1, 2], [1,], [1, 2]]) == [[0, 0], [1, 2], [2,], [3, 4]]  #232 (line in Coconut source)

    async def helper(x: int) -> int:  #234 (line in Coconut source)
        return await integral(x) + 1  #234 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(helper, None, lambda: {"int": lambda: int})  #234 (line in Coconut source)


    @proc  #236 (line in Coconut source)
    async def helped(x: int) -> (_coconut.typing.Tuple[int, int]):  #237 (line in Coconut source)
        return (await helper(x), await helper(x * 10))  #237 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(helped, None, lambda: {"int": lambda: int, "_coconut": lambda: _coconut})  #236 (line in Coconut source)


    assert outputs(helped, [1, 1]) == [(1, 1), (2, 11)]  #238 (line in Coconut source)
    assert "only signal functions" in str(raised(lambda: outputs(proc(wrong), [1,])))  #239 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_proc_control)  #220 (line in Coconut source)


async def wrong(x: int) -> T.Any:  #242 (line in Coconut source)
    return await IO(lambda: x)  #242 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(wrong)  #242 (line in Coconut source)


def test_reactimate() -> None:  #245 (line in Coconut source)
    @do  #246 (line in Coconut source)
    async def go() -> IO[T.List[T.Any]]:  #247 (line in Coconut source)
        seen = await newIORef([])  #248 (line in Coconut source)
        clock = await newIORef(0)  #249 (line in Coconut source)

        @do  #251 (line in Coconut source)
        async def sense(_: bool) -> IO[T.Any]:  #252 (line in Coconut source)
            await modifyIORef(clock, (_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())))  #253 (line in Coconut source)
            n = await readIORef(clock)  #254 (line in Coconut source)
            return pure((0.5, Just(n) if n % 2 else nothing))  #255 (line in Coconut source)


        if not TYPE_CHECKING: _coconut_lazy_annotate_def(sense, None, lambda: {"bool": lambda: bool, "IO": lambda: IO, "T": lambda: T})  #251 (line in Coconut source)


        @_coconut_tco  #257 (line in Coconut source)
        def actuate(_: bool, y: float) -> IO[bool]:  #257 (line in Coconut source)
            return _coconut_tail_call_of(modifyIORef(seen, lambda xs: [*xs, y]).__bind__)(const(pure(y > 3)))  #258 (line in Coconut source)

        if not TYPE_CHECKING: _coconut_lazy_annotate_def(actuate, None, lambda: {"bool": lambda: bool, "float": lambda: float, "IO": lambda: IO})  #257 (line in Coconut source)


        await reactimate(pure(0), sense, actuate, integral)  #260 (line in Coconut source)
        return readIORef(seen)  #261 (line in Coconut source)

# (Nothing is the same input as before)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(go, None, lambda: {"IO": lambda: IO, "T": lambda: T})  #246 (line in Coconut source)


    assert unIO(go()) == [0, 0, 0.5, 1, 2.5, 4]  #264 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_reactimate)  #245 (line in Coconut source)


def test_long_simulation() -> None:  #267 (line in Coconut source)
    ys = embed(integral, (1, _repeat((1, nothing))))  #268 (line in Coconut source)
    assert next(_islice(ys, 20000, None)) == 20000  #269 (line in Coconut source)

    @do  #271 (line in Coconut source)
    async def go() -> IO[T.Any]:  #272 (line in Coconut source)
        last = await newIORef(0)  #273 (line in Coconut source)
        await reactimate(  #274 (line in Coconut source)
            pure(1),  #275 (line in Coconut source)
            lambda _: pure((1, nothing)),  #276 (line in Coconut source)
            lambda _, y: modifyIORef(last, const(y)).__bind__(const(pure(y >= 5000))),  #277 (line in Coconut source)
            integral)  #278 (line in Coconut source)
        return readIORef(last)  #280 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(go, None, lambda: {"IO": lambda: IO, "T": lambda: T})  #271 (line in Coconut source)


    assert unIO(go()) == 5000  #282 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_long_simulation)  #267 (line in Coconut source)


def test_react() -> None:  #285 (line in Coconut source)
    @do  #286 (line in Coconut source)
    async def go() -> IO[T.Any]:  #287 (line in Coconut source)
        seen = await newIORef([])  #288 (line in Coconut source)
        actuate = lambda _, _changed, y: modifyIORef(seen, lambda xs: [*xs, y]).__bind__(const(pure(y > 1)))  #289 (line in Coconut source)
        handle = await reactInit(pure(1), actuate, integral)  #290 (line in Coconut source)
        first_done = await react(handle, (1, nothing))  #291 (line in Coconut source)
        second_done = await react(handle, (1, Just(5)))  #292 (line in Coconut source)
        return readIORef(seen).__bind__(lambda ys: pure((ys, first_done, second_done)))  #293 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(go, None, lambda: {"IO": lambda: IO, "T": lambda: T})  #286 (line in Coconut source)


    assert unIO(go()) == ([0, 1, 2], False, True)  #295 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_react)  #285 (line in Coconut source)


def test_embedding() -> None:  #298 (line in Coconut source)
    @_coconut_match_params('1 _coconut_match_arg_0')  #299 (line in Coconut source)
    def _coconut_lambda_7(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #299 (line in Coconut source)
        _coconut_match_check_5 = False  #299 (line in Coconut source)
        if TYPE_CHECKING:  #299 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #299 (line in Coconut source)
            _coconut_match_set_name_later = _coconut_sentinel  #299 (line in Coconut source)
            x = _coconut_sentinel  #299 (line in Coconut source)
            later = _coconut_sentinel  #299 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #299 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #299 (line in Coconut source)
        if _coconut_match_args_len == 1:  #299 (line in Coconut source)
            _coconut_match_temp_5 = _coconut_match_args[0]  #299 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_match_temp_5, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_5, _coconut.list) or _coconut.isinstance(_coconut_match_temp_5, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_5) == 2):  #299 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_5[0]  #299 (line in Coconut source)
                _coconut_match_set_name_later = _coconut_match_temp_5[1]  #299 (line in Coconut source)
                if not _coconut_match_kwargs:  #299 (line in Coconut source)
                    _coconut_match_check_5 = True  #299 (line in Coconut source)
        if _coconut_match_check_5:  #299 (line in Coconut source)
            x = _coconut_match_set_name_x  #299 (line in Coconut source)
            later = _coconut_match_set_name_later  #299 (line in Coconut source)
        if _coconut_match_check_5 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_5, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_5, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_5, _coconut.str_like_types)):  #299 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'assert deltaEncode(1, "aab") |> (def ((x, later)) => (x, list(later))) == ("a", [(1, nothing), (1, Just("b"))])\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #299 (line in Coconut source)
        if _coconut_match_check_5 is False:  #299 (line in Coconut source)
            raise _coconut_FunctionMatchError('assert deltaEncode(1, "aab") |> (def ((x, later)) => (x, list(later))) == ("a", [(1, nothing), (1, Just("b"))])', _coconut_match_args, _coconut_match_kwargs)  #299 (line in Coconut source)
        return (x, list(later))  #299 (line in Coconut source)

    assert ((_coconut_lambda_7))(deltaEncode(1, "aab")) == ("a", [(1, nothing), (1, Just("b"))])  #299 (line in Coconut source)
    assert "Empty" in str(raised(lambda: deltaEncode(1, [])))  #300 (line in Coconut source)
    inner = (1, [(1, nothing),] * 4)  #301 (line in Coconut source)
    assert (  #302 (line in Coconut source)
        outputs(embedSynch(integral, inner), [2,] * 4) == [0, 2, 4, 4]  #303 (line in Coconut source)
        and outputs(embedSynch(integral, inner), [0.5,] * 4) == [0, 0, 1, 1])  #304 (line in Coconut source)
    y, future = evalAtZero(integral, 5)  #306 (line in Coconut source)
    assert y == 0 and evalAt(future, 2, 0)[0] == 10  #307 (line in Coconut source)
    assert outputs(evalFuture(integral, 5, 2)[1], [1, 1]) == [10, 11]  #308 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_embedding)  #298 (line in Coconut source)


def test_tasks() -> None:  #311 (line in Coconut source)
    @do  #312 (line in Coconut source)
    async def lights() -> Task[T.Any, str, int]:  #313 (line in Coconut source)
        await sleepT(2, "red")  #314 (line in Coconut source)
        now_ = await snapT  #315 (line in Coconut source)
        await sleepT(1, "green")  #316 (line in Coconut source)
        return pure(now_)  #317 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(lights, None, lambda: {"Task": lambda: Task, "T": lambda: T, "str": lambda: str, "int": lambda: int})  #312 (line in Coconut source)


    assert outputs(runTask(lights()), range(5)) == [Left("red"), Left("red"), Left("green"), Right(2), Right(2)]  #319 (line in Coconut source)
    ys, events = (zip)(*outputs(taskToSF(lights()), range(5)))  #320 (line in Coconut source)
    assert (  #321 (line in Coconut source)
        ys == ("red", "red", "green", "green", "green") and events[3] == Event(2) and not any(map(isEvent, events[:3])))  #322 (line in Coconut source)

    @do  #325 (line in Coconut source)
    async def blinking() -> Task[T.Any, str, T.Any]:  #326 (line in Coconut source)
        await sleepT(1, "on")  #327 (line in Coconut source)
        await sleepT(1, "off")  #328 (line in Coconut source)
        return blinking()  #329 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(blinking, None, lambda: {"Task": lambda: Task, "T": lambda: T, "str": lambda: str})  #325 (line in Coconut source)


    assert outputs(runTask_(blinking()), range(5)) == ["on", "off", "on", "off", "on"]  #331 (line in Coconut source)
    assert outputs(runTask(timeOut(blinking(), 2)), range(4))[-2:] == [Right(nothing),] * 2  #332 (line in Coconut source)
    assert outputs(runTask(timeOut(lights(), 9)), range(4))[-1] == Right(Just(2))  #333 (line in Coconut source)
    assert outputs(runTask(abortWhen(constT("x"), after(1, "stop"))), range(3)) == [  #334 (line in Coconut source)
        Left("x"), Right(Right("stop")), Right(Right("stop"))]  #335 (line in Coconut source)
    assert "terminated" in str(raised(lambda: outputs(runTask_(lights()), range(5))))  #337 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_tasks)  #311 (line in Coconut source)
