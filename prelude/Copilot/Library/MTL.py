#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xf19317a

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../prelude-source/Copilot/Library/MTL.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Copilot.Library.MTL: metric temporal logic, where intervals are of time, which a stream
says, rather than steps. In each function l and u are the bounds of the interval, clk
is the stream with the time, and dist the least time between two steps.

Those about the future need the next u // dist values of the clock and the streams.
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



if TYPE_CHECKING:  #9 (line in Coconut source)
    import typing as T  #9 (line in Coconut source)
else:  #9 (line in Coconut source)
    try:  #9 (line in Coconut source)
        T = _coconut.typing  #9 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #9 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #9 (line in Coconut source)

from prelude.Copilot.Language.Operators import drop  #11 (line in Coconut source)
from prelude.Copilot.Language.Operators import false  #11 (line in Coconut source)
from prelude.Copilot.Language.Operators import Stream  #11 (line in Coconut source)
from prelude.Copilot.Language.Operators import true  #11 (line in Coconut source)
from prelude.Copilot.Language.Operators import _coconut_op_U26_U26  #11 (line in Coconut source)
from prelude.Copilot.Language.Operators import _coconut_op_U2b_U2b  #11 (line in Coconut source)
from prelude.Copilot.Language.Operators import _coconut_op_U3d_U3d_U3e  #11 (line in Coconut source)
from prelude.Copilot.Language.Operators import _coconut_op_U7c_U7c  #11 (line in Coconut source)


if TYPE_CHECKING:  #23 (line in Coconut source)
    _Time = _coconut.TypeAliasType("_Time", 'Stream[T.Any]')  # type: _coconut.typing.TypeAlias  #23 (line in Coconut source)
else:  #23 (line in Coconut source)
    _Time = _coconut_type_alias('_Time', 'Stream[T.Any]', _coconut.globals())  #23 (line in Coconut source)

if TYPE_CHECKING:  #24 (line in Coconut source)
    _Bools = _coconut.TypeAliasType("_Bools", 'Stream[bool]')  # type: _coconut.typing.TypeAlias  #24 (line in Coconut source)
else:  #24 (line in Coconut source)
    _Bools = _coconut_type_alias('_Bools', 'Stream[bool]', _coconut.globals())  #24 (line in Coconut source)



@_coconut_tco  #27 (line in Coconut source)
def _later(s: T.Any) -> T.Any:  #27 (line in Coconut source)
    return _coconut_tail_call_of(drop)(1, s)  #27 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_later)  #27 (line in Coconut source)


@_coconut_tco  #30 (line in Coconut source)
def _earlier(start: T.Any, s: T.Any) -> T.Any:  #30 (line in Coconut source)
    return _coconut_tail_call_of((_coconut_op_U2b_U2b))([start,], s)  #30 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_earlier)  #30 (line in Coconut source)


@_coconut_tco  #33 (line in Coconut source)
def _clock_before(clk: _Time) -> _Time:  #33 (line in Coconut source)
    return _coconut_tail_call_of(_earlier)(clk.streamType(0), clk)  #33 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_clock_before)  #33 (line in Coconut source)


def _ahead(l: int, u: int, clk: _Time) -> (_coconut.typing.Tuple[_Time, _Time]):  #36 (line in Coconut source)
    return (clk + l, clk + u)  #36 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_ahead)  #36 (line in Coconut source)


def _behind(l: int, u: int, clk: _Time) -> (_coconut.typing.Tuple[_Time, _Time]):  #39 (line in Coconut source)
    return (clk - u, clk - l)  #39 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_behind)  #39 (line in Coconut source)


