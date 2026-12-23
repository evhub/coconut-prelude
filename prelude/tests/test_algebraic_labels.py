#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x92908f37

# Compiled with Coconut version 3.4.0-post_dev36
# This file was compiled from ../../prelude-source/tests/test_algebraic_labels.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
More of the documentation examples and laws of the algebraic-graphs package:
labels and labelled graphs, acyclic and bipartite graphs, and export.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev36', '39', True)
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



import random  #6 (line in Coconut source)
if TYPE_CHECKING:  #7 (line in Coconut source)
    import typing as T  #7 (line in Coconut source)
else:  #7 (line in Coconut source)
    try:  #7 (line in Coconut source)
        T = _coconut.typing  #7 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #7 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #7 (line in Coconut source)

import pytest  #9 (line in Coconut source)

from prelude.base.classes import asTypeOf  #11 (line in Coconut source)
from prelude.base.classes import mempty  #11 (line in Coconut source)
from prelude import _coconut_op_U3c_U3e  #12 (line in Coconut source)
from prelude.base.show import show  #13 (line in Coconut source)
from prelude.base.types import Just  #14 (line in Coconut source)
from prelude.base.types import Left  #14 (line in Coconut source)
from prelude.base.types import Right  #14 (line in Coconut source)
from prelude.base.types import nothing  #14 (line in Coconut source)
from prelude.Algebra.Graph.Export import Doc  #15 (line in Coconut source)
from prelude.Algebra.Graph.Export import literal  #15 (line in Coconut source)
from prelude.Algebra.Graph.Export import _coconut_op_U3c_U2b_U3e  #15 (line in Coconut source)
from prelude.Algebra.Graph.Export.Dot import Attribute  #16 (line in Coconut source)
from prelude.Algebra.Graph.Export.Dot import NoQuotes  #16 (line in Coconut source)
from prelude.Algebra.Graph.Export.Dot import defaultStyle  #16 (line in Coconut source)
from prelude.Algebra.Graph.Export.Dot import exportAsIs  #16 (line in Coconut source)
from prelude.Algebra.Graph.Export.Dot import exportViaShow  #16 (line in Coconut source)
from prelude.Algebra.Graph.Label import Any  #17 (line in Coconut source)
from prelude.Algebra.Graph.Label import Label  #17 (line in Coconut source)
from prelude.Algebra.Graph.Label import Minimum  #17 (line in Coconut source)
from prelude.Algebra.Graph.Label import One  #17 (line in Coconut source)
from prelude.Algebra.Graph.Label import Optimum  #17 (line in Coconut source)
from prelude.Algebra.Graph.Label import PowerSet  #17 (line in Coconut source)
from prelude.Algebra.Graph.Label import Star  #17 (line in Coconut source)
from prelude.Algebra.Graph.Label import Symbol  #17 (line in Coconut source)
from prelude.Algebra.Graph.Label import Zero  #17 (line in Coconut source)
from prelude.Algebra.Graph.Label import capacity  #17 (line in Coconut source)
from prelude.Algebra.Graph.Label import distance  #17 (line in Coconut source)
from prelude.Algebra.Graph.Label import finite  #17 (line in Coconut source)
from prelude.Algebra.Graph.Label import getFinite  #17 (line in Coconut source)
from prelude.Algebra.Graph.Label import infinite  #17 (line in Coconut source)
from prelude.Algebra.Graph.Label import isZero  #17 (line in Coconut source)
from prelude.Algebra.Graph.Label import minimum_  #17 (line in Coconut source)
from prelude.Algebra.Graph.Label import noMinimum  #17 (line in Coconut source)
from prelude.Algebra.Graph.Label import one  #17 (line in Coconut source)
from prelude.Algebra.Graph.Label import plus  #17 (line in Coconut source)
from prelude.Algebra.Graph.Label import star  #17 (line in Coconut source)
from prelude.Algebra.Graph.Label import symbol  #17 (line in Coconut source)
from prelude.Algebra.Graph.Label import symbols  #17 (line in Coconut source)
from prelude.Algebra.Graph.Label import times  #17 (line in Coconut source)
from prelude.Algebra.Graph.Label import unsafeFinite  #17 (line in Coconut source)
from prelude.Algebra.Graph.Labelled import _coconut_op_U2d_U3c  #21 (line in Coconut source)
from prelude.Algebra.Graph.Labelled import _coconut_op_U3e_U2d  #21 (line in Coconut source)
from prelude.Data.List.NonEmpty import NonEmpty  #22 (line in Coconut source)
from prelude.Data.Monoid import Sum  #23 (line in Coconut source)
from prelude.Data.Sequence import Seq  #24 (line in Coconut source)
import prelude.Algebra.Graph as G  #25 (line in Coconut source)
import prelude.Algebra.Graph.Acyclic.AdjacencyMap as A  #26 (line in Coconut source)
import prelude.Algebra.Graph.AdjacencyMap as AM  #27 (line in Coconut source)
import prelude.Algebra.Graph.Bipartite.AdjacencyMap as B  #28 (line in Coconut source)
import prelude.Algebra.Graph.Bipartite.AdjacencyMap.Algorithm as BA  #29 (line in Coconut source)
import prelude.Algebra.Graph.Export as E  #30 (line in Coconut source)
from prelude.Algebra.Graph.Export import Dot  #31 (line in Coconut source)
import prelude.Algebra.Graph.Label as L  #32 (line in Coconut source)
import prelude.Algebra.Graph.Labelled as LG  #33 (line in Coconut source)
import prelude.Algebra.Graph.Labelled.AdjacencyMap as LAM  #34 (line in Coconut source)
import prelude.Algebra.Graph.NonEmpty.AdjacencyMap as NAM  #35 (line in Coconut source)
import prelude.Algebra.Graph.ToGraph as TG  #36 (line in Coconut source)

from prelude.tests.helpers import raised  #38 (line in Coconut source)


def semiring(zero: T.Any, unit: T.Any, a: T.Any, b: T.Any, c: T.Any) -> bool:  #41 (line in Coconut source)
    """The laws of a semiring, or a near one if there's no c."""  #42 (line in Coconut source)
    return all([  #43 (line in Coconut source)
        plus(plus(a, b), c) == plus(a, plus(b, c)),  #44 (line in Coconut source)
        plus(a, b) == plus(b, a),  #45 (line in Coconut source)
        plus(a, zero) == plus(zero, a) == a,  #46 (line in Coconut source)
        times(times(a, b), c) == times(a, times(b, c)),  #47 (line in Coconut source)
        times(a, unit) == times(unit, a) == a,  #48 (line in Coconut source)
        times(a, plus(b, c)) == plus(times(a, b), times(a, c)),  #49 (line in Coconut source)
        times(a, zero) == times(zero, a) == zero])  #50 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(semiring)  #41 (line in Coconut source)


