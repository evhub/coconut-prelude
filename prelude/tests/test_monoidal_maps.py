#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x562abe24

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../prelude-source/tests/test_monoidal_maps.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Tests for Data.Map.Monoidal, Data.IntMap.Monoidal, Data.HashMap.Monoidal, and Data.MemoTrie."""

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



import prelude.Data.HashMap.Monoidal as H  #3 (line in Coconut source)
import prelude.Data.IntMap.Monoidal as I  #4 (line in Coconut source)
import prelude.Data.Map as Map  #5 (line in Coconut source)
import prelude.Data.Map.Monoidal as M  #6 (line in Coconut source)
from prelude import foldMap  #7 (line in Coconut source)
from prelude import Just  #7 (line in Coconut source)
from prelude import nothing  #7 (line in Coconut source)
from prelude import show  #7 (line in Coconut source)
from prelude import traverse  #7 (line in Coconut source)
from prelude import Left  #7 (line in Coconut source)
from prelude import Right  #7 (line in Coconut source)
from prelude import _coconut_op_U3c_U3e  #8 (line in Coconut source)
from prelude.base.classes import mconcat  #9 (line in Coconut source)
from prelude.base.classes import mempty  #9 (line in Coconut source)
from prelude.base.classes import fmap  #9 (line in Coconut source)
from prelude.Data.Map.Monoidal import MonoidalMap  #10 (line in Coconut source)
from prelude.Data.MemoTrie import memo  #11 (line in Coconut source)
from prelude.Data.MemoTrie import memo2  #11 (line in Coconut source)
from prelude.Data.MemoTrie import memoFix  #11 (line in Coconut source)
from prelude.Data.MemoTrie import mup  #11 (line in Coconut source)
from prelude.Data.Monoid import Sum  #12 (line in Coconut source)


def test_mappend() -> None:  #15 (line in Coconut source)
    m = (_coconut_op_U3c_U3e)(MonoidalMap({"a": Sum(1), "b": Sum(2)}), MonoidalMap(  #16 (line in Coconut source)
        {"a": Sum(10), "c": Sum(3)}))  #17 (line in Coconut source)
    assert (  #19 (line in Coconut source)
        m == MonoidalMap({"a": Sum(11), "b": Sum(2), "c": Sum(3)})  #20 (line in Coconut source)
        and type(m) is MonoidalMap)  #21 (line in Coconut source)
    assert (_coconut_op_U3c_U3e)(m, mempty) == m == mconcat([m, MonoidalMap()])  #23 (line in Coconut source)
    counts = foldMap(lambda c: M.singleton(c, Sum(1)), "banana")  #24 (line in Coconut source)
    assert (  #25 (line in Coconut source)
        counts == {"b": Sum(1), "a": Sum(3), "n": Sum(2)} and type(counts) is MonoidalMap)  #26 (line in Coconut source)
    grouped = foldMap(lambda w: M.singleton(len(w), [w,]), ["a", "bc", "d"])  #28 (line in Coconut source)
    assert grouped == {1: ["a", "d"], 2: ["bc",]}  #29 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_mappend)  #15 (line in Coconut source)


def test_nested() -> None:  #32 (line in Coconut source)
    sales = [("mon", "tea", 1), ("tue", "tea", 2), ("mon", "tea", 3), ("mon", "cake", 4)]  #33 (line in Coconut source)
    if TYPE_CHECKING:  #34 (line in Coconut source)
        _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([(MonoidalMap({day: MonoidalMap({what: Sum(n)})})) for [day, what, n] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #35 (line in Coconut source)
    else:  #34 (line in Coconut source)
        @_coconut_tco  #34 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #34 (line in Coconut source)
        def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #34 (line in Coconut source)
            if TYPE_CHECKING:  #34 (line in Coconut source)
                _coconut_match_set_name_day = _coconut_sentinel  #34 (line in Coconut source)
                _coconut_match_set_name_what = _coconut_sentinel  #34 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_sentinel  #34 (line in Coconut source)
                day = _coconut_sentinel  #34 (line in Coconut source)
                what = _coconut_sentinel  #34 (line in Coconut source)
                n = _coconut_sentinel  #34 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #34 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #34 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #34 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((day, what, n),)', _coconut_match_args, _coconut_match_kwargs)  #34 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_match_args[0]  #34 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_0) == 3)):  #34 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((day, what, n),)', _coconut_match_args, _coconut_match_kwargs)  #34 (line in Coconut source)
            _coconut_match_set_name_day = _coconut_match_temp_0[0]  #34 (line in Coconut source)
            _coconut_match_set_name_what = _coconut_match_temp_0[1]  #34 (line in Coconut source)
            _coconut_match_set_name_n = _coconut_match_temp_0[2]  #34 (line in Coconut source)
            if _coconut_match_kwargs:  #34 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((day, what, n),)', _coconut_match_args, _coconut_match_kwargs)  #34 (line in Coconut source)
            day = _coconut_match_set_name_day  #34 (line in Coconut source)
            what = _coconut_match_set_name_what  #34 (line in Coconut source)
            n = _coconut_match_set_name_n  #34 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #34 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((day, what, n),)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #34 (line in Coconut source)
            return _coconut_tail_call_of(MonoidalMap)({day: MonoidalMap({what: Sum(n)})})  #35 (line in Coconut source)

    by_day = foldMap(  #34 (line in Coconut source)
        (((lambda _coconut_lambda_arg_0: ([(MonoidalMap({day: MonoidalMap({what: Sum(n)})})) for [day, what, n] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0)), sales)  #35 (line in Coconut source)
    assert by_day == {"mon": {"tea": Sum(4), "cake": Sum(4)}, "tue": {"tea": Sum(2)}}  #37 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_nested)  #32 (line in Coconut source)


def test_functions_keep_the_type() -> None:  #40 (line in Coconut source)
    m = M.fromList([(1, "a"), (2, "b"), (3, "c")])  #41 (line in Coconut source)
    kept = [  #42 (line in Coconut source)
        m,  #43 (line in Coconut source)
        M.insert(4, "d", m),  #44 (line in Coconut source)
        M.delete(1, m),  #45 (line in Coconut source)
        M.filter((_coconut_complex_partial(_coconut.operator.gt, {1: "a"}, 2, ())), m),  #46 (line in Coconut source)
        M.map((_coconut_complex_partial(_coconut.operator.add, {1: "!"}, 2, ())), m),  #47 (line in Coconut source)
        *M.partition((_coconut_complex_partial(_coconut.operator.gt, {1: "a"}, 2, ())), m),  #48 (line in Coconut source)
        M.mapAccum(lambda n, x: (n + 1, x), 0, m)[1],  #49 (line in Coconut source)
        (maybe_snd)(M.minView(m)),  #50 (line in Coconut source)
        M.splitLookup(2, m)[2],  #51 (line in Coconut source)
        *M.splitRoot(m),  #52 (line in Coconut source)
        M.traverseWithKey(lambda _, x: Just(x), m).x,  #53 (line in Coconut source)
        *M.mapEither(lambda x: Left(x) if x > "a" else Right(x), m),  #54 (line in Coconut source)
        fmap((_coconut_complex_partial(_coconut.operator.add, {1: "!"}, 2, ())), m),  #55 (line in Coconut source)
        traverse(Just, m).x,  #56 (line in Coconut source)
        M.unionWith((_coconut.operator.add), m, m),  #57 (line in Coconut source)
        M.empty]  #58 (line in Coconut source)
    assert [type(k) for k in kept] == [MonoidalMap,] * len(kept)  #60 (line in Coconut source)
    assert (  #61 (line in Coconut source)
        M.minView(m) == Just(("a", {2: "b", 3: "c"})) and M.minView(M.empty) == nothing)  #62 (line in Coconut source)
    assert (  #64 (line in Coconut source)
        M.splitLookup(2, m) == ({1: "a"}, Just("b"), {3: "c"})  #65 (line in Coconut source)
        and M.lookup(1, m) == Just("a"))  #66 (line in Coconut source)
    assert type(M.getMonoidalMap(m)) is frozendict and M.getMonoidalMap(m) == m  #68 (line in Coconut source)
    # Data.Map's functions still return ordinary maps
    assert type(Map.insert(4, "d", m)) is frozendict  #70 (line in Coconut source)
    assert show(M.singleton(1, 2)) == "fromList [(1,2)]"  #71 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_functions_keep_the_type)  #40 (line in Coconut source)


maybe_snd = lambda m: m.x[1]  #74 (line in Coconut source)


def test_other_maps() -> None:  #77 (line in Coconut source)
    assert (_coconut_op_U3c_U3e)(I.MonoidalIntMap({1: [2,]}), I.singleton(1, [3,])) == {1: [2, 3]}  #78 (line in Coconut source)
    m = H.MonoidalHashMap({"a": [1,]})  #79 (line in Coconut source)
    assert H.lookupM("a", m) == [1,] and H.lookupM("b", m) == []  #80 (line in Coconut source)
    assert (  #81 (line in Coconut source)
        H.modify((_coconut_complex_partial(_coconut.operator.add, {1: [2,]}, 2, ())), "a", m) == {"a": [1, 2]}  #82 (line in Coconut source)
        and H.modify((_coconut_complex_partial(_coconut.operator.add, {1: [2,]}, 2, ())), "b", m) == {"a": [1,], "b": [2,]})  #83 (line in Coconut source)
    assert H.modifyDef([0,], (_coconut_complex_partial(_coconut.operator.add, {1: [2,]}, 2, ())), "b", m) == {"a": [1,], "b": [0,]} and H.modifyDef([0,], (_coconut_complex_partial(_coconut.operator.add, {1: [2,]}, 2, ())), "a", m) == {  #85 (line in Coconut source)
        "a": [1, 2]}  #86 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_other_maps)  #77 (line in Coconut source)


def test_memo() -> None:  #90 (line in Coconut source)
    calls: list[object] = []  #91 (line in Coconut source)

    def slow(x: int) -> int:  #93 (line in Coconut source)
        calls.append(x)  # NOQA (counting calls)  #94 (line in Coconut source)
        return x * 2  #95 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(slow, None, lambda: {"int": lambda: int})  #93 (line in Coconut source)


    fast = memo(slow)  #97 (line in Coconut source)
    assert [fast(2), fast(2), fast(3)] == [4, 4, 6] and calls == [2, 3]  #98 (line in Coconut source)
    assert memo2(lambda x, y: x + y)(1, 2) == 3  #99 (line in Coconut source)

    @memoFix  #101 (line in Coconut source)
    def fib(self: _coconut.typing.Callable[[int], int], n: int) -> int:  #102 (line in Coconut source)
        return n if n < 2 else self(n - 1) + self(n - 2)  #102 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(fib, None, lambda: {"_coconut": lambda: _coconut, "int": lambda: int})  #101 (line in Coconut source)


    assert fib(90) == 2880067194370816120  #103 (line in Coconut source)

    def adder(x: int) -> _coconut.typing.Callable[[int], int]:  #105 (line in Coconut source)
        calls.append(x)  # NOQA (counting calls)  #106 (line in Coconut source)
        return lambda y: slow(x + y)  #107 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(adder, None, lambda: {"int": lambda: int, "_coconut": lambda: _coconut})  #105 (line in Coconut source)


    add = mup(memo, adder)  #109 (line in Coconut source)
    assert [add(1)(10), add(1)(10), add(1)(20)] == [22, 22, 42] and calls[2:] == [  #110 (line in Coconut source)
        1, 11, 21]  #111 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_memo)  #90 (line in Coconut source)
