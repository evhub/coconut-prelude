#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x943ac88a

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../prelude-source/tests/test_lattices.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Tests of Algebra.Lattice and the modules around it: the laws of the lattices
package's own tests, on every combination of a few values.
"""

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



from itertools import product  #6 (line in Coconut source)

import pytest  #8 (line in Coconut source)

from prelude import Left  #10 (line in Coconut source)
from prelude import Right  #10 (line in Coconut source)
from prelude import mconcat  #10 (line in Coconut source)
from prelude import mempty  #10 (line in Coconut source)
from prelude.Algebra.Heyting import iff  #11 (line in Coconut source)
from prelude.Algebra.Heyting import implies  #11 (line in Coconut source)
from prelude.Algebra.Heyting import neg  #11 (line in Coconut source)
from prelude.Algebra.Lattice import Join  #12 (line in Coconut source)
from prelude.Algebra.Lattice import Meet  #12 (line in Coconut source)
from prelude.Algebra.Lattice import bottom  #12 (line in Coconut source)
from prelude.Algebra.Lattice import fromBool  #12 (line in Coconut source)
from prelude.Algebra.Lattice import gfp  #12 (line in Coconut source)
from prelude.Algebra.Lattice import join  #12 (line in Coconut source)
from prelude.Algebra.Lattice import joinLeq  #12 (line in Coconut source)
from prelude.Algebra.Lattice import joins  #12 (line in Coconut source)
from prelude.Algebra.Lattice import joins1  #12 (line in Coconut source)
from prelude.Algebra.Lattice import lfp  #12 (line in Coconut source)
from prelude.Algebra.Lattice import lfpFrom  #12 (line in Coconut source)
from prelude.Algebra.Lattice import meet  #12 (line in Coconut source)
from prelude.Algebra.Lattice import meetLeq  #12 (line in Coconut source)
from prelude.Algebra.Lattice import meets  #12 (line in Coconut source)
from prelude.Algebra.Lattice import meets1  #12 (line in Coconut source)
from prelude.Algebra.Lattice import top  #12 (line in Coconut source)
from prelude.Algebra.Lattice.Divisibility import Divisibility  #30 (line in Coconut source)
from prelude.Algebra.Lattice.Dropped import Drop  #31 (line in Coconut source)
from prelude.Algebra.Lattice.Dropped import foldDropped  #31 (line in Coconut source)
from prelude.Algebra.Lattice.Dropped import retractDropped  #31 (line in Coconut source)
from prelude.Algebra.Lattice.Levitated import Levitate  #32 (line in Coconut source)
from prelude.Algebra.Lattice.Levitated import foldLevitated  #32 (line in Coconut source)
from prelude.Algebra.Lattice.Levitated import retractLevitated  #32 (line in Coconut source)
from prelude.Algebra.Lattice.Lexicographic import Lexicographic  #33 (line in Coconut source)
from prelude.Algebra.Lattice.Lifted import Lift  #34 (line in Coconut source)
from prelude.Algebra.Lattice.Lifted import foldLifted  #34 (line in Coconut source)
from prelude.Algebra.Lattice.Lifted import retractLifted  #34 (line in Coconut source)
from prelude.Algebra.Lattice.M2 import M2  #35 (line in Coconut source)
from prelude.Algebra.Lattice.M2 import M2a  #35 (line in Coconut source)
from prelude.Algebra.Lattice.M2 import M2b  #35 (line in Coconut source)
from prelude.Algebra.Lattice.M2 import M2i  #35 (line in Coconut source)
from prelude.Algebra.Lattice.M2 import M2o  #35 (line in Coconut source)
from prelude.Algebra.Lattice.M2 import fromSetBool  #35 (line in Coconut source)
from prelude.Algebra.Lattice.M2 import toSetBool  #35 (line in Coconut source)
from prelude.Algebra.Lattice.M3 import M3  #36 (line in Coconut source)
from prelude.Algebra.Lattice.M3 import M3a  #36 (line in Coconut source)
from prelude.Algebra.Lattice.M3 import M3b  #36 (line in Coconut source)
from prelude.Algebra.Lattice.M3 import M3c  #36 (line in Coconut source)
from prelude.Algebra.Lattice.N5 import N5  #37 (line in Coconut source)
from prelude.Algebra.Lattice.N5 import N5a  #37 (line in Coconut source)
from prelude.Algebra.Lattice.N5 import N5b  #37 (line in Coconut source)
from prelude.Algebra.Lattice.N5 import N5c  #37 (line in Coconut source)
from prelude.Algebra.Lattice.Op import Op  #38 (line in Coconut source)
from prelude.Algebra.Lattice.Ordered import Ordered  #39 (line in Coconut source)
from prelude.Algebra.Lattice.Wide import Middle  #40 (line in Coconut source)
from prelude.Algebra.Lattice.ZeroHalfOne import Half  #41 (line in Coconut source)
from prelude.Algebra.Lattice.ZeroHalfOne import One  #41 (line in Coconut source)
from prelude.Algebra.Lattice.ZeroHalfOne import Zero  #41 (line in Coconut source)
from prelude.Algebra.Lattice.ZeroHalfOne import ZeroHalfOne  #41 (line in Coconut source)
from prelude.Algebra.PartialOrd import comparable  #42 (line in Coconut source)
from prelude.Algebra.PartialOrd import gfpFrom  #42 (line in Coconut source)
from prelude.Algebra.PartialOrd import leq  #42 (line in Coconut source)
from prelude.Algebra.PartialOrd import partialOrdEq  #42 (line in Coconut source)
from prelude.Data.Monoid import All  #43 (line in Coconut source)
from prelude.Data.Monoid import Any  #43 (line in Coconut source)
from prelude.base.classes import asTypeOf  #44 (line in Coconut source)
from prelude.base.enum import enumFrom  #45 (line in Coconut source)
from prelude.base.enum import minBound  #45 (line in Coconut source)
from prelude.tests.helpers import raised  #46 (line in Coconut source)
import prelude.Algebra.Heyting.Free as Heyting  #47 (line in Coconut source)
import prelude.Algebra.Lattice.Dropped as D  #48 (line in Coconut source)
import prelude.Algebra.Lattice.Free as Free  #49 (line in Coconut source)
import prelude.Algebra.Lattice.Levitated as V  #50 (line in Coconut source)
import prelude.Algebra.Lattice.Lifted as L  #51 (line in Coconut source)
import prelude.Algebra.Lattice.Wide as W  #52 (line in Coconut source)
import prelude.Algebra.PartialOrd as PartialOrd  #53 (line in Coconut source)


def _all(tp):  #56 (line in Coconut source)
    return list(enumFrom(minBound(tp)))  #56 (line in Coconut source)



_sets = [frozenset(), frozenset({1}), frozenset({2}), frozenset({1, 2, 3})]  #59 (line in Coconut source)
_bool_sets = [  #60 (line in Coconut source)
    frozenset(), frozenset({True}), frozenset({False}), frozenset({True, False})]  #61 (line in Coconut source)
_ordered = [Ordered(n) for n in (1, 2, 5)]  #63 (line in Coconut source)
_maps = [_coconut_frozendict(), _coconut_frozendict({1: Ordered(3)}), _coconut_frozendict({1: Ordered(2), 2: Ordered(5)}), _coconut_frozendict({3: Ordered(1)})]  #64 (line in Coconut source)
_heyting_ab = [Heyting.liftFree("a"), Heyting.liftFree("b")]  #65 (line in Coconut source)
_heyting = [  #66 (line in Coconut source)
    *_heyting_ab,  #67 (line in Coconut source)
    implies(*_heyting_ab),  #68 (line in Coconut source)
    _heyting_ab[0] & _heyting_ab[1],  #69 (line in Coconut source)
    neg(_heyting_ab[0]),  #70 (line in Coconut source)
    Heyting.Free.__top__(), Heyting.Free.__bottom__()]  #71 (line in Coconut source)

#: values of each lattice, and which laws they have
_lattices = {  #75 (line in Coconut source)
    "M3": (_all(M3), "bounded modular"),  #76 (line in Coconut source)
    "M2": (_all(M2), "bounded modular distributive heyting deMorgan boolean"),  #77 (line in Coconut source)
    "N5": (_all(N5), "bounded"),  #78 (line in Coconut source)
    "bool": ([False, True], "bounded modular distributive heyting deMorgan boolean"),  #79 (line in Coconut source)
    "unit": ([(),], "bounded modular distributive"),  #80 (line in Coconut source)
    "ZeroHalfOne": (_all(ZeroHalfOne), "bounded modular distributive heyting deMorgan"),  #81 (line in Coconut source)
    "sets": (_sets, "bottom modular distributive"),  #82 (line in Coconut source)
    "mappings": (_maps, "bottom modular distributive"),  #83 (line in Coconut source)
    "Ordered": (_ordered, "modular distributive"),  #84 (line in Coconut source)
    "Ordered bools": (  #85 (line in Coconut source)
        [Ordered(False), Ordered(True)],  #86 (line in Coconut source)
        "bounded modular distributive heyting deMorgan boolean"),  #87 (line in Coconut source)
    "Divisibility": (  #89 (line in Coconut source)
        [Divisibility(n) for n in (1, 2, 3, 4, 6, 12, 5)], "bottom modular distributive"),  #90 (line in Coconut source)
    "tuples": (list(product([False, True], _all(M2))), "bounded modular distributive"),  #92 (line in Coconut source)
    "Either": (  #93 (line in Coconut source)
        [Left(x) for x in _all(M2)] + [Right(x) for x in (False, True)],  #94 (line in Coconut source)
        "bounded modular distributive"),  #95 (line in Coconut source)
    "Lifted": ([L.Bottom(), *map(Lift, _all(M2))], "bounded modular distributive"),  #97 (line in Coconut source)
    "Dropped": ([D.Top(), *map(Drop, _all(M2))], "bounded modular distributive"),  #98 (line in Coconut source)
    "Levitated": (  #99 (line in Coconut source)
        [V.Top(), V.Bottom(), *map(Levitate, _ordered)], "bounded modular distributive"),  #100 (line in Coconut source)
    "Wide": ([W.Top(), W.Bottom(), Middle(1), Middle(2)], "bounded modular"),  #102 (line in Coconut source)
    "Lexicographic": (  #103 (line in Coconut source)
        [Lexicographic(x, y) for x, y in product(_all(M2), _all(M2))], "bounded"),  #104 (line in Coconut source)
    "Lexicographic of a chain": (  #106 (line in Coconut source)
        [Lexicographic(x, y) for x, y in product([False, True], _all(M2))],  #107 (line in Coconut source)
        "bounded modular"),  #108 (line in Coconut source)
    "Op": ([Op(x) for x in _all(N5)], "bounded"),  #110 (line in Coconut source)
    "All": (  #111 (line in Coconut source)
        [All(True), All(False)], "bounded modular distributive heyting deMorgan boolean"),  #112 (line in Coconut source)
    "Any": (  #114 (line in Coconut source)
        [Any(True), Any(False)], "bounded modular distributive heyting deMorgan boolean"),  #115 (line in Coconut source)
    "free": ([  #117 (line in Coconut source)
            Free.liftFree("a"),  #119 (line in Coconut source)
            Free.liftFree("b"),  #120 (line in Coconut source)
            Free.liftFree("a") & Free.liftFree("b")],  #121 (line in Coconut source)
        "modular distributive"),  #123 (line in Coconut source)
    "formulas": (_heyting, "bounded modular distributive heyting")}  #125 (line in Coconut source)


@_coconut_tco  #129 (line in Coconut source)
def _having(law):  #129 (line in Coconut source)
    return _coconut_tail_call_of(pytest.mark.parametrize)(  #129 (line in Coconut source)
        "xs", [xs for xs, laws in _lattices.values() if law in laws.split()],  #130 (line in Coconut source)
        ids=[name for name, (_, laws) in _lattices.items() if law in laws.split()])  #131 (line in Coconut source)



@pytest.mark.parametrize("xs", [xs for xs, _ in _lattices.values()], ids=list(_lattices))  #135 (line in Coconut source)
def test_lattice_laws(xs):  #136 (line in Coconut source)
    for_two = list(product(xs, xs))  #137 (line in Coconut source)
    for_three = list(product(xs, xs, xs))  #138 (line in Coconut source)
    assert all((leq(x, x) and join(x, x) == meet(x, x) == x for x in xs))  #139 (line in Coconut source)
    assert (  #140 (line in Coconut source)
        [(x, y) for x, y in for_two if not leq(x, y) == joinLeq(x, y) == meetLeq(x, y)]  #141 (line in Coconut source)
        == [])  #142 (line in Coconut source)
    assert [(x, y) for x, y in for_two if leq(x, y) and leq(y, x) and x != y] == []  #144 (line in Coconut source)
    assert ([  #145 (line in Coconut source)
            (x, y)  #147 (line in Coconut source)
            for x, y in for_two  #148 (line in Coconut source)
            if join(x, y) != join(y, x) or meet(x, y) != meet(y, x)]  #149 (line in Coconut source)
        == [])  #151 (line in Coconut source)
    assert ([  #153 (line in Coconut source)
            (x, y)  #155 (line in Coconut source)
            for x, y in for_two  #156 (line in Coconut source)
            if meet(x, join(x, y)) != x or join(x, meet(x, y)) != x]  #157 (line in Coconut source)
        == [])  #159 (line in Coconut source)
    assert (  #161 (line in Coconut source)
        [(x, y) for x, y in for_two if comparable(x, y) != (leq(x, y) or leq(y, x))]  #162 (line in Coconut source)
        == [])  #163 (line in Coconut source)
    assert [  #165 (line in Coconut source)
        (x, y, z) for x, y, z in for_three  #166 (line in Coconut source)
        if join(x, join(y, z)) != join(join(x, y), z) or meet(x, meet(y, z)) != meet(  #167 (line in Coconut source)
            meet(x, y), z)  #168 (line in Coconut source)
        ] == []  #170 (line in Coconut source)



@_having("modular")  #173 (line in Coconut source)
def test_modular(xs):  #174 (line in Coconut source)
    assert [  #175 (line in Coconut source)
        (x, y, z)  #176 (line in Coconut source)
        for x, y, z in product(xs, xs, xs)  #177 (line in Coconut source)
        if join(meet(y, join(x, z)), z) != meet(join(y, z), join(x, z))  #178 (line in Coconut source)
        ] == []  #179 (line in Coconut source)



@_having("distributive")  #182 (line in Coconut source)
def test_distributive(xs):  #183 (line in Coconut source)
    assert [  #184 (line in Coconut source)
        (x, y, z) for x, y, z in product(xs, xs, xs)  #185 (line in Coconut source)
        if meet(x, join(y, z)) != join(meet(x, y), meet(x, z)) or join(  #186 (line in Coconut source)
            x, meet(y, z)  #187 (line in Coconut source)
        ) != meet(join(x, y), join(x, z))  #188 (line in Coconut source)
        ] == []  #189 (line in Coconut source)



def test_not_distributive():  #192 (line in Coconut source)
    a, b, c = M3a(), M3b(), M3c()  #193 (line in Coconut source)
    assert a & (b | c) != (a & b) | (a & c)  #194 (line in Coconut source)
    # N5 isn't even modular
    assert any(  #196 (line in Coconut source)
        ((y & (x | z)) | z != (y | z) & (x | z)  #197 (line in Coconut source)
        for x, y, z in product([N5a(), N5b(), N5c()], repeat=3)))  #198 (line in Coconut source)



@pytest.mark.parametrize(  #202 (line in Coconut source)
    "name", [name for name, (_, laws) in _lattices.items() if "bo" in laws.split()[0]])  #203 (line in Coconut source)
def test_bounded(name):  #205 (line in Coconut source)
    xs, laws = _lattices[name]  #206 (line in Coconut source)
    assert all(  #207 (line in Coconut source)
        (join(bottom, x) == join(x, bottom) == x and leq(meet(bottom, x), x) for x in xs))  #208 (line in Coconut source)
    assert all((meet(x, bottom) == (asTypeOf)(bottom, x) for x in xs))  #210 (line in Coconut source)
    if "bounded" in laws.split():  #211 (line in Coconut source)
        assert all(  #212 (line in Coconut source)
            (meet(top, x) == meet(x, top) == x and join(x, top) == (asTypeOf)(top, x)  #213 (line in Coconut source)
            for x in xs))  #214 (line in Coconut source)



@_having("heyting")  #218 (line in Coconut source)
def test_heyting(xs):  #219 (line in Coconut source)
    for_two = list(product(xs, xs))  #220 (line in Coconut source)
    assert ([  #221 (line in Coconut source)
            (x, y)  #223 (line in Coconut source)
            for x, y in for_two  #224 (line in Coconut source)
            if meet(x, implies(x, y)) != meet(x, y) or meet(y, implies(x, y)) != y]  #225 (line in Coconut source)
        == [])  #227 (line in Coconut source)
    assert (  #229 (line in Coconut source)
        [(x, y) for x, y in for_two if iff(x, y) != meet(implies(x, y), implies(y, x))]  #230 (line in Coconut source)
        == [])  #231 (line in Coconut source)
    assert [(x, y) for x, y in for_two if neg(join(x, y)) != meet(neg(x), neg(y))] == []  #233 (line in Coconut source)
    assert (  #234 (line in Coconut source)
        [(x, y) for x, y in for_two if not leq(join(neg(x), neg(y)), neg(meet(x, y)))]  #235 (line in Coconut source)
        == [])  #236 (line in Coconut source)
    assert all((implies(x, x) == (asTypeOf)(top, x) for x in xs))  #238 (line in Coconut source)
    assert [  #239 (line in Coconut source)
        (x, y, z) for x, y, z in product(xs, xs, xs)  #240 (line in Coconut source)
        if implies(x, meet(y, z)) != meet(implies(x, y), implies(x, z))  #241 (line in Coconut source)
        or leq(meet(x, y), z) != leq(x, implies(y, z))  #242 (line in Coconut source)
        ] == []  #243 (line in Coconut source)



@_having("deMorgan")  #246 (line in Coconut source)
def test_de_morgan(xs):  #247 (line in Coconut source)
    assert all((neg(meet(x, y)) == join(neg(x), neg(y)) for x, y in product(xs, xs)))  #248 (line in Coconut source)



@_having("boolean")  #251 (line in Coconut source)
def test_boolean(xs):  #252 (line in Coconut source)
    assert all((join(neg(x), x) == (asTypeOf)(top, x) and neg(neg(x)) == x for x in xs))  #253 (line in Coconut source)



def test_sets():  #256 (line in Coconut source)
    full = frozenset({True, False})  #257 (line in Coconut source)
    assert neg(frozenset({True})) == {False} and meet(neg(frozenset()), full) == full  #258 (line in Coconut source)
    assert implies(frozenset({True}), frozenset({False})) == {False}  #259 (line in Coconut source)
    assert neg(neg(frozenset({True}))) == {True}  #260 (line in Coconut source)
    assert "Finite" in str(raised(_coconut_implicit_lambda(lambda _=None: neg({1}))))  #261 (line in Coconut source)
    assert joins([{1}, {2, 3}, set()]) == {1, 2, 3} and joins1([{1}, {2}]) == {1, 2}  #262 (line in Coconut source)
    assert meets([{1, 2}, {2, 3}]) == meets1([{1, 2}, {2, 3}]) == {2}  #263 (line in Coconut source)



def test_functions():  #266 (line in Coconut source)
    even, small = (lambda n: n % 2 == 0), (lambda n: n < 5)  #267 (line in Coconut source)
    assert list(filter(meet(even, small), range(9))) == [0, 2, 4]  #268 (line in Coconut source)
    assert list(filter(join(even, small), range(9))) == [0, 1, 2, 3, 4, 6, 8]  #269 (line in Coconut source)
    assert list(filter(neg(implies(small, even)), range(9))) == [1, 3]  #270 (line in Coconut source)
    assert list(filter(meet(even, top), range(5))) == [0, 2, 4]  #271 (line in Coconut source)



def test_monoids():  #274 (line in Coconut source)
    assert mconcat(map(Join, [Ordered(3), Ordered(5), Ordered(1)])) == Join(Ordered(5))  #275 (line in Coconut source)
    assert mconcat(map(Meet, [Ordered(3), Ordered(5), Ordered(1)])) == Meet(Ordered(1))  #276 (line in Coconut source)
    assert mconcat([Join({1}), mempty, Join(bottom)]) == Join({1})  #277 (line in Coconut source)
    assert leq(Join(M2a()), Join(M2i())) and not leq(Meet(M2a()), Meet(M2b()))  #278 (line in Coconut source)



def test_numbers():  #281 (line in Coconut source)
    assert (  #282 (line in Coconut source)
        (isinstance)(raised(_coconut_implicit_lambda(lambda _=None: join(1, 2))), TypeError) and  #283 (line in Coconut source)
        (isinstance)(raised(_coconut_implicit_lambda(lambda _=None: meet(1.5, 2))), TypeError))  #284 (line in Coconut source)



def test_partial_orders():  #288 (line in Coconut source)
    assert leq([1, 3], [1, 2, 3]) and not leq([3, 1], [1, 2, 3]) and leq("ace", "abcde")  #289 (line in Coconut source)
    assert leq({1: "a"}, {1: "ab", 2: ""}) and not leq({3: "a"}, {1: "ab"})  #290 (line in Coconut source)
    assert leq((1, {1}), (2, {1, 2})) and not comparable((1, 2), (2, 1))  #291 (line in Coconut source)
    assert leq(Left(5), Right(1)) and not leq(Right(1), Left(5))  #292 (line in Coconut source)
    assert partialOrdEq({1: 2}, {1: 2}) and not partialOrdEq([1,], [1, 2])  #293 (line in Coconut source)



_edges = {1: {2}, 2: {3, 4}, 3: {1}, 4: set(), 5: {4}}  #296 (line in Coconut source)


def _step(seen):  #299 (line in Coconut source)
    return frozenset((y for x in seen for y in _edges[x]))  #299 (line in Coconut source)



def test_fixed_points():  #302 (line in Coconut source)
    assert lfpFrom(frozenset({1}), _step) == {1, 2, 3, 4}  #303 (line in Coconut source)
    assert lfp(frozenset, lambda seen: _step(seen) | {5}) == {4, 5}  #304 (line in Coconut source)
    assert PartialOrd.lfpFrom(frozenset({2}), lambda seen: seen | _step(seen)) == {1, 2, 3, 4}  #305 (line in Coconut source)
    assert (  #306 (line in Coconut source)
        gfpFrom(frozenset(_edges), lambda xs: frozenset((x for x in xs if _edges[x] & xs)))  #307 (line in Coconut source)
        == {1, 2, 3})  #308 (line in Coconut source)
    assert gfp(True, lambda x: not x or x) is True  #310 (line in Coconut source)
    assert "one way" in str(raised(_coconut_implicit_lambda(lambda _=None: PartialOrd.lfpFrom(0, lambda n: 1 - n))))  #311 (line in Coconut source)



def test_wrappers():  #314 (line in Coconut source)
    assert [fromSetBool(toSetBool(x)) for x in _all(M2)] == _all(M2)  #315 (line in Coconut source)
    assert Lift(M2a()) | L.Bottom() | Lift(M2b()) == Lift(M2i())  #316 (line in Coconut source)
    assert (  #317 (line in Coconut source)
        fmap(((lambda _: _ + 1) if TYPE_CHECKING else _coconut_implicit_lambda(lambda _=None: _ + 1)), Lift(1)) == Lift(2)  #318 (line in Coconut source)
        and Lift(1).__bind__(lambda _: L.Bottom()) == L.Bottom())  #319 (line in Coconut source)
    assert ((  #321 (line in Coconut source)
            foldLifted(0, abs, Lift(-3)),  #323 (line in Coconut source)
            foldDropped(0, abs, D.Top()),  #324 (line in Coconut source)
            foldLevitated(1, abs, 2, V.Top()))  #325 (line in Coconut source)
        == (3, 0, 2))  #327 (line in Coconut source)
    assert (  #329 (line in Coconut source)
        meet(retractLifted(L.Bottom()), {1}) == set()  #330 (line in Coconut source)
        and retractDropped(Drop({1})) == {1})  #331 (line in Coconut source)
    assert join(retractLevitated(V.Top()), True) is True  #333 (line in Coconut source)
    assert Middle("x") | Middle("y") == W.Top() and Middle("x") & Middle("x") == Middle(  #334 (line in Coconut source)
        "x")  #335 (line in Coconut source)
    assert Lexicographic(M2a(), M2a()) | Lexicographic(M2b(), M2a()) == Lexicographic(  #337 (line in Coconut source)
        M2i(), M2o())  #338 (line in Coconut source)
    assert (  #340 (line in Coconut source)
        Lexicographic(M2a(), 1).__bind__(lambda n: Lexicographic(M2b(), n + 1))  #341 (line in Coconut source)
        == Lexicographic(M2i(), 2))  #342 (line in Coconut source)
    assert meet(fromBool(True), M2a()) == M2a() and meet(fromBool(False), M2a()) == M2o()  #344 (line in Coconut source)
    assert sorted([Op(1), Op(3), Op(2)]) == [Op(3), Op(2), Op(1)]  #345 (line in Coconut source)
    assert neg(Half()) == Zero() and implies(Half(), Half()) == One()  #346 (line in Coconut source)



def test_free():  #349 (line in Coconut source)
    a, b, c = map(Free.liftFree, "abc")  #350 (line in Coconut source)
    assert (  #351 (line in Coconut source)
        a & (b | c) == (a & b) | (a & c)  #352 (line in Coconut source)
        and a != b  #353 (line in Coconut source)
        and leq(a & b, a)  #354 (line in Coconut source)
        and not leq(a, a & b))  #355 (line in Coconut source)
    assert Free.lowerFree({"a": {1, 2}, "b": {2}, "c": {3}}.get, a & (b | c)) == {2}  #357 (line in Coconut source)
    assert Free.retractFree(Free.liftFree(M2a()) | Free.liftFree(M2b())) == M2i()  #358 (line in Coconut source)
    assert Free.substFree(a & b, lambda x: a if x == "b" else a | c) == a  #359 (line in Coconut source)



@pytest.mark.parametrize("proves, formula", [  #362 (line in Coconut source)
    (True, lambda a, b: implies(a, a)),  #363 (line in Coconut source)
    (True, lambda a, b: implies(a, implies(b, a))),  #364 (line in Coconut source)
    (True, lambda a, b: implies(a, neg(neg(a)))),  #365 (line in Coconut source)
    (False, lambda a, b: implies(neg(neg(a)), a)),  #366 (line in Coconut source)
    (True, lambda a, b: neg(neg(implies(neg(neg(a)), a)))),  #367 (line in Coconut source)
    (False, lambda a, b: a | neg(a)),  #368 (line in Coconut source)
    (True, lambda a, b: neg(neg(a | neg(a)))),  #369 (line in Coconut source)
    (True, lambda a, b: iff(neg(neg(neg(a))), neg(a))),  #370 (line in Coconut source)
    (True, lambda a, b: iff(neg(a | b), neg(a) & neg(b))),  #371 (line in Coconut source)
    (True, lambda a, b: implies(neg(a) | neg(b), neg(a & b))),  #372 (line in Coconut source)
    (False, lambda a, b: implies(neg(a & b), neg(a) | neg(b))),  #373 (line in Coconut source)
    (False, lambda a, b: implies(implies(implies(a, b), a), a)),  #374 (line in Coconut source)
    (True, lambda a, b: implies(implies(implies(implies(implies(a, b), a), a), b), b)),  #375 (line in Coconut source)
    (False, lambda a, b: implies(a, b) | implies(b, a)),  #376 (line in Coconut source)
    (True, lambda a, b: implies(implies(a, b), implies(neg(b), neg(a)))),  #377 (line in Coconut source)
    (False, lambda a, b: implies(implies(neg(b), neg(a)), implies(a, b))),  #378 (line in Coconut source)
    (True, lambda a, b: implies(a & neg(a), b)),  #379 (line in Coconut source)
    (True, lambda a, b: implies((a | b) & neg(a), b))])  #380 (line in Coconut source)
def test_proofs(proves, formula):  #382 (line in Coconut source)
    assert Heyting.isProvable(formula(*map(Heyting.liftFree, "ab"))) is proves  #383 (line in Coconut source)
    # (what can be proved is true in every algebra, such as this one)
    if proves:  #385 (line in Coconut source)
        assert all(  #386 (line in Coconut source)
            (formula(x, y) == One()  #387 (line in Coconut source)
            for x, y in product(_all(ZeroHalfOne), _all(ZeroHalfOne))))  #388 (line in Coconut source)



def test_formulas():  #392 (line in Coconut source)
    a, b = map(Heyting.liftFree, "ab")  #393 (line in Coconut source)
    assert neg(a | b) == neg(a) & neg(b) and neg(a & b) != neg(a) | neg(b)  #394 (line in Coconut source)
    assert Heyting.lowerFree({"a": True, "b": False}.get, implies(a, b)) is False  #395 (line in Coconut source)
    assert Heyting.substFree(implies(a, b), lambda x: a) == ((asTypeOf)(top, a))  #396 (line in Coconut source)
    assert fmap(((lambda _coconut_obj: _coconut_obj.upper()) if TYPE_CHECKING else _coconut.operator.methodcaller("upper")), a & b) == Heyting.liftFree("A") & Heyting.liftFree("B")  #397 (line in Coconut source)
    assert (isinstance)(raised(_coconut_implicit_lambda(lambda _=None: hash(a))), TypeError)  #398 (line in Coconut source)