def right_distributive(a: T.Any, b: T.Any, c: T.Any) -> bool:  #54 (line in Coconut source)
    return times(plus(a, b), c) == plus(times(a, c), times(b, c))  #54 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(right_distributive)  #54 (line in Coconut source)


def closed(unit: T.Any, a: T.Any) -> bool:  #57 (line in Coconut source)
    return star(a) == plus(unit, times(a, star(a))) == plus(unit, times(star(a), a))  #58 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(closed)  #57 (line in Coconut source)


AMOUNTS: T.List[T.Any] = [0, 1, 2, 5, infinite]  #61 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #61 (line in Coconut source)


@pytest.mark.parametrize("zero, unit, values, idempotent, starred", [  #64 (line in Coconut source)
    (Any(False), Any(True), [Any(False), Any(True)], True, True),  #65 (line in Coconut source)
    (distance(infinite), distance(0), list(map(distance, AMOUNTS)), True, True),  #66 (line in Coconut source)
    (capacity(0), capacity(infinite), list(map(capacity, AMOUNTS)), True, True),  #67 (line in Coconut source)
    (L.count(0), L.count(1), list(map(L.count, AMOUNTS)), False, True),  #68 (line in Coconut source)
    (PowerSet(_coconut.frozenset()), PowerSet(_coconut.frozenset([""])), [PowerSet(_coconut.frozenset([*xs])) for xs in (["",], [], ["a",], ["a", "bc"])], True, False)])  #69 (line in Coconut source)
def test_semirings(zero: T.Any, unit: T.Any, values: T.List[T.Any], idempotent: bool, starred: bool):  #71 (line in Coconut source)
    assert all(  #72 (line in Coconut source)
        (semiring(zero, unit, a, b, c) and right_distributive(a, b, c) for a in values for b in values for c in values))  #73 (line in Coconut source)
    assert all((plus(a, a) == a for a in values)) == idempotent  #75 (line in Coconut source)
    assert not starred or all((closed(unit, a) for a in values))  #76 (line in Coconut source)
    assert ((asTypeOf)(one, values[0])) == unit  #77 (line in Coconut source)
    assert ((asTypeOf)(mempty, values[0])) == zero  #78 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_semirings)  #64 (line in Coconut source)


def test_minimum():  #81 (line in Coconut source)
    values = [noMinimum, *map(minimum_, ["", "a", "ab", "b"])]  #82 (line in Coconut source)
    assert all((semiring(noMinimum, minimum_(""), a, b, c) for a in values for b in values for c in values))  #83 (line in Coconut source)
    assert [show(x) for x in values[:3]] == ["one", show(""), show("a")]  #84 (line in Coconut source)
    assert (times)(Minimum(Just("b")), Minimum(Just("a"))) == minimum_("ba")  #85 (line in Coconut source)
    assert min(values) == minimum_("")  #86 (line in Coconut source)



def test_amounts():  #89 (line in Coconut source)
    assert finite(-1) == nothing  #90 (line in Coconut source)
    assert finite(2) == Just(unsafeFinite(2))  #91 (line in Coconut source)
    assert getFinite(infinite) == nothing  #92 (line in Coconut source)
    assert unsafeFinite(3) + 4 == unsafeFinite(7) == 4 + unsafeFinite(3)  #93 (line in Coconut source)
    assert infinite * 0 == unsafeFinite(0) != infinite * 2 == infinite  #94 (line in Coconut source)
    assert sorted([infinite, unsafeFinite(2), unsafeFinite(1)]) == [unsafeFinite(1), unsafeFinite(2), infinite]  #95 (line in Coconut source)
    assert [show(x) for x in (infinite, unsafeFinite(3), distance(3), capacity(infinite), distance(infinite))] == [  #96 (line in Coconut source)
        "infinite", "3", "3", "capacity infinite", "distance infinite"]  #97 (line in Coconut source)
    assert (isinstance)(raised(lambda: distance(-1)), ValueError)  #99 (line in Coconut source)



def test_regular_expressions():  #102 (line in Coconut source)
    a, b = symbol("a"), symbol("b")  #103 (line in Coconut source)
    assert times(a, One()) == a == plus(Zero(), a)  #104 (line in Coconut source)
    assert isZero(times(a, Zero()))  #105 (line in Coconut source)
    assert star(star(a)) == Star(a) == plus(One(), star(a))  #106 (line in Coconut source)
    assert star(Zero()) == One()  #107 (line in Coconut source)
    assert symbols("ab") == plus(a, plus(b, Zero()))  #108 (line in Coconut source)
    assert ((fmap)(ord, a)) == Symbol(97)  #109 (line in Coconut source)
    letters: T.List[Label[int]] = [symbol(1), symbol(2)]  #110 (line in Coconut source)
    x, y = letters  #111 (line in Coconut source)
    assert show(plus(times(x, y), star(x))) == "1 ; 2 | 1*"  #112 (line in Coconut source)
    assert show(star(plus(x, y))) == "(1 | 2)*"  #113 (line in Coconut source)
# an automaton: what's read between two states
    machine = LG.overlays([LG.edge(x, "s", "t"), LG.edge(y, "t", "t")])  #115 (line in Coconut source)
    assert show(LG.edgeLabel("s", "t", (LG.fromAdjacencyMap)(LAM.transitiveClosure(LG.toAdjacencyMap(machine))))) == (  #116 (line in Coconut source)
        show(plus(x, times(times(x, star(y)), y))))  #117 (line in Coconut source)



@_coconut_tco  #121 (line in Coconut source)
def labelled(g: T.Any, r: random.Random, label: _coconut.typing.Callable[[int], T.Any]) -> T.Any:  #121 (line in Coconut source)
    return _coconut_tail_call_of(g.overlays)([  #122 (line in Coconut source)
        g.vertices([r.randint(0, 5) for _ in range(r.randint(0, 2))]),  #123 (line in Coconut source)
        g.edges([(label(r.randint(0, 4)), r.randint(0, 5), r.randint(0, 5)) for _ in range(r.randint(0, 7))])])  #124 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(labelled)  #121 (line in Coconut source)


if TYPE_CHECKING:  #128 (line in Coconut source)
    Law = _coconut.TypeAliasType("Law", '_coconut.typing.Callable[[T.Any, T.Any, T.Any, T.Any, T.Any, T.Any, int, int], T.Any]')  # type: _coconut.typing.TypeAlias  #128 (line in Coconut source)
else:  #128 (line in Coconut source)
    Law = _coconut_type_alias('Law', '_coconut.typing.Callable[[T.Any, T.Any, T.Any, T.Any, T.Any, T.Any, int, int], T.Any]', _coconut.globals())  #128 (line in Coconut source)



def failures(g: T.Any, label: _coconut.typing.Callable[[int], T.Any], laws: T.List[Law]) -> T.List[(_coconut.typing.Tuple[int, int])]:  #131 (line in Coconut source)
    """Which laws don't hold for a module's graphs with these labels, and which seeds were used."""  #132 (line in Coconut source)

    def holds(law: Law, seed: int) -> bool:  #134 (line in Coconut source)
        r = random.Random(seed)  #135 (line in Coconut source)
