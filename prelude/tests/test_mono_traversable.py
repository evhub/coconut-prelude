#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x851df8c0

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../prelude-source/tests/test_mono_traversable.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Tests for Data.MonoTraversable, Data.Sequences, Data.NonNull, and
Data.Containers: mostly those of Haskell's package.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev142', '39', True)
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



if TYPE_CHECKING:  #6 (line in Coconut source)
    import typing as T  #6 (line in Coconut source)
else:  #6 (line in Coconut source)
    try:  #6 (line in Coconut source)
        T = _coconut.typing  #6 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #6 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #6 (line in Coconut source)
from itertools import count as count_from  #7 (line in Coconut source)

import pytest  #9 (line in Coconut source)

from prelude import Just  #11 (line in Coconut source)
from prelude import Nothing  #11 (line in Coconut source)
from prelude import bind  #11 (line in Coconut source)
from prelude import read  #11 (line in Coconut source)
from prelude import show  #11 (line in Coconut source)
from prelude import unIO  #11 (line in Coconut source)
from prelude import _coconut_op_U3c_U3e  #11 (line in Coconut source)
from prelude.base.types import compare  #12 (line in Coconut source)
from prelude.base.types import EQ  #12 (line in Coconut source)
from prelude.base.types import GT  #12 (line in Coconut source)
from prelude.base.types import LT  #12 (line in Coconut source)
from prelude.Control.Foldl import purely  #13 (line in Coconut source)
import prelude.Control.Foldl as Foldl  #14 (line in Coconut source)
from prelude.Control.Monad.Trans.Writer import execWriter  #15 (line in Coconut source)
from prelude.Control.Monad.Trans.Writer import tell  #15 (line in Coconut source)
import prelude.Data.Containers as C  #16 (line in Coconut source)
from prelude.Data.IORef import modifyIORef  #17 (line in Coconut source)
from prelude.Data.IORef import newIORef  #17 (line in Coconut source)
from prelude.Data.IORef import readIORef  #17 (line in Coconut source)
from prelude.Data.List.NonEmpty import NonEmpty  #18 (line in Coconut source)
from prelude.Data.Maybe import fromJust  #19 (line in Coconut source)
from prelude.Data.Maybe import isJust  #19 (line in Coconut source)
_coconut_star_import_0 = _coconut_star_import(_coconut.globals(), "prelude.Data.MonoTraversable")  # NOQA (all of it is tested)  #20 (line in Coconut source)
from prelude.Data.MonoTraversable import *  # NOQA (all of it is tested)  #20 (line in Coconut source)
_coconut_star_import_0.finish()  # NOQA (all of it is tested)  #20 (line in Coconut source)
import prelude.Data.NonNull as NN  #21 (line in Coconut source)
import prelude.Data.Sequence as Seq  #22 (line in Coconut source)
import prelude.Data.Sequences as S  #23 (line in Coconut source)
from prelude.Data.Semigroup import Max  #24 (line in Coconut source)
import prelude.Data.Vector as V  #25 (line in Coconut source)
from prelude.tests.helpers import raised  #26 (line in Coconut source)
from prelude.Test.QuickCheck import assertProperty  #27 (line in Coconut source)


# each kind of sequence: what makes one, and its elements from small ints
@_coconut_tco  #31 (line in Coconut source)
def _coconut_lambda_0(n: int):  #31 (line in Coconut source)
    return _coconut_tail_call_of(chr)(97 + n % 26)  #31 (line in Coconut source)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_0)  #31 (line in Coconut source)



letter = _coconut_lambda_0  #31 (line in Coconut source)

KINDS: T.Any = [  #33 (line in Coconut source)
    ("list", list, lambda x: x),  #34 (line in Coconut source)
    ("str", str, letter),  #35 (line in Coconut source)
    ("bytes", bytes, (_coconut_complex_partial(_coconut.operator.mod, {1: 256}, 2, ()))),  #36 (line in Coconut source)
    ("tuple", tuple, lambda x: x),  #37 (line in Coconut source)
    ("Seq", Seq.Seq, lambda x: x),  #38 (line in Coconut source)
    ("Vector", V.Vector, lambda x: x)]  #39 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #33 (line in Coconut source)
kinds = pytest.mark.parametrize("tp, element", [  #41 (line in Coconut source)
    pytest.param(tp, element, id=name) for name, tp, element in KINDS])  #42 (line in Coconut source)


@_coconut_tco  #46 (line in Coconut source)
def made(tp: T.Any, element: T.Any, xs: _coconut.typing.Sequence[int]) -> T.Any:  #46 (line in Coconut source)
    return _coconut_tail_call_of(S.fromList)(tp, map(element, xs))  #47 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(made)  #46 (line in Coconut source)


