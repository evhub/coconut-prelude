#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xb8da0c9

# Compiled with Coconut version 3.4.0-post_dev75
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



import random  #6 (line in Coconut source)
if TYPE_CHECKING:  #7 (line in Coconut source)
    import typing as T  #7 (line in Coconut source)
else:  #7 (line in Coconut source)
    try:  #7 (line in Coconut source)
        T = _coconut.typing  #7 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #7 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #7 (line in Coconut source)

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
from prelude.Algebra.Graph.Label import Any  #23 (line in Coconut source)
from prelude.Algebra.Graph.Label import Label  #23 (line in Coconut source)
from prelude.Algebra.Graph.Label import Minimum  #23 (line in Coconut source)
from prelude.Algebra.Graph.Label import One  #23 (line in Coconut source)
from prelude.Algebra.Graph.Label import Optimum  #23 (line in Coconut source)
from prelude.Algebra.Graph.Label import PowerSet  #23 (line in Coconut source)
from prelude.Algebra.Graph.Label import Star  #23 (line in Coconut source)
from prelude.Algebra.Graph.Label import Symbol  #23 (line in Coconut source)
from prelude.Algebra.Graph.Label import Zero  #23 (line in Coconut source)
from prelude.Algebra.Graph.Label import capacity  #23 (line in Coconut source)
from prelude.Algebra.Graph.Label import distance  #23 (line in Coconut source)
from prelude.Algebra.Graph.Label import finite  #23 (line in Coconut source)
from prelude.Algebra.Graph.Label import getFinite  #23 (line in Coconut source)
from prelude.Algebra.Graph.Label import infinite  #23 (line in Coconut source)
from prelude.Algebra.Graph.Label import isZero  #23 (line in Coconut source)
from prelude.Algebra.Graph.Label import minimum_  #23 (line in Coconut source)
from prelude.Algebra.Graph.Label import noMinimum  #23 (line in Coconut source)
from prelude.Algebra.Graph.Label import one  #23 (line in Coconut source)
from prelude.Algebra.Graph.Label import plus  #23 (line in Coconut source)
from prelude.Algebra.Graph.Label import star  #23 (line in Coconut source)
from prelude.Algebra.Graph.Label import symbol  #23 (line in Coconut source)
from prelude.Algebra.Graph.Label import symbols  #23 (line in Coconut source)
from prelude.Algebra.Graph.Label import times  #23 (line in Coconut source)
from prelude.Algebra.Graph.Label import unsafeFinite  #23 (line in Coconut source)
from prelude.Algebra.Graph.Labelled import _coconut_op_U2d_U3c  #40 (line in Coconut source)
from prelude.Algebra.Graph.Labelled import _coconut_op_U3e_U2d  #40 (line in Coconut source)
from prelude.Data.List.NonEmpty import NonEmpty  #41 (line in Coconut source)
from prelude.Data.Monoid import Sum  #42 (line in Coconut source)
from prelude.Data.Sequence import Seq  #43 (line in Coconut source)
import prelude.Algebra.Graph as G  #44 (line in Coconut source)
import prelude.Algebra.Graph.Acyclic.AdjacencyMap as A  #45 (line in Coconut source)
import prelude.Algebra.Graph.AdjacencyMap as AM  #46 (line in Coconut source)
import prelude.Algebra.Graph.Bipartite.AdjacencyMap as B  #47 (line in Coconut source)
import prelude.Algebra.Graph.Bipartite.AdjacencyMap.Algorithm as BA  #48 (line in Coconut source)
import prelude.Algebra.Graph.Export as E  #49 (line in Coconut source)
import prelude.Algebra.Graph.Export.Dot as Dot  #50 (line in Coconut source)
import prelude.Algebra.Graph.Label as L  #51 (line in Coconut source)
import prelude.Algebra.Graph.Labelled as LG  #52 (line in Coconut source)
import prelude.Algebra.Graph.Labelled.AdjacencyMap as LAM  #53 (line in Coconut source)
import prelude.Algebra.Graph.NonEmpty.AdjacencyMap as NAM  #54 (line in Coconut source)
import prelude.Algebra.Graph.ToGraph as TG  #55 (line in Coconut source)

from prelude.tests.helpers import raised  #57 (line in Coconut source)


def semiring(zero: T.Any, unit: T.Any, a: T.Any, b: T.Any, c: T.Any) -> bool:  #60 (line in Coconut source)
    """The laws of a semiring, or a near one if there's no c."""  #61 (line in Coconut source)
    return all([  #62 (line in Coconut source)
        plus(plus(a, b), c) == plus(a, plus(b, c)),  #63 (line in Coconut source)
        plus(a, b) == plus(b, a),  #64 (line in Coconut source)
        plus(a, zero) == plus(zero, a) == a,  #65 (line in Coconut source)
        times(times(a, b), c) == times(a, times(b, c)),  #66 (line in Coconut source)
        times(a, unit) == times(unit, a) == a,  #67 (line in Coconut source)
        times(a, plus(b, c)) == plus(times(a, b), times(a, c)),  #68 (line in Coconut source)
        times(a, zero) == times(zero, a) == zero])  #69 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(semiring)  #60 (line in Coconut source)


def right_distributive(a: T.Any, b: T.Any, c: T.Any) -> bool:  #73 (line in Coconut source)
    return (times(plus(a, b), c) == plus(times(a, c), times(b, c)))  #74 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(right_distributive)  #73 (line in Coconut source)


def closed(unit: T.Any, a: T.Any) -> bool:  #78 (line in Coconut source)
    return star(a) == plus(unit, times(a, star(a))) == plus(unit, times(star(a), a))  #79 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(closed)  #78 (line in Coconut source)


AMOUNTS: T.List[T.Any] = [0, 1, 2, 5, infinite]  #82 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #82 (line in Coconut source)


@pytest.mark.parametrize("zero, unit, values, idempotent, starred", [  #85 (line in Coconut source)
    (Any(False), Any(True), [Any(False), Any(True)], True, True),  #86 (line in Coconut source)
    (distance(infinite), distance(0), list(map(distance, AMOUNTS)), True, True),  #87 (line in Coconut source)
    (capacity(0), capacity(infinite), list(map(capacity, AMOUNTS)), True, True),  #88 (line in Coconut source)
    (L.count(0), L.count(1), list(map(L.count, AMOUNTS)), False, True), (  #89 (line in Coconut source)
        PowerSet(_coconut.frozenset()),  #91 (line in Coconut source)
        PowerSet(_coconut.frozenset([""])),  #92 (line in Coconut source)
        [PowerSet(_coconut.frozenset([*xs])) for xs in (["",], [], ["a",], ["a", "bc"])],  #93 (line in Coconut source)
        True,  #94 (line in Coconut source)
        False)])  #95 (line in Coconut source)
