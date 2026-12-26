#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x7dae3813

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../prelude-source/tests/test_safe.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Tests for the safe package."""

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
from __coconut__ import *  # pyright: ignore[reportAssignmentType]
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

from prelude import Just  #5 (line in Coconut source)
from prelude import nothing  #5 (line in Coconut source)
from prelude import mempty  #5 (line in Coconut source)
from prelude import compare  #5 (line in Coconut source)
from prelude import Left  #5 (line in Coconut source)
from prelude import Right  #5 (line in Coconut source)
from prelude import Ordering  #5 (line in Coconut source)
from prelude import LT  #5 (line in Coconut source)
from prelude import GT  #5 (line in Coconut source)
from prelude.Data.Maybe import fromJust  #6 (line in Coconut source)
from prelude.Data.Monoid import Sum  #7 (line in Coconut source)
import prelude.Safe as S  #8 (line in Coconut source)
import prelude.Safe.Exact as Ex  #9 (line in Coconut source)
from prelude.tests.helpers import raised  #10 (line in Coconut source)


def message(thunk: _coconut.typing.Callable[[], T.Any]) -> str:  #13 (line in Coconut source)
    return str(raised(thunk))  #13 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(message)  #13 (line in Coconut source)


def test_lists() -> None:  #16 (line in Coconut source)
    assert (S.headMay([]), S.headMay("ab"), S.headDef(0, []), S.headDef(0, [1,])) == (  #17 (line in Coconut source)
        nothing, Just("a"), 0, 1)  #18 (line in Coconut source)
    assert "Safe.headNote, no users" in message(lambda: S.headNote("no users", []))  #20 (line in Coconut source)
    assert (S.lastMay([1, 2]), S.lastDef(0, []), S.lastNote("", [1,])) == (Just(2), 0, 1)  #21 (line in Coconut source)
    assert (S.tailMay([]), S.tailMay([1, 3, 4]), S.tailDef([12,], []), S.tailSafe([]), S.tailSafe([1, 2])) == (  #22 (line in Coconut source)
        nothing, Just([3, 4]), [12,], [], [2,])  #23 (line in Coconut source)
    assert (S.initMay("abc"), S.initSafe(""), S.initDef([1,], [])) == (  #25 (line in Coconut source)
        Just("ab"), "", [1,])  #26 (line in Coconut source)
    assert (S.headErr([1,]), S.tailErr([1, 2])) == (1, [2,])  #28 (line in Coconut source)
    assert (S.atMay([1, 2], 1), S.atMay([1, 2], 5), S.at([1, 2], 0)) == (  #29 (line in Coconut source)
        Just(2), nothing, 1)  #30 (line in Coconut source)
    assert "Safe.atNote, oops" in message(lambda: S.atNote("oops", [1,], 3))  #32 (line in Coconut source)
    assert S.scanl1Def([], (_coconut.operator.add), []) == []  #33 (line in Coconut source)
    assert (  #34 (line in Coconut source)
        [list(fromJust(m)) for m in (S.scanl1May((_coconut.operator.add), [1, 2]), S.scanr1May((_coconut.operator.add), [1, 2]))]  #35 (line in Coconut source)
        == [[1, 3], [3, 2]])  #36 (line in Coconut source)
    assert (S.cycleMay([]), list(_coconut_iter_getitem(fromJust(S.cycleMay([1, 2])), _coconut.slice(None, 3)))) == (  #38 (line in Coconut source)
        nothing, [1, 2, 1])  #39 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_lists)  #16 (line in Coconut source)


def test_searching() -> None:  #43 (line in Coconut source)
    pairs = [(1, "a"), (2, "b")]  #44 (line in Coconut source)
    assert (S.lookupJust(2, pairs), S.lookupJustDef("z", 3, pairs)) == ("b", "z")  #45 (line in Coconut source)
    assert "Safe.lookupJustNote, no 3" in message(  #46 (line in Coconut source)
        lambda: S.lookupJustNote("no 3", 3, pairs))  #47 (line in Coconut source)
    assert ((  #49 (line in Coconut source)
            S.findJust((_coconut_complex_partial(_coconut.operator.gt, {1: 1}, 2, ())), [1, 2]),  #51 (line in Coconut source)
            S.findJustDef(0, (_coconut_complex_partial(_coconut.operator.gt, {1: 5}, 2, ())), [1,]),  #52 (line in Coconut source)
            S.findJustSafe(lambda _: False, [Sum(1),]) == mempty)  #53 (line in Coconut source)
        == (2, 0, True))  #55 (line in Coconut source)
    assert (S.elemIndexJust(2, [1, 2]), S.elemIndexJustDef(-1, 5, [1,])) == (1, -1)  #57 (line in Coconut source)
    assert (S.findIndexJust((_coconut_complex_partial(_coconut.operator.gt, {1: 1}, 2, ())), [1, 2]), S.findIndexJustDef(-1, (_coconut_complex_partial(_coconut.operator.gt, {1: 5}, 2, ())), [1,])) == (  #58 (line in Coconut source)
        1, -1)  #59 (line in Coconut source)
    assert raised(lambda: S.elemIndexJust(5, [1,])) is not None  #61 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_searching)  #43 (line in Coconut source)


def test_folds() -> None:  #64 (line in Coconut source)
    assert (S.minimumMay([]), S.minimumMay([2, 1]), S.maximumDef(0, []), S.maximumDef(0, [1, 3])) == (  #65 (line in Coconut source)
        nothing, Just(1), 0, 3)  #66 (line in Coconut source)
    assert (S.maximumByMay(compare, Just(1)), S.minimumByDef(9, compare, nothing)) == (  #68 (line in Coconut source)
        Just(1), 9)  #69 (line in Coconut source)
    assert "Safe.minimumNote, none" in message(lambda: S.minimumNote("none", []))  #71 (line in Coconut source)
    assert ((  #72 (line in Coconut source)
            S.foldl1May((_coconut_minus), [5, 1, 2]),  #74 (line in Coconut source)
            S.foldr1May((_coconut_minus), [5, 1, 2]),  #75 (line in Coconut source)
            S.foldr1Def(0, (_coconut_minus), []))  #76 (line in Coconut source)
        == (Just(2), Just(6), 0))  #78 (line in Coconut source)
    assert ((  #80 (line in Coconut source)
            S.minimumBound(3, [5,]),  #82 (line in Coconut source)
            S.maximumBound(3, [5,]),  #83 (line in Coconut source)
            S.minimumBoundBy(1, compare, []))  #84 (line in Coconut source)
        == (3, 5, 1))  #86 (line in Coconut source)
    assert (S.minimumBounded([], Ordering), S.maximumBounded([], Ordering), S.maximumBounded([True,], bool)) == (  #88 (line in Coconut source)
        GT(), LT(), True)  #89 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_folds)  #64 (line in Coconut source)


def test_enums_and_reading() -> None:  #93 (line in Coconut source)
    assert (S.succMay(True), S.succMay(False), S.succSafe(True), S.succDef(False, True), S.succMay(1)) == (  #94 (line in Coconut source)
        nothing, Just(True), True, False, Just(2))  #95 (line in Coconut source)
    assert (S.predMay(False), S.predSafe(False), S.predSafe(True)) == (  #97 (line in Coconut source)
        nothing, False, False)  #98 (line in Coconut source)
    assert "Safe.succNote, last" in message(lambda: S.succNote("last", True))  #100 (line in Coconut source)
    assert (S.toEnumMay(1, bool), S.toEnumMay(5, bool), S.toEnumSafe(5, bool), S.toEnumSafe(-5, bool)) == (  #101 (line in Coconut source)
        Just(True), nothing, True, False)  #102 (line in Coconut source)
    assert (S.readMay("1", int), S.readMay("x", int), S.readDef(0, "x", int)) == (  #104 (line in Coconut source)
        Just(1), nothing, 0)  #105 (line in Coconut source)
    assert (  #107 (line in Coconut source)
        (S.readEitherSafe("1", int), (isinstance)(S.readEitherSafe("x", int), Left))  #108 (line in Coconut source)
        == (Right(1), True))  #109 (line in Coconut source)
    assert (S.indexMay((1, 5), 3), S.indexMay((1, 5), 9), S.indexDef(-1, (1, 5), 0)) == (  #111 (line in Coconut source)
        Just(2), nothing, -1)  #112 (line in Coconut source)
    assert ((  #114 (line in Coconut source)
            S.fromJustDef(0, nothing),  #116 (line in Coconut source)
            S.fromJustNote("", Just(1)),  #117 (line in Coconut source)
            S.assertNote("", True, 1))  #118 (line in Coconut source)
        == (0, 1, 1))  #120 (line in Coconut source)
    assert ("bad" in message(lambda: S.assertNote("bad", False, 1)), "stop" in message(lambda: S.abort("stop"))) == (  #122 (line in Coconut source)
        True, True)  #123 (line in Coconut source)
    assert "gone" in message(lambda: S.fromJustNote("gone", nothing))  #125 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_enums_and_reading)  #93 (line in Coconut source)


def test_exact() -> None:  #128 (line in Coconut source)
    assert (Ex.takeExact(2, [1, 2, 3]), Ex.dropExact(2, "abc"), Ex.splitAtExact(1, "abc")) == (  #129 (line in Coconut source)
        [1, 2], "c", ("a", "bc"))  #130 (line in Coconut source)
    assert (  #132 (line in Coconut source)
        (Ex.takeExactMay(5, [1,]), Ex.takeExactMay(-1, [1,]), Ex.takeExactDef([], 5, [1,]))  #133 (line in Coconut source)
        == (nothing, nothing, []))  #134 (line in Coconut source)
    assert "Safe.Exact.dropExactNote, " in message(lambda: Ex.dropExact(5, [1,]))  #136 (line in Coconut source)
    assert (Ex.zipExact([1, 2], "ab"), Ex.zipExactMay([1,], "ab"), Ex.zipExactDef([], [1,], "ab")) == (  #137 (line in Coconut source)
        [(1, "a"), (2, "b")], nothing, [])  #138 (line in Coconut source)
    assert (Ex.zipWithExact((_coconut.operator.add), [1,], [2,]), Ex.zip3Exact([1,], [2,], [3,]), Ex.zipWith3ExactMay((_coconut_comma_op), [1,], [2,], [])) == ([3,]  #140 (line in Coconut source)
        , [(1, 2, 3),], nothing)  #141 (line in Coconut source)
    assert "mine" in message(lambda: Ex.zipExactNote("mine", [1,], []))  #143 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_exact)  #128 (line in Coconut source)
