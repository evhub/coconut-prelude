#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xde31f996

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../prelude-source/tests/test_active.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Tests for Data.Active.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev75', '39', True)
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
    from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, count, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, starmap, reiterable, scan, groupsof, memoize, zip_longest, override, flatten, ident, call, safe_call, flip, const, lift, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, unfold, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, MatchError, CoconutWarning, MYPY, enumerate, filter, map, max, min, reversed, zip, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType]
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



if TYPE_CHECKING:  #5 (line in Coconut source)
    import typing as T  #5 (line in Coconut source)
else:  #5 (line in Coconut source)
    try:  #5 (line in Coconut source)
        T = _coconut.typing  #5 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #5 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #5 (line in Coconut source)

from prelude import fmap  #7 (line in Coconut source)
from prelude import Just  #7 (line in Coconut source)
from prelude import liftA2  #7 (line in Coconut source)
from prelude import nothing  #7 (line in Coconut source)
from prelude import _coconut_op_U3c_U2a_U3e  #7 (line in Coconut source)
from prelude import _coconut_op_U3c_U3e  #7 (line in Coconut source)
from prelude import pure  #7 (line in Coconut source)
from prelude.Data.Active import activeEnd  #8 (line in Coconut source)
from prelude.Data.Active import activeEra  #8 (line in Coconut source)
from prelude.Data.Active import activeStart  #8 (line in Coconut source)
from prelude.Data.Active import after  #8 (line in Coconut source)
from prelude.Data.Active import atTime  #8 (line in Coconut source)
from prelude.Data.Active import backwards  #8 (line in Coconut source)
from prelude.Data.Active import clamp  #8 (line in Coconut source)
from prelude.Data.Active import discrete  #8 (line in Coconut source)
from prelude.Data.Active import during  #8 (line in Coconut source)
from prelude.Data.Active import Era  #8 (line in Coconut source)
from prelude.Data.Active import interval  #8 (line in Coconut source)
from prelude.Data.Active import isConstant  #8 (line in Coconut source)
from prelude.Data.Active import isDynamic  #8 (line in Coconut source)
from prelude.Data.Active import mkActive  #8 (line in Coconut source)
from prelude.Data.Active import movie  #8 (line in Coconut source)
from prelude.Data.Active import runActive  #8 (line in Coconut source)
from prelude.Data.Active import setEra  #8 (line in Coconut source)
from prelude.Data.Active import shift  #8 (line in Coconut source)
from prelude.Data.Active import simulate  #8 (line in Coconut source)
from prelude.Data.Active import snapshot  #8 (line in Coconut source)
from prelude.Data.Active import stretch  #8 (line in Coconut source)
from prelude.Data.Active import stretchTo  #8 (line in Coconut source)
from prelude.Data.Active import trim  #8 (line in Coconut source)
from prelude.Data.Active import ui  #8 (line in Coconut source)
from prelude.Data.Active import _coconut_op_U2d_U3e_U3e  #34 (line in Coconut source)
from prelude.Data.Active import _coconut_op_U7c_U3e_U3e  #34 (line in Coconut source)


@_coconut_tco  #37 (line in Coconut source)
def constant(x: T.Any) -> T.Any:  #37 (line in Coconut source)
    return _coconut_tail_call_of(ui.__pure__)(x)  #37 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(constant)  #37 (line in Coconut source)


def test_values_over_time() -> None:  #40 (line in Coconut source)
    squares = fmap(lambda t: t * t, stretch(2, ui))  #41 (line in Coconut source)
    assert simulate(2, squares) == [0, 0.0625, 0.25, 0.5625, 1]  #42 (line in Coconut source)
    assert (  #43 (line in Coconut source)
        runActive(squares, 1) == 0.25  #44 (line in Coconut source)
        and activeStart(squares) == 0  #45 (line in Coconut source)
        and activeEnd(squares) == 1)  #46 (line in Coconut source)
    assert activeEra(squares) == Just(Era(0, 2)) and activeEra(constant(1)) == nothing  #48 (line in Coconut source)
    assert (  #49 (line in Coconut source)
        isDynamic(ui)  #50 (line in Coconut source)
        and isConstant(constant(1))  #51 (line in Coconut source)
        and simulate(30, constant(1)) == [1,]  #52 (line in Coconut source)
        and simulate(0, ui) == [])  #53 (line in Coconut source)
    assert len(simulate(30, ui)) == 31 and simulate(3, ui) == [0, 1 / 3, 2 / 3, 1]  #55 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_values_over_time)  #40 (line in Coconut source)


