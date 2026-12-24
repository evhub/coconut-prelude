#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xe7c4c01e

# Compiled with Coconut version 3.4.0-post_dev37
# This file was compiled from ../../prelude-source/tests/test_monoid_extras.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Tests for the monoid-extras, dual-tree, and union-find packages."""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev37', '39', True)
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
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_SupportsLt, _coconut_SupportsLe, _coconut_SupportsGt, _coconut_SupportsGe, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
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
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #3 (line in Coconut source)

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
from prelude.Data.Monoid.Cut import Cut  #30 (line in Coconut source)
from prelude.Data.Monoid.Cut import Cuts  #30 (line in Coconut source)
from prelude.Data.Monoid.Cut import Uncut  #30 (line in Coconut source)
from prelude.Data.Monoid.Cut import cut  #30 (line in Coconut source)
from prelude.Data.Monoid.Deletable import Deletable  #31 (line in Coconut source)
from prelude.Data.Monoid.Deletable import deleteL  #31 (line in Coconut source)
from prelude.Data.Monoid.Deletable import deleteR  #31 (line in Coconut source)
from prelude.Data.Monoid.Deletable import toDeletable  #31 (line in Coconut source)
from prelude.Data.Monoid.Deletable import unDelete  #31 (line in Coconut source)
from prelude.Data.Monoid.Endomorphism import Endomorphism  #32 (line in Coconut source)
from prelude.Data.Monoid.Inf import NegFinite  #33 (line in Coconut source)
from prelude.Data.Monoid.Inf import NegInfinity  #33 (line in Coconut source)
from prelude.Data.Monoid.Inf import PosFinite  #33 (line in Coconut source)
from prelude.Data.Monoid.Inf import PosInfinity  #33 (line in Coconut source)
from prelude.Data.Monoid.Inf import maximum  #33 (line in Coconut source)
from prelude.Data.Monoid.Inf import minimum  #33 (line in Coconut source)
from prelude.Data.Monoid.Recommend import Commit  #41 (line in Coconut source)
from prelude.Data.Monoid.Recommend import Recommend  #41 (line in Coconut source)
from prelude.Data.Monoid.Recommend import getRecommend  #41 (line in Coconut source)
from prelude.Data.Monoid.SemiDirectProduct import Semi  #42 (line in Coconut source)
from prelude.Data.Monoid.SemiDirectProduct import embed  #42 (line in Coconut source)
from prelude.Data.Monoid.SemiDirectProduct import inject  #42 (line in Coconut source)
from prelude.Data.Monoid.SemiDirectProduct import tag  #42 (line in Coconut source)
from prelude.Data.Monoid.Split import M  #43 (line in Coconut source)
from prelude.Data.Monoid.Split import Splits  #43 (line in Coconut source)
from prelude.Data.Monoid.Split import split  #43 (line in Coconut source)
from prelude.Data.Monoid.Split import unsplit  #43 (line in Coconut source)
from prelude.Data.Tree.DUAL import annot  #44 (line in Coconut source)
from prelude.Data.Tree.DUAL import applyD  #44 (line in Coconut source)
from prelude.Data.Tree.DUAL import applyUpost  #44 (line in Coconut source)
from prelude.Data.Tree.DUAL import applyUpre  #44 (line in Coconut source)
from prelude.Data.Tree.DUAL import empty  #44 (line in Coconut source)
from prelude.Data.Tree.DUAL import flatten  #44 (line in Coconut source)
from prelude.Data.Tree.DUAL import foldDUAL  #44 (line in Coconut source)
from prelude.Data.Tree.DUAL import getU  #44 (line in Coconut source)
from prelude.Data.Tree.DUAL import leaf  #44 (line in Coconut source)
from prelude.Data.Tree.DUAL import leafU  #44 (line in Coconut source)
from prelude.Data.Tree.DUAL import mapU  #44 (line in Coconut source)
from prelude.Data.UnionFind.IO import descriptor  #57 (line in Coconut source)
from prelude.Data.UnionFind.IO import equivalent  #57 (line in Coconut source)
from prelude.Data.UnionFind.IO import fresh  #57 (line in Coconut source)
from prelude.Data.UnionFind.IO import modifyDescriptor  #57 (line in Coconut source)
from prelude.Data.UnionFind.IO import redundant  #57 (line in Coconut source)
from prelude.Data.UnionFind.IO import repr  #57 (line in Coconut source)
from prelude.Data.UnionFind.IO import union  #57 (line in Coconut source)
from prelude.Data.UnionFind.IO import union_  #57 (line in Coconut source)