def test_semirings(  #98 (line in Coconut source)
    zero: T.Any,  #99 (line in Coconut source)
    unit: T.Any,  #100 (line in Coconut source)
    values: T.List[T.Any],  #101 (line in Coconut source)
    idempotent: bool,  #102 (line in Coconut source)
    starred: bool):  #103 (line in Coconut source)
    assert all(  #105 (line in Coconut source)
        (semiring(zero, unit, a, b, c) and right_distributive(a, b, c)  #106 (line in Coconut source)
        for a in values  #107 (line in Coconut source)
        for b in values  #108 (line in Coconut source)
        for c in values))  #109 (line in Coconut source)
    assert all((plus(a, a) == a for a in values)) == idempotent  #111 (line in Coconut source)
    assert not starred or all((closed(unit, a) for a in values))  #112 (line in Coconut source)
    assert ((asTypeOf)(one, values[0])) == unit  #113 (line in Coconut source)
    assert ((asTypeOf)(mempty, values[0])) == zero  #114 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_semirings)  #85 (line in Coconut source)


def test_minimum():  #117 (line in Coconut source)
    values = [noMinimum, *map(minimum_, ["", "a", "ab", "b"])]  #118 (line in Coconut source)
    assert all(  #119 (line in Coconut source)
        (semiring(noMinimum, minimum_(""), a, b, c)  #120 (line in Coconut source)
        for a in values  #121 (line in Coconut source)
        for b in values  #122 (line in Coconut source)
        for c in values))  #123 (line in Coconut source)
    assert [show(x) for x in values[:3]] == ["one", show(""), show("a")]  #125 (line in Coconut source)
    assert (times)(Minimum(Just("b")), Minimum(Just("a"))) == minimum_("ba")  #126 (line in Coconut source)
    assert min(values) == minimum_("")  #127 (line in Coconut source)



def test_amounts():  #130 (line in Coconut source)
    assert finite(-1) == nothing  #131 (line in Coconut source)
    assert finite(2) == Just(unsafeFinite(2))  #132 (line in Coconut source)
    assert getFinite(infinite) == nothing  #133 (line in Coconut source)
    assert unsafeFinite(3) + 4 == unsafeFinite(7) == 4 + unsafeFinite(3)  #134 (line in Coconut source)
    assert infinite * 0 == unsafeFinite(0) != infinite * 2 == infinite  #135 (line in Coconut source)
    assert sorted([infinite, unsafeFinite(2), unsafeFinite(1)]) == [  #136 (line in Coconut source)
        unsafeFinite(1), unsafeFinite(2), infinite]  #137 (line in Coconut source)
    assert [show(x) for x in (infinite, unsafeFinite(3), distance(3), capacity(infinite), distance(infinite))] == [  #139 (line in Coconut source)
        "infinite", "3", "3", "capacity infinite", "distance infinite"]  #140 (line in Coconut source)
    assert (isinstance)(raised(lambda: distance(-1)), ValueError)  #142 (line in Coconut source)



def test_regular_expressions():  #145 (line in Coconut source)
    a, b = symbol("a"), symbol("b")  #146 (line in Coconut source)
    assert times(a, One()) == a == plus(Zero(), a)  #147 (line in Coconut source)
    assert isZero(times(a, Zero()))  #148 (line in Coconut source)
    assert star(star(a)) == Star(a) == plus(One(), star(a))  #149 (line in Coconut source)
    assert star(Zero()) == One()  #150 (line in Coconut source)
    assert symbols("ab") == plus(a, plus(b, Zero()))  #151 (line in Coconut source)
    assert ((fmap)(ord, a)) == Symbol(97)  #152 (line in Coconut source)
    letters: T.List[Label[int]] = [symbol(1), symbol(2)]  #153 (line in Coconut source)
    x, y = letters  #154 (line in Coconut source)
    assert show(plus(times(x, y), star(x))) == "1 ; 2 | 1*"  #155 (line in Coconut source)
    assert show(star(plus(x, y))) == "(1 | 2)*"  #156 (line in Coconut source)
    # an automaton: what's read between two states
    machine = LG.overlays([LG.edge(x, "s", "t"), LG.edge(y, "t", "t")])  #158 (line in Coconut source)
    assert show(LG.edgeLabel("s", "t", (LG.fromAdjacencyMap)(LAM.transitiveClosure(LG.toAdjacencyMap(machine))))) == (  #159 (line in Coconut source)
        show(plus(x, times(times(x, star(y)), y))))  #160 (line in Coconut source)



@_coconut_tco  #164 (line in Coconut source)
def labelled(g: T.Any, r: random.Random, label: _coconut.typing.Callable[[int], T.Any]) -> T.Any:  #164 (line in Coconut source)
    return _coconut_tail_call_of(g.overlays)([  #165 (line in Coconut source)
        g.vertices([r.randint(0, 5) for _ in range(r.randint(0, 2))]),  #166 (line in Coconut source)
        g.edges([  #167 (line in Coconut source)
                (label(r.randint(0, 4)), r.randint(0, 5), r.randint(0, 5))  #169 (line in Coconut source)
                for _ in range(r.randint(0, 7))])])  #170 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(labelled)  #164 (line in Coconut source)


if TYPE_CHECKING:  #176 (line in Coconut source)
    Law = _coconut.TypeAliasType("Law", '_coconut.typing.Callable[[T.Any, T.Any, T.Any, T.Any, T.Any, T.Any, int, int], T.Any]')  # type: _coconut.typing.TypeAlias  #176 (line in Coconut source)
else:  #176 (line in Coconut source)
    Law = _coconut_type_alias('Law', '_coconut.typing.Callable[[T.Any, T.Any, T.Any, T.Any, T.Any, T.Any, int, int], T.Any]', _coconut.globals())  #176 (line in Coconut source)



def failures(g: T.Any, label: _coconut.typing.Callable[[int], T.Any], laws: T.List[Law]) -> T.List[(_coconut.typing.Tuple[int, int])]:  #179 (line in Coconut source)
    """Which laws don't hold for a module's graphs with these labels, and which seeds were used."""  #180 (line in Coconut source)

    def holds(law: Law, seed: int) -> bool:  #182 (line in Coconut source)
        r = random.Random(seed)  #183 (line in Coconut source)
        # (with a label that isn't zero, so that it's known which type they are)
        made = lambda: labelled(g, r, label) + g.edge(label(3), 1, 4)  #185 (line in Coconut source)
        return bool(  #186 (line in Coconut source)
            law(  #187 (line in Coconut source)
                g,  #188 (line in Coconut source)
                made(),  #189 (line in Coconut source)
                made(),  #190 (line in Coconut source)
                made(),  #191 (line in Coconut source)
                label(r.randint(0, 4)),  #192 (line in Coconut source)
                label(r.randint(0, 4)),  #193 (line in Coconut source)
                r.randint(0, 5),  #194 (line in Coconut source)
                r.randint(0, 5)))  #195 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(holds, None, lambda: {"Law": lambda: Law, "int": lambda: int, "bool": lambda: bool})  #182 (line in Coconut source)


    return [  #199 (line in Coconut source)
        (i, seed)  #200 (line in Coconut source)
        for i, law in enumerate(laws)  #201 (line in Coconut source)
        for seed in range(30)  #202 (line in Coconut source)
        if not holds(law, seed)]  #203 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(failures)  #179 (line in Coconut source)


