#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x83afbab0

# Compiled with Coconut version 3.4.0-post_dev37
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
from prelude.Algebra.Lattice.Divisibility import Divisibility  #15 (line in Coconut source)
from prelude.Algebra.Lattice.Dropped import Drop  #16 (line in Coconut source)
from prelude.Algebra.Lattice.Dropped import foldDropped  #16 (line in Coconut source)
from prelude.Algebra.Lattice.Dropped import retractDropped  #16 (line in Coconut source)
from prelude.Algebra.Lattice.Levitated import Levitate  #17 (line in Coconut source)
from prelude.Algebra.Lattice.Levitated import foldLevitated  #17 (line in Coconut source)
from prelude.Algebra.Lattice.Levitated import retractLevitated  #17 (line in Coconut source)
from prelude.Algebra.Lattice.Lexicographic import Lexicographic  #18 (line in Coconut source)
from prelude.Algebra.Lattice.Lifted import Lift  #19 (line in Coconut source)
from prelude.Algebra.Lattice.Lifted import foldLifted  #19 (line in Coconut source)
from prelude.Algebra.Lattice.Lifted import retractLifted  #19 (line in Coconut source)
from prelude.Algebra.Lattice.M2 import M2  #20 (line in Coconut source)
from prelude.Algebra.Lattice.M2 import M2a  #20 (line in Coconut source)
from prelude.Algebra.Lattice.M2 import M2b  #20 (line in Coconut source)
from prelude.Algebra.Lattice.M2 import M2i  #20 (line in Coconut source)
from prelude.Algebra.Lattice.M2 import M2o  #20 (line in Coconut source)
from prelude.Algebra.Lattice.M2 import fromSetBool  #20 (line in Coconut source)
from prelude.Algebra.Lattice.M2 import toSetBool  #20 (line in Coconut source)
from prelude.Algebra.Lattice.M3 import M3  #21 (line in Coconut source)
from prelude.Algebra.Lattice.M3 import M3a  #21 (line in Coconut source)
from prelude.Algebra.Lattice.M3 import M3b  #21 (line in Coconut source)
from prelude.Algebra.Lattice.M3 import M3c  #21 (line in Coconut source)
from prelude.Algebra.Lattice.N5 import N5  #22 (line in Coconut source)
from prelude.Algebra.Lattice.N5 import N5a  #22 (line in Coconut source)
from prelude.Algebra.Lattice.N5 import N5b  #22 (line in Coconut source)
from prelude.Algebra.Lattice.N5 import N5c  #22 (line in Coconut source)
from prelude.Algebra.Lattice.Op import Op  #23 (line in Coconut source)
from prelude.Algebra.Lattice.Ordered import Ordered  #24 (line in Coconut source)
from prelude.Algebra.Lattice.Wide import Middle  #25 (line in Coconut source)
from prelude.Algebra.Lattice.ZeroHalfOne import Half  #26 (line in Coconut source)
from prelude.Algebra.Lattice.ZeroHalfOne import One  #26 (line in Coconut source)
from prelude.Algebra.Lattice.ZeroHalfOne import Zero  #26 (line in Coconut source)
from prelude.Algebra.Lattice.ZeroHalfOne import ZeroHalfOne  #26 (line in Coconut source)
from prelude.Algebra.PartialOrd import comparable  #27 (line in Coconut source)
from prelude.Algebra.PartialOrd import gfpFrom  #27 (line in Coconut source)
from prelude.Algebra.PartialOrd import leq  #27 (line in Coconut source)
from prelude.Algebra.PartialOrd import partialOrdEq  #27 (line in Coconut source)
from prelude.Data.Monoid import All  #28 (line in Coconut source)
from prelude.Data.Monoid import Any  #28 (line in Coconut source)
from prelude.base.classes import asTypeOf  #29 (line in Coconut source)
from prelude.base.enum import enumFrom  #30 (line in Coconut source)
from prelude.base.enum import minBound  #30 (line in Coconut source)
from prelude.tests.helpers import raised  #31 (line in Coconut source)
import prelude.Algebra.Heyting.Free as Heyting  #32 (line in Coconut source)
import prelude.Algebra.Lattice.Dropped as D  #33 (line in Coconut source)
from prelude.Algebra.Lattice import Free  #34 (line in Coconut source)
import prelude.Algebra.Lattice.Levitated as V  #35 (line in Coconut source)
import prelude.Algebra.Lattice.Lifted as L  #36 (line in Coconut source)
import prelude.Algebra.Lattice.Wide as W  #37 (line in Coconut source)
from prelude.Algebra import PartialOrd  #38 (line in Coconut source)