# (with a label that isn't zero, so that it's known which type they are)
        made = lambda: labelled(g, r, label) + g.edge(label(3), 1, 4)  #137 (line in Coconut source)
        return bool(  #138 (line in Coconut source)
            law(  #139 (line in Coconut source)
                g,  #140 (line in Coconut source)
                made(),  #141 (line in Coconut source)
                made(),  #142 (line in Coconut source)
                made(),  #143 (line in Coconut source)
                label(r.randint(0, 4)),  #144 (line in Coconut source)
                label(r.randint(0, 4)),  #145 (line in Coconut source)
                r.randint(0, 5),  #146 (line in Coconut source)
                r.randint(0, 5)))  #147 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(holds, None, lambda: {"Law": lambda: Law, "int": lambda: int, "bool": lambda: bool})  #134 (line in Coconut source)


    return [(i, seed) for i, law in enumerate(laws) for seed in range(30) if not holds(law, seed)]  #151 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(failures)  #131 (line in Coconut source)


LABELLED: T.List[Law] = [  #154 (line in Coconut source)
    lambda g, x, y, z, e, f, a, b: g.overlay(x, y) == g.overlay(y, x) == x + y,  #155 (line in Coconut source)
    lambda g, x, y, z, e, f, a, b: g.overlay(x, g.overlay(y, z)) == g.overlay(g.overlay(x, y), z),  #156 (line in Coconut source)
    lambda g, x, y, z, e, f, a, b: g.overlay(x, g.empty) == x == g.connect(e, g.empty, x),  #157 (line in Coconut source)
    lambda g, x, y, z, e, f, a, b: g.edge(e, a, b) == g.connect(e, g.vertex(a), g.vertex(b)),  #158 (line in Coconut source)
    lambda g, x, y, z, e, f, a, b: ((asTypeOf)(g.edgeLabel(a, b, g.edge(e, a, b)), e)) == e,  #159 (line in Coconut source)
    lambda g, x, y, z, e, f, a, b: g.hasEdge(a, b, g.edge(e, a, b)) == (e != (asTypeOf)(mempty, e)),  #160 (line in Coconut source)
    lambda g, x, y, z, e, f, a, b:  #161 (line in Coconut source)
        ((asTypeOf)(g.edgeLabel(a, b, g.overlay(g.edge(e, a, b), g.edge(f, a, b))), e)) == (_coconut_op_U3c_U3e)(e,  #162 (line in Coconut source)
    f),  #163 (line in Coconut source)
    lambda g, x, y, z, e, f, a, b: ((asTypeOf)(g.edgeLabel(a, b, g.overlay(x, y)), e)) ==  #164 (line in Coconut source)
    ((asTypeOf)(((_coconut_op_U3c_U3e)(g.edgeLabel(a, b, x), g.edgeLabel(a, b, y))), e)),  #165 (line in Coconut source)
    lambda g, x, y, z, e, f, a, b: g.hasVertex(a, g.connect(e, x, y)) == (g.hasVertex(a, x) or g.hasVertex(a, y)),  #166 (line in Coconut source)
    lambda g, x, y, z, e, f, a, b: g.edges(g.edgeList(x)) + g.vertices(g.vertexList(x)) == x,  #167 (line in Coconut source)
    lambda g, x, y, z, e, f, a, b: g.edgeSet(x) == set(g.edgeList(x)),  #168 (line in Coconut source)
    lambda g, x, y, z, e, f, a, b: g.isSubgraphOf(g.empty, x) and g.isSubgraphOf(g.vertex(a), g.edge(e, a, b)),  #169 (line in Coconut source)
    lambda g, x, y, z, e, f, a, b: x <= x + y,  #170 (line in Coconut source)
    lambda g, x, y, z, e, f, a, b: not g.hasVertex(a, g.removeVertex(a, x)),  #171 (line in Coconut source)
    lambda g, x, y, z, e, f, a, b: not g.hasEdge(a, b, g.removeEdge(a, b, x)),  #172 (line in Coconut source)
    lambda g, x, y, z, e, f, a, b: g.removeEdge(a, b, g.edge(e, a, b)) == g.vertices([a, b]),  #173 (line in Coconut source)
    lambda g, x, y, z, e, f, a, b: g.removeEdge(a, b, g.removeVertex(a, x)) == g.removeVertex(a, x),  #174 (line in Coconut source)
    lambda g, x, y, z, e, f, a, b: g.replaceEdge(e, a, b, g.edge(f, a, b)) == g.edge(e, a, b),  #175 (line in Coconut source)
    lambda g, x, y, z, e, f, a, b: ((asTypeOf)(g.edgeLabel(a, b, g.replaceEdge(e, a, b, x)), e)) == e,  #176 (line in Coconut source)
    lambda g, x, y, z, e, f, a, b: g.replaceVertex(a, a, x) == x,  #177 (line in Coconut source)
    lambda g, x, y, z, e, f, a, b: g.replaceVertex(a, b, g.vertex(a)) == g.vertex(b),  #178 (line in Coconut source)
    lambda g, x, y, z, e, f, a, b: g.transpose(g.edge(e, a, b)) == g.edge(e, b, a),  #179 (line in Coconut source)
    lambda g, x, y, z, e, f, a, b: g.transpose(g.transpose(x)) == x,  #180 (line in Coconut source)
    lambda g, x, y, z, e, f, a, b: g.emap(ident, x) == x == g.induce(const(True), x),  #181 (line in Coconut source)
    lambda g, x, y, z, e, f, a, b: g.induce((_coconut_complex_partial(_coconut.operator.ne, {1: a}, 2, ())), x) == g.removeVertex(a, x),  #182 (line in Coconut source)
    lambda g, x, y, z, e, f, a, b: g.symmetricClosure(x) == g.overlay(x, g.transpose(x)),  #183 (line in Coconut source)
    lambda g, x, y, z, e, f, a, b: TG.adjacencyMap(x) == {  #184 (line in Coconut source)
        v: {w for _, u, w in g.edgeList(x) if u == v} for v in g.vertexList(x)}]  #185 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #154 (line in Coconut source)

