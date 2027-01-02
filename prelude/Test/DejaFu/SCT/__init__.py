#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xd6234e0b

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../../prelude-source/Test/DejaFu/SCT/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Test.DejaFu.SCT: systematic concurrency testing, which finds all of the results
that a concurrent program can have.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev144', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__)))))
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
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-3])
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
from __coconut__ import *  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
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



if TYPE_CHECKING:  #6 (line in Coconut source)
    import typing as T  #6 (line in Coconut source)
else:  #6 (line in Coconut source)
    try:  #6 (line in Coconut source)
        T = _coconut.typing  #6 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #6 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #6 (line in Coconut source)

from prelude.base.io import IO  #8 (line in Coconut source)
from prelude.base.io import unIO  #8 (line in Coconut source)
from prelude.base.types import Either  #9 (line in Coconut source)
from prelude.base.types import Left  #9 (line in Coconut source)
from prelude.base.types import Right  #9 (line in Coconut source)
from prelude.base.types import either  #9 (line in Coconut source)
from prelude.Test.DejaFu.Conc import Program  #10 (line in Coconut source)
from prelude.Test.DejaFu.Conc import _execute  #10 (line in Coconut source)
from prelude.Test.DejaFu.Conc import _prepare  #10 (line in Coconut source)
from prelude.Test.DejaFu.Conc import showCondition  #10 (line in Coconut source)
from prelude.Test.DejaFu.Schedule import Scheduler  #11 (line in Coconut source)
from prelude.Test.DejaFu.SCT.Internal import _Exploring  #12 (line in Coconut source)
from prelude.Test.DejaFu.SCT.Internal import _Point  #12 (line in Coconut source)
from prelude.Test.DejaFu.SCT.Internal import _Simplifier  #12 (line in Coconut source)
from prelude.Test.DejaFu.SCT.Internal import _Weighted  #12 (line in Coconut source)
from prelude.Test.DejaFu.SCT.Internal import _conservatively  #12 (line in Coconut source)
from prelude.Test.DejaFu.SCT.Internal import _explore  #12 (line in Coconut source)
from prelude.Test.DejaFu.SCT.Internal import _first_point  #12 (line in Coconut source)
from prelude.Test.DejaFu.SCT.Internal import _follow  #12 (line in Coconut source)
from prelude.Test.DejaFu.SCT.Internal import _incorporate  #12 (line in Coconut source)
from prelude.Test.DejaFu.SCT.Internal import _listed  #12 (line in Coconut source)
from prelude.Test.DejaFu.SCT.Internal import _next_prefix  #12 (line in Coconut source)
from prelude.Test.DejaFu.SCT.Internal import _out_of_bounds  #12 (line in Coconut source)
from prelude.Test.DejaFu.SCT.Internal import _races  #12 (line in Coconut source)
from prelude.Test.DejaFu.SCT.Internal import _random_scheduler  #12 (line in Coconut source)
from prelude.Test.DejaFu.SCT.Internal import _renumbered  #12 (line in Coconut source)
from prelude.Test.DejaFu.SCT.Internal import _steps  #12 (line in Coconut source)
from prelude.Test.DejaFu.SCT.Internal import _with_todo  #12 (line in Coconut source)
_coconut_star_import_0 = _coconut_star_import(_coconut.globals(), "prelude.Test.DejaFu.Settings")  # NOQA (re-exported)  #31 (line in Coconut source)
from prelude.Test.DejaFu.Settings import *  # NOQA (re-exported)  #31 (line in Coconut source)
_coconut_star_import_0.finish()  # NOQA (re-exported)  #31 (line in Coconut source)
from prelude.Test.DejaFu.Settings import Randomly  #32 (line in Coconut source)
from prelude.Test.DejaFu.Settings import Systematic  #32 (line in Coconut source)
from prelude.Test.DejaFu.Internal import tidsOf  #33 (line in Coconut source)
from prelude.Test.DejaFu.Types import Abort  #34 (line in Coconut source)
from prelude.Test.DejaFu.Types import Bounds  #34 (line in Coconut source)
from prelude.Test.DejaFu.Types import Condition  #34 (line in Coconut source)
from prelude.Test.DejaFu.Types import DiscardResultAndTrace  #34 (line in Coconut source)
from prelude.Test.DejaFu.Types import DiscardTrace  #34 (line in Coconut source)
from prelude.Test.DejaFu.Types import MemType  #34 (line in Coconut source)
from prelude.Test.DejaFu.Types import Result  #34 (line in Coconut source)
from prelude.Test.DejaFu.Types import Trace  #34 (line in Coconut source)
from prelude.Test.DejaFu.Types import sameResult  #34 (line in Coconut source)