def _all(tp):  #41 (line in Coconut source)
    return list(enumFrom(minBound(tp)))  #41 (line in Coconut source)



_sets = [frozenset(), frozenset({1}), frozenset({2}), frozenset({1, 2, 3})]  #44 (line in Coconut source)
_bool_sets = [frozenset(), frozenset({True}), frozenset({False}), frozenset({True, False})]  #45 (line in Coconut source)
_ordered = [Ordered(n) for n in (1, 2, 5)]  #46 (line in Coconut source)
_maps = [_coconut_frozendict(), _coconut_frozendict({1: Ordered(3)}), _coconut_frozendict({1: Ordered(2), 2: Ordered(5)}), _coconut_frozendict({3: Ordered(1)})]  #47 (line in Coconut source)
_heyting_ab = [Heyting.liftFree("a"), Heyting.liftFree("b")]  #48 (line in Coconut source)
_heyting = [  #49 (line in Coconut source)
    *_heyting_ab, implies(*_heyting_ab), _heyting_ab[0] & _heyting_ab[1], neg(_heyting_ab[0]),  #50 (line in Coconut source)
    Heyting.Free.__top__(), Heyting.Free.__bottom__()]  #51 (line in Coconut source)

#: values of each lattice, and which laws they have
_lattices = {  #55 (line in Coconut source)
    "M3": (_all(M3), "bounded modular"),  #56 (line in Coconut source)
    "M2": (_all(M2), "bounded modular distributive heyting deMorgan boolean"),  #57 (line in Coconut source)
    "N5": (_all(N5), "bounded"),  #58 (line in Coconut source)
    "bool": ([False, True], "bounded modular distributive heyting deMorgan boolean"),  #59 (line in Coconut source)
    "unit": ([(),], "bounded modular distributive"),  #60 (line in Coconut source)
    "ZeroHalfOne": (_all(ZeroHalfOne), "bounded modular distributive heyting deMorgan"),  #61 (line in Coconut source)
    "sets": (_sets, "bottom modular distributive"),  #62 (line in Coconut source)
    "mappings": (_maps, "bottom modular distributive"),  #63 (line in Coconut source)
    "Ordered": (_ordered, "modular distributive"),  #64 (line in Coconut source)
    "Ordered bools": ([Ordered(False), Ordered(True)], "bounded modular distributive heyting deMorgan boolean"),  #65 (line in Coconut source)
    "Divisibility": ([Divisibility(n) for n in (1, 2, 3, 4, 6, 12, 5)], "bottom modular distributive"),  #66 (line in Coconut source)
    "tuples": (list(product([False, True], _all(M2))), "bounded modular distributive"),  #67 (line in Coconut source)
    "Either": ([Left(x) for x in _all(M2)] + [Right(x) for x in (False, True)], "bounded modular distributive"),  #68 (line in Coconut source)
    "Lifted": ([L.Bottom(), *map(Lift, _all(M2))], "bounded modular distributive"),  #69 (line in Coconut source)
    "Dropped": ([D.Top(), *map(Drop, _all(M2))], "bounded modular distributive"),  #70 (line in Coconut source)
    "Levitated": ([V.Top(), V.Bottom(), *map(Levitate, _ordered)], "bounded modular distributive"),  #71 (line in Coconut source)
    "Wide": ([W.Top(), W.Bottom(), Middle(1), Middle(2)], "bounded modular"),  #72 (line in Coconut source)
    "Lexicographic": ([Lexicographic(x, y) for x, y in product(_all(M2), _all(M2))], "bounded"),  #73 (line in Coconut source)
    "Lexicographic of a chain": (  #74 (line in Coconut source)
        [Lexicographic(x, y) for x, y in product([False, True], _all(M2))], "bounded modular"),  #75 (line in Coconut source)
    "Op": ([Op(x) for x in _all(N5)], "bounded"),  #77 (line in Coconut source)
    "All": ([All(True), All(False)], "bounded modular distributive heyting deMorgan boolean"),  #78 (line in Coconut source)
    "Any": ([Any(True), Any(False)], "bounded modular distributive heyting deMorgan boolean"),  #79 (line in Coconut source)
    "free": (  #80 (line in Coconut source)
        [Free.liftFree("a"), Free.liftFree("b"), Free.liftFree("a") & Free.liftFree("b")], "modular distributive"),  #81 (line in Coconut source)
    "formulas": (_heyting, "bounded modular distributive heyting")}  #83 (line in Coconut source)


