#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xe385de2b

# Compiled with Coconut version 3.4.0-post_dev141
# This file was compiled from ../../prelude-source/tests/test_reactive_banana.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Tests for Reactive.Banana, most of which compare it with its Model."""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev141', '39', True)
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
    from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, count, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, starmap, reiterable, scan, groupsof, memoize, zip_longest, override, flatten, ident, call, safe_call, flip, const, lift, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, unfold, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, py_isinstance, py_issubclass, MatchError, CoconutWarning, MYPY, enumerate, filter, isinstance, issubclass, map, max, min, reversed, zip, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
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



import gc  #3 (line in Coconut source)
if TYPE_CHECKING:  #4 (line in Coconut source)
    import typing as T  #4 (line in Coconut source)
else:  #4 (line in Coconut source)
    try:  #4 (line in Coconut source)
        T = _coconut.typing  #4 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #4 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #4 (line in Coconut source)

import pytest  #6 (line in Coconut source)

import prelude.Reactive.Banana as B  #8 (line in Coconut source)
import prelude.Reactive.Banana.Model as M  #9 (line in Coconut source)
from prelude import fmap  #10 (line in Coconut source)
from prelude import Just  #10 (line in Coconut source)
from prelude import Left  #10 (line in Coconut source)
from prelude import Maybe  #10 (line in Coconut source)
from prelude import Right  #10 (line in Coconut source)
from prelude import Unit  #10 (line in Coconut source)
from prelude import bind  #10 (line in Coconut source)
from prelude import liftA2  #10 (line in Coconut source)
from prelude import mappend  #10 (line in Coconut source)
from prelude import nothing  #10 (line in Coconut source)
from prelude import pure  #10 (line in Coconut source)
from prelude.Control.Monad.Fix import mfix  #23 (line in Coconut source)
from prelude.Control.Monad.IO.Class import liftIO  #24 (line in Coconut source)
from prelude.Data.IORef import IORef  #25 (line in Coconut source)
from prelude.Data.IORef import modifyIORef  #25 (line in Coconut source)
from prelude.Data.IORef import newIORef  #25 (line in Coconut source)
from prelude.Data.IORef import readIORef  #25 (line in Coconut source)
from prelude.Data.These import That  #26 (line in Coconut source)
from prelude.Data.These import These  #26 (line in Coconut source)
from prelude.Data.These import This  #26 (line in Coconut source)
from prelude.Reactive.Banana.Combinators import _coconut_op_U3c_U40_U3e  #27 (line in Coconut source)
from prelude.Reactive.Banana.Combinators import _coconut_op_U3c_U40  #27 (line in Coconut source)
from prelude.Reactive.Banana.Combinators import _coconut_op_U40_U3e  #27 (line in Coconut source)
_coconut_star_import_0 = _coconut_star_import(_coconut.globals(), "prelude.Reactive.Banana.Frameworks")  # NOQA (all of it is tested)  #28 (line in Coconut source)
from prelude.Reactive.Banana.Frameworks import *  # NOQA (all of it is tested)  #28 (line in Coconut source)
_coconut_star_import_0.finish()  # NOQA (all of it is tested)  #28 (line in Coconut source)
from prelude.Test.QuickCheck import arbitrary  #29 (line in Coconut source)
from prelude.Test.QuickCheck import forAll  #29 (line in Coconut source)
from prelude.Test.QuickCheck import isSuccess  #29 (line in Coconut source)
from prelude.Test.QuickCheck import quickCheckWithResult  #29 (line in Coconut source)
from prelude.Test.QuickCheck import stdArgs  #29 (line in Coconut source)
from prelude.base.do_notation import do  #36 (line in Coconut source)
from prelude.base.io import IO  #37 (line in Coconut source)
from prelude.base.io import unIO  #37 (line in Coconut source)

if TYPE_CHECKING:  #39 (line in Coconut source)
    Inputs = _coconut.TypeAliasType("Inputs", 'T.List[Maybe[int]]')  # type: _coconut.typing.TypeAlias  #39 (line in Coconut source)