LABELLED: T.List[Law] = [  #207 (line in Coconut source)
    lambda g, x, y, z, e, f, a, b: g.overlay(x, y) == g.overlay(y, x) == x + y,  #208 (line in Coconut source)
    lambda g, x, y, z, e, f, a, b: g.overlay(x, g.overlay(y, z)) == g.overlay(  #209 (line in Coconut source)
        g.overlay(x, y), z),  #210 (line in Coconut source)
    lambda g, x, y, z, e, f, a, b: g.overlay(x, g.empty) == x == g.connect(e, g.empty, x),  #212 (line in Coconut source)
    lambda g, x, y, z, e, f, a, b: g.edge(e, a, b) == g.connect(  #213 (line in Coconut source)
        e, g.vertex(a), g.vertex(b)),  #214 (line in Coconut source)
    lambda g, x, y, z, e, f, a, b: ((asTypeOf)(g.edgeLabel(a, b, g.edge(e, a, b)), e)) == e,  #216 (line in Coconut source)
    lambda g, x, y, z, e, f, a, b: g.hasEdge(a, b, g.edge(e, a, b)) == (  #217 (line in Coconut source)
        e != (asTypeOf)(mempty, e)),  #218 (line in Coconut source)
    lambda g, x, y, z, e, f, a, b:  #220 (line in Coconut source)
        ((asTypeOf)(g.edgeLabel(a, b, g.overlay(g.edge(e, a, b), g.edge(f, a, b))), e)) == (_coconut_op_U3c_U3e)(e,  #221 (line in Coconut source)
    f),  #222 (line in Coconut source)
    lambda g, x, y, z, e, f, a, b: ((asTypeOf)(g.edgeLabel(a, b, g.overlay(x, y)), e)) ==  #223 (line in Coconut source)
    ((asTypeOf)(((_coconut_op_U3c_U3e)(g.edgeLabel(a, b, x), g.edgeLabel(a, b, y))), e)),  #224 (line in Coconut source)
    lambda g, x, y, z, e, f, a, b: g.hasVertex(a, g.connect(e, x, y)) == (  #225 (line in Coconut source)
        g.hasVertex(a, x) or g.hasVertex(a, y)),  #226 (line in Coconut source)
    lambda g, x, y, z, e, f, a, b: g.edges(g.edgeList(x)) + g.vertices(  #228 (line in Coconut source)
        g.vertexList(x)  #229 (line in Coconut source)
    ) == x,  #230 (line in Coconut source)
    lambda g, x, y, z, e, f, a, b: g.edgeSet(x) == set(g.edgeList(x)),  #231 (line in Coconut source)
    lambda g, x, y, z, e, f, a, b: g.isSubgraphOf(g.empty, x) and g.isSubgraphOf(  #232 (line in Coconut source)
        g.vertex(a), g.edge(e, a, b)),  #233 (line in Coconut source)
    lambda g, x, y, z, e, f, a, b: x <= x + y,  #235 (line in Coconut source)
    lambda g, x, y, z, e, f, a, b: not g.hasVertex(a, g.removeVertex(a, x)),  #236 (line in Coconut source)
    lambda g, x, y, z, e, f, a, b: not g.hasEdge(a, b, g.removeEdge(a, b, x)),  #237 (line in Coconut source)
    lambda g, x, y, z, e, f, a, b: g.removeEdge(a, b, g.edge(e, a, b)) == g.vertices(  #238 (line in Coconut source)
        [a, b]),  #239 (line in Coconut source)
    lambda g, x, y, z, e, f, a, b: g.removeEdge(  #241 (line in Coconut source)
        a, b, g.removeVertex(a, x)  #242 (line in Coconut source)
    ) == g.removeVertex(a, x),  #243 (line in Coconut source)
    lambda g, x, y, z, e, f, a, b: g.replaceEdge(e, a, b, g.edge(f, a, b)) == g.edge(  #244 (line in Coconut source)
        e, a, b),  #245 (line in Coconut source)
    lambda g, x, y, z, e, f, a, b:  #247 (line in Coconut source)
        ((asTypeOf)(g.edgeLabel(a, b, g.replaceEdge(e, a, b, x)), e)) == e,  #248 (line in Coconut source)
    lambda g, x, y, z, e, f, a, b: g.replaceVertex(a, a, x) == x,  #250 (line in Coconut source)
    lambda g, x, y, z, e, f, a, b: g.replaceVertex(a, b, g.vertex(a)) == g.vertex(b),  #251 (line in Coconut source)
    lambda g, x, y, z, e, f, a, b: g.transpose(g.edge(e, a, b)) == g.edge(e, b, a),  #252 (line in Coconut source)
    lambda g, x, y, z, e, f, a, b: g.transpose(g.transpose(x)) == x,  #253 (line in Coconut source)
    lambda g, x, y, z, e, f, a, b: g.emap(ident, x) == x == g.induce(const(True), x),  #254 (line in Coconut source)
    lambda g, x, y, z, e, f, a, b: g.induce((_coconut_complex_partial(_coconut.operator.ne, {1: a}, 2, ())), x) == g.removeVertex(a, x),  #255 (line in Coconut source)
    lambda g, x, y, z, e, f, a, b: g.symmetricClosure(x) == g.overlay(x, g.transpose(x)),  #256 (line in Coconut source)
    lambda g, x, y, z, e, f, a, b: TG.adjacencyMap(x) == {  #257 (line in Coconut source)
        v: {w for _, u, w in g.edgeList(x) if u == v} for v in g.vertexList(x)}]  #258 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #207 (line in Coconut source)

CLOSURES: T.List[Law] = [  #262 (line in Coconut source)
    lambda g, x, y, z, e, f, a, b: g.closure(x) == g.reflexiveClosure(  #263 (line in Coconut source)
        g.transitiveClosure(x))  #264 (line in Coconut source)
    == g.transitiveClosure(g.reflexiveClosure(x)),  #266 (line in Coconut source)
    lambda g, x, y, z, e, f, a, b: g.closure(g.closure(x)) == g.closure(x),  #267 (line in Coconut source)
    lambda g, x, y, z, e, f, a, b: g.transitiveClosure(  #268 (line in Coconut source)
        g.transitiveClosure(x)  #269 (line in Coconut source)
    ) == g.transitiveClosure(x),  #270 (line in Coconut source)
    lambda g, x, y, z, e, f, a, b: g.reflexiveClosure(  #271 (line in Coconut source)
        g.reflexiveClosure(x)  #272 (line in Coconut source)
    ) == g.reflexiveClosure(x),  #273 (line in Coconut source)
    lambda g, x, y, z, e, f, a, b: TG.postSet(a, g.closure(x)) == set(TG.reachable(x, a)),  #274 (line in Coconut source)
    lambda g, x, y, z, e, f, a, b:  #275 (line in Coconut source)
    (asTypeOf)(  #277 (line in Coconut source)
    g.edgeLabel(  #275 (line in Coconut source)
        11, 13, g.transitiveClosure(g.edges([(e, 11, 12), (f, 12, 13)]))),  #276 (line in Coconut source)
    e) == times(e, f),  #277 (line in Coconut source)
    lambda g, x, y, z, e, f, a, b: not g.hasEdge(1, 2, g.edge(e, 1, 2)) or g.closure(  #278 (line in Coconut source)
        g.edge(e, 1, 2))  #279 (line in Coconut source)
    == g.edges([((asTypeOf)(one, e), 1, 1), (e, 1, 2), ((asTypeOf)(one, e), 2, 2)])]  #281 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #262 (line in Coconut source)