def test_act() -> None:  #60 (line in Coconut source)
    assert act(Endo(_coconut_partial((_coconut.operator.add), 1)), 2) == 3  #61 (line in Coconut source)
    assert act([Endo((_coconut_complex_partial(_coconut.operator.mul, {1: 2}, 2, ()))), Endo((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())))], 5) == 12  #62 (line in Coconut source)
    assert act(3, Sum(4)) == Sum(7) and act(3, Product(4)) == Product(12)  #63 (line in Coconut source)
    assert act(Just(3), Sum(4)) == Sum(7) and act(nothing, 4) == 4 and act((), 4) == 4 and act(mempty, 4) == 4  #64 (line in Coconut source)
    assert act(First(Just(1)), 2) == 1 and act(First(nothing), 2) == 2  #65 (line in Coconut source)
    assert act([1,], Regular([2,])) == Regular([1, 2])  #66 (line in Coconut source)
    with pytest.raises(TypeError):  #67 (line in Coconut source)
        act("a", 1)  #68 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_act)  #60 (line in Coconut source)


CUTS = [Uncut("a"), Uncut(""), Cuts("b", "c"), cut, Cuts("", "d")]  #71 (line in Coconut source)
SPLITS = [M("a"), M(""), Splits("b", "c"), split, Splits("", "d")]  #72 (line in Coconut source)
DELETABLES = [toDeletable("a"), toDeletable("b"), deleteL, deleteR, Deletable(2, "c", 1)]  #73 (line in Coconut source)
RECOMMENDED = [Recommend("a"), Commit("b"), Recommend("c"), Commit("d")]  #74 (line in Coconut source)
SEMIS = [tag([1, 2], Endo(_coconut_base_compose(_coconut_builtin_partial(map, (_coconut_complex_partial(_coconut.operator.mul, {1: 2}, 2, ()))), (list, 0, False)))), inject([5,]), embed(Endo(_coconut_base_compose(_coconut_builtin_partial(map, (_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ()))), (list, 0, False))))]  #75 (line in Coconut source)


@pytest.mark.parametrize("xs", [CUTS, SPLITS, DELETABLES, RECOMMENDED])  #78 (line in Coconut source)
def test_monoid_laws(xs) -> None:  #79 (line in Coconut source)
    assert all(((_coconut_op_U3c_U3e)(((_coconut_op_U3c_U3e)(x, y)), z) == (_coconut_op_U3c_U3e)(x, ((_coconut_op_U3c_U3e)(y, z))) for x in xs for y in xs for z in xs))  #80 (line in Coconut source)
    assert all(((_coconut_op_U3c_U3e)(mempty, x) == x == (_coconut_op_U3c_U3e)(x, mempty) for x in xs))  #81 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_monoid_laws)  #78 (line in Coconut source)


