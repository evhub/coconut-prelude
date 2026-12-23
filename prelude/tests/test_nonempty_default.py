#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xf6eb5201

# Compiled with Coconut version 3.4.0-post_dev31
# This file was compiled from ../../prelude-source/tests/test_nonempty_default.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Tests for the nonempty-containers and data-default packages."""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
import os as _coconut_os
_coconut_header_info = ('3.4.0-post_dev31', '39', True)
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
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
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



if TYPE_CHECKING:  #3 (line in Coconut source)
    import typing as T  #3 (line in Coconut source)
else:  #3 (line in Coconut source)
    try:  #3 (line in Coconut source)
        T = _coconut.typing  #3 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #3 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #3 (line in Coconut source)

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
from prelude.base.instances import instance  #6 (line in Coconut source)
import prelude.Data.IntMap.NonEmpty as NEI  #7 (line in Coconut source)
import prelude.Data.IntSet.NonEmpty as NEIS  #8 (line in Coconut source)
import prelude.Data.Map as M  #9 (line in Coconut source)
import prelude.Data.Map.NonEmpty as NEM  #10 (line in Coconut source)
import prelude.Data.Set.NonEmpty as NES  #11 (line in Coconut source)
from prelude.Data.Default import def_  #12 (line in Coconut source)
from prelude.Data.Fixed import Centi  #13 (line in Coconut source)
from prelude.Data.List.NonEmpty import NonEmpty  #14 (line in Coconut source)
from prelude.Data.Map.NonEmpty import NEMap  #15 (line in Coconut source)
from prelude.Data.Monoid import Product  #16 (line in Coconut source)
from prelude.Data.Set.NonEmpty import NESet  #17 (line in Coconut source)
from prelude.Data.These import That  #18 (line in Coconut source)
from prelude.Data.These import These  #18 (line in Coconut source)
from prelude.Data.These import This  #18 (line in Coconut source)
from prelude.tests.helpers import raised  #19 (line in Coconut source)

counts: NEMap[str, int] = NEM.fromListWith((_coconut.operator.add), [("a", 1), ("b", 2), ("a", 3)])  #21 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #21 (line in Coconut source)


_plus_one: _coconut.typing.Callable[[T.Any], T.Any] = (_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ()))  #24 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #24 (line in Coconut source)


def test_nemap_is_a_map() -> None:  #27 (line in Coconut source)
    assert (counts, (isinstance)(counts, frozendict), M.lookup("a", counts)) == ({"a": 4, "b": 2}, True, Just(4))  #28 (line in Coconut source)
    assert (sum(counts.values()), fmap(_plus_one, counts)) == (6, {"a": 5, "b": 3})  #29 (line in Coconut source)
    assert type(fmap(_plus_one, counts)) is NEMap  #30 (line in Coconut source)
    assert NEM.delete("a", NEM.delete("b", counts)) == {}  #31 (line in Coconut source)
    assert show(raised(lambda: NEMap({}))) != show(raised(lambda: NEMap({"a": 1})))  #32 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_nemap_is_a_map)  #27 (line in Coconut source)


def test_nemap_from_maps() -> None:  #35 (line in Coconut source)
    assert (NEM.nonEmptyMap({}), NEM.nonEmptyMap({"a": 1})) == (nothing, Just(NEMap({"a": 1})))  #36 (line in Coconut source)
    assert (NEM.withNonEmpty(0, _coconut_base_compose(NEM.findMax, (snd, 0, False)), counts), NEM.withNonEmpty(0, _coconut_base_compose(NEM.findMax, (snd, 0, False)), {})) == (2, 0)  #37 (line in Coconut source)
    assert NEM.insertMap("x", 1, {}) == NEM.singleton("x", 1) == NEM.fromList(NonEmpty(("x", 1)))  #38 (line in Coconut source)
    assert type(NEM.toMap(counts)) is frozendict  #39 (line in Coconut source)
    results: _coconut.typing.Sequence[T.Any] = [  #40 (line in Coconut source)
        NEM.insert("c", 1, counts),  #41 (line in Coconut source)
        NEM.insertWith((_coconut.operator.add), "a", 1, counts),  #42 (line in Coconut source)
        NEM.union({}, counts),  #43 (line in Coconut source)
        NEM.unions([counts, counts]),  #44 (line in Coconut source)
        NEM.map((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())), counts),  #45 (line in Coconut source)
        NEM.mapWithKey(lambda k, v: k * v, counts),  #46 (line in Coconut source)
        NEM.mapKeys(((lambda _coconut_obj: _coconut_obj.upper()) if TYPE_CHECKING else _coconut.operator.methodcaller("upper")), counts),  #47 (line in Coconut source)
        NEM.adjustMax((_coconut_complex_partial(_coconut.operator.mul, {1: 2}, 2, ())), counts),  #48 (line in Coconut source)
        NEM.alter_(const(9), "z", counts),  #49 (line in Coconut source)
        NEM.adjustAt(lambda _, v: v + 1, 0, counts),  #50 (line in Coconut source)
        NEM.fromSet(ord, NES.fromList("ab"))]  #51 (line in Coconut source)
    assert [type(m) for m in results] == [NEMap,] * len(results)  #53 (line in Coconut source)
    assert results[:2] + results[7:] == [  #54 (line in Coconut source)
        {"a": 4, "b": 2, "c": 1},  #55 (line in Coconut source)
        {"a": 5, "b": 2},  #56 (line in Coconut source)
        {"a": 4, "b": 4},  #57 (line in Coconut source)
        {"a": 4, "b": 2, "z": 9},  #58 (line in Coconut source)
        {"a": 5, "b": 2},  #59 (line in Coconut source)
        {"a": 97, "b": 98}]  #60 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_nemap_from_maps)  #35 (line in Coconut source)