@pytest.mark.parametrize("g", [LAM, LG], ids=(((lambda _coconut_obj: _coconut_obj.__name__) if TYPE_CHECKING else _coconut.operator.attrgetter("__name__"))))  #285 (line in Coconut source)
def test_labelled_laws(g: T.Any):  #286 (line in Coconut source)
    to_distance = lambda n: distance(infinite if n == 0 else n)  #287 (line in Coconut source)
    assert failures(g, Sum, LABELLED) == []  #288 (line in Coconut source)
    assert failures(g, to_distance, LABELLED + CLOSURES) == []  #289 (line in Coconut source)
    assert failures(g, lambda n: Any(n > 1), LABELLED + CLOSURES) == []  #290 (line in Coconut source)
    assert failures(g, capacity, CLOSURES) == []  #291 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_labelled_laws)  #285 (line in Coconut source)


def test_labelled():  #294 (line in Coconut source)
    trip = LG.edges([  #295 (line in Coconut source)
        (distance(1), "London", "Paris"),  #296 (line in Coconut source)
        (distance(2), "Paris", "Rome"),  #297 (line in Coconut source)
        (distance(9), "London", "Rome")])  #298 (line in Coconut source)
    assert (_coconut_op_U3e_U2d)((_coconut_op_U2d_U3c)("London", distance(1)), "Paris") == LG.edge(distance(1), "London", "Paris")  #300 (line in Coconut source)
    assert LG.edgeLabel("London", "Rome", LG.closure(trip)) == distance(3)  #301 (line in Coconut source)
    assert LG.edgeLabel("Rome", "London", LG.closure(trip)) == distance(infinite)  #302 (line in Coconut source)
    assert show(LAM.edges([(Sum(3), 1, 2),])) == "edge (Sum {getSum = 3}) 1 2"  #303 (line in Coconut source)
    assert show(LAM.vertices([1, 2])) == "vertices [1,2]"  #304 (line in Coconut source)
    assert LAM.fromAdjacencyMaps([(1, {2: Sum(1)}), (1, {2: Sum(2), 3: Sum(0)})]) == LAM.edges([  #305 (line in Coconut source)
        (Sum(3), 1, 2), (Sum(0), 1, 3)])  #306 (line in Coconut source)
    assert LAM.vertexCount(LAM.edge(Sum(0), 1, 2)) == 2  #308 (line in Coconut source)
    assert LAM.edgeCount(LAM.edge(Sum(0), 1, 2)) == 0  #309 (line in Coconut source)
    assert LAM.skeleton(LAM.edge(Sum(1), 1, 2)) == AM.edge(1, 2)  #310 (line in Coconut source)
    assert LAM.consistent(LAM.edges([(Sum(1), 1, 2), (Sum(-1), 1, 2)]))  #311 (line in Coconut source)
    assert LAM.gmap((_coconut_complex_partial(_coconut.operator.floordiv, {1: 2}, 2, ())), LAM.edges([(Sum(1), 2, 4), (Sum(5), 3, 5)])) == LAM.edge(  #312 (line in Coconut source)
        Sum(6), 1, 2)  #313 (line in Coconut source)
    assert LG.size(trip) == 7  #315 (line in Coconut source)
    assert LG.foldg(0, const(1), lambda _, m, n: m + n, trip) == 6  #316 (line in Coconut source)
    assert LG.buildg(lambda e, v, c: c(Sum(1), v(1), c(Sum(0), v(2), e))) == LG.edge(  #317 (line in Coconut source)
        Sum(1), 1, 2)  #318 (line in Coconut source)
    x = LG.edge(Sum(4), 1, 2)  #320 (line in Coconut source)
    assert LG.context(const(False), x) == nothing  #321 (line in Coconut source)
    assert LG.context((_coconut_complex_partial(_coconut.operator.eq, {1: 1}, 2, ())), x) == Just(LG.Context([], [(Sum(4), 2),]))  #322 (line in Coconut source)
    assert LG.context(const(True), x) == Just(LG.Context([(Sum(4), 1),], [(Sum(4), 2),]))  #323 (line in Coconut source)
    assert LG.context((_coconut_complex_partial(_coconut.operator.eq, {1: 1}, 2, ())), LG.edge(Sum(0), 1, 2)) == Just(LG.Context([], []))  #324 (line in Coconut source)
    assert LG.context((_coconut_complex_partial(_coconut.operator.eq, {1: 4}, 2, ())), LG.vertex(3) * 1 * 4 * 1 * 5) == Just(  #325 (line in Coconut source)
        LG.Context([(one, 3), (one, 1)], [(one, 1), (one, 5)]))  #326 (line in Coconut source)



def test_optimum():  #330 (line in Coconut source)
    """The best paths, with the paths themselves."""  #331 (line in Coconut source)
    best = lambda d, x, y: Optimum(distance(d), minimum_([(x, y),]))  #332 (line in Coconut source)
    network = LAM.edges([  #333 (line in Coconut source)
        (best(1, "a", "b"), "a", "b"),  #334 (line in Coconut source)
        (best(1, "b", "c"), "b", "c"),  #335 (line in Coconut source)
        (best(5, "a", "c"), "a", "c"),  #336 (line in Coconut source)
        (best(2, "a", "d"), "a", "d"), (best(1, "d", "c"), "d", "c")])  #337 (line in Coconut source)
    found = LAM.edgeLabel("a", "c", LAM.transitiveClosure(network))  #339 (line in Coconut source)
    assert found == Optimum(distance(2), minimum_([("a", "b"), ("b", "c")]))  #340 (line in Coconut source)
    every = LAM.edges([  #341 (line in Coconut source)
        (Optimum(distance(d), PowerSet(_coconut.frozenset([Seq((x, y))]))), x, y)  #342 (line in Coconut source)
        for d, x, y in [(1, 1, 2), (1, 2, 4), (1, 1, 3), (1, 3, 4), (5, 1, 4)]])  #343 (line in Coconut source)
    assert LAM.edgeLabel(1, 4, LAM.transitiveClosure(every)) == Optimum(  #345 (line in Coconut source)
        distance(2), PowerSet(_coconut.frozenset([Seq((1, 2), (2, 4)), Seq((1, 3), (3, 4))])))  #346 (line in Coconut source)
    ways = LAM.emap(lambda e: Optimum(e.getOptimum, L.count(1)), every)  #348 (line in Coconut source)
    assert LAM.edgeLabel(1, 4, LAM.transitiveClosure(ways)) == Optimum(  #349 (line in Coconut source)
        distance(2), L.count(2))  #350 (line in Coconut source)