def test_folds() -> None:  #50 (line in Coconut source)
    assert onull([]) and not onull([(),]) and onull("") and not onull(b"foo")  #51 (line in Coconut source)
    assert osum(b"\x01\x02\x03") == 6 and oproduct(range(1, 6)) == 120  #52 (line in Coconut source)
    assert olength("hello") == 5 and olength64(NonEmpty(1, [2,])) == 2  #53 (line in Coconut source)
    assert omap((_coconut_complex_partial(_coconut.operator.xor, {1: 32}, 2, ())), b"abc") == b"ABC" and omap(str.upper, "abc") == "ABC"  #54 (line in Coconut source)
    assert replaceElem(1, 9, (1, 2, 1)) == (9, 2, 9)  #55 (line in Coconut source)
    assert oconcatMap(lambda x: [x, x], "ab") == [*"aabb",]  #56 (line in Coconut source)
    assert [ocompareLength([(),] * 3, n) for n in (2, 3, 4, -1)] == [  #57 (line in Coconut source)
        GT(), EQ(), LT(), GT()]  #58 (line in Coconut source)
    assert ocompareLength(count_from(), 5) == GT()  #60 (line in Coconut source)
    assert oall(str.isdigit, "2027") and not oany((_coconut_complex_partial(_coconut.operator.gt, {1: 127}, 2, ())), b"2027")  #61 (line in Coconut source)
    assert oelem("a", {"x": "a"}) and onotElem("x", {"x": "a"})  #62 (line in Coconut source)
    assert oand([True, True]) and not oor([False,])  #63 (line in Coconut source)
    assert ofoldr(lambda x, acc: [x, *acc], [], "abc") == [*"abc",]  #64 (line in Coconut source)
    assert ofoldl_((_coconut_minus), 10, b"\x01\x02") == 7  #65 (line in Coconut source)
    assert ofold(["a", "b"]) == "ab" == oconcat(("a", "b"))  #66 (line in Coconut source)
    assert ofoldMap(lambda x: [x,], "ab") == ["a", "b"]  #67 (line in Coconut source)
    assert otoList(_coconut.frozenset([3])) == [3,]  #68 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_folds)  #50 (line in Coconut source)


def test_empty_containers() -> None:  #71 (line in Coconut source)
    assert headEx((n for n in count_from() if n % 2)) == 1  #72 (line in Coconut source)
    assert (  #73 (line in Coconut source)
        headEx(Seq.fromList([1, 2, 3])) == 1 and headMay(Seq.fromList([])) == Nothing())  #74 (line in Coconut source)
    assert (lastEx("abc"), lastMay(b""), lastMay("z")) == ("c", Nothing(), Just("z"))  #76 (line in Coconut source)
    assert (maximumEx("hello"), minimumEx(b"hello")) == ("o", 101)  #77 (line in Coconut source)
    assert (maximumMay([]), minimumMay([2, 1])) == (Nothing(), Just(1))  #78 (line in Coconut source)
    # like Haskell's, the last of the greatest, and the first of the least
    by_first = lambda x, y: compare(x[0], y[0])  #80 (line in Coconut source)
    pairs = [(1, "a"), (1, "b")]  #81 (line in Coconut source)
    assert maximumByEx(by_first, pairs) == (1, "b") == fromJust(  #82 (line in Coconut source)
        maximumByMay(by_first, pairs))  #83 (line in Coconut source)
    assert minimumByEx(by_first, pairs) == (1, "a") == fromJust(  #85 (line in Coconut source)
        minimumByMay(by_first, pairs))  #86 (line in Coconut source)
    assert ofoldr1Ex((_coconut_minus), [10, 3, 2]) == 9 and ofoldl1Ex_((_coconut_minus), [10, 3, 2]) == 5  #88 (line in Coconut source)
    assert ofoldMap1Ex(Max, b"abc") == Max(99)  #89 (line in Coconut source)
    assert "headEx: empty container" in str(raised(lambda: headEx("")))  #90 (line in Coconut source)
    assert "ofoldr1Ex: empty container" in str(raised(lambda: ofoldr1Ex((_coconut.operator.add), [])))  #91 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_empty_containers)  #71 (line in Coconut source)