CLOSURES: T.List[Law] = [  #189 (line in Coconut source)
    lambda g, x, y, z, e, f, a, b: g.closure(x) == g.reflexiveClosure(g.transitiveClosure(x))  #190 (line in Coconut source)
    == g.transitiveClosure(g.reflexiveClosure(x)),  #191 (line in Coconut source)
    lambda g, x, y, z, e, f, a, b: g.closure(g.closure(x)) == g.closure(x),  #192 (line in Coconut source)
    lambda g, x, y, z, e, f, a, b: g.transitiveClosure(g.transitiveClosure(x)) == g.transitiveClosure(x),  #193 (line in Coconut source)
    lambda g, x, y, z, e, f, a, b: g.reflexiveClosure(g.reflexiveClosure(x)) == g.reflexiveClosure(x),  #194 (line in Coconut source)
    lambda g, x, y, z, e, f, a, b: TG.postSet(a, g.closure(x)) == set(TG.reachable(x, a)),  #195 (line in Coconut source)
    lambda g, x, y, z, e, f, a, b:  #196 (line in Coconut source)
    (asTypeOf)(  #198 (line in Coconut source)
    g.edgeLabel(  #196 (line in Coconut source)
        11, 13, g.transitiveClosure(g.edges([(e, 11, 12), (f, 12, 13)]))),  #197 (line in Coconut source)
    e) == times(e, f),  #198 (line in Coconut source)
    lambda g, x, y, z, e, f, a, b: not g.hasEdge(1, 2, g.edge(e, 1, 2)) or g.closure(g.edge(e, 1, 2))  #199 (line in Coconut source)
    == g.edges([((asTypeOf)(one, e), 1, 1), (e, 1, 2), ((asTypeOf)(one, e), 2, 2)])]  #200 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #189 (line in Coconut source)


@pytest.mark.parametrize("g", [LAM, LG], ids=(((lambda _coconut_obj: _coconut_obj.__name__) if TYPE_CHECKING else _coconut.operator.attrgetter("__name__"))))  #204 (line in Coconut source)
def test_labelled_laws(g: T.Any):  #205 (line in Coconut source)
    to_distance = lambda n: distance(infinite if n == 0 else n)  #206 (line in Coconut source)
    assert failures(g, Sum, LABELLED) == []  #207 (line in Coconut source)
    assert failures(g, to_distance, LABELLED + CLOSURES) == []  #208 (line in Coconut source)
    assert failures(g, lambda n: Any(n > 1), LABELLED + CLOSURES) == []  #209 (line in Coconut source)
    assert failures(g, capacity, CLOSURES) == []  #210 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_labelled_laws)  #204 (line in Coconut source)


def test_labelled():  #213 (line in Coconut source)
    trip = LG.edges([  #214 (line in Coconut source)
        (distance(1), "London", "Paris"), (distance(2), "Paris", "Rome"), (distance(9), "London", "Rome")])  #215 (line in Coconut source)
    assert (_coconut_op_U3e_U2d)((_coconut_op_U2d_U3c)("London", distance(1)), "Paris") == LG.edge(distance(1), "London", "Paris")  #217 (line in Coconut source)
    assert LG.edgeLabel("London", "Rome", LG.closure(trip)) == distance(3)  #218 (line in Coconut source)
    assert LG.edgeLabel("Rome", "London", LG.closure(trip)) == distance(infinite)  #219 (line in Coconut source)
    assert show(LAM.edges([(Sum(3), 1, 2),])) == "edge (Sum {getSum = 3}) 1 2"  #220 (line in Coconut source)
    assert show(LAM.vertices([1, 2])) == "vertices [1,2]"  #221 (line in Coconut source)
    assert LAM.fromAdjacencyMaps([(1, {2: Sum(1)}), (1, {2: Sum(2), 3: Sum(0)})]) == LAM.edges([  #222 (line in Coconut source)
        (Sum(3), 1, 2), (Sum(0), 1, 3)])  #223 (line in Coconut source)
    assert LAM.vertexCount(LAM.edge(Sum(0), 1, 2)) == 2  #225 (line in Coconut source)
    assert LAM.edgeCount(LAM.edge(Sum(0), 1, 2)) == 0  #226 (line in Coconut source)
    assert LAM.skeleton(LAM.edge(Sum(1), 1, 2)) == AM.edge(1, 2)  #227 (line in Coconut source)
    assert LAM.consistent(LAM.edges([(Sum(1), 1, 2), (Sum(-1), 1, 2)]))  #228 (line in Coconut source)
    assert LAM.gmap((_coconut_complex_partial(_coconut.operator.floordiv, {1: 2}, 2, ())), LAM.edges([(Sum(1), 2, 4), (Sum(5), 3, 5)])) == LAM.edge(Sum(6), 1, 2)  #229 (line in Coconut source)
    assert LG.size(trip) == 7  #230 (line in Coconut source)
    assert LG.foldg(0, const(1), lambda _, m, n: m + n, trip) == 6  #231 (line in Coconut source)
    assert LG.buildg(lambda e, v, c: c(Sum(1), v(1), c(Sum(0), v(2), e))) == LG.edge(Sum(1), 1, 2)  #232 (line in Coconut source)
    x = LG.edge(Sum(4), 1, 2)  #233 (line in Coconut source)
    assert LG.context(const(False), x) == nothing  #234 (line in Coconut source)
    assert LG.context((_coconut_complex_partial(_coconut.operator.eq, {1: 1}, 2, ())), x) == Just(LG.Context([], [(Sum(4), 2),]))  #235 (line in Coconut source)
    assert LG.context(const(True), x) == Just(LG.Context([(Sum(4), 1),], [(Sum(4), 2),]))  #236 (line in Coconut source)
    assert LG.context((_coconut_complex_partial(_coconut.operator.eq, {1: 1}, 2, ())), LG.edge(Sum(0), 1, 2)) == Just(LG.Context([], []))  #237 (line in Coconut source)
    assert LG.context((_coconut_complex_partial(_coconut.operator.eq, {1: 4}, 2, ())), LG.vertex(3) * 1 * 4 * 1 * 5) == Just(  #238 (line in Coconut source)
        LG.Context([(one, 3), (one, 1)], [(one, 1), (one, 5)]))  #239 (line in Coconut source)



def test_optimum():  #243 (line in Coconut source)
    """The best paths, with the paths themselves."""  #244 (line in Coconut source)
    best = lambda d, x, y: Optimum(distance(d), minimum_([(x, y),]))  #245 (line in Coconut source)
    network = LAM.edges([  #246 (line in Coconut source)
        (best(1, "a", "b"), "a", "b"), (best(1, "b", "c"), "b", "c"), (best(5, "a", "c"), "a", "c"),  #247 (line in Coconut source)
        (best(2, "a", "d"), "a", "d"), (best(1, "d", "c"), "d", "c")])  #248 (line in Coconut source)
    found = LAM.edgeLabel("a", "c", LAM.transitiveClosure(network))  #250 (line in Coconut source)
    assert found == Optimum(distance(2), minimum_([("a", "b"), ("b", "c")]))  #251 (line in Coconut source)
    every = LAM.edges([  #252 (line in Coconut source)
        (Optimum(distance(d), PowerSet(_coconut.frozenset([Seq((x, y))]))), x, y)  #253 (line in Coconut source)
        for d, x, y in [(1, 1, 2), (1, 2, 4), (1, 1, 3), (1, 3, 4), (5, 1, 4)]])  #254 (line in Coconut source)
    assert LAM.edgeLabel(1, 4, LAM.transitiveClosure(every)) == Optimum(  #256 (line in Coconut source)
        distance(2), PowerSet(_coconut.frozenset([Seq((1, 2), (2, 4)), Seq((1, 3), (3, 4))])))  #257 (line in Coconut source)
    ways = LAM.emap(lambda e: Optimum(e.getOptimum, L.count(1)), every)  #259 (line in Coconut source)
    assert LAM.edgeLabel(1, 4, LAM.transitiveClosure(ways)) == Optimum(distance(2), L.count(2))  #260 (line in Coconut source)



