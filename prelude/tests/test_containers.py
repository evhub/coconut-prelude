#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x5e5445bf

# Compiled with Coconut version 3.4.0-post_dev6
# This file was compiled from ../../prelude-source/tests/test_containers.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Tests for Data.Map, Data.Set, and Data.List.NonEmpty, and the README's examples."""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
import os as _coconut_os
_coconut_header_info = ('3.4.0-post_dev6', '39', True)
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
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_caught, _coconut_except_if, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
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

from prelude import *  # NOQA  #5 (line in Coconut source)
from prelude import _coconut_op_U3e_U3e_U3e_U3d  #6 (line in Coconut source)
from prelude import _coconut_op_U3c_U24_U3e  #6 (line in Coconut source)
from prelude import _coconut_op_U3c_U3e  #6 (line in Coconut source)
import prelude.Data.Map as M  #7 (line in Coconut source)
import prelude.Data.Set as S  #8 (line in Coconut source)
import prelude.Data.List.NonEmpty as NE  #9 (line in Coconut source)
from prelude.Data.List.NonEmpty import NonEmpty  #10 (line in Coconut source)
from prelude.Control.Monad.State import get  #11 (line in Coconut source)
from prelude.Control.Monad.State import put  #11 (line in Coconut source)
from prelude.Control.Monad.State import evalState  #11 (line in Coconut source)
from prelude.Text.Printf import printf  #12 (line in Coconut source)


def test_Map() -> None:  #15 (line in Coconut source)
    m = M.fromList([(3, "c"), (1, "a"), (2, "b")])  #16 (line in Coconut source)
    assert list(m) == [1, 2, 3]  #17 (line in Coconut source)
    assert show(m) == 'fromList [(1,"a"),(2,"b"),(3,"c")]'  #18 (line in Coconut source)
    assert read(show(m)) == m  #19 (line in Coconut source)
    assert M.toList(m) == [(1, "a"), (2, "b"), (3, "c")]  #20 (line in Coconut source)
    assert M.keys(m) == [1, 2, 3] and M.elems(m) == ["a", "b", "c"]  #21 (line in Coconut source)
    assert M.insert(0, "z", m) == {0: "z", 1: "a", 2: "b", 3: "c"}  #22 (line in Coconut source)
    assert list(M.insert(0, "z", m)) == [0, 1, 2, 3]  #23 (line in Coconut source)
    assert m == {1: "a", 2: "b", 3: "c"}  # not mutated  #24 (line in Coconut source)
    assert M.delete(2, m) == {1: "a", 3: "c"}  #25 (line in Coconut source)
    assert M.adjust(str.upper, 1, m)[1] == "A"  #26 (line in Coconut source)
    assert M.alter(lambda _: nothing, 3, m) == {1: "a", 2: "b"}  #27 (line in Coconut source)
    assert M.alter(lambda _: Just("new"), 9, m)[9] == "new"  #28 (line in Coconut source)
    assert M.update(lambda v: Just(v * 2), 1, m)[1] == "aa"  #29 (line in Coconut source)
    assert M.lookup(2, m) == Just("b") and M.lookup(9, m) == nothing  #30 (line in Coconut source)
    assert M.findWithDefault("?", 9, m) == "?"  #31 (line in Coconut source)
    assert M.member(1, m) and M.notMember(9, m) and M.size(m) == 3 and not M.null(m) and M.null(M.empty)  #32 (line in Coconut source)
    assert M.fromListWith(lambda new, old: new + old, [(1, "a"), (1, "b"), (2, "c")]) == {1: "ba", 2: "c"}  #33 (line in Coconut source)
    assert M.unionWith((_coconut.operator.add), {1: "x"}, {1: "y", 2: "z"}) == {1: "xy", 2: "z"}  #34 (line in Coconut source)
    assert M.union({1: "x"}, {1: "y", 2: "z"}) == {1: "x", 2: "z"}  #35 (line in Coconut source)
    assert M.unions([{1: "a"}, {1: "b", 2: "c"}]) == {1: "a", 2: "c"}  #36 (line in Coconut source)
    assert M.intersectionWith((_coconut_comma_op), {1: "a", 2: "b"}, {2: "c"}) == {2: ("b", "c")}  #37 (line in Coconut source)
    assert M.difference(m, {1: None}) == {2: "b", 3: "c"}  #38 (line in Coconut source)
    assert M.lookupLT(2, m) == Just((1, "a")) and M.lookupGE(4, m) == nothing  #39 (line in Coconut source)
    assert M.lookupGT(1, m) == Just((2, "b")) and M.lookupLE(0, m) == nothing  #40 (line in Coconut source)
    assert M.findMin(m) == (1, "a") and M.lookupMax(m) == Just((3, "c")) and M.deleteMin(m) == {2: "b", 3: "c"}  #41 (line in Coconut source)
    assert M.minViewWithKey(m) == Just(((1, "a"), {2: "b", 3: "c"}))  #42 (line in Coconut source)
    assert M.foldrWithKey(lambda k, v, acc: acc + [(k, v),], [], m) == [(3, "c"), (2, "b"), (1, "a")]  #43 (line in Coconut source)
    assert M.foldr((_coconut.operator.add), "", m) == "abc" and M.foldlWithKey(lambda acc, k, v: acc + str(k) + v, "", m) == "1a2b3c"  #44 (line in Coconut source)
    assert fmap(str.upper, m) == {1: "A", 2: "B", 3: "C"}  #45 (line in Coconut source)
    assert traverse(lambda v: Just(v * 2), m) == Just({1: "aa", 2: "bb", 3: "cc"})  #46 (line in Coconut source)
    assert (list)(toList(m)) == ["a", "b", "c"]  #47 (line in Coconut source)
    assert M.mapAccum(lambda a, v: (a + v, a), "", m) == ("abc", {1: "", 2: "a", 3: "ab"})  #48 (line in Coconut source)
    assert M.mapKeys(lambda k: k % 2, m) == {0: "b", 1: "c"}  #49 (line in Coconut source)
    assert M.split(2, m) == ({1: "a"}, {3: "c"})  #50 (line in Coconut source)
    assert M.splitLookup(2, m) == ({1: "a"}, Just("b"), {3: "c"})  #51 (line in Coconut source)
    assert M.elemAt(1, m) == (2, "b") and M.findIndex(3, m) == 2 and M.lookupIndex(9, m) == nothing  #52 (line in Coconut source)
    assert M.traverseWithKey(lambda k, v: Just(str(k) + v), m) == Just({1: "1a", 2: "2b", 3: "3c"})  #53 (line in Coconut source)
    assert M.partition(lambda v: v > "a", m) == ({2: "b", 3: "c"}, {1: "a"})  #54 (line in Coconut source)
    assert M.mapMaybe(lambda v: Just(v) if v != "b" else nothing, m) == {1: "a", 3: "c"}  #55 (line in Coconut source)
    assert M.filterWithKey(lambda k, _: k > 1, m) == {2: "b", 3: "c"}  #56 (line in Coconut source)
    assert M.isSubmapOf({1: "a"}, m) and not M.isSubmapOf({1: "b"}, m)  #57 (line in Coconut source)
    assert M.restrictKeys(m, {1, 2}) == {1: "a", 2: "b"} and M.withoutKeys(m, {1, 2}) == {3: "c"}  #58 (line in Coconut source)
    assert M.take(2, m) == {1: "a", 2: "b"} and M.drop(2, m) == {3: "c"}  #59 (line in Coconut source)
    assert M.foldMapWithKey(lambda k, v: [(k, v),], m) == [(1, "a"), (2, "b"), (3, "c")]  #60 (line in Coconut source)
    try:  #61 (line in Coconut source)
        M.index(m, 9)  #62 (line in Coconut source)
    except ErrorCall:  #63 (line in Coconut source)
        pass  #64 (line in Coconut source)
    else:  #65 (line in Coconut source)
        assert False  #66 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_Map)  #15 (line in Coconut source)


