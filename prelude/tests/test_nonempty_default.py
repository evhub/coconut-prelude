#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xf124751e

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../prelude-source/tests/test_nonempty_default.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Tests for the nonempty-containers and data-default packages."""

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



if TYPE_CHECKING:  #3 (line in Coconut source)
    import typing as T  #3 (line in Coconut source)
else:  #3 (line in Coconut source)
    try:  #3 (line in Coconut source)
        T = _coconut.typing  #3 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #3 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #3 (line in Coconut source)

from prelude import fmap  #5 (line in Coconut source)
from prelude import EQ  #5 (line in Coconut source)
from prelude import Just  #5 (line in Coconut source)
from prelude import Left  #5 (line in Coconut source)
from prelude import Maybe  #5 (line in Coconut source)
from prelude import Ordering  #5 (line in Coconut source)
from prelude import Right  #5 (line in Coconut source)
from prelude import fst  #5 (line in Coconut source)
from prelude import nothing  #5 (line in Coconut source)
from prelude import show  #5 (line in Coconut source)
from prelude import snd  #5 (line in Coconut source)
from prelude.base.instances import instance  #18 (line in Coconut source)
import prelude.Data.IntMap.NonEmpty as NEI  #19 (line in Coconut source)
import prelude.Data.IntSet.NonEmpty as NEIS  #20 (line in Coconut source)
import prelude.Data.Map as M  #21 (line in Coconut source)
import prelude.Data.Map.NonEmpty as NEM  #22 (line in Coconut source)
import prelude.Data.Set.NonEmpty as NES  #23 (line in Coconut source)
from prelude.Data.Default import def_  #24 (line in Coconut source)
from prelude.Data.Fixed import Centi  #25 (line in Coconut source)
from prelude.Data.List.NonEmpty import NonEmpty  #26 (line in Coconut source)
from prelude.Data.Map.NonEmpty import NEMap  #27 (line in Coconut source)
from prelude.Data.Monoid import Product  #28 (line in Coconut source)
from prelude.Data.Set.NonEmpty import NESet  #29 (line in Coconut source)
from prelude.Data.These import That  #30 (line in Coconut source)
from prelude.Data.These import These  #30 (line in Coconut source)
from prelude.Data.These import This  #30 (line in Coconut source)
from prelude.tests.helpers import raised  #31 (line in Coconut source)

counts: NEMap[str, int] = NEM.fromListWith((_coconut.operator.add), [("a", 1), ("b", 2), ("a", 3)])  #33 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #33 (line in Coconut source)


_plus_one: _coconut.typing.Callable[[T.Any], T.Any] = (_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ()))  #36 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #36 (line in Coconut source)


def test_nemap_is_a_map() -> None:  #39 (line in Coconut source)
    assert (counts, (isinstance)(counts, frozendict), M.lookup("a", counts)) == (  #40 (line in Coconut source)
        {"a": 4, "b": 2}, True, Just(4))  #41 (line in Coconut source)
    assert (sum(counts.values()), fmap(_plus_one, counts)) == (6, {"a": 5, "b": 3})  #43 (line in Coconut source)
    assert type(fmap(_plus_one, counts)) is NEMap  #44 (line in Coconut source)
    assert NEM.delete("a", NEM.delete("b", counts)) == {}  #45 (line in Coconut source)
    assert show(raised(lambda: NEMap({}))) != show(raised(lambda: NEMap({"a": 1})))  #46 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_nemap_is_a_map)  #39 (line in Coconut source)


def test_nemap_from_maps() -> None:  #49 (line in Coconut source)
    assert (NEM.nonEmptyMap({}), NEM.nonEmptyMap({"a": 1})) == (  #50 (line in Coconut source)
        nothing, Just(NEMap({"a": 1})))  #51 (line in Coconut source)
    assert ((  #53 (line in Coconut source)
            NEM.withNonEmpty(0, _coconut_base_compose(NEM.findMax, (snd, 0, False)), counts),  #55 (line in Coconut source)
            NEM.withNonEmpty(0, _coconut_base_compose(NEM.findMax, (snd, 0, False)), {}))  #56 (line in Coconut source)
        == (2, 0))  #58 (line in Coconut source)
    assert (  #60 (line in Coconut source)
        NEM.insertMap("x", 1, {})  #61 (line in Coconut source)
        == NEM.singleton("x", 1)  #62 (line in Coconut source)
        == NEM.fromList(NonEmpty(("x", 1))))  #63 (line in Coconut source)
    assert type(NEM.toMap(counts)) is frozendict  #65 (line in Coconut source)
    results: _coconut.typing.Sequence[T.Any] = [  #66 (line in Coconut source)
        NEM.insert("c", 1, counts),  #67 (line in Coconut source)
        NEM.insertWith((_coconut.operator.add), "a", 1, counts),  #68 (line in Coconut source)
        NEM.union({}, counts),  #69 (line in Coconut source)
        NEM.unions([counts, counts]),  #70 (line in Coconut source)
        NEM.map((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())), counts),  #71 (line in Coconut source)
        NEM.mapWithKey(lambda k, v: k * v, counts),  #72 (line in Coconut source)
        NEM.mapKeys(((lambda _coconut_obj: _coconut_obj.upper()) if TYPE_CHECKING else _coconut.operator.methodcaller("upper")), counts),  #73 (line in Coconut source)
        NEM.adjustMax((_coconut_complex_partial(_coconut.operator.mul, {1: 2}, 2, ())), counts),  #74 (line in Coconut source)
        NEM.alter_(const(9), "z", counts),  #75 (line in Coconut source)
        NEM.adjustAt(lambda _, v: v + 1, 0, counts),  #76 (line in Coconut source)
        NEM.fromSet(ord, NES.fromList("ab"))]  #77 (line in Coconut source)
    assert [type(m) for m in results] == [NEMap,] * len(results)  #79 (line in Coconut source)
    assert results[:2] + results[7:] == [  #80 (line in Coconut source)
        {"a": 4, "b": 2, "c": 1},  #81 (line in Coconut source)
        {"a": 5, "b": 2},  #82 (line in Coconut source)
        {"a": 4, "b": 4},  #83 (line in Coconut source)
        {"a": 4, "b": 2, "z": 9},  #84 (line in Coconut source)
        {"a": 5, "b": 2},  #85 (line in Coconut source)
        {"a": 97, "b": 98}]  #86 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_nemap_from_maps)  #49 (line in Coconut source)


def test_nemap_to_lists() -> None:  #90 (line in Coconut source)
    assert (NEM.elems(counts), NEM.keys(counts)) == (  #91 (line in Coconut source)
        NonEmpty(4, [2,]), NonEmpty("a", ["b",]))  #92 (line in Coconut source)
    assert (NEM.toList(counts), NEM.toDescList(counts)) == (  #94 (line in Coconut source)
        NonEmpty(("a", 4), [("b", 2),]), NonEmpty(("b", 2), [("a", 4),]))  #95 (line in Coconut source)
    assert (NEM.keysSet(counts), NEM.minView(counts), NEM.maxView(counts)) == (  #97 (line in Coconut source)
        NESet("ab"), (4, {"b": 2}), (2, {"a": 4}))  #98 (line in Coconut source)
    assert NEM.mapAccum(lambda acc, x: (acc + x, acc), 0, counts) == (6, {"a": 0, "b": 4})  #100 (line in Coconut source)
    assert NEM.traverseWithKey(lambda _, v: Just(v) if v > 1 else nothing, counts) == Just(  #101 (line in Coconut source)
        counts)  #102 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_nemap_to_lists)  #90 (line in Coconut source)


def test_nemap_split() -> None:  #106 (line in Coconut source)
    a, b = NEMap({"a": 4}), NEMap({"b": 2})  #107 (line in Coconut source)
    assert [NEM.partition(pred, counts) for pred in [(_coconut_complex_partial(_coconut.operator.gt, {1: 3}, 2, ())), (_coconut_complex_partial(_coconut.operator.gt, {1: 9}, 2, ())), (_coconut_complex_partial(_coconut.operator.gt, {1: 0}, 2, ()))]] == [  #108 (line in Coconut source)
        These(a, b), That(counts), This(counts)]  #109 (line in Coconut source)
    assert [NEM.splitAt(n, counts) for n in range(3)] == [  #111 (line in Coconut source)
        That(counts), These(a, b), This(counts)]  #112 (line in Coconut source)
    assert [NEM.split(k, counts) for k in "ab"] == [Just(That(b)), Just(This(a))]  #114 (line in Coconut source)
    assert NEM.split("a", a) == nothing  #115 (line in Coconut source)
    assert [NEM.splitLookup(k, a) for k in ("a", "b")] == [This(4), That(This(a))]  #116 (line in Coconut source)
    assert NEM.splitLookup("a", counts) == These(4, That(b))  #117 (line in Coconut source)
    assert NEM.mapEither(lambda x: Left(x) if x > 3 else Right(str(x)), counts) == These(  #118 (line in Coconut source)
        {"a": 4}, {"b": "2"})  #119 (line in Coconut source)
    assert M.unions(NEM.splitRoot(counts)) == counts  #121 (line in Coconut source)
    assert type(NEI.fromList([(1, 2),])) is NEI.NEIntMap  #122 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_nemap_split)  #106 (line in Coconut source)


def test_neset() -> None:  #125 (line in Coconut source)
    letters = NES.fromList("hello")  #126 (line in Coconut source)
    assert (letters, NES.findMin(letters), NES.toList(letters)) == (  #127 (line in Coconut source)
        frozenset("helo"), "e", NonEmpty("e", ["h", "l", "o"]))  #128 (line in Coconut source)
    assert (NES.insertSet("x", frozenset()), NES.nonEmptySet(frozenset())) == (  #130 (line in Coconut source)
        NES.singleton("x"), nothing)  #131 (line in Coconut source)
    assert NES.partition((_coconut_complex_partial(_coconut.operator.gt, {1: "k"}, 2, ())), letters) == These(NESet("lo"), NESet("eh"))  #133 (line in Coconut source)
    assert NES.splitMember("h", letters) == (True, Just(These(NESet("e"), NESet("lo"))))  #134 (line in Coconut source)
    assert (NES.deleteMaybe("a", NESet("ab")), NES.deleteMaybe("a", NESet("a"))) == (  #135 (line in Coconut source)
        Just(NESet("b")), nothing)  #136 (line in Coconut source)
    assert (  #138 (line in Coconut source)
        NES.unionSetLeft(frozenset(), NESet("a"))  #139 (line in Coconut source)
        == NES.unionSetRight(NESet("a"), frozenset())  #140 (line in Coconut source)
        == NESet("a"))  #141 (line in Coconut source)
    assert NES.powerSet(NESet([1, 2])) == frozenset(  #143 (line in Coconut source)
        [frozenset([1,]), frozenset([2,]), frozenset([1, 2])])  #144 (line in Coconut source)
    results: _coconut.typing.Sequence[T.Any] = [  #146 (line in Coconut source)
        NES.insert("z", letters),  #147 (line in Coconut source)
        NES.union(letters, frozenset()),  #148 (line in Coconut source)
        NES.map(ord, letters),  #149 (line in Coconut source)
        NES.cartesianProduct(letters, letters),  #150 (line in Coconut source)
        NES.unions([letters,]), NES.disjointUnion(letters, letters)]  #151 (line in Coconut source)
    assert [type(s) for s in results] == [NESet,] * len(results)  #153 (line in Coconut source)
    assert (NES.delete("a", NESet("a")), type(NEIS.fromList([1,])) is NEIS.NEIntSet) == (  #154 (line in Coconut source)
        frozenset(), True)  #155 (line in Coconut source)
    assert raised(lambda: NESet([])) is not None  #157 (line in Coconut source)


# Data.Default:

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_neset)  #125 (line in Coconut source)


class Options(_coconut.NamedTuple("Options", [("width", 'int'), ("title", 'Maybe[str]'), ("tags", '_coconut.typing.Sequence[str]'), ("verbose", 'bool')])):  #162 (line in Coconut source)
    __slots__ = ()  #162 (line in Coconut source)
    _coconut_is_data = True  #162 (line in Coconut source)
    __match_args__ = ('width', 'title', 'tags', 'verbose')  #162 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #162 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #162 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #162 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #162 (line in Coconut source)
    def __eq__(self, other):  #162 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #162 (line in Coconut source)
    def __hash__(self):  #162 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #162 (line in Coconut source)
    if not TYPE_CHECKING:  #162 (line in Coconut source)
        width: int  #162 (line in Coconut source)
        title: Maybe[str]  #162 (line in Coconut source)
        tags: _coconut.typing.Sequence[str]  #162 (line in Coconut source)
        verbose: bool  #162 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #162 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #162 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #162 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #162 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #162 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (width, title, tags, verbose,) = _coconut.data_field_getters(4)  #162 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #162 (line in Coconut source)
    def __new__(cls, width: int, title: Maybe[str], tags: _coconut.typing.Sequence[str], verbose: bool=True):  #162 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (width, title, tags, verbose))  #162 (line in Coconut source)
    if not TYPE_CHECKING:  #162 (line in Coconut source)
        _coconut_data_defaults = {3: __new__.__defaults__[0]}  #162 (line in Coconut source)
        _field_defaults = {"verbose": __new__.__defaults__[0]}  #162 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('width', 'title', 'tags', 'verbose'))  #162 (line in Coconut source)
_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #163 (line in Coconut source)
if TYPE_CHECKING:  #163 (line in Coconut source)
    class _coconut_data_fields_Box(_coconut.typing.Tuple['_coconut_typevar_A_0', '_coconut.typing.Sequence[_coconut_typevar_A_0]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #163 (line in Coconut source)
        __match_args__ = ('x', 'more')  #163 (line in Coconut source)
        def __new__(cls, x: '_coconut_typevar_A_0', more: '_coconut.typing.Sequence[_coconut_typevar_A_0]'):  #163 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #163 (line in Coconut source)
        @_coconut.property  #163 (line in Coconut source)
        def x(self) -> '_coconut_typevar_A_0':  #163 (line in Coconut source)
            raise _coconut.NotImplementedError()  #163 (line in Coconut source)
        @_coconut.property  #163 (line in Coconut source)
        def more(self) -> '_coconut.typing.Sequence[_coconut_typevar_A_0]':  #163 (line in Coconut source)
            raise _coconut.NotImplementedError()  #163 (line in Coconut source)
else:  #163 (line in Coconut source)
    class _coconut_data_fields_Box(_coconut.NamedTuple("Box", [("x", '_coconut_typevar_A_0'), ("more", '_coconut.typing.Sequence[_coconut_typevar_A_0]')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #163 (line in Coconut source)
        __slots__ = ()  #163 (line in Coconut source)
class Box(_coconut_data_fields_Box[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #163 (line in Coconut source)
    __slots__ = ()  #163 (line in Coconut source)
    _coconut_is_data = True  #163 (line in Coconut source)
    __match_args__ = ('x', 'more')  #163 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #163 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #163 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #163 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #163 (line in Coconut source)
    def __eq__(self, other):  #163 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #163 (line in Coconut source)
    def __hash__(self):  #163 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #163 (line in Coconut source)
    if not TYPE_CHECKING:  #163 (line in Coconut source)
        x: _coconut_typevar_A_0  #163 (line in Coconut source)
        more: _coconut.typing.Sequence[_coconut_typevar_A_0]  #163 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #163 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #163 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #163 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #163 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #163 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (x, more,) = _coconut.data_field_getters(2)  #163 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #163 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('x', 'more'))  #163 (line in Coconut source)


class Port(_coconut.NamedTuple("Port", [("number", 'int')])):  #166 (line in Coconut source)
    __slots__ = ()  #166 (line in Coconut source)
    _coconut_is_data = True  #166 (line in Coconut source)
    __match_args__ = ('number',)  #166 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #166 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #166 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #166 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #166 (line in Coconut source)
    def __eq__(self, other):  #166 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #166 (line in Coconut source)
    def __hash__(self):  #166 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #166 (line in Coconut source)
    if not TYPE_CHECKING:  #166 (line in Coconut source)
        number: int  #166 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #166 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #166 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #166 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #166 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #166 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (number,) = _coconut.data_field_getters(1)  #166 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #166 (line in Coconut source)

    @staticmethod  #167 (line in Coconut source)
    def __def__() -> Port:  #168 (line in Coconut source)
        return Port(80)  #168 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('number',))  #168 (line in Coconut source)

class Celsius():  #171 (line in Coconut source)
    def __init__(self, degrees: float) -> None:  #172 (line in Coconut source)
        self.degrees = degrees  # NOQA (a type that isn't ours)  #173 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  # NOQA (a type that isn't ours)  #173 (line in Coconut source)

@instance(Celsius)  #176 (line in Coconut source)
class _DefaultCelsius():  #177 (line in Coconut source)
    @staticmethod  #178 (line in Coconut source)
    def __def__() -> Celsius:  #179 (line in Coconut source)
        return Celsius(20)  #179 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #179 (line in Coconut source)

if TYPE_CHECKING:  #182 (line in Coconut source)
    Pair = _coconut.TypeAliasType("Pair", '(_coconut.typing.Tuple[int, _coconut.typing.Sequence[str]])')  # type: _coconut.typing.TypeAlias  #182 (line in Coconut source)
else:  #182 (line in Coconut source)
    Pair = _coconut_type_alias('Pair', '(_coconut.typing.Tuple[int, _coconut.typing.Sequence[str]])', _coconut.globals())  #182 (line in Coconut source)



def test_default() -> None:  #185 (line in Coconut source)
    types: T.List[T.Any] = [  #186 (line in Coconut source)
        int,  #187 (line in Coconut source)
        float,  #188 (line in Coconut source)
        str,  #189 (line in Coconut source)
        bool,  #190 (line in Coconut source)
        bytes,  #191 (line in Coconut source)
        Ordering,  #192 (line in Coconut source)
        Maybe[int],  #193 (line in Coconut source)
        T.List[int],  #194 (line in Coconut source)
        Centi,  #195 (line in Coconut source)
        Product[int]]  #196 (line in Coconut source)
    assert [def_(tp) for tp in types] == [  #198 (line in Coconut source)
        0, 0.0, "", False, b"", EQ(), nothing, [], Centi(0), Product(1)]  #199 (line in Coconut source)
    _coconut_type_expr_0 = lambda: not TYPE_CHECKING and _coconut.typing.Callable[[int], Maybe[int]]  #201 (line in Coconut source)
    _coconut_type_expr_1 = lambda: not TYPE_CHECKING and _coconut.typing.Optional[int]  #201 (line in Coconut source)
    assert (def_(Pair), def_(_coconut.Annotated['_coconut.typing.Callable[[int], Maybe[int]]', _coconut_type_expr_0])(3), def_(_coconut.Annotated['_coconut.typing.Optional[int]', _coconut_type_expr_1]), def_(T.Mapping[str, int])) == (  #201 (line in Coconut source)
        (0, []), nothing, None, {})  #202 (line in Coconut source)
    assert def_(Options) == Options(0, nothing, [], True)  #204 (line in Coconut source)
    assert def_(Options)._replace(width=80).width == 80  #205 (line in Coconut source)
    assert (def_(Box[str]), def_(Port), def_(Celsius).degrees) == (  #206 (line in Coconut source)
        Box("", []), Port(80), 20)  #207 (line in Coconut source)
    assert str(raised(lambda: def_(object))) == "no Default instance for object"  #209 (line in Coconut source)
    assert fst(def_(Pair)) == 0  #210 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_default)  #185 (line in Coconut source)