def test_acyclic():  #263 (line in Coconut source)
    path: T.Any = A.shrink(AM.path([1, 2, 3]))  #264 (line in Coconut source)
    assert A.toAcyclic(AM.path([1, 2, 3])) == Just(path)  #265 (line in Coconut source)
    assert A.toAcyclic(AM.circuit([1, 2, 3])) == nothing  #266 (line in Coconut source)
    assert A.topSort(A.toAcyclicOrd(AM.clique([3, 1, 2]))) == [1, 2, 3]  #267 (line in Coconut source)
    assert A.fromAcyclic(A.toAcyclicOrd(AM.vertex(1) * 2 * 1)) == AM.edge(1, 2)  #268 (line in Coconut source)
    assert A.fromAcyclic(A.shrink(AM.edges([(1, 2), (2, 1), (2, 3)]))) == AM.edge(1, 3)  #269 (line in Coconut source)
    assert [show(x) for x in (A.empty, A.vertex(1), A.vertices([1, 2]), A.shrink(AM.edge(1, 2)), Just(path))] == [  #270 (line in Coconut source)
        "empty", "vertex 1", "vertices [1,2]", "(fromJust . toAcyclic) (edge 1 2)",  #271 (line in Coconut source)
        "Just ((fromJust . toAcyclic) (edges [(1,2),(2,3)]))"]  #272 (line in Coconut source)
    assert A.edgeList(A.scc(AM.vertex(3) * 1 * 4 * 1 * 5)) == [  #274 (line in Coconut source)
        (NAM.vertex(3), NAM.vertex(5)),  #275 (line in Coconut source)
        (NAM.vertex(3), NAM.clique1(NonEmpty(1, [4, 1]))),  #276 (line in Coconut source)
        (NAM.clique1(NonEmpty(1, [4, 1])), NAM.vertex(5))]  #277 (line in Coconut source)
    assert A.edgeList(A.box(A.shrink(AM.edge(1, 2)), A.shrink(AM.edge(10, 20)))) == [  #279 (line in Coconut source)
        ((1, 10), (1, 20)), ((1, 10), (2, 10)), ((1, 20), (2, 20)), ((2, 10), (2, 20))]  #280 (line in Coconut source)
    assert A.transitiveClosure(path) == A.shrink(AM.clique([1, 2, 3]))  #282 (line in Coconut source)
    assert A.transpose(path) == A.shrink(AM.path([3, 2, 1]))  #283 (line in Coconut source)
    assert A.induceJust(A.shrink(AM.edge(Just(1), nothing))) == A.vertex(1)  #284 (line in Coconut source)
    assert A.removeEdge(1, 2, path) == A.shrink(AM.vertex(1) + AM.edge(2, 3))  #285 (line in Coconut source)
    assert A.removeVertex(2, path) == A.vertices([1, 3]) == A.induce((_coconut_complex_partial(_coconut.operator.ne, {1: 2}, 2, ())), path)  #286 (line in Coconut source)
    assert (A.preSet(2, path), A.postSet(2, path)) == ({1}, {3})  #287 (line in Coconut source)
    assert (A.vertexCount(path), A.edgeCount(path)) == (3, 2)  #288 (line in Coconut source)
    x, y = path, A.vertices([1, 2])  #289 (line in Coconut source)
    assert A.vertexCount(A.union(x, y)) == 5 and A.edgeCount(A.union(x, y)) == 2  #290 (line in Coconut source)
    assert A.topSort(A.join(x, y)) == [*map(Left, [1, 2, 3]), *map(Right, [1, 2])]  #291 (line in Coconut source)
    assert A.edgeCount(A.join(x, y)) == 8  #292 (line in Coconut source)
    assert all(map(A.consistent, [x, y, A.union(x, y), A.join(x, y), A.box(x, y), A.scc(AM.circuit([1, 2]))]))  #293 (line in Coconut source)
    assert A.isSubgraphOf(path, A.transitiveClosure(path))  #294 (line in Coconut source)
    assert TG.edgeList(path) == [(1, 2), (2, 3)]  #295 (line in Coconut source)



@_coconut_tco  #298 (line in Coconut source)
def bipartite(r: random.Random) -> T.Any:  #298 (line in Coconut source)
    return _coconut_tail_call_of(B.overlay)(  #299 (line in Coconut source)
        B.vertices(  #300 (line in Coconut source)
            [r.randint(0, 3) for _ in range(r.randint(0, 2))], [r.randint(0, 3) for _ in range(r.randint(0, 2))]),  #301 (line in Coconut source)
        B.edges([(r.randint(0, 6), r.randint(0, 6)) for _ in range(r.randint(0, 9))]))  #303 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bipartite)  #298 (line in Coconut source)


if TYPE_CHECKING:  #307 (line in Coconut source)
    BLaw = _coconut.TypeAliasType("BLaw", '_coconut.typing.Callable[[T.Any, T.Any, T.Any], T.Any]')  # type: _coconut.typing.TypeAlias  #307 (line in Coconut source)
else:  #307 (line in Coconut source)
    BLaw = _coconut_type_alias('BLaw', '_coconut.typing.Callable[[T.Any, T.Any, T.Any], T.Any]', _coconut.globals())  #307 (line in Coconut source)



def b_failures(laws: T.List[BLaw]) -> T.List[(_coconut.typing.Tuple[int, int])]:  #310 (line in Coconut source)
    def made(seed: int) -> (_coconut.typing.Tuple[T.Any, T.Any, T.Any]):  #311 (line in Coconut source)
        r = random.Random(seed)  #312 (line in Coconut source)
        return (bipartite(r), bipartite(r), bipartite(r))  #313 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(made, None, lambda: {"int": lambda: int, "_coconut": lambda: _coconut, "T": lambda: T})  #311 (line in Coconut source)


    return [(i, seed) for i, law in enumerate(laws) for seed in range(40) if not law(*made(seed))]  #315 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(b_failures)  #310 (line in Coconut source)