else:  #39 (line in Coconut source)
    Inputs = _coconut_type_alias('Inputs', 'T.List[Maybe[int]]', _coconut.globals())  #39 (line in Coconut source)



# Programs, for either module:


@_coconut_tco  #45 (line in Coconut source)
def _evens(m: T.Any, e: T.Any) -> T.Any:  #45 (line in Coconut source)
    return _coconut_tail_call_of(m.filterJust)(fmap(lambda x: Just(x) if x % 2 == 0 else nothing, e))  #46 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_evens)  #45 (line in Coconut source)


def _program(name: str, m: T.Any) -> _coconut.typing.Callable[[T.Any], T.Any]:  #49 (line in Coconut source)
    return {"same": lambda e: pure(e),  #50 (line in Coconut source)
        "fmap": lambda e: pure(fmap((_coconut_complex_partial(_coconut.operator.mul, {1: 2}, 2, ())), e)),  #51 (line in Coconut source)
        "never": lambda e: pure(m.unionWith((_coconut.operator.add), m.never, e)),  #52 (line in Coconut source)
        "filter": lambda e: pure(_evens(m, e)),  #53 (line in Coconut source)
        "union": lambda e: pure(m.unionWith((_coconut.operator.add), _evens(m, e), fmap((_coconut_complex_partial(_coconut.operator.mul, {1: 10}, 2, ())), e))),  #54 (line in Coconut source)
        "merge": lambda e: pure(  #55 (line in Coconut source)
            m.mergeWith(  #56 (line in Coconut source)
                lambda x: ("this", x), lambda y: ("that", y), lambda x, y: (x, y), _evens(m, e), e)),  #57 (line in Coconut source)
        "stepper": lambda e: bind(  #60 (line in Coconut source)
            m.stepper(0, e), lambda b: pure(m.apply(fmap(lambda x: lambda y: (x, y), b), e))),  #61 (line in Coconut source)
        "accum": lambda e: m.accumE(0, fmap(lambda x: (_coconut_complex_partial(_coconut.operator.add, {1: x}, 2, ())), e)),  #63 (line in Coconut source)
        "lifted": lambda e: bind(m.stepper(1, e), lambda b: bind(m.stepper(2, _evens(m, e)), lambda c: (  #64 (line in Coconut source)
            pure(m.apply(b.__fmap__(lambda x: lambda y: lambda z: (x, y, z)).__ap__(c), e))))),  #65 (line in Coconut source)
        "observe": lambda e: bind(  #67 (line in Coconut source)
            m.stepper(0, e), lambda b: pure(m.observeE(fmap(const(m.valueB(b)), _evens(m, e))))),  #68 (line in Coconut source)
        # a counter that starts at each even number
        "switch": lambda e: m.switchE(  #71 (line in Coconut source)
            m.never, m.observeE(fmap(const(m.accumE(0, fmap(lambda x: (_coconut_complex_partial(_coconut.operator.add, {1: x}, 2, ())), e))), _evens(m, e)))),  #72 (line in Coconut source)
        "switchB": lambda e: bind(  #74 (line in Coconut source)
            (bind)(m.stepper(-1, e),  #75 (line in Coconut source)
                (lambda b: m.switchB(  #76 (line in Coconut source)
                    b, m.observeE(fmap(lambda x: m.stepper(x, fmap((_coconut_complex_partial(_coconut.operator.mul, {1: 100}, 2, ())), e)), _evens(m, e)))))),  #77 (line in Coconut source)
            lambda b: pure(m.apply(fmap(lambda x: lambda y: (x, y), b), e)))  #80 (line in Coconut source)
        }[name]  #82 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_program)  #49 (line in Coconut source)