@_coconut_tco  #87 (line in Coconut source)
def _having(law):  #87 (line in Coconut source)
    return _coconut_tail_call_of(pytest.mark.parametrize)(  #87 (line in Coconut source)
        "xs", [xs for xs, laws in _lattices.values() if law in laws.split()],  #88 (line in Coconut source)
        ids=[name for name, (_, laws) in _lattices.items() if law in laws.split()])  #89 (line in Coconut source)



@pytest.mark.parametrize("xs", [xs for xs, _ in _lattices.values()], ids=list(_lattices))  #93 (line in Coconut source)
def test_lattice_laws(xs):  #94 (line in Coconut source)
    for_two = list(product(xs, xs))  #95 (line in Coconut source)
    for_three = list(product(xs, xs, xs))  #96 (line in Coconut source)
    assert all((leq(x, x) and join(x, x) == meet(x, x) == x for x in xs))  #97 (line in Coconut source)
    assert [(x, y) for x, y in for_two if not leq(x, y) == joinLeq(x, y) == meetLeq(x, y)] == []  #98 (line in Coconut source)
    assert [(x, y) for x, y in for_two if leq(x, y) and leq(y, x) and x != y] == []  #99 (line in Coconut source)
    assert [(x, y) for x, y in for_two if join(x, y) != join(y, x) or meet(x, y) != meet(y, x)] == []  #100 (line in Coconut source)
    assert [(x, y) for x, y in for_two if meet(x, join(x, y)) != x or join(x, meet(x, y)) != x] == []  #101 (line in Coconut source)
    assert [(x, y) for x, y in for_two if comparable(x, y) != (leq(x, y) or leq(y, x))] == []  #102 (line in Coconut source)
    assert [  #103 (line in Coconut source)
        (x, y, z) for x, y, z in for_three  #104 (line in Coconut source)
        if join(x, join(y, z)) != join(join(x, y), z) or meet(x, meet(y, z)) != meet(meet(x, y), z)  #105 (line in Coconut source)
        ] == []  #106 (line in Coconut source)



@_having("modular")  #109 (line in Coconut source)
def test_modular(xs):  #110 (line in Coconut source)
    assert [  #111 (line in Coconut source)
        (x, y, z) for x, y, z in product(xs, xs, xs) if join(meet(y, join(x, z)), z) != meet(join(y, z), join(x, z))  #112 (line in Coconut source)
        ] == []  #113 (line in Coconut source)



@_having("distributive")  #116 (line in Coconut source)
def test_distributive(xs):  #117 (line in Coconut source)
    assert [  #118 (line in Coconut source)
        (x, y, z) for x, y, z in product(xs, xs, xs)  #119 (line in Coconut source)
        if meet(x, join(y, z)) != join(meet(x, y), meet(x, z)) or join(x, meet(y, z)) != meet(join(x, y), join(x, z))  #120 (line in Coconut source)
        ] == []  #121 (line in Coconut source)



def test_not_distributive():  #124 (line in Coconut source)
    a, b, c = M3a(), M3b(), M3c()  #125 (line in Coconut source)
    assert a & (b | c) != (a & b) | (a & c)  #126 (line in Coconut source)
# N5 isn't even modular
    assert any(((y & (x | z)) | z != (y | z) & (x | z) for x, y, z in product([N5a(), N5b(), N5c()], repeat=3)))  #128 (line in Coconut source)



@pytest.mark.parametrize("name", [name for name, (_, laws) in _lattices.items() if "bo" in laws.split()[0]])  #131 (line in Coconut source)
def test_bounded(name):  #132 (line in Coconut source)
    xs, laws = _lattices[name]  #133 (line in Coconut source)
    assert all((join(bottom, x) == join(x, bottom) == x and leq(meet(bottom, x), x) for x in xs))  #134 (line in Coconut source)
    assert all((meet(x, bottom) == (asTypeOf)(bottom, x) for x in xs))  #135 (line in Coconut source)
    if "bounded" in laws.split():  #136 (line in Coconut source)
        assert all((meet(top, x) == meet(x, top) == x and join(x, top) == (asTypeOf)(top, x) for x in xs))  #137 (line in Coconut source)