if TYPE_CHECKING:  #47 (line in Coconut source)
    _Found = _coconut.TypeAliasType("_Found", '(_coconut.typing.Tuple[Result[T.Any], Trace])')  # type: _coconut.typing.TypeAlias  #47 (line in Coconut source)
else:  #47 (line in Coconut source)
    _Found = _coconut_type_alias('_Found', '(_coconut.typing.Tuple[Result[T.Any], Trace])', _coconut.globals())  #47 (line in Coconut source)

#: runs a program with a scheduler and its state
if TYPE_CHECKING:  #49 (line in Coconut source)
    _Run = _coconut.TypeAliasType("_Run", '_coconut.typing.Callable[[Scheduler[T.Any], T.Any], T.Any]')  # type: _coconut.typing.TypeAlias  #49 (line in Coconut source)
else:  #49 (line in Coconut source)
    _Run = _coconut_type_alias('_Run', '_coconut.typing.Callable[[Scheduler[T.Any], T.Any], T.Any]', _coconut.globals())  #49 (line in Coconut source)



def _systematic(  #52 (line in Coconut source)
    settings: Settings[T.Any],  #53 (line in Coconut source)
    bounds: Bounds,  #54 (line in Coconut source)
    start: T.Any,  #55 (line in Coconut source)
    run: _Run,  #56 (line in Coconut source)
    points: _coconut.typing.Sequence[_Point]) -> _coconut.typing.Optional[(_coconut.typing.Tuple[_coconut.typing.Optional[_Found], _coconut.typing.Sequence[_Point]])]:  #57 (line in Coconut source)
    """Explores one more schedule: its result, unless it had nothing new, and all of the points after it."""  #59 (line in Coconut source)
    following = _next_prefix(points)  #60 (line in Coconut source)
    if following is None:  #61 (line in Coconut source)
        return None  #62 (line in Coconut source)
    i, prefix, conservative, sleep = following  #63 (line in Coconut source)
    execution = run(  #64 (line in Coconut source)
        Scheduler(_coconut_partial(_explore, settings.safeIO, bounds, settings.lengthBound)),  #65 (line in Coconut source)
        _Exploring(sleep, prefix, start.cstate))  #66 (line in Coconut source)
    state = execution.state  #68 (line in Coconut source)
    if len(execution.trace) <= i:  #69 (line in Coconut source)
        return (None, _out_of_bounds(points, i, prefix[-1]))  #70 (line in Coconut source)
    steps = _steps(settings.memtype, start.cstate, execution.trace)  #71 (line in Coconut source)
    explored = _incorporate(settings.safeIO, conservative, steps, points, i)  #72 (line in Coconut source)
    if state.ignore:  #73 (line in Coconut source)
        return (None, explored)  #74 (line in Coconut source)
    choices = _listed(state.choices)  #75 (line in Coconut source)
    races = _races(  #76 (line in Coconut source)
        settings.safeIO, steps, [threads for threads, _ in choices], state.bound_kill)  #77 (line in Coconut source)
    todo = (  #79 (line in Coconut source)
        [(at, tid, False) for at, tid in races]  #80 (line in Coconut source)
        if bounds.boundPreemp is None  #81 (line in Coconut source)
        else [point for race in races for point in _conservatively(steps, race)])  #82 (line in Coconut source)
    untried = [left for _, left in choices[:len(steps)]]  #84 (line in Coconut source)
    return ((execution.result, execution.trace), _with_todo(explored, todo, untried))  #85 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_systematic)  #52 (line in Coconut source)


