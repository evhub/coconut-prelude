#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x86b85119

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../prelude-source/tests/test_api_gaps.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Tests for functions that fill gaps in the base and containers APIs."""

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



import pytest  #3 (line in Coconut source)

from prelude import IO  #5 (line in Coconut source)
from prelude import Just  #5 (line in Coconut source)
from prelude import nothing  #5 (line in Coconut source)
from prelude import Left  #5 (line in Coconut source)
from prelude import Right  #5 (line in Coconut source)
from prelude import fmap  #5 (line in Coconut source)
from prelude import mapM  #5 (line in Coconut source)
from prelude import mappend  #5 (line in Coconut source)
from prelude import mconcat  #5 (line in Coconut source)
from prelude import mempty  #5 (line in Coconut source)
from prelude import minimum  #5 (line in Coconut source)
from prelude import maximum  #5 (line in Coconut source)
from prelude import traverse  #5 (line in Coconut source)
from prelude import unIO  #5 (line in Coconut source)
from prelude.base.types import Maybe  #21 (line in Coconut source)
from prelude.base.types import NonTermination  #21 (line in Coconut source)
from prelude.Control.Applicative import some  #22 (line in Coconut source)
from prelude.Control.Applicative import many  #22 (line in Coconut source)
from prelude.Text.ParserCombinators.ReadP import readP_to_S  #23 (line in Coconut source)
from prelude.Text.ParserCombinators.ReadP import char  #23 (line in Coconut source)
import prelude.Data.List.NonEmpty as NE  #24 (line in Coconut source)
from prelude.Data.List.NonEmpty import NonEmpty  #25 (line in Coconut source)
import prelude.Data.Map as M  #26 (line in Coconut source)
import prelude.Data.IntMap as IM  #27 (line in Coconut source)
import prelude.Data.Set as S  #28 (line in Coconut source)
import prelude.Data.Sequence as Seq  #29 (line in Coconut source)
from prelude.Data.Semigroup import Arg  #30 (line in Coconut source)
from prelude.Data.Semigroup import Min  #30 (line in Coconut source)
from prelude.Data.Semigroup import Max  #30 (line in Coconut source)
from prelude.Data.Semigroup import WrapMonoid  #30 (line in Coconut source)
from prelude.Data.Semigroup import unwrapMonoid  #30 (line in Coconut source)
from prelude.Data.Semigroup import cycle1  #30 (line in Coconut source)
from prelude.Data.Semigroup import stimesMonoid  #30 (line in Coconut source)
from prelude.Data.Semigroup import stimesIdempotent  #30 (line in Coconut source)
from prelude.Data.Monoid import Sum  #40 (line in Coconut source)
import prelude.Data.Bits as B  #41 (line in Coconut source)
from prelude.Data.Bits import _coconut_op_U2e_U5e_U2e  #42 (line in Coconut source)
from prelude.Data.Bits import _coconut_op_U2e_U3e_U3e_U2e  #42 (line in Coconut source)
from prelude.Data.Bits import _coconut_op_U2e_U3c_U3c_U2e  #42 (line in Coconut source)
from prelude.Data.Word import Word8  #43 (line in Coconut source)
from prelude.Data.Int import Int8  #44 (line in Coconut source)
from prelude.Control.Monad.State import StateT  #45 (line in Coconut source)
from prelude.Control.Monad.State import runStateT  #45 (line in Coconut source)
from prelude.Control.Monad.State import evalStateT  #45 (line in Coconut source)
from prelude.Control.Monad.State import execStateT  #45 (line in Coconut source)
from prelude.Control.Monad.Reader import ReaderT  #46 (line in Coconut source)
from prelude.Control.Monad.Reader import runReaderT  #46 (line in Coconut source)
from prelude.Control.Monad.Writer import WriterT  #47 (line in Coconut source)
from prelude.Control.Monad.Writer import runWriterT  #47 (line in Coconut source)
from prelude.Control.Monad.Writer import runWriter  #47 (line in Coconut source)
from prelude.Control.Monad.Writer import mapWriter  #47 (line in Coconut source)
from prelude.Control.Monad.Writer import tell  #47 (line in Coconut source)


def test_some_and_many() -> None:  #50 (line in Coconut source)
    assert some(nothing) == nothing  #51 (line in Coconut source)
    assert many(nothing) == Just([])  #52 (line in Coconut source)
    assert some([]) == []  #53 (line in Coconut source)
    assert many([]) == [[],]  #54 (line in Coconut source)
    with pytest.raises(NonTermination):  #55 (line in Coconut source)
        some(Just(1))  #56 (line in Coconut source)
    with pytest.raises(NonTermination):  #57 (line in Coconut source)
        many([1,])  #58 (line in Coconut source)
    assert readP_to_S(many(char("a")), "aab")[-1] == (["a", "a"], "b")  #59 (line in Coconut source)
    assert readP_to_S(some(char("a")), "b") == []  #60 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_some_and_many)  #50 (line in Coconut source)


def test_nonempty_additions() -> None:  #63 (line in Coconut source)
    ne = NE.fromList([3, 1, 2])  #64 (line in Coconut source)
    assert NE.singleton(1) == NonEmpty(1, [])  #65 (line in Coconut source)
    assert NE.at(ne, 2) == 2  #66 (line in Coconut source)
    assert (NE.toList)(NE.append(ne, NE.singleton(4))) == [3, 1, 2, 4]  #67 (line in Coconut source)
    assert (NE.toList)(NE.appendList(ne, [5,])) == [3, 1, 2, 5]  #68 (line in Coconut source)
    assert (NE.toList)(NE.prependList([0,], ne)) == [0, 3, 1, 2]  #69 (line in Coconut source)
    assert (NE.toList)(NE.unfoldr(lambda n: (n, Just(n - 1) if n > 1 else nothing), 3)) == [  #70 (line in Coconut source)
        3, 2, 1]  #71 (line in Coconut source)
    assert (NE.toList)(NE.intersperse(0, ne)) == [3, 0, 1, 0, 2]  #73 (line in Coconut source)
    assert (NE.toList)(NE.scanl((_coconut.operator.add), 0, [1, 2, 3])) == [0, 1, 3, 6]  #74 (line in Coconut source)
    assert (NE.toList)(NE.scanr((_coconut.operator.add), 0, [1, 2, 3])) == [6, 5, 3, 0]  #75 (line in Coconut source)
    assert (NE.toList)(NE.scanl1((_coconut.operator.add), ne)) == [3, 4, 6]  #76 (line in Coconut source)
    assert (NE.toList)(NE.scanr1((_coconut.operator.add), ne)) == [6, 3, 2]  #77 (line in Coconut source)
    assert (NE.toList)(NE.inits([1, 2])) == [[], [1,], [1, 2]]  #78 (line in Coconut source)
    assert (NE.toList)(NE.tails([1, 2])) == [[1, 2], [2,], []]  #79 (line in Coconut source)
    assert (NE.toList)((NE.map)(NE.toList, NE.inits1(NE.fromList([1, 2])))) == [[1,]  #80 (line in Coconut source)
        , [1, 2]]  #81 (line in Coconut source)
    assert (NE.toList)((NE.map)(NE.toList, NE.tails1(NE.fromList([1, 2])))) == [  #83 (line in Coconut source)
        [1, 2], [2,]]  #84 (line in Coconut source)
    assert (NE.toList)(NE.insert(2, [1, 3])) == [1, 2, 3]  #86 (line in Coconut source)
    assert NE.take(2, ne) == [3, 1]  #87 (line in Coconut source)
    assert NE.drop(2, ne) == [2,]  #88 (line in Coconut source)
    assert NE.splitAt(1, ne) == ([3,], [1, 2])  #89 (line in Coconut source)
    assert NE.takeWhile(lambda x: x > 2, ne) == [3,]  #90 (line in Coconut source)
    assert NE.dropWhile(lambda x: x > 2, ne) == [1, 2]  #91 (line in Coconut source)
    assert NE.span(lambda x: x > 2, ne) == ([3,], [1, 2])  #92 (line in Coconut source)
    assert NE.break_(lambda x: x < 2, ne) == ([3,], [1, 2])  #93 (line in Coconut source)
    assert NE.filter(lambda x: x != 1, ne) == [3, 2]  #94 (line in Coconut source)
    assert NE.partition(lambda x: x > 1, ne) == ([3, 2], [1,])  #95 (line in Coconut source)
    assert NE.isPrefixOf([3, 1], ne)  #96 (line in Coconut source)
    assert not NE.isPrefixOf([1,], ne)  #97 (line in Coconut source)
    assert (NE.toList)(NE.nub(NE.fromList([1, 2, 1]))) == [1, 2]  #98 (line in Coconut source)
    assert (NE.toList)(NE.sortOn(lambda x: -x, ne)) == [3, 2, 1]  #99 (line in Coconut source)
    groups = (  #100 (line in Coconut source)
        (NE.toList)(  #103 (line in Coconut source)
        (NE.map)(NE.toList,  #102 (line in Coconut source)
        NE.group1(NE.fromList("aab")))))  #101 (line in Coconut source)
    assert groups == [["a", "a"], ["b",]]  #105 (line in Coconut source)
    assert (NE.toList)((NE.map)(NE.toList, NE.groupAllWith1(lambda x: x % 2, ne))) == [[2,]  #106 (line in Coconut source)
        , [3, 1]]  #107 (line in Coconut source)
    assert (len)((NE.toList)(NE.permutations([1, 2]))) == 2  #109 (line in Coconut source)
    assert ((  #110 (line in Coconut source)
            NE.toList)(  #112 (line in Coconut source)
        (NE.map)(  #111 (line in Coconut source)
        NE.toList,  #113 (line in Coconut source)
        NE.transpose(NE.fromList([NE.fromList([1, 2]), NE.fromList([3, 4])]))))  #111 (line in Coconut source)
        == [[1, 3], [2, 4]])  #114 (line in Coconut source)
    assert NE.xor(NE.fromList([True, True, True]))  #116 (line in Coconut source)
    assert not NE.xor(NE.fromList([True, False, True]))  #117 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_nonempty_additions)  #63 (line in Coconut source)


def test_map_additions() -> None:  #120 (line in Coconut source)
    m = M.fromList([(1, "a"), (2, "b"), (3, "c")])  #121 (line in Coconut source)
    assert M.updateWithKey(lambda k, v: Just(v * k), 2, m)[2] == "bb"  #122 (line in Coconut source)
    assert 2 not in M.updateWithKey(lambda k, v: nothing, 2, m)  #123 (line in Coconut source)
    assert M.intersectionWithKey(lambda k, a, b: (k, a, b), m, {2: "x"}) == {  #124 (line in Coconut source)
        2: (2, "b", "x")}  #125 (line in Coconut source)
    assert M.mapAccumRWithKey(lambda acc, k, v: (acc + v, k), "", m) == (  #127 (line in Coconut source)
        "cba", {1: 1, 2: 2, 3: 3})  #128 (line in Coconut source)
    assert M.isSubmapOfBy(lambda a, b: a.upper() == b, {1: "a"}, {1: "A", 2: "B"})  #130 (line in Coconut source)
    assert M.isProperSubmapOf({1: "a"}, m)  #131 (line in Coconut source)
    assert not M.isProperSubmapOf(m, m)  #132 (line in Coconut source)
    assert M.spanAntitone(lambda k: k < 2, m) == ({1: "a"}, {2: "b", 3: "c"})  #133 (line in Coconut source)
    assert M.takeWhileAntitone(lambda k: k < 3, m) == {1: "a", 2: "b"}  #134 (line in Coconut source)
    assert M.dropWhileAntitone(lambda k: k < 3, m) == {3: "c"}  #135 (line in Coconut source)
    assert M.updateAt(lambda k, v: nothing, 0, m) == {2: "b", 3: "c"}  #136 (line in Coconut source)
    assert M.deleteAt(2, m) == {1: "a", 2: "b"}  #137 (line in Coconut source)
    assert M.deleteFindMin(m) == ((1, "a"), {2: "b", 3: "c"})  #138 (line in Coconut source)
    assert M.deleteFindMax(m) == ((3, "c"), {1: "a", 2: "b"})  #139 (line in Coconut source)
    assert M.updateMin(lambda v: Just(v + "!"), m)[1] == "a!"  #140 (line in Coconut source)
    assert M.updateMax(lambda v: nothing, m) == {1: "a", 2: "b"}  #141 (line in Coconut source)
    assert M.argSet(m) == frozenset({Arg(1, "a"), Arg(2, "b"), Arg(3, "c")})  #142 (line in Coconut source)
    assert (reduce)(lambda a, b: {**a, **b}, (list)((map)(dict, M.splitRoot(m)))) == m  #143 (line in Coconut source)
    assert IM.deleteFindMin is M.deleteFindMin, TYPE_CHECKING or _coconut_assert_msg('IM.deleteFindMin is M.deleteFindMin', 'IM.deleteFindMin', IM.deleteFindMin, 'M.deleteFindMin', M.deleteFindMin)  #144 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_map_additions)  #120 (line in Coconut source)


def test_set_additions() -> None:  #147 (line in Coconut source)
    s = frozenset({1, 2, 3, 4})  #148 (line in Coconut source)
    assert S.disjointUnion({1}, {"a"}) == frozenset({Left(1), Right("a")})  #149 (line in Coconut source)
    assert S.spanAntitone(lambda x: x < 3, s) == (frozenset({1, 2}), frozenset({3, 4}))  #150 (line in Coconut source)
    assert S.take(1, s) == frozenset({1})  #151 (line in Coconut source)
    assert S.drop(3, s) == frozenset({4})  #152 (line in Coconut source)
    assert S.splitAt(2, s) == (frozenset({1, 2}), frozenset({3, 4}))  #153 (line in Coconut source)
    assert S.deleteAt(0, s) == frozenset({2, 3, 4})  #154 (line in Coconut source)
    assert S.deleteFindMin(s) == (1, frozenset({2, 3, 4}))  #155 (line in Coconut source)
    assert S.deleteFindMax(s) == (4, frozenset({1, 2, 3}))  #156 (line in Coconut source)
    assert S.alterF(lambda b: Just(not b), 2, s) == Just(frozenset({1, 3, 4}))  #157 (line in Coconut source)
    assert S.mapMonotonic(lambda x: x * 2, s) == frozenset({2, 4, 6, 8})  #158 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_set_additions)  #147 (line in Coconut source)


def test_sequence_additions() -> None:  #161 (line in Coconut source)
    s = Seq.fromList([1, 2, 3, 1])  #162 (line in Coconut source)
    assert Seq.cycleTaking(5, Seq.fromList([1, 2])) == Seq.fromList([1, 2, 1, 2, 1])  #163 (line in Coconut source)
    assert Seq.unfoldl(lambda n: Just((n - 1, n)) if n > 0 else nothing, 3) == Seq.fromList(  #164 (line in Coconut source)
        [1, 2, 3])  #165 (line in Coconut source)
    assert Seq.scanl1((_coconut.operator.add), s) == Seq.fromList([1, 3, 6, 7])  #167 (line in Coconut source)
    assert Seq.scanr((_coconut.operator.add), 0, Seq.fromList([1, 2])) == Seq.fromList([3, 2, 0])  #168 (line in Coconut source)
    assert Seq.spanr(lambda x: x < 3, s) == (Seq.fromList([1,]), Seq.fromList([1, 2, 3]))  #169 (line in Coconut source)
    assert Seq.findIndicesL(lambda x: x == 1, s) == [0, 3]  #170 (line in Coconut source)
    assert Seq.findIndicesR(lambda x: x == 1, s) == [3, 0]  #171 (line in Coconut source)
    assert Seq.findIndexR(lambda x: x == 1, s) == Just(3)  #172 (line in Coconut source)
    assert Seq.elemIndexR(5, s) == nothing  #173 (line in Coconut source)
    assert Seq.foldMapWithIndex(lambda i, x: [i * x,], s) == [0, 2, 6, 3]  #174 (line in Coconut source)
    assert Seq.zipWith3(lambda a, b, c: a + b + c, s, s, s) == Seq.fromList([3, 6, 9, 3])  #175 (line in Coconut source)
    assert Seq.unzipWith(lambda x: (x, -x), Seq.fromList([1, 2])) == (  #176 (line in Coconut source)
        Seq.fromList([1, 2]), Seq.fromList([-1, -2]))  #177 (line in Coconut source)
    assert Seq.replicateA(2, Just(1)) == Just(Seq.fromList([1, 1]))  #179 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_sequence_additions)  #161 (line in Coconut source)


def test_semigroup_additions() -> None:  #182 (line in Coconut source)
    args = [Arg(3, "c"), Arg(1, "a"), Arg(2, "b")]  #183 (line in Coconut source)
    assert minimum(args).value == "a"  #184 (line in Coconut source)
    assert maximum(args).value == "c"  #185 (line in Coconut source)
    assert mappend(Min(Arg(2, "x")), Min(Arg(1, "y"))).getMin.value == "y"  #186 (line in Coconut source)
    assert Arg(1, "a") == Arg(1, "z")  #187 (line in Coconut source)
    assert ((fmap)(((lambda _coconut_obj: _coconut_obj.upper()) if TYPE_CHECKING else _coconut.operator.methodcaller("upper")), Arg(1, "a"))).value == "A"  #188 (line in Coconut source)
    assert (unwrapMonoid)(mconcat([WrapMonoid([1,]), WrapMonoid([2,])])) == [1, 2]  #189 (line in Coconut source)
    assert (list)(_coconut_iter_getitem(cycle1([1, 2]), _coconut.slice(None, 5))) == [1, 2, 1, 2, 1]  #190 (line in Coconut source)
    with pytest.raises(NonTermination):  #191 (line in Coconut source)
        cycle1(Sum(1))  #192 (line in Coconut source)
    assert stimesMonoid(0, [1,]) == []  #193 (line in Coconut source)
    assert stimesMonoid(2, [1,]) == [1, 1]  #194 (line in Coconut source)
    assert stimesIdempotent(3, Max(2)) == Max(2)  #195 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_semigroup_additions)  #182 (line in Coconut source)


def test_bits_additions() -> None:  #198 (line in Coconut source)
    assert (_coconut_op_U2e_U5e_U2e)(5, 3) == 6  #199 (line in Coconut source)
    assert (_coconut_op_U2e_U3c_U3c_U2e)(1, 4) == 16  #200 (line in Coconut source)
    assert (_coconut_op_U2e_U3e_U3e_U2e)(16, 2) == 4  #201 (line in Coconut source)
    assert B.oneBits() == -1  #202 (line in Coconut source)
    assert B.oneBits(Word8(0)) == 255  #203 (line in Coconut source)
    assert B.bitSizeMaybe(5) == nothing  #204 (line in Coconut source)
    assert B.bitSizeMaybe(Word8(5)) == Just(8)  #205 (line in Coconut source)
    assert not B.isSigned(Word8(1))  #206 (line in Coconut source)
    assert B.isSigned(Int8(1))  #207 (line in Coconut source)
    assert B.toIntegralSized(Word8, 300) == nothing  #208 (line in Coconut source)
    assert B.toIntegralSized(Word8, 200) == Just(Word8(200))  #209 (line in Coconut source)
    assert mconcat([B.And(0b110), B.And(0b011)]).getAnd == 0b010  #210 (line in Coconut source)
    assert mconcat([B.Ior(0b100), B.Ior(0b001)]).getIor == 0b101  #211 (line in Coconut source)
    assert mconcat([B.Xor(0b110), B.Xor(0b011)]).getXor == 0b101  #212 (line in Coconut source)
    assert mappend(B.Iff(0b110), B.Iff(0b110)).getIff == -1  #213 (line in Coconut source)
    assert B.And.__mempty__().getAnd == -1  #214 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_bits_additions)  #198 (line in Coconut source)


def test_mtl_reexports() -> None:  #217 (line in Coconut source)
    from prelude import return_  #218 (line in Coconut source)
    assert StateT is not None and ReaderT is not None and WriterT is not None  #219 (line in Coconut source)
    if TYPE_CHECKING:  #220 (line in Coconut source)
        _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([((a, w + ["!",])) for [a, w] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #220 (line in Coconut source)
    else:  #220 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #220 (line in Coconut source)
        def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #220 (line in Coconut source)
            if TYPE_CHECKING:  #220 (line in Coconut source)
                _coconut_match_set_name_a = _coconut_sentinel  #220 (line in Coconut source)
                _coconut_match_set_name_w = _coconut_sentinel  #220 (line in Coconut source)
                a = _coconut_sentinel  #220 (line in Coconut source)
                w = _coconut_sentinel  #220 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #220 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #220 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #220 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((a, w))', _coconut_match_args, _coconut_match_kwargs)  #220 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_match_args[0]  #220 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_0) == 2)):  #220 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((a, w))', _coconut_match_args, _coconut_match_kwargs)  #220 (line in Coconut source)
            _coconut_match_set_name_a = _coconut_match_temp_0[0]  #220 (line in Coconut source)
            _coconut_match_set_name_w = _coconut_match_temp_0[1]  #220 (line in Coconut source)
            if _coconut_match_kwargs:  #220 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((a, w))', _coconut_match_args, _coconut_match_kwargs)  #220 (line in Coconut source)
            a = _coconut_match_set_name_a  #220 (line in Coconut source)
            w = _coconut_match_set_name_w  #220 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #220 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((a, w))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #220 (line in Coconut source)
            return (a, w + ["!",])  #220 (line in Coconut source)

    assert runWriter(mapWriter((((lambda _coconut_lambda_arg_0: ([((a, w + ["!",])) for [a, w] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0)), tell(["a",]))) == (  #220 (line in Coconut source)
        (), ["a", "!"])  #221 (line in Coconut source)
    assert callable(runStateT) and callable(evalStateT) and callable(execStateT)  #223 (line in Coconut source)
    assert callable(runReaderT) and callable(runWriterT)  #224 (line in Coconut source)
    assert return_ is not None and mempty is not None  #225 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_mtl_reexports)  #217 (line in Coconut source)


def test_tree_additions() -> None:  #228 (line in Coconut source)
    from prelude.Data.Tree import Node  #229 (line in Coconut source)
    from prelude.Data.Tree import leaves  #229 (line in Coconut source)
    from prelude.Data.Tree import edges  #229 (line in Coconut source)
    from prelude.Data.Tree import pathsToRoot  #229 (line in Coconut source)
    from prelude.Data.Tree import pathsFromRoot  #229 (line in Coconut source)
    t = Node(1, [Node(2, [Node(4),]), Node(3)])  #230 (line in Coconut source)
    assert leaves(t) == [4, 3]  #231 (line in Coconut source)
    assert edges(t) == [(1, 2), (1, 3), (2, 4)]  #232 (line in Coconut source)
    assert (NE.toList)(pathsToRoot(t).subForest[0].subForest[0].rootLabel) == [4, 2, 1]  #233 (line in Coconut source)
    assert (NE.toList)(pathsFromRoot(t).subForest[0].subForest[0].rootLabel) == [1, 2, 4]  #234 (line in Coconut source)
    assert pathsFromRoot(t).rootLabel == NE.singleton(1)  #235 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_tree_additions)  #228 (line in Coconut source)


def test_read_long_lists() -> None:  #238 (line in Coconut source)
    from prelude import read  #239 (line in Coconut source)
    from prelude import show  #239 (line in Coconut source)
    # reading a list used to recurse once per element
    assert read(show(list(range(20000))))[-1] == 19999  #241 (line in Coconut source)
    pairs = [(i, str(i)) for i in range(3000)]  #242 (line in Coconut source)
    assert read(show(pairs)) == pairs  #243 (line in Coconut source)
    assert read("[[1, 2], [], [3]]") == [[1, 2], [], [3,]]  #244 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_read_long_lists)  #238 (line in Coconut source)


def test_char_case_and_echo() -> None:  #247 (line in Coconut source)
    import io  #248 (line in Coconut source)
    from prelude.Data.Char import isLowerCase  #249 (line in Coconut source)
    from prelude.Data.Char import isUpperCase  #249 (line in Coconut source)
    from prelude.System.IO import hGetEcho  #250 (line in Coconut source)
    from prelude.System.IO import hSetEcho  #250 (line in Coconut source)
    assert (  #251 (line in Coconut source)
        isLowerCase("a")  #252 (line in Coconut source)
        and not isLowerCase("A")  #253 (line in Coconut source)
        and isUpperCase("\u01c5")  #254 (line in Coconut source)
        and not isUpperCase("1"))  #255 (line in Coconut source)
    # a handle that isn't a terminal always "echoes", and setting echo does nothing
    handle = io.StringIO()  #258 (line in Coconut source)
    assert unIO(hSetEcho(handle, False)) == () and unIO(hGetEcho(handle)) is True  #259 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_char_case_and_echo)  #247 (line in Coconut source)


def test_map_merge() -> None:  #262 (line in Coconut source)
    from prelude.Data.Map.Merge.Strict import merge  #263 (line in Coconut source)
    from prelude.Data.Map.Merge.Strict import mergeA  #263 (line in Coconut source)
    from prelude.Data.Map.Merge.Strict import preserveMissing  #263 (line in Coconut source)
    from prelude.Data.Map.Merge.Strict import dropMissing  #263 (line in Coconut source)
    from prelude.Data.Map.Merge.Strict import mapMissing  #263 (line in Coconut source)
    from prelude.Data.Map.Merge.Strict import filterMissing  #263 (line in Coconut source)
    from prelude.Data.Map.Merge.Strict import traverseMissing  #263 (line in Coconut source)
    from prelude.Data.Map.Merge.Strict import zipWithMatched  #263 (line in Coconut source)
    from prelude.Data.Map.Merge.Strict import zipWithMaybeMatched  #263 (line in Coconut source)
    from prelude.Data.Map.Merge.Strict import zipWithAMatched  #263 (line in Coconut source)
    from prelude.Data.Map.Merge.Strict import runWhenMatched  #263 (line in Coconut source)
    from prelude.Data.IntMap.Merge.Lazy import mapMaybeMissing  #276 (line in Coconut source)
    m1 = M.fromList([(1, "a"), (2, "b"), (3, "c")])  #277 (line in Coconut source)
    m2 = M.fromList([(2, "B"), (3, "C"), (4, "D")])  #278 (line in Coconut source)
    assert merge(preserveMissing, dropMissing, zipWithMatched(lambda k, x, y: x + y), m1, m2) == {  #279 (line in Coconut source)
        1: "a", 2: "bB", 3: "cC"}  #280 (line in Coconut source)
    assert merge(  #282 (line in Coconut source)
        mapMissing(lambda k, x: x * k),  #283 (line in Coconut source)
        filterMissing(lambda k, x: k > 3),  #284 (line in Coconut source)
        zipWithMaybeMatched(lambda k, x, y: Just(y) if k == 2 else nothing),  #285 (line in Coconut source)
        m1,  #286 (line in Coconut source)
        m2  #287 (line in Coconut source)
        ) == {1: "a", 2: "B", 4: "D"}  #288 (line in Coconut source)
    assert merge(mapMaybeMissing(lambda k, x: nothing), preserveMissing, zipWithMatched(lambda k, x, y: x), m1, m2) == {  #289 (line in Coconut source)
        2: "b", 3: "c", 4: "D"}  #290 (line in Coconut source)
    check = zipWithAMatched(lambda k, x, y: Left(k) if k >= 2 else Right(y))  #292 (line in Coconut source)
    assert (  #293 (line in Coconut source)
        mergeA(traverseMissing(lambda k, x: Right(x)), dropMissing, check, m1, m2)  #294 (line in Coconut source)
        == Left(2))  #295 (line in Coconut source)
    ok = zipWithAMatched(lambda k, x, y: Right(y))  #297 (line in Coconut source)
    assert mergeA(traverseMissing(lambda k, x: Right(x)), dropMissing, ok, m1, m2) == Right(  #298 (line in Coconut source)
        {1: "a", 2: "B", 3: "C"})  #299 (line in Coconut source)
    assert runWhenMatched(ok, 1, "x", "y") == Right(Just("y"))  #301 (line in Coconut source)
    with pytest.raises(TypeError):  #302 (line in Coconut source)
        merge(traverseMissing(lambda k, x: Right(x)), dropMissing, ok, m1, m2)  #303 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_map_merge)  #262 (line in Coconut source)


def test_dict_views_are_lists() -> None:  #306 (line in Coconut source)
    ages = {"ada": 36, "alan": 41}  #307 (line in Coconut source)
    assert fmap((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())), ages.values()) == [37, 42]  #308 (line in Coconut source)
    assert unIO(mapM(lambda n: IO(lambda: n + 1), ages.values())) == [37, 42]  #309 (line in Coconut source)
    assert traverse(lambda name: Just(len(name)), ages.keys()) == Just([3, 4])  #310 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_dict_views_are_lists)  #306 (line in Coconut source)


def test_covariance() -> None:  #313 (line in Coconut source)
    # (pyright checks these: a Maybe or a Tree of a subtype is one of the type)
    xs: Maybe[bool] = Just(True)  #315 (line in Coconut source)
    ys: Maybe[int] = xs  #316 (line in Coconut source)
    assert ys == Just(1)  #317 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_covariance)  #313 (line in Coconut source)