def test_acyclic():  #354 (line in Coconut source)
    path: T.Any = A.shrink(AM.path([1, 2, 3]))  #355 (line in Coconut source)
    assert A.toAcyclic(AM.path([1, 2, 3])) == Just(path)  #356 (line in Coconut source)
    assert A.toAcyclic(AM.circuit([1, 2, 3])) == nothing  #357 (line in Coconut source)
    assert A.topSort(A.toAcyclicOrd(AM.clique([3, 1, 2]))) == [1, 2, 3]  #358 (line in Coconut source)
    assert A.fromAcyclic(A.toAcyclicOrd(AM.vertex(1) * 2 * 1)) == AM.edge(1, 2)  #359 (line in Coconut source)
    assert A.fromAcyclic(A.shrink(AM.edges([(1, 2), (2, 1), (2, 3)]))) == AM.edge(1, 3)  #360 (line in Coconut source)
    assert [show(x) for x in (A.empty, A.vertex(1), A.vertices([1, 2]), A.shrink(AM.edge(1, 2)), Just(path))] == [  #361 (line in Coconut source)
        "empty", "vertex 1", "vertices [1,2]", "(fromJust . toAcyclic) (edge 1 2)",  #362 (line in Coconut source)
        "Just ((fromJust . toAcyclic) (edges [(1,2),(2,3)]))"]  #363 (line in Coconut source)
    assert A.edgeList(A.scc(AM.vertex(3) * 1 * 4 * 1 * 5)) == [  #365 (line in Coconut source)
        (NAM.vertex(3), NAM.vertex(5)),  #366 (line in Coconut source)
        (NAM.vertex(3), NAM.clique1(NonEmpty(1, [4, 1]))),  #367 (line in Coconut source)
        (NAM.clique1(NonEmpty(1, [4, 1])), NAM.vertex(5))]  #368 (line in Coconut source)
    assert A.edgeList(A.box(A.shrink(AM.edge(1, 2)), A.shrink(AM.edge(10, 20)))) == [  #370 (line in Coconut source)
        ((1, 10), (1, 20)), ((1, 10), (2, 10)), ((1, 20), (2, 20)), ((2, 10), (2, 20))]  #371 (line in Coconut source)
    assert A.transitiveClosure(path) == A.shrink(AM.clique([1, 2, 3]))  #373 (line in Coconut source)
    assert A.transpose(path) == A.shrink(AM.path([3, 2, 1]))  #374 (line in Coconut source)
    assert A.induceJust(A.shrink(AM.edge(Just(1), nothing))) == A.vertex(1)  #375 (line in Coconut source)
    assert A.removeEdge(1, 2, path) == A.shrink(AM.vertex(1) + AM.edge(2, 3))  #376 (line in Coconut source)
    assert A.removeVertex(2, path) == A.vertices([1, 3]) == A.induce((_coconut_complex_partial(_coconut.operator.ne, {1: 2}, 2, ())), path)  #377 (line in Coconut source)
    assert (A.preSet(2, path), A.postSet(2, path)) == ({1}, {3})  #378 (line in Coconut source)
    assert (A.vertexCount(path), A.edgeCount(path)) == (3, 2)  #379 (line in Coconut source)
    x, y = path, A.vertices([1, 2])  #380 (line in Coconut source)
    assert A.vertexCount(A.union(x, y)) == 5 and A.edgeCount(A.union(x, y)) == 2  #381 (line in Coconut source)
    assert A.topSort(A.join(x, y)) == [*map(Left, [1, 2, 3]), *map(Right, [1, 2])]  #382 (line in Coconut source)
    assert A.edgeCount(A.join(x, y)) == 8  #383 (line in Coconut source)
    assert all(  #384 (line in Coconut source)
        map(  #385 (line in Coconut source)
            A.consistent,  #386 (line in Coconut source)
            [x, y, A.union(x, y), A.join(x, y), A.box(x, y), A.scc(AM.circuit([1, 2]))]))  #387 (line in Coconut source)
    assert A.isSubgraphOf(path, A.transitiveClosure(path))  #390 (line in Coconut source)
    assert TG.edgeList(path) == [(1, 2), (2, 3)]  #391 (line in Coconut source)



@_coconut_tco  #394 (line in Coconut source)
def bipartite(r: random.Random) -> T.Any:  #394 (line in Coconut source)
    return _coconut_tail_call_of(B.overlay)(  #395 (line in Coconut source)
        B.vertices(  #396 (line in Coconut source)
            [r.randint(0, 3) for _ in range(r.randint(0, 2))],  #397 (line in Coconut source)
            [r.randint(0, 3) for _ in range(r.randint(0, 2))]),  #398 (line in Coconut source)
        B.edges([(r.randint(0, 6), r.randint(0, 6)) for _ in range(r.randint(0, 9))]))  #400 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bipartite)  #394 (line in Coconut source)


if TYPE_CHECKING:  #404 (line in Coconut source)
    BLaw = _coconut.TypeAliasType("BLaw", '_coconut.typing.Callable[[T.Any, T.Any, T.Any], T.Any]')  # type: _coconut.typing.TypeAlias  #404 (line in Coconut source)
else:  #404 (line in Coconut source)
    BLaw = _coconut_type_alias('BLaw', '_coconut.typing.Callable[[T.Any, T.Any, T.Any], T.Any]', _coconut.globals())  #404 (line in Coconut source)



def b_failures(laws: T.List[BLaw]) -> T.List[(_coconut.typing.Tuple[int, int])]:  #407 (line in Coconut source)
    def made(seed: int) -> (_coconut.typing.Tuple[T.Any, T.Any, T.Any]):  #408 (line in Coconut source)
        r = random.Random(seed)  #409 (line in Coconut source)
        return (bipartite(r), bipartite(r), bipartite(r))  #410 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(made, None, lambda: {"int": lambda: int, "_coconut": lambda: _coconut, "T": lambda: T})  #408 (line in Coconut source)


    return [  #412 (line in Coconut source)
        (i, seed)  #413 (line in Coconut source)
        for i, law in enumerate(laws)  #414 (line in Coconut source)
        for seed in range(40)  #415 (line in Coconut source)
        if not law(*made(seed))]  #416 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(b_failures)  #407 (line in Coconut source)