def _random(  #88 (line in Coconut source)
    settings: Settings[T.Any],  #89 (line in Coconut source)
    sched: Scheduler[T.Any],  #90 (line in Coconut source)
    run: _Run,  #91 (line in Coconut source)
    state: (_coconut.typing.Tuple[T.Any, int])) -> _coconut.typing.Optional[(_coconut.typing.Tuple[_coconut.typing.Optional[_Found], (_coconut.typing.Tuple[T.Any, int])])]:  #92 (line in Coconut source)
    """Tries one more random schedule."""  #94 (line in Coconut source)
    gen, left = state  #95 (line in Coconut source)
    if left <= 0:  #96 (line in Coconut source)
        return None  #97 (line in Coconut source)
    execution = run(sched, _Weighted({}, settings.lengthBound, gen))  #98 (line in Coconut source)
    return ((execution.result, execution.trace), (execution.state.gen, left - 1))  #99 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_random)  #88 (line in Coconut source)


@_coconut_tco  #102 (line in Coconut source)
def _attempts(settings: Settings[T.Any], start: T.Any, run: _Run) -> _coconut.typing.Iterable[(_coconut.typing.Optional[_Found])]:  #102 (line in Coconut source)
    """The results of the schedules to try."""  #103 (line in Coconut source)
    _coconut_case_match_to_0 = settings.way  #104 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #105 (line in Coconut source)
    if TYPE_CHECKING:  #105 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #105 (line in Coconut source)
        _coconut_match_set_name_bounds = _coconut.unmatched  #105 (line in Coconut source)
        bounds = _coconut.unmatched  #105 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Systematic if TYPE_CHECKING or _coconut_type(Systematic) is _coconut_type else _coconut_checkable(Systematic)):  #105 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, Systematic, 'Systematic', 1)  # type: _coconut_matched_fields  #105 (line in Coconut source)
        if _coconut_match_temp_0 is not None:  #105 (line in Coconut source)
            _coconut_match_set_name_bounds = _coconut_match_temp_0[0]  #105 (line in Coconut source)
            _coconut_case_match_check_0 = True  #105 (line in Coconut source)
    if _coconut_case_match_check_0:  #105 (line in Coconut source)
        bounds = _coconut_match_set_name_bounds  #105 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #105 (line in Coconut source)
        return _coconut_tail_call_of(unfold)(_coconut_partial(  #105 (line in Coconut source)
            _systematic, settings, bounds, start, run), [_first_point(  #106 (line in Coconut source)
                (t for t, thread in start.threads.items() if thread.blocked is None)),])  #107 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #110 (line in Coconut source)
        if TYPE_CHECKING:  #110 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #110 (line in Coconut source)
            _coconut_match_set_name_weigh = _coconut.unmatched  #110 (line in Coconut source)
            _coconut_match_set_name_gen = _coconut.unmatched  #110 (line in Coconut source)
            _coconut_match_set_name_n = _coconut.unmatched  #110 (line in Coconut source)
            weigh = _coconut.unmatched  #110 (line in Coconut source)
            gen = _coconut.unmatched  #110 (line in Coconut source)
            n = _coconut.unmatched  #110 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Randomly if TYPE_CHECKING or _coconut_type(Randomly) is _coconut_type else _coconut_checkable(Randomly)):  #110 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_match_fields(_coconut_case_match_to_0, Randomly, 'Randomly', 3)  # type: _coconut_matched_fields  #110 (line in Coconut source)
            if _coconut_match_temp_1 is not None:  #110 (line in Coconut source)
                _coconut_match_set_name_weigh = _coconut_match_temp_1[0]  #110 (line in Coconut source)
                _coconut_match_set_name_gen = _coconut_match_temp_1[1]  #110 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_match_temp_1[2]  #110 (line in Coconut source)
                _coconut_case_match_check_0 = True  #110 (line in Coconut source)
        if _coconut_case_match_check_0:  #110 (line in Coconut source)
            weigh = _coconut_match_set_name_weigh  #110 (line in Coconut source)
            gen = _coconut_match_set_name_gen  #110 (line in Coconut source)
            n = _coconut_match_set_name_n  #110 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #110 (line in Coconut source)
            return _coconut_tail_call_of(unfold)(_coconut_partial(  #110 (line in Coconut source)
                _random, settings, _random_scheduler(weigh), run), (gen, n))  #111 (line in Coconut source)


    if _coconut_case_match_check_0 is False:  #104 (line in Coconut source)
        if TYPE_CHECKING:  #104 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #104 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Systematic, 1)[0] or Systematic) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Randomly, 3)[0] or Randomly):  #104 (line in Coconut source)
                _coconut.match_already_handled()  #104 (line in Coconut source)
            else:  #104 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_0)  #104 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #104 (line in Coconut source)

    raise _coconut_MatchError('match settings.way:', _coconut_case_match_to_0)  #104 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_attempts)  #102 (line in Coconut source)


