#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x7fb9b556

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../prelude-source/tests/test_monoid_extras.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Tests for the monoid-extras, dual-tree, and union-find packages."""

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
    from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, count, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, fmap, starmap, reiterable, scan, groupsof, memoize, zip_longest, override, ident, call, safe_call, flip, const, lift, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, unfold, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, MatchError, CoconutWarning, MYPY, enumerate, filter, map, max, min, reversed, zip, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType]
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

import pytest  #5 (line in Coconut source)

import prelude.Data.UnionFind.IntMap as Pure  #7 (line in Coconut source)
from prelude import IO  #8 (line in Coconut source)
from prelude import asTypeOf  #8 (line in Coconut source)
from prelude import Just  #8 (line in Coconut source)
from prelude import Left  #8 (line in Coconut source)
from prelude import Right  #8 (line in Coconut source)
from prelude import do  #8 (line in Coconut source)
from prelude import mapM  #8 (line in Coconut source)
from prelude import mapM_  #8 (line in Coconut source)
from prelude import mconcat  #8 (line in Coconut source)
from prelude import mempty  #8 (line in Coconut source)
from prelude import nothing  #8 (line in Coconut source)
from prelude import pure  #8 (line in Coconut source)
from prelude import read  #8 (line in Coconut source)
from prelude import show  #8 (line in Coconut source)
from prelude import unIO  #8 (line in Coconut source)
from prelude import _coconut_op_U3c_U3e  #8 (line in Coconut source)
from prelude.Control.Monad.ST import ST  #26 (line in Coconut source)
from prelude.Control.Monad.ST import runST  #26 (line in Coconut source)
from prelude.Data.Monoid import Endo  #27 (line in Coconut source)
from prelude.Data.Monoid import First  #27 (line in Coconut source)
from prelude.Data.Monoid import Product  #27 (line in Coconut source)
from prelude.Data.Monoid import Sum  #27 (line in Coconut source)
from prelude.Data.Monoid.Action import Regular  #28 (line in Coconut source)
from prelude.Data.Monoid.Action import act  #28 (line in Coconut source)
from prelude.Data.Monoid.Coproduct import Coproduct  #29 (line in Coconut source)
from prelude.Data.Monoid.Coproduct import inL  #29 (line in Coconut source)
from prelude.Data.Monoid.Coproduct import inR  #29 (line in Coconut source)
from prelude.Data.Monoid.Coproduct import killL  #29 (line in Coconut source)
from prelude.Data.Monoid.Coproduct import killR  #29 (line in Coconut source)
from prelude.Data.Monoid.Coproduct import toAltList  #29 (line in Coconut source)
from prelude.Data.Monoid.Coproduct import untangle  #29 (line in Coconut source)
from prelude.Data.Monoid.Cut import Cut  #38 (line in Coconut source)
from prelude.Data.Monoid.Cut import Cuts  #38 (line in Coconut source)
from prelude.Data.Monoid.Cut import Uncut  #38 (line in Coconut source)
from prelude.Data.Monoid.Cut import cut  #38 (line in Coconut source)
from prelude.Data.Monoid.Deletable import Deletable  #39 (line in Coconut source)
from prelude.Data.Monoid.Deletable import deleteL  #39 (line in Coconut source)
from prelude.Data.Monoid.Deletable import deleteR  #39 (line in Coconut source)
from prelude.Data.Monoid.Deletable import toDeletable  #39 (line in Coconut source)
from prelude.Data.Monoid.Deletable import unDelete  #39 (line in Coconut source)
from prelude.Data.Monoid.Endomorphism import Endomorphism  #46 (line in Coconut source)
from prelude.Data.Monoid.Inf import NegFinite  #47 (line in Coconut source)
from prelude.Data.Monoid.Inf import NegInfinity  #47 (line in Coconut source)
from prelude.Data.Monoid.Inf import PosFinite  #47 (line in Coconut source)
from prelude.Data.Monoid.Inf import PosInfinity  #47 (line in Coconut source)
from prelude.Data.Monoid.Inf import maximum  #47 (line in Coconut source)
from prelude.Data.Monoid.Inf import minimum  #47 (line in Coconut source)
from prelude.Data.Monoid.Recommend import Commit  #55 (line in Coconut source)
from prelude.Data.Monoid.Recommend import Recommend  #55 (line in Coconut source)
from prelude.Data.Monoid.Recommend import getRecommend  #55 (line in Coconut source)
from prelude.Data.Monoid.SemiDirectProduct import Semi  #56 (line in Coconut source)
from prelude.Data.Monoid.SemiDirectProduct import embed  #56 (line in Coconut source)
from prelude.Data.Monoid.SemiDirectProduct import inject  #56 (line in Coconut source)
from prelude.Data.Monoid.SemiDirectProduct import tag  #56 (line in Coconut source)
from prelude.Data.Monoid.Split import M  #57 (line in Coconut source)
from prelude.Data.Monoid.Split import Splits  #57 (line in Coconut source)
from prelude.Data.Monoid.Split import split  #57 (line in Coconut source)
from prelude.Data.Monoid.Split import unsplit  #57 (line in Coconut source)
from prelude.Data.Tree.DUAL import annot  #58 (line in Coconut source)
from prelude.Data.Tree.DUAL import applyD  #58 (line in Coconut source)
from prelude.Data.Tree.DUAL import applyUpost  #58 (line in Coconut source)
from prelude.Data.Tree.DUAL import applyUpre  #58 (line in Coconut source)
from prelude.Data.Tree.DUAL import empty  #58 (line in Coconut source)
from prelude.Data.Tree.DUAL import flatten  #58 (line in Coconut source)
from prelude.Data.Tree.DUAL import foldDUAL  #58 (line in Coconut source)
from prelude.Data.Tree.DUAL import getU  #58 (line in Coconut source)
from prelude.Data.Tree.DUAL import leaf  #58 (line in Coconut source)
from prelude.Data.Tree.DUAL import leafU  #58 (line in Coconut source)
from prelude.Data.Tree.DUAL import mapU  #58 (line in Coconut source)
from prelude.Data.UnionFind.IO import descriptor  #71 (line in Coconut source)
from prelude.Data.UnionFind.IO import equivalent  #71 (line in Coconut source)
from prelude.Data.UnionFind.IO import fresh  #71 (line in Coconut source)
from prelude.Data.UnionFind.IO import modifyDescriptor  #71 (line in Coconut source)
from prelude.Data.UnionFind.IO import redundant  #71 (line in Coconut source)
from prelude.Data.UnionFind.IO import repr  #71 (line in Coconut source)
from prelude.Data.UnionFind.IO import union  #71 (line in Coconut source)
from prelude.Data.UnionFind.IO import union_  #71 (line in Coconut source)


def test_act() -> None:  #83 (line in Coconut source)
    assert act(Endo(_coconut_partial((_coconut.operator.add), 1)), 2) == 3  #84 (line in Coconut source)
    assert act([Endo((_coconut_complex_partial(_coconut.operator.mul, {1: 2}, 2, ()))), Endo((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())))], 5) == 12  #85 (line in Coconut source)
    assert act(3, Sum(4)) == Sum(7) and act(3, Product(4)) == Product(12)  #86 (line in Coconut source)
    assert (  #87 (line in Coconut source)
        act(Just(3), Sum(4)) == Sum(7)  #88 (line in Coconut source)
        and act(nothing, 4) == 4  #89 (line in Coconut source)
        and act((), 4) == 4  #90 (line in Coconut source)
        and act(mempty, 4) == 4)  #91 (line in Coconut source)
    assert act(First(Just(1)), 2) == 1 and act(First(nothing), 2) == 2  #93 (line in Coconut source)
    assert act([1,], Regular([2,])) == Regular([1, 2])  #94 (line in Coconut source)
    with pytest.raises(TypeError):  #95 (line in Coconut source)
        act("a", 1)  #96 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_act)  #83 (line in Coconut source)


CUTS = [Uncut("a"), Uncut(""), Cuts("b", "c"), cut, Cuts("", "d")]  #99 (line in Coconut source)
SPLITS = [M("a"), M(""), Splits("b", "c"), split, Splits("", "d")]  #100 (line in Coconut source)
DELETABLES = [toDeletable("a"), toDeletable("b"), deleteL, deleteR, Deletable(2, "c", 1)]  #101 (line in Coconut source)
RECOMMENDED = [Recommend("a"), Commit("b"), Recommend("c"), Commit("d")]  #102 (line in Coconut source)
SEMIS = [  #103 (line in Coconut source)
    tag([1, 2], Endo(_coconut_base_compose(_coconut_builtin_partial(map, (_coconut_complex_partial(_coconut.operator.mul, {1: 2}, 2, ()))), (list, 0, False)))),  #104 (line in Coconut source)
    inject([5,]),  #105 (line in Coconut source)
    embed(Endo(_coconut_base_compose(_coconut_builtin_partial(map, (_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ()))), (list, 0, False))))]  #106 (line in Coconut source)


@pytest.mark.parametrize("xs", [CUTS, SPLITS, DELETABLES, RECOMMENDED])  #110 (line in Coconut source)
def test_monoid_laws(xs) -> None:  #111 (line in Coconut source)
    assert all(((_coconut_op_U3c_U3e)(((_coconut_op_U3c_U3e)(x, y)), z) == (_coconut_op_U3c_U3e)(x, ((_coconut_op_U3c_U3e)(y, z))) for x in xs for y in xs for z in xs))  #112 (line in Coconut source)
    assert all(((_coconut_op_U3c_U3e)(mempty, x) == x == (_coconut_op_U3c_U3e)(x, mempty) for x in xs))  #113 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_monoid_laws)  #110 (line in Coconut source)


def test_cut_split_deletable_recommend() -> None:  #116 (line in Coconut source)
    assert (_coconut_op_U3c_U3e)((_coconut_op_U3c_U3e)((_coconut_op_U3c_U3e)((_coconut_op_U3c_U3e)(Uncut("abc"), cut), Uncut("x")), cut), Uncut("de")) == Cuts("abc", "de")  #117 (line in Coconut source)
    assert read(show(Cuts(1, 2)), Cut[int]) == Cuts(1, 2)  #118 (line in Coconut source)
    assert (_coconut_op_U3c_U3e)((_coconut_op_U3c_U3e)(M("ab"), split), M("cd")) == Splits("ab", "cd")  #119 (line in Coconut source)
    assert unsplit((_coconut_op_U3c_U3e)((_coconut_op_U3c_U3e)(M("ab"), split), M("cd"))) == "abcd"  #120 (line in Coconut source)
    assert act(Splits(Endo((_coconut_complex_partial(_coconut.operator.mul, {1: 2}, 2, ()))), Endo((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())))), 5) == 12  #121 (line in Coconut source)
    parts = (toDeletable("a"), deleteL, toDeletable("b"), deleteR, toDeletable("c"))  #122 (line in Coconut source)
    assert unDelete(mconcat(parts)) == "ac"  #123 (line in Coconut source)
    assert (  #124 (line in Coconut source)
        getRecommend((_coconut_op_U3c_U3e)((_coconut_op_U3c_U3e)((_coconut_op_U3c_U3e)(Recommend([1,]), Commit([2,])), Recommend([3,])), Commit([4,])))  #125 (line in Coconut source)
        == [2, 4])  #126 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_cut_split_deletable_recommend)  #116 (line in Coconut source)


def test_semi() -> None:  #130 (line in Coconut source)
    def flat(x: Semi) -> T.Any:  #131 (line in Coconut source)
        return (x.value, act(x.action, [10,]))  #131 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(flat, None, lambda: {"Semi": lambda: Semi, "T": lambda: T})  #131 (line in Coconut source)


    assert all(  #132 (line in Coconut source)
        (flat((_coconut_op_U3c_U3e)(((_coconut_op_U3c_U3e)(x, y)), z)) == flat((_coconut_op_U3c_U3e)(x, ((_coconut_op_U3c_U3e)(y, z))))  #133 (line in Coconut source)
        for x in SEMIS  #134 (line in Coconut source)
        for y in SEMIS  #135 (line in Coconut source)
        for z in SEMIS))  #136 (line in Coconut source)
    assert flat((_coconut_op_U3c_U3e)(SEMIS[0], SEMIS[1])) == ([1, 2, 10], [20,])  #138 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_semi)  #130 (line in Coconut source)


def test_coproduct() -> None:  #141 (line in Coconut source)
    both = (_coconut_op_U3c_U3e)((_coconut_op_U3c_U3e)((_coconut_op_U3c_U3e)(inL("a"), inR([1,])), inR([2,])), inL("b"))  #142 (line in Coconut source)
    assert toAltList(both) == [Left("a"), Right([1, 2]), Left("b")]  #143 (line in Coconut source)
    assert killR(both) == "ab" and killL(both) == [1, 2]  #144 (line in Coconut source)
    assert (_coconut_op_U3c_U3e)((_coconut_op_U3c_U3e)(inL("a"), inR([])), inL("b")) == inL("ab") != both  #145 (line in Coconut source)
    assert inL("") == (asTypeOf)(mempty, both) == Coproduct(())  #146 (line in Coconut source)
    # moving the functions to the left has them act on what they pass
    doubled = (_coconut_op_U3c_U3e)((_coconut_op_U3c_U3e)(inR([1,]), inL(Endo(lambda xs: [x * 2 for x in xs]))), inR([3,]))  #148 (line in Coconut source)
    action, xs = untangle(doubled)  #149 (line in Coconut source)
    assert xs == [1, 6] and act(action, [5,]) == [10,]  #150 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_coproduct)  #141 (line in Coconut source)


def test_inf() -> None:  #153 (line in Coconut source)
    assert minimum([3, 1, 2]) == PosFinite(1) and minimum([]) == PosInfinity()  #154 (line in Coconut source)
    assert maximum([3, 1, 2]) == NegFinite(3) and maximum([]) == NegInfinity()  #155 (line in Coconut source)
    assert (_coconut_op_U3c_U3e)((_coconut_op_U3c_U3e)(PosFinite(3), PosFinite(1)), PosInfinity()) == PosFinite(1)  #156 (line in Coconut source)
    assert PosFinite(10**9) < PosInfinity() and NegInfinity() < NegFinite(-(10**9))  #157 (line in Coconut source)
    assert PosFinite(3).__bind__(lambda x: PosFinite(x + 1)) == PosFinite(4)  #158 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_inf)  #153 (line in Coconut source)


def test_endomorphism() -> None:  #161 (line in Coconut source)
    f = (_coconut_op_U3c_U3e)((_coconut_op_U3c_U3e)(Endomorphism((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ()))), Endomorphism((_coconut_complex_partial(_coconut.operator.mul, {1: 2}, 2, ())))), mempty)  #162 (line in Coconut source)
    assert f.getEndomorphism(5) == 11  #163 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_endomorphism)  #161 (line in Coconut source)


@_coconut_tco  #166 (line in Coconut source)
def double(x: Sum) -> Sum:  #166 (line in Coconut source)
    return _coconut_tail_call_of(Sum)(x.getSum * 2)  #166 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(double)  #166 (line in Coconut source)


def test_dual() -> None:  #169 (line in Coconut source)
    t = (_coconut_op_U3c_U3e)(applyD(Endo(double), (_coconut_op_U3c_U3e)(leaf(Sum(1), "a"), leaf(Sum(2), "b"))), leaf(  #170 (line in Coconut source)
        Sum(10), "c"))  #171 (line in Coconut source)
    assert getU(t) == Just(Sum(16)) and getU(empty) == nothing  #173 (line in Coconut source)
    assert [(x, act(d, Sum(1))) for x, d in flatten(t)] == [  #174 (line in Coconut source)
        ("a", Sum(2)), ("b", Sum(2)), ("c", Sum(1))]  #175 (line in Coconut source)
    assert (  #177 (line in Coconut source)
        getU((_coconut_op_U3c_U3e)(applyUpre(Sum(5), t), leafU(Sum(1))))  #178 (line in Coconut source)
        == Just(Sum(22))  #179 (line in Coconut source)
        == getU(applyUpost(Sum(6), t)))  #180 (line in Coconut source)
    assert getU(applyD(Endo(double), applyD(Endo(double), t))) == Just(Sum(64))  #182 (line in Coconut source)
    assert getU(mapU((lambda x: (x, "u")), t)) == Just((Sum(16), "u"))  #183 (line in Coconut source)
    assert [x for x, _ in flatten((fmap)(str.upper, t))] == ["A", "B", "C"]  #184 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_dual)  #169 (line in Coconut source)


def test_fold_dual() -> None:  #187 (line in Coconut source)
    t = annot(  #188 (line in Coconut source)
        "top", (_coconut_op_U3c_U3e)(  #189 (line in Coconut source)
        applyD(  #190 (line in Coconut source)
            "x", (_coconut_op_U3c_U3e)(leaf((), 1), applyD("y", (_coconut_op_U3c_U3e)(annot("in", leaf((), 2)), leafU(()))))),  #191 (line in Coconut source)
        leaf((), 3)))  #192 (line in Coconut source)
    # (annotations that go up are all (), which anything can act on)
    folded = foldDUAL(  #195 (line in Coconut source)
        (lambda d, x: f"{x}:" + ((_coconut_op_U3c_U3e)(d, ""))),  #196 (line in Coconut source)
        "-",  #197 (line in Coconut source)
        (lambda rs: "[" + " ".join(rs) + "]"),  #198 (line in Coconut source)
        (lambda d, r: f"{d}({r})"),  #199 (line in Coconut source)
        (lambda a, r: f"{a}<{r}>"),  #200 (line in Coconut source)
        t)  #201 (line in Coconut source)
    assert folded == Just("top<[x([1:x y([in<2:xy> -])]) 3:]>")  #203 (line in Coconut source)
    assert (  #204 (line in Coconut source)
        foldDUAL((lambda _, x: x), 0, (lambda rs: sum(rs)), (lambda _, r: r), (lambda _, r: r), empty)  #205 (line in Coconut source)
        == nothing)  #206 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_fold_dual)  #187 (line in Coconut source)


def test_deep_dual() -> None:  #210 (line in Coconut source)
    # neither a long row of trees nor a deep one runs out of stack
    row = reduce((_coconut_op_U3c_U3e), (leaf(Sum(1), i) for i in range(3000)), empty)  #212 (line in Coconut source)
    deep = reduce(lambda t, i: annot(i, t), range(3000), row)  #213 (line in Coconut source)
    assert (  #214 (line in Coconut source)
        foldDUAL(  #215 (line in Coconut source)
            (lambda _, _x: 1), 0, (lambda rs: sum(rs)), (lambda _, r: r), (lambda _, r: r + 1), deep)  #216 (line in Coconut source)
        == Just(6000))  #218 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_deep_dual)  #210 (line in Coconut source)


@do  #222 (line in Coconut source)
async def example() -> IO[T.Any]:  #223 (line in Coconut source)
    a = await fresh("a")  #224 (line in Coconut source)
    b = await fresh("b")  #225 (line in Coconut source)
    c = await fresh("c")  #226 (line in Coconut source)
    before = await equivalent(a, b)  #227 (line in Coconut source)
    await union(a, b)  #228 (line in Coconut source)
    await union(a, b)  #229 (line in Coconut source)
    after = await equivalent(a, b)  #230 (line in Coconut source)
    apart = await equivalent(a, c)  #231 (line in Coconut source)
    name = await descriptor(a)  #232 (line in Coconut source)
    await union_(c, b, lambda x, y: IO.__pure__(x + y))  #233 (line in Coconut source)
    await modifyDescriptor(a, ((lambda _coconut_obj: _coconut_obj.upper()) if TYPE_CHECKING else _coconut.operator.methodcaller("upper")))  #234 (line in Coconut source)
    names = await mapM(descriptor, [a, b, c])  #235 (line in Coconut source)
    one = await mapM(repr, [a, b, c])  #236 (line in Coconut source)
    extra = await mapM(redundant, [a, b, c])  #237 (line in Coconut source)
    return pure(  #238 (line in Coconut source)
        (before, after, apart, name, names, len({id(p.link) for p in one}), sum(extra)))  #239 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(example)  #222 (line in Coconut source)


def test_union_find() -> None:  #243 (line in Coconut source)
    assert unIO(example()) == (False, True, False, "b", ["CB", "CB", "CB"], 1, 2)  #244 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_union_find)  #243 (line in Coconut source)


@_coconut_tco  #247 (line in Coconut source)
def components(size: int, edges: _coconut.typing.Sequence[(_coconut.typing.Tuple[int, int])]) -> T.List[int]:  #247 (line in Coconut source)
    @do  #248 (line in Coconut source)
    async def joined() -> ST[T.List[int]]:  #249 (line in Coconut source)
        points = await mapM(fresh, range(size))  #250 (line in Coconut source)
        await mapM_(lambda edge: union(points[edge[0]], points[edge[1]]), edges)  #251 (line in Coconut source)
        return mapM(descriptor, points)  #252 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(joined, None, lambda: {"ST": lambda: ST, "T": lambda: T, "int": lambda: int})  #248 (line in Coconut source)


    return _coconut_tail_call_of(runST)(joined())  #254 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(components)  #247 (line in Coconut source)


def test_components() -> None:  #257 (line in Coconut source)
    found = components(7, [(0, 1), (2, 3), (1, 3), (5, 6)])  #258 (line in Coconut source)
    assert (  #259 (line in Coconut source)
        [found[0],] * 4 == found[:4] and len({*found}) == 3 and found[5] == found[6] == 6)  #260 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_components)  #257 (line in Coconut source)


def test_pure_union_find() -> None:  #264 (line in Coconut source)
    supply, (a, b, c) = Pure.freshes(Pure.newPointSupply(), "abc")  #265 (line in Coconut source)
    joined = Pure.union(supply, a, b)  #266 (line in Coconut source)
    assert (  #267 (line in Coconut source)
        Pure.equivalent(joined, a, b)  #268 (line in Coconut source)
        and not Pure.equivalent(supply, a, b)  #269 (line in Coconut source)
        and not Pure.equivalent(joined, a, c))  #270 (line in Coconut source)
    assert Pure.descriptor(joined, a) == "b" and Pure.repr(joined, a) == Pure.repr(  #272 (line in Coconut source)
        joined, b)  #273 (line in Coconut source)
    everything = Pure.union(joined, c, a)  #275 (line in Coconut source)
    assert Pure.equivalent(everything, b, c) and Pure.descriptor(everything, c) == "b"  #276 (line in Coconut source)
    assert Pure.union(everything, a, c) is everything  #277 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_pure_union_find)  #264 (line in Coconut source)
