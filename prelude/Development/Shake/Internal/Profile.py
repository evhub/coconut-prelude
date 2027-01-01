#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x88c045c5

# Compiled with Coconut version 3.4.0-post_dev140
# This file was compiled from ../../../../prelude-source/Development/Shake/Internal/Profile.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Development.Shake.Internal.Profile: what a build did, and how long it took.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev140', '39', True)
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



import json as _json  #5 (line in Coconut source)
if TYPE_CHECKING:  #6 (line in Coconut source)
    import typing as T  #6 (line in Coconut source)
else:  #6 (line in Coconut source)
    try:  #6 (line in Coconut source)
        T = _coconut.typing  #6 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #6 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #6 (line in Coconut source)

from prelude.base.io import IO  #8 (line in Coconut source)
from prelude.base.types import Unit  #9 (line in Coconut source)
from prelude.Development.Shake.Internal.Core import Entry  #10 (line in Coconut source)
from prelude.Development.Shake.Internal.Core import Result  #10 (line in Coconut source)
from prelude.Development.Shake.Internal.Core import Trace  #10 (line in Coconut source)
from prelude.Development.Shake.Internal.Core import showKey  #10 (line in Coconut source)
from prelude.Development.Shake.FilePath import takeExtension  #11 (line in Coconut source)
from prelude.System.Time.Extra import showDuration  #12 (line in Coconut source)


# how many builds ago it last ran, and its value last changed
class ProfileEntry(_coconut.NamedTuple("ProfileEntry", [("prfName", 'str'), ("prfBuilt", 'int'), ("prfChanged", 'int'), ("prfDepends", 'T.List[T.List[int]]'), ("prfExecution", 'float'), ("prfTraces", 'T.List[Trace]')])):  #15 (line in Coconut source)
    """What's known about a rule."""  #24 (line in Coconut source)


    __slots__ = ()  #15 (line in Coconut source)
    _coconut_is_data = True  #15 (line in Coconut source)
    __match_args__ = ('prfName', 'prfBuilt', 'prfChanged', 'prfDepends', 'prfExecution', 'prfTraces')  #15 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #15 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #15 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #15 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #15 (line in Coconut source)
    def __eq__(self, other):  #15 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #15 (line in Coconut source)
    def __hash__(self):  #15 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #15 (line in Coconut source)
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
        # (an entry stays on the stack until everything that it needs is done)
        _coconut.must_not_be_text(_coconut.matched_text((stack,)))  #39 (line in Coconut source)
        if _coconut.isinstance(stack, _coconut.abc.Sequence) and _coconut.len(stack) == 0:  #39 (line in Coconut source)
            return done  #39 (line in Coconut source)
        waiting = [  #41 (line in Coconut source)
            e  #42 (line in Coconut source)
            for group in results[stack[-1]].depends  #43 (line in Coconut source)
            for e in group  #44 (line in Coconut source)
            if e in results and e not in done]  #45 (line in Coconut source)
        stack.extend(waiting) if waiting else done.setdefault(stack.pop())  # NOQA (a local stack)  #47 (line in Coconut source)
        return _put_in_order(results, done, stack)  #48 (line in Coconut source)