def test_bipartite_laws():  #420 (line in Coconut source)
    assert b_failures([lambda x, y,  #421 (line in Coconut source)
        z: x + y == y + x and x + (y + z) == (x + y) + z,  #422 (line in Coconut source)
        lambda x, y, z: x * B.empty == x == B.empty * x == x + B.empty == x + x, lambda x, y,  #423 (line in Coconut source)
        z: x * y == y * x and x * (y * z) == (x * y) * z, lambda x, y,  #424 (line in Coconut source)
        z: x * (y + z) == x * y + x * z and x * y * z == x * y + x * z + y * z,  #425 (line in Coconut source)
        lambda x, y, z: x * y + x + y == x * y and x * x * x == x * x,  #426 (line in Coconut source)
        lambda x, y, z: B.swap(B.swap(x)) == x and B.edgeCount(B.swap(x)) == B.edgeCount(x),  #427 (line in Coconut source)
        lambda x, y, z: B.toBipartite(B.fromBipartite(x)) == x,  #428 (line in Coconut source)
        lambda x, y, z: B.vertices(B.leftVertexList(x), B.rightVertexList(x)) + B.edges(  #429 (line in Coconut source)
            B.edgeList(x)  #430 (line in Coconut source)
        ) == x,  #431 (line in Coconut source)
        lambda x, y, z: B.stars(B.leftAdjacencyList(x)) + B.vertices(  #432 (line in Coconut source)
            [], B.rightVertexList(x)  #433 (line in Coconut source)
        ) == x,  #434 (line in Coconut source)
        lambda x, y, z: all(  #435 (line in Coconut source)
            map(  #436 (line in Coconut source)
                B.consistent, [  #437 (line in Coconut source)
                    x,  #439 (line in Coconut source)
                    x + y,  #440 (line in Coconut source)
                    x * y,  #441 (line in Coconut source)
                    B.swap(x),  #442 (line in Coconut source)
                    B.removeLeftVertex(1, x),  #443 (line in Coconut source)
                    B.removeEdge(1, 2, x)])),  #444 (line in Coconut source)
        lambda x, y, z: B.vertexSet(x) == set(B.vertexList(x)) ==  #448 (line in Coconut source)
        (((set)((map)(Left,  #450 (line in Coconut source)
        B.leftVertexSet(  #448 (line in Coconut source)
            x)))) |  #449 (line in Coconut source)
        (set(map(Right, B.rightVertexSet(x))))),  #451 (line in Coconut source)
        lambda x, y, z: B.edgeCount(x) == len(B.edgeSet(x)) and all(  #452 (line in Coconut source)
            (B.hasEdge(a, b, x) for a, b in B.edgeList(x))),  #453 (line in Coconut source)
        lambda x, y, z: B.bimap((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())), (_coconut_complex_partial(_coconut.operator.mul, {1: 2}, 2, ())), x) == B.vertices(  #455 (line in Coconut source)
            [a + 1 for a in B.leftVertexList(x)], [b * 2 for b in B.rightVertexList(x)])  #456 (line in Coconut source)
        + B.edges([(a + 1, b * 2) for a, b in B.edgeList(x)]),  #458 (line in Coconut source)
        lambda x, y, z: B.bimap(lambda p: p[::-1], lambda p: p[::-1], B.box(x, y)) == B.box(y, x),  #459 (line in Coconut source)
        lambda x, y, z: B.box(x, B.leftVertex(())) == B.bimap(  #460 (line in Coconut source)
            lambda a: (a, ()), lambda b: (b, ()), x),  #461 (line in Coconut source)
        # matchings, and what they prove
        lambda x, y, z: BA.isMatchingOf(BA.maxMatching(x), x),  #464 (line in Coconut source)
        lambda x, y, z: (isinstance)(BA.augmentingPath(BA.maxMatching(x), x), Left),  #465 (line in Coconut source)
        lambda x, y, z: BA.vertexCoverSize(BA.minVertexCover(x)) == BA.matchingSize(  #466 (line in Coconut source)
            BA.maxMatching(x)),  #467 (line in Coconut source)
        lambda x, y, z: BA.isVertexCoverOf(BA.minVertexCover(x), x),  #469 (line in Coconut source)
        lambda x, y, z: BA.isIndependentSetOf(BA.maxIndependentSet(x), x),  #470 (line in Coconut source)
        lambda x, y, z: BA.independentSetSize(BA.maxIndependentSet(x)) == B.vertexCount(x) - BA.matchingSize(  #471 (line in Coconut source)
            BA.maxMatching(x)),  #472 (line in Coconut source)
        lambda x, y, z: (isinstance)(BA.detectParts(B.fromBipartite(x)), Right),  #474 (line in Coconut source)
        lambda x, y, z: odd_cycle(B.fromBipartiteWith(ident, ident, x))  #475 (line in Coconut source)
        ]) == []  #476 (line in Coconut source)



@_coconut_tco  #479 (line in Coconut source)
def odd_cycle(g: AM.AdjacencyMap[int]) -> bool:  #479 (line in Coconut source)
    _coconut_case_match_to_0 = BA.detectParts(g)  #479 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #480 (line in Coconut source)
    if TYPE_CHECKING:  #480 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #480 (line in Coconut source)
        _coconut_match_set_name_around = _coconut_sentinel  #480 (line in Coconut source)
        around = _coconut_sentinel  #480 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Left):  #480 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, Left, 'Left', 1)  # type: _coconut_matched_fields  #480 (line in Coconut source)
        if _coconut_match_temp_0 is not None:  #480 (line in Coconut source)
            _coconut_match_set_name_around = _coconut_match_temp_0[0]  #480 (line in Coconut source)
            _coconut_case_match_check_0 = True  #480 (line in Coconut source)
    if _coconut_case_match_check_0:  #480 (line in Coconut source)
        around = _coconut_match_set_name_around  #480 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #480 (line in Coconut source)
        if TYPE_CHECKING:  #480 (line in Coconut source)
            return len(around) % 2 == 1 and AM.isSubgraphOf(  #480 (line in Coconut source)
                AM.circuit(around), AM.symmetricClosure(g))  #481 (line in Coconut source)
        else:  #480 (line in Coconut source)
            _coconut_tail_operand_0 = len(around) % 2 == 1  #480 (line in Coconut source)
            if not _coconut_tail_operand_0:  #480 (line in Coconut source)
                return _coconut_tail_operand_0  #480 (line in Coconut source)
            return _coconut_tail_call_of(AM.isSubgraphOf)(  #480 (line in Coconut source)
                AM.circuit(around), AM.symmetricClosure(g))  #481 (line in Coconut source)

    if _coconut_case_match_check_0 is False:  #483 (line in Coconut source)
        if TYPE_CHECKING:  #483 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #483 (line in Coconut source)
            _coconut_match_set_name_parts = _coconut_sentinel  #483 (line in Coconut source)
            parts = _coconut_sentinel  #483 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Right):  #483 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_match_fields(_coconut_case_match_to_0, Right, 'Right', 1)  # type: _coconut_matched_fields  #483 (line in Coconut source)
            if _coconut_match_temp_1 is not None:  #483 (line in Coconut source)
                _coconut_match_set_name_parts = _coconut_match_temp_1[0]  #483 (line in Coconut source)
                _coconut_case_match_check_0 = True  #483 (line in Coconut source)
        if _coconut_case_match_check_0:  #483 (line in Coconut source)
            parts = _coconut_match_set_name_parts  #483 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #483 (line in Coconut source)
            return AM.vertexList(g) == sorted((x.x for x in B.vertexList(parts)))  #483 (line in Coconut source)


    if _coconut_case_match_check_0 is False:  #479 (line in Coconut source)
        if TYPE_CHECKING:  #479 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #479 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Left, 1)[0] or Left) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Right, 1)[0] or Right):  #479 (line in Coconut source)
                _coconut.match_already_handled()  #479 (line in Coconut source)
            else:  #479 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_0)  #479 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #479 (line in Coconut source)

    raise _coconut_MatchError('def odd_cycle(g: AM.AdjacencyMap[int]) -> bool = match BA.detectParts(g):', _coconut_case_match_to_0)  #479 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(odd_cycle)  #479 (line in Coconut source)