@_having("heyting")  #140 (line in Coconut source)
def test_heyting(xs):  #141 (line in Coconut source)
    for_two = list(product(xs, xs))  #142 (line in Coconut source)
    assert [(x, y) for x, y in for_two if meet(x, implies(x, y)) != meet(x, y) or meet(y, implies(x, y)) != y] == []  #143 (line in Coconut source)
    assert [(x, y) for x, y in for_two if iff(x, y) != meet(implies(x, y), implies(y, x))] == []  #144 (line in Coconut source)
    assert [(x, y) for x, y in for_two if neg(join(x, y)) != meet(neg(x), neg(y))] == []  #145 (line in Coconut source)
    assert [(x, y) for x, y in for_two if not leq(join(neg(x), neg(y)), neg(meet(x, y)))] == []  #146 (line in Coconut source)
    assert all((implies(x, x) == (asTypeOf)(top, x) for x in xs))  #147 (line in Coconut source)
    assert [  #148 (line in Coconut source)
        (x, y, z) for x, y, z in product(xs, xs, xs)  #149 (line in Coconut source)
        if implies(x, meet(y, z)) != meet(implies(x, y), implies(x, z))  #150 (line in Coconut source)
        or leq(meet(x, y), z) != leq(x, implies(y, z))  #151 (line in Coconut source)
        ] == []  #152 (line in Coconut source)



@_having("deMorgan")  #155 (line in Coconut source)
def test_de_morgan(xs):  #156 (line in Coconut source)
    assert all((neg(meet(x, y)) == join(neg(x), neg(y)) for x, y in product(xs, xs)))  #157 (line in Coconut source)



@_having("boolean")  #160 (line in Coconut source)
def test_boolean(xs):  #161 (line in Coconut source)
    assert all((join(neg(x), x) == (asTypeOf)(top, x) and neg(neg(x)) == x for x in xs))  #162 (line in Coconut source)



def test_sets():  #165 (line in Coconut source)
    full = frozenset({True, False})  #166 (line in Coconut source)
    assert neg(frozenset({True})) == {False} and meet(neg(frozenset()), full) == full  #167 (line in Coconut source)
    assert implies(frozenset({True}), frozenset({False})) == {False}  #168 (line in Coconut source)
    assert neg(neg(frozenset({True}))) == {True}  #169 (line in Coconut source)
    assert "Finite" in str(raised(_coconut_implicit_lambda(lambda _=None: neg({1}))))  #170 (line in Coconut source)
    assert joins([{1}, {2, 3}, set()]) == {1, 2, 3} and joins1([{1}, {2}]) == {1, 2}  #171 (line in Coconut source)
    assert meets([{1, 2}, {2, 3}]) == meets1([{1, 2}, {2, 3}]) == {2}  #172 (line in Coconut source)



def test_functions():  #175 (line in Coconut source)
    even, small = (lambda n: n % 2 == 0), (lambda n: n < 5)  #176 (line in Coconut source)
    assert list(filter(meet(even, small), range(9))) == [0, 2, 4]  #177 (line in Coconut source)
    assert list(filter(join(even, small), range(9))) == [0, 1, 2, 3, 4, 6, 8]  #178 (line in Coconut source)
    assert list(filter(neg(implies(small, even)), range(9))) == [1, 3]  #179 (line in Coconut source)
    assert list(filter(meet(even, top), range(5))) == [0, 2, 4]  #180 (line in Coconut source)



def test_monoids():  #183 (line in Coconut source)
    assert mconcat(map(Join, [Ordered(3), Ordered(5), Ordered(1)])) == Join(Ordered(5))  #184 (line in Coconut source)
    assert mconcat(map(Meet, [Ordered(3), Ordered(5), Ordered(1)])) == Meet(Ordered(1))  #185 (line in Coconut source)
    assert mconcat([Join({1}), mempty, Join(bottom)]) == Join({1})  #186 (line in Coconut source)
    assert leq(Join(M2a()), Join(M2i())) and not leq(Meet(M2a()), Meet(M2b()))  #187 (line in Coconut source)