@pytest.mark.parametrize("name", [  #85 (line in Coconut source)
    "same",  #86 (line in Coconut source)
    "fmap",  #87 (line in Coconut source)
    "never",  #88 (line in Coconut source)
    "filter",  #89 (line in Coconut source)
    "union",  #90 (line in Coconut source)
    "merge",  #91 (line in Coconut source)
    "stepper",  #92 (line in Coconut source)
    "accum",  #93 (line in Coconut source)
    "lifted",  #94 (line in Coconut source)
    "observe",  #95 (line in Coconut source)
    "switch",  #96 (line in Coconut source)
    "switchB"])  #97 (line in Coconut source)
@_coconut_lazy_annotated  #99 (line in Coconut source)
def test_model(name: str) -> None:  #99 (line in Coconut source)
    def agrees(inputs: Inputs) -> bool:  #100 (line in Coconut source)
        return unIO(B.interpret(_program(name, B), inputs)) == M.interpret(  #101 (line in Coconut source)
            _program(name, M), inputs)  #102 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(agrees, None, lambda: {"Inputs": lambda: Inputs, "bool": lambda: bool})  #100 (line in Coconut source)


    result = unIO(  #105 (line in Coconut source)
        quickCheckWithResult(  #106 (line in Coconut source)
            stdArgs._replace(chatty=False, maxSuccess=40),  #107 (line in Coconut source)
            forAll(arbitrary(Inputs), agrees)))  #108 (line in Coconut source)
    assert isSuccess(result), result.output  #111 (line in Coconut source)



def _given(func: T.Any, inputs: T.List[T.Any]) -> T.List[T.Any]:  #114 (line in Coconut source)
    """What comes out for each of the inputs, with None for nothing."""  #115 (line in Coconut source)
    return [  #116 (line in Coconut source)
        x.x if (isinstance)(x, Just) else None  #117 (line in Coconut source)
        for x in unIO(  #118 (line in Coconut source)
            B.interpret(func, [nothing if i is None else Just(i) for i in inputs]))]  #119 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_given)  #114 (line in Coconut source)


def test_accumulating() -> None:  #124 (line in Coconut source)
    assert _given(lambda e: B.accumE("x", fmap(lambda c: (_coconut_complex_partial(_coconut.operator.add, {1: c}, 2, ())), e)), ["y", None, "z"]) == [  #125 (line in Coconut source)
        "xy", None, "xyz"]  #126 (line in Coconut source)
    counting = lambda e: (fmap)(lambda b: (_coconut_op_U3c_U40)(b, e), B.accumB(0, fmap(const((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ()))), e)))  #128 (line in Coconut source)
    assert _given(counting, (list)("abc")) == [0, 1, 2]  #129 (line in Coconut source)
    pairs = lambda e: (fmap)(_coconut.operator.itemgetter((0)), B.mapAccum(0, fmap(lambda x: lambda total: (total + x, total + 1), e)))  #130 (line in Coconut source)
    assert _given(pairs, [10, 20, 30]) == [10, 21, 32]  #133 (line in Coconut source)
    both = lambda e: B.accumE(1, B.unions([fmap(const((_coconut_complex_partial(_coconut.operator.mul, {1: 2}, 2, ()))), e), fmap(const((_coconut_complex_partial(_coconut.operator.add, {1: 3}, 2, ()))), e)]))  #134 (line in Coconut source)
    assert _given(both, [0, 0]) == [8, 22]  #135 (line in Coconut source)
    assert _given(lambda e: B.accumE(1, B.unions([])), [0,]) == [None,]  #136 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_accumulating)  #124 (line in Coconut source)