@_coconut_tco  #115 (line in Coconut source)
def _same(settings: Settings[T.Any], x: Result[T.Any], y: Result[T.Any]) -> bool:  #115 (line in Coconut source)
    _coconut_case_match_to_1 = (x, y)  #116 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #117 (line in Coconut source)
    if not TYPE_CHECKING:  #117 (line in Coconut source)
        _coconut_case_fact_0 = _coconut.len(_coconut_case_match_to_1) if (_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_1, "ndim", 1) != 0)) else -1  #117 (line in Coconut source)
    if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #117 (line in Coconut source)
        if TYPE_CHECKING:  #117 (line in Coconut source)
            _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #117 (line in Coconut source)
            _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_1,)))  #117 (line in Coconut source)
            _coconut_match_set_name_a = _coconut.unmatched  #117 (line in Coconut source)
            _coconut_match_set_name_b = _coconut.unmatched  #117 (line in Coconut source)
            a = _coconut.unmatched  #117 (line in Coconut source)
            b = _coconut.unmatched  #117 (line in Coconut source)
        if ((_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_1, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_1) == 2):  #117 (line in Coconut source)
            _coconut_match_temp_2 = _coconut_case_match_to_1[0]  #117 (line in Coconut source)
            _coconut_match_temp_3 = _coconut_case_match_to_1[1]  #117 (line in Coconut source)
            if (_coconut.isinstance(_coconut_match_temp_2, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right))) and (_coconut.isinstance(_coconut_match_temp_3, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right))):  #117 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_fields(_coconut_match_temp_2, Right, 'Right', 1)  # type: _coconut_matched_fields  #117 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_fields(_coconut_match_temp_3, Right, 'Right', 1)  # type: _coconut_matched_fields  #117 (line in Coconut source)
                if (_coconut_match_temp_4 is not None) and (_coconut_match_temp_5 is not None):  #117 (line in Coconut source)
                    _coconut_match_set_name_a = _coconut_match_temp_4[0]  #117 (line in Coconut source)
                    _coconut_match_set_name_b = _coconut_match_temp_5[0]  #117 (line in Coconut source)
                    _coconut_case_match_check_1 = True  #117 (line in Coconut source)
        if _coconut_case_match_check_1:  #117 (line in Coconut source)
            a = _coconut_match_set_name_a  #117 (line in Coconut source)
            b = _coconut_match_set_name_b  #117 (line in Coconut source)
        if _coconut_case_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_1, _coconut.str_like_types)):  #117 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (Right(a), Right(b))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #117 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #117 (line in Coconut source)
        if settings.equality is None:  #117 (line in Coconut source)
            return True  #117 (line in Coconut source)
        return _coconut_tail_call_of(settings.equality)(a, b)  #117 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #118 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #118 (line in Coconut source)
            if TYPE_CHECKING:  #118 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #118 (line in Coconut source)
                _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_1,)))  #118 (line in Coconut source)
                _coconut_match_set_name_a = _coconut.unmatched  #118 (line in Coconut source)
                _coconut_match_set_name_b = _coconut.unmatched  #118 (line in Coconut source)
                a = _coconut.unmatched  #118 (line in Coconut source)
                b = _coconut.unmatched  #118 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_1, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_1) == 2):  #118 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_case_match_to_1[0]  #118 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_case_match_to_1[1]  #118 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_6, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left))) and (_coconut.isinstance(_coconut_match_temp_7, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left))):  #118 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_fields(_coconut_match_temp_6, Left, 'Left', 1)  # type: _coconut_matched_fields  #118 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_fields(_coconut_match_temp_7, Left, 'Left', 1)  # type: _coconut_matched_fields  #118 (line in Coconut source)
                    if (_coconut_match_temp_8 is not None) and (_coconut_match_temp_9 is not None):  #118 (line in Coconut source)
                        _coconut_match_set_name_a = _coconut_match_temp_8[0]  #118 (line in Coconut source)
                        _coconut_match_set_name_b = _coconut_match_temp_9[0]  #118 (line in Coconut source)
                        _coconut_case_match_check_1 = True  #118 (line in Coconut source)
            if _coconut_case_match_check_1:  #118 (line in Coconut source)
                a = _coconut_match_set_name_a  #118 (line in Coconut source)
                b = _coconut_match_set_name_b  #118 (line in Coconut source)
            if _coconut_case_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_1, _coconut.str_like_types)):  #118 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (Left(a), Left(b))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #118 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #118 (line in Coconut source)
            return a == b  #118 (line in Coconut source)
    return False  #119 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_same)  #115 (line in Coconut source)