def test_bipartite_laws():  #318 (line in Coconut source)
    assert b_failures([lambda x, y,  #319 (line in Coconut source)
        z: x + y == y + x and x + (y + z) == (x + y) + z,  #320 (line in Coconut source)
        lambda x, y, z: x * B.empty == x == B.empty * x == x + B.empty == x + x, lambda x, y,  #321 (line in Coconut source)
        z: x * y == y * x and x * (y * z) == (x * y) * z, lambda x, y,  #322 (line in Coconut source)
        z: x * (y + z) == x * y + x * z and x * y * z == x * y + x * z + y * z,  #323 (line in Coconut source)
        lambda x, y, z: x * y + x + y == x * y and x * x * x == x * x,  #324 (line in Coconut source)
        lambda x, y, z: B.swap(B.swap(x)) == x and B.edgeCount(B.swap(x)) == B.edgeCount(x),  #325 (line in Coconut source)
        lambda x, y, z: B.toBipartite(B.fromBipartite(x)) == x,  #326 (line in Coconut source)
        lambda x, y, z: B.vertices(B.leftVertexList(x), B.rightVertexList(x)) + B.edges(B.edgeList(x)) == x,  #327 (line in Coconut source)
        lambda x, y, z: B.stars(B.leftAdjacencyList(x)) + B.vertices([], B.rightVertexList(x)) == x,  #328 (line in Coconut source)
        lambda x, y, z: all(  #329 (line in Coconut source)
            map(B.consistent, [x, x + y, x * y, B.swap(x), B.removeLeftVertex(1, x), B.removeEdge(1, 2, x)])),  #330 (line in Coconut source)
        lambda x, y, z: B.vertexSet(x) == set(B.vertexList(x)) == (((set)((map)(Left, B.leftVertexSet(x)))) |  #332 (line in Coconut source)
        (set(map(Right, B.rightVertexSet(x))))),  #333 (line in Coconut source)
        lambda x, y, z: B.edgeCount(x) == len(B.edgeSet(x)) and all((B.hasEdge(a, b, x) for a, b in B.edgeList(x))),  #334 (line in Coconut source)
        lambda x, y, z: B.bimap((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())), (_coconut_complex_partial(_coconut.operator.mul, {1: 2}, 2, ())), x) == B.vertices(  #335 (line in Coconut source)
            [a + 1 for a in B.leftVertexList(x)], [b * 2 for b in B.rightVertexList(x)])  #336 (line in Coconut source)
        + B.edges([(a + 1, b * 2) for a, b in B.edgeList(x)]),  #338 (line in Coconut source)
        lambda x, y, z: B.bimap(lambda p: p[::-1], lambda p: p[::-1], B.box(x, y)) == B.box(y, x),  #339 (line in Coconut source)
        lambda x, y, z: B.box(x, B.leftVertex(())) == B.bimap(lambda a: (a, ()), lambda b: (b, ()), x),  #340 (line in Coconut source)
        lambda x, y, z: BA.isMatchingOf(BA.maxMatching(x), x),  #342 (line in Coconut source)
        lambda x, y, z: (isinstance)(BA.augmentingPath(BA.maxMatching(x), x), Left),  #343 (line in Coconut source)
        lambda x, y, z: BA.vertexCoverSize(BA.minVertexCover(x)) == BA.matchingSize(BA.maxMatching(x)),  #344 (line in Coconut source)
        lambda x, y, z: BA.isVertexCoverOf(BA.minVertexCover(x), x),  #345 (line in Coconut source)
        lambda x, y, z: BA.isIndependentSetOf(BA.maxIndependentSet(x), x),  #346 (line in Coconut source)
        lambda x, y, z: BA.independentSetSize(BA.maxIndependentSet(x)) == B.vertexCount(x) - BA.matchingSize(  #347 (line in Coconut source)
            BA.maxMatching(x)),  #348 (line in Coconut source)
        lambda x, y, z: (isinstance)(BA.detectParts(B.fromBipartite(x)), Right),  #350 (line in Coconut source)
        lambda x, y, z: odd_cycle(B.fromBipartiteWith(ident, ident, x))  #351 (line in Coconut source)
        ]) == []  #352 (line in Coconut source)



@_coconut_tco  #355 (line in Coconut source)
def odd_cycle(g: AM.AdjacencyMap[int]) -> bool:  #355 (line in Coconut source)
    _coconut_case_match_to_0 = BA.detectParts(g)  #355 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #356 (line in Coconut source)
    if TYPE_CHECKING:  #356 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #356 (line in Coconut source)
        _coconut_match_set_name_around = _coconut_sentinel  #356 (line in Coconut source)
        around = _coconut_sentinel  #356 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Left):  #356 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, Left, 'Left', 1)  # type: _coconut_matched_fields  #356 (line in Coconut source)
        if _coconut_match_temp_0 is not None:  #356 (line in Coconut source)
            _coconut_match_set_name_around = _coconut_match_temp_0[0]  #356 (line in Coconut source)
            _coconut_case_match_check_0 = True  #356 (line in Coconut source)
    if _coconut_case_match_check_0:  #356 (line in Coconut source)
        around = _coconut_match_set_name_around  #356 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #356 (line in Coconut source)
        if TYPE_CHECKING:  #356 (line in Coconut source)
            return len(around) % 2 == 1 and AM.isSubgraphOf(AM.circuit(around), AM.symmetricClosure(g))  #356 (line in Coconut source)
        else:  #356 (line in Coconut source)
            _coconut_tail_operand_0 = len(around) % 2 == 1  #356 (line in Coconut source)
            if not _coconut_tail_operand_0:  #356 (line in Coconut source)
                return _coconut_tail_operand_0  #356 (line in Coconut source)
            return _coconut_tail_call_of(AM.isSubgraphOf)(AM.circuit(around), AM.symmetricClosure(g))  #356 (line in Coconut source)

    if _coconut_case_match_check_0 is False:  #357 (line in Coconut source)
        if TYPE_CHECKING:  #357 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #357 (line in Coconut source)
            _coconut_match_set_name_parts = _coconut_sentinel  #357 (line in Coconut source)
            parts = _coconut_sentinel  #357 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Right):  #357 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_match_fields(_coconut_case_match_to_0, Right, 'Right', 1)  # type: _coconut_matched_fields  #357 (line in Coconut source)
            if _coconut_match_temp_1 is not None:  #357 (line in Coconut source)
                _coconut_match_set_name_parts = _coconut_match_temp_1[0]  #357 (line in Coconut source)
                _coconut_case_match_check_0 = True  #357 (line in Coconut source)
        if _coconut_case_match_check_0:  #357 (line in Coconut source)
            parts = _coconut_match_set_name_parts  #357 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #357 (line in Coconut source)
            return AM.vertexList(g) == sorted((x.x for x in B.vertexList(parts)))  #357 (line in Coconut source)


    if _coconut_case_match_check_0 is False:  #355 (line in Coconut source)
        if TYPE_CHECKING:  #355 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #355 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Left, 1)[0] or Left) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Right, 1)[0] or Right):  #355 (line in Coconut source)
                _coconut.match_already_handled()  #355 (line in Coconut source)
            else:  #355 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_0)  #355 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #355 (line in Coconut source)

    raise _coconut_MatchError('def odd_cycle(g: AM.AdjacencyMap[int]) -> bool = match BA.detectParts(g):', _coconut_case_match_to_0)  #355 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(odd_cycle)  #355 (line in Coconut source)