def test_effects() -> None:  #94 (line in Coconut source)
    seen: T.Any = unIO(newIORef([]))  #95 (line in Coconut source)
    @_coconut_tco  #96 (line in Coconut source)
    def _coconut_lambda_1(x):  #96 (line in Coconut source)
        return _coconut_tail_call_of(modifyIORef)(seen, lambda xs: [*xs, x])  #96 (line in Coconut source)

    note = _coconut_lambda_1  #96 (line in Coconut source)
    unIO(omapM_(note, b"ab"))  #97 (line in Coconut source)
    unIO(oforM_("c", note))  #98 (line in Coconut source)
    unIO(osequence_([note(1), note(2)]))  #99 (line in Coconut source)
    assert unIO(readIORef(seen)) == [97, 98, "c", 1, 2]  #100 (line in Coconut source)
    assert execWriter(otraverse_(lambda x: tell([x,]), "abc")) == [*"abc",]  #101 (line in Coconut source)
    assert otraverse(lambda c: Just(c) if c.isalpha() else Nothing(), "abc") == Just("abc")  #102 (line in Coconut source)
    assert omapM(lambda c: Just(c) if c.isalpha() else Nothing(), "a1") == Nothing()  #103 (line in Coconut source)
    assert ofor(b"ab", lambda n: Just(n + 1)) == Just(b"bc") == oforM(b"ab", lambda n: Just(n + 1))  #104 (line in Coconut source)
    half = lambda acc, x: Just(acc + x // 2) if x % 2 == 0 else Nothing()  #105 (line in Coconut source)
    assert ofoldlM(half, 0, b"\x02\x04") == Just(3) == ofoldM(half, 0, [6,])  #106 (line in Coconut source)
    assert ofoldMUnwrap(half, Just(1), lambda x: Just([x,]), [4, 2]) == Just([4,])  #107 (line in Coconut source)
    assert purely(ofoldlUnwrap, Foldl.length)(b"abc") == 3  #108 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_effects)  #94 (line in Coconut source)


def test_points_and_comonads() -> None:  #111 (line in Coconut source)
    assert (opoint(str, "a"), opoint(bytes, 97), opoint(T.List[int], 1)) == (  #112 (line in Coconut source)
        "a", b"a", [1,])  #113 (line in Coconut source)
    assert (opoint(NonEmpty, 1), opoint(Just, 1)) == (NonEmpty(1, []), Just(1))  #115 (line in Coconut source)
    assert opoint(NN.NonNull[str], "a") == NN.impureNonNull("a")  #116 (line in Coconut source)
    word = NN.impureNonNull("abc")  #117 (line in Coconut source)
    assert oextract(word) == "a" == oextract("abc")  #118 (line in Coconut source)
    assert oextend(NN.last, word) == NN.impureNonNull("ccc")  #119 (line in Coconut source)
    assert oextend(_coconut_base_compose(NN.toNullable, (_coconut.operator.itemgetter((_coconut.slice(None, 1))), 0, False), (str.upper, 0, False)), word).toNullable == "ABC"  #120 (line in Coconut source)
    assert ointercalate(", ", ["a", "b"]) == "a, b" and ointercalate([0,], [[1,], [2,]]) == [  #121 (line in Coconut source)
        1, 0, 2]  #122 (line in Coconut source)
    assert ointercalate(b"-", (b"a", b"b")) == b"a-b"  #124 (line in Coconut source)
    assert ointercalate([0,], []) == [] and ointercalate((1,), [(2,), (3,)]) == (2, 1, 3)  #125 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_points_and_comonads)  #111 (line in Coconut source)


@kinds  #128 (line in Coconut source)
@_coconut_lazy_annotated  #129 (line in Coconut source)
def test_parts_of_sequences(tp: T.Any, element: T.Any) -> None:  #129 (line in Coconut source)
    @_coconut_tco  #130 (line in Coconut source)
    def _coconut_lambda_2(xs):  #130 (line in Coconut source)
        return _coconut_tail_call_of(made)(tp, element, xs)  #130 (line in Coconut source)

    make = _coconut_lambda_2  #130 (line in Coconut source)
    a, b, c = [element(n) for n in (1, 2, 3)]  #131 (line in Coconut source)
    xs = make([1, 2, 3])  #132 (line in Coconut source)
    empty = make([])  #133 (line in Coconut source)
    assert otoList(xs) == [a, b, c] and type(xs) is type(make([1,])) is type(empty)  #134 (line in Coconut source)
    assert (S.take(2, xs), S.drop(2, xs), S.dropEnd(2, xs)) == (  #135 (line in Coconut source)
        make([1, 2]), make([3,]), make([1,]))  #136 (line in Coconut source)
    assert (S.take(-1, xs), S.drop(-1, xs), S.take(9, xs)) == (empty, xs, xs)  #138 (line in Coconut source)
    assert S.splitAt(1, xs) == (make([1,]), make([2, 3]))  #139 (line in Coconut source)
    assert S.break_((_coconut_complex_partial(_coconut.operator.eq, {1: b}, 2, ())), xs) == (make([1,]), make([2, 3]))  #140 (line in Coconut source)
    assert S.span((_coconut_complex_partial(_coconut.operator.eq, {1: a}, 2, ())), xs) == (make([1,]), make([2, 3]))  #141 (line in Coconut source)
    assert S.takeWhile((_coconut_complex_partial(_coconut.operator.ne, {1: c}, 2, ())), xs) == make([1, 2]) and S.dropWhile((_coconut_complex_partial(_coconut.operator.ne, {1: c}, 2, ())), xs) == make(  #142 (line in Coconut source)
        [3,])  #143 (line in Coconut source)
    assert S.partition((_coconut_complex_partial(_coconut.operator.eq, {1: b}, 2, ())), xs) == (make([2,]), make([1, 3]))  #145 (line in Coconut source)
    assert S.filter((_coconut_complex_partial(_coconut.operator.ne, {1: b}, 2, ())), xs) == make([1, 3]) == S.delete(b, xs)  #146 (line in Coconut source)
    assert type(S.filter(const(False), xs)) is type(xs)  #147 (line in Coconut source)
    assert S.uncons(xs) == Just((a, make([2, 3]))) and S.uncons(empty) == Nothing()  #148 (line in Coconut source)
    assert S.unsnoc(xs) == Just((make([1, 2]), c)) and S.unsnoc(empty) == Nothing()  #149 (line in Coconut source)
    assert (S.tailEx(xs), S.initEx(xs)) == (make([2, 3]), make([1, 2]))  #150 (line in Coconut source)
    assert (S.tailMay(empty), S.initMay(xs)) == (Nothing(), Just(make([1, 2])))  #151 (line in Coconut source)
    assert (S.tailDef(empty), S.initDef(empty)) == (empty, empty)  #152 (line in Coconut source)
    assert "tailEx: empty" in str(raised(lambda: S.tailEx(empty)))  #153 (line in Coconut source)
    assert [S.index(xs, n) for n in (-1, 0, 2, 3)] == [  #154 (line in Coconut source)
        Nothing(),  #155 (line in Coconut source)
        Just(a),  #156 (line in Coconut source)
        Just(c),  #157 (line in Coconut source)
        Nothing()]  #158 (line in Coconut source)
    assert S.indexEx(xs, 1) == b and "indexEx" in str(raised(lambda: S.indexEx(xs, 3)))  #160 (line in Coconut source)
    assert S.find((_coconut_complex_partial(_coconut.operator.ne, {1: a}, 2, ())), xs) == Just(b) and S.lengthIndex(xs) == 3  #161 (line in Coconut source)
    assert S.inits(make([1, 2])) == [empty, make([1,]), make([1, 2])] and S.inits(empty) == [  #162 (line in Coconut source)
        empty,]  #163 (line in Coconut source)
    assert S.tails(make([1, 2])) == [make([1, 2]), make([2,]), empty]  #165 (line in Coconut source)
    assert S.initTails(make([1,])) == [(empty, make([1,])), (make([1,]), empty)]  #166 (line in Coconut source)
    assert S.subsequences(make([1, 2])) == [empty, make([1,]), make([2,]), make([1, 2])]  #167 (line in Coconut source)
    assert S.permutations(make([1, 2])) == [make([1, 2]), make([2, 1])]  #168 (line in Coconut source)



@kinds  #171 (line in Coconut source)
@_coconut_lazy_annotated  #172 (line in Coconut source)
def test_making_sequences(tp: T.Any, element: T.Any) -> None:  #172 (line in Coconut source)
    @_coconut_tco  #173 (line in Coconut source)
    def _coconut_lambda_3(xs):  #173 (line in Coconut source)
        return _coconut_tail_call_of(made)(tp, element, xs)  #173 (line in Coconut source)

    make = _coconut_lambda_3  #173 (line in Coconut source)
    a, b = element(1), element(2)  #174 (line in Coconut source)
    xs = make([2, 1, 2])  #175 (line in Coconut source)
    assert S.cons(a, xs) == make([1, 2, 1, 2]) and S.snoc(xs, a) == make([2, 1, 2, 1])  #176 (line in Coconut source)
    assert S.reverse(make([1, 2])) == make([2, 1])  #177 (line in Coconut source)
    assert S.intersperse(a, make([2, 2])) == make([2, 1, 2])  #178 (line in Coconut source)
    assert S.sort(xs) == make([1, 2, 2]) == S.sortOn(lambda x: x, xs)  #179 (line in Coconut source)
    assert S.sortBy(flip(compare), xs) == make([2, 2, 1])  #180 (line in Coconut source)
    assert S.replicate(tp, 2, a) == make([1, 1]) and S.singleton(tp, a) == make([1,])  #181 (line in Coconut source)
    assert S.replicateM(tp, 2, Just(a)) == Just(make([1, 1]))  #182 (line in Coconut source)
    assert S.filterM(lambda x: Just(x == a), xs) == Just(make([1,]))  #183 (line in Coconut source)
    assert S.repack(tp, (a, b)) == make([1, 2]) == S.pack(tp, [a, b])  #184 (line in Coconut source)
    assert S.unpack(xs) == [b, a, b]  #185 (line in Coconut source)
    assert S.group(make([1, 1, 2])) == [make([1, 1]), make([2,])]  #186 (line in Coconut source)
    assert S.groupAll(xs) == [make([2, 2]), make([1,])]  #187 (line in Coconut source)
    assert S.groupBy((_coconut.operator.le), make([1, 2, 1])) == [make([1, 2, 1]),]  #188 (line in Coconut source)
    assert S.stripPrefix(make([2,]), xs) == Just(make([1, 2]))  #189 (line in Coconut source)
    assert S.stripSuffix(make([1,]), xs) == Nothing() == S.stripPrefix(make([1,]), xs)  #190 (line in Coconut source)
    assert S.dropPrefix(make([2, 1]), xs) == make([2,]) == S.dropSuffix(make([1, 2]), xs)  #191 (line in Coconut source)
    assert S.dropSuffix(make([1,]), xs) == xs == S.ensurePrefix(make([2,]), xs)  #192 (line in Coconut source)
    assert S.ensureSuffix(make([1,]), xs) == make([2, 1, 2, 1])  #193 (line in Coconut source)
    assert S.ensurePrefix(make([1,]), xs) == make([1, 2, 1, 2])  #194 (line in Coconut source)
    assert S.isInfixOf(make([1, 2]), xs) and not S.isSuffixOf(make([2, 1]), xs)  #195 (line in Coconut source)



@kinds  #198 (line in Coconut source)
@_coconut_lazy_annotated  #199 (line in Coconut source)
def test_splitting(tp: T.Any, element: T.Any) -> None:  #199 (line in Coconut source)
    @_coconut_tco  #200 (line in Coconut source)
    def _coconut_lambda_4(xs):  #200 (line in Coconut source)
        return _coconut_tail_call_of(made)(tp, element, xs)  #200 (line in Coconut source)

    make = _coconut_lambda_4  #200 (line in Coconut source)

    def laws(sep: int, xs: T.List[int], parts: T.List[int]) -> bool:  #202 (line in Coconut source)
        mark, items = element(sep % 3), make([x % 3 for x in xs])  #203 (line in Coconut source)
        seps = make([x % 3 for x in parts])  #204 (line in Coconut source)
        split = S.splitElem(mark, items)  #205 (line in Coconut source)
        assert ointercalate(make([sep % 3,]), split) == items  #206 (line in Coconut source)
        assert len(split) == olength(S.filter((_coconut_complex_partial(_coconut.operator.eq, {1: mark}, 2, ())), items)) + 1  #207 (line in Coconut source)
        assert split == S.splitWhen((_coconut_complex_partial(_coconut.operator.eq, {1: mark}, 2, ())), items) == S.splitSeq(  #208 (line in Coconut source)
            make([sep % 3,]), items)  #209 (line in Coconut source)
        assert ointercalate(seps, S.splitSeq(seps, items)) == items  #211 (line in Coconut source)
        assert S.replaceSeq(seps, seps, items) == items  #212 (line in Coconut source)
        # replacing one element is a map
        assert S.replaceSeq(make([1,]), make([2,]), items) == replaceElem(  #214 (line in Coconut source)
            element(1), element(2), items)  #215 (line in Coconut source)
        return True  #217 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(laws, None, lambda: {"int": lambda: int, "T": lambda: T, "bool": lambda: bool})  #202 (line in Coconut source)


    assertProperty(laws)  #219 (line in Coconut source)
    assert S.splitSeq(make([]), make([1, 2])) == [make([]), make([1,]), make([2,])]  #220 (line in Coconut source)
    assert S.splitSeq(make([1,]), make([])) == [make([]),]  #221 (line in Coconut source)



def test_text() -> None:  #224 (line in Coconut source)
    assert S.groupAll("abcabcabc") == ["aaa", "bbb", "ccc"]  #225 (line in Coconut source)
    assert S.groupAllOn((_coconut_complex_partial(_coconut.operator.mod, {1: 3}, 2, ())), range(1, 10)) == [[1, 4, 7], [2, 5, 8], [3, 6, 9]]  #226 (line in Coconut source)
    assert [S.breakWord(s) for s in (  #227 (line in Coconut source)
        "hello world", "hello\r\nworld", "hello there  world", "", "hello    \n\r\t"  #228 (line in Coconut source)
        )] == [  #229 (line in Coconut source)
        ("hello", "world"), ("hello", "world"), ("hello", "there  world"), ("", ""),  #230 (line in Coconut source)
        ("hello", "")]  #231 (line in Coconut source)
    assert [S.breakLine(s) for s in (  #233 (line in Coconut source)
        "hello world", "hello\r\n world", "hello\n world", "hello\r world",  #234 (line in Coconut source)
        "hello\r\nthere\nworld", "hello\n\r\nworld", ""  #235 (line in Coconut source)
        )] == [  #236 (line in Coconut source)
        ("hello world", ""), ("hello", " world"), ("hello", " world"),  #237 (line in Coconut source)
        ("hello\r world", ""),  #238 (line in Coconut source)
        ("hello", "there\nworld"),  #239 (line in Coconut source)
        ("hello", "\r\nworld"),  #240 (line in Coconut source)
        ("", "")]  #241 (line in Coconut source)
    assert S.decodeUtf8(S.encodeUtf8("é")) == "é" and S.decodeUtf8(b"a\xff") == "a\ufffd"  #243 (line in Coconut source)
    assert S.words(" a b ") == ["a", "b"] and S.toUpper("a") == "A"  #244 (line in Coconut source)
    assert S.catMaybes([Just(1), Nothing(), Just(2)]) == [1, 2]  #245 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_text)  #224 (line in Coconut source)


@kinds  #248 (line in Coconut source)
@_coconut_lazy_annotated  #249 (line in Coconut source)
def test_non_null(tp: T.Any, element: T.Any) -> None:  #249 (line in Coconut source)
    def laws(x: int, xs: T.List[int]) -> bool:  #250 (line in Coconut source)
        first, rest = element(x), made(tp, element, xs)  #251 (line in Coconut source)
        whole = NN.ncons(first, rest)  #252 (line in Coconut source)
        items = [first, *otoList(rest)]  #253 (line in Coconut source)
        assert (NN.head(whole), NN.tail(whole)) == (first, rest) == NN.splitFirst(whole)  #254 (line in Coconut source)
        assert NN.last(S.reverse(whole)) == first  #255 (line in Coconut source)
        assert NN.init(S.reverse(whole)) == S.reverse(rest)  #256 (line in Coconut source)
        assert NN.maximum(whole) == max(items) == NN.maximumBy(compare, whole)  #257 (line in Coconut source)
        assert NN.minimum(whole) == min(items) == NN.minimumBy(compare, whole)  #258 (line in Coconut source)
        assert NN.ofoldMap1(Max, whole) == Max(max(items))  #259 (line in Coconut source)
        assert NN.ofoldr1(min, whole) == min(items) == NN.ofoldl1_(min, whole)  #260 (line in Coconut source)
        assert NN.toNonEmpty(whole) == NonEmpty(first, items[1:])  #261 (line in Coconut source)
        assert NN.fromNonEmpty(tp, NN.toNonEmpty(whole)) == whole  #262 (line in Coconut source)
        assert NN.nuncons(whole) == (first, NN.fromNullable(rest))  #263 (line in Coconut source)
        assert NN.mapNonNull(lambda x: x, whole) == whole  #264 (line in Coconut source)
        return True  #265 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(laws, None, lambda: {"int": lambda: int, "T": lambda: T, "bool": lambda: bool})  #250 (line in Coconut source)


    assertProperty(laws)  #267 (line in Coconut source)



def test_more_of_non_null() -> None:  #270 (line in Coconut source)
    assert NN.fromNullable("") == Nothing() and isJust(NN.fromNullable(b"a"))  #271 (line in Coconut source)
    assert (isinstance)(raised(lambda: NN.impureNonNull([])), NN.NullError)  #272 (line in Coconut source)
    word = NN.impureNonNull("abc")  #273 (line in Coconut source)
    assert (_coconut_op_U3c_U3e)(word, NN.impureNonNull("d")) == NN.impureNonNull("abcd")  #274 (line in Coconut source)
    assert omap(str.upper, word).toNullable == "ABC" and olength(word) == 3  #275 (line in Coconut source)
    assert otraverse(Just, word) == Just(word)  #276 (line in Coconut source)
    assert S.cons("z", word) == NN.impureNonNull("zabc")  #277 (line in Coconut source)
    assert S.intersperse("-", word) == NN.impureNonNull("a-b-c")  #278 (line in Coconut source)
    assert NN.nfilter((_coconut_complex_partial(_coconut.operator.eq, {1: "b"}, 2, ())), word) == "b" == S.filter((_coconut_complex_partial(_coconut.operator.eq, {1: "b"}, 2, ())), word)  #279 (line in Coconut source)
    assert NN.nfilterM(lambda c: Just(c > "a"), word) == Just("bc")  #280 (line in Coconut source)
    assert NN.nReplicate(bytes, 0, 97) == NN.impureNonNull(b"a")  #281 (line in Coconut source)
    assert NN.toMinList(NonEmpty(1, [2,])).toNullable == [1, 2]  #282 (line in Coconut source)
    assert NN.ofold1(NN.impureNonNull(["a", "b"])) == "ab"  #283 (line in Coconut source)
    assert repr(word) == "NonNull(toNullable='abc')"  #284 (line in Coconut source)
    assert show(word) == 'NonNull {toNullable = "abc"}'  #285 (line in Coconut source)
    assert read(show(word), NN.NonNull[str]) == word and word < NN.impureNonNull("abd")  #286 (line in Coconut source)


# a map by each function, and the same by a list of pairs:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_more_of_non_null)  #270 (line in Coconut source)


def same(func: T.Any, xs: T.List[int], *more: T.List[int]) -> bool:  #292 (line in Coconut source)
    """Whether func does the same with dicts as with lists of pairs."""  #293 (line in Coconut source)
    pairs = [[*{k % 5: k // 5 for k in items}.items(),] for items in (xs, *more)]  #294 (line in Coconut source)
    return func(*map(dict, pairs)) == dict(func(*pairs))  #295 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(same)  #292 (line in Coconut source)


def test_maps() -> None:  #298 (line in Coconut source)
    def laws(xs: T.List[int], ys: T.List[int], k: int, v: int) -> bool:  #299 (line in Coconut source)
        halved = lambda n: Just(n // 2) if n % 2 == 0 else Nothing()  #300 (line in Coconut source)
        for_maybe = lambda m: (bind)(m, halved) if isJust(m) else Just(7)  #301 (line in Coconut source)
        add = lambda a, b, c: a + 2 * b + 3 * c  #302 (line in Coconut source)
        key = k % 5  #303 (line in Coconut source)
        assert all((same(func, xs, ys) for func in [  #304 (line in Coconut source)
            C.union, C.difference, C.intersection, _coconut_partial(C.unionWith, (_coconut_minus)),  #305 (line in Coconut source)
            _coconut_partial(C.unionWithKey, add), _coconut_partial(C.intersectionWithMap, (_coconut_minus)), C.differenceMap,  #306 (line in Coconut source)
            _coconut_lambda_partial(C.differenceWithMap, lambda a, b: halved(a - b)), C.intersectionMap]))  #307 (line in Coconut source)
        assert all((same(func, xs) for func in [  #309 (line in Coconut source)
            _coconut_partial(C.insertMap, key, v), _coconut_partial(C.deleteMap, key), _coconut_partial(C.insertWith, (_coconut_minus), key, v),  #310 (line in Coconut source)
            _coconut_partial(C.insertWithKey, add, key, v), _coconut_partial(C.adjustMap, (_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())), key),  #311 (line in Coconut source)
            _coconut_partial(C.adjustWithKey, (_coconut_minus), key), _coconut_partial(C.updateMap, halved, key),  #312 (line in Coconut source)
            _coconut_lambda_partial(C.updateWithKey, lambda a, b: halved(a + b), key), _coconut_partial(C.alterMap, for_maybe, key),  #313 (line in Coconut source)
            _coconut_partial(C.mapWithKey, (_coconut_minus)), _coconut_partial(C.filterMap, (_coconut_complex_partial(_coconut.operator.gt, {1: 0}, 2, ()))), _coconut_partial(C.filterWithKey, (_coconut.operator.lt)),  #314 (line in Coconut source)
            _coconut_partial(C.omapKeysWith, (_coconut.operator.add), (_coconut_complex_partial(_coconut.operator.mod, {1: 2}, 2, ())))]))  #315 (line in Coconut source)
        return True  #317 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(laws, None, lambda: {"T": lambda: T, "int": lambda: int, "bool": lambda: bool})  #299 (line in Coconut source)


    assertProperty(laws)  #319 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_maps)  #298 (line in Coconut source)


def test_more_of_maps() -> None:  #322 (line in Coconut source)
    m = {"a": 1, "b": 2}  #323 (line in Coconut source)
    pairs = [*m.items(),]  #324 (line in Coconut source)
    assert C.lookup("a", m) == Just(1) == C.lookup("a", pairs)  #325 (line in Coconut source)
    assert C.lookup("z", m) == Nothing() == C.lookup("z", pairs)  #326 (line in Coconut source)
    assert C.member("a", pairs) and C.notMember("z", m) and C.keys(m) == ["a", "b"]  #327 (line in Coconut source)
    assert C.findWithDefault(0, "z", m) == 0 and C.mapToList(m) == pairs  #328 (line in Coconut source)
    assert C.insertMap("c", 3, pairs) == [("c", 3), *pairs]  #329 (line in Coconut source)
    assert C.insertLookupWithKey(lambda _, x, y: x + y, "a", 5, m) == (  #330 (line in Coconut source)
        Just(1), {"a": 6, "b": 2})  #331 (line in Coconut source)
    assert C.updateLookupWithKey(lambda _, x: Just(x + 1), "a", m) == (  #333 (line in Coconut source)
        Just(2), {"a": 2, "b": 2})  #334 (line in Coconut source)
    assert C.updateLookupWithKey(lambda _, _n: Nothing(), "a", m) == (Just(1), {"b": 2})  #336 (line in Coconut source)
    assert C.updateLookupWithKey(lambda _, _n: Nothing(), "z", m) == (Nothing(), m)  #337 (line in Coconut source)
    assert (  #338 (line in Coconut source)
        C.mapFromList(T.Dict[str, int], pairs) == m == C.mapFromList(frozendict, pairs))  #339 (line in Coconut source)
    assert C.mapFromList(list, pairs) == pairs and C.singletonMap(dict, 1, 2) == {1: 2}  #341 (line in Coconut source)
    assert C.unions(frozendict, []) == _coconut_frozendict() and C.unions(dict, [m, {"c": 3}]) == {  #342 (line in Coconut source)
        **m,  #343 (line in Coconut source)
        "c": 3}  #344 (line in Coconut source)
    assert C.unionsWith(dict, (_coconut.operator.add), [m, m, m]) == {"a": 3, "b": 6}  #346 (line in Coconut source)
    assert C.unionsWith(list, (_coconut.operator.add), []) == []  #347 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_more_of_maps)  #322 (line in Coconut source)


def test_sets() -> None:  #350 (line in Coconut source)
    assert C.insertSet(3, _coconut.frozenset([1])) == _coconut.frozenset([1, 3]) and C.deleteSet(1, _coconut.frozenset([1, 3])) == _coconut.frozenset([3])  #351 (line in Coconut source)
    assert C.union(_coconut.frozenset([1]), _coconut.frozenset([2])) == _coconut.frozenset([1, 2]) and C.member(1, _coconut.frozenset([1]))  #352 (line in Coconut source)
    assert C.difference(_coconut.frozenset([1, 2]), _coconut.frozenset([2])) == _coconut.frozenset([1]) == C.intersection(_coconut.frozenset([1, 2]), _coconut.frozenset([1]))  #353 (line in Coconut source)
    assert C.unions(frozenset, [_coconut.frozenset([1]), _coconut.frozenset([2])]) == _coconut.frozenset([1, 2]) == C.setFromList(  #354 (line in Coconut source)
        frozenset, [1, 2, 1])  #355 (line in Coconut source)
    assert C.filterSet((_coconut_complex_partial(_coconut.operator.gt, {1: 1}, 2, ())), _coconut.frozenset([1, 2])) == _coconut.frozenset([2]) == C.singletonSet(T.FrozenSet[int], 2)  #357 (line in Coconut source)
    assert sorted(C.setToList(_coconut.frozenset([1, 2]))) == [1, 2] and C.keys(_coconut.frozenset([1])) == [1,]  #358 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_sets)  #350 (line in Coconut source)


def test_zips() -> None:  #361 (line in Coconut source)
    assert C.ozipWith((_coconut.operator.xor), b"abc", b"   ") == b"ABC" and C.ozip("ab", "xyz") == [  #362 (line in Coconut source)
        ("a", "x"), ("b", "y")]  #363 (line in Coconut source)
    assert C.ounzip(str, [("a", "x"), ("b", "y")]) == ("ab", "xy")  #365 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_zips)  #361 (line in Coconut source)