def test_numbers():  #190 (line in Coconut source)
    assert (isinstance)(raised(_coconut_implicit_lambda(lambda _=None: join(1, 2))), TypeError) and (isinstance)(raised(_coconut_implicit_lambda(lambda _=None: meet(1.5, 2))), TypeError)  #191 (line in Coconut source)



def test_partial_orders():  #194 (line in Coconut source)
    assert leq([1, 3], [1, 2, 3]) and not leq([3, 1], [1, 2, 3]) and leq("ace", "abcde")  #195 (line in Coconut source)
    assert leq({1: "a"}, {1: "ab", 2: ""}) and not leq({3: "a"}, {1: "ab"})  #196 (line in Coconut source)
    assert leq((1, {1}), (2, {1, 2})) and not comparable((1, 2), (2, 1))  #197 (line in Coconut source)
    assert leq(Left(5), Right(1)) and not leq(Right(1), Left(5))  #198 (line in Coconut source)
    assert partialOrdEq({1: 2}, {1: 2}) and not partialOrdEq([1,], [1, 2])  #199 (line in Coconut source)



_edges = {1: {2}, 2: {3, 4}, 3: {1}, 4: set(), 5: {4}}  #202 (line in Coconut source)


def _step(seen):  #205 (line in Coconut source)
    return frozenset((y for x in seen for y in _edges[x]))  #205 (line in Coconut source)



def test_fixed_points():  #208 (line in Coconut source)
    assert lfpFrom(frozenset({1}), _step) == {1, 2, 3, 4}  #209 (line in Coconut source)
    assert lfp(frozenset, lambda seen: _step(seen) | {5}) == {4, 5}  #210 (line in Coconut source)
    assert PartialOrd.lfpFrom(frozenset({2}), lambda seen: seen | _step(seen)) == {1, 2, 3, 4}  #211 (line in Coconut source)
    assert gfpFrom(frozenset(_edges), lambda xs: frozenset((x for x in xs if _edges[x] & xs))) == {1, 2, 3}  #212 (line in Coconut source)
    assert gfp(True, lambda x: not x or x) is True  #213 (line in Coconut source)
    assert "one way" in str(raised(_coconut_implicit_lambda(lambda _=None: PartialOrd.lfpFrom(0, lambda n: 1 - n))))  #214 (line in Coconut source)



def test_wrappers():  #217 (line in Coconut source)
    assert [fromSetBool(toSetBool(x)) for x in _all(M2)] == _all(M2)  #218 (line in Coconut source)
    assert Lift(M2a()) | L.Bottom() | Lift(M2b()) == Lift(M2i())  #219 (line in Coconut source)
    assert fmap(((lambda _: _ + 1) if TYPE_CHECKING else _coconut_implicit_lambda(lambda _=None: _ + 1)), Lift(1)) == Lift(2) and Lift(1).__bind__(lambda _: L.Bottom()) == L.Bottom()  #220 (line in Coconut source)
    assert (foldLifted(0, abs, Lift(-3)), foldDropped(0, abs, D.Top()), foldLevitated(1, abs, 2, V.Top())) == (3, 0, 2)  #221 (line in Coconut source)
    assert meet(retractLifted(L.Bottom()), {1}) == set() and retractDropped(Drop({1})) == {1}  #222 (line in Coconut source)
    assert join(retractLevitated(V.Top()), True) is True  #223 (line in Coconut source)
    assert Middle("x") | Middle("y") == W.Top() and Middle("x") & Middle("x") == Middle("x")  #224 (line in Coconut source)
    assert Lexicographic(M2a(), M2a()) | Lexicographic(M2b(), M2a()) == Lexicographic(M2i(), M2o())  #225 (line in Coconut source)
    assert Lexicographic(M2a(), 1).__bind__(lambda n: Lexicographic(M2b(), n + 1)) == Lexicographic(M2i(), 2)  #226 (line in Coconut source)
    assert meet(fromBool(True), M2a()) == M2a() and meet(fromBool(False), M2a()) == M2o()  #227 (line in Coconut source)
    assert sorted([Op(1), Op(3), Op(2)]) == [Op(3), Op(2), Op(1)]  #228 (line in Coconut source)
    assert neg(Half()) == Zero() and implies(Half(), Half()) == One()  #229 (line in Coconut source)