def test_nemap_to_lists() -> None:  #64 (line in Coconut source)
    assert (NEM.elems(counts), NEM.keys(counts)) == (NonEmpty(4, [2,]), NonEmpty("a", ["b",]))  #65 (line in Coconut source)
    assert (NEM.toList(counts), NEM.toDescList(counts)) == (  #66 (line in Coconut source)
        NonEmpty(("a", 4), [("b", 2),]), NonEmpty(("b", 2), [("a", 4),]))  #67 (line in Coconut source)
    assert (NEM.keysSet(counts), NEM.minView(counts), NEM.maxView(counts)) == (  #69 (line in Coconut source)
        NESet("ab"), (4, {"b": 2}), (2, {"a": 4}))  #70 (line in Coconut source)
    assert NEM.mapAccum(lambda acc, x: (acc + x, acc), 0, counts) == (6, {"a": 0, "b": 4})  #72 (line in Coconut source)
    assert NEM.traverseWithKey(lambda _, v: Just(v) if v > 1 else nothing, counts) == Just(counts)  #73 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_nemap_to_lists)  #64 (line in Coconut source)


def test_nemap_split() -> None:  #76 (line in Coconut source)
    a, b = NEMap({"a": 4}), NEMap({"b": 2})  #77 (line in Coconut source)
    assert [NEM.partition(pred, counts) for pred in [(_coconut_complex_partial(_coconut.operator.gt, {1: 3}, 2, ())), (_coconut_complex_partial(_coconut.operator.gt, {1: 9}, 2, ())), (_coconut_complex_partial(_coconut.operator.gt, {1: 0}, 2, ()))]] == [These(a, b), That(counts), This(counts)]  #78 (line in Coconut source)
    assert [NEM.splitAt(n, counts) for n in range(3)] == [That(counts), These(a, b), This(counts)]  #79 (line in Coconut source)
    assert [NEM.split(k, counts) for k in "ab"] == [Just(That(b)), Just(This(a))]  #80 (line in Coconut source)
    assert NEM.split("a", a) == nothing  #81 (line in Coconut source)
    assert [NEM.splitLookup(k, a) for k in ("a", "b")] == [This(4), That(This(a))]  #82 (line in Coconut source)
    assert NEM.splitLookup("a", counts) == These(4, That(b))  #83 (line in Coconut source)
    assert NEM.mapEither(lambda x: Left(x) if x > 3 else Right(str(x)), counts) == These({"a": 4}, {"b": "2"})  #84 (line in Coconut source)
    assert M.unions(NEM.splitRoot(counts)) == counts  #85 (line in Coconut source)
    assert type(NEI.fromList([(1, 2),])) is NEI.NEIntMap  #86 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_nemap_split)  #76 (line in Coconut source)


