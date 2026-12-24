#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x1f08eeaf

# Compiled with Coconut version 3.4.0-post_dev37
# This file was compiled from ../../prelude-source/tests/test_algebraic_graphs.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
The documentation examples and laws of the algebraic-graphs package, checked
for every type of graph that has the functions, on made-up graphs.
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
from prelude.base.classes import bind  #11 (line in Coconut source)
from prelude.base.show import show  #12 (line in Coconut source)
from prelude.base.types import Just  #13 (line in Coconut source)
from prelude.base.types import Left  #13 (line in Coconut source)
from prelude.base.types import Right  #13 (line in Coconut source)
from prelude.base.types import nothing  #13 (line in Coconut source)
from prelude.Data.List import nub  #14 (line in Coconut source)
from prelude.Data.Tree import Node  #15 (line in Coconut source)
from prelude.Data.Tree import levels  #15 (line in Coconut source)
import prelude.Algebra.Graph as G  #16 (line in Coconut source)
import prelude.Algebra.Graph.AdjacencyIntMap as AIM  #17 (line in Coconut source)
import prelude.Algebra.Graph.AdjacencyMap as AM  #18 (line in Coconut source)
import prelude.Algebra.Graph.AdjacencyMap.Algorithm as Alg  #19 (line in Coconut source)
import prelude.Algebra.Graph.Class as C  #20 (line in Coconut source)
import prelude.Algebra.Graph.NonEmpty as NG  #21 (line in Coconut source)
import prelude.Algebra.Graph.NonEmpty.AdjacencyMap as NAM  #22 (line in Coconut source)
import prelude.Algebra.Graph.Relation as R  #23 (line in Coconut source)
from prelude.Algebra.Graph.Relation import Preorder  #24 (line in Coconut source)
from prelude.Algebra.Graph.Relation import Reflexive  #25 (line in Coconut source)
import prelude.Algebra.Graph.Relation.Symmetric as S  #26 (line in Coconut source)
from prelude.Algebra.Graph.Relation import Transitive  #27 (line in Coconut source)
import prelude.Algebra.Graph.ToGraph as TG  #28 (line in Coconut source)
import prelude.Algebra.Graph.Undirected as U  #29 (line in Coconut source)
from prelude.Algebra.Graph.Internal import Algebraic  #30 (line in Coconut source)
from prelude.Algebra.Graph.Internal import ordered  #30 (line in Coconut source)
from prelude.Data.Map import unionWith  #31 (line in Coconut source)
import prelude.Data.Graph as KL  #32 (line in Coconut source)
from prelude.Data.List.NonEmpty import NonEmpty  #33 (line in Coconut source)

from prelude.tests.helpers import raised  #35 (line in Coconut source)


DIRECTED: T.List[T.Any] = [AM, G, R, AIM]  #38 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #38 (line in Coconut source)
SYMMETRIC: T.List[T.Any] = [S, U]  #39 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #39 (line in Coconut source)
EVERY = DIRECTED + SYMMETRIC  #40 (line in Coconut source)