def test_cut_split_deletable_recommend() -> None:  #84 (line in Coconut source)
    assert (_coconut_op_U3c_U3e)((_coconut_op_U3c_U3e)((_coconut_op_U3c_U3e)((_coconut_op_U3c_U3e)(Uncut("abc"), cut), Uncut("x")), cut), Uncut("de")) == Cuts("abc", "de")  #85 (line in Coconut source)
    assert read(show(Cuts(1, 2)), Cut[int]) == Cuts(1, 2)  #86 (line in Coconut source)
    assert (_coconut_op_U3c_U3e)((_coconut_op_U3c_U3e)(M("ab"), split), M("cd")) == Splits("ab", "cd")  #87 (line in Coconut source)
    assert unsplit((_coconut_op_U3c_U3e)((_coconut_op_U3c_U3e)(M("ab"), split), M("cd"))) == "abcd"  #88 (line in Coconut source)
    assert act(Splits(Endo((_coconut_complex_partial(_coconut.operator.mul, {1: 2}, 2, ()))), Endo((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())))), 5) == 12  #89 (line in Coconut source)
    parts = (toDeletable("a"), deleteL, toDeletable("b"), deleteR, toDeletable("c"))  #90 (line in Coconut source)
    assert unDelete(mconcat(parts)) == "ac"  #91 (line in Coconut source)
    assert getRecommend((_coconut_op_U3c_U3e)((_coconut_op_U3c_U3e)((_coconut_op_U3c_U3e)(Recommend([1,]), Commit([2,])), Recommend([3,])), Commit([4,]))) == [2, 4]  #92 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_cut_split_deletable_recommend)  #84 (line in Coconut source)


def test_semi() -> None:  #95 (line in Coconut source)
    def flat(x: Semi) -> T.Any:  #96 (line in Coconut source)
        return (x.value, act(x.action, [10,]))  #96 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(flat, None, lambda: {"Semi": lambda: Semi, "T": lambda: T})  #96 (line in Coconut source)


    assert all((flat((_coconut_op_U3c_U3e)(((_coconut_op_U3c_U3e)(x, y)), z)) == flat((_coconut_op_U3c_U3e)(x, ((_coconut_op_U3c_U3e)(y, z)))) for x in SEMIS for y in SEMIS for z in SEMIS))  #97 (line in Coconut source)
    assert flat((_coconut_op_U3c_U3e)(SEMIS[0], SEMIS[1])) == ([1, 2, 10], [20,])  #98 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_semi)  #95 (line in Coconut source)


def test_coproduct() -> None:  #101 (line in Coconut source)
    both = (_coconut_op_U3c_U3e)((_coconut_op_U3c_U3e)((_coconut_op_U3c_U3e)(inL("a"), inR([1,])), inR([2,])), inL("b"))  #102 (line in Coconut source)
    assert toAltList(both) == [Left("a"), Right([1, 2]), Left("b")]  #103 (line in Coconut source)
    assert killR(both) == "ab" and killL(both) == [1, 2]  #104 (line in Coconut source)
    assert (_coconut_op_U3c_U3e)((_coconut_op_U3c_U3e)(inL("a"), inR([])), inL("b")) == inL("ab") != both  #105 (line in Coconut source)
    assert inL("") == (asTypeOf)(mempty, both) == Coproduct(())  #106 (line in Coconut source)
# moving the functions to the left has them act on what they pass
    doubled = (_coconut_op_U3c_U3e)((_coconut_op_U3c_U3e)(inR([1,]), inL(Endo(lambda xs: [x * 2 for x in xs]))), inR([3,]))  #108 (line in Coconut source)
    action, xs = untangle(doubled)  #109 (line in Coconut source)
    assert xs == [1, 6] and act(action, [5,]) == [10,]  #110 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_coproduct)  #101 (line in Coconut source)


def test_inf() -> None:  #113 (line in Coconut source)
    assert minimum([3, 1, 2]) == PosFinite(1) and minimum([]) == PosInfinity()  #114 (line in Coconut source)
    assert maximum([3, 1, 2]) == NegFinite(3) and maximum([]) == NegInfinity()  #115 (line in Coconut source)
    assert (_coconut_op_U3c_U3e)((_coconut_op_U3c_U3e)(PosFinite(3), PosFinite(1)), PosInfinity()) == PosFinite(1)  #116 (line in Coconut source)
    assert PosFinite(10**9) < PosInfinity() and NegInfinity() < NegFinite(-(10**9))  #117 (line in Coconut source)
    assert PosFinite(3).__bind__(lambda x: PosFinite(x + 1)) == PosFinite(4)  #118 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_inf)  #113 (line in Coconut source)