def test_bipartite():  #360 (line in Coconut source)
    likes = B.edges([("Ann", "tea"), ("Bob", "tea"), ("Bob", "milk")])  #361 (line in Coconut source)
    assert B.leftAdjacencyList(likes) == [("Ann", ["tea",]), ("Bob", ["milk", "tea"])]  #362 (line in Coconut source)
    assert B.rightAdjacencyList(likes) == [("milk", ["Bob",]), ("tea", ["Ann", "Bob"])]  #363 (line in Coconut source)
    l, r = B.leftVertex, B.rightVertex  #364 (line in Coconut source)
    assert B.swap(r(1)) * 2 == B.edge(1, 2)  #365 (line in Coconut source)
    assert l(1) * (2 + l(3)) == B.connect(l(1), B.vertices([3,], [2,]))  #366 (line in Coconut source)
    assert [show(x) for x in (B.empty, r(1), l(2), r(1) + 2, l(1) + l(2), l(1) * 2, l(1) * 2 * l(3), l(1) * 2 + l(3))] == [  #367 (line in Coconut source)
        "empty", "rightVertex 1", "leftVertex 2", "vertices [] [1,2]", "vertices [1,2] []", "edge 1 2",  #368 (line in Coconut source)
        "edges [(1,2),(3,2)]", "overlay (leftVertex 3) (edge 1 2)"]  #369 (line in Coconut source)
    assert l(1) * l(2) == B.vertices([1, 2], [])  #371 (line in Coconut source)
    assert B.vertex(Left(1)) == l(1) and B.vertex(Right(1)) == r(1)  #372 (line in Coconut source)
    assert B.hasVertex(Left(1), l(1)) and not B.hasVertex(Right(1), l(1))  #373 (line in Coconut source)
    assert B.toBipartite(AM.edge(Left(1), Left(2))) == B.vertices([1, 2], [])  #374 (line in Coconut source)
    assert B.toBipartite(AM.edge(Right(1), Left(2))) == B.edge(2, 1)  #375 (line in Coconut source)
    assert B.fromBipartite(B.edge(1, 2)) == AM.edges([(Left(1), Right(2)), (Right(2), Left(1))])  #376 (line in Coconut source)
    assert B.evenList([(1, "a"), (2, "b")]) == [1, "a", 2, "b"]  #377 (line in Coconut source)
    assert B.oddList(1, [("a", 2),]) == [1, "a", 2]  #378 (line in Coconut source)
    assert [B.path([]), B.path([1,]), B.path([1, 2])] == [B.empty, l(1), B.edge(1, 2)]  #379 (line in Coconut source)
    assert B.path([1, 2, 3, 4, 5]) == B.edges([(1, 2), (3, 2), (3, 4), (5, 4)])  #380 (line in Coconut source)
    assert B.circuit([]) == B.empty  #381 (line in Coconut source)
    assert B.circuit([(1, 2),]) == B.edge(1, 2)  #382 (line in Coconut source)
    assert B.circuit([(1, 2), (3, 4), (5, 6)]) == B.edges([(1, 2), (3, 2), (3, 4), (5, 4), (5, 6), (1, 6)])  #383 (line in Coconut source)
    assert B.mesh([1, 2], "ab") == B.biclique([(1, "a"), (2, "b")], [(1, "b"), (2, "a")])  #384 (line in Coconut source)
    assert B.mesh([1,], "a") == l((1, "a")) and B.mesh([], "ab") == B.empty  #385 (line in Coconut source)
    assert B.box(B.path([0, 1]), B.path("ab")) == B.edges([  #386 (line in Coconut source)
        ((0, "a"), (0, "b")), ((0, "a"), (1, "a")), ((1, "b"), (0, "b")), ((1, "b"), (1, "a"))])  #387 (line in Coconut source)
    assert B.removeLeftVertex(1, B.edge(1, 2)) == r(2) and B.removeRightVertex(2, B.edge(1, 2)) == l(1)  #389 (line in Coconut source)
    assert B.removeEdge(1, 2, B.edge(1, 2)) == B.vertices([1,], [2,])  #390 (line in Coconut source)



def test_detect_parts():  #393 (line in Coconut source)
    v, l = AM.vertex, B.leftVertex  #394 (line in Coconut source)
    assert [BA.detectParts(g) for g in (  #395 (line in Coconut source)
        AM.empty, v(1), AM.edge(1, 1), AM.edge(1, 2), v(0) * -1, v(1) * (v(2) + 3),  #396 (line in Coconut source)
        (v(1) + 3) * (v(2) + 4) + v(6) * 5, (v(1) + 2) * (v(3) + 4) * (v(5) + 6),  #397 (line in Coconut source)
        (v(1) + 2) * (v(3) + 4) + (v(3) + 4) * 5, v(1) * 2 * 3, v(1) * 3 * 4 + 2 * (v(1) + 2),  #398 (line in Coconut source)
        AM.clique(range(1, 11)), AM.circuit(range(1, 12)), AM.circuit(range(1, 11))  #399 (line in Coconut source)
        )] == [  #400 (line in Coconut source)
        Right(B.empty),  #401 (line in Coconut source)
        Right(l(1)),  #402 (line in Coconut source)
        Left([1,]),  #403 (line in Coconut source)
        Right(B.edge(1, 2)),  #404 (line in Coconut source)
        Right(B.edge(-1, 0)),  #405 (line in Coconut source)
        Right(B.edges([(1, 2), (1, 3)])),  #406 (line in Coconut source)
        Right((l(1) + l(3)) * (B.rightVertex(2) * 4) + l(5) * 6), Left([1, 3, 2, 4, 5]),  #407 (line in Coconut source)
        Right((l(1) + l(2)) * (B.rightVertex(3) + 4) + l(5) * (B.rightVertex(3) + 4)), Left([1, 2, 3]), Left([2,]),  #408 (line in Coconut source)
        Left([1, 2, 3]), Left(list(range(1, 12))), Right(B.circuit([(2 * x - 1, 2 * x) for x in range(1, 6)]))]  #409 (line in Coconut source)
# however long the way is, this doesn't use the stack
    assert BA.detectParts(AM.circuit(range(20001))) == Left(list(range(20001)))  #412 (line in Coconut source)