def test_neset() -> None:  #89 (line in Coconut source)
    letters = NES.fromList("hello")  #90 (line in Coconut source)
    assert (letters, NES.findMin(letters), NES.toList(letters)) == (  #91 (line in Coconut source)
        frozenset("helo"), "e", NonEmpty("e", ["h", "l", "o"]))  #92 (line in Coconut source)
    assert (NES.insertSet("x", frozenset()), NES.nonEmptySet(frozenset())) == (NES.singleton("x"), nothing)  #94 (line in Coconut source)
    assert NES.partition((_coconut_complex_partial(_coconut.operator.gt, {1: "k"}, 2, ())), letters) == These(NESet("lo"), NESet("eh"))  #95 (line in Coconut source)
    assert NES.splitMember("h", letters) == (True, Just(These(NESet("e"), NESet("lo"))))  #96 (line in Coconut source)
    assert (NES.deleteMaybe("a", NESet("ab")), NES.deleteMaybe("a", NESet("a"))) == (Just(NESet("b")), nothing)  #97 (line in Coconut source)
    assert NES.unionSetLeft(frozenset(), NESet("a")) == NES.unionSetRight(NESet("a"), frozenset()) == NESet("a")  #98 (line in Coconut source)
    assert NES.powerSet(NESet([1, 2])) == frozenset([frozenset([1,]), frozenset([2,]), frozenset([1, 2])])  #99 (line in Coconut source)
    results: _coconut.typing.Sequence[T.Any] = [  #100 (line in Coconut source)
        NES.insert("z", letters),  #101 (line in Coconut source)
        NES.union(letters, frozenset()),  #102 (line in Coconut source)
        NES.map(ord, letters),  #103 (line in Coconut source)
        NES.cartesianProduct(letters, letters),  #104 (line in Coconut source)
        NES.unions([letters,]), NES.disjointUnion(letters, letters)]  #105 (line in Coconut source)
    assert [type(s) for s in results] == [NESet,] * len(results)  #107 (line in Coconut source)
    assert (NES.delete("a", NESet("a")), type(NEIS.fromList([1,])) is NEIS.NEIntSet) == (frozenset(), True)  #108 (line in Coconut source)
    assert raised(lambda: NESet([])) is not None  #109 (line in Coconut source)


# Data.Default:

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_neset)  #89 (line in Coconut source)


class Options(_coconut.typing.NamedTuple("Options", [("width", 'int'), ("title", 'Maybe[str]'), ("tags", '_coconut.typing.Sequence[str]'), ("verbose", 'bool')])):  #114 (line in Coconut source)
    __slots__ = ()  #114 (line in Coconut source)
    _coconut_is_data = True  #114 (line in Coconut source)
    __match_args__ = ('width', 'title', 'tags', 'verbose')  #114 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #114 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #114 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #114 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #114 (line in Coconut source)
    def __eq__(self, other):  #114 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #114 (line in Coconut source)
    def __hash__(self):  #114 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #114 (line in Coconut source)
    if not TYPE_CHECKING:  #114 (line in Coconut source)
        width: int  #114 (line in Coconut source)
        title: Maybe[str]  #114 (line in Coconut source)
        tags: _coconut.typing.Sequence[str]  #114 (line in Coconut source)
        verbose: bool  #114 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #114 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #114 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #114 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #114 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #114 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (width, title, tags, verbose,) = _coconut.data_field_getters(4)  #114 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #114 (line in Coconut source)
    def __new__(cls, width: int, title: Maybe[str], tags: _coconut.typing.Sequence[str], verbose: bool=True):  #114 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (width, title, tags, verbose))  #114 (line in Coconut source)
    if not TYPE_CHECKING:  #114 (line in Coconut source)
        _coconut_data_defaults = {3: __new__.__defaults__[0]}  #114 (line in Coconut source)
        _field_defaults = {"verbose": __new__.__defaults__[0]}  #114 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('width', 'title', 'tags', 'verbose'))  #114 (line in Coconut source)