@_coconut_tco  #42 (line in Coconut source)
def eventually(l: int, u: int, clk: _Time, dist: int, s: _Bools) -> _Bools:  #42 (line in Coconut source)
    """
    eventually :: (Typed a, Integral a) => a -> a -> Stream a -> a -> Stream Bool -> Stream Bool
    -- s is true at some time from l to u from now
    """  #46 (line in Coconut source)
    mins, maxes = _ahead(l, u, clk)  #47 (line in Coconut source)

    @_coconut_tco  #49 (line in Coconut source)
    def res(c: _Time, s: _Bools, k: int) -> _Bools:  #49 (line in Coconut source)
        if k == 0:  #49 (line in Coconut source)
            return false  #49 (line in Coconut source)
        return _coconut_tail_call_of((_coconut_op_U26_U26))((c <= maxes), ((_coconut_op_U7c_U7c)(((_coconut_op_U26_U26)((mins <= c), s)), res(_later(c), _later(s), k - 1))))  #50 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(res, None, lambda: {"_Time": lambda: _Time, "_Bools": lambda: _Bools, "int": lambda: int})  #49 (line in Coconut source)


    return _coconut_tail_call_of(res)(clk, s, u // dist + 1)  #53 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(eventually)  #42 (line in Coconut source)


@_coconut_tco  #56 (line in Coconut source)
def eventuallyPrev(l: int, u: int, clk: _Time, dist: int, s: _Bools) -> _Bools:  #56 (line in Coconut source)
    """
    eventuallyPrev :: (Typed a, Integral a) => a -> a -> Stream a -> a -> Stream Bool -> Stream Bool
    -- s was true at some time from u to l ago
    """  #60 (line in Coconut source)
    mins, maxes = _behind(l, u, clk)  #61 (line in Coconut source)

    @_coconut_tco  #63 (line in Coconut source)
    def res(c: _Time, s: _Bools, k: int) -> _Bools:  #63 (line in Coconut source)
        if k == 0:  #63 (line in Coconut source)
            return false  #63 (line in Coconut source)
        return _coconut_tail_call_of((_coconut_op_U26_U26))((mins <= c), ((_coconut_op_U7c_U7c)(((_coconut_op_U26_U26)(  #64 (line in Coconut source)
                (c <= maxes), s)), res(_clock_before(c), _earlier(False, s), k - 1))))  #65 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(res, None, lambda: {"_Time": lambda: _Time, "_Bools": lambda: _Bools, "int": lambda: int})  #63 (line in Coconut source)


    return _coconut_tail_call_of(res)(clk, s, u // dist + 1)  #69 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(eventuallyPrev)  #56 (line in Coconut source)


@_coconut_tco  #72 (line in Coconut source)
def always(l: int, u: int, clk: _Time, dist: int, s: _Bools) -> _Bools:  #72 (line in Coconut source)
    """
    always :: (Typed a, Integral a) => a -> a -> Stream a -> a -> Stream Bool -> Stream Bool
    """  #75 (line in Coconut source)
    mins, maxes = _ahead(l, u, clk)  #76 (line in Coconut source)

    @_coconut_tco  #78 (line in Coconut source)
    def res(c: _Time, s: _Bools, k: int) -> _Bools:  #78 (line in Coconut source)
        if k == 0:  #78 (line in Coconut source)
            return true  #78 (line in Coconut source)
        return _coconut_tail_call_of((_coconut_op_U7c_U7c))((c > maxes), ((_coconut_op_U26_U26)(((_coconut_op_U3d_U3d_U3e)((mins <= c), s)), res(_later(c), _later(s), k - 1))))  #79 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(res, None, lambda: {"_Time": lambda: _Time, "_Bools": lambda: _Bools, "int": lambda: int})  #78 (line in Coconut source)


    return _coconut_tail_call_of(res)(clk, s, u // dist + 1)  #82 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(always)  #72 (line in Coconut source)


@_coconut_tco  #85 (line in Coconut source)
def alwaysBeen(l: int, u: int, clk: _Time, dist: int, s: _Bools) -> _Bools:  #85 (line in Coconut source)
    """
    alwaysBeen :: (Typed a, Integral a) => a -> a -> Stream a -> a -> Stream Bool -> Stream Bool
    """  #88 (line in Coconut source)
    mins, maxes = _behind(l, u, clk)  #89 (line in Coconut source)

    @_coconut_tco  #91 (line in Coconut source)
    def res(c: _Time, s: _Bools, k: int) -> _Bools:  #91 (line in Coconut source)
        if k == 0:  #91 (line in Coconut source)
            return true  #91 (line in Coconut source)
        return _coconut_tail_call_of((_coconut_op_U7c_U7c))((c < mins), ((_coconut_op_U26_U26)(((_coconut_op_U3d_U3d_U3e)(  #92 (line in Coconut source)
                (c <= maxes), s)), res(_clock_before(c), _earlier(True, s), k - 1))))  #93 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(res, None, lambda: {"_Time": lambda: _Time, "_Bools": lambda: _Bools, "int": lambda: int})  #91 (line in Coconut source)


    return _coconut_tail_call_of(res)(clk, s, u // dist + 1)  #97 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(alwaysBeen)  #85 (line in Coconut source)


@_coconut_tco  #100 (line in Coconut source)
def until(l: int, u: int, clk: _Time, dist: int, s0: _Bools, s1: _Bools) -> _Bools:  #100 (line in Coconut source)
    """
    until :: (Typed a, Integral a)
          => a -> a -> Stream a -> a -> Stream Bool -> Stream Bool -> Stream Bool
    -- s1 is true at some time from l to u from now, and s0 until then
    """  #105 (line in Coconut source)
    mins, maxes = _ahead(l, u, clk)  #106 (line in Coconut source)

    @_coconut_tco  #108 (line in Coconut source)
    def res(c: _Time, s: _Bools, t: _Bools, k: int) -> _Bools:  #108 (line in Coconut source)
        if k == 0:  #108 (line in Coconut source)
            return false  #108 (line in Coconut source)
        return _coconut_tail_call_of((_coconut_op_U26_U26))((c <= maxes), ((_coconut_op_U7c_U7c)(((_coconut_op_U26_U26)(  #109 (line in Coconut source)
                (mins <= c), t)), ((_coconut_op_U26_U26)(s, res(_later(c), _later(s), _later(t), k - 1))))))  #110 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(res, None, lambda: {"_Time": lambda: _Time, "_Bools": lambda: _Bools, "int": lambda: int})  #108 (line in Coconut source)


    return _coconut_tail_call_of(res)(clk, s0, s1, u // dist + 1)  #114 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(until)  #100 (line in Coconut source)


@_coconut_tco  #117 (line in Coconut source)
def since(l: int, u: int, clk: _Time, dist: int, s0: _Bools, s1: _Bools) -> _Bools:  #117 (line in Coconut source)
    """
    since :: (Typed a, Integral a)
          => a -> a -> Stream a -> a -> Stream Bool -> Stream Bool -> Stream Bool
    -- s1 was true at some time from u to l ago, and s0 since then
    """  #122 (line in Coconut source)
    mins, maxes = _behind(l, u, clk)  #123 (line in Coconut source)

    @_coconut_tco  #125 (line in Coconut source)
    def res(c: _Time, s: _Bools, t: _Bools, k: int) -> _Bools:  #125 (line in Coconut source)
        if k == 0:  #125 (line in Coconut source)
            return false  #125 (line in Coconut source)
        return _coconut_tail_call_of((_coconut_op_U26_U26))((mins <= c), ((_coconut_op_U7c_U7c)(((_coconut_op_U26_U26)(  #126 (line in Coconut source)
                (c <= maxes), t)), ((_coconut_op_U26_U26)(  #127 (line in Coconut source)
                s, res(_clock_before(c), _earlier(True, s), _earlier(False, t), k - 1))))))  #128 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(res, None, lambda: {"_Time": lambda: _Time, "_Bools": lambda: _Bools, "int": lambda: int})  #125 (line in Coconut source)


    return _coconut_tail_call_of(res)(clk, s0, s1, u // dist + 1)  #132 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(since)  #117 (line in Coconut source)


@_coconut_tco  #135 (line in Coconut source)
def release(l: int, u: int, clk: _Time, dist: int, s0: _Bools, s1: _Bools) -> _Bools:  #135 (line in Coconut source)
    """
    release :: (Typed a, Integral a)
            => a -> a -> Stream a -> a -> Stream Bool -> Stream Bool -> Stream Bool
    """  #139 (line in Coconut source)
    mins, maxes = _ahead(l, u, clk)  #140 (line in Coconut source)

    @_coconut_tco  #142 (line in Coconut source)
    def holds(c: _Time, t: _Bools) -> _Bools:  #142 (line in Coconut source)
        return _coconut_tail_call_of((_coconut_op_U7c_U7c))((_coconut_op_U7c_U7c)((mins > c), (c > maxes)), t)  #142 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(holds, None, lambda: {"_Time": lambda: _Time, "_Bools": lambda: _Bools})  #142 (line in Coconut source)


    @_coconut_tco  #144 (line in Coconut source)
    def res(c: _Time, s: _Bools, t: _Bools, k: int) -> _Bools:  #144 (line in Coconut source)
        if k == 0:  #144 (line in Coconut source)
            return true  #144 (line in Coconut source)
        return _coconut_tail_call_of((_coconut_op_U7c_U7c))(s, ((_coconut_op_U26_U26)(holds(c, t), res(_later(c), _later(s), _later(t), k - 1))))  #145 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(res, None, lambda: {"_Time": lambda: _Time, "_Bools": lambda: _Bools, "int": lambda: int})  #144 (line in Coconut source)


    return _coconut_tail_call_of((_coconut_op_U26_U26))(((_coconut_op_U7c_U7c)((_coconut_op_U7c_U7c)((mins > clk), (clk > maxes)), s1)), (  #148 (line in Coconut source)
        true if u // dist == 0 else res(_later(clk), s0, _later(s1), u // dist)))  #149 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(release)  #135 (line in Coconut source)


@_coconut_tco  #153 (line in Coconut source)
def trigger(l: int, u: int, clk: _Time, dist: int, s0: _Bools, s1: _Bools) -> _Bools:  #153 (line in Coconut source)
    """
    trigger :: (Typed a, Integral a)
            => a -> a -> Stream a -> a -> Stream Bool -> Stream Bool -> Stream Bool
    """  #157 (line in Coconut source)
    mins, maxes = _behind(l, u, clk)  #158 (line in Coconut source)

    @_coconut_tco  #160 (line in Coconut source)
    def holds(c: _Time, t: _Bools) -> _Bools:  #160 (line in Coconut source)
        return _coconut_tail_call_of((_coconut_op_U7c_U7c))((_coconut_op_U7c_U7c)((mins > c), (c > maxes)), t)  #160 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(holds, None, lambda: {"_Time": lambda: _Time, "_Bools": lambda: _Bools})  #160 (line in Coconut source)


    @_coconut_tco  #162 (line in Coconut source)
    def res(c: _Time, s: _Bools, t: _Bools, k: int) -> _Bools:  #162 (line in Coconut source)
        if k == 0:  #162 (line in Coconut source)
            return true  #162 (line in Coconut source)
        return _coconut_tail_call_of((_coconut_op_U7c_U7c))(s, ((_coconut_op_U26_U26)(  #163 (line in Coconut source)
                holds(c, t),  #164 (line in Coconut source)
                res(_clock_before(c), _earlier(False, s), _earlier(True, t), k - 1))))  #165 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(res, None, lambda: {"_Time": lambda: _Time, "_Bools": lambda: _Bools, "int": lambda: int})  #162 (line in Coconut source)


    return _coconut_tail_call_of((_coconut_op_U26_U26))(((_coconut_op_U7c_U7c)((_coconut_op_U7c_U7c)((mins > clk), (clk > maxes)), s1)), (  #169 (line in Coconut source)
        res(_clock_before(clk), s0, _earlier(True, s1), u // dist)))  #170 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(trigger)  #153 (line in Coconut source)


@_coconut_tco  #174 (line in Coconut source)
def matchingUntil(  #174 (line in Coconut source)
    l: int,  #175 (line in Coconut source)
    u: int,  #176 (line in Coconut source)
    clk: _Time,  #177 (line in Coconut source)
    dist: int,  #178 (line in Coconut source)
    s0: _Bools,  #179 (line in Coconut source)
    s1: _Bools  #180 (line in Coconut source)
    ) -> _Bools:  #181 (line in Coconut source)
    """
    matchingUntil :: (Typed a, Integral a)
                  => a -> a -> Stream a -> a -> Stream Bool -> Stream Bool -> Stream Bool
    -- until, where s0 is also true at the time when s1 is
    """  #186 (line in Coconut source)
    mins, maxes = _ahead(l, u, clk)  #187 (line in Coconut source)

    @_coconut_tco  #189 (line in Coconut source)
    def res(c: _Time, s: _Bools, t: _Bools, k: int) -> _Bools:  #189 (line in Coconut source)
        if k == 0:  #189 (line in Coconut source)
            return false  #189 (line in Coconut source)
        return _coconut_tail_call_of((_coconut_op_U26_U26))((_coconut_op_U26_U26)((c <= maxes), s), ((_coconut_op_U7c_U7c)(((_coconut_op_U26_U26)(  #190 (line in Coconut source)
                (mins <= c), t)), res(_later(c), _later(s), _later(t), k - 1))))  #191 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(res, None, lambda: {"_Time": lambda: _Time, "_Bools": lambda: _Bools, "int": lambda: int})  #189 (line in Coconut source)


    return _coconut_tail_call_of(res)(clk, s0, s1, u // dist + 1)  #195 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(matchingUntil)  #174 (line in Coconut source)


@_coconut_tco  #198 (line in Coconut source)
def matchingSince(  #198 (line in Coconut source)
    l: int,  #199 (line in Coconut source)
    u: int,  #200 (line in Coconut source)
    clk: _Time,  #201 (line in Coconut source)
    dist: int,  #202 (line in Coconut source)
    s0: _Bools,  #203 (line in Coconut source)
    s1: _Bools  #204 (line in Coconut source)
    ) -> _Bools:  #205 (line in Coconut source)
    """
    matchingSince :: (Typed a, Integral a)
                  => a -> a -> Stream a -> a -> Stream Bool -> Stream Bool -> Stream Bool
    """  #209 (line in Coconut source)
    return _coconut_tail_call_of(since)(l, u, clk, dist, s0, (_coconut_op_U26_U26)(s0, s1))  #210 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(matchingSince)  #198 (line in Coconut source)


@_coconut_tco  #213 (line in Coconut source)
def matchingRelease(  #213 (line in Coconut source)
    l: int,  #214 (line in Coconut source)
    u: int,  #215 (line in Coconut source)
    clk: _Time,  #216 (line in Coconut source)
    dist: int,  #217 (line in Coconut source)
    s0: _Bools,  #218 (line in Coconut source)
    s1: _Bools  #219 (line in Coconut source)
    ) -> _Bools:  #220 (line in Coconut source)
    """
    matchingRelease :: (Typed a, Integral a)
                    => a -> a -> Stream a -> a -> Stream Bool -> Stream Bool -> Stream Bool
    """  #224 (line in Coconut source)
    mins, maxes = _ahead(l, u, clk)  #225 (line in Coconut source)

    @_coconut_tco  #227 (line in Coconut source)
    def res(c: _Time, s: _Bools, t: _Bools, k: int) -> _Bools:  #227 (line in Coconut source)
        if k == 0:  #227 (line in Coconut source)
            return true  #227 (line in Coconut source)
        return _coconut_tail_call_of((_coconut_op_U7c_U7c))(s, ((_coconut_op_U26_U26)(((_coconut_op_U7c_U7c)((_coconut_op_U7c_U7c)(  #228 (line in Coconut source)
                (mins > c), (c > maxes)), t)),  #229 (line in Coconut source)
                res(_later(c), _later(s), _later(t), k - 1))))  #230 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(res, None, lambda: {"_Time": lambda: _Time, "_Bools": lambda: _Bools, "int": lambda: int})  #227 (line in Coconut source)


    return _coconut_tail_call_of(res)(clk, s0, s1, u // dist + 1)  #234 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(matchingRelease)  #213 (line in Coconut source)


@_coconut_tco  #237 (line in Coconut source)
def matchingTrigger(  #237 (line in Coconut source)
    l: int,  #238 (line in Coconut source)
    u: int,  #239 (line in Coconut source)
    clk: _Time,  #240 (line in Coconut source)
    dist: int,  #241 (line in Coconut source)
    s0: _Bools,  #242 (line in Coconut source)
    s1: _Bools  #243 (line in Coconut source)
    ) -> _Bools:  #244 (line in Coconut source)
    """
    matchingTrigger :: (Typed a, Integral a)
                    => a -> a -> Stream a -> a -> Stream Bool -> Stream Bool -> Stream Bool
    """  #248 (line in Coconut source)
    return _coconut_tail_call_of(trigger)(l, u, clk, dist, s0, (_coconut_op_U7c_U7c)(s0, s1))  #249 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(matchingTrigger)  #237 (line in Coconut source)


__all__ = [  #252 (line in Coconut source)
    "always",  #253 (line in Coconut source)
    "alwaysBeen",  #254 (line in Coconut source)
    "eventually",  #255 (line in Coconut source)
    "eventuallyPrev",  #256 (line in Coconut source)
    "matchingRelease",  #257 (line in Coconut source)
    "matchingSince",  #258 (line in Coconut source)
    "matchingTrigger",  #259 (line in Coconut source)
    "matchingUntil",  #260 (line in Coconut source)
    "release",  #261 (line in Coconut source)
    "since",  #262 (line in Coconut source)
    "trigger",  #263 (line in Coconut source)
    "until"]  #264 (line in Coconut source)