def test_Set() -> None:  #69 (line in Coconut source)
    s = S.fromList([3, 1, 2, 3])  #70 (line in Coconut source)
    assert show(s) == "fromList [1,2,3]" and read(show(s)) == s  #71 (line in Coconut source)
    assert S.toList(s) == [1, 2, 3] and S.toDescList(s) == [3, 2, 1]  #72 (line in Coconut source)
    assert S.insert(0, s) == {0, 1, 2, 3} and S.delete(2, s) == {1, 3} and s == {1, 2, 3}  #73 (line in Coconut source)
    assert S.member(1, s) and S.notMember(9, s) and S.size(s) == 3 and S.null(S.empty)  #74 (line in Coconut source)
    assert S.union({1}, {2}) == {1, 2} and S.intersection(s, {2, 9}) == {2} and S.difference(s, {1}) == {2, 3}  #75 (line in Coconut source)
    assert S.unions([{1}, {2}, {3}]) == s  #76 (line in Coconut source)
    assert S.isSubsetOf({1}, s) and S.isProperSubsetOf({1}, s) and not S.isProperSubsetOf(s, s)  #77 (line in Coconut source)
    assert S.disjoint({1}, {2}) and not S.disjoint(s, {1})  #78 (line in Coconut source)
    assert S.split(2, s) == ({1}, {3}) and S.splitMember(2, s) == ({1}, True, {3})  #79 (line in Coconut source)
    assert S.lookupLT(2, s) == Just(1) and S.lookupGT(3, s) == nothing and S.lookupGE(2, s) == Just(2)  #80 (line in Coconut source)
    assert S.findMin(s) == 1 and S.findMax(s) == 3 and S.deleteMax(s) == {1, 2}  #81 (line in Coconut source)
    assert S.minView(s) == Just((1, {2, 3})) and S.maxView(S.empty) == nothing  #82 (line in Coconut source)
    assert S.elemAt(0, s) == 1 and S.findIndex(3, s) == 2 and S.lookupIndex(9, s) == nothing  #83 (line in Coconut source)
    assert S.powerSet({1, 2}) == {frozenset(), frozenset({1}), frozenset({2}), frozenset({1, 2})}  #84 (line in Coconut source)
    assert S.cartesianProduct({1}, {"a", "b"}) == {(1, "a"), (1, "b")}  #85 (line in Coconut source)
    assert S.map(lambda x: x % 2, s) == {0, 1} and S.filter(lambda x: x > 1, s) == {2, 3}  #86 (line in Coconut source)
    assert S.partition(lambda x: x > 1, s) == ({2, 3}, {1})  #87 (line in Coconut source)
    assert S.foldr(lambda x, acc: acc + [x,], [], s) == [3, 2, 1] and S.foldl(lambda acc, x: acc + [x,], [], s) == [1, 2, 3]  #88 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_Set)  #69 (line in Coconut source)