def _simpler(  #122 (line in Coconut source)
    settings: Settings[T.Any],  #123 (line in Coconut source)
    start: T.Any,  #124 (line in Coconut source)
    run: _Run,  #125 (line in Coconut source)
    found: _Found  #126 (line in Coconut source)
    ) -> _Found:  #127 (line in Coconut source)
    """simplifyExecution: a simpler execution with the same result, if there is one."""  #128 (line in Coconut source)
    result, trace = found  #129 (line in Coconut source)
    path = tuple(zip(tidsOf(trace), (action for _, _, action in trace)))  #130 (line in Coconut source)
    simplified = _Simplifier(settings.safeIO, settings.memtype, start.cstate).simplified(  #131 (line in Coconut source)
        path)  #132 (line in Coconut source)
    shown = either(showCondition, (const("_") if (__coconut_none_coalesce_0__ := settings.debugShow) is None else __coconut_none_coalesce_0__), result)  #134 (line in Coconut source)
    if simplified == path:  #135 (line in Coconut source)
        _debug(  #136 (line in Coconut source)
            settings, f"Simplifying new result '{shown}': no simplification possible!")  #137 (line in Coconut source)
        return found  #139 (line in Coconut source)
    _debug(settings, f"Simplifying new result '{shown}': OK!")  #140 (line in Coconut source)
    execution = run(Scheduler(_follow), _renumbered(  #141 (line in Coconut source)
        settings.memtype, start.forked + 1, start.names.count("IORef"), simplified))  #142 (line in Coconut source)
    if _same(settings, result, execution.result):  #144 (line in Coconut source)
        return (execution.result, execution.trace)  #145 (line in Coconut source)
    problem = f"Got a different result after simplifying: '{shown}'"  #146 (line in Coconut source)
    if settings.debugFatal:  #147 (line in Coconut source)
        raise RuntimeError("(dejafu) " + problem)  #148 (line in Coconut source)
    _debug(settings, problem)  #149 (line in Coconut source)
    return found  #150 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_simpler)  #122 (line in Coconut source)


def _debug(settings: Settings[T.Any], message: str) -> None:  #153 (line in Coconut source)
    if settings.debugPrint is not None:  #154 (line in Coconut source)
        unIO(settings.debugPrint(message))  #155 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_debug)  #153 (line in Coconut source)