def test_operators() -> None:  #139 (line in Coconut source)
    assert (  #140 (line in Coconut source)
        _given(  #141 (line in Coconut source)
            lambda e: (fmap)(  #142 (line in Coconut source)
                lambda b: (_coconut_op_U3c_U40_U3e)(fmap(lambda x: lambda y: x - y, b), e),  #143 (line in Coconut source)
            B.stepper(0, e)),  #142 (line in Coconut source)
            [5, 7])  #145 (line in Coconut source)
        == [-5, -2])  #147 (line in Coconut source)
    assert _given(lambda e: (fmap)(lambda b: (_coconut_op_U40_U3e)(e, b), B.stepper(0, e)), [5, 7]) == [0, 5]  #149 (line in Coconut source)
    assert _given(lambda e: (fmap)(lambda b: (_coconut_op_U3c_U40)((b * 2 + 1), e), B.stepper(0, e)), [5, 7]) == [  #150 (line in Coconut source)
        1, 11]  #151 (line in Coconut source)
    assert (  #153 (line in Coconut source)
        _given(  #154 (line in Coconut source)
            lambda e: (fmap)(lambda b: (_coconut_op_U3c_U40)(liftA2((_coconut_comma_op), b, pure("k")), e), B.stepper(4, e)), [5, 7])  #155 (line in Coconut source)
        == [(4, "k"), (5, "k")])  #157 (line in Coconut source)
    assert _given(lambda e: pure(mappend(e, fmap(lambda x: x[::-1], e))), ["ab", "c"]) == [  #159 (line in Coconut source)
        "abba", "cc"]  #160 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_operators)  #139 (line in Coconut source)


def test_filtering() -> None:  #164 (line in Coconut source)
    assert _given(lambda e: pure(B.filterE((_coconut_complex_partial(_coconut.operator.gt, {1: 2}, 2, ())), e)), [1, 3]) == [None, 3]  #165 (line in Coconut source)
    lefts = lambda e: pure(B.split(fmap(lambda x: Left(x) if x < 0 else Right(x), e))[0])  #166 (line in Coconut source)
    rights = lambda e: pure(B.split(fmap(lambda x: Left(x) if x < 0 else Right(x), e))[1])  #167 (line in Coconut source)
    assert (_given(lefts, [1, -1]), _given(rights, [1, -1])) == ([None, -1], [1, None])  #168 (line in Coconut source)
    assert _given(B.once, [None, 1, 2, 3]) == [None, 1, None, None]  #169 (line in Coconut source)
    assert (  #170 (line in Coconut source)
        _given(  #171 (line in Coconut source)
            lambda e: (fmap)(  #172 (line in Coconut source)
                lambda b: B.filterApply(fmap(lambda old: lambda new: new > old, b), e),  #173 (line in Coconut source)
            B.stepper(0, e)),  #172 (line in Coconut source)
            [3, 2, 5])  #175 (line in Coconut source)
        == [3, None, 5])  #177 (line in Coconut source)
    assert _given(lambda e: pure(B.merge(B.filterE((_coconut_complex_partial(_coconut.operator.gt, {1: 1}, 2, ())), e), B.filterE((_coconut_complex_partial(_coconut.operator.lt, {1: 3}, 2, ())), e))), [1, 2, 3]) == [  #179 (line in Coconut source)
        That(1), These(2, 2), This(3)]  #180 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_filtering)  #164 (line in Coconut source)


def test_recursion() -> None:  #184 (line in Coconut source)
    @do  #185 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"B": lambda: not TYPE_CHECKING and B, "int": lambda: not TYPE_CHECKING and int, "str": lambda: not TYPE_CHECKING and str})  #186 (line in Coconut source)
    async def vending(eCoin: B.Event[int]) -> B.Moment[B.Event[str]]:  #186 (line in Coconut source)
        bLeft = await B.accumB(50, B.unions([  #187 (line in Coconut source)
            fmap(lambda coin: (_coconut_complex_partial(_coconut_minus, {1: coin}, 2, ())), eCoin),  #188 (line in Coconut source)
            fmap(const(const(50)), B.laterE(lambda: eSold))]))  #189 (line in Coconut source)
        eSold = B.whenE(fmap((_coconut_complex_partial(_coconut.operator.le, {1: 0}, 2, ())), bLeft), eCoin)  #191 (line in Coconut source)
        return pure(fmap(const("juice"), eSold))  #192 (line in Coconut source)


    assert _given(vending, [20, 20, 20, 20, 10]) == [None, None, None, "juice", None]  #194 (line in Coconut source)
    fixed = lambda e: (bind)(mfix(lambda again: (fmap)(lambda b: b, B.stepper(1, (fmap)(_coconut_complex_partial(_coconut.operator.mul, {1: 2}, 2, ()), (_coconut_op_U3c_U40)(B.laterB(again), e))))),  #195 (line in Coconut source)
        (lambda b: pure((_coconut_op_U3c_U40)(b, e))))  #196 (line in Coconut source)
    assert _given(fixed, [0, 0, 0]) == [1, 2, 4]  #198 (line in Coconut source)
    with pytest.raises(RecursionError, match="depends on itself"):  #199 (line in Coconut source)
        _given(lambda e: mfix(lambda again: pure(B.unionWith((_coconut.operator.add), e, B.laterE(again)))), [1,])  #200 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_recursion)  #184 (line in Coconut source)


