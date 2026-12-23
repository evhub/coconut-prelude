#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x620a9e66

# Compiled with Coconut version 3.4.0-post_dev34
# This file was compiled from ../../../../prelude-source/Development/Shake/Internal/Profile.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Development.Shake.Internal.Profile: what a build did, and how long it took.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
import os as _coconut_os
_coconut_header_info = ('3.4.0-post_dev34', '39', True)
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



import json as _json  #5 (line in Coconut source)
if TYPE_CHECKING:  #6 (line in Coconut source)
    import typing as T  #6 (line in Coconut source)
else:  #6 (line in Coconut source)
    try:  #6 (line in Coconut source)
        T = _coconut.typing  #6 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #6 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #6 (line in Coconut source)

from prelude.base.io import IO  #8 (line in Coconut source)
from prelude.base.types import Unit  #9 (line in Coconut source)
from prelude.Development.Shake.Internal.Core import Entry  #10 (line in Coconut source)
from prelude.Development.Shake.Internal.Core import Result  #10 (line in Coconut source)
from prelude.Development.Shake.Internal.Core import Trace  #10 (line in Coconut source)
from prelude.Development.Shake.Internal.Core import showKey  #10 (line in Coconut source)
from prelude.Development.Shake.FilePath import takeExtension  #11 (line in Coconut source)
from prelude.System.Time.Extra import showDuration  #12 (line in Coconut source)


class ProfileEntry(_coconut.typing.NamedTuple("ProfileEntry", [("prfName", 'str'), ("prfBuilt", 'int'), ("prfChanged", 'int'), ("prfDepends", 'T.List[T.List[int]]'), ("prfExecution", 'float'), ("prfTraces", 'T.List[Trace]')])):  #15 (line in Coconut source)
    """What's known about a rule."""  #24 (line in Coconut source)


    __slots__ = ()  #15 (line in Coconut source)
    _coconut_is_data = True  #15 (line in Coconut source)
    __match_args__ = ('prfName', 'prfBuilt', 'prfChanged', 'prfDepends', 'prfExecution', 'prfTraces')  #15 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #15 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #15 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #15 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #15 (line in Coconut source)
    def __eq__(self, other):  #15 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #15 (line in Coconut source)
    def __hash__(self):  #15 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #15 (line in Coconut source)
    if not TYPE_CHECKING:  #15 (line in Coconut source)
        prfName: str  #15 (line in Coconut source)
        prfBuilt: int  #15 (line in Coconut source)
        prfChanged: int  #15 (line in Coconut source)
        prfDepends: T.List[T.List[int]]  #15 (line in Coconut source)
        prfExecution: float  #15 (line in Coconut source)
        prfTraces: T.List[Trace]  #15 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #15 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #15 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #15 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #15 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #15 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (prfName, prfBuilt, prfChanged, prfDepends, prfExecution, prfTraces,) = _coconut.data_field_getters(6)  #15 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #15 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('prfName', 'prfBuilt', 'prfChanged', 'prfDepends', 'prfExecution', 'prfTraces'))  #15 (line in Coconut source)

def _dependency_order(results: T.Dict[Entry, Result]) -> T.List[Entry]:  #27 (line in Coconut source)
    """Everything after what it depends on."""  #28 (line in Coconut source)
    return list(_put_in_order(results, {}, list(results)[::-1]))  #29 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_dependency_order)  #27 (line in Coconut source)


if TYPE_CHECKING:  #32 (line in Coconut source)
    @_coconut_tco  #32 (line in Coconut source)
    def _put_in_order(results: T.Dict[Entry, Result], done: T.Dict[Entry, None], stack: T.List[Entry]) -> T.Dict[Entry, None]:  #32 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #32 (line in Coconut source)