@_coconut_tco  #43 (line in Coconut source)
def expression(g: T.Any, r: random.Random, size: int) -> T.Any:  #43 (line in Coconut source)
    """A made-up graph of up to this many vertices, made by the functions of a module."""  #44 (line in Coconut source)
    if size <= 1:  #45 (line in Coconut source)
        if size == 1 or r.random() < 0.8:  #46 (line in Coconut source)
            return _coconut_tail_call_of(g.vertex)(r.randint(0, 7))  #46 (line in Coconut source)
        return g.empty  #46 (line in Coconut source)
    before = r.randint(0, size)  #47 (line in Coconut source)
    return _coconut_tail_call_of(r.choice([g.overlay, g.overlay, g.connect]))(  #48 (line in Coconut source)
        expression(g, r, before // 2), expression(g, r, (size - before) // 2 + 1))  #49 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(expression)  #43 (line in Coconut source)


class Sample(_coconut.typing.NamedTuple("Sample", [("x", 'T.Any'), ("y", 'T.Any'), ("z", 'T.Any'), ("a", 'int'), ("b", 'int'), ("c", 'int'), ("xs", 'T.List[int]'), ("ys", 'T.List[int]'), ("pairs", 'T.List[(_coconut.typing.Tuple[int, int])]')])):  #53 (line in Coconut source)
    """Three graphs, three vertices, two lists of vertices, and some edges."""  #56 (line in Coconut source)


    __slots__ = ()  #53 (line in Coconut source)
    _coconut_is_data = True  #53 (line in Coconut source)
    __match_args__ = ('x', 'y', 'z', 'a', 'b', 'c', 'xs', 'ys', 'pairs')  #53 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #53 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #53 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #53 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #53 (line in Coconut source)
    def __eq__(self, other):  #53 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #53 (line in Coconut source)
    def __hash__(self):  #53 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #53 (line in Coconut source)
    if not TYPE_CHECKING:  #53 (line in Coconut source)
        x: T.Any  #53 (line in Coconut source)
        y: T.Any  #53 (line in Coconut source)
        z: T.Any  #53 (line in Coconut source)
        a: int  #53 (line in Coconut source)
        b: int  #53 (line in Coconut source)
        c: int  #53 (line in Coconut source)
        xs: T.List[int]  #53 (line in Coconut source)
        ys: T.List[int]  #53 (line in Coconut source)
        pairs: T.List[(_coconut.typing.Tuple[int, int])]  #53 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #53 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #53 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #53 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #53 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #53 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (x, y, z, a, b, c, xs, ys, pairs,) = _coconut.data_field_getters(9)  #53 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #53 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('x', 'y', 'z', 'a', 'b', 'c', 'xs', 'ys', 'pairs'))  #53 (line in Coconut source)

def samples(g: T.Any, amount: int=30) -> T.List[Sample]:  #59 (line in Coconut source)
    def made(seed: int) -> Sample:  #60 (line in Coconut source)
        r = random.Random(seed)  #61 (line in Coconut source)
        graph = lambda: expression(g, r, r.randint(0, 9))  #62 (line in Coconut source)
        ints = lambda: [r.randint(0, 7) for _ in range(r.randint(0, 6))]  #63 (line in Coconut source)
        return Sample(  #64 (line in Coconut source)
            graph(), graph(), graph(), r.randint(0, 7), r.randint(0, 7), r.randint(0, 7),  #65 (line in Coconut source)
            ints(), ints(), list(zip(ints(), ints())))  #66 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(made, None, lambda: {"int": lambda: int, "Sample": lambda: Sample})  #60 (line in Coconut source)


    return [made(seed) for seed in range(amount)]  #69 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(samples)  #59 (line in Coconut source)


if TYPE_CHECKING:  #72 (line in Coconut source)
    Law = _coconut.TypeAliasType("Law", '_coconut.typing.Callable[[T.Any, Sample], T.Any]')  # type: _coconut.typing.TypeAlias  #72 (line in Coconut source)
else:  #72 (line in Coconut source)
    Law = _coconut_type_alias('Law', '_coconut.typing.Callable[[T.Any, Sample], T.Any]', _coconut.globals())  #72 (line in Coconut source)



def failures(g: T.Any, laws: T.List[Law]) -> T.List[(_coconut.typing.Tuple[int, Sample])]:  #75 (line in Coconut source)
    """Which laws don't hold, by where they are in the list."""  #76 (line in Coconut source)
    return [(i, s) for i, law in enumerate(laws) for s in samples(g) if not law(g, s)]  #77 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(failures)  #75 (line in Coconut source)


def of_int(a: int) -> int:  #80 (line in Coconut source)
    return (a * 5 + 3) % 8  #80 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(of_int)  #80 (line in Coconut source)


AXIOMS: T.List[Law] = [  #83 (line in Coconut source)
    lambda g, s: s.x + s.y == s.y + s.x,  #84 (line in Coconut source)
    lambda g, s: s.x + (s.y + s.z) == (s.x + s.y) + s.z,  #85 (line in Coconut source)
    lambda g, s: s.x * g.empty == s.x == g.empty * s.x,  #86 (line in Coconut source)
    lambda g, s: s.x * (s.y * s.z) == (s.x * s.y) * s.z,  #87 (line in Coconut source)
    lambda g, s: s.x * (s.y + s.z) == s.x * s.y + s.x * s.z,  #88 (line in Coconut source)
    lambda g, s: (s.x + s.y) * s.z == s.x * s.z + s.y * s.z,  #89 (line in Coconut source)
    lambda g, s: s.x * s.y * s.z == s.x * s.y + s.x * s.z + s.y * s.z,  #90 (line in Coconut source)
    lambda g, s: s.x + s.x == s.x,  #91 (line in Coconut source)
    lambda g, s: s.x + g.empty == s.x,  #92 (line in Coconut source)
    lambda g, s: s.x + s.y + s.x * s.y == s.x * s.y,  #93 (line in Coconut source)
    lambda g, s: s.x * s.x == s.x * s.x * s.x,  #94 (line in Coconut source)
    lambda g, s: hash(s.x + s.y) == hash(s.y + s.x)]  #95 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #83 (line in Coconut source)

BASIC: T.List[Law] = [  #98 (line in Coconut source)
    lambda g, s: s.x <= s.x + s.y <= s.x * s.y,  #99 (line in Coconut source)
    lambda g, s: not g.isEmpty(g.vertex(s.a)),  #100 (line in Coconut source)
    lambda g, s: g.hasVertex(s.a, g.vertex(s.b)) == (s.a == s.b),  #101 (line in Coconut source)
    lambda g, s: g.edge(s.a, s.b) == g.connect(g.vertex(s.a), g.vertex(s.b)),  #102 (line in Coconut source)
    lambda g, s: g.hasEdge(s.a, s.b, g.edge(s.a, s.b)),  #103 (line in Coconut source)
    lambda g, s: g.edgeCount(g.edge(s.a, s.b)) == 1,  #104 (line in Coconut source)
    lambda g, s: g.isEmpty(g.overlay(s.x, s.y)) == g.isEmpty(g.connect(s.x, s.y)) == (g.isEmpty(s.x) and g.isEmpty(s.y)),  #105 (line in Coconut source)
    lambda g, s: g.hasVertex(s.a, s.x + s.y) == g.hasVertex(s.a, s.x * s.y) == (  #106 (line in Coconut source)
        g.hasVertex(s.a, s.x) or g.hasVertex(s.a, s.y)),  #107 (line in Coconut source)
    lambda g, s: g.vertexCount(s.x) <= g.vertexCount(s.x + s.y) <= g.vertexCount(s.x) + g.vertexCount(s.y),  #109 (line in Coconut source)
    lambda g, s: g.edgeCount(s.x) <= g.edgeCount(s.x + s.y) <= g.edgeCount(s.x) + g.edgeCount(s.y),  #110 (line in Coconut source)
    lambda g, s: g.edgeCount(s.x * s.y)  #111 (line in Coconut source)
    <= g.vertexCount(s.x) * g.vertexCount(s.y) + g.edgeCount(s.x) + g.edgeCount(s.y),  #112 (line in Coconut source)
    lambda g, s: g.edgeCount(s.x * s.y) >= g.vertexCount(s.x) * g.vertexCount(s.y) // 2,  #113 (line in Coconut source)
    lambda g, s: g.vertices([s.a,]) == g.vertex(s.a),  #114 (line in Coconut source)
    lambda g, s: g.vertices(s.xs) == g.overlays(map(g.vertex, s.xs)),  #115 (line in Coconut source)
    lambda g, s: g.hasVertex(s.a, g.vertices(s.xs)) == (s.a in s.xs),  #116 (line in Coconut source)
    lambda g, s: g.vertexCount(g.vertices(s.xs)) == len(set(s.xs)),  #117 (line in Coconut source)
    lambda g, s: g.vertexSet(g.vertices(s.xs)) == set(s.xs),  #118 (line in Coconut source)
    lambda g, s: g.edges([(s.a, s.b),]) == g.edge(s.a, s.b),  #119 (line in Coconut source)
    lambda g, s: g.edges(s.pairs) == g.overlays(starmap(g.edge, s.pairs)),  #120 (line in Coconut source)
    lambda g, s: g.overlays([s.x,]) == g.connects([s.x,]) == s.x,  #121 (line in Coconut source)
    lambda g, s: g.overlays([s.x, s.y]) == g.overlay(s.x, s.y),  #122 (line in Coconut source)
    lambda g, s: g.connects([s.x, s.y]) == g.connect(s.x, s.y),  #123 (line in Coconut source)
    lambda g, s: g.connects([s.x, s.y, s.z]) == g.connect(s.x, g.connect(s.y, s.z)),  #124 (line in Coconut source)
    lambda g, s: g.stars([(s.a, []),]) == g.vertex(s.a),  #125 (line in Coconut source)
    lambda g, s: g.stars([(s.a, [s.b,]),]) == g.edge(s.a, s.b),  #126 (line in Coconut source)
    lambda g, s: g.stars([(s.a, s.xs), (s.b, s.ys)]) == g.star(s.a, s.xs) + g.star(s.b, s.ys),  #127 (line in Coconut source)
    lambda g, s: g.stars(g.adjacencyList(s.x)) == s.x,  #128 (line in Coconut source)
    lambda g, s: g.isSubgraphOf(g.empty, s.x),  #129 (line in Coconut source)
    lambda g, s: not g.isSubgraphOf(g.vertex(s.a), g.empty),  #130 (line in Coconut source)
    lambda g, s: g.isSubgraphOf(s.x, s.x + s.y) and g.isSubgraphOf(s.x + s.y, s.x * s.y),  #131 (line in Coconut source)
    lambda g, s: g.isSubgraphOf(g.path(s.xs), g.circuit(s.xs)),  #132 (line in Coconut source)
    lambda g, s: s.x <= s.y if g.isSubgraphOf(s.x, s.y) else True,  #133 (line in Coconut source)
    lambda g, s: s.x != s.y if g.isSubgraphOf(s.x, s.y) != g.isSubgraphOf(s.y, s.x) else True]  #134 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #98 (line in Coconut source)

TO_GRAPH: T.List[Law] = [  #137 (line in Coconut source)
    lambda g, s: g.vertexList(s.x) == sorted(g.vertexSet(s.x)),  #138 (line in Coconut source)
    lambda g, s: g.edgeList(s.x) == sorted(g.edgeSet(s.x)),  #139 (line in Coconut source)
    lambda g, s: g.vertexCount(s.x) == len(g.vertexSet(s.x)),  #140 (line in Coconut source)
    lambda g, s: g.edgeCount(s.x) == len(g.edgeSet(s.x)),  #141 (line in Coconut source)
    lambda g, s: g.vertexCount(s.x) >= g.vertexCount(s.y) if s.x > s.y else True,  #142 (line in Coconut source)
    lambda g, s: not g.hasEdge(s.a, s.b, g.vertex(s.c)),  #143 (line in Coconut source)
    lambda g, s: not g.hasEdge(s.a, s.b, g.removeEdge(s.a, s.b, s.x)),  #144 (line in Coconut source)
    lambda g, s: not g.hasVertex(s.a, g.removeVertex(s.a, s.x)),  #145 (line in Coconut source)
    lambda g, s: all((g.hasEdge(a, b, s.x) for a, b in g.edgeList(s.x))),  #146 (line in Coconut source)
    lambda g, s: g.vertexList(g.vertices(s.xs)) == sorted(set(s.xs)),  #147 (line in Coconut source)
    lambda g, s: g.adjacencyList(g.vertex(s.a)) == [(s.a, []),],  #148 (line in Coconut source)
    lambda g, s: g.vertexSet(g.clique(s.xs)) == set(s.xs),  #149 (line in Coconut source)
    lambda g, s: TG.toGraph(s.x) == TG.foldg(G.empty, G.vertex, G.overlay, G.connect, s.x),  #151 (line in Coconut source)
    lambda g, s: TG.vertexCount(s.x) == g.vertexCount(s.x),  #152 (line in Coconut source)
    lambda g, s: TG.vertexSet(s.x) == TG.foldg(_coconut.frozenset(), lambda x: _coconut.frozenset([x]), (_coconut.operator.or_), (_coconut.operator.or_), s.x) == g.vertexSet(s.x),  #153 (line in Coconut source)
    lambda g, s: TG.isEmpty(s.x) == TG.foldg(True, const(False), (_coconut_bool_and), (_coconut_bool_and), s.x) == g.isEmpty(s.x),  #154 (line in Coconut source)
    lambda g, s: TG.hasEdge(s.a, s.b, s.x) == g.hasEdge(s.a, s.b, s.x),  #155 (line in Coconut source)
    lambda g, s: TG.adjacencyList(s.x) == g.adjacencyList(s.x) == AM.adjacencyList(TG.toAdjacencyMap(s.x)),  #156 (line in Coconut source)
    lambda g, s: TG.toAdjacencyMap(TG.toGraph(s.x)) == TG.toAdjacencyMap(s.x),  #157 (line in Coconut source)
    lambda g, s: TG.toAdjacencyMapTranspose(s.x) == AM.transpose(TG.toAdjacencyMap(s.x)),  #158 (line in Coconut source)
    lambda g, s: TG.preSet(s.a, s.x) == AM.preSet(s.a, TG.toAdjacencyMap(s.x)),  #159 (line in Coconut source)
    lambda g, s: TG.postSet(s.a, s.x) == TG.adjacencyMap(s.x).get(s.a, _coconut.frozenset()),  #160 (line in Coconut source)
    lambda g, s: TG.dfs(s.x, s.xs) == Alg.dfs(TG.toAdjacencyMap(s.x), s.xs),  #161 (line in Coconut source)
    lambda g, s: TG.isAcyclic(s.x) == (isinstance)(TG.topSort(s.x), Right),  #162 (line in Coconut source)
    lambda g, s: TG.isDfsForestOf(TG.dfsForest(s.x), s.x)]  #163 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #137 (line in Coconut source)

FAMILIES: T.List[Law] = [  #166 (line in Coconut source)
    lambda g, s: g.path([s.a,]) == g.vertex(s.a),  #167 (line in Coconut source)
    lambda g, s: g.path([s.a, s.b]) == g.edge(s.a, s.b),  #168 (line in Coconut source)
    lambda g, s: g.circuit([s.a,]) == g.edge(s.a, s.a),  #169 (line in Coconut source)
    lambda g, s: g.circuit([s.a, s.b]) == g.edges([(s.a, s.b), (s.b, s.a)]),  #170 (line in Coconut source)
    lambda g, s: g.clique([s.a,]) == g.vertex(s.a),  #171 (line in Coconut source)
    lambda g, s: g.clique([s.a, s.b, s.c]) == g.edges([(s.a, s.b), (s.a, s.c), (s.b, s.c)]),  #172 (line in Coconut source)
    lambda g, s: g.clique(s.xs + s.ys) == g.connect(g.clique(s.xs), g.clique(s.ys)), lambda g, s: g.  #173 (line in Coconut source)
    biclique([s.a,], []) == g.biclique([], [s.a,]) == g.vertex(s.a),  #174 (line in Coconut source)
    lambda g, s: g.biclique(s.xs, s.ys) == g.connect(g.vertices(s.xs), g.vertices(s.ys)),  #175 (line in Coconut source)
    lambda g, s: g.star(s.a, s.ys) == g.connect(g.vertex(s.a), g.vertices(s.ys)),  #176 (line in Coconut source)
    lambda g, s: g.tree(Node(s.a, [])) == g.vertex(s.a),  #177 (line in Coconut source)
    lambda g, s: g.tree(Node(s.a, [Node(s.b, [Node(s.c, []),]),])) == g.path([s.a, s.b, s.c]),  #178 (line in Coconut source)
    lambda g, s: g.tree(Node(s.a, [Node(s.b, []), Node(s.c, [])])) == g.star(s.a, [s.b, s.c]),  #179 (line in Coconut source)
    lambda g, s: g.forest(TG.dfsForest(s.x)) == g.overlays(map(g.tree, TG.dfsForest(s.x)))]  #180 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #166 (line in Coconut source)

CHANGES: T.List[Law] = [  #183 (line in Coconut source)
    lambda g, s: g.removeVertex(s.a, g.vertex(s.a)) == g.empty == g.removeVertex(s.a, g.edge(s.a, s.a)),  #184 (line in Coconut source)
    lambda g, s: g.removeVertex(s.a, g.removeVertex(s.a, s.x)) == g.removeVertex(s.a, s.x) == g.induce((_coconut_complex_partial(_coconut.operator.ne, {1: s.a}, 2, ())), s.x),  #185 (line in Coconut source)
    lambda g, s: g.removeEdge(s.a, s.b, g.edge(s.a, s.b)) == g.vertices([s.a, s.b]),  #186 (line in Coconut source)
    lambda g, s: g.removeEdge(s.a, s.b, g.removeEdge(s.a, s.b, s.x)) == g.removeEdge(s.a, s.b, s.x),  #187 (line in Coconut source)
    lambda g, s: g.removeEdge(s.a, s.b, g.removeVertex(s.a, s.x)) == g.removeVertex(s.a, s.x),  #188 (line in Coconut source)
    lambda g, s: g.edgeSet(g.removeEdge(s.a, s.b, s.x)) == g.edgeSet(s.x) - g.edgeSet(g.edge(s.a, s.b)),  #189 (line in Coconut source)
    lambda g, s: g.replaceVertex(s.a, s.a, s.x) == s.x == g.mergeVertices(const(False), s.a, s.x),  #190 (line in Coconut source)
    lambda g, s: g.replaceVertex(s.a, s.b, g.vertex(s.a)) == g.vertex(s.b),  #191 (line in Coconut source)
    lambda g, s: g.replaceVertex(s.a, s.b, s.x) == g.mergeVertices((_coconut_complex_partial(_coconut.operator.eq, {1: s.a}, 2, ())), s.b, s.x),  #192 (line in Coconut source)
    lambda g, s: g.induce(const(True), s.x) == s.x and g.induce(const(False), s.x) == g.empty, lambda g, s: g.  #193 (line in Coconut source)
    induce((_coconut_complex_partial(_coconut.operator.gt, {1: s.a}, 2, ())), g.induce((_coconut_complex_partial(_coconut.operator.lt, {1: s.b}, 2, ())), s.x)) == g.induce(lambda v: s.a < v < s.b, s.x),  #194 (line in Coconut source)
    lambda g, s: g.isSubgraphOf(g.induce((_coconut_complex_partial(_coconut.operator.gt, {1: s.a}, 2, ())), s.x), s.x),  #195 (line in Coconut source)
    lambda g, s: g.induceJust(g.edge(Just(s.a), nothing)) == g.vertex(s.a)]  #196 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #183 (line in Coconut source)

MAPS: T.List[Law] = [  #199 (line in Coconut source)
    lambda g, s: g.gmap(of_int, g.edge(s.a, s.b)) == g.edge(of_int(s.a), of_int(s.b)),  #200 (line in Coconut source)
    lambda g, s: g.gmap(ident, s.x) == s.x,  #201 (line in Coconut source)
    lambda g, s: g.gmap(of_int, g.gmap((_coconut_complex_partial(_coconut.operator.floordiv, {1: 2}, 2, ())), s.x)) == g.gmap(lambda v: of_int(v // 2), s.x),  #202 (line in Coconut source)
    lambda g, s: g.induceJust(g.gmap(lambda v: Just(v) if v > s.a else nothing, s.x)) == g.induce((_coconut_complex_partial(_coconut.operator.gt, {1: s.a}, 2, ())), s.x)]  #203 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #199 (line in Coconut source)

TRANSPOSE: T.List[Law] = [  #206 (line in Coconut source)
    lambda g, s: g.transpose(g.vertex(s.a)) == g.vertex(s.a),  #207 (line in Coconut source)
    lambda g, s: g.transpose(g.edge(s.a, s.b)) == g.edge(s.b, s.a),  #208 (line in Coconut source)
    lambda g, s: g.transpose(g.transpose(s.x)) == s.x,  #209 (line in Coconut source)
    lambda g, s: g.edgeSet(g.transpose(s.x)) == {(b, a) for a, b in g.edgeList(s.x)},  #210 (line in Coconut source)
    lambda g, s: g.edgeList(g.edges(s.pairs)) == sorted(set(s.pairs))]  #211 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #206 (line in Coconut source)

RELATIONAL: T.List[Law] = [  #214 (line in Coconut source)
    lambda g, s: g.compose(g.empty, s.x) == g.compose(s.x, g.empty) == g.empty,  #215 (line in Coconut source)
    lambda g, s: g.compose(g.vertex(s.a), s.x) == g.compose(s.x, g.vertex(s.a)) == g.empty,  #216 (line in Coconut source)
    lambda g, s: g.compose(s.x, g.compose(s.y, s.z)) == g.compose(g.compose(s.x, s.y), s.z),  #217 (line in Coconut source)
    lambda g, s: g.compose(s.x, s.y + s.z) == g.compose(s.x, s.y) + g.compose(s.x, s.z),  #218 (line in Coconut source)
    lambda g, s: g.compose(s.x + s.y, s.z) == g.compose(s.x, s.z) + g.compose(s.y, s.z),  #219 (line in Coconut source)
    lambda g, s: g.compose(g.edge(s.a, s.b), g.edge(s.b, s.c)) == g.edge(s.a, s.c)]  #220 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #214 (line in Coconut source)

CLOSURES: T.List[Law] = [  #223 (line in Coconut source)
    lambda g, s: g.closure(g.vertex(s.a)) == g.edge(s.a, s.a) == g.closure(g.edge(s.a, s.a)),  #224 (line in Coconut source)
    lambda g, s: g.closure(g.edge(s.a, s.b)) == g.edges([(s.a, s.a), (s.a, s.b), (s.b, s.b)]),  #225 (line in Coconut source)
    lambda g, s: g.closure(g.path(nub(s.xs))) == g.reflexiveClosure(g.clique(nub(s.xs))),  #226 (line in Coconut source)
    lambda g, s: g.closure(s.x) == g.reflexiveClosure(g.transitiveClosure(s.x)) == g.transitiveClosure(  #227 (line in Coconut source)
        g.reflexiveClosure(s.x)),  #228 (line in Coconut source)
    lambda g, s: g.closure(g.closure(s.x)) == g.closure(s.x),  #230 (line in Coconut source)
    lambda g, s: g.postSet(s.a, g.closure(s.x)) == set(Alg.reachable(s.x, s.a)),  #231 (line in Coconut source)
    lambda g, s: g.symmetricClosure(s.x) == g.overlay(s.x, g.transpose(s.x)),  #232 (line in Coconut source)
    lambda g, s: g.transitiveClosure(g.path(nub(s.xs))) == g.clique(nub(s.xs)),  #233 (line in Coconut source)
    lambda g, s: g.transitiveClosure(g.transitiveClosure(s.x)) == g.transitiveClosure(s.x)]  #234 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #223 (line in Coconut source)


@pytest.mark.parametrize("g", EVERY, ids=(((lambda _coconut_obj: _coconut_obj.__name__) if TYPE_CHECKING else _coconut.operator.attrgetter("__name__"))))  #238 (line in Coconut source)
def test_laws(g: T.Any):  #239 (line in Coconut source)
    assert failures(g, AXIOMS + BASIC + TO_GRAPH + FAMILIES + CHANGES) == []  #240 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_laws)  #238 (line in Coconut source)


@pytest.mark.parametrize("g", DIRECTED, ids=(((lambda _coconut_obj: _coconut_obj.__name__) if TYPE_CHECKING else _coconut.operator.attrgetter("__name__"))))  #243 (line in Coconut source)
def test_directed_laws(g: T.Any):  #244 (line in Coconut source)
    assert failures(g, TRANSPOSE + RELATIONAL) == []  #245 (line in Coconut source)
    if g is not G:  #246 (line in Coconut source)
        assert failures(g, MAPS + CLOSURES) == []  #247 (line in Coconut source)
    assert g.edgeList(g.star(2, [3, 1])) == [(2, 1), (2, 3)]  #248 (line in Coconut source)
    assert g.adjacencyList(g.star(2, [3, 1])) == [(1, []), (2, [1, 3]), (3, [])]  #249 (line in Coconut source)
    assert g.compose(g.path(range(1, 6)), g.path(range(1, 6))) == g.edges([(1, 3), (2, 4), (3, 5)])  #250 (line in Coconut source)
    assert g.compose(g.circuit(range(1, 6)), g.circuit(range(1, 6))) == g.circuit([1, 3, 5, 2, 4])  #251 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_directed_laws)  #243 (line in Coconut source)


@pytest.mark.parametrize("g", SYMMETRIC, ids=(((lambda _coconut_obj: _coconut_obj.__name__) if TYPE_CHECKING else _coconut.operator.attrgetter("__name__"))))  #254 (line in Coconut source)
def test_symmetric_laws(g: T.Any):  #255 (line in Coconut source)
    laws: T.List[Law] = [  #256 (line in Coconut source)
        lambda g, s: s.x * s.y == s.y * s.x,  #257 (line in Coconut source)
        lambda g, s: g.edge(s.a, s.b) == g.edge(s.b, s.a) == g.edges([(s.a, s.b), (s.b, s.a)]),  #258 (line in Coconut source)
        lambda g, s: g.connects([s.x, s.y, s.z]) == g.connects([s.z, s.y, s.x]),  #259 (line in Coconut source)
        lambda g, s: g.path(s.xs) == g.path(s.xs[::-1]) and g.circuit(s.xs) == g.circuit(s.xs[::-1]),  #260 (line in Coconut source)
        lambda g, s: g.clique(s.xs) == g.clique(s.xs[::-1]),  #261 (line in Coconut source)
        lambda g, s: g.edgeList(g.edge(s.a, s.b)) == [(min(s.a, s.b), max(s.a, s.b)),],  #262 (line in Coconut source)
        lambda g, s: g.neighbours(s.a, g.edge(s.a, s.b)) == {s.b} and g.neighbours(s.b, g.edge(s.a, s.b)) == {s.a},  #263 (line in Coconut source)
        lambda g, s: g.removeEdge(s.a, s.b, s.x) == g.removeEdge(s.b, s.a, s.x),  #264 (line in Coconut source)
        lambda g, s: g.isSubgraphOf(g.edge(s.a, s.b), g.edge(s.b, s.a))]  #265 (line in Coconut source)
    assert failures(g, laws) == []  #267 (line in Coconut source)
    assert g.edgeList(g.star(2, [3, 1])) == [(1, 2), (2, 3)]  #268 (line in Coconut source)
    assert g.adjacencyList(g.star(2, [3, 1])) == [(1, [2,]), (2, [1, 3]), (3, [2,])]  #269 (line in Coconut source)
    assert show(g.edge(2, 1)) == "edge 1 2"  #270 (line in Coconut source)
    assert show(g.path([1, 2, 1])) == "edge 1 2"  #271 (line in Coconut source)
    assert show(g.vertex(1) * 2 * 1) == "edges [(1,1),(1,2)]"  #272 (line in Coconut source)
    assert show(g.vertex(3) * 2 * 1) == "edges [(1,2),(1,3),(2,3)]"  #273 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_symmetric_laws)  #254 (line in Coconut source)


@pytest.mark.parametrize("g", EVERY, ids=(((lambda _coconut_obj: _coconut_obj.__name__) if TYPE_CHECKING else _coconut.operator.attrgetter("__name__"))))  #276 (line in Coconut source)
def test_show_and_order(g: T.Any):  #277 (line in Coconut source)
    v = g.vertex  #278 (line in Coconut source)
    assert [show(x) for x in (  #279 (line in Coconut source)
        g.empty, v(1), v(1) + 2, v(1) * 2, v(1) * 2 * 3, v(1) * 2 + 3, v(-1), v(-1) + v(-2), v(-2) * v(-1),  #280 (line in Coconut source)
        v(-3) * v(-2) + v(-1)  #281 (line in Coconut source)
        )] == [  #282 (line in Coconut source)
        "empty",  #283 (line in Coconut source)
        "vertex 1",  #284 (line in Coconut source)
        "vertices [1,2]",  #285 (line in Coconut source)
        "edge 1 2",  #286 (line in Coconut source)
        "edges [(1,2),(1,3),(2,3)]",  #287 (line in Coconut source)
        "overlay (vertex 3) (edge 1 2)",  #288 (line in Coconut source)
        "vertex (-1)", "vertices [-2,-1]", "edge (-2) (-1)", "overlay (vertex (-1)) (edge (-3) (-2))"  #289 (line in Coconut source)
        ] or g is G  #290 (line in Coconut source)
    assert show(Just(v(1))) == "Just (vertex 1)" or g is G  #291 (line in Coconut source)
    distinct = [v(1), v(2), g.edge(1, 1), v(1) + 2, v(1) + 3, g.edge(1, 2), g.edge(1, 1) + g.edge(2, 2), g.edge(1, 3)]  #292 (line in Coconut source)
    assert v(1) < v(2) < g.edge(1, 2)  #293 (line in Coconut source)
    assert v(3) < g.edge(1, 2)  #294 (line in Coconut source)
    assert v(1) < g.edge(1, 1) < g.edge(1, 2) < g.edge(1, 1) + g.edge(2, 2)  #295 (line in Coconut source)
    assert g.edge(1, 2) < g.edge(1, 3)  #296 (line in Coconut source)
    assert len(set(distinct)) == len(distinct)  #297 (line in Coconut source)
# numbers are vertices, on either side
    assert 1 * v(2) + 3 == g.edge(1, 2) + v(3)  #299 (line in Coconut source)
    assert "a" + v("b") == g.vertices("ab")  #300 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_show_and_order)  #276 (line in Coconut source)


@pytest.mark.parametrize("g", [AM, R, S], ids=(((lambda _coconut_obj: _coconut_obj.__name__) if TYPE_CHECKING else _coconut.operator.attrgetter("__name__"))))  #303 (line in Coconut source)
def test_consistent(g: T.Any):  #304 (line in Coconut source)
    assert failures(g, [  #305 (line in Coconut source)
        lambda g, s: g.consistent(s.x) and g.consistent(s.x + s.y) and g.consistent(s.x * s.y),  #306 (line in Coconut source)
        lambda g, s: g.consistent(g.edges(s.pairs)) and g.consistent(g.removeVertex(s.a, s.x)),  #307 (line in Coconut source)
        lambda g, s: type(s.x + s.y) is type(s.x * s.y) is type(g.removeEdge(s.a, s.b, s.x)) is type(g.empty)  #308 (line in Coconut source)
        ]) == []  #309 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_consistent)  #303 (line in Coconut source)


def test_from_adjacency_sets():  #312 (line in Coconut source)
    assert failures(AM, [  #313 (line in Coconut source)
        lambda g, s: g.fromAdjacencySets([(s.a, _coconut.frozenset()),]) == g.vertex(s.a),  #314 (line in Coconut source)
        lambda g, s: g.fromAdjacencySets([(s.a, _coconut.frozenset([s.b])),]) == g.edge(s.a, s.b),  #315 (line in Coconut source)
        lambda g, s: g.fromAdjacencySets([(s.a, _coconut.frozenset([*s.xs])), (s.b, _coconut.frozenset([*s.ys]))]) == g.stars([(s.a, s.xs), (s.b, s.ys)])  #316 (line in Coconut source)
        ]) == []  #317 (line in Coconut source)



BOX: T.List[Law] = [  #320 (line in Coconut source)
    lambda g, s: mapped(g, lambda p: (p[1], p[0]), g.box(s.x, s.y)) == g.box(s.y, s.x),  #321 (line in Coconut source)
    lambda g, s: g.box(s.x, s.y + s.z) == g.box(s.x, s.y) + g.box(s.x, s.z),  #322 (line in Coconut source)
    lambda g, s: mapped(g, _coconut.operator.itemgetter((0)), g.box(s.x, g.vertex(()))) == s.x,  #323 (line in Coconut source)
    lambda g, s: g.box(s.x, g.empty) == g.empty,  #324 (line in Coconut source)
    lambda g, s: g.transpose(g.box(s.x, s.y)) == g.box(g.transpose(s.x), g.transpose(s.y)),  #325 (line in Coconut source)
    lambda g, s: g.vertexCount(g.box(s.x, s.y)) == g.vertexCount(s.x) * g.vertexCount(s.y),  #326 (line in Coconut source)
    lambda g, s: g.edgeCount(g.box(s.x, s.y))  #327 (line in Coconut source)
    <= g.vertexCount(s.x) * g.edgeCount(s.y) + g.edgeCount(s.x) * g.vertexCount(s.y)]  #328 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #320 (line in Coconut source)


@_coconut_tco  #332 (line in Coconut source)
def mapped(g: T.Any, func: T.Any, x: T.Any) -> T.Any:  #332 (line in Coconut source)
    if g is G:  #332 (line in Coconut source)
        return (fmap)(func, x)  #332 (line in Coconut source)
    return _coconut_tail_call_of(g.gmap)(func, x)  #332 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapped)  #332 (line in Coconut source)


@pytest.mark.parametrize("g", [AM, G, R], ids=(((lambda _coconut_obj: _coconut_obj.__name__) if TYPE_CHECKING else _coconut.operator.attrgetter("__name__"))))  #335 (line in Coconut source)
def test_box(g: T.Any):  #336 (line in Coconut source)
    assert failures(g, BOX) == []  #337 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_box)  #335 (line in Coconut source)


def test_searches():  #340 (line in Coconut source)
    x = AM.edge(1, 2)  #341 (line in Coconut source)
    assert [AM.forest(Alg.bfsForest(x, vs)) for vs in ([0,], [1,], [2,], [0, 1, 2], [2, 1, 0])] == [  #342 (line in Coconut source)
        AM.empty, x, AM.vertex(2), AM.vertices([1, 2]), AM.vertices([1, 2])]  #343 (line in Coconut source)
    big: T.Any = AM.vertex(3) * (AM.vertex(1) + 4) * (AM.vertex(1) + 5)  #345 (line in Coconut source)
    around = AM.circuit(range(1, 6)) + AM.circuit(range(5, 0, -1))  #346 (line in Coconut source)
    assert Alg.bfsForest(big, [1, 4]) == [Node(1, [Node(5, []),]), Node(4, [])]  #347 (line in Coconut source)
    assert AM.forest(Alg.bfsForest(around, [3,])) == AM.path([3, 2, 1]) + AM.path([3, 4, 5])  #348 (line in Coconut source)
    assert [Alg.bfs(x, vs) for vs in ([0,], [1,], [2,], [1, 2], [2, 1], [])] == [[], [[1,], [2,]], [[2,],], [[1, 2],], [[2, 1],], []]  #349 (line in Coconut source)
    apart = AM.edges([(1, 2), (3, 4), (5, 6)])  #352 (line in Coconut source)
    assert Alg.bfs(apart, [1, 2]) == [[1, 2],]  #353 (line in Coconut source)
    assert Alg.bfs(apart, [1, 3]) == [[1, 3], [2, 4]]  #354 (line in Coconut source)
    assert Alg.bfs(big, [3,]) == [[3,], [1, 4, 5]]  #355 (line in Coconut source)
    assert Alg.bfs(around, [2,]) == [[2,], [1, 3], [5, 4]]  #356 (line in Coconut source)
    assert Alg.dfsForest(AM.edge(1, 1)) == [Node(1, []),]  #357 (line in Coconut source)
    assert AM.forest(Alg.dfsForest(AM.edge(2, 1))) == AM.vertices([1, 2])  #358 (line in Coconut source)
    assert Alg.dfsForest(big) == [Node(1, [Node(5, []),]), Node(3, [Node(4, []),])]  #359 (line in Coconut source)
    assert Alg.dfsForestFrom(big, [1, 4]) == [Node(1, [Node(5, []),]), Node(4, [])]  #360 (line in Coconut source)
    assert Alg.dfs(big, [1, 4]) == [1, 5, 4]  #361 (line in Coconut source)
    assert Alg.dfs(around, [3,]) == [3, 2, 1, 5, 4]  #362 (line in Coconut source)
    assert Alg.reachable(AM.path(range(1, 9)), 4) == [4, 5, 6, 7, 8]  #363 (line in Coconut source)
    assert Alg.reachable(AM.circuit(range(1, 9)), 4) == [4, 5, 6, 7, 8, 1, 2, 3]  #364 (line in Coconut source)
    assert Alg.reachable(AM.edge(1, 2), 3) == []  #365 (line in Coconut source)



@_coconut_tco  #368 (line in Coconut source)
def right_order(x: T.Any, found: T.Any) -> bool:  #368 (line in Coconut source)
    _coconut_case_match_to_0 = found  #368 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #369 (line in Coconut source)
    if TYPE_CHECKING:  #369 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #369 (line in Coconut source)
        _coconut_match_set_name_order = _coconut_sentinel  #369 (line in Coconut source)
        order = _coconut_sentinel  #369 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Right):  #369 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, Right, 'Right', 1)  # type: _coconut_matched_fields  #369 (line in Coconut source)
        if _coconut_match_temp_0 is not None:  #369 (line in Coconut source)
            _coconut_match_set_name_order = _coconut_match_temp_0[0]  #369 (line in Coconut source)
            _coconut_case_match_check_0 = True  #369 (line in Coconut source)
    if _coconut_case_match_check_0:  #369 (line in Coconut source)
        order = _coconut_match_set_name_order  #369 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #369 (line in Coconut source)
        if TYPE_CHECKING:  #369 (line in Coconut source)
            return Alg.isTopSortOf(order, x) and Alg.isAcyclic(x)  #369 (line in Coconut source)
        else:  #369 (line in Coconut source)
            _coconut_tail_operand_0 = Alg.isTopSortOf(order, x)  #369 (line in Coconut source)
            if not _coconut_tail_operand_0:  #369 (line in Coconut source)
                return _coconut_tail_operand_0  #369 (line in Coconut source)
            return _coconut_tail_call_of(Alg.isAcyclic)(x)  #369 (line in Coconut source)

    if _coconut_case_match_check_0 is False:  #370 (line in Coconut source)
        if TYPE_CHECKING:  #370 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #370 (line in Coconut source)
            _coconut_match_set_name_around = _coconut_sentinel  #370 (line in Coconut source)
            around = _coconut_sentinel  #370 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Left):  #370 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_match_fields(_coconut_case_match_to_0, Left, 'Left', 1)  # type: _coconut_matched_fields  #370 (line in Coconut source)
            if _coconut_match_temp_1 is not None:  #370 (line in Coconut source)
                _coconut_match_set_name_around = _coconut_match_temp_1[0]  #370 (line in Coconut source)
                _coconut_case_match_check_0 = True  #370 (line in Coconut source)
        if _coconut_case_match_check_0:  #370 (line in Coconut source)
            around = _coconut_match_set_name_around  #370 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #370 (line in Coconut source)
            return AM.isSubgraphOf(AM.circuit([around.head, *around.tail]), x) and not Alg.isAcyclic(x)  #370 (line in Coconut source)


    if _coconut_case_match_check_0 is False:  #368 (line in Coconut source)
        if TYPE_CHECKING:  #368 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #368 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Right, 1)[0] or Right) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Left, 1)[0] or Left):  #368 (line in Coconut source)
                _coconut.match_already_handled()  #368 (line in Coconut source)
            else:  #368 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_0)  #368 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #368 (line in Coconut source)

    raise _coconut_MatchError('def right_order(x: T.Any, found: T.Any) -> bool = match found:', _coconut_case_match_to_0)  #368 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(right_order)  #368 (line in Coconut source)


SEARCHES: T.List[Law] = [  #373 (line in Coconut source)
    lambda g, s: g.isSubgraphOf(g.forest(Alg.bfsForest(s.x, s.xs)), s.x),  #374 (line in Coconut source)
    lambda g, s: g.isSubgraphOf(g.forest(Alg.dfsForest(s.x)), s.x),  #375 (line in Coconut source)
    lambda g, s: [sorted(flatten(level)) for level in zip_longest(*map(levels, Alg.bfsForest(s.x, s.xs)), fillvalue=[])]  #376 (line in Coconut source)
    == [sorted(level) for level in Alg.bfs(s.x, s.xs)],  #377 (line in Coconut source)
    lambda g, s: Alg.bfsForest(s.x, g.vertexList(s.x)) == [Node(v, []) for v in g.vertexList(s.x)],  #378 (line in Coconut source)
    lambda g, s: Alg.isDfsForestOf(Alg.dfsForest(s.x), s.x),  #379 (line in Coconut source)
    lambda g, s: Alg.dfsForest(g.forest(Alg.dfsForest(s.x))) == Alg.dfsForest(s.x),  #380 (line in Coconut source)
    lambda g, s: Alg.dfsForestFrom(s.x, g.vertexList(s.x)) == Alg.dfsForest(s.x),  #381 (line in Coconut source)
    lambda g, s: g.hasVertex(s.a, s.x) == (s.a in Alg.reachable(s.x, s.a)),  #382 (line in Coconut source)
    lambda g, s: set(Alg.dfs(s.x, s.xs)) == set(flatten((Alg.reachable(s.x, v) for v in s.xs))),  #383 (line in Coconut source)
    lambda g, s: right_order(s.x, Alg.topSort(s.x)),  #384 (line in Coconut source)
    lambda g, s: Alg.isAcyclic(Alg.scc(s.x)),  #385 (line in Coconut source)
    lambda g, s: Alg.isAcyclic(s.x) == (Alg.scc(s.x) == g.gmap(NAM.vertex, s.x)),  #386 (line in Coconut source)
    lambda g, s: all(  #387 (line in Coconut source)
        (set(AM.vertexList(part)) == {v for v in Alg.reachable(s.x, AM.vertexList(part)[0])  #388 (line in Coconut source)
                                      if AM.vertexList(part)[0] in Alg.reachable(s.x, v)}  #389 (line in Coconut source)
        for part in g.vertexList(Alg.scc(s.x))))]  #390 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #373 (line in Coconut source)


def test_search_laws():  #395 (line in Coconut source)
    assert failures(AM, SEARCHES) == []  #396 (line in Coconut source)



def test_orders_and_components():  #399 (line in Coconut source)
    assert Alg.topSort(AM.edge(1, 2) + AM.edge(3, 1)) == Right([3, 1, 2])  #400 (line in Coconut source)
    assert Alg.topSort(AM.path([5, 4, 3, 2, 1])) == Right([5, 4, 3, 2, 1])  #401 (line in Coconut source)
    assert Alg.topSort(AM.edge(1, 2) + AM.edge(2, 1)) == Left(NonEmpty(2, [1,]))  #402 (line in Coconut source)
    assert Alg.topSort(AM.path([5, 4, 3, 2, 1]) + AM.edge(2, 4)) == Left(NonEmpty(4, [3, 2]))  #403 (line in Coconut source)
    assert Alg.topSort(AM.circuit([1, 2, 3])) == Left(NonEmpty(3, [1, 2]))  #404 (line in Coconut source)
    assert Alg.topSort(AM.circuit([1, 2, 3]) + AM.circuit([3, 2, 1])) == Left(NonEmpty(3, [2,]))  #405 (line in Coconut source)
    assert Alg.isTopSortOf([3, 1, 2], AM.edge(1, 2) + AM.edge(3, 1))  #406 (line in Coconut source)
    assert not Alg.isTopSortOf([1, 2, 3], AM.edge(1, 2) + AM.edge(3, 1))  #407 (line in Coconut source)
    assert not Alg.isTopSortOf([], AM.edge(1, 2))  #408 (line in Coconut source)
    assert not Alg.isDfsForestOf([Node(1, []), Node(2, [])], AM.edge(1, 2))  #409 (line in Coconut source)
    assert Alg.isDfsForestOf([Node(1, []), Node(2, [])], AM.vertices([1, 2]))  #410 (line in Coconut source)
    assert Alg.scc(AM.vertex(3) * 1 * 4 * 1 * 5) == AM.edges([  #411 (line in Coconut source)
        (NAM.vertex(3), NAM.vertex(5)),  #412 (line in Coconut source)
        (NAM.vertex(3), NAM.clique1(NonEmpty(1, [4, 1]))),  #413 (line in Coconut source)
        (NAM.clique1(NonEmpty(1, [4, 1])), NAM.vertex(5))])  #414 (line in Coconut source)
    assert Alg.scc(AM.circuit([1, 2, 3])) == AM.vertex(NAM.circuit1(NonEmpty(1, [2, 3])))  #416 (line in Coconut source)
# neither takes any of the stack
    long = AM.path(range(20000))  #418 (line in Coconut source)
    assert Alg.topSort(long) == Right(list(range(20000)))  #419 (line in Coconut source)
    assert len(Alg.reachable(long, 0)) == 20000  #420 (line in Coconut source)
    assert AM.vertexCount(Alg.scc(long)) == 20000  #421 (line in Coconut source)



def test_expressions():  #424 (line in Coconut source)
    x, y = G.vertex(1) + 2, G.path([1, 2, 3])  #425 (line in Coconut source)
    assert show(x) == "Overlay (Vertex 1) (Vertex 2)"  #426 (line in Coconut source)
    assert G.isSameAs(x + y, x + y)  #427 (line in Coconut source)
    assert not G.isSameAs(x, x + G.empty)  #428 (line in Coconut source)
    assert not G.isSameAs(G.vertex(1) + 2, G.vertex(2) + 1)  #429 (line in Coconut source)
    assert [G.size(g) for g in (G.empty, x, x * y)] == [1, 2, 2 + G.size(y)]  #430 (line in Coconut source)
    assert failures(G, [  #431 (line in Coconut source)
        lambda g, s: g.size(s.x + s.y) == g.size(s.x * s.y) == g.size(s.x) + g.size(s.y) >= g.vertexCount(s.x + s.y),  #432 (line in Coconut source)
        lambda g, s: g.size(g.compose(s.x, s.y)) <= g.edgeCount(s.x) + g.edgeCount(s.y) + 1,  #433 (line in Coconut source)
        lambda g, s: g.simplify(s.x) == s.x and g.size(g.simplify(s.x)) <= g.size(s.x),  #434 (line in Coconut source)
        lambda g, s: g.size(g.removeEdge(s.a, s.b, s.x)) <= 3 * g.size(s.x),  #435 (line in Coconut source)
        lambda g, s: g.splitVertex(s.a, [], s.x) == g.removeVertex(s.a, s.x),  #436 (line in Coconut source)
        lambda g, s: g.splitVertex(s.a, [s.a,], s.x) == s.x,  #437 (line in Coconut source)
        lambda g, s: g.splitVertex(s.a, [s.b,], s.x) == g.replaceVertex(s.a, s.b, s.x),  #438 (line in Coconut source)
        lambda g, s: g.foldg(g.empty, g.vertex, g.overlay, flip(g.connect), s.x) == g.transpose(s.x),  #439 (line in Coconut source)
        lambda g, s: bind(s.x, g.vertex) == s.x,  #440 (line in Coconut source)
        lambda g, s: bind(g.edge(s.a, s.b), lambda v: g.star(v, s.xs)) == g.star(s.a, s.xs) * g.star(s.b, s.xs),  #441 (line in Coconut source)
        lambda g, s: bind(bind(s.x, lambda v: g.edge(v, s.a)), lambda v: g.vertex(v) + s.b)  #442 (line in Coconut source)
        == bind(s.x, lambda w: bind(g.edge(w, s.a), lambda v: g.vertex(v) + s.b)),  #443 (line in Coconut source)
        lambda g, s: g.mesh(s.xs, s.ys) == g.box(g.path(s.xs), g.path(s.ys)),  #444 (line in Coconut source)
        lambda g, s: g.torus(s.xs, s.ys) == g.box(g.circuit(s.xs), g.circuit(s.ys)),  #445 (line in Coconut source)
        lambda g, s: sorted(Alg.reachable(g.toAdjacencyMap(s.x), s.a)) == sorted(  #447 (line in Coconut source)
            (v.x for v in Alg.reachable(g.toAdjacencyMap(g.sparsify(s.x)), Right(s.a)) if (isinstance)(v, Right))),  #448 (line in Coconut source)
        lambda g, s: g.vertexCount(g.sparsify(s.x)) <= g.vertexCount(s.x) + g.size(s.x) + 1,  #450 (line in Coconut source)
        lambda g, s: g.edgeCount(g.sparsify(s.x)) <= 3 * g.size(s.x) >= g.size(g.sparsify(s.x))  #451 (line in Coconut source)
        ]) == []  #452 (line in Coconut source)
    assert G.splitVertex(1, [0, 1], 1 * (G.vertex(2) + 3)) == (G.vertex(0) + 1) * (G.vertex(2) + 3)  #453 (line in Coconut source)
    assert G.mesh([1, 2], "ab") == G.edges([  #454 (line in Coconut source)
        ((1, "a"), (1, "b")), ((1, "a"), (2, "a")), ((1, "b"), (2, "b")), ((2, "a"), (2, "b"))])  #455 (line in Coconut source)
    assert G.torus([1, 2], "ab") == G.edges([  #457 (line in Coconut source)
        ((1, "a"), (1, "b")), ((1, "a"), (2, "a")), ((1, "b"), (1, "a")), ((1, "b"), (2, "b")),  #458 (line in Coconut source)
        ((2, "a"), (1, "a")), ((2, "a"), (2, "b")), ((2, "b"), (1, "b")), ((2, "b"), (2, "a"))])  #459 (line in Coconut source)
    assert G.deBruijn(0, "ab") == G.edge((), ())  #461 (line in Coconut source)
    assert G.deBruijn(1, []) == G.empty  #462 (line in Coconut source)
    assert (fmap)("".join, G.deBruijn(2, "01")) == G.edges([  #463 (line in Coconut source)
        ("00", "00"), ("00", "01"), ("01", "10"), ("01", "11"), ("10", "00"), ("10", "01"), ("11", "10"), ("11", "11")])  #464 (line in Coconut source)
    assert G.edgeCount(G.deBruijn(3, "012")) == 81  #466 (line in Coconut source)



def test_context():  #469 (line in Coconut source)
    x = G.edge(1, 2)  #470 (line in Coconut source)
    assert G.context(const(False), x) == nothing  #471 (line in Coconut source)
    assert G.context((_coconut_complex_partial(_coconut.operator.eq, {1: 1}, 2, ())), x) == Just(G.Context([], [2,]))  #472 (line in Coconut source)
    assert G.context((_coconut_complex_partial(_coconut.operator.eq, {1: 2}, 2, ())), x) == Just(G.Context([1,], []))  #473 (line in Coconut source)
    assert G.context(const(True), x) == Just(G.Context([1,], [2,]))  #474 (line in Coconut source)
    assert G.context((_coconut_complex_partial(_coconut.operator.eq, {1: 4}, 2, ())), 3 * G.vertex(1) * 4 * 1 * 5) == Just(G.Context([3, 1], [1, 5]))  #475 (line in Coconut source)
    assert G.buildg(lambda e, v, o, c: o(c(v(1), v(2)), e)) == x  #476 (line in Coconut source)



def test_sparsify_kl():  #479 (line in Coconut source)
    r = random.Random(1)  #480 (line in Coconut source)
    for_each = [r.randint(1, 9) for _ in range(20)]  #481 (line in Coconut source)

    def same(n: int) -> bool:  #483 (line in Coconut source)
        r = random.Random(n)  #484 (line in Coconut source)
        es = [(r.randint(1, n), r.randint(1, n)) for _ in range(r.randint(0, 12))]  #485 (line in Coconut source)
        x = G.vertices(range(1, n + 1)) + G.edges(es)  #486 (line in Coconut source)
        sparse = G.sparsifyKL(n, x)  #487 (line in Coconut source)
        return (  #488 (line in Coconut source)
            all(  #489 (line in Coconut source)
                (sorted(TG.reachable(x, v)) == sorted((w for w in KL.reachable(sparse, v) if w <= n))  #490 (line in Coconut source)
                for v in range(1, n + 1)))  #491 (line in Coconut source)
            and len(list(KL.edges(sparse))) <= 3 * G.size(x))  #493 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(same, None, lambda: {"int": lambda: int, "bool": lambda: bool})  #483 (line in Coconut source)


    assert all(map(same, for_each))  #496 (line in Coconut source)



def test_nonempty():  #499 (line in Coconut source)
    ns = NonEmpty(1, [2, 3])  #500 (line in Coconut source)
    for_both: T.List[T.Any] = [(NAM, AM, NAM.fromNonEmpty), (NG, G, ident)]  #501 (line in Coconut source)
    both = [([  #502 (line in Coconut source)
        same(n.path1(ns)), same(n.circuit1(ns)), same(n.clique1(ns)), same(n.vertices1(ns)),  #503 (line in Coconut source)
        same(n.biclique1(ns, NonEmpty(4, []))), same(n.edges1(NonEmpty((1, 2), [(2, 3),]))),  #504 (line in Coconut source)
        same(n.overlays1(NonEmpty(n.vertex(1), [n.edge(1, 2),]))),  #505 (line in Coconut source)
        same(n.connects1(NonEmpty(n.vertex(1), [n.vertex(2),]))),  #506 (line in Coconut source)
        same(n.stars1(NonEmpty((1, [2, 3]), [])))], [  #507 (line in Coconut source)
        g.path([1, 2, 3]), g.circuit([1, 2, 3]), g.clique([1, 2, 3]), g.vertices([1, 2, 3]),  #509 (line in Coconut source)
        g.biclique([1, 2, 3], [4,]), g.edges([(1, 2), (2, 3)]), g.edge(1, 2), g.edge(1, 2), g.star(1, [2, 3])  #510 (line in Coconut source)
        ]) for n, g, same in for_both]  #511 (line in Coconut source)
    assert [made for made, _ in both] == [here for _, here in both]  #512 (line in Coconut source)
    assert [  #513 (line in Coconut source)
        n.vertexList1(n.star(3, [2, 1])) == ns  #514 (line in Coconut source)
        and n.toNonEmpty(g.empty) == nothing  #515 (line in Coconut source)
        and n.toNonEmpty(g.vertex(1)) == Just(n.vertex(1))  #516 (line in Coconut source)
        and n.removeVertex1(1, n.vertex(1)) == nothing  #517 (line in Coconut source)
        and n.removeVertex1(1, n.edge(1, 2)) == Just(n.vertex(2))  #518 (line in Coconut source)
        and n.induce1((_coconut_complex_partial(_coconut.operator.lt, {1: 3}, 2, ())), n.path1(ns)) == Just(n.edge(1, 2))  #519 (line in Coconut source)
        and n.induceJust1(n.vertex(nothing)) == nothing  #520 (line in Coconut source)
        and n.induceJust1(n.edge(Just(1), nothing)) == Just(n.vertex(1))  #521 (line in Coconut source)
        for n, g, _ in for_both  #522 (line in Coconut source)
        ] == [True, True]  #523 (line in Coconut source)
    assert show(NAM.path1(ns)) == "edges1 [(1,2),(2,3)]"  #524 (line in Coconut source)
    assert show(NAM.vertices1(ns)) == "vertices1 [1,2,3]"  #525 (line in Coconut source)
    assert NAM.fromNonEmpty(NAM.path1(ns)) == AM.path([1, 2, 3])  #526 (line in Coconut source)
    assert type(NAM.vertex(1) + NAM.vertex(2)) is NAM.AdjacencyMap  #527 (line in Coconut source)
    assert NG.foldg1(ident, (_coconut.operator.add), (_coconut.operator.mul), NG.vertex(2) * 3 + 4) == 10  #528 (line in Coconut source)
    assert NG.overlay1(G.empty, NG.vertex(1)) == NG.vertex(1)  #529 (line in Coconut source)
    assert NG.splitVertex1(1, NonEmpty(5, [6,]), NG.edge(1, 2)) == G.edges([(5, 2), (6, 2)])  #530 (line in Coconut source)
    assert NG.mesh1(NonEmpty(1, [2,]), NonEmpty("a", [])) == G.edge((1, "a"), (2, "a"))  #531 (line in Coconut source)



def test_relations():  #534 (line in Coconut source)
    x = R.edges([(1, 2), (2, 3)])  #535 (line in Coconut source)
    assert R.domain(x) == {1, 2, 3}  #536 (line in Coconut source)
    assert R.relation(x) == {(1, 2), (2, 3)}  #537 (line in Coconut source)
    assert S.toSymmetric(R.edge(1, 2)) == S.edge(2, 1)  #538 (line in Coconut source)
    assert S.fromSymmetric(S.edge(1, 2)) == R.edges([(1, 2), (2, 1)])  #539 (line in Coconut source)
    assert failures(R, [  #540 (line in Coconut source)
        lambda g, s: S.fromSymmetric(S.toSymmetric(s.x)) == g.symmetricClosure(s.x),  #541 (line in Coconut source)
        lambda g, s: S.vertexCount(S.toSymmetric(s.x)) == g.vertexCount(s.x),  #542 (line in Coconut source)
        lambda g, s: 2 * S.edgeCount(S.toSymmetric(s.x)) >= g.edgeCount(s.x)  #543 (line in Coconut source)
        ]) == []  #544 (line in Coconut source)
# the laws that each of these relations has as well
    as_reflexive = Reflexive.fromRelation  #546 (line in Coconut source)
    as_transitive = Transitive.fromRelation  #547 (line in Coconut source)
    as_preorder = Preorder.fromRelation  #548 (line in Coconut source)
    assert as_reflexive(R.vertex(1)) == as_reflexive(R.edge(1, 1)) != as_reflexive(R.vertex(2))  #549 (line in Coconut source)
    assert as_transitive(R.path([1, 2, 3])) == as_transitive(R.clique([1, 2, 3]))  #550 (line in Coconut source)
    assert as_transitive(R.vertex(1)) != as_transitive(R.edge(1, 1))  #551 (line in Coconut source)
    assert as_preorder(R.path([1, 2, 3])) == as_preorder(R.reflexiveClosure(R.clique([1, 2, 3])))  #552 (line in Coconut source)
    assert len({as_preorder(R.path([1, 2, 3])), as_preorder(R.clique([1, 2, 3]))}) == 1  #553 (line in Coconut source)
    assert show(as_transitive(R.path([1, 2, 3]))) == "edges [(1,2),(1,3),(2,3)]"  #554 (line in Coconut source)
    assert failures(R, [  #555 (line in Coconut source)
        lambda g, s: as_reflexive(s.x) * as_reflexive(s.y) == as_reflexive(s.x * s.y),  #556 (line in Coconut source)
        lambda g, s: as_transitive(s.x) + as_transitive(s.y) == as_transitive(s.x + s.y),  #557 (line in Coconut source)
        lambda g, s: as_preorder((asTypeOf)(C.path(s.xs), g.empty)) == as_preorder((asTypeOf)(C.clique(s.xs), g.empty)),  #558 (line in Coconut source)
        lambda g, s: Preorder.toRelation(as_preorder(s.x)) == g.closure(s.x)  #559 (line in Coconut source)
        ]) == []  #560 (line in Coconut source)



def test_undirected():  #563 (line in Coconut source)
    x = U.star(1, [2, 3])  #564 (line in Coconut source)
    assert U.toUndirected(G.edge(1, 2)) == U.edge(2, 1)  #565 (line in Coconut source)
    assert U.fromUndirected(U.edge(1, 2)) == G.edges([(1, 2), (2, 1)])  #566 (line in Coconut source)
    assert U.complement(U.empty) == U.empty  #567 (line in Coconut source)
    assert U.complement(U.edge(1, 1)) == U.edge(1, 1)  #568 (line in Coconut source)
    assert U.complement(U.edge(1, 2)) == U.vertices([1, 2])  #569 (line in Coconut source)
    assert U.complement(x) == U.vertex(1) + U.edge(2, 3)  #570 (line in Coconut source)
    assert U.toRelation(x) == S.star(1, [2, 3])  #571 (line in Coconut source)
    assert failures(U, [  #572 (line in Coconut source)
        lambda g, s: g.complement(g.complement(s.x)) == s.x,  #573 (line in Coconut source)
        lambda g, s: g.toUndirected(g.fromUndirected(s.x)) == s.x,  #574 (line in Coconut source)
        lambda g, s: G.edgeCount(g.fromUndirected(s.x)) <= 2 * g.edgeCount(s.x),  #575 (line in Coconut source)
        lambda g, s: g.foldg(1, const(1), (_coconut.operator.add), (_coconut.operator.add), s.x) == g.size(s.x),  #576 (line in Coconut source)
        lambda g, s: ((fmap)(of_int, s.x)) == U.toUndirected((fmap)(of_int, s.x.expression))  #577 (line in Coconut source)
        ]) == []  #578 (line in Coconut source)



def test_class():  #581 (line in Coconut source)
    for_any: T.List[T.Any] = [  #582 (line in Coconut source)
        C.empty, C.vertex(1), C.edge(1, 2), C.path([1, 2, 3]), C.clique([1, 2, 3]), C.star(1, [2, 3]),  #583 (line in Coconut source)
        C.overlay(C.vertex(1), C.edge(2, 3)), C.connects([C.vertex(1), C.vertices([2, 3])]), C.circuit([1, 2]),  #584 (line in Coconut source)
        C.tree(Node(1, [Node(2, []),])), C.biclique([1,], [2, 3]), C.overlays([C.vertex(1), C.edges([(2, 1),])])]  #585 (line in Coconut source)
    here = lambda g: [  #587 (line in Coconut source)
        g.empty, g.vertex(1), g.edge(1, 2), g.path([1, 2, 3]), g.clique([1, 2, 3]), g.star(1, [2, 3]),  #588 (line in Coconut source)
        g.vertex(1) + g.edge(2, 3), g.vertex(1) * g.vertices([2, 3]), g.circuit([1, 2]),  #589 (line in Coconut source)
        g.tree(Node(1, [Node(2, []),])), g.biclique([1,], [2, 3]), g.edge(2, 1)]  #590 (line in Coconut source)
    assert [[(asTypeOf)(x, g.empty) for x in for_any] == here(g) for g in EVERY] == [True,] * len(EVERY)  #592 (line in Coconut source)
    assert C.overlay(AM.vertex(1), C.edge(2, 3)) == AM.vertex(1) + AM.edge(2, 3)  #593 (line in Coconut source)
    assert C.connect(C.vertex(1), G.vertex(2)) == G.edge(1, 2)  #594 (line in Coconut source)
# graphs in something else are graphs
    assert (asTypeOf)(C.vertex((1, 2)), (AM.empty, G.empty)) == (AM.vertex(1), G.vertex(2))  #596 (line in Coconut source)
    assert C.connect(Just(AM.vertex(1)), C.vertex(2)) == Just(AM.edge(1, 2))  #597 (line in Coconut source)
    assert C.overlay(Just(AM.vertex(1)), nothing) == nothing  #598 (line in Coconut source)
    assert C.overlay(lambda v: AM.vertex(v), C.vertex(2))(1) == AM.vertices([1, 2])  #599 (line in Coconut source)
    assert C.isSubgraphOf(C.vertex(1), AM.edge(1, 2))  #600 (line in Coconut source)



@ordered  #603 (line in Coconut source)
class Todo(_coconut.typing.NamedTuple("Todo", [("priorities", 'T.Mapping[str, int]'), ("graph", 'AM.AdjacencyMap[str]')]), Algebraic):  #604 (line in Coconut source)
    """Algebra.Graph.Example.Todo: a graph of things to do, with priorities."""  #605 (line in Coconut source)

    __slots__ = ()  #604 (line in Coconut source)
    _coconut_is_data = True  #604 (line in Coconut source)
    __match_args__ = ('priorities', 'graph')  #604 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #604 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #604 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #604 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #604 (line in Coconut source)
    def __eq__(self, other):  #604 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #604 (line in Coconut source)
    def __hash__(self):  #604 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #604 (line in Coconut source)
    if not TYPE_CHECKING:  #604 (line in Coconut source)
        priorities: T.Mapping[str, int]  #604 (line in Coconut source)
        graph: AM.AdjacencyMap[str]  #604 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #604 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #604 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #604 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #604 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #604 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (priorities, graph,) = _coconut.data_field_getters(2)  #604 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #604 (line in Coconut source)

    @_coconut_tco  #607 (line in Coconut source)
    def __overlay__(self, other: T.Any) -> Todo:  #607 (line in Coconut source)
        return _coconut_tail_call_of(Todo)(unionWith((_coconut.operator.add), self.priorities, other.priorities), self.graph + other.graph)  #608 (line in Coconut source)


    @_coconut_tco  #610 (line in Coconut source)
    def __connect__(self, other: T.Any) -> Todo:  #610 (line in Coconut source)
        return _coconut_tail_call_of(Todo)(unionWith((_coconut.operator.add), self.priorities, other.priorities), self.graph * other.graph)  #611 (line in Coconut source)


    @staticmethod  #613 (line in Coconut source)
    @_coconut_tco  #614 (line in Coconut source)
    def __vertex__(x: str) -> Todo:  #614 (line in Coconut source)
        return _coconut_tail_call_of(Todo)({x: 0}, AM.vertex(x))  #614 (line in Coconut source)


    @staticmethod  #616 (line in Coconut source)
    @_coconut_tco  #617 (line in Coconut source)
    def __mempty__() -> Todo:  #617 (line in Coconut source)
        return _coconut_tail_call_of(Todo)({}, AM.empty)  #617 (line in Coconut source)


    @_coconut_tco  #619 (line in Coconut source)
    def __orderKey__(self) -> T.Any:  #619 (line in Coconut source)
        return _coconut_tail_call_of(order_of)(self)  #619 (line in Coconut source)


    @_coconut_tco  #621 (line in Coconut source)
    def raised(self, by: int) -> Todo:  #621 (line in Coconut source)
        return _coconut_tail_call_of(self._replace)(priorities={x: p + by for x, p in self.priorities.items()})  #621 (line in Coconut source)


    def close(self, other: Todo) -> Todo:  #623 (line in Coconut source)
        """(~*~): pulls the two together."""  #624 (line in Coconut source)
        return self.raised(-1) * other.raised(1)  #625 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('priorities', 'graph'))  #625 (line in Coconut source)

def order_of(t: Todo) -> T.List[str]:  # type: ignore  #628 (line in Coconut source)
    return [x for _, x in Alg.topSort(AM.gmap(lambda x: (-t.priorities[x], x), t.graph)).x]  # type: ignore  #628 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(order_of)  # type: ignore  #628 (line in Coconut source)


def test_todo():  #633 (line in Coconut source)
    v = Todo.__vertex__  #634 (line in Coconut source)
    shopping = v("presents") + "coat" + v("phone wife").raised(-1) * "scarf"  #635 (line in Coconut source)
    close = v("presents") + "coat" + v("phone wife").close(v("scarf"))  #636 (line in Coconut source)
    trip = lambda todo: todo * "pack" * "travel" + v("scarf") * "coat"  #637 (line in Coconut source)
    expected = ["presents", "phone wife", "scarf", "coat", "pack", "travel"]  #638 (line in Coconut source)
    assert order_of(trip(shopping)) == expected  #639 (line in Coconut source)
    assert order_of(trip(close)) == expected  #640 (line in Coconut source)
    command = "gcc" * (v("-c").close(v("src.c")) + v("-o").close(v("src.o")))  #641 (line in Coconut source)
    assert order_of(command) == ["gcc", "-c", "src.c", "-o", "src.o"]  #642 (line in Coconut source)
    assert order_of(command * "-O2") == ["gcc", "-c", "src.c", "-o", "src.o", "-O2"]  #643 (line in Coconut source)
    assert order_of("gcc" * (v("-c") * "src.c" + v("-o") * "src.o")) == ["gcc", "-c", "-o", "src.c", "src.o"]  #644 (line in Coconut source)



def test_errors():  #647 (line in Coconut source)
    assert (isinstance)(raised(lambda: TG.toAdjacencyMap(1)), TypeError)  #648 (line in Coconut source)
    assert (isinstance)(raised(lambda: AM.vertex(1) + [2,]), TypeError)  #649 (line in Coconut source)