def test_bipartite():  #486 (line in Coconut source)
    likes = B.edges([("Ann", "tea"), ("Bob", "tea"), ("Bob", "milk")])  #487 (line in Coconut source)
    assert B.leftAdjacencyList(likes) == [("Ann", ["tea",]), ("Bob", ["milk", "tea"])]  #488 (line in Coconut source)
    assert B.rightAdjacencyList(likes) == [("milk", ["Bob",]), ("tea", ["Ann", "Bob"])]  #489 (line in Coconut source)
    l, r = B.leftVertex, B.rightVertex  #490 (line in Coconut source)
    assert B.swap(r(1)) * 2 == B.edge(1, 2)  #491 (line in Coconut source)
    assert l(1) * (2 + l(3)) == B.connect(l(1), B.vertices([3,], [2,]))  #492 (line in Coconut source)
    assert [show(x) for x in (B.empty, r(1), l(2), r(1) + 2, l(1) + l(2), l(1) * 2, l(1) * 2 * l(3), l(1) * 2 + l(3))] == [  #493 (line in Coconut source)
        "empty",  #494 (line in Coconut source)
        "rightVertex 1",  #495 (line in Coconut source)
        "leftVertex 2",  #496 (line in Coconut source)
        "vertices [] [1,2]",  #497 (line in Coconut source)
        "vertices [1,2] []",  #498 (line in Coconut source)
        "edge 1 2",  #499 (line in Coconut source)
        "edges [(1,2),(3,2)]", "overlay (leftVertex 3) (edge 1 2)"]  #500 (line in Coconut source)
    assert l(1) * l(2) == B.vertices([1, 2], [])  #502 (line in Coconut source)
    assert B.vertex(Left(1)) == l(1) and B.vertex(Right(1)) == r(1)  #503 (line in Coconut source)
    assert B.hasVertex(Left(1), l(1)) and not B.hasVertex(Right(1), l(1))  #504 (line in Coconut source)
    assert B.toBipartite(AM.edge(Left(1), Left(2))) == B.vertices([1, 2], [])  #505 (line in Coconut source)
    assert B.toBipartite(AM.edge(Right(1), Left(2))) == B.edge(2, 1)  #506 (line in Coconut source)
    assert B.fromBipartite(B.edge(1, 2)) == AM.edges(  #507 (line in Coconut source)
        [(Left(1), Right(2)), (Right(2), Left(1))])  #508 (line in Coconut source)
    assert B.evenList([(1, "a"), (2, "b")]) == [1, "a", 2, "b"]  #510 (line in Coconut source)
    assert B.oddList(1, [("a", 2),]) == [1, "a", 2]  #511 (line in Coconut source)
    assert [B.path([]), B.path([1,]), B.path([1, 2])] == [B.empty, l(1), B.edge(1, 2)]  #512 (line in Coconut source)
    assert B.path([1, 2, 3, 4, 5]) == B.edges([(1, 2), (3, 2), (3, 4), (5, 4)])  #513 (line in Coconut source)
    assert B.circuit([]) == B.empty  #514 (line in Coconut source)
    assert B.circuit([(1, 2),]) == B.edge(1, 2)  #515 (line in Coconut source)
    assert B.circuit([(1, 2), (3, 4), (5, 6)]) == B.edges(  #516 (line in Coconut source)
        [(1, 2), (3, 2), (3, 4), (5, 4), (5, 6), (1, 6)])  #517 (line in Coconut source)
    assert B.mesh([1, 2], "ab") == B.biclique([(1, "a"), (2, "b")], [(1, "b"), (2, "a")])  #519 (line in Coconut source)
    assert B.mesh([1,], "a") == l((1, "a")) and B.mesh([], "ab") == B.empty  #520 (line in Coconut source)
    assert B.box(B.path([0, 1]), B.path("ab")) == B.edges([  #521 (line in Coconut source)
        ((0, "a"), (0, "b")),  #522 (line in Coconut source)
        ((0, "a"), (1, "a")),  #523 (line in Coconut source)
        ((1, "b"), (0, "b")),  #524 (line in Coconut source)
        ((1, "b"), (1, "a"))])  #525 (line in Coconut source)
    assert (  #527 (line in Coconut source)
        B.removeLeftVertex(1, B.edge(1, 2)) == r(2)  #528 (line in Coconut source)
        and B.removeRightVertex(2, B.edge(1, 2)) == l(1))  #529 (line in Coconut source)
    assert B.removeEdge(1, 2, B.edge(1, 2)) == B.vertices([1,], [2,])  #531 (line in Coconut source)



def test_detect_parts():  #534 (line in Coconut source)
    v, l = AM.vertex, B.leftVertex  #535 (line in Coconut source)
    assert [BA.detectParts(g) for g in (  #536 (line in Coconut source)
        AM.empty, v(1), AM.edge(1, 1), AM.edge(1, 2), v(0) * -1, v(1) * (v(2) + 3),  #537 (line in Coconut source)
        (v(1) + 3) * (v(2) + 4) + v(6) * 5, (v(1) + 2) * (v(3) + 4) * (v(5) + 6),  #538 (line in Coconut source)
        (v(1) + 2) * (v(3) + 4) + (v(3) + 4) * 5,  #539 (line in Coconut source)
        v(1) * 2 * 3,  #540 (line in Coconut source)
        v(1) * 3 * 4 + 2 * (v(1) + 2),  #541 (line in Coconut source)
        AM.clique(range(1, 11)), AM.circuit(range(1, 12)), AM.circuit(range(1, 11))  #542 (line in Coconut source)
        )] == [  #543 (line in Coconut source)
        Right(B.empty),  #544 (line in Coconut source)
        Right(l(1)),  #545 (line in Coconut source)
        Left([1,]),  #546 (line in Coconut source)
        Right(B.edge(1, 2)),  #547 (line in Coconut source)
        Right(B.edge(-1, 0)),  #548 (line in Coconut source)
        Right(B.edges([(1, 2), (1, 3)])),  #549 (line in Coconut source)
        Right((l(1) + l(3)) * (B.rightVertex(2) * 4) + l(5) * 6), Left([1, 3, 2, 4, 5]),  #550 (line in Coconut source)
        Right((l(1) + l(2)) * (B.rightVertex(3) + 4) + l(5) * (B.rightVertex(3) + 4)),  #551 (line in Coconut source)
        Left([1, 2, 3]),  #552 (line in Coconut source)
        Left([2,]),  #553 (line in Coconut source)
        Left([1, 2, 3]),  #554 (line in Coconut source)
        Left(list(range(1, 12))),  #555 (line in Coconut source)
        Right(B.circuit([(2 * x - 1, 2 * x) for x in range(1, 6)]))]  #556 (line in Coconut source)
    # however long the way is, this doesn't use the stack
    assert BA.detectParts(AM.circuit(range(20001))) == Left(list(range(20001)))  #559 (line in Coconut source)