else:  #32 (line in Coconut source)
    @_coconut_tco  #32 (line in Coconut source)
    @_coconut_match_params('0 results, done, stack', {"results": 'T.Dict[Entry, Result]', "done": 'T.Dict[Entry, None]', "stack": 'T.List[Entry]', "return": 'T.Dict[Entry, None]'})  # (an entry stays on the stack until everything that it needs is done)  #33 (line in Coconut source)
    def _put_in_order(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #32 (line in Coconut source)

        def _coconut_mock_0(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #32 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #32 (line in Coconut source)
        while True:  #32 (line in Coconut source)
            _coconut_match_check_0 = False  # type: _coconut.bool  #32 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #32 (line in Coconut source)

            if TYPE_CHECKING:  #32 (line in Coconut source)
                _coconut_match_args_orig = _coconut_match_args  #32 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #32 (line in Coconut source)
            if not _coconut_match_check_0:  #35 (line in Coconut source)
                if TYPE_CHECKING:  #35 (line in Coconut source)
                    _coconut_match_set_name_done = _coconut_sentinel  #35 (line in Coconut source)
                    done = _coconut_sentinel  #35 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("done" not in _coconut_match_kwargs):  #35 (line in Coconut source)
                    _coconut_match_set_name_done = _coconut_match_args[1]  #35 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[2]  #35 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_0) == 0):  #35 (line in Coconut source)
                        if not _coconut_match_kwargs:  #35 (line in Coconut source)
                            _coconut_match_check_0 = True  #35 (line in Coconut source)
                if _coconut_match_check_0:  #35 (line in Coconut source)
                    done = _coconut_match_set_name_done  #35 (line in Coconut source)
                    if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #35 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _put_in_order:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #35 (line in Coconut source)

                    return done  #35 (line in Coconut source)

            if not _coconut_match_check_0:  #36 (line in Coconut source)
                if TYPE_CHECKING:  #36 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #36 (line in Coconut source)
                    _coconut_match_set_name_results = _coconut_sentinel  #36 (line in Coconut source)
                    _coconut_match_set_name_done = _coconut_sentinel  #36 (line in Coconut source)
                    _coconut_match_set_name_stack = _coconut_sentinel  #36 (line in Coconut source)
                    results = _coconut_sentinel  #36 (line in Coconut source)
                    done = _coconut_sentinel  #36 (line in Coconut source)
                    stack = _coconut_sentinel  #36 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("results" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("done" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("stack" in _coconut_match_kwargs)):  #36 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("results")  #36 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("done")  #36 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("stack")  #36 (line in Coconut source)
                    _coconut_match_set_name_results = _coconut_match_temp_1  #36 (line in Coconut source)
                    _coconut_match_set_name_done = _coconut_match_temp_2  #36 (line in Coconut source)
                    _coconut_match_set_name_stack = _coconut_match_temp_3  #36 (line in Coconut source)
                    if not _coconut_match_kwargs:  #36 (line in Coconut source)
                        _coconut_match_check_0 = True  #36 (line in Coconut source)
                if _coconut_match_check_0:  #36 (line in Coconut source)
                    results = _coconut_match_set_name_results  #36 (line in Coconut source)
                    done = _coconut_match_set_name_done  #36 (line in Coconut source)
                    stack = _coconut_match_set_name_stack  #36 (line in Coconut source)

                    waiting = [e for group in results[stack[-1]].depends for e in group if e in results and e not in done]  #37 (line in Coconut source)
                    stack.extend(waiting) if waiting else done.setdefault(stack.pop())  #38 (line in Coconut source)
                    try:  #39 (line in Coconut source)
                        _coconut_tre_check_0 = _put_in_order is _coconut_recursive_func_0  #39 (line in Coconut source)
                    except _coconut.NameError:  #39 (line in Coconut source)
                        _coconut_tre_check_0 = False  #39 (line in Coconut source)
                    if _coconut_tre_check_0:  #39 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(results, done, stack)  #39 (line in Coconut source)
                        continue  #39 (line in Coconut source)
                    else:  #39 (line in Coconut source)
                        return _coconut_tail_call_of(_put_in_order)(results, done, stack)  #39 (line in Coconut source)




            if _coconut_match_check_0 is False:  #32 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def _put_in_order:', _coconut_match_args, _coconut_match_kwargs)  #32 (line in Coconut source)
            return None  #32 (line in Coconut source)

    _coconut_recursive_func_0 = _put_in_order  #32 (line in Coconut source)



def profileOf(results: T.Dict[Entry, Result]) -> T.List[ProfileEntry]:  #42 (line in Coconut source)
    """The rules, each after what it depends on."""  #43 (line in Coconut source)
    _coconut_where_order_0 = _dependency_order(results)  #52 (line in Coconut source)
    _coconut_where_number_0 = {entry: i for i, entry in enumerate(_coconut_where_order_0)}  #53 (line in Coconut source)
    _coconut_where_steps_0 = {step: i for i, step in enumerate(sorted(  #54 (line in Coconut source)
        {step for r in results.values() for step in (r.built, r.changed)}, reverse=True))}  #55 (line in Coconut source)


    return [ProfileEntry(  #44 (line in Coconut source)
        showKey(entry.key),  #45 (line in Coconut source)
        _coconut_where_steps_0[r.built],  #46 (line in Coconut source)
        _coconut_where_steps_0[r.changed],  #47 (line in Coconut source)
        [group for group in ([_coconut_where_number_0[e] for e in es if e in _coconut_where_number_0] for es in r.depends) if group],  #48 (line in Coconut source)
        r.execution,  #49 (line in Coconut source)
        sorted(r.traces, key=((lambda _coconut_obj: _coconut_obj.traceStart) if TYPE_CHECKING else _coconut.operator.attrgetter("traceStart")))  #50 (line in Coconut source)
        ) for entry in _coconut_where_order_0 for r in [results[entry],]]  #51 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(profileOf)  #42 (line in Coconut source)


def _last_run(profile: T.List[ProfileEntry]) -> T.List[ProfileEntry]:  #59 (line in Coconut source)
    return [entry for entry in profile if not entry.prfBuilt]  #60 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_last_run)  #59 (line in Coconut source)


def _json_lines(xs: _coconut.typing.Iterable[T.Any]) -> str:  #64 (line in Coconut source)
    return "[" + "\n,".join(map(_json.dumps, xs)) + "\n]"  #64 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_json_lines)  #64 (line in Coconut source)


@_coconut_tco  #67 (line in Coconut source)
def _as_json(profile: T.List[ProfileEntry]) -> str:  #67 (line in Coconut source)
    return _coconut_tail_call_of(_json_lines)(  #68 (line in Coconut source)
        ([e.prfName, round(e.prfExecution, 4), e.prfBuilt, e.prfChanged]  #69 (line in Coconut source)
        + ([e.prfDepends,] if e.prfDepends or e.prfTraces else [])  #70 (line in Coconut source)
        + (  #71 (line in Coconut source)
            [[[t.traceMessage, round(t.traceStart, 4), round(t.traceEnd, 4)] for t in e.prfTraces],]  #72 (line in Coconut source)
            if e.prfTraces  #73 (line in Coconut source)
            else [])  #74 (line in Coconut source)
        for e in profile))  #76 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_as_json)  #67 (line in Coconut source)


if TYPE_CHECKING:  #80 (line in Coconut source)
    def _allocate(lines: T.Tuple[float, ...], trace: Trace) -> (_coconut.typing.Tuple[T.Tuple[float, ...], int]):  #80 (line in Coconut source)
# (each goes on the first line where the one before it has ended)
        return _coconut.typing.cast(_coconut.typing.Any, ...)  #80 (line in Coconut source)
else:  #80 (line in Coconut source)
    @_coconut_match_params('0 lines, trace', {"lines": 'T.Tuple[float, ...]', "trace": 'Trace', "return": '(_coconut.typing.Tuple[T.Tuple[float, ...], int])'})  #80 (line in Coconut source)
    def _allocate(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #80 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #80 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #80 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #80 (line in Coconut source)
        if not _coconut_match_check_1:  #83 (line in Coconut source)
            if TYPE_CHECKING:  #83 (line in Coconut source)
                _coconut_match_set_name_lines = _coconut_sentinel  #83 (line in Coconut source)
                _coconut_match_set_name_trace = _coconut_sentinel  #83 (line in Coconut source)
                lines = _coconut_sentinel  #83 (line in Coconut source)
                trace = _coconut_sentinel  #83 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("lines" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("trace" in _coconut_match_kwargs)):  #83 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("lines")  #83 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("trace")  #83 (line in Coconut source)
                _coconut_match_set_name_lines = _coconut_match_temp_4  #83 (line in Coconut source)
                _coconut_match_set_name_trace = _coconut_match_temp_5  #83 (line in Coconut source)
                if not _coconut_match_kwargs:  #83 (line in Coconut source)
                    _coconut_match_check_1 = True  #83 (line in Coconut source)
            if _coconut_match_check_1:  #83 (line in Coconut source)
                lines = _coconut_match_set_name_lines  #83 (line in Coconut source)
                trace = _coconut_match_set_name_trace  #83 (line in Coconut source)

                _coconut_where_line_0 = next((i for i, end in enumerate(lines) if end <= trace.traceStart), len(lines))  #84 (line in Coconut source)


                return ((*lines[:_coconut_where_line_0], trace.traceEnd, *lines[_coconut_where_line_0 + 1:]), _coconut_where_line_0)  #83 (line in Coconut source)


        if _coconut_match_check_1 is False:  #80 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _allocate:', _coconut_match_args, _coconut_match_kwargs)  #80 (line in Coconut source)




def _trace_events(process: int, traces: T.List[Trace]) -> _coconut.typing.Iterable[T.Any]:  #84 (line in Coconut source)
    _coconut_where_in_order_0 = sorted(traces, key=((lambda _coconut_obj: _coconut_obj.traceStart) if TYPE_CHECKING else _coconut.operator.attrgetter("traceStart")))  #101 (line in Coconut source)
    if TYPE_CHECKING:  #102 (line in Coconut source)
        _coconut_lambda_0 = (lambda _coconut_lambda_arg_0, trace: ([(_allocate(ends, trace)) for [ends, _coconut_wildcard] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #102 (line in Coconut source)
    else:  #102 (line in Coconut source)
        @_coconut_tco  #102 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0, trace')  #102 (line in Coconut source)
        def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #102 (line in Coconut source)
            _coconut_match_check_2 = False  #102 (line in Coconut source)
            if TYPE_CHECKING:  #102 (line in Coconut source)
                _coconut_match_set_name_ends = _coconut_sentinel  #102 (line in Coconut source)
                _coconut_match_set_name_trace = _coconut_sentinel  #102 (line in Coconut source)
                ends = _coconut_sentinel  #102 (line in Coconut source)
                trace = _coconut_sentinel  #102 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #102 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #102 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("trace" in _coconut_match_kwargs)):  #102 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0]  #102 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("trace")  #102 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_6, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_6, _coconut.list) or _coconut.isinstance(_coconut_match_temp_6, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_6) == 2):  #102 (line in Coconut source)
                    _coconut_match_set_name_ends = _coconut_match_temp_6[0]  #102 (line in Coconut source)
                    _coconut_match_set_name_trace = _coconut_match_temp_7  #102 (line in Coconut source)
                    if not _coconut_match_kwargs:  #102 (line in Coconut source)
                        _coconut_match_check_2 = True  #102 (line in Coconut source)
            if _coconut_match_check_2:  #102 (line in Coconut source)
                ends = _coconut_match_set_name_ends  #102 (line in Coconut source)
                trace = _coconut_match_set_name_trace  #102 (line in Coconut source)
            if _coconut_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_6, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_6, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_6, _coconut.str_like_types)):  #102 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'lines = scan((def ((ends, _), trace) => _allocate(ends, trace)), in_order, ((), 0)) |> .$[1:]\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #102 (line in Coconut source)
            if _coconut_match_check_2 is False:  #102 (line in Coconut source)
                raise _coconut_FunctionMatchError('lines = scan((def ((ends, _), trace) => _allocate(ends, trace)), in_order, ((), 0)) |> .$[1:]', _coconut_match_args, _coconut_match_kwargs)  #102 (line in Coconut source)
            return _coconut_tail_call_of(_allocate)(ends, trace)  #102 (line in Coconut source)

    _coconut_where_lines_0 = _coconut_iter_getitem((scan((((lambda _coconut_lambda_arg_0, trace: ([(_allocate(ends, trace)) for [ends, _coconut_wildcard] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0)), _coconut_where_in_order_0, ((), 0))), (_coconut.slice(1, None)))  #102 (line in Coconut source)


    if TYPE_CHECKING:  #105 (line in Coconut source)
        _coconut_lambda_1 = (lambda trace, _coconut_lambda_arg_1: ([({"args": {}, "ph": "X", "cat": "target", "name": trace.traceMessage, "tid": line, "pid": process, "ts": 1000000 * trace.traceStart, "dur": 1000000 * (trace.traceEnd - trace.traceStart)}) for [_coconut_wildcard, line] in ((_coconut_lambda_arg_1,) if _coconut.isinstance(_coconut_lambda_arg_1, _coconut.abc.Iterable) else ())][0]))  #105 (line in Coconut source)
    else:  #105 (line in Coconut source)
        @_coconut_match_params('2 trace, _coconut_match_arg_1')  #105 (line in Coconut source)
        def _coconut_lambda_1(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #105 (line in Coconut source)
            _coconut_match_check_3 = False  #105 (line in Coconut source)
            if TYPE_CHECKING:  #105 (line in Coconut source)
                _coconut_match_set_name_trace = _coconut_sentinel  #105 (line in Coconut source)
                _coconut_match_set_name_line = _coconut_sentinel  #105 (line in Coconut source)
                trace = _coconut_sentinel  #105 (line in Coconut source)
                line = _coconut_sentinel  #105 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #105 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #105 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("trace" not in _coconut_match_kwargs):  #105 (line in Coconut source)
                _coconut_match_set_name_trace = _coconut_match_args[0]  #105 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[1]  #105 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_8, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_8, _coconut.list) or _coconut.isinstance(_coconut_match_temp_8, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_8) == 2):  #105 (line in Coconut source)
                    _coconut_match_set_name_line = _coconut_match_temp_8[1]  #105 (line in Coconut source)
                    if not _coconut_match_kwargs:  #105 (line in Coconut source)
                        _coconut_match_check_3 = True  #105 (line in Coconut source)
            if _coconut_match_check_3:  #105 (line in Coconut source)
                trace = _coconut_match_set_name_trace  #105 (line in Coconut source)
                line = _coconut_match_set_name_line  #105 (line in Coconut source)
            if _coconut_match_check_3 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_8, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_8, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_8, _coconut.str_like_types)):  #105 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'(def (trace, (_, line)) => {\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #105 (line in Coconut source)
            if _coconut_match_check_3 is False:  #105 (line in Coconut source)
                raise _coconut_FunctionMatchError('(def (trace, (_, line)) => {', _coconut_match_args, _coconut_match_kwargs)  #105 (line in Coconut source)
            return {"args": {}, "ph": "X", "cat": "target", "name": trace.traceMessage, "tid": line, "pid": process, "ts": 1000000 * trace.traceStart, "dur": 1000000 * (trace.traceEnd - trace.traceStart)}  #105 (line in Coconut source)

    return map(  #87 (line in Coconut source)
        (((lambda trace, _coconut_lambda_arg_1: ([({  #88 (line in Coconut source)
            "args": {},  #89 (line in Coconut source)
            "ph": "X",  #90 (line in Coconut source)
            "cat": "target",  #91 (line in Coconut source)
            "name": trace.traceMessage,  #92 (line in Coconut source)
            "tid": line,  #93 (line in Coconut source)
            "pid": process,  #94 (line in Coconut source)
            "ts": 1000000 * trace.traceStart,  #95 (line in Coconut source)
            "dur": 1000000 * (trace.traceEnd - trace.traceStart)}) for  #96 (line in Coconut source)
        [_coconut_wildcard, line] in ((_coconut_lambda_arg_1,) if _coconut.isinstance(_coconut_lambda_arg_1, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_1)), _coconut_where_in_order_0, _coconut_where_lines_0)  #88 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_trace_events)  #87 (line in Coconut source)


@_coconut_tco  #105 (line in Coconut source)
def _as_trace(profile: T.List[ProfileEntry]) -> str:  #105 (line in Coconut source)
    _coconut_where_last_0 = _last_run(profile)  #110 (line in Coconut source)


    return _coconut_tail_call_of(_json_lines)(*_coconut_flatten(_coconut_reiterable(_coconut_func() for _coconut_func in  #106 (line in Coconut source)
        (lambda: _trace_events(0, [trace._replace(traceMessage=e.prfName) for e in _coconut_where_last_0 for trace in e.prfTraces]),  #107 (line in Coconut source)
        lambda: _trace_events(1, [trace for e in _coconut_where_last_0 for trace in e.prfTraces])))))  #108 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_as_trace)  #105 (line in Coconut source)


def _longest(xs: _coconut.typing.Iterable[(_coconut.typing.Tuple[float, str])]) -> str:  #113 (line in Coconut source)
    return (lambda found: (  #113 (line in Coconut source)
        "0s" if found is None else f"{showDuration(found[0])} ({found[1]})"))(  #114 (line in Coconut source)
        max(xs, default=None))  #113 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_longest)  #113 (line in Coconut source)


def _time(traces: _coconut.typing.Iterable[Trace]) -> float:  #118 (line in Coconut source)
    return sum((trace.traceEnd - trace.traceStart for trace in traces))  #118 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_time)  #118 (line in Coconut source)


def _summary(profile: T.List[ProfileEntry]) -> T.List[str]:  #121 (line in Coconut source)
    """What a build did, in a few sentences."""  #122 (line in Coconut source)
    _coconut_where_last_1 = _last_run(profile)  #134 (line in Coconut source)
    _coconut_where_traces_0 = [trace for e in profile for trace in e.prfTraces]  #135 (line in Coconut source)
    _coconut_where_last_traces_0 = [trace for e in _coconut_where_last_1 for trace in e.prfTraces]  #136 (line in Coconut source)
    _coconut_where_end_0 = max((trace.traceEnd for trace in _coconut_where_last_traces_0), default=0.0)  #137 (line in Coconut source)


    return [  #123 (line in Coconut source)
        f"* This database has tracked {max((e.prfChanged for e in profile), default=0) + 1} runs.",  #124 (line in Coconut source)
        f"* There are {len(profile)} rules ({len(_coconut_where_last_1)} rebuilt in the last run).",  #125 (line in Coconut source)
        f"* Building required {len(_coconut_where_traces_0)} traced commands ({len(_coconut_where_last_traces_0)} in the last run).",  #126 (line in Coconut source)
        f"* The total (unparallelised) time is {showDuration(sum((e.prfExecution for e in profile)))} of which "  #127 (line in Coconut source)
        + f"{showDuration(_time(_coconut_where_traces_0))} is traced commands.",  #128 (line in Coconut source)
        f"* The longest rule takes {_longest(((e.prfExecution, e.prfName) for e in profile))}, and the longest traced "  #129 (line in Coconut source)
        + f"command takes {_longest(((t.traceEnd - t.traceStart, t.traceMessage) for t in _coconut_where_traces_0))}.",  #130 (line in Coconut source)
        f"* Last run gave an average parallelism of {_time(_coconut_where_last_traces_0) / _coconut_where_end_0 if _coconut_where_end_0 else 0:.2f} times over "  #131 (line in Coconut source)
        + f"{showDuration(_coconut_where_end_0)}."]  #132 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_summary)  #121 (line in Coconut source)


def _write(path: str, text: str) -> (_coconut.typing.Tuple[()]):  #140 (line in Coconut source)
    with open(path, "w", encoding="utf-8") as file:  #141 (line in Coconut source)
        file.write(text)  #142 (line in Coconut source)
    return ()  #143 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_write)  #140 (line in Coconut source)


@_coconut_tco  #146 (line in Coconut source)
def writeProfile(path: str, results: T.Dict[Entry, Result]) -> IO[Unit]:  #146 (line in Coconut source)
    """
    writeProfile :: FilePath -> Database -> IO ()
    -- as JSON, as a .trace file (for chrome://tracing or Perfetto), or, for
    --  anything else, as a summary (on the standard output for "-")
    """  #151 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _write_profile(path, takeExtension(path), profileOf(results)))  #152 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(writeProfile)  #146 (line in Coconut source)


if TYPE_CHECKING:  #155 (line in Coconut source)
    @_coconut_tco  #155 (line in Coconut source)
    def _write_profile(path: str, extension: str, profile: T.List[ProfileEntry]) -> Unit:  #155 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #155 (line in Coconut source)
else:  #155 (line in Coconut source)
    @_coconut_tco  #155 (line in Coconut source)
    @_coconut_match_params('2 path, extension, profile', {"path": 'str', "extension": 'str', "profile": 'T.List[ProfileEntry]', "return": 'Unit'})  #156 (line in Coconut source)
    def _write_profile(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #155 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #155 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #155 (line in Coconut source)

        if TYPE_CHECKING:  #155 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #155 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #155 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #155 (line in Coconut source)
        if not _coconut_match_check_4:  #157 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #157 (line in Coconut source)
            if TYPE_CHECKING:  #157 (line in Coconut source)
                _coconut_match_set_name_path = _coconut_sentinel  #157 (line in Coconut source)
                _coconut_match_set_name_profile = _coconut_sentinel  #157 (line in Coconut source)
                path = _coconut_sentinel  #157 (line in Coconut source)
                profile = _coconut_sentinel  #157 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("path" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("profile" in _coconut_match_kwargs)):  #157 (line in Coconut source)
                if _coconut_match_args[1] == ".json":  #157 (line in Coconut source)
                    _coconut_match_set_name_path = _coconut_match_args[0]  #157 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("profile")  #157 (line in Coconut source)
                    _coconut_match_set_name_profile = _coconut_match_temp_9  #157 (line in Coconut source)
                    if not _coconut_match_kwargs:  #157 (line in Coconut source)
                        _coconut_match_check_4 = True  #157 (line in Coconut source)
            if _coconut_match_check_4:  #157 (line in Coconut source)
                path = _coconut_match_set_name_path  #157 (line in Coconut source)
                profile = _coconut_match_set_name_profile  #157 (line in Coconut source)

                return _coconut_tail_call_of(_write)(path, _as_json(profile))  #157 (line in Coconut source)

        if not _coconut_match_check_4:  #158 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #158 (line in Coconut source)
            if TYPE_CHECKING:  #158 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #158 (line in Coconut source)
                _coconut_match_set_name_path = _coconut_sentinel  #158 (line in Coconut source)
                _coconut_match_set_name_profile = _coconut_sentinel  #158 (line in Coconut source)
                path = _coconut_sentinel  #158 (line in Coconut source)
                profile = _coconut_sentinel  #158 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("path" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("profile" in _coconut_match_kwargs)):  #158 (line in Coconut source)
                if _coconut_match_args[1] == ".trace":  #158 (line in Coconut source)
                    _coconut_match_set_name_path = _coconut_match_args[0]  #158 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("profile")  #158 (line in Coconut source)
                    _coconut_match_set_name_profile = _coconut_match_temp_10  #158 (line in Coconut source)
                    if not _coconut_match_kwargs:  #158 (line in Coconut source)
                        _coconut_match_check_4 = True  #158 (line in Coconut source)
            if _coconut_match_check_4:  #158 (line in Coconut source)
                path = _coconut_match_set_name_path  #158 (line in Coconut source)
                profile = _coconut_match_set_name_profile  #158 (line in Coconut source)

                return _coconut_tail_call_of(_write)(path, _as_trace(profile))  #158 (line in Coconut source)

        if not _coconut_match_check_4:  #159 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #159 (line in Coconut source)
            if TYPE_CHECKING:  #159 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #159 (line in Coconut source)
                _coconut_match_set_name_profile = _coconut_sentinel  #159 (line in Coconut source)
                profile = _coconut_sentinel  #159 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("profile" in _coconut_match_kwargs)):  #159 (line in Coconut source)
                if _coconut_match_args[0] == "-":  #159 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("profile")  #159 (line in Coconut source)
                    _coconut_match_set_name_profile = _coconut_match_temp_11  #159 (line in Coconut source)
                    if not _coconut_match_kwargs:  #159 (line in Coconut source)
                        _coconut_match_check_4 = True  #159 (line in Coconut source)
            if _coconut_match_check_4:  #159 (line in Coconut source)
                profile = _coconut_match_set_name_profile  #159 (line in Coconut source)

                return (lambda _: ())(print("\n".join(_summary(profile))))  #159 (line in Coconut source)

        if not _coconut_match_check_4:  #160 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #160 (line in Coconut source)
            if TYPE_CHECKING:  #160 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #160 (line in Coconut source)
                _coconut_match_set_name_path = _coconut_sentinel  #160 (line in Coconut source)
                _coconut_match_set_name_profile = _coconut_sentinel  #160 (line in Coconut source)
                path = _coconut_sentinel  #160 (line in Coconut source)
                profile = _coconut_sentinel  #160 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("path" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("profile" in _coconut_match_kwargs)):  #160 (line in Coconut source)
                _coconut_match_set_name_path = _coconut_match_args[0]  #160 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("profile")  #160 (line in Coconut source)
                _coconut_match_set_name_profile = _coconut_match_temp_12  #160 (line in Coconut source)
                if not _coconut_match_kwargs:  #160 (line in Coconut source)
                    _coconut_match_check_4 = True  #160 (line in Coconut source)
            if _coconut_match_check_4:  #160 (line in Coconut source)
                path = _coconut_match_set_name_path  #160 (line in Coconut source)
                profile = _coconut_match_set_name_profile  #160 (line in Coconut source)

                return _coconut_tail_call_of(_write)(path, "\n".join([*_summary(profile), ""]))  #160 (line in Coconut source)



        if _coconut_match_check_4 is False:  #155 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _write_profile:', _coconut_match_args, _coconut_match_kwargs)  #155 (line in Coconut source)




__all__ = [  #163 (line in Coconut source)
    "ProfileEntry",  #164 (line in Coconut source)
    "profileOf",  #165 (line in Coconut source)
    "writeProfile"]  #166 (line in Coconut source)