else:  #32 (line in Coconut source)
    @_coconut_tco  #32 (line in Coconut source)
    @_coconut_match_params('0 results, done, stack', {"results": 'T.Dict[Entry, Result]', "done": 'T.Dict[Entry, None]', "stack": 'T.List[Entry]', "return": 'T.Dict[Entry, None]'})  #32 (line in Coconut source)
    def _put_in_order(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #32 (line in Coconut source)

        def _coconut_mock_0(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #32 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #32 (line in Coconut source)
        while True:  #32 (line in Coconut source)
            _coconut_match_check_0 = False  # type: _coconut.bool  #32 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #32 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #32 (line in Coconut source)
            if not _coconut_match_check_0:  #39 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("done" not in _coconut_match_kwargs):  #39 (line in Coconut source)
                    _coconut_match_set_name_done = _coconut_match_args[1]  #39 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[2]  #39 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_0) == 0):  #39 (line in Coconut source)
                        if not _coconut_match_kwargs:  #39 (line in Coconut source)
                            _coconut_match_check_0 = True  #39 (line in Coconut source)
                if _coconut_match_check_0:  #39 (line in Coconut source)
                    done = _coconut_match_set_name_done  #39 (line in Coconut source)
                    if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #39 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(_, done, [])\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #39 (line in Coconut source)

                    return done  #39 (line in Coconut source)

            if not _coconut_match_check_0:  #40 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("results" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("done" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("stack" in _coconut_match_kwargs)):  #40 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("results")  #40 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("done")  #40 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("stack")  #40 (line in Coconut source)
                    _coconut_match_set_name_results = _coconut_match_temp_1  #40 (line in Coconut source)
                    _coconut_match_set_name_done = _coconut_match_temp_2  #40 (line in Coconut source)
                    _coconut_match_set_name_stack = _coconut_match_temp_3  #40 (line in Coconut source)
                    if not _coconut_match_kwargs:  #40 (line in Coconut source)
                        _coconut_match_check_0 = True  #40 (line in Coconut source)
                if _coconut_match_check_0:  #40 (line in Coconut source)
                    results = _coconut_match_set_name_results  #40 (line in Coconut source)
                    done = _coconut_match_set_name_done  #40 (line in Coconut source)
                    stack = _coconut_match_set_name_stack  #40 (line in Coconut source)

                    waiting = [  #41 (line in Coconut source)
                        e  #42 (line in Coconut source)
                        for group in results[stack[-1]].depends  #43 (line in Coconut source)
                        for e in group  #44 (line in Coconut source)
                        if e in results and e not in done]  #45 (line in Coconut source)
                    stack.extend(waiting) if waiting else done.setdefault(stack.pop())  # NOQA (a local stack)  #47 (line in Coconut source)
                    try:  #48 (line in Coconut source)
                        _coconut_tre_check_0 = _put_in_order is _coconut_recursive_func_0  #48 (line in Coconut source)
                    except _coconut.NameError:  #48 (line in Coconut source)
                        _coconut_tre_check_0 = False  #48 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #48 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(results, done, stack)  #48 (line in Coconut source)
                        continue  #48 (line in Coconut source)
                    else:  #48 (line in Coconut source)
                        return _coconut_tail_call_of(_put_in_order)(results, done, stack)  #48 (line in Coconut source)




            if _coconut_match_check_0 is False:  #32 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def _put_in_order', _coconut_match_args, _coconut_match_kwargs)  #32 (line in Coconut source)
            return None  #32 (line in Coconut source)

    _coconut_recursive_func_0 = _put_in_order  #32 (line in Coconut source)



def profileOf(results: T.Dict[Entry, Result]) -> T.List[ProfileEntry]:  #51 (line in Coconut source)
    """The rules, each after what it depends on."""  #52 (line in Coconut source)
    _coconut_where_order_0 = _dependency_order(results)  #65 (line in Coconut source)
    _coconut_where_number_0 = {entry: i for i, entry in enumerate(_coconut_where_order_0)}  #66 (line in Coconut source)
    _coconut_where_steps_0 = {step: i for i, step in enumerate(sorted(  #67 (line in Coconut source)
        {step for r in results.values() for step in (r.built, r.changed)},  #68 (line in Coconut source)
        reverse=True))}  #69 (line in Coconut source)


    return [ProfileEntry(  #53 (line in Coconut source)
        showKey(entry.key),  #54 (line in Coconut source)
        _coconut_where_steps_0[r.built],  #55 (line in Coconut source)
        _coconut_where_steps_0[r.changed], [  #56 (line in Coconut source)
            group  #58 (line in Coconut source)
            for group in ([_coconut_where_number_0[e] for e in es if e in _coconut_where_number_0] for es in r.depends)  #59 (line in Coconut source)
            if group],  #60 (line in Coconut source)
        r.execution,  #62 (line in Coconut source)
        sorted(r.traces, key=((lambda _coconut_obj: _coconut_obj.traceStart) if TYPE_CHECKING else _coconut.operator.attrgetter("traceStart")))  #63 (line in Coconut source)
        ) for entry in _coconut_where_order_0 for r in [results[entry],]]  #64 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(profileOf)  #51 (line in Coconut source)


def _last_run(profile: T.List[ProfileEntry]) -> T.List[ProfileEntry]:  #73 (line in Coconut source)
    return [entry for entry in profile if not entry.prfBuilt]  #74 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_last_run)  #73 (line in Coconut source)


def _json_lines(xs: _coconut.typing.Iterable[T.Any]) -> str:  #78 (line in Coconut source)
    return "[" + "\n,".join(map(_json.dumps, xs)) + "\n]"  #78 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_json_lines)  #78 (line in Coconut source)


@_coconut_tco  #81 (line in Coconut source)
def _as_json(profile: T.List[ProfileEntry]) -> str:  #81 (line in Coconut source)
    return _coconut_tail_call_of(_json_lines)(  #82 (line in Coconut source)
        ([e.prfName, round(e.prfExecution, 4), e.prfBuilt, e.prfChanged]  #83 (line in Coconut source)
        + ([e.prfDepends,] if e.prfDepends or e.prfTraces else [])  #84 (line in Coconut source)
        + ([[  #85 (line in Coconut source)
                    [t.traceMessage, round(t.traceStart, 4), round(t.traceEnd, 4)]  #88 (line in Coconut source)
                    for t in e.prfTraces],]  #89 (line in Coconut source)
            if e.prfTraces  #92 (line in Coconut source)
            else [])  #93 (line in Coconut source)
        for e in profile))  #95 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_as_json)  #81 (line in Coconut source)


if TYPE_CHECKING:  #99 (line in Coconut source)
    def _allocate(lines: T.Tuple[float, ...], trace: Trace) -> (_coconut.typing.Tuple[T.Tuple[float, ...], int]):  #99 (line in Coconut source)
        # (each goes on the first line where the one before it has ended)
        _coconut_where_line_0 = next(  #105 (line in Coconut source)
            (i for i, end in enumerate(lines) if end <= trace.traceStart), len(lines))  #106 (line in Coconut source)


        return ((*lines[:_coconut_where_line_0]  #102 (line in Coconut source)
            , trace.traceEnd, *lines[_coconut_where_line_0 + 1:]), _coconut_where_line_0)  #103 (line in Coconut source)

else:  #99 (line in Coconut source)
    @_coconut_match_params('0 lines, trace', {"lines": 'T.Tuple[float, ...]', "trace": 'Trace', "return": '(_coconut.typing.Tuple[T.Tuple[float, ...], int])'})  #99 (line in Coconut source)
    def _allocate(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #99 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #99 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #99 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #99 (line in Coconut source)
        if not _coconut_match_check_1:  #102 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("lines" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("trace" in _coconut_match_kwargs)):  #102 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("lines")  #102 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("trace")  #102 (line in Coconut source)
                _coconut_match_set_name_lines = _coconut_match_temp_4  #102 (line in Coconut source)
                _coconut_match_set_name_trace = _coconut_match_temp_5  #102 (line in Coconut source)
                if not _coconut_match_kwargs:  #102 (line in Coconut source)
                    _coconut_match_check_1 = True  #102 (line in Coconut source)
            if _coconut_match_check_1:  #102 (line in Coconut source)
                lines = _coconut_match_set_name_lines  #102 (line in Coconut source)
                trace = _coconut_match_set_name_trace  #102 (line in Coconut source)

                _coconut_where_line_0 = next(  #105 (line in Coconut source)
                    (i for i, end in enumerate(lines) if end <= trace.traceStart), len(lines))  #106 (line in Coconut source)


                return ((*lines[:_coconut_where_line_0], trace.traceEnd, *lines[_coconut_where_line_0 + 1:]), _coconut_where_line_0)  #103 (line in Coconut source)


        if _coconut_match_check_1 is False:  #99 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _allocate', _coconut_match_args, _coconut_match_kwargs)  #99 (line in Coconut source)




def _trace_events(process: int, traces: T.List[Trace]) -> _coconut.typing.Iterable[T.Any]:  #110 (line in Coconut source)
    _coconut_where_in_order_0 = sorted(traces, key=((lambda _coconut_obj: _coconut_obj.traceStart) if TYPE_CHECKING else _coconut.operator.attrgetter("traceStart")))  #124 (line in Coconut source)
    if TYPE_CHECKING:  #125 (line in Coconut source)
        _coconut_lambda_0 = (lambda _coconut_lambda_arg_0, trace: ([(_allocate(ends, trace)) for [ends, _coconut_wildcard] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #126 (line in Coconut source)
    else:  #125 (line in Coconut source)
        @_coconut_tco  #125 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0, trace')  #125 (line in Coconut source)
        def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #125 (line in Coconut source)
            if TYPE_CHECKING:  #125 (line in Coconut source)
                _coconut_match_set_name_ends = _coconut_sentinel  #125 (line in Coconut source)
                _coconut_match_set_name_trace = _coconut_sentinel  #125 (line in Coconut source)
                ends = _coconut_sentinel  #125 (line in Coconut source)
                trace = _coconut_sentinel  #125 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #126 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #125 (line in Coconut source)
            if not (_coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("trace" in _coconut_match_kwargs))):  #125 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((ends, _), trace)', _coconut_match_args, _coconut_match_kwargs)  #125 (line in Coconut source)
            _coconut_match_temp_6 = _coconut_match_args[0]  #125 (line in Coconut source)
            _coconut_match_temp_7 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("trace")  #125 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_6, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_6, _coconut.list) or _coconut.isinstance(_coconut_match_temp_6, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_6, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_6) == 2)):  #125 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((ends, _), trace)', _coconut_match_args, _coconut_match_kwargs)  #125 (line in Coconut source)
            _coconut_match_set_name_ends = _coconut_match_temp_6[0]  #125 (line in Coconut source)
            _coconut_match_set_name_trace = _coconut_match_temp_7  #125 (line in Coconut source)
            if _coconut_match_kwargs:  #125 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((ends, _), trace)', _coconut_match_args, _coconut_match_kwargs)  #125 (line in Coconut source)
            ends = _coconut_match_set_name_ends  #125 (line in Coconut source)
            trace = _coconut_match_set_name_trace  #125 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_6, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_6, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_6, _coconut.str_like_types)):  #125 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((ends, _), trace)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #125 (line in Coconut source)
            return _coconut_tail_call_of(_allocate)(ends, trace)  #126 (line in Coconut source)

    _coconut_where_lines_0 = (_coconut_iter_getitem((  #125 (line in Coconut source)
        scan((((lambda _coconut_lambda_arg_0, trace: ([(_allocate(ends, trace)) for [ends, _coconut_wildcard] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0)), _coconut_where_in_order_0, ((), 0))), (_coconut.slice(1, None))))  #126 (line in Coconut source)


    if TYPE_CHECKING:  #110 (line in Coconut source)
        _coconut_lambda_1 = (lambda trace, _coconut_lambda_arg_1: ([({  #111 (line in Coconut source)
                "args": {},  #112 (line in Coconut source)
                "ph": "X",  #113 (line in Coconut source)
                "cat": "target",  #114 (line in Coconut source)
                "name": trace.traceMessage,  #115 (line in Coconut source)
                "tid": line,  #116 (line in Coconut source)
                "pid": process,  #117 (line in Coconut source)
                "ts": 1000000 * trace.traceStart,  #118 (line in Coconut source)
                "dur": 1000000 * (trace.traceEnd - trace.traceStart)}) for  #119 (line in Coconut source)
            [_coconut_wildcard, line] in ((_coconut_lambda_arg_1,) if _coconut.isinstance(_coconut_lambda_arg_1, _coconut.abc.Iterable) else ())][0]))  #111 (line in Coconut source)
    else:  #110 (line in Coconut source)
        @_coconut_match_params('2 trace, _coconut_match_arg_1')  #110 (line in Coconut source)
        def _coconut_lambda_1(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #110 (line in Coconut source)
            if TYPE_CHECKING:  #110 (line in Coconut source)
                _coconut_match_set_name_trace = _coconut_sentinel  #110 (line in Coconut source)
                _coconut_match_set_name_line = _coconut_sentinel  #110 (line in Coconut source)
                trace = _coconut_sentinel  #110 (line in Coconut source)
                line = _coconut_sentinel  #110 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #112 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #110 (line in Coconut source)
            if not (_coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("trace" not in _coconut_match_kwargs)):  #110 (line in Coconut source)
                raise _coconut_FunctionMatchError('def (trace, (_, line))', _coconut_match_args, _coconut_match_kwargs)  #110 (line in Coconut source)
            _coconut_match_set_name_trace = _coconut_match_args[0]  #110 (line in Coconut source)
            _coconut_match_temp_8 = _coconut_match_args[1]  #110 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_8, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_8, _coconut.list) or _coconut.isinstance(_coconut_match_temp_8, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_8, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_8) == 2)):  #110 (line in Coconut source)
                raise _coconut_FunctionMatchError('def (trace, (_, line))', _coconut_match_args, _coconut_match_kwargs)  #110 (line in Coconut source)
            _coconut_match_set_name_line = _coconut_match_temp_8[1]  #110 (line in Coconut source)
            if _coconut_match_kwargs:  #110 (line in Coconut source)
                raise _coconut_FunctionMatchError('def (trace, (_, line))', _coconut_match_args, _coconut_match_kwargs)  #110 (line in Coconut source)
            trace = _coconut_match_set_name_trace  #110 (line in Coconut source)
            line = _coconut_match_set_name_line  #110 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_8, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_8, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_8, _coconut.str_like_types)):  #110 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def (trace, (_, line))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #110 (line in Coconut source)
            return {"args": {},  #112 (line in Coconut source)
                    "ph": "X",  #113 (line in Coconut source)
                    "cat": "target",  #114 (line in Coconut source)
                    "name": trace.traceMessage,  #115 (line in Coconut source)
                    "tid": line,  #116 (line in Coconut source)
                    "pid": process,  #117 (line in Coconut source)
                    "ts": 1000000 * trace.traceStart,  #118 (line in Coconut source)
                    "dur": 1000000 * (trace.traceEnd - trace.traceStart)}  #119 (line in Coconut source)

    return map(  #110 (line in Coconut source)
        (((lambda trace, _coconut_lambda_arg_1: ([({  #111 (line in Coconut source)
            "args": {},  #112 (line in Coconut source)
            "ph": "X",  #113 (line in Coconut source)
            "cat": "target",  #114 (line in Coconut source)
            "name": trace.traceMessage,  #115 (line in Coconut source)
            "tid": line,  #116 (line in Coconut source)
            "pid": process,  #117 (line in Coconut source)
            "ts": 1000000 * trace.traceStart,  #118 (line in Coconut source)
            "dur": 1000000 * (trace.traceEnd - trace.traceStart)}) for  #119 (line in Coconut source)
        [_coconut_wildcard, line] in ((_coconut_lambda_arg_1,) if _coconut.isinstance(_coconut_lambda_arg_1, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_1)), _coconut_where_in_order_0, _coconut_where_lines_0)  #111 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_trace_events)  #110 (line in Coconut source)


@_coconut_tco  #131 (line in Coconut source)
def _as_trace(profile: T.List[ProfileEntry]) -> str:  #131 (line in Coconut source)
    _coconut_where_last_0 = _last_run(profile)  #143 (line in Coconut source)


    return _coconut_tail_call_of(_json_lines)(*_coconut_chain(_coconut_lazy_list(_coconut_func() for _coconut_func in  #132 (line in Coconut source)
        (lambda: _trace_events(  #133 (line in Coconut source)
            0, [  #134 (line in Coconut source)
                trace._replace(traceMessage=e.prfName)  #136 (line in Coconut source)
                for e in  #137 (line in Coconut source)
                _coconut_where_last_0 for trace in e.prfTraces]),  #138 (line in Coconut source)
        lambda: _trace_events(1, [trace for e in _coconut_where_last_0 for trace in e.prfTraces])))))  #141 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_as_trace)  #131 (line in Coconut source)


def _longest(xs: _coconut.typing.Iterable[(_coconut.typing.Tuple[float, str])]) -> str:  #146 (line in Coconut source)
    return (lambda found: (  #146 (line in Coconut source)
        "0s" if found is None else f"{showDuration(found[0])} ({found[1]})"))(  #147 (line in Coconut source)
        max(xs, default=None))  #146 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_longest)  #146 (line in Coconut source)


def _time(traces: _coconut.typing.Iterable[Trace]) -> float:  #151 (line in Coconut source)
    return sum(  #151 (line in Coconut source)
        (trace.traceEnd - trace.traceStart for trace in traces))  #152 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_time)  #151 (line in Coconut source)


def _summary(profile: T.List[ProfileEntry]) -> T.List[str]:  #156 (line in Coconut source)
    """What a build did, in a few sentences."""  #157 (line in Coconut source)
    _coconut_where_last_1 = _last_run(profile)  #169 (line in Coconut source)
    _coconut_where_traces_0 = [trace for e in profile for trace in e.prfTraces]  #170 (line in Coconut source)
    _coconut_where_last_traces_0 = [trace for e in _coconut_where_last_1 for trace in e.prfTraces]  #171 (line in Coconut source)
    _coconut_where_end_0 = max((trace.traceEnd for trace in _coconut_where_last_traces_0), default=0.0)  #172 (line in Coconut source)


    return [  #158 (line in Coconut source)
        f"* This database has tracked {max((e.prfChanged for e in profile), default=0) + 1} runs.",  #159 (line in Coconut source)
        f"* There are {len(profile)} rules ({len(_coconut_where_last_1)} rebuilt in the last run).",  #160 (line in Coconut source)
        f"* Building required {len(_coconut_where_traces_0)} traced commands ({len(_coconut_where_last_traces_0)} in the last run).",  #161 (line in Coconut source)
        f"* The total (unparallelised) time is {showDuration(sum((e.prfExecution for e in profile)))} of which "  #162 (line in Coconut source)
        + f"{showDuration(_time(_coconut_where_traces_0))} is traced commands.",  #163 (line in Coconut source)
        f"* The longest rule takes {_longest(((e.prfExecution, e.prfName) for e in profile))}, and the longest traced "  #164 (line in Coconut source)
        + f"command takes {_longest(((t.traceEnd - t.traceStart, t.traceMessage) for t in _coconut_where_traces_0))}.",  #165 (line in Coconut source)
        f"* Last run gave an average parallelism of {_time(_coconut_where_last_traces_0) / _coconut_where_end_0 if _coconut_where_end_0 else 0:.2f} times over "  #166 (line in Coconut source)
        + f"{showDuration(_coconut_where_end_0)}."]  #167 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_summary)  #156 (line in Coconut source)


def _write(path: str, text: str) -> (_coconut.typing.Tuple[()]):  #175 (line in Coconut source)
    with open(path, "w", encoding="utf-8") as file:  #176 (line in Coconut source)
        file.write(text)  #177 (line in Coconut source)
    return ()  #178 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_write)  #175 (line in Coconut source)


@_coconut_tco  #181 (line in Coconut source)
def writeProfile(path: str, results: T.Dict[Entry, Result]) -> IO[Unit]:  #181 (line in Coconut source)
    """
    writeProfile :: FilePath -> Database -> IO ()
    -- as JSON, as a .trace file (for chrome://tracing or Perfetto), or, for
    --  anything else, as a summary (on the standard output for "-")
    """  #186 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _write_profile(path, takeExtension(path), profileOf(results)))  #187 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(writeProfile)  #181 (line in Coconut source)


if TYPE_CHECKING:  #190 (line in Coconut source)
    @_coconut_tco  #190 (line in Coconut source)
    def _write_profile(path: str, extension: str, profile: T.List[ProfileEntry]) -> Unit:  #190 (line in Coconut source)

        if extension == ".json":  #192 (line in Coconut source)
            return _write(path, _as_json(profile))  #192 (line in Coconut source)
        if extension == ".trace":  #193 (line in Coconut source)
            return _write(path, _as_trace(profile))  #193 (line in Coconut source)
        if path == "-":  #194 (line in Coconut source)
            return (lambda _: ())(print("\n".join(_summary(profile))))  #194 (line in Coconut source)
        return _write(path, "\n".join([*_summary(profile), ""]))  #195 (line in Coconut source)


else:  #190 (line in Coconut source)
    @_coconut_tco  #190 (line in Coconut source)
    @_coconut_match_params('2 path, extension, profile', {"path": 'str', "extension": 'str', "profile": 'T.List[ProfileEntry]', "return": 'Unit'})  #190 (line in Coconut source)
    def _write_profile(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #190 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #190 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #190 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #190 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #190 (line in Coconut source)
        if not _coconut_match_check_2:  #192 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #192 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("path" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("profile" in _coconut_match_kwargs)):  #192 (line in Coconut source)
                if _coconut_match_args[1] == ".json":  #192 (line in Coconut source)
                    _coconut_match_set_name_path = _coconut_match_args[0]  #192 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("profile")  #192 (line in Coconut source)
                    _coconut_match_set_name_profile = _coconut_match_temp_9  #192 (line in Coconut source)
                    if not _coconut_match_kwargs:  #192 (line in Coconut source)
                        _coconut_match_check_2 = True  #192 (line in Coconut source)
            if _coconut_match_check_2:  #192 (line in Coconut source)
                path = _coconut_match_set_name_path  #192 (line in Coconut source)
                profile = _coconut_match_set_name_profile  #192 (line in Coconut source)

                return _coconut_tail_call_of(_write)(path, _as_json(profile))  #192 (line in Coconut source)

        if not _coconut_match_check_2:  #193 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #193 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("path" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("profile" in _coconut_match_kwargs)):  #193 (line in Coconut source)
                if _coconut_match_args[1] == ".trace":  #193 (line in Coconut source)
                    _coconut_match_set_name_path = _coconut_match_args[0]  #193 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("profile")  #193 (line in Coconut source)
                    _coconut_match_set_name_profile = _coconut_match_temp_10  #193 (line in Coconut source)
                    if not _coconut_match_kwargs:  #193 (line in Coconut source)
                        _coconut_match_check_2 = True  #193 (line in Coconut source)
            if _coconut_match_check_2:  #193 (line in Coconut source)
                path = _coconut_match_set_name_path  #193 (line in Coconut source)
                profile = _coconut_match_set_name_profile  #193 (line in Coconut source)

                return _coconut_tail_call_of(_write)(path, _as_trace(profile))  #193 (line in Coconut source)

        if not _coconut_match_check_2:  #194 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #194 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("profile" in _coconut_match_kwargs)):  #194 (line in Coconut source)
                if _coconut_match_args[0] == "-":  #194 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("profile")  #194 (line in Coconut source)
                    _coconut_match_set_name_profile = _coconut_match_temp_11  #194 (line in Coconut source)
                    if not _coconut_match_kwargs:  #194 (line in Coconut source)
                        _coconut_match_check_2 = True  #194 (line in Coconut source)
            if _coconut_match_check_2:  #194 (line in Coconut source)
                profile = _coconut_match_set_name_profile  #194 (line in Coconut source)

                return (lambda _: ())(print("\n".join(_summary(profile))))  #194 (line in Coconut source)

        if not _coconut_match_check_2:  #195 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #195 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("path" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("profile" in _coconut_match_kwargs)):  #195 (line in Coconut source)
                _coconut_match_set_name_path = _coconut_match_args[0]  #195 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("profile")  #195 (line in Coconut source)
                _coconut_match_set_name_profile = _coconut_match_temp_12  #195 (line in Coconut source)
                if not _coconut_match_kwargs:  #195 (line in Coconut source)
                    _coconut_match_check_2 = True  #195 (line in Coconut source)
            if _coconut_match_check_2:  #195 (line in Coconut source)
                path = _coconut_match_set_name_path  #195 (line in Coconut source)
                profile = _coconut_match_set_name_profile  #195 (line in Coconut source)

                return _coconut_tail_call_of(_write)(path, "\n".join([*_summary(profile), ""]))  #195 (line in Coconut source)



        if _coconut_match_check_2 is False:  #190 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _write_profile', _coconut_match_args, _coconut_match_kwargs)  #190 (line in Coconut source)




__all__ = [  #198 (line in Coconut source)
    "ProfileEntry",  #199 (line in Coconut source)
    "profileOf",  #200 (line in Coconut source)
    "writeProfile"]  #201 (line in Coconut source)