def _keep(  #158 (line in Coconut source)
    settings: Settings[T.Any],  #159 (line in Coconut source)
    start: T.Any,  #160 (line in Coconut source)
    run: _Run,  #161 (line in Coconut source)
    seen: T.List[Result[T.Any]],  #162 (line in Coconut source)
    found: _Found) -> _coconut.typing.Iterable[_Found]:  #163 (line in Coconut source)
    """What to give back of a result, which might be nothing."""  #165 (line in Coconut source)
    result, trace = found  #166 (line in Coconut source)
    discard = None if settings.discard is None else settings.discard(result)  #167 (line in Coconut source)
    if result == Left(Abort()) and not settings.showAborts:  #168 (line in Coconut source)
        return []  #169 (line in Coconut source)
    elif discard == DiscardResultAndTrace():  #170 (line in Coconut source)
        return []  #171 (line in Coconut source)
    elif settings.equality is not None:  #172 (line in Coconut source)
        if any((_same(settings, result, other) for other in seen)):  #173 (line in Coconut source)
            return []  #174 (line in Coconut source)
        seen.append(result)  # NOQA (what's been seen, while looking for results)  #175 (line in Coconut source)
    if discard == DiscardTrace():  #176 (line in Coconut source)
        return [(result, ()),]  #177 (line in Coconut source)
    return [_simpler(settings, start, run, found) if settings.simplify else found,]  #178 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_keep)  #158 (line in Coconut source)