def test_matchings():  #562 (line in Coconut source)
    m: T.Any = BA.matching  #563 (line in Coconut source)
    assert show(m([(2, "a"), (1, "b")])) == 'matching [(1,"b"),(2,"a")]'  #564 (line in Coconut source)
    assert m([(1, "a"), (1, "b"), (2, "b"), (2, "a")]) == m([(2, "a"),])  #565 (line in Coconut source)
    assert m([(2, "a"), (1, "b")]).pairOfRight == {"a": 2, "b": 1}  #566 (line in Coconut source)
    assert BA.isMatchingOf(m([(1, 2),]), B.edge(1, 2)) and not BA.isMatchingOf(  #567 (line in Coconut source)
        m([(1, 2),]), B.edge(2, 1))  #568 (line in Coconut source)
    assert BA.maxMatching(B.vertices([1, 2], [3,])) == m([])  #570 (line in Coconut source)
    assert BA.maxMatching(B.path([1, 2, 3, 4])) == m([(1, 2), (3, 4)])  #571 (line in Coconut source)
    assert BA.matchingSize(BA.maxMatching(B.circuit([(1, 2), (3, 4), (5, 6)]))) == 3  #572 (line in Coconut source)
    assert BA.matchingSize(BA.maxMatching(B.biclique(range(5), range(3)))) == 3  #573 (line in Coconut source)
    jobs = B.edges([("Ann", "cook"), ("Bob", "cook"), ("Bob", "clean")])  #574 (line in Coconut source)
    assert BA.maxMatching(jobs) == m([("Ann", "cook"), ("Bob", "clean")])  #575 (line in Coconut source)
    long = B.path(range(6001))  #576 (line in Coconut source)
    assert BA.matchingSize(BA.maxMatching(long)) == 3000  #577 (line in Coconut source)
    assert BA.minVertexCover(B.path([1, 2, 3])) == (_coconut.frozenset(), {2})  #578 (line in Coconut source)
    assert BA.minVertexCover(B.star(5, [1, 2, 3])) == ({5}, _coconut.frozenset())  #579 (line in Coconut source)
    assert BA.maxIndependentSet(B.path([1, 2, 3])) == ({1, 3}, _coconut.frozenset())  #580 (line in Coconut source)
    assert BA.maxIndependentSet(B.vertices([1,], [2, 3])) == ({1}, {2, 3})  #581 (line in Coconut source)
    assert not BA.isVertexCoverOf((_coconut.frozenset(), _coconut.frozenset()), B.edge(1, 2)) and BA.isVertexCoverOf(  #582 (line in Coconut source)
        ({1}, _coconut.frozenset()), B.edge(1, 2))  #583 (line in Coconut source)
    assert not BA.isIndependentSetOf(({1}, {2}), B.edge(1, 2)) and BA.isIndependentSetOf(  #585 (line in Coconut source)
        ({1}, _coconut.frozenset()), B.edge(1, 2))  #586 (line in Coconut source)
    assert BA.augmentingPath(m([]), B.empty) == Left((_coconut.frozenset(), _coconut.frozenset()))  #588 (line in Coconut source)
    assert BA.augmentingPath(m([]), B.edge(1, 2)) == Right([1, 2])  #589 (line in Coconut source)
    assert BA.augmentingPath(m([(1, 2),]), B.path([1, 2, 3])) == Left((_coconut.frozenset(), {2}))  #590 (line in Coconut source)
    assert BA.augmentingPath(m([(3, 2),]), B.path([1, 2, 3, 4])) == Right([1, 2, 3, 4])  #591 (line in Coconut source)



def test_docs():  #594 (line in Coconut source)
    nothing_at_all: Doc = (asTypeOf)(mempty, literal(""))  #595 (line in Coconut source)
    assert nothing_at_all != literal("") and nothing_at_all < literal("")  #596 (line in Coconut source)
    assert E.isEmpty(nothing_at_all) and not E.isEmpty(literal(""))  #597 (line in Coconut source)
    assert (_coconut_op_U3c_U3e)(literal("al"), literal("ga")) == literal("alga")  #598 (line in Coconut source)
    assert E.render((_coconut_op_U3c_U3e)(literal("al"), literal("ga"))) == "alga"  #599 (line in Coconut source)
    assert (_coconut_op_U3c_U2b_U3e)(literal("name"), literal("surname")) == literal("name surname")  #600 (line in Coconut source)
    assert ((_coconut_op_U3c_U2b_U3e)(  #601 (line in Coconut source)
        literal("x"), nothing_at_all)  #602 (line in Coconut source)
        == literal("x")  #603 (line in Coconut source)
        == (_coconut_op_U3c_U2b_U3e)(nothing_at_all, literal("x")))  #604 (line in Coconut source)
    assert [E.render(x) for x in (  #606 (line in Coconut source)
        E.brackets(literal("i")),  #607 (line in Coconut source)
        E.brackets(nothing_at_all),  #608 (line in Coconut source)
        E.doubleQuotes(E.doubleQuotes(nothing_at_all)),  #609 (line in Coconut source)
        E.indent(1, nothing_at_all),  #610 (line in Coconut source)
        E.unlines([]),  #611 (line in Coconut source)
        E.unlines([nothing_at_all,]),  #612 (line in Coconut source)
        E.unlines(map(literal, ["a", "b"]))  #613 (line in Coconut source)
        )] == ["[i]", "[]", '""""', " ", "", "\n", "a\nb\n"]  #614 (line in Coconut source)
    line = lambda x: literal(f"{x}\n")  #615 (line in Coconut source)
    assert E.render(E.export(line, lambda x, y: literal(f"{x} -> {y}\n"), 1 + 2 * (G.vertex(3) + 4))) == (  #616 (line in Coconut source)
        "1\n2\n3\n4\n2 -> 3\n2 -> 4\n")  #617 (line in Coconut source)



def test_dot():  #621 (line in Coconut source)
    style = defaultStyle(lambda x: f"v{x}")._replace(  #622 (line in Coconut source)
        graphName="Example",  #623 (line in Coconut source)
        preamble=["  // This is an example", ""],  #624 (line in Coconut source)
        graphAttributes=[Attribute("label", "Example"), Attribute("labelloc", "top")],  #625 (line in Coconut source)
        defaultVertexAttributes=[Attribute("shape", "circle"),],  #626 (line in Coconut source)
        vertexAttributes=lambda x: [Attribute("color", "blue"),] if x % 2 else [],  #627 (line in Coconut source)
        edgeAttributes=lambda x, y: [Attribute("style", "dashed"),] if x * y % 2 else [])  #628 (line in Coconut source)
    graph = G.vertex(1) * 2 + G.vertex(3) * 4 * 5  #630 (line in Coconut source)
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
"""  #647 (line in Coconut source)
    assert Dot.export(style, graph) == written  #648 (line in Coconut source)
    assert Dot.export(style._replace(attributeQuoting=NoQuotes()), graph) == (  #649 (line in Coconut source)
        written.replace('="', "=").replace('" labelloc', " labelloc").replace('"]', "]"))  #650 (line in Coconut source)
    assert (  #652 (line in Coconut source)
        exportAsIs(AM.edge("a", "b")) == 'digraph \n{\n  "a"\n  "b"\n  "a" -> "b"\n}\n')  #653 (line in Coconut source)
    assert (  #655 (line in Coconut source)
        exportViaShow(AM.edge("a", "b"))  #656 (line in Coconut source)
        == 'digraph \n{\n  ""a""\n  ""b""\n  ""a"" -> ""b""\n}\n')  #657 (line in Coconut source)
