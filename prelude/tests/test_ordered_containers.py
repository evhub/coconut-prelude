#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x2f7e191d

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../prelude-source/tests/test_ordered_containers.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Tests for Data.Map.Ordered, Data.Set.Ordered, Data.SortedList, Text.EditDistance, and Data.BloomFilter."""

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




import itertools  #4 (line in Coconut source)
import struct  #5 (line in Coconut source)
if TYPE_CHECKING:  #6 (line in Coconut source)
    import typing as T  #6 (line in Coconut source)
else:  #6 (line in Coconut source)
    try:  #6 (line in Coconut source)
        T = _coconut.typing  #6 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #6 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #6 (line in Coconut source)


import prelude.Data.BloomFilter as Bloom  #9 (line in Coconut source)
import prelude.Data.BloomFilter.Mutable as MBloom  #10 (line in Coconut source)
import prelude.Data.Map.Ordered as OMap  #11 (line in Coconut source)
import prelude.Data.Set.Ordered as OSet  #12 (line in Coconut source)
import prelude.Data.SortedList as SL  #13 (line in Coconut source)
from prelude import do  #14 (line in Coconut source)
from prelude import pure  #14 (line in Coconut source)
from prelude import fmap  #14 (line in Coconut source)
from prelude import Just  #14 (line in Coconut source)
from prelude import Left  #14 (line in Coconut source)
from prelude import mempty  #14 (line in Coconut source)
from prelude import nothing  #14 (line in Coconut source)
from prelude import Right  #14 (line in Coconut source)
from prelude import show  #14 (line in Coconut source)
from prelude import toList  #14 (line in Coconut source)
from prelude import traverse  #14 (line in Coconut source)
from prelude import unIO  #14 (line in Coconut source)
from prelude import _coconut_op_U3c_U3e  #14 (line in Coconut source)
from prelude.Control.Monad.ST import runST  #29 (line in Coconut source)
from prelude.Data.BloomFilter.Easy import easyList  #30 (line in Coconut source)
from prelude.Data.BloomFilter.Easy import safeSuggestSizing  #30 (line in Coconut source)
from prelude.Data.BloomFilter.Easy import suggestSizing  #30 (line in Coconut source)
from prelude.Data.BloomFilter.Hash import cheapHashes  #31 (line in Coconut source)
from prelude.Data.BloomFilter.Hash import hash32  #31 (line in Coconut source)
from prelude.Data.BloomFilter.Hash import hash64  #31 (line in Coconut source)
from prelude.Data.BloomFilter.Hash import hashes  #31 (line in Coconut source)
from prelude.Data.BloomFilter.Hash import hashSalt32  #31 (line in Coconut source)
from prelude.Data.BloomFilter.Hash import hashSalt64  #31 (line in Coconut source)
from prelude.Data.Map.Ordered import BiasL  #39 (line in Coconut source)
from prelude.Data.Map.Ordered import BiasR  #39 (line in Coconut source)
from prelude.Data.Map.Ordered import _coconut_op_U21  #39 (line in Coconut source)
from prelude.Data.Map.Ordered import _coconut_op_U21_U3f  #39 (line in Coconut source)
from prelude.Data.Map.Ordered import _coconut_op_U3c_U3e_U7c  #39 (line in Coconut source)
from prelude.Data.Map.Ordered import _coconut_op_U3e_U7c  #39 (line in Coconut source)
from prelude.Data.Map.Ordered import _coconut_op_U7c_U3c  #39 (line in Coconut source)
from prelude.Data.Map.Ordered import _coconut_op_U7c_U3c_U3e  #39 (line in Coconut source)
from prelude.Data.Ord import Down  #49 (line in Coconut source)
from prelude.Data.Text.Metrics import damerauLevenshtein  #50 (line in Coconut source)
from prelude.Data.Text.Metrics import levenshtein  #50 (line in Coconut source)
from prelude.Test.QuickCheck import isSuccess  #51 (line in Coconut source)
from prelude.Test.QuickCheck import quickCheckResult  #51 (line in Coconut source)
from prelude.Text.EditDistance import defaultEditCosts  #52 (line in Coconut source)
from prelude.Text.EditDistance import EditCosts  #52 (line in Coconut source)
from prelude.Text.EditDistance import levenshteinDistance  #52 (line in Coconut source)
from prelude.Text.EditDistance import restrictedDamerauLevenshteinDistance  #52 (line in Coconut source)
from prelude.Text.EditDistance import VariableCost  #52 (line in Coconut source)
from prelude.Text.Read import read  #59 (line in Coconut source)


# Data.Map.Ordered:


menu = OMap.fromList([("soup", 4), ("bread", 2)])  #65 (line in Coconut source)
other = OMap.fromList([("tea", 1), ("soup", 9)])  #66 (line in Coconut source)


def test_ordered_map_inserting():  #69 (line in Coconut source)
    assert show((_coconut_op_U3e_U7c)(menu, ("tea", 1))) == 'fromList [("soup",4),("bread",2),("tea",1)]'  #70 (line in Coconut source)
    assert OMap.assocs((_coconut_op_U3e_U7c)(menu, ("soup", 5))) == [("bread", 2), ("soup", 5)]  #71 (line in Coconut source)
    assert OMap.assocs((_coconut_op_U7c_U3c)(("bread", 0), menu)) == [("bread", 0), ("soup", 4)]  #72 (line in Coconut source)
    assert OMap.assocs(OMap.snoc(menu, ("soup", 5))) == [("soup", 5), ("bread", 2)]  #73 (line in Coconut source)
    assert OMap.assocs(OMap.snoc(menu, ("tea", 5)))[-1] == ("tea", 5)  #74 (line in Coconut source)
    assert OMap.assocs(OMap.cons(("bread", 3), menu)) == [("soup", 4), ("bread", 3)]  #75 (line in Coconut source)
    assert OMap.assocs(OMap.cons(("tea", 5), menu))[0] == ("tea", 5)  #76 (line in Coconut source)
    assert OMap.fromList([(1, "a"), (2, "b"), (1, "c")]) == OMap.fromList(  #77 (line in Coconut source)
        [(1, "c"), (2, "b")])  #78 (line in Coconut source)



def test_ordered_map_combining():  #82 (line in Coconut source)
    # (the pipe is on the side of the order that wins, and the first one's values win)
    assert OMap.assocs((_coconut_op_U7c_U3c_U3e)(menu, other)) == [("soup", 4), ("bread", 2), ("tea", 1)]  #84 (line in Coconut source)
    assert OMap.assocs((_coconut_op_U3c_U3e_U7c)(menu, other)) == [("bread", 2), ("tea", 1), ("soup", 4)]  #85 (line in Coconut source)
    assert (_coconut_op_U21)(OMap.unionWithR(lambda k, a, b: a * 10 + b, menu, other), "soup") == 49  #86 (line in Coconut source)
    assert OMap.assocs(OMap.unionWithL(lambda k, a, b: a * 10 + b, menu, other))[0] == (  #87 (line in Coconut source)
        "soup", 49)  #88 (line in Coconut source)
    assert OMap.assocs(OMap.difference(menu, other)) == [("bread", 2),]  #90 (line in Coconut source)
    both = OMap.fromList([("tea", 0), ("bread", 0), ("soup", 0)])  #91 (line in Coconut source)
    assert OMap.intersectionL(menu, both) == menu  #92 (line in Coconut source)
    assert OMap.assocs(OMap.intersectionR(menu, both)) == [("bread", 2), ("soup", 4)]  #93 (line in Coconut source)
    assert OMap.assocs(OMap.intersectionWith(lambda k, a, b: (k, a, b), menu, other)) == [  #94 (line in Coconut source)
        ("soup", ("soup", 4, 9)),]  #95 (line in Coconut source)



def test_ordered_map_bias():  #99 (line in Coconut source)
    words = OMap.fromList([(1, "a"), (2, "b")])  #100 (line in Coconut source)
    more = OMap.fromList([(3, "c"), (1, "d")])  #101 (line in Coconut source)
    assert ((_coconut_op_U3c_U3e)(BiasL(words), BiasL(more))).unbiased == OMap.fromList(  #102 (line in Coconut source)
        [(1, "ad"), (2, "b"), (3, "c")])  #103 (line in Coconut source)
    assert ((_coconut_op_U3c_U3e)(BiasR(words), BiasR(more))).unbiased == OMap.fromList(  #105 (line in Coconut source)
        [(2, "b"), (3, "c"), (1, "ad")])  #106 (line in Coconut source)
    assert (_coconut_op_U3c_U3e)(BiasL(words), mempty) == BiasL(words) == (_coconut_op_U3c_U3e)(mempty, BiasL(words))  #108 (line in Coconut source)
    letters = (_coconut_op_U3c_U3e)(BiasR(OSet.fromList("ab")), BiasR(OSet.fromList("ca")))  #109 (line in Coconut source)
    assert toList(letters.unbiased) == ["b", "c", "a"]  #110 (line in Coconut source)



def test_ordered_map_looking():  #113 (line in Coconut source)
    assert (_coconut_op_U21)(menu, "bread") == 2  #114 (line in Coconut source)
    assert (_coconut_op_U21_U3f)(menu, "tea") == nothing  #115 (line in Coconut source)
    assert OMap.lookup("soup", menu) == Just(4)  #116 (line in Coconut source)
    assert "soup" in menu and OMap.notMember("tea", menu)  #117 (line in Coconut source)
    assert (OMap.findIndex("bread", menu), OMap.findIndex("tea", menu)) == (  #118 (line in Coconut source)
        Just(1), nothing)  #119 (line in Coconut source)
    assert (OMap.elemAt(menu, 1), OMap.elemAt(menu, 2)) == (Just(("bread", 2)), nothing)  #121 (line in Coconut source)
    assert OMap.toAscList(menu) == [("bread", 2), ("soup", 4)]  #122 (line in Coconut source)
    assert OMap.toMap(menu) == {"bread": 2, "soup": 4}  #123 (line in Coconut source)
    assert OMap.null(OMap.empty) and OMap.size(menu) == 2  #124 (line in Coconut source)



def test_ordered_map_changing():  #127 (line in Coconut source)
    assert (_coconut_op_U21)(OMap.alter(_coconut_partial(fmap, (_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ()))), "soup", menu), "soup") == 5  #128 (line in Coconut source)
    assert OMap.alter(const(nothing), "soup", menu) == OMap.singleton(("bread", 2))  #129 (line in Coconut source)
    assert OMap.alter(const(Just(1)), "tea", menu) == (_coconut_op_U3e_U7c)(menu, ("tea", 1))  #130 (line in Coconut source)
    assert OMap.delete("tea", menu) == menu  #131 (line in Coconut source)
    assert OMap.filter(lambda k, v: v > 2, menu) == OMap.singleton(("soup", 4))  #132 (line in Coconut source)



def test_ordered_map_instances():  #135 (line in Coconut source)
    assert menu != OMap.fromList([("bread", 2), ("soup", 4)])  #136 (line in Coconut source)
    assert OMap.toMap(menu) == OMap.toMap(OMap.fromList([("bread", 2), ("soup", 4)]))  #137 (line in Coconut source)
    assert toList(fmap((_coconut_complex_partial(_coconut.operator.mul, {1: 2}, 2, ())), menu)) == [8, 4]  #138 (line in Coconut source)
    assert traverse(lambda x: Just(x) if x > 3 else nothing, menu) == nothing  #139 (line in Coconut source)
    assert traverse(lambda x: Just(-x), menu) == Just(  #140 (line in Coconut source)
        OMap.fromList([("soup", -4), ("bread", -2)]))  #141 (line in Coconut source)
    assert read(show(menu), OMap.OMap[str, int]) == menu  #143 (line in Coconut source)
    assert OMap.fromList([(1, 2),]) < OMap.fromList([(1, 3),])  #144 (line in Coconut source)


# Data.Set.Ordered:



words = OSet.fromList("the cat and the dog".split())  #150 (line in Coconut source)


def test_ordered_set():  #153 (line in Coconut source)
    assert toList(words) == ["the", "cat", "and", "dog"]  #154 (line in Coconut source)
    assert toList((OSet.snoc)(words, "the")) == toList(words)  #155 (line in Coconut source)
    assert OSet.cons("dog", words) == words  #156 (line in Coconut source)
    assert OSet.elemAt(OSet.cons("a", words), 0) == Just("a")  #157 (line in Coconut source)
    assert OSet.toAscList(words) == ["and", "cat", "dog", "the"]  #158 (line in Coconut source)
    assert OSet.toSet(words) == {"the", "cat", "and", "dog"}  #159 (line in Coconut source)
    assert (OSet.findIndex("and", words), OSet.elemAt(words, 3)) == (  #160 (line in Coconut source)
        Just(2), Just("dog"))  #161 (line in Coconut source)
    assert show([words,]) == '[fromList ["the","cat","and","dog"]]'  #163 (line in Coconut source)
    assert read(show(words), OSet.OSet[str]) == words  #164 (line in Coconut source)
    assert "cat" in words and OSet.notMember("a", words)  #165 (line in Coconut source)



def test_ordered_set_operators():  #168 (line in Coconut source)
    # (the maps' operators, which are the sets' too)
    letters = OSet.fromList("abc")  #170 (line in Coconut source)
    assert toList((_coconut_op_U3e_U7c)(letters, "a")) == [*"bca",]  #171 (line in Coconut source)
    assert toList((_coconut_op_U7c_U3c)("c", letters)) == [*"cab",]  #172 (line in Coconut source)
    assert toList((_coconut_op_U7c_U3c_U3e)(letters, OSet.fromList("xb"))) == [*"abcx",]  #173 (line in Coconut source)
    assert toList((_coconut_op_U3c_U3e_U7c)(letters, OSet.fromList("xb"))) == [*"acxb",]  #174 (line in Coconut source)
    assert toList(OSet.intersectionL(letters, OSet.fromList("cxa"))) == [*"ac",]  #175 (line in Coconut source)
    assert toList(OSet.intersectionR(letters, OSet.fromList("cxa"))) == [*"ca",]  #176 (line in Coconut source)
    assert toList(OSet.difference(letters, OSet.fromList("b"))) == [*"ac",]  #177 (line in Coconut source)


# Data.SortedList:



ages = SL.toSortedList([31, 7, 52, 7])  #183 (line in Coconut source)
doubling = SL.iterate((_coconut_left_section(_coconut.operator.mul, 2)), 1)  #184 (line in Coconut source)


def test_sorted_list():  #187 (line in Coconut source)
    assert show(ages) == "[7,7,31,52]"  #188 (line in Coconut source)
    assert (_coconut_op_U3c_U3e)(SL.insert(40, ages), SL.toSortedList([1, 60])) == SL.toSortedList(  #189 (line in Coconut source)
        [1, 7, 7, 31, 40, 52, 60])  #190 (line in Coconut source)
    assert SL.uncons(ages) == Just((7, SL.toSortedList([7, 31, 52])))  #192 (line in Coconut source)
    assert SL.uncons(SL.toSortedList([])) == nothing  #193 (line in Coconut source)
    assert toList(SL.delete(7, ages)) == [7, 31, 52]  #194 (line in Coconut source)
    assert toList(SL.deleteAll(7, ages)) == [31, 52]  #195 (line in Coconut source)
    assert SL.delete(8, ages) == ages  #196 (line in Coconut source)
    assert toList(SL.nub(ages)) == [7, 31, 52]  #197 (line in Coconut source)
    assert [toList(f(31, ages)) for f in (SL.filterLT, SL.filterLE, SL.filterGE, SL.filterGT)] == [  #198 (line in Coconut source)
        [7, 7], [7, 7, 31], [31, 52], [52,]]  #199 (line in Coconut source)
    assert toList(SL.map((_coconut_minus), ages)) == [-52, -31, -7, -7]  #201 (line in Coconut source)
    assert SL.reverse(ages) == SL.toSortedList([Down(x) for x in ages])  #202 (line in Coconut source)
    assert SL.reverseDown(SL.reverse(ages)) == ages  #203 (line in Coconut source)
    assert SL.partition((_coconut_complex_partial(_coconut.operator.gt, {1: 10}, 2, ())), ages) == (SL.toSortedList([31, 52]), SL.replicate(2, 7))  #204 (line in Coconut source)
    assert toList(SL.findIndices((_coconut_complex_partial(_coconut.operator.gt, {1: 10}, 2, ())), ages)) == [2, 3]  #205 (line in Coconut source)
    assert toList(SL.intersect(ages, SL.toSortedList([7, 52, 1]))) == [7, 7, 52]  #206 (line in Coconut source)
    assert toList(SL.union(ages, SL.toSortedList([8, 8, 7]))) == [7, 7, 8, 31, 52]  #207 (line in Coconut source)
    assert toList(SL.liftA2((_coconut.operator.add), SL.toSortedList([1, 10]), SL.toSortedList([1, 5]))) == [  #208 (line in Coconut source)
        2, 6, 11, 15]  #209 (line in Coconut source)
    assert SL.traverse(lambda x: Just(-x), ages) == Just(SL.map((_coconut_minus), ages))  #211 (line in Coconut source)
    assert not SL.isSorted(SL.unsafeToSortedList([2, 1]))  #212 (line in Coconut source)



def test_sorted_lists_can_go_on_forever():  #215 (line in Coconut source)
    assert toList(SL.take(5, doubling)) == [1, 2, 4, 8, 16]  #216 (line in Coconut source)
    assert toList(SL.take(7, (_coconut_op_U3c_U3e)(doubling, SL.iterate((_coconut_left_section(_coconut.operator.mul, 3)), 1)))) == [1, 1, 2, 3, 4, 8, 9]  #217 (line in Coconut source)
    assert 64 in doubling and 65 not in doubling  #218 (line in Coconut source)
    assert toList(SL.takeWhile((_coconut_complex_partial(_coconut.operator.lt, {1: 20}, 2, ())), SL.insert(5, doubling))) == [1, 2, 4, 5, 8, 16]  #219 (line in Coconut source)
    assert toList(SL.take(3, SL.dropWhile((_coconut_complex_partial(_coconut.operator.lt, {1: 5}, 2, ())), doubling))) == [8, 16, 32]  #220 (line in Coconut source)
    assert toList(SL.filterLT(5, doubling)) == [1, 2, 4]  #221 (line in Coconut source)
    assert toList(SL.take(3, SL.repeat(1))) == [1, 1, 1]  #222 (line in Coconut source)
    # (unfoldr stops where the next one is less)
    assert [*SL.unfoldr(lambda x: Just((x % 5, x + 1)), 2),] == [2, 3, 4]  #224 (line in Coconut source)



def test_sorted_list_laws():  #227 (line in Coconut source)
    def sorts(xs: T.List[int], ys: T.List[int], x: int) -> bool:  #228 (line in Coconut source)
        _coconut_where_sorted_xs_0 = SL.toSortedList(xs)  #235 (line in Coconut source)

        return (  #229 (line in Coconut source)
            toList((_coconut_op_U3c_U3e)(_coconut_where_sorted_xs_0, SL.toSortedList(ys))) == sorted([*xs, *ys])  #230 (line in Coconut source)
            and toList(SL.insert(x, _coconut_where_sorted_xs_0)) == sorted([*xs, x])  #231 (line in Coconut source)
            and SL.delete(x, SL.insert(x, _coconut_where_sorted_xs_0)) ==  #232 (line in Coconut source)
            _coconut_where_sorted_xs_0 and SL.elemOrd(x, _coconut_where_sorted_xs_0) == (x in xs))  #233 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(sorts, None, lambda: {"T": lambda: T, "int": lambda: int, "bool": lambda: bool})  #228 (line in Coconut source)


    assert isSuccess(unIO(quickCheckResult(sorts)))  #237 (line in Coconut source)


# Text.EditDistance:


#: like the default, but not known to be, so that the other algorithm is used

all_ones = EditCosts(VariableCost(const(1)))  #244 (line in Coconut source)


def test_edit_distance():  #247 (line in Coconut source)
    assert levenshteinDistance(defaultEditCosts, "witch", "kitsch") == 2  #248 (line in Coconut source)
    assert levenshteinDistance(defaultEditCosts, "teh", "the") == 2  #249 (line in Coconut source)
    assert restrictedDamerauLevenshteinDistance(defaultEditCosts, "teh", "the") == 1  #250 (line in Coconut source)
    def _coconut_lambda_0(c: str):  #251 (line in Coconut source)
        return 1 if c in "aeiou" else 5  #251 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_0, None, lambda: {"str": lambda: str})  #251 (line in Coconut source)



    vowels = VariableCost(_coconut_lambda_0)  #251 (line in Coconut source)
    assert levenshteinDistance(  #252 (line in Coconut source)
        defaultEditCosts._replace(deletionCosts=vowels), "queue", "q"  #253 (line in Coconut source)
        ) == 4  #254 (line in Coconut source)
    if TYPE_CHECKING:  #255 (line in Coconut source)
        _coconut_lambda_1 = (lambda _coconut_lambda_arg_0: ([(9) for [x, y] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #255 (line in Coconut source)
    else:  #255 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #255 (line in Coconut source)
        def _coconut_lambda_1(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #255 (line in Coconut source)
            if TYPE_CHECKING:  #255 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #255 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_sentinel  #255 (line in Coconut source)
                x = _coconut_sentinel  #255 (line in Coconut source)
                y = _coconut_sentinel  #255 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #255 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #255 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #255 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((x, y))', _coconut_match_args, _coconut_match_kwargs)  #255 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_match_args[0]  #255 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_0) == 2)):  #255 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((x, y))', _coconut_match_args, _coconut_match_kwargs)  #255 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_match_temp_0[0]  #255 (line in Coconut source)
            _coconut_match_set_name_y = _coconut_match_temp_0[1]  #255 (line in Coconut source)
            if _coconut_match_kwargs:  #255 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((x, y))', _coconut_match_args, _coconut_match_kwargs)  #255 (line in Coconut source)
            x = _coconut_match_set_name_x  #255 (line in Coconut source)
            y = _coconut_match_set_name_y  #255 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #255 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((x, y))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #255 (line in Coconut source)
            return 9  #255 (line in Coconut source)

    dear = defaultEditCosts._replace(substitutionCosts=VariableCost(((lambda _coconut_lambda_arg_0: ([(9) for [x, y] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_1)))  #255 (line in Coconut source)
    assert levenshteinDistance(dear, "abc", "axc") == 2  #256 (line in Coconut source)



def test_both_algorithms_agree():  #259 (line in Coconut source)
    strs = ["".join(cs) for n in range(5) for cs in itertools.product("abc", repeat=n)][  #260 (line in Coconut source)
        ::3]  #261 (line in Coconut source)
    pairs = [*itertools.product(strs, repeat=2),]  #263 (line in Coconut source)
    plain = [levenshtein(a, b) for a, b in pairs]  #264 (line in Coconut source)
    swapping = [damerauLevenshtein(a, b) for a, b in pairs]  #265 (line in Coconut source)
    assert [levenshteinDistance(defaultEditCosts, a, b) for a, b in pairs] == plain  #266 (line in Coconut source)
    assert [levenshteinDistance(all_ones, a, b) for a, b in pairs] == plain  #267 (line in Coconut source)
    assert (  #268 (line in Coconut source)
        [restrictedDamerauLevenshteinDistance(defaultEditCosts, a, b) for a, b in pairs]  #269 (line in Coconut source)
        == swapping)  #270 (line in Coconut source)
    assert (  #272 (line in Coconut source)
        [restrictedDamerauLevenshteinDistance(all_ones, a, b) for a, b in pairs]  #273 (line in Coconut source)
        == swapping)  #274 (line in Coconut source)


# Data.BloomFilter:



def test_lookup3():  #281 (line in Coconut source)
    # (from running Bob Jenkins's own C, and his examples)
    seventy = b"Four score and seven years ago"  #283 (line in Coconut source)
    assert hashSalt32(0, seventy) == 0x17770551  #284 (line in Coconut source)
    assert hashSalt32(1, seventy) == 0xCD628161  #285 (line in Coconut source)
    assert hashSalt64(0, b"") == 0xDEADBEEFDEADBEEF  #286 (line in Coconut source)
    assert hashSalt64(0xDEADBEEF << 32, b"") == 0xDEADBEEF << 32 | 0xBD5B7DDE  #287 (line in Coconut source)
    assert hashSalt64(0, seventy) & 0xFFFFFFFF == 0x17770551  #288 (line in Coconut source)



def test_what_is_hashed():  #291 (line in Coconut source)
    assert hash64(5) == hash64(struct.pack("<q", 5))  #292 (line in Coconut source)
    assert hash64("hé") == hash64("hé".encode("utf-32-le"))  #293 (line in Coconut source)
    assert hash64([1, 2]) == hash64(struct.pack("<2q", 1, 2))  #294 (line in Coconut source)
    assert hash32(1.5) == hash32(struct.pack("<d", 1.5))  #295 (line in Coconut source)
    assert hash32(Just("a")) == hash32("a") == hash32(Left("a"))  #296 (line in Coconut source)
    assert hash32(Right("a")) != hash32("a")  #297 (line in Coconut source)
    assert (  #298 (line in Coconut source)
        len({hash64(x) for x in [(), (1, 2), (1, 2, 3), 2**70, -2**70, True, [(),]]}) == 6)  #299 (line in Coconut source)
    assert len(set(hashes(5, "a"))) == len(set(cheapHashes(5, "a"))) == 5  #301 (line in Coconut source)



def test_bloom_filters():  #304 (line in Coconut source)
    ants = easyList(0.01, ["ant", "bee", "cat"])  #305 (line in Coconut source)
    assert all((word in ants for word in ["ant", "bee", "cat"]))  #306 (line in Coconut source)
    assert "dog" not in ants, TYPE_CHECKING or _coconut_assert_msg('"dog" not in ants', 'ants', ants)  #307 (line in Coconut source)
    assert show(ants) == "Bloom { 64 bits } "  #308 (line in Coconut source)
    numbers = easyList(0.01, range(2000))  #309 (line in Coconut source)
    assert all((n in numbers for n in range(2000)))  #310 (line in Coconut source)
    assert sum((n in numbers for n in range(2000, 12000))) < 200  #311 (line in Coconut source)
    assert Bloom.length(Bloom.empty(_coconut_partial(cheapHashes, 2), 100)) == 128  #312 (line in Coconut source)
    down = Bloom.unfold(_coconut_partial(cheapHashes, 2), 512, lambda n: Just((n, n - 1)) if n else nothing, 5)  #313 (line in Coconut source)
    assert [n for n in range(10) if n in down] == [1, 2, 3, 4, 5]  #314 (line in Coconut source)
    assert Bloom.insert(5, Bloom.fromList(_coconut_partial(cheapHashes, 2), 512, [1, 2, 3, 4])) == down  #315 (line in Coconut source)
    assert Bloom.notElem(9, down)  #316 (line in Coconut source)



def test_bloom_sizes():  #319 (line in Coconut source)
    assert suggestSizing(1000, 0.01) == (16384, 7)  #320 (line in Coconut source)
    assert safeSuggestSizing(0, 0.1) == Left("invalid capacity")  #321 (line in Coconut source)
    assert safeSuggestSizing(10, 1.5) == Left("invalid error rate")  #322 (line in Coconut source)
    assert safeSuggestSizing(10**9, 0.001) == Left("capacity too large to represent")  #323 (line in Coconut source)



def test_mutable_bloom_filters():  #326 (line in Coconut source)
    @do  #327 (line in Coconut source)
    async def repeated(xs: str):  #328 (line in Coconut source)
        seen = await MBloom.new(_coconut_partial(cheapHashes, 4), 1024)  #329 (line in Coconut source)
        first = await MBloom.elem(xs[0], seen)  #330 (line in Coconut source)
        await MBloom.insert(seen, xs[0])  #331 (line in Coconut source)
        again = await MBloom.elem(xs[0], seen)  #332 (line in Coconut source)
        frozen = await Bloom.freeze(seen)  #333 (line in Coconut source)
        copied = await Bloom.thaw(frozen)  #334 (line in Coconut source)
        await MBloom.insert(copied, xs[1])  #335 (line in Coconut source)
        return pure((first, again, xs[1] in frozen, MBloom.length(copied)))  #336 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(repeated, None, lambda: {"str": lambda: str})  #327 (line in Coconut source)


    assert runST(repeated("ab")) == (False, True, False, 1024)  #338 (line in Coconut source)