def test_matchings():  #415 (line in Coconut source)
    m: T.Any = BA.matching  #416 (line in Coconut source)
    assert show(m([(2, "a"), (1, "b")])) == 'matching [(1,"b"),(2,"a")]'  #417 (line in Coconut source)
    assert m([(1, "a"), (1, "b"), (2, "b"), (2, "a")]) == m([(2, "a"),])  #418 (line in Coconut source)
    assert m([(2, "a"), (1, "b")]).pairOfRight == {"a": 2, "b": 1}  #419 (line in Coconut source)
    assert BA.isMatchingOf(m([(1, 2),]), B.edge(1, 2)) and not BA.isMatchingOf(m([(1, 2),]), B.edge(2, 1))  #420 (line in Coconut source)
    assert BA.maxMatching(B.vertices([1, 2], [3,])) == m([])  #421 (line in Coconut source)
    assert BA.maxMatching(B.path([1, 2, 3, 4])) == m([(1, 2), (3, 4)])  #422 (line in Coconut source)
    assert BA.matchingSize(BA.maxMatching(B.circuit([(1, 2), (3, 4), (5, 6)]))) == 3  #423 (line in Coconut source)
    assert BA.matchingSize(BA.maxMatching(B.biclique(range(5), range(3)))) == 3  #424 (line in Coconut source)
    jobs = B.edges([("Ann", "cook"), ("Bob", "cook"), ("Bob", "clean")])  #425 (line in Coconut source)
    assert BA.maxMatching(jobs) == m([("Ann", "cook"), ("Bob", "clean")])  #426 (line in Coconut source)
    long = B.path(range(6001))  #427 (line in Coconut source)
    assert BA.matchingSize(BA.maxMatching(long)) == 3000  #428 (line in Coconut source)
    assert BA.minVertexCover(B.path([1, 2, 3])) == (_coconut.frozenset(), {2})  #429 (line in Coconut source)
    assert BA.minVertexCover(B.star(5, [1, 2, 3])) == ({5}, _coconut.frozenset())  #430 (line in Coconut source)
    assert BA.maxIndependentSet(B.path([1, 2, 3])) == ({1, 3}, _coconut.frozenset())  #431 (line in Coconut source)
    assert BA.maxIndependentSet(B.vertices([1,], [2, 3])) == ({1}, {2, 3})  #432 (line in Coconut source)
    assert not BA.isVertexCoverOf((_coconut.frozenset(), _coconut.frozenset()), B.edge(1, 2)) and BA.isVertexCoverOf(({1}, _coconut.frozenset()), B.edge(1, 2))  #433 (line in Coconut source)
    assert not BA.isIndependentSetOf(({1}, {2}), B.edge(1, 2)) and BA.isIndependentSetOf(({1}, _coconut.frozenset()), B.edge(1, 2))  #434 (line in Coconut source)
    assert BA.augmentingPath(m([]), B.empty) == Left((_coconut.frozenset(), _coconut.frozenset()))  #435 (line in Coconut source)
    assert BA.augmentingPath(m([]), B.edge(1, 2)) == Right([1, 2])  #436 (line in Coconut source)
    assert BA.augmentingPath(m([(1, 2),]), B.path([1, 2, 3])) == Left((_coconut.frozenset(), {2}))  #437 (line in Coconut source)
    assert BA.augmentingPath(m([(3, 2),]), B.path([1, 2, 3, 4])) == Right([1, 2, 3, 4])  #438 (line in Coconut source)



def test_docs():  #441 (line in Coconut source)
    nothing_at_all: Doc = (asTypeOf)(mempty, literal(""))  #442 (line in Coconut source)
    assert nothing_at_all != literal("") and nothing_at_all < literal("")  #443 (line in Coconut source)
    assert E.isEmpty(nothing_at_all) and not E.isEmpty(literal(""))  #444 (line in Coconut source)
    assert (_coconut_op_U3c_U3e)(literal("al"), literal("ga")) == literal("alga")  #445 (line in Coconut source)
    assert E.render((_coconut_op_U3c_U3e)(literal("al"), literal("ga"))) == "alga"  #446 (line in Coconut source)
    assert (_coconut_op_U3c_U2b_U3e)(literal("name"), literal("surname")) == literal("name surname")  #447 (line in Coconut source)
    assert (_coconut_op_U3c_U2b_U3e)(literal("x"), nothing_at_all) == literal("x") == (_coconut_op_U3c_U2b_U3e)(nothing_at_all, literal("x"))  #448 (line in Coconut source)
    assert [E.render(x) for x in (  #449 (line in Coconut source)
        E.brackets(literal("i")), E.brackets(nothing_at_all), E.doubleQuotes(E.doubleQuotes(nothing_at_all)),  #450 (line in Coconut source)
        E.indent(1, nothing_at_all), E.unlines([]), E.unlines([nothing_at_all,]), E.unlines(map(literal, ["a", "b"]))  #451 (line in Coconut source)
        )] == ["[i]", "[]", '""""', " ", "", "\n", "a\nb\n"]  #452 (line in Coconut source)
    line = lambda x: literal(f"{x}\n")  #453 (line in Coconut source)
    assert E.render(E.export(line, lambda x, y: literal(f"{x} -> {y}\n"), 1 + 2 * (G.vertex(3) + 4))) == (  #454 (line in Coconut source)
        "1\n2\n3\n4\n2 -> 3\n2 -> 4\n")  #455 (line in Coconut source)



def test_dot():  #459 (line in Coconut source)
    style = defaultStyle(lambda x: f"v{x}")._replace(  #460 (line in Coconut source)
        graphName="Example",  #461 (line in Coconut source)
        preamble=["  // This is an example", ""],  #462 (line in Coconut source)
        graphAttributes=[Attribute("label", "Example"), Attribute("labelloc", "top")],  #463 (line in Coconut source)
        defaultVertexAttributes=[Attribute("shape", "circle"),],  #464 (line in Coconut source)
        vertexAttributes=lambda x: [Attribute("color", "blue"),] if x % 2 else [],  #465 (line in Coconut source)
        edgeAttributes=lambda x, y: [Attribute("style", "dashed"),] if x * y % 2 else [])  #466 (line in Coconut source)
    graph = G.vertex(1) * 2 + G.vertex(3) * 4 * 5  #468 (line in Coconut source)
    written = """digraph Example
{
  // This is an example

  graph [label="Example" labelloc="top"]
  node [shape="circle"]
  "v1" [color="blue"]
  "v2"
  "v3" [color="blue"]
  "v4"
  "v5" [color="blue"]
  "v1" -> "v2"
  "v3" -> "v4"
  "v3" -> "v5" [style="dashed"]
  "v4" -> "v5"
}
"""  #485 (line in Coconut source)
    assert Dot.export(style, graph) == written  #486 (line in Coconut source)
    assert Dot.export(style._replace(attributeQuoting=NoQuotes()), graph) == (  #487 (line in Coconut source)
        written.replace('="', "=").replace('" labelloc', " labelloc").replace('"]', "]"))  #488 (line in Coconut source)
    assert exportAsIs(AM.edge("a", "b")) == 'digraph \n{\n  "a"\n  "b"\n  "a" -> "b"\n}\n'  #490 (line in Coconut source)
    assert exportViaShow(AM.edge("a", "b")) == 'digraph \n{\n  ""a""\n  ""b""\n  ""a"" -> ""b""\n}\n'  #491 (line in Coconut source)