def test_NonEmpty() -> None:  #91 (line in Coconut source)
    ne = NonEmpty(1, [2, 3])  #92 (line in Coconut source)
    assert show(ne) == "1 :| [2,3]" and show(Just(ne)) == "Just (1 :| [2,3])"  #93 (line in Coconut source)
    assert read("1 :| [2,3]") == ne and read("Just ('a' :| \"bc\")") == Just(NonEmpty("a", "bc"))  #94 (line in Coconut source)
    assert NE.nonEmpty([]) == nothing and NE.nonEmpty([1, 2]) == Just(NonEmpty(1, [2,]))  #95 (line in Coconut source)
    assert NE.fromList([1, 2]) == NonEmpty(1, [2,]) and NE.toList(ne) == [1, 2, 3]  #96 (line in Coconut source)
    assert NonEmpty(1, [10,]) < NonEmpty(2, []) and NonEmpty(2, []) >= NonEmpty(1, [10,]) and ne <= ne and not ne > ne  #97 (line in Coconut source)
    assert NE.head(ne) == 1 and NE.tail(ne) == [2, 3] and NE.last(ne) == 3 and NE.init(ne) == [1, 2]  #98 (line in Coconut source)
    assert NE.cons(0, ne) == NonEmpty(0, [1, 2, 3]) and NE.uncons(NonEmpty(1)) == (1, nothing)  #99 (line in Coconut source)
    assert NE.length(ne) == 3 == length(ne) and sum(ne) == 6 and (elem)(2, ne)  #100 (line in Coconut source)
    assert fmap((_coconut_complex_partial(_coconut.operator.mul, {1: 2}, 2, ())), ne) == NonEmpty(2, [4, 6]) and NE.map((_coconut_complex_partial(_coconut.operator.mul, {1: 2}, 2, ())), ne) == NonEmpty(2, [4, 6])  #101 (line in Coconut source)
    assert (_coconut_op_U3e_U3e_U3e_U3d)(ne, (lambda x: NonEmpty(x, [x,]))) == NonEmpty(1, [1, 2, 2, 3, 3])  #102 (line in Coconut source)
    assert (asTypeOf)(pure(1), ne) == NonEmpty(1)  #103 (line in Coconut source)
    assert (_coconut_op_U3c_U3e)(ne, NonEmpty(4)) == NonEmpty(1, [2, 3, 4])  #104 (line in Coconut source)
    assert NE.reverse(ne) == NonEmpty(3, [2, 1]) and NE.sort(NonEmpty(3, [1, 2])) == ne  #105 (line in Coconut source)
    assert NE.sortWith(lambda x: -x, ne) == NonEmpty(3, [2, 1])  #106 (line in Coconut source)
    assert NE.group("aabccc") == [NonEmpty("a", "a"), NonEmpty("b"), NonEmpty("c", "cc")]  #107 (line in Coconut source)
    assert NE.groupAllWith(lambda x: x % 2, [1, 2, 3, 4]) == [NonEmpty(2, [4,]), NonEmpty(1, [3,])]  #108 (line in Coconut source)
    assert traverse(Just, ne) == Just(ne) and sequenceA(NonEmpty([1, 2])) == [NonEmpty(1), NonEmpty(2)]  #109 (line in Coconut source)
    assert NE.zip(ne, NonEmpty("a", "bc")) == NonEmpty((1, "a"), [(2, "b"), (3, "c")])  #110 (line in Coconut source)
    assert NE.zipWith((_coconut.operator.add), ne, ne) == NonEmpty(2, [4, 6]) and NE.unzip(NonEmpty((1, "a"))) == (NonEmpty(1), NonEmpty("a"))  #111 (line in Coconut source)
    assert NE.sconcat(NonEmpty([1,], [[2,], [3,]])) == [1, 2, 3]  #114 (line in Coconut source)
    assert NonEmpty(1) < NonEmpty(1, [0,])  # type: ignore  #115 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_NonEmpty)  #91 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #118 (line in Coconut source)