_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #115 (line in Coconut source)
if TYPE_CHECKING:  #115 (line in Coconut source)
    class _coconut_data_fields_Box(_coconut.typing.Tuple['_coconut_typevar_A_0', '_coconut.typing.Sequence[_coconut_typevar_A_0]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #115 (line in Coconut source)
        __match_args__ = ('x', 'more')  #115 (line in Coconut source)
        def __new__(cls, x: '_coconut_typevar_A_0', more: '_coconut.typing.Sequence[_coconut_typevar_A_0]'):  #115 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #115 (line in Coconut source)
        @_coconut.property  #115 (line in Coconut source)
        def x(self) -> '_coconut_typevar_A_0':  #115 (line in Coconut source)
            raise _coconut.NotImplementedError()  #115 (line in Coconut source)
        @_coconut.property  #115 (line in Coconut source)
        def more(self) -> '_coconut.typing.Sequence[_coconut_typevar_A_0]':  #115 (line in Coconut source)
            raise _coconut.NotImplementedError()  #115 (line in Coconut source)
else:  #115 (line in Coconut source)
    class _coconut_data_fields_Box(_coconut.typing.NamedTuple("Box", [("x", '_coconut_typevar_A_0'), ("more", '_coconut.typing.Sequence[_coconut_typevar_A_0]')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #115 (line in Coconut source)
        __slots__ = ()  #115 (line in Coconut source)
class Box(_coconut_data_fields_Box[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #115 (line in Coconut source)
    __slots__ = ()  #115 (line in Coconut source)
    _coconut_is_data = True  #115 (line in Coconut source)
    __match_args__ = ('x', 'more')  #115 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #115 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #115 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #115 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #115 (line in Coconut source)
    def __eq__(self, other):  #115 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #115 (line in Coconut source)
    def __hash__(self):  #115 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #115 (line in Coconut source)
    if not TYPE_CHECKING:  #115 (line in Coconut source)
        x: _coconut_typevar_A_0  #115 (line in Coconut source)
        more: _coconut.typing.Sequence[_coconut_typevar_A_0]  #115 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #115 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #115 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #115 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #115 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #115 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (x, more,) = _coconut.data_field_getters(2)  #115 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #115 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('x', 'more'))  #115 (line in Coconut source)


class Port(_coconut.typing.NamedTuple("Port", [("number", 'int')])):  #118 (line in Coconut source)
    __slots__ = ()  #118 (line in Coconut source)
    _coconut_is_data = True  #118 (line in Coconut source)
    __match_args__ = ('number',)  #118 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #118 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #118 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #118 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #118 (line in Coconut source)
    def __eq__(self, other):  #118 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #118 (line in Coconut source)
    def __hash__(self):  #118 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #118 (line in Coconut source)
    if not TYPE_CHECKING:  #118 (line in Coconut source)
        number: int  #118 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #118 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #118 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #118 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #118 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #118 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (number,) = _coconut.data_field_getters(1)  #118 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #118 (line in Coconut source)

    @staticmethod  #119 (line in Coconut source)
    def __def__() -> Port:  #120 (line in Coconut source)
        return Port(80)  #120 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('number',))  #120 (line in Coconut source)

class Celsius():  #123 (line in Coconut source)
    def __init__(self, degrees: float) -> None:  #124 (line in Coconut source)
        self.degrees = degrees  # NOQA (a type that isn't ours)  #125 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  # NOQA (a type that isn't ours)  #125 (line in Coconut source)

@instance(Celsius)  #128 (line in Coconut source)
class _DefaultCelsius():  #129 (line in Coconut source)
    @staticmethod  #130 (line in Coconut source)
    def __def__() -> Celsius:  #131 (line in Coconut source)
        return Celsius(20)  #131 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #131 (line in Coconut source)

if TYPE_CHECKING:  #134 (line in Coconut source)
    Pair = _coconut.TypeAliasType("Pair", '(_coconut.typing.Tuple[int, _coconut.typing.Sequence[str]])')  #134 (line in Coconut source)
else:  #134 (line in Coconut source)
    Pair = _coconut_type_alias('Pair', '(_coconut.typing.Tuple[int, _coconut.typing.Sequence[str]])', _coconut.globals())  #134 (line in Coconut source)

if TYPE_CHECKING:  #135 (line in Coconut source)
    Function = _coconut.TypeAliasType("Function", '_coconut.typing.Callable[[int], Maybe[int]]')  #135 (line in Coconut source)
else:  #135 (line in Coconut source)
    Function = _coconut_type_alias('Function', '_coconut.typing.Callable[[int], Maybe[int]]', _coconut.globals())  #135 (line in Coconut source)

if TYPE_CHECKING:  #136 (line in Coconut source)
    Optional = _coconut.TypeAliasType("Optional", '_coconut.typing.Optional[int]')  #136 (line in Coconut source)
else:  #136 (line in Coconut source)
    Optional = _coconut_type_alias('Optional', '_coconut.typing.Optional[int]', _coconut.globals())  #136 (line in Coconut source)

if TYPE_CHECKING:  #137 (line in Coconut source)
    IntMap = _coconut.TypeAliasType("IntMap", 'T.Mapping[str, int]')  #137 (line in Coconut source)
else:  #137 (line in Coconut source)
    IntMap = _coconut_type_alias('IntMap', 'T.Mapping[str, int]', _coconut.globals())  #137 (line in Coconut source)



def test_default() -> None:  #140 (line in Coconut source)
    assert [def_(tp) for tp in (int, float, str, bool, bytes, Ordering, Maybe[int], T.List[int], Centi, Product[int])] == [  #141 (line in Coconut source)
        0, 0.0, "", False, b"", EQ(), nothing, [], Centi(0), Product(1)]  #142 (line in Coconut source)
    assert (def_(Pair), def_(Function)(3), def_(Optional), def_(IntMap)) == ((0, []), nothing, None, {})  #144 (line in Coconut source)
    assert def_(Options) == Options(0, nothing, [], True)  #145 (line in Coconut source)
    assert def_(Options)._replace(width=80).width == 80  #146 (line in Coconut source)
    assert (def_(Box[str]), def_(Port), def_(Celsius).degrees) == (Box("", []), Port(80), 20)  #147 (line in Coconut source)
    assert str(raised(lambda: def_(object))) == "no Default instance for object"  #148 (line in Coconut source)
    assert fst(def_(Pair)) == 0  #149 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_default)  #140 (line in Coconut source)