def test_endomorphism() -> None:  #121 (line in Coconut source)
    f = (_coconut_op_U3c_U3e)((_coconut_op_U3c_U3e)(Endomorphism((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ()))), Endomorphism((_coconut_complex_partial(_coconut.operator.mul, {1: 2}, 2, ())))), mempty)  #122 (line in Coconut source)
    assert f.getEndomorphism(5) == 11  #123 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_endomorphism)  #121 (line in Coconut source)


@_coconut_tco  #126 (line in Coconut source)
def double(x: Sum) -> Sum:  #126 (line in Coconut source)
    return _coconut_tail_call_of(Sum)(x.getSum * 2)  #126 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(double)  #126 (line in Coconut source)


def test_dual() -> None:  #129 (line in Coconut source)
    t = (_coconut_op_U3c_U3e)(applyD(Endo(double), (_coconut_op_U3c_U3e)(leaf(Sum(1), "a"), leaf(Sum(2), "b"))), leaf(Sum(10), "c"))  #130 (line in Coconut source)
    assert getU(t) == Just(Sum(16)) and getU(empty) == nothing  #131 (line in Coconut source)
    assert [(x, act(d, Sum(1))) for x, d in flatten(t)] == [("a", Sum(2)), ("b", Sum(2)), ("c", Sum(1))]  #132 (line in Coconut source)
    assert getU((_coconut_op_U3c_U3e)(applyUpre(Sum(5), t), leafU(Sum(1)))) == Just(Sum(22)) == getU(applyUpost(Sum(6), t))  #133 (line in Coconut source)
    assert getU(applyD(Endo(double), applyD(Endo(double), t))) == Just(Sum(64))  #134 (line in Coconut source)
    assert getU(mapU((lambda x: (x, "u")), t)) == Just((Sum(16), "u"))  #135 (line in Coconut source)
    assert [x for x, _ in flatten((fmap)(str.upper, t))] == ["A", "B", "C"]  #136 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_dual)  #129 (line in Coconut source)


def test_fold_dual() -> None:  #139 (line in Coconut source)
    t = annot("top", (_coconut_op_U3c_U3e)(applyD("x", (_coconut_op_U3c_U3e)(leaf((), 1), applyD("y", (_coconut_op_U3c_U3e)(annot("in", leaf((), 2)), leafU(()))))), leaf((), 3)))  #140 (line in Coconut source)
# (annotations that go up are all (), which anything can act on)
    folded = foldDUAL(  #142 (line in Coconut source)
        (lambda d, x: f"{x}:" + ((_coconut_op_U3c_U3e)(d, ""))),  #143 (line in Coconut source)
        "-",  #144 (line in Coconut source)
        (lambda rs: "[" + " ".join(rs) + "]"),  #145 (line in Coconut source)
        (lambda d, r: f"{d}({r})"),  #146 (line in Coconut source)
        (lambda a, r: f"{a}<{r}>"),  #147 (line in Coconut source)
        t)  #148 (line in Coconut source)
    assert folded == Just("top<[x([1:x y([in<2:xy> -])]) 3:]>")  #150 (line in Coconut source)
    assert foldDUAL((lambda _, x: x), 0, (lambda rs: sum(rs)), (lambda _, r: r), (lambda _, r: r), empty) == nothing  #151 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_fold_dual)  #139 (line in Coconut source)


def test_deep_dual() -> None:  #154 (line in Coconut source)
# neither a long row of trees nor a deep one runs out of stack
    row = reduce((_coconut_op_U3c_U3e), (leaf(Sum(1), i) for i in range(3000)), empty)  #156 (line in Coconut source)
    deep = reduce(lambda t, i: annot(i, t), range(3000), row)  #157 (line in Coconut source)
    assert foldDUAL((lambda _, _x: 1), 0, (lambda rs: sum(rs)), (lambda _, r: r), (lambda _, r: r + 1), deep) == Just(6000)  #158 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_deep_dual)  #154 (line in Coconut source)