class _coconut_union_Tree(_coconut.union_base, _coconut.typing.Generic[_coconut_typevar_A_0]):  #118 (line in Coconut source)
    __slots__ = ()  #118 (line in Coconut source)
    if TYPE_CHECKING:  #118 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Type[_coconut_union_Tree[_coconut.typing.Any]], ...]]'  #118 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Tree[_coconut.typing.Any]]]'  #118 (line in Coconut source)
    else:  #118 (line in Coconut source)
        _coconut_union_variants = ('Leaf', 'Node')  #118 (line in Coconut source)

    if TYPE_CHECKING:  #123 (line in Coconut source)
        @_coconut_tco  #123 (line in Coconut source)
        def __fmap__(self: Tree[_coconut_typevar_A_0], func: _coconut.typing.Callable[[T.Any], T.Any]) -> Tree[T.Any]:  # pyright: ignore[reportGeneralTypeIssues]  #123 (line in Coconut source)

            return _coconut.typing.cast(_coconut.typing.Any, ...)  #123 (line in Coconut source)
        def _coconut_case_def_exhaustiveness_check_0_0(self: Tree[_coconut_typevar_A_0], func: _coconut.typing.Callable[[T.Any], T.Any]) -> None:  # pyright: ignore[reportGeneralTypeIssues]  #123 (line in Coconut source)
            if _coconut.isinstance(self, Node):  #123 (line in Coconut source)
                pass  #123 (line in Coconut source)
            elif _coconut.isinstance(self, Leaf):  #123 (line in Coconut source)
                pass  #123 (line in Coconut source)
            else:  #123 (line in Coconut source)
                _coconut.match_must_be_total(self)  #123 (line in Coconut source)

    else:  #123 (line in Coconut source)
        @_coconut_tco  #123 (line in Coconut source)
        @_coconut_mark_as_match  #124 (line in Coconut source)
        def __fmap__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #123 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  #123 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error()  #123 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #123 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #123 (line in Coconut source)
            if TYPE_CHECKING:  #123 (line in Coconut source)
                _coconut_match_args_orig = _coconut_match_args  #123 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #123 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #123 (line in Coconut source)
            if not _coconut_match_check_0:  #125 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #125 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #125 (line in Coconut source)
                if TYPE_CHECKING:  #125 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_sentinel  #125 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_sentinel  #125 (line in Coconut source)
                    _coconut_match_temp_2 = False  # type: _coconut.bool  #125 (line in Coconut source)
                    func = _coconut_sentinel  #125 (line in Coconut source)
                    l = _coconut_sentinel  #125 (line in Coconut source)
                    x = _coconut_sentinel  #125 (line in Coconut source)
                    r = _coconut_sentinel  #125 (line in Coconut source)
                if (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #125 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[0]  #125 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #125 (line in Coconut source)
                    _coconut_match_temp_4 = Node  #125 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_3  #125 (line in Coconut source)
                    if (TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_0, _coconut_match_temp_4)):  #125 (line in Coconut source)
                        _coconut_match_temp_1 = _coconut.getattr(_coconut_match_temp_4, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_4, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_4)  #125 (line in Coconut source)
                        if not _coconut_match_kwargs:  #125 (line in Coconut source)
                            _coconut_match_check_0 = True  #125 (line in Coconut source)
                if _coconut_match_check_0:  #125 (line in Coconut source)
                    _coconut_match_check_0 = False  #125 (line in Coconut source)
                    if not _coconut_match_check_0 and not TYPE_CHECKING:  #125 (line in Coconut source)
                        _coconut_match_set_name_l = _coconut_sentinel  #125 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_sentinel  #125 (line in Coconut source)
                        _coconut_match_set_name_r = _coconut_sentinel  #125 (line in Coconut source)
                        if _coconut_match_temp_1:  #125 (line in Coconut source)
                            if TYPE_CHECKING:  #125 (line in Coconut source)
                                _coconut_match_temp_5 = _coconut_match_temp_0  #125 (line in Coconut source)
                            else:  #125 (line in Coconut source)
                                _coconut_match_temp_5 = _coconut_tuple_getitem(_coconut_match_temp_0, _coconut_all_fields)  #125 (line in Coconut source)
                            if _coconut.len(_coconut_match_temp_5) >= 3:  #125 (line in Coconut source)
                                _coconut_match_set_name_l = _coconut_match_temp_5[0]  #125 (line in Coconut source)
                                _coconut_match_set_name_x = _coconut_match_temp_5[1]  #125 (line in Coconut source)
                                _coconut_match_set_name_r = _coconut_match_temp_5[2]  #125 (line in Coconut source)
                                _coconut_match_temp_6 = (_coconut.len(_coconut_match_temp_5) <= 3 if _coconut.len(_coconut.getattr(_coconut_match_temp_0, "__match_args__")) <= 3 else _coconut.len(_coconut_match_temp_5) <= _coconut.len(_coconut.getattr(_coconut_match_temp_0, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_match_temp_0, "_coconut_data_defaults", {}) and _coconut_match_temp_5[i] == _coconut.getattr(_coconut_match_temp_0, "_coconut_data_defaults", {})[i] for i in _coconut.range(3, _coconut.len(_coconut.getattr(_coconut_match_temp_0, "__match_args__"))))) if _coconut.hasattr(_coconut_match_temp_0, "__match_args__") else _coconut.len(_coconut_match_temp_5) == 3  #125 (line in Coconut source)
                                if _coconut_match_temp_6:  #125 (line in Coconut source)
                                    _coconut_match_check_0 = True  #125 (line in Coconut source)
                        if _coconut_match_check_0:  #125 (line in Coconut source)
                            if _coconut_match_set_name_l is not _coconut_sentinel:  #125 (line in Coconut source)
                                l = _coconut_match_set_name_l  #125 (line in Coconut source)
                            if _coconut_match_set_name_x is not _coconut_sentinel:  #125 (line in Coconut source)
                                x = _coconut_match_set_name_x  #125 (line in Coconut source)
                            if _coconut_match_set_name_r is not _coconut_sentinel:  #125 (line in Coconut source)
                                r = _coconut_match_set_name_r  #125 (line in Coconut source)

                    if not _coconut_match_check_0:  #125 (line in Coconut source)
                        if not _coconut_match_temp_1:  #125 (line in Coconut source)
                            if TYPE_CHECKING:  #125 (line in Coconut source)
                                assert _coconut.isinstance(_coconut_match_temp_0, Node)  #125 (line in Coconut source)
                                _coconut_match_temp_2 = _coconut_self_match(Node, _coconut_match_temp_0)  #125 (line in Coconut source)
                            else:  #125 (line in Coconut source)
                                _coconut_match_temp_2 = _coconut_self_match(Node, _coconut_match_temp_0)  #125 (line in Coconut source)
                            _coconut_match_check_0 = True  #125 (line in Coconut source)
                        if _coconut_match_check_0:  #125 (line in Coconut source)
                            _coconut_match_check_0 = False  #125 (line in Coconut source)
                            if not _coconut_match_check_0 and not TYPE_CHECKING:  #125 (line in Coconut source)
                                if _coconut_match_temp_2:  #125 (line in Coconut source)
                                    raise _coconut.TypeError("too many positional args in class match (pattern requires 3; 'Node' only supports 1)")  #125 (line in Coconut source)
                                    _coconut_match_check_0 = True  #125 (line in Coconut source)

                            if not _coconut_match_check_0:  #125 (line in Coconut source)
                                _coconut_match_set_name_l = _coconut_sentinel  #125 (line in Coconut source)
                                _coconut_match_set_name_x = _coconut_sentinel  #125 (line in Coconut source)
                                _coconut_match_set_name_r = _coconut_sentinel  #125 (line in Coconut source)
                                if not _coconut_match_temp_2:  #125 (line in Coconut source)
                                    _coconut_match_temp_7 = _coconut.getattr(Node, '__match_args__', ())  # type: _coconut.typing.Any  #125 (line in Coconut source)
                                    if _coconut_type(_coconut_match_temp_7) is not _coconut.tuple:  #125 (line in Coconut source)
                                        raise _coconut.TypeError("Node.__match_args__ must be a tuple")  #125 (line in Coconut source)
                                    if _coconut.len(_coconut_match_temp_7) < 3:  #125 (line in Coconut source)
                                        raise _coconut.TypeError("too many positional args in class match (pattern requires 3; 'Node' only supports %s)" % (_coconut.len(_coconut_match_temp_7),))  #125 (line in Coconut source)
                                    _coconut_match_temp_8 = _coconut.getattr(_coconut_match_temp_0, _coconut_match_temp_7[0], _coconut_sentinel)  #125 (line in Coconut source)
                                    _coconut_match_temp_9 = _coconut.getattr(_coconut_match_temp_0, _coconut_match_temp_7[1], _coconut_sentinel)  #125 (line in Coconut source)
                                    _coconut_match_temp_10 = _coconut.getattr(_coconut_match_temp_0, _coconut_match_temp_7[2], _coconut_sentinel)  #125 (line in Coconut source)
                                    if (_coconut_match_temp_8 is not _coconut_sentinel) and (_coconut_match_temp_9 is not _coconut_sentinel) and (_coconut_match_temp_10 is not _coconut_sentinel):  #125 (line in Coconut source)
                                        _coconut_match_set_name_l = _coconut_match_temp_8  #125 (line in Coconut source)
                                        _coconut_match_set_name_x = _coconut_match_temp_9  #125 (line in Coconut source)
                                        _coconut_match_set_name_r = _coconut_match_temp_10  #125 (line in Coconut source)
                                        _coconut_match_check_0 = True  #125 (line in Coconut source)
                                if _coconut_match_check_0:  #125 (line in Coconut source)
                                    if _coconut_match_set_name_l is not _coconut_sentinel:  #125 (line in Coconut source)
                                        l = _coconut_match_set_name_l  #125 (line in Coconut source)
                                    if _coconut_match_set_name_x is not _coconut_sentinel:  #125 (line in Coconut source)
                                        x = _coconut_match_set_name_x  #125 (line in Coconut source)
                                    if _coconut_match_set_name_r is not _coconut_sentinel:  #125 (line in Coconut source)
                                        r = _coconut_match_set_name_r  #125 (line in Coconut source)




                if _coconut_match_check_0:  #125 (line in Coconut source)
                    if _coconut_match_set_name_func is not _coconut_sentinel:  #125 (line in Coconut source)
                        func = _coconut_match_set_name_func  #125 (line in Coconut source)

                if _coconut_match_check_0:  #125 (line in Coconut source)

                        return _coconut_tail_call_of(Node)(fmap(func, l), func(x), fmap(func, r))  #125 (line in Coconut source)

            if not _coconut_match_check_0:  #126 (line in Coconut source)
                if TYPE_CHECKING or ((_coconut_match_args_len == 2)) and (_coconut.isinstance(_coconut_match_args[0], Leaf)):  #126 (line in Coconut source)
                    _coconut_match_kwargs = _coconut_match_kwargs_store  #126 (line in Coconut source)
                    if TYPE_CHECKING:  #126 (line in Coconut source)
                        _coconut_match_args = _coconut_match_args_orig  #126 (line in Coconut source)
                        _coconut_match_temp_11 = _coconut_sentinel  #126 (line in Coconut source)
                        _coconut_match_temp_12 = _coconut_sentinel  #126 (line in Coconut source)
                        _coconut_match_temp_13 = False  # type: _coconut.bool  #126 (line in Coconut source)
                    if _coconut_match_args_len == 2:  #126 (line in Coconut source)
                        _coconut_match_temp_11 = _coconut_match_args[0]  #126 (line in Coconut source)
                        _coconut_match_temp_14 = Leaf  #126 (line in Coconut source)
                        if (TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_11, _coconut_match_temp_14)):  #126 (line in Coconut source)
                            _coconut_match_temp_12 = _coconut.getattr(_coconut_match_temp_14, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_14, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_14)  #126 (line in Coconut source)
                            if not _coconut_match_kwargs:  #126 (line in Coconut source)
                                _coconut_match_check_0 = True  #126 (line in Coconut source)
                    if _coconut_match_check_0:  #126 (line in Coconut source)
                        _coconut_match_check_0 = False  #126 (line in Coconut source)
                        if not _coconut_match_check_0 and not TYPE_CHECKING:  #126 (line in Coconut source)
                            if _coconut_match_temp_12:  #126 (line in Coconut source)
                                _coconut_match_temp_15 = (_coconut_tuple_len(_coconut_match_temp_11) <= 0 if _coconut.len(_coconut.getattr(_coconut_match_temp_11, "__match_args__")) <= 0 else _coconut_tuple_len(_coconut_match_temp_11) <= _coconut.len(_coconut.getattr(_coconut_match_temp_11, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_match_temp_11, "_coconut_data_defaults", {}) and _coconut_tuple_getitem(_coconut_match_temp_11, i) == _coconut.getattr(_coconut_match_temp_11, "_coconut_data_defaults", {})[i] for i in _coconut.range(0, _coconut.len(_coconut.getattr(_coconut_match_temp_11, "__match_args__"))))) if _coconut.hasattr(_coconut_match_temp_11, "__match_args__") else _coconut_tuple_len(_coconut_match_temp_11) == 0  #126 (line in Coconut source)
                                if _coconut_match_temp_15:  #126 (line in Coconut source)
                                    _coconut_match_check_0 = True  #126 (line in Coconut source)

                        if not _coconut_match_check_0:  #126 (line in Coconut source)
                            if not _coconut_match_temp_12:  #126 (line in Coconut source)
                                if TYPE_CHECKING:  #126 (line in Coconut source)
                                    assert _coconut.isinstance(_coconut_match_temp_11, Leaf)  #126 (line in Coconut source)
                                    _coconut_match_temp_13 = _coconut_self_match(Leaf, _coconut_match_temp_11)  #126 (line in Coconut source)
                                else:  #126 (line in Coconut source)
                                    _coconut_match_temp_13 = _coconut_self_match(Leaf, _coconut_match_temp_11)  #126 (line in Coconut source)
                                _coconut_match_check_0 = True  #126 (line in Coconut source)
                            if _coconut_match_check_0:  #126 (line in Coconut source)
                                _coconut_match_check_0 = False  #126 (line in Coconut source)
                                if not _coconut_match_check_0 and not TYPE_CHECKING:  #126 (line in Coconut source)
                                    if _coconut_match_temp_13:  #126 (line in Coconut source)
                                        _coconut_match_check_0 = True  #126 (line in Coconut source)

                                if not _coconut_match_check_0:  #126 (line in Coconut source)
                                    if not _coconut_match_temp_13:  #126 (line in Coconut source)
                                        _coconut_match_check_0 = True  #126 (line in Coconut source)





                if _coconut_match_check_0:  #126 (line in Coconut source)

                        return _coconut_tail_call_of(Leaf)()  #126 (line in Coconut source)


            if _coconut_match_check_0 is False:  #123 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __fmap__:', _coconut_match_args)  #123 (line in Coconut source)




    if TYPE_CHECKING:  #128 (line in Coconut source)
        def __toList__(self: Tree[_coconut_typevar_A_0]) -> _coconut.typing.Iterable[_coconut_typevar_A_0]:  # pyright: ignore[reportGeneralTypeIssues]  #128 (line in Coconut source)

            return _coconut.typing.cast(_coconut.typing.Any, ...)  #128 (line in Coconut source)
        def _coconut_case_def_exhaustiveness_check_0_1(self: Tree[_coconut_typevar_A_0]) -> None:  # pyright: ignore[reportGeneralTypeIssues]  #128 (line in Coconut source)
            if _coconut.isinstance(self, Node):  #128 (line in Coconut source)
                pass  #128 (line in Coconut source)
            elif _coconut.isinstance(self, Leaf):  #128 (line in Coconut source)
                pass  #128 (line in Coconut source)
            else:  #128 (line in Coconut source)
                _coconut.match_must_be_total(self)  #128 (line in Coconut source)

    else:  #128 (line in Coconut source)
        @_coconut_mark_as_match  #128 (line in Coconut source)
        def __toList__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #128 (line in Coconut source)

            _coconut_match_check_1 = False  # type: _coconut.bool  #128 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error()  #128 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #128 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #128 (line in Coconut source)
            if TYPE_CHECKING:  #128 (line in Coconut source)
                _coconut_match_args_orig = _coconut_match_args  #128 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #128 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #128 (line in Coconut source)
            if not _coconut_match_check_1:  #130 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #130 (line in Coconut source)
                if TYPE_CHECKING:  #130 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_sentinel  #130 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_sentinel  #130 (line in Coconut source)
                    _coconut_match_temp_18 = False  # type: _coconut.bool  #130 (line in Coconut source)
                    l = _coconut_sentinel  #130 (line in Coconut source)
                    x = _coconut_sentinel  #130 (line in Coconut source)
                    r = _coconut_sentinel  #130 (line in Coconut source)
                if _coconut_match_args_len == 1:  #130 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_match_args[0]  #130 (line in Coconut source)
                    _coconut_match_temp_19 = Node  #130 (line in Coconut source)
                    if (TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_16, _coconut_match_temp_19)):  #130 (line in Coconut source)
                        _coconut_match_temp_17 = _coconut.getattr(_coconut_match_temp_19, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_19, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_19)  #130 (line in Coconut source)
                        if not _coconut_match_kwargs:  #130 (line in Coconut source)
                            _coconut_match_check_1 = True  #130 (line in Coconut source)
                if _coconut_match_check_1:  #130 (line in Coconut source)
                    _coconut_match_check_1 = False  #130 (line in Coconut source)
                    if not _coconut_match_check_1 and not TYPE_CHECKING:  #130 (line in Coconut source)
                        _coconut_match_set_name_l = _coconut_sentinel  #130 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_sentinel  #130 (line in Coconut source)
                        _coconut_match_set_name_r = _coconut_sentinel  #130 (line in Coconut source)
                        if _coconut_match_temp_17:  #130 (line in Coconut source)
                            if TYPE_CHECKING:  #130 (line in Coconut source)
                                _coconut_match_temp_20 = _coconut_match_temp_16  #130 (line in Coconut source)
                            else:  #130 (line in Coconut source)
                                _coconut_match_temp_20 = _coconut_tuple_getitem(_coconut_match_temp_16, _coconut_all_fields)  #130 (line in Coconut source)
                            if _coconut.len(_coconut_match_temp_20) >= 3:  #130 (line in Coconut source)
                                _coconut_match_set_name_l = _coconut_match_temp_20[0]  #130 (line in Coconut source)
                                _coconut_match_set_name_x = _coconut_match_temp_20[1]  #130 (line in Coconut source)
                                _coconut_match_set_name_r = _coconut_match_temp_20[2]  #130 (line in Coconut source)
                                _coconut_match_temp_21 = (_coconut.len(_coconut_match_temp_20) <= 3 if _coconut.len(_coconut.getattr(_coconut_match_temp_16, "__match_args__")) <= 3 else _coconut.len(_coconut_match_temp_20) <= _coconut.len(_coconut.getattr(_coconut_match_temp_16, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_match_temp_16, "_coconut_data_defaults", {}) and _coconut_match_temp_20[i] == _coconut.getattr(_coconut_match_temp_16, "_coconut_data_defaults", {})[i] for i in _coconut.range(3, _coconut.len(_coconut.getattr(_coconut_match_temp_16, "__match_args__"))))) if _coconut.hasattr(_coconut_match_temp_16, "__match_args__") else _coconut.len(_coconut_match_temp_20) == 3  #130 (line in Coconut source)
                                if _coconut_match_temp_21:  #130 (line in Coconut source)
                                    _coconut_match_check_1 = True  #130 (line in Coconut source)
                        if _coconut_match_check_1:  #130 (line in Coconut source)
                            if _coconut_match_set_name_l is not _coconut_sentinel:  #130 (line in Coconut source)
                                l = _coconut_match_set_name_l  #130 (line in Coconut source)
                            if _coconut_match_set_name_x is not _coconut_sentinel:  #130 (line in Coconut source)
                                x = _coconut_match_set_name_x  #130 (line in Coconut source)
                            if _coconut_match_set_name_r is not _coconut_sentinel:  #130 (line in Coconut source)
                                r = _coconut_match_set_name_r  #130 (line in Coconut source)

                    if not _coconut_match_check_1:  #130 (line in Coconut source)
                        if not _coconut_match_temp_17:  #130 (line in Coconut source)
                            if TYPE_CHECKING:  #130 (line in Coconut source)
                                assert _coconut.isinstance(_coconut_match_temp_16, Node)  #130 (line in Coconut source)
                                _coconut_match_temp_18 = _coconut_self_match(Node, _coconut_match_temp_16)  #130 (line in Coconut source)
                            else:  #130 (line in Coconut source)
                                _coconut_match_temp_18 = _coconut_self_match(Node, _coconut_match_temp_16)  #130 (line in Coconut source)
                            _coconut_match_check_1 = True  #130 (line in Coconut source)
                        if _coconut_match_check_1:  #130 (line in Coconut source)
                            _coconut_match_check_1 = False  #130 (line in Coconut source)
                            if not _coconut_match_check_1 and not TYPE_CHECKING:  #130 (line in Coconut source)
                                if _coconut_match_temp_18:  #130 (line in Coconut source)
                                    raise _coconut.TypeError("too many positional args in class match (pattern requires 3; 'Node' only supports 1)")  #130 (line in Coconut source)
                                    _coconut_match_check_1 = True  #130 (line in Coconut source)

                            if not _coconut_match_check_1:  #130 (line in Coconut source)
                                _coconut_match_set_name_l = _coconut_sentinel  #130 (line in Coconut source)
                                _coconut_match_set_name_x = _coconut_sentinel  #130 (line in Coconut source)
                                _coconut_match_set_name_r = _coconut_sentinel  #130 (line in Coconut source)
                                if not _coconut_match_temp_18:  #130 (line in Coconut source)
                                    _coconut_match_temp_22 = _coconut.getattr(Node, '__match_args__', ())  # type: _coconut.typing.Any  #130 (line in Coconut source)
                                    if _coconut_type(_coconut_match_temp_22) is not _coconut.tuple:  #130 (line in Coconut source)
                                        raise _coconut.TypeError("Node.__match_args__ must be a tuple")  #130 (line in Coconut source)
                                    if _coconut.len(_coconut_match_temp_22) < 3:  #130 (line in Coconut source)
                                        raise _coconut.TypeError("too many positional args in class match (pattern requires 3; 'Node' only supports %s)" % (_coconut.len(_coconut_match_temp_22),))  #130 (line in Coconut source)
                                    _coconut_match_temp_23 = _coconut.getattr(_coconut_match_temp_16, _coconut_match_temp_22[0], _coconut_sentinel)  #130 (line in Coconut source)
                                    _coconut_match_temp_24 = _coconut.getattr(_coconut_match_temp_16, _coconut_match_temp_22[1], _coconut_sentinel)  #130 (line in Coconut source)
                                    _coconut_match_temp_25 = _coconut.getattr(_coconut_match_temp_16, _coconut_match_temp_22[2], _coconut_sentinel)  #130 (line in Coconut source)
                                    if (_coconut_match_temp_23 is not _coconut_sentinel) and (_coconut_match_temp_24 is not _coconut_sentinel) and (_coconut_match_temp_25 is not _coconut_sentinel):  #130 (line in Coconut source)
                                        _coconut_match_set_name_l = _coconut_match_temp_23  #130 (line in Coconut source)
                                        _coconut_match_set_name_x = _coconut_match_temp_24  #130 (line in Coconut source)
                                        _coconut_match_set_name_r = _coconut_match_temp_25  #130 (line in Coconut source)
                                        _coconut_match_check_1 = True  #130 (line in Coconut source)
                                if _coconut_match_check_1:  #130 (line in Coconut source)
                                    if _coconut_match_set_name_l is not _coconut_sentinel:  #130 (line in Coconut source)
                                        l = _coconut_match_set_name_l  #130 (line in Coconut source)
                                    if _coconut_match_set_name_x is not _coconut_sentinel:  #130 (line in Coconut source)
                                        x = _coconut_match_set_name_x  #130 (line in Coconut source)
                                    if _coconut_match_set_name_r is not _coconut_sentinel:  #130 (line in Coconut source)
                                        r = _coconut_match_set_name_r  #130 (line in Coconut source)





                if _coconut_match_check_1:  #130 (line in Coconut source)

                        return _coconut_flatten(_coconut_reiterable(_coconut_func() for _coconut_func in (lambda: toList(l), lambda: (x,), lambda: toList(r))))  #130 (line in Coconut source)

            if not _coconut_match_check_1:  #131 (line in Coconut source)
                if TYPE_CHECKING or ((_coconut_match_args_len == 1)) and (_coconut.isinstance(_coconut_match_args[0], Leaf)):  #131 (line in Coconut source)
                    _coconut_match_kwargs = _coconut_match_kwargs_store  #131 (line in Coconut source)
                    if TYPE_CHECKING:  #131 (line in Coconut source)
                        _coconut_match_args = _coconut_match_args_orig  #131 (line in Coconut source)
                        _coconut_match_temp_26 = _coconut_sentinel  #131 (line in Coconut source)
                        _coconut_match_temp_27 = _coconut_sentinel  #131 (line in Coconut source)
                        _coconut_match_temp_28 = False  # type: _coconut.bool  #131 (line in Coconut source)
                    if _coconut_match_args_len == 1:  #131 (line in Coconut source)
                        _coconut_match_temp_26 = _coconut_match_args[0]  #131 (line in Coconut source)
                        _coconut_match_temp_29 = Leaf  #131 (line in Coconut source)
                        if (TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_26, _coconut_match_temp_29)):  #131 (line in Coconut source)
                            _coconut_match_temp_27 = _coconut.getattr(_coconut_match_temp_29, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_29, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_29)  #131 (line in Coconut source)
                            if not _coconut_match_kwargs:  #131 (line in Coconut source)
                                _coconut_match_check_1 = True  #131 (line in Coconut source)
                    if _coconut_match_check_1:  #131 (line in Coconut source)
                        _coconut_match_check_1 = False  #131 (line in Coconut source)
                        if not _coconut_match_check_1 and not TYPE_CHECKING:  #131 (line in Coconut source)
                            if _coconut_match_temp_27:  #131 (line in Coconut source)
                                _coconut_match_temp_30 = (_coconut_tuple_len(_coconut_match_temp_26) <= 0 if _coconut.len(_coconut.getattr(_coconut_match_temp_26, "__match_args__")) <= 0 else _coconut_tuple_len(_coconut_match_temp_26) <= _coconut.len(_coconut.getattr(_coconut_match_temp_26, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_match_temp_26, "_coconut_data_defaults", {}) and _coconut_tuple_getitem(_coconut_match_temp_26, i) == _coconut.getattr(_coconut_match_temp_26, "_coconut_data_defaults", {})[i] for i in _coconut.range(0, _coconut.len(_coconut.getattr(_coconut_match_temp_26, "__match_args__"))))) if _coconut.hasattr(_coconut_match_temp_26, "__match_args__") else _coconut_tuple_len(_coconut_match_temp_26) == 0  #131 (line in Coconut source)
                                if _coconut_match_temp_30:  #131 (line in Coconut source)
                                    _coconut_match_check_1 = True  #131 (line in Coconut source)

                        if not _coconut_match_check_1:  #131 (line in Coconut source)
                            if not _coconut_match_temp_27:  #131 (line in Coconut source)
                                if TYPE_CHECKING:  #131 (line in Coconut source)
                                    assert _coconut.isinstance(_coconut_match_temp_26, Leaf)  #131 (line in Coconut source)
                                    _coconut_match_temp_28 = _coconut_self_match(Leaf, _coconut_match_temp_26)  #131 (line in Coconut source)
                                else:  #131 (line in Coconut source)
                                    _coconut_match_temp_28 = _coconut_self_match(Leaf, _coconut_match_temp_26)  #131 (line in Coconut source)
                                _coconut_match_check_1 = True  #131 (line in Coconut source)
                            if _coconut_match_check_1:  #131 (line in Coconut source)
                                _coconut_match_check_1 = False  #131 (line in Coconut source)
                                if not _coconut_match_check_1 and not TYPE_CHECKING:  #131 (line in Coconut source)
                                    if _coconut_match_temp_28:  #131 (line in Coconut source)
                                        _coconut_match_check_1 = True  #131 (line in Coconut source)

                                if not _coconut_match_check_1:  #131 (line in Coconut source)
                                    if not _coconut_match_temp_28:  #131 (line in Coconut source)
                                        _coconut_match_check_1 = True  #131 (line in Coconut source)





                if _coconut_match_check_1:  #131 (line in Coconut source)

                        return ()  #131 (line in Coconut source)



            if _coconut_match_check_1 is False:  #128 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __toList__:', _coconut_match_args)  #128 (line in Coconut source)