@do  #203 (line in Coconut source)
@_coconut_lazy_annotated  #204 (line in Coconut source)
async def _logging(  #204 (line in Coconut source)
    description: T.Any  #205 (line in Coconut source)
    ) -> IO[(_coconut.typing.Tuple[EventNetwork, T.Any, IORef[T.List[T.Any]]])]:  #206 (line in Coconut source)
    log = await newIORef([])  #207 (line in Coconut source)
    source, fire = await newAddHandler()  #208 (line in Coconut source)
    network = await compile(description(source, lambda x: modifyIORef(log, (_coconut_complex_partial(_coconut.operator.add, {1: [x,]}, 2, ())))))  #209 (line in Coconut source)
    await actuate(network)  #210 (line in Coconut source)
    return pure((network, fire, log))  #211 (line in Coconut source)



@_coconut_tco  #214 (line in Coconut source)
def _fired(description: T.Any, inputs: _coconut.typing.Iterable[T.Any]) -> T.List[T.Any]:  #214 (line in Coconut source)
    """What a network logs when these come in."""  #215 (line in Coconut source)
    _, fire, log = unIO(_logging(description))  #216 (line in Coconut source)
    consume((unIO(fire(x)) for x in inputs))  #217 (line in Coconut source)
    return _coconut_tail_call_of(unIO)(readIORef(log))  #218 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_fired)  #214 (line in Coconut source)


def test_reactimate() -> None:  #221 (line in Coconut source)
    @do  #222 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"AddHandler": lambda: not TYPE_CHECKING and AddHandler, "int": lambda: not TYPE_CHECKING and int, "T": lambda: not TYPE_CHECKING and T, "MomentIO": lambda: not TYPE_CHECKING and MomentIO, "Unit": lambda: not TYPE_CHECKING and Unit})  #223 (line in Coconut source)
    async def network(source: AddHandler[int], log: T.Any) -> MomentIO[Unit]:  #223 (line in Coconut source)
        e = await fromAddHandler(source)  #224 (line in Coconut source)
        total = await B.accumB(0, fmap(lambda x: (_coconut_complex_partial(_coconut.operator.add, {1: x}, 2, ())), e))  #225 (line in Coconut source)
        await reactimate(fmap(lambda x: log(("in", x)), e))  #226 (line in Coconut source)
        changed = await changes(total)  #227 (line in Coconut source)
        await reactimate_(fmap(_coconut_lambda_partial(fmap, lambda x: log(("total", x))), changed))  #228 (line in Coconut source)
        return reactimate(fmap(lambda x: log(("before", x)), (_coconut_op_U3c_U40)(total, e)))  #229 (line in Coconut source)


    assert _fired(network, [1, 2]) == [  #231 (line in Coconut source)
        ("in", 1), ("total", 1), ("before", 0), ("in", 2), ("total", 3), ("before", 1)]  #232 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_reactimate)  #221 (line in Coconut source)


def test_pausing() -> None:  #236 (line in Coconut source)
    network, fire, log = unIO(  #237 (line in Coconut source)
        _logging(  #238 (line in Coconut source)
            lambda source, log: (bind)(fromAddHandler(source),  #239 (line in Coconut source)
                (lambda e: reactimate(fmap(log, e))))))  #240 (line in Coconut source)
    unIO(fire(1))  #244 (line in Coconut source)
    unIO(pause(network))  #245 (line in Coconut source)
    unIO(fire(2))  #246 (line in Coconut source)
    unIO(actuate(network))  #247 (line in Coconut source)
    unIO(fire(3))  #248 (line in Coconut source)
    assert unIO(readIORef(log)) == [1, 3]  #249 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_pausing)  #236 (line in Coconut source)