@do  #161 (line in Coconut source)
async def example() -> IO[T.Any]:  #162 (line in Coconut source)
    a = await fresh("a")  #163 (line in Coconut source)
    b = await fresh("b")  #164 (line in Coconut source)
    c = await fresh("c")  #165 (line in Coconut source)
    before = await equivalent(a, b)  #166 (line in Coconut source)
    await union(a, b)  #167 (line in Coconut source)
    await union(a, b)  #168 (line in Coconut source)
    after = await equivalent(a, b)  #169 (line in Coconut source)
    apart = await equivalent(a, c)  #170 (line in Coconut source)
    name = await descriptor(a)  #171 (line in Coconut source)
    await union_(c, b, lambda x, y: IO.__pure__(x + y))  #172 (line in Coconut source)
    await modifyDescriptor(a, ((lambda _coconut_obj: _coconut_obj.upper()) if TYPE_CHECKING else _coconut.operator.methodcaller("upper")))  #173 (line in Coconut source)
    names = await mapM(descriptor, [a, b, c])  #174 (line in Coconut source)
    one = await mapM(repr, [a, b, c])  #175 (line in Coconut source)
    extra = await mapM(redundant, [a, b, c])  #176 (line in Coconut source)
    return pure((before, after, apart, name, names, len({id(p.link) for p in one}), sum(extra)))  #177 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(example)  #161 (line in Coconut source)


def test_union_find() -> None:  #180 (line in Coconut source)
    assert unIO(example()) == (False, True, False, "b", ["CB", "CB", "CB"], 1, 2)  #181 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_union_find)  #180 (line in Coconut source)


@_coconut_tco  #184 (line in Coconut source)
def components(size: int, edges: _coconut.typing.Sequence[(_coconut.typing.Tuple[int, int])]) -> T.List[int]:  #184 (line in Coconut source)
    @do  #185 (line in Coconut source)
    async def joined() -> ST[T.List[int]]:  #186 (line in Coconut source)
        points = await mapM(fresh, range(size))  #187 (line in Coconut source)
        await mapM_(lambda edge: union(points[edge[0]], points[edge[1]]), edges)  #188 (line in Coconut source)
        return mapM(descriptor, points)  #189 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(joined, None, lambda: {"ST": lambda: ST, "T": lambda: T, "int": lambda: int})  #185 (line in Coconut source)


    return _coconut_tail_call_of(runST)(joined())  #191 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(components)  #184 (line in Coconut source)


def test_components() -> None:  #194 (line in Coconut source)
    found = components(7, [(0, 1), (2, 3), (1, 3), (5, 6)])  #195 (line in Coconut source)
    assert [found[0],] * 4 == found[:4] and len({*found}) == 3 and found[5] == found[6] == 6  #196 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_components)  #194 (line in Coconut source)


def test_pure_union_find() -> None:  #199 (line in Coconut source)
    supply, (a, b, c) = Pure.freshes(Pure.newPointSupply(), "abc")  #200 (line in Coconut source)
    joined = Pure.union(supply, a, b)  #201 (line in Coconut source)
    assert Pure.equivalent(joined, a, b) and not Pure.equivalent(supply, a, b) and not Pure.equivalent(joined, a, c)  #202 (line in Coconut source)
    assert Pure.descriptor(joined, a) == "b" and Pure.repr(joined, a) == Pure.repr(joined, b)  #203 (line in Coconut source)
    everything = Pure.union(joined, c, a)  #204 (line in Coconut source)
    assert Pure.equivalent(everything, b, c) and Pure.descriptor(everything, c) == "b"  #205 (line in Coconut source)
    assert Pure.union(everything, a, c) is everything  #206 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_pure_union_find)  #199 (line in Coconut source)