_coconut_union_Tree.__name__ = _coconut_union_Tree.__qualname__ = _coconut_py_str('Tree')  #118 (line in Coconut source)
class Leaf(_coconut_union_Tree[_coconut_typevar_A_0], _coconut.collections.namedtuple("Leaf", ()), _coconut.union_variant):  #119 (line in Coconut source)
    __slots__ = ()  #119 (line in Coconut source)
    _coconut_is_data = True  #119 (line in Coconut source)
    __match_args__ = ()  #119 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #119 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #119 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #119 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #119 (line in Coconut source)
    def __eq__(self, other):  #119 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #119 (line in Coconut source)
    def __hash__(self):  #119 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #119 (line in Coconut source)
    if not TYPE_CHECKING:  #119 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #119 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #119 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #119 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #119 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #119 (line in Coconut source)

if TYPE_CHECKING:  #120 (line in Coconut source)
    class _coconut_data_fields_Node(_coconut.typing.Tuple['Tree[_coconut_typevar_A_0]', '_coconut_typevar_A_0', 'Tree[_coconut_typevar_A_0]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #120 (line in Coconut source)
        __match_args__ = ('left', 'value', 'right')  #120 (line in Coconut source)
        def __new__(cls, left: 'Tree[_coconut_typevar_A_0]', value: '_coconut_typevar_A_0', right: 'Tree[_coconut_typevar_A_0]'):  #120 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #120 (line in Coconut source)
        @_coconut.property  #120 (line in Coconut source)
        def left(self) -> 'Tree[_coconut_typevar_A_0]':  #120 (line in Coconut source)
            raise _coconut.NotImplementedError()  #120 (line in Coconut source)
        @_coconut.property  #120 (line in Coconut source)
        def value(self) -> '_coconut_typevar_A_0':  #120 (line in Coconut source)
            raise _coconut.NotImplementedError()  #120 (line in Coconut source)
        @_coconut.property  #120 (line in Coconut source)
        def right(self) -> 'Tree[_coconut_typevar_A_0]':  #120 (line in Coconut source)
            raise _coconut.NotImplementedError()  #120 (line in Coconut source)
else:  #120 (line in Coconut source)
    class _coconut_data_fields_Node(_coconut.typing.NamedTuple("Node", [("left", 'Tree[_coconut_typevar_A_0]'), ("value", '_coconut_typevar_A_0'), ("right", 'Tree[_coconut_typevar_A_0]')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #120 (line in Coconut source)
        __slots__ = ()  #120 (line in Coconut source)
class Node(_coconut_union_Tree[_coconut_typevar_A_0], _coconut_data_fields_Node[_coconut_typevar_A_0], _coconut.union_variant):  #120 (line in Coconut source)
    __slots__ = ()  #120 (line in Coconut source)
    _coconut_is_data = True  #120 (line in Coconut source)
    __match_args__ = ('left', 'value', 'right')  #120 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #120 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #120 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #120 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #120 (line in Coconut source)
    def __eq__(self, other):  #120 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #120 (line in Coconut source)
    def __hash__(self):  #120 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #120 (line in Coconut source)
    if not TYPE_CHECKING:  #120 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #120 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #120 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #120 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #120 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (left, value, right,) = _coconut.data_field_getters(3)  #120 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #120 (line in Coconut source)


if TYPE_CHECKING:  #118 (line in Coconut source)
    Tree = _coconut.typing.Union[Leaf[_coconut_typevar_A_0], Node[_coconut_typevar_A_0]]  #118 (line in Coconut source)
else:  #118 (line in Coconut source)
    _coconut_union_Tree.__union_variants__ = (Leaf, Node)  #118 (line in Coconut source)
    _coconut_union_Tree.__union__ = _coconut_union_Tree  #118 (line in Coconut source)
    Tree = _coconut_union_Tree  #118 (line in Coconut source)

deriving(Ord, Read)(Tree)  #134 (line in Coconut source)


def test_README(capsys: T.Any) -> None:  #137 (line in Coconut source)
    safe_div = lambda x, y: nothing if y == 0 else Just(x / y)  #138 (line in Coconut source)
    assert (_coconut_op_U3e_U3e_U3e_U3d)(Just(10), _coconut_complex_partial(safe_div, {1: 2}, 2, ())) == Just(5.0)  #139 (line in Coconut source)
    assert (_coconut_op_U3c_U24_U3e)((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())), Right(1)) == Right(2)  #140 (line in Coconut source)
    assert traverse(lambda x: safe_div(1, x), [1, 2, 0]) == nothing  #141 (line in Coconut source)
    assert show(Just([Left(-1), Right("a")])) == 'Just [Left (-1),Right "a"]'  #142 (line in Coconut source)
    assert read("Just (-1)") == Just(-1)  #143 (line in Coconut source)

    @do  #145 (line in Coconut source)
    def fresh_names(prefix: str) -> T.Generator[T.Any, T.Any, str]:  #146 (line in Coconut source)
        n = yield get  #147 (line in Coconut source)
        yield put(n + 1)  #148 (line in Coconut source)
        return prefix + show(n)  #149 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(fresh_names, None, {"str": lambda: str, "T": lambda: T})  #145 (line in Coconut source)


    assert evalState(mapM(fresh_names, "xyz"), 0) == ["x0", "y1", "z2"]  #151 (line in Coconut source)

    main = mapM_(lambda i: printf("%d squared is %3d\n", i, i * i), range(1, 4))  #153 (line in Coconut source)
    unIO(main)  #154 (line in Coconut source)
    assert capsys.readouterr().out == "1 squared is   1\n2 squared is   4\n3 squared is   9\n"  #155 (line in Coconut source)

    t = Node(Leaf(), 1, Node(Leaf(), 2, Leaf()))  #157 (line in Coconut source)
    assert sum(fmap((_coconut_complex_partial(_coconut.operator.mul, {1: 10}, 2, ())), t)) == 30  #158 (line in Coconut source)
    assert show(t) == "Node Leaf 1 (Node Leaf 2 Leaf)"  #159 (line in Coconut source)
    assert read(show(t)) == t  #160 (line in Coconut source)
    assert Leaf() < t  #161 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_README)  #137 (line in Coconut source)