def test_free():  #232 (line in Coconut source)
    a, b, c = map(Free.liftFree, "abc")  #233 (line in Coconut source)
    assert a & (b | c) == (a & b) | (a & c) and a != b and leq(a & b, a) and not leq(a, a & b)  #234 (line in Coconut source)
    assert Free.lowerFree({"a": {1, 2}, "b": {2}, "c": {3}}.get, a & (b | c)) == {2}  #235 (line in Coconut source)
    assert Free.retractFree(Free.liftFree(M2a()) | Free.liftFree(M2b())) == M2i()  #236 (line in Coconut source)
    assert Free.substFree(a & b, lambda x: a if x == "b" else a | c) == a  #237 (line in Coconut source)



@pytest.mark.parametrize("proves, formula", [  #240 (line in Coconut source)
    (True, lambda a, b: implies(a, a)),  #241 (line in Coconut source)
    (True, lambda a, b: implies(a, implies(b, a))),  #242 (line in Coconut source)
    (True, lambda a, b: implies(a, neg(neg(a)))),  #243 (line in Coconut source)
    (False, lambda a, b: implies(neg(neg(a)), a)),  #244 (line in Coconut source)
    (True, lambda a, b: neg(neg(implies(neg(neg(a)), a)))),  #245 (line in Coconut source)
    (False, lambda a, b: a | neg(a)),  #246 (line in Coconut source)
    (True, lambda a, b: neg(neg(a | neg(a)))),  #247 (line in Coconut source)
    (True, lambda a, b: iff(neg(neg(neg(a))), neg(a))),  #248 (line in Coconut source)
    (True, lambda a, b: iff(neg(a | b), neg(a) & neg(b))),  #249 (line in Coconut source)
    (True, lambda a, b: implies(neg(a) | neg(b), neg(a & b))),  #250 (line in Coconut source)
    (False, lambda a, b: implies(neg(a & b), neg(a) | neg(b))),  #251 (line in Coconut source)
    (False, lambda a, b: implies(implies(implies(a, b), a), a)),  #252 (line in Coconut source)
    (True, lambda a, b: implies(implies(implies(implies(implies(a, b), a), a), b), b)),  #253 (line in Coconut source)
    (False, lambda a, b: implies(a, b) | implies(b, a)),  #254 (line in Coconut source)
    (True, lambda a, b: implies(implies(a, b), implies(neg(b), neg(a)))),  #255 (line in Coconut source)
    (False, lambda a, b: implies(implies(neg(b), neg(a)), implies(a, b))),  #256 (line in Coconut source)
    (True, lambda a, b: implies(a & neg(a), b)),  #257 (line in Coconut source)
    (True, lambda a, b: implies((a | b) & neg(a), b))])  #258 (line in Coconut source)
def test_proofs(proves, formula):  #260 (line in Coconut source)
    assert Heyting.isProvable(formula(*map(Heyting.liftFree, "ab"))) is proves  #261 (line in Coconut source)
# (what can be proved is true in every algebra, such as this one)
    if proves:  #263 (line in Coconut source)
        assert all((formula(x, y) == One() for x, y in product(_all(ZeroHalfOne), _all(ZeroHalfOne))))  #264 (line in Coconut source)



def test_formulas():  #267 (line in Coconut source)
    a, b = map(Heyting.liftFree, "ab")  #268 (line in Coconut source)
    assert neg(a | b) == neg(a) & neg(b) and neg(a & b) != neg(a) | neg(b)  #269 (line in Coconut source)
    assert Heyting.lowerFree({"a": True, "b": False}.get, implies(a, b)) is False  #270 (line in Coconut source)
    assert Heyting.substFree(implies(a, b), lambda x: a) == ((asTypeOf)(top, a))  #271 (line in Coconut source)
    assert fmap(((lambda _coconut_obj: _coconut_obj.upper()) if TYPE_CHECKING else _coconut.operator.methodcaller("upper")), a & b) == Heyting.liftFree("A") & Heyting.liftFree("B")  #272 (line in Coconut source)
    assert (isinstance)(raised(_coconut_implicit_lambda(lambda _=None: hash(a))), TypeError)  #273 (line in Coconut source)