@_coconut_tco  #181 (line in Coconut source)
def _search(settings: Settings[T.Any], program: Program[T.Any]) -> T.List[_Found]:  #181 (line in Coconut source)
    if TYPE_CHECKING:  #182 (line in Coconut source)
        _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([(_results(settings, program, start)) for [start, _coconut_wildcard] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #184 (line in Coconut source)
    else:  #182 (line in Coconut source)
        @_coconut_tco  #182 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #182 (line in Coconut source)
        def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #182 (line in Coconut source)
            if TYPE_CHECKING:  #182 (line in Coconut source)
                _coconut_match_set_name_start = _coconut.unmatched  #182 (line in Coconut source)
                start = _coconut.unmatched  #184 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #184 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #182 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #182 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((start, _))', _coconut_match_args, _coconut_match_kwargs)  #182 (line in Coconut source)
            _coconut_match_temp_10 = _coconut_match_args[0]  #182 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_10, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_10, _coconut.list) or _coconut.isinstance(_coconut_match_temp_10, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_10, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_10) == 2)):  #182 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((start, _))', _coconut_match_args, _coconut_match_kwargs)  #182 (line in Coconut source)
            _coconut_match_set_name_start = _coconut_match_temp_10[0]  #182 (line in Coconut source)
            if _coconut_match_kwargs:  #182 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((start, _))', _coconut_match_args, _coconut_match_kwargs)  #182 (line in Coconut source)
            start = _coconut_match_set_name_start  #182 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_10, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_10, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_10, _coconut.str_like_types)):  #182 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((start, _))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #182 (line in Coconut source)
            return _coconut_tail_call_of(_results)(settings, program, start)  #184 (line in Coconut source)

    return _coconut_tail_call_of(either)(  #182 (line in Coconut source)
        lambda failed: [(failed.result, failed.trace),],  #183 (line in Coconut source)
        (((lambda _coconut_lambda_arg_0: ([(_results(settings, program, start)) for [start, _coconut_wildcard] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0)),  #184 (line in Coconut source)
        _prepare(program, settings.memtype))  #185 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_search)  #181 (line in Coconut source)


def _results(  #189 (line in Coconut source)
    settings: Settings[T.Any],  #190 (line in Coconut source)
    program: Program[T.Any],  #191 (line in Coconut source)
    start: T.Any  #192 (line in Coconut source)
    ) -> T.List[_Found]:  #193 (line in Coconut source)
    run = lambda sched, state: _execute(sched, settings.memtype, state, program)  #194 (line in Coconut source)
    found = filter((_coconut_complex_partial(_coconut.operator.is_not, {1: None}, 2, ())), _attempts(settings, start, run))  #195 (line in Coconut source)
    stop = (const(False) if (__coconut_none_coalesce_1__ := settings.earlyExit) is None else __coconut_none_coalesce_1__)  #196 (line in Coconut source)
    seen: T.List[Result[T.Any]] = []  #197 (line in Coconut source)
    return [  #198 (line in Coconut source)
        kept  #199 (line in Coconut source)
        for result in unfold(_coconut_partial(_next_until, stop), iter(found))  #200 (line in Coconut source)
        for kept in _keep(settings, start, run, seen, result)]  #201 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_results)  #189 (line in Coconut source)


if TYPE_CHECKING:  #205 (line in Coconut source)
    def _next_until(stop: _coconut.typing.Callable[[Result[T.Any]], bool], found: _coconut.typing.Optional[T.Iterator[_Found]]) -> _coconut.typing.Optional[(_coconut.typing.Tuple[_Found, _coconut.typing.Optional[T.Iterator[_Found]]])]:  #205 (line in Coconut source)
        """The next result, unless there was one that stop holds for already, for unfold."""  #205 (line in Coconut source)

        if found is None:  #211 (line in Coconut source)
            return None  #211 (line in Coconut source)
        first = next(found, None)  #213 (line in Coconut source)
        return None if first is None else (first, None if stop(first[0]) else found)  #214 (line in Coconut source)


# The interface:


else:  #205 (line in Coconut source)
    @_coconut_match_params('0 stop, found', {"stop": '_coconut.typing.Callable[[Result[T.Any]], bool]', "found": '_coconut.typing.Optional[T.Iterator[_Found]]', "return": '_coconut.typing.Optional[(_coconut.typing.Tuple[_Found, _coconut.typing.Optional[T.Iterator[_Found]]])]'})  #205 (line in Coconut source)
    def _next_until(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #205 (line in Coconut source)
        """The next result, unless there was one that stop holds for already, for unfold."""  #205 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #205 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #205 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #205 (line in Coconut source)
        if not _coconut_match_check_0:  #211 (line in Coconut source)
            if _coconut_match_args_len == 2:  #211 (line in Coconut source)
                if _coconut_match_args[1] is None:  #211 (line in Coconut source)
                    if not _coconut_match_kwargs:  #211 (line in Coconut source)
                        _coconut_match_check_0 = True  #211 (line in Coconut source)
            if _coconut_match_check_0:  #211 (line in Coconut source)

                return None  #211 (line in Coconut source)

        if not _coconut_match_check_0:  #212 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("stop" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("found" in _coconut_match_kwargs)):  #212 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("stop")  #212 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("found")  #212 (line in Coconut source)
                _coconut_match_set_name_stop = _coconut_match_temp_11  #212 (line in Coconut source)
                _coconut_match_set_name_found = _coconut_match_temp_12  #212 (line in Coconut source)
                if not _coconut_match_kwargs:  #212 (line in Coconut source)
                    _coconut_match_check_0 = True  #212 (line in Coconut source)
            if _coconut_match_check_0:  #212 (line in Coconut source)
                stop = _coconut_match_set_name_stop  #212 (line in Coconut source)
                found = _coconut_match_set_name_found  #212 (line in Coconut source)

                first = next(found, None)  #213 (line in Coconut source)
                return None if first is None else (first, None if stop(first[0]) else found)  #214 (line in Coconut source)






        if _coconut_match_check_0 is False:  #205 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _next_until', _coconut_match_args, _coconut_match_kwargs)  #205 (line in Coconut source)




_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #220 (line in Coconut source)

@_coconut_tco  #226 (line in Coconut source)
def runSCTWithSettings(  #220 (line in Coconut source)
    settings: Settings[_coconut_typevar_A_0],  #221 (line in Coconut source)
    program: Program[_coconut_typevar_A_0]  #222 (line in Coconut source)
    ) -> IO[T.List[(_coconut.typing.Tuple[Either[Condition, _coconut_typevar_A_0], Trace])]]:  #223 (line in Coconut source)
    """
    runSCTWithSettings :: MonadDejaFu n => Settings n a -> Program pty n a -> n [(Either Condition a, Trace)]
    """  #226 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _search(settings, program))  #227 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runSCTWithSettings)  #220 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #230 (line in Coconut source)

@_coconut_tco  #238 (line in Coconut source)
def runSCT(  #230 (line in Coconut source)
    way: Way,  #231 (line in Coconut source)
    memtype: MemType,  #232 (line in Coconut source)
    program: Program[_coconut_typevar_A_1]  #233 (line in Coconut source)
    ) -> IO[T.List[(_coconut.typing.Tuple[Either[Condition, _coconut_typevar_A_1], Trace])]]:  #234 (line in Coconut source)
    """
    runSCT :: MonadDejaFu n => Way -> MemType -> Program pty n a -> n [(Either Condition a, Trace)]
    -- how a program can go, in the order that it's found out
    """  #238 (line in Coconut source)
    return _coconut_tail_call_of(runSCTWithSettings)(fromWayAndMemType(way, memtype), program)  #239 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runSCT)  #230 (line in Coconut source)


@_coconut_tco  #242 (line in Coconut source)
def _distinct(xs: _coconut.typing.Iterable[T.Any]) -> T.List[T.Any]:  #242 (line in Coconut source)
    return _coconut_tail_call_of(reduce)(  #243 (line in Coconut source)
        lambda seen, x: seen if any((sameResult(x, y) for y in seen)) else [*seen, x], xs, [])  #244 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_distinct)  #242 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #248 (line in Coconut source)

@_coconut_tco  #255 (line in Coconut source)
def resultsSetWithSettings(  #248 (line in Coconut source)
    settings: Settings[_coconut_typevar_A_2],  #249 (line in Coconut source)
    program: Program[_coconut_typevar_A_2]  #250 (line in Coconut source)
    ) -> IO[T.List[Either[Condition, _coconut_typevar_A_2]]]:  #251 (line in Coconut source)
    """
    resultsSetWithSettings :: (MonadDejaFu n, Ord a) => Settings n a -> Program pty n a
        -> n (Set (Either Condition a))
    """  #255 (line in Coconut source)
    discard = (const(None) if (__coconut_none_coalesce_2__ := settings.discard) is None else __coconut_none_coalesce_2__)  #256 (line in Coconut source)
    return _coconut_tail_call_of(runSCTWithSettings(  #257 (line in Coconut source)
        settings._replace(discard=(lambda result: ((__coconut_none_coalesce_3__ if (__coconut_none_coalesce_3__ := discard(result)) else DiscardTrace() if __coconut_none_coalesce_3__ is None else __coconut_none_coalesce_3__) if TYPE_CHECKING else DiscardTrace() if (__coconut_none_coalesce_3__ := discard(result)) is None else __coconut_none_coalesce_3__))), program  #258 (line in Coconut source)
        ).__fmap__)(lambda found: _distinct((result for result, _ in found)))  #259 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(resultsSetWithSettings)  #248 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #262 (line in Coconut source)

@_coconut_tco  #272 (line in Coconut source)
def resultsSet(  #262 (line in Coconut source)
    way: Way,  #263 (line in Coconut source)
    memtype: MemType,  #264 (line in Coconut source)
    program: Program[_coconut_typevar_A_3]  #265 (line in Coconut source)
    ) -> IO[T.List[Either[Condition, _coconut_typevar_A_3]]]:  #266 (line in Coconut source)
    """
    resultsSet :: (MonadDejaFu n, Ord a) => Way -> MemType -> Program pty n a
        -> n (Set (Either Condition a))
    -- the different results that a program can have (in a list, since not all
    --  values can be in one of Python's sets)
    """  #272 (line in Coconut source)
    return _coconut_tail_call_of(resultsSetWithSettings)(fromWayAndMemType(way, memtype), program)  #273 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(resultsSet)  #262 (line in Coconut source)


__all__ = [  #276 (line in Coconut source)
    "runSCT",  #277 (line in Coconut source)
    "resultsSet",  #278 (line in Coconut source)
    "runSCTWithSettings",  #279 (line in Coconut source)
    "resultsSetWithSettings"]  #280 (line in Coconut source)