def test_firing_inside_of_a_network() -> None:  #252 (line in Coconut source)
    @do  #253 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"AddHandler": lambda: not TYPE_CHECKING and AddHandler, "int": lambda: not TYPE_CHECKING and int, "T": lambda: not TYPE_CHECKING and T, "MomentIO": lambda: not TYPE_CHECKING and MomentIO, "Unit": lambda: not TYPE_CHECKING and Unit})  #254 (line in Coconut source)
    async def network(source: AddHandler[int], log: T.Any) -> MomentIO[Unit]:  #254 (line in Coconut source)
        e = await fromAddHandler(source)  #255 (line in Coconut source)
        doubled = await mapEventIO(lambda x: (asIO)(pure(2 * x), x), e)  #256 (line in Coconut source)
        await reactimate(fmap(log, doubled))  #257 (line in Coconut source)
        b, setB = await newBehavior("start")  #258 (line in Coconut source)
        await reactimate(fmap(lambda x: setB(f"at {x}"), e))  #259 (line in Coconut source)
        await liftIOLater(log("compiled"))  #260 (line in Coconut source)
        return reactimate(fmap(log, (_coconut_op_U3c_U40)(b, doubled)))  #261 (line in Coconut source)


    asIO = lambda m, _: (bind)(IO.__pure__(None), const(m))  #263 (line in Coconut source)
    assert _fired(network, [1, 2]) == ["compiled", 2, "start", 4, "at 1"]  #264 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_firing_inside_of_a_network)  #252 (line in Coconut source)


def test_execute_and_polling() -> None:  #267 (line in Coconut source)
    counter = unIO(newIORef(0))  #268 (line in Coconut source)

    @do  #270 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"AddHandler": lambda: not TYPE_CHECKING and AddHandler, "int": lambda: not TYPE_CHECKING and int, "T": lambda: not TYPE_CHECKING and T, "MomentIO": lambda: not TYPE_CHECKING and MomentIO, "Unit": lambda: not TYPE_CHECKING and Unit})  #271 (line in Coconut source)
    async def network(source: AddHandler[int], log: T.Any) -> MomentIO[Unit]:  #271 (line in Coconut source)
        e = await fromAddHandler(source)  #272 (line in Coconut source)
        polled = await fromPoll(  #273 (line in Coconut source)
            (bind)(modifyIORef(counter, (_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ()))), const(readIORef(counter))))  #274 (line in Coconut source)
        await reactimate(fmap(log, (_coconut_op_U3c_U40)(liftA2((_coconut_comma_op), polled, polled), e)))  #276 (line in Coconut source)
        made = await execute(  #277 (line in Coconut source)
            fmap(  #278 (line in Coconut source)
                lambda x: (bind)(liftIO(log(("made", x))), const(  #279 (line in Coconut source)
                    B.accumE(x, fmap(lambda y: (_coconut_complex_partial(_coconut.operator.add, {1: y}, 2, ())), e)))),  #280 (line in Coconut source)
                e))  #282 (line in Coconut source)
        newest = await B.switchE(B.never, made)  #285 (line in Coconut source)
        return reactimate(fmap(log, newest))  #286 (line in Coconut source)


    assert _fired(network, [1, 10]) == [("made", 1), (1, 1), ("made", 10), (2, 2), 12]  #288 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_execute_and_polling)  #267 (line in Coconut source)