def test_eras() -> None:  #58 (line in Coconut source)
    assert (  #59 (line in Coconut source)
        activeEra(shift(2, ui)) == Just(Era(2, 3))  #60 (line in Coconut source)
        and runActive(shift(2, ui), 2.5) == 0.5)  #61 (line in Coconut source)
    assert activeEra(atTime(5, interval(1, 3))) == Just(Era(5, 7))  #63 (line in Coconut source)
    assert (  #64 (line in Coconut source)
        activeEra(stretchTo(5, interval(1, 3))) == Just(Era(1, 6))  #65 (line in Coconut source)
        and stretchTo(0, ui) == ui)  #66 (line in Coconut source)
    assert (  #68 (line in Coconut source)
        activeEra((during)(ui, interval(3, 7))) == Just(Era(3, 7))  #69 (line in Coconut source)
        and runActive((during)(ui, interval(3, 7)), 5) == 0.5)  #70 (line in Coconut source)
    assert (  #72 (line in Coconut source)
        activeEra((after)(ui, interval(3, 7))) == Just(Era(7, 8))  #73 (line in Coconut source)
        and (after)(ui, constant(1)) == ui)  #74 (line in Coconut source)
    assert activeEra(setEra(Era(1, 2), constant("x"))) == Just(Era(1, 2))  #76 (line in Coconut source)
    assert simulate(2, backwards(interval(1, 2))) == [2, 1.5, 1]  #77 (line in Coconut source)
    assert isConstant(snapshot(0.3, ui)) and runActive(snapshot(0.3, ui), 9) == 0.3  #78 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_eras)  #58 (line in Coconut source)


def test_ends() -> None:  #81 (line in Coconut source)
    assert [runActive(clamp(interval(1, 2)), t) for t in (0, 1.5, 3)] == [1, 1.5, 2]  #82 (line in Coconut source)
    words = mkActive(1, 2, const("x"))  #83 (line in Coconut source)
    assert [runActive((_coconut_op_U3c_U3e)(trim(words), constant("y")), t) for t in (0, 1.5, 3)] == [  #84 (line in Coconut source)
        "y", "xy", "y"]  #85 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_ends)  #81 (line in Coconut source)


def test_together() -> None:  #89 (line in Coconut source)
    assert simulate(1, liftA2((_coconut.operator.add), interval(0, 1), interval(2, 3))) == [0, 2, 4, 6]  #90 (line in Coconut source)
    assert simulate(1, (_coconut_op_U3c_U2a_U3e)(pure(_coconut_left_section(_coconut.operator.mul, 10)), interval(0, 2))) == [0, 10, 20]  #91 (line in Coconut source)
    a, b = mkActive(0, 1, lambda t: f"a{t}"), mkActive(5, 6, lambda t: f"b{t}")  #92 (line in Coconut source)
    assert simulate(1, (_coconut_op_U2d_U3e_U3e)(a, b)) == ["a0b4", "a1b5", "a2b6"]  #93 (line in Coconut source)
    assert simulate(1, (_coconut_op_U2d_U3e_U3e)(trim(a), trim(b))) == ["a0", "a1b5", "b6"]  #94 (line in Coconut source)
    assert simulate(2, (_coconut_op_U7c_U3e_U3e)(a, b)) == ["a0", "a0.5", "a1", "b5.5", "b6"]  #95 (line in Coconut source)
    assert simulate(1, movie([a, b, a])) == ["a0", "a1", "b6", "a1"]  #96 (line in Coconut source)
    assert (  #97 (line in Coconut source)
        simulate(1, (_coconut_op_U7c_U3e_U3e)(a, constant("c"))) == ["a0", "a1"]  #98 (line in Coconut source)
        and runActive((_coconut_op_U7c_U3e_U3e)(a, constant("c")), 2) == "c")  #99 (line in Coconut source)
    assert simulate(4, discrete("abcd")) == ["a", "b", "c", "d", "d"]  #101 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_together)  #89 (line in Coconut source)