def test_simple_use() -> None:  #291 (line in Coconut source)
    inputs = [Just(1), nothing, Just(2)]  #292 (line in Coconut source)
    assert unIO(interpretFrameworks(lambda e: B.accumE(0, fmap(lambda x: (_coconut_complex_partial(_coconut.operator.add, {1: x}, 2, ())), e)), inputs)) == [  #293 (line in Coconut source)
        Just(1), nothing, Just(3)]  #294 (line in Coconut source)
    source, fire = unIO(newAddHandler())  #296 (line in Coconut source)
    log = unIO(newIORef([]))  #297 (line in Coconut source)
    even = filterIO(lambda x: IO.__pure__(x % 2 == 0), fmap((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())), source))  #298 (line in Coconut source)
    stop = unIO(  #299 (line in Coconut source)
        register(  #300 (line in Coconut source)
            interpretAsHandler(lambda e: B.accumE(0, fmap(lambda x: (_coconut_complex_partial(_coconut.operator.add, {1: x}, 2, ())), e)), even),  #301 (line in Coconut source)
            lambda x: modifyIORef(log, (_coconut_complex_partial(_coconut.operator.add, {1: [x,]}, 2, ())))))  #302 (line in Coconut source)
    consume((unIO(fire(x)) for x in [1, 2, 3]))  #305 (line in Coconut source)
    unIO(stop)  #306 (line in Coconut source)
    unIO(fire(5))  #307 (line in Coconut source)
    assert unIO(readIORef(log)) == [2, 6]  #308 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_simple_use)  #291 (line in Coconut source)


def test_what_nothing_uses_is_forgotten() -> None:  #311 (line in Coconut source)
    @do  #312 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"AddHandler": lambda: not TYPE_CHECKING and AddHandler, "int": lambda: not TYPE_CHECKING and int, "T": lambda: not TYPE_CHECKING and T, "MomentIO": lambda: not TYPE_CHECKING and MomentIO, "Unit": lambda: not TYPE_CHECKING and Unit})  #313 (line in Coconut source)
    async def network(source: AddHandler[int], log: T.Any) -> MomentIO[Unit]:  #313 (line in Coconut source)
        e = await fromAddHandler(source)  #314 (line in Coconut source)
        counting = await execute(fmap(const(B.accumE(0, fmap(const((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ()))), e))), e))  #315 (line in Coconut source)
        newest = await B.switchE(B.never, counting)  #316 (line in Coconut source)
        return reactimate(fmap(log, newest))  #317 (line in Coconut source)


    running, fire, log = unIO(_logging(network))  #319 (line in Coconut source)
    consume((unIO(fire(x)) for x in range(50)))  #320 (line in Coconut source)
    gc.collect()  #321 (line in Coconut source)
    assert unIO(getSize(running)) < 8  #322 (line in Coconut source)
    assert unIO(readIORef(log)) == [2,] * 49  #323 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_what_nothing_uses_is_forgotten)  #311 (line in Coconut source)


def test_a_failure_changes_nothing() -> None:  #326 (line in Coconut source)
    @do  #327 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"AddHandler": lambda: not TYPE_CHECKING and AddHandler, "int": lambda: not TYPE_CHECKING and int, "T": lambda: not TYPE_CHECKING and T, "MomentIO": lambda: not TYPE_CHECKING and MomentIO, "Unit": lambda: not TYPE_CHECKING and Unit})  #328 (line in Coconut source)
    async def network(source: AddHandler[int], log: T.Any) -> MomentIO[Unit]:  #328 (line in Coconut source)
        e = await fromAddHandler(source)  #329 (line in Coconut source)
        total = await B.accumE(0, fmap(lambda x: (_coconut_complex_partial(_coconut.operator.add, {1: (12 // x)}, 2, ())), e))  #330 (line in Coconut source)
        return reactimate(fmap(log, total))  #331 (line in Coconut source)


    _, fire, log = unIO(_logging(network))  #333 (line in Coconut source)
    unIO(fire(4))  #334 (line in Coconut source)
    with pytest.raises(ZeroDivisionError):  #335 (line in Coconut source)
        unIO(fire(0))  #336 (line in Coconut source)
    unIO(fire(6))  #337 (line in Coconut source)
    assert unIO(readIORef(log)) == [3, 5]  #338 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_a_failure_changes_nothing)  #326 (line in Coconut source)
