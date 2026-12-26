#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x935bff85

# Compiled with Coconut version 3.4.0-post_dev75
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
import prelude.Algebra.Graph.Relation.Preorder as Preorder  #24 (line in Coconut source)
import prelude.Algebra.Graph.Relation.Reflexive as Reflexive  #25 (line in Coconut source)
import prelude.Algebra.Graph.Relation.Symmetric as S  #26 (line in Coconut source)
import prelude.Algebra.Graph.Relation.Transitive as Transitive  #27 (line in Coconut source)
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


class Sample(_coconut.NamedTuple("Sample", [("x", 'T.Any'), ("y", 'T.Any'), ("z", 'T.Any'), ("a", 'int'), ("b", 'int'), ("c", 'int'), ("xs", 'T.List[int]'), ("ys", 'T.List[int]'), ("pairs", 'T.List[(_coconut.typing.Tuple[int, int])]')])):  #53 (line in Coconut source)
    """Three graphs, three vertices, two lists of vertices, and some edges."""  #64 (line in Coconut source)


    __slots__ = ()  #53 (line in Coconut source)
    _coconut_is_data = True  #53 (line in Coconut source)
    __match_args__ = ('x', 'y', 'z', 'a', 'b', 'c', 'xs', 'ys', 'pairs')  #53 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #53 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #53 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #53 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #53 (line in Coconut source)
    def __eq__(self, other):  #53 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #53 (line in Coconut source)
    def __hash__(self):  #53 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #53 (line in Coconut source)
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

def samples(g: T.Any, amount: int=30) -> T.List[Sample]:  #67 (line in Coconut source)
    def made(seed: int) -> Sample:  #68 (line in Coconut source)
        r = random.Random(seed)  #69 (line in Coconut source)
        graph = lambda: expression(g, r, r.randint(0, 9))  #70 (line in Coconut source)
        ints = lambda: [r.randint(0, 7) for _ in range(r.randint(0, 6))]  #71 (line in Coconut source)
        return Sample(  #72 (line in Coconut source)
            graph(), graph(), graph(), r.randint(0, 7), r.randint(0, 7), r.randint(0, 7),  #73 (line in Coconut source)
            ints(), ints(), list(zip(ints(), ints())))  #74 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(made, None, lambda: {"int": lambda: int, "Sample": lambda: Sample})  #68 (line in Coconut source)


    return [made(seed) for seed in range(amount)]  #77 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(samples)  #67 (line in Coconut source)


if TYPE_CHECKING:  #80 (line in Coconut source)
    Law = _coconut.TypeAliasType("Law", '_coconut.typing.Callable[[T.Any, Sample], T.Any]')  # type: _coconut.typing.TypeAlias  #80 (line in Coconut source)
else:  #80 (line in Coconut source)
    Law = _coconut_type_alias('Law', '_coconut.typing.Callable[[T.Any, Sample], T.Any]', _coconut.globals())  #80 (line in Coconut source)



def failures(g: T.Any, laws: T.List[Law]) -> T.List[(_coconut.typing.Tuple[int, Sample])]:  #83 (line in Coconut source)
    """Which laws don't hold, by where they are in the list."""  #84 (line in Coconut source)
    return [(i, s) for i, law in enumerate(laws) for s in samples(g) if not law(g, s)]  #85 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(failures)  #83 (line in Coconut source)


def of_int(a: int) -> int:  #88 (line in Coconut source)
    return (a * 5 + 3) % 8  #88 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(of_int)  #88 (line in Coconut source)


AXIOMS: T.List[Law] = [  #91 (line in Coconut source)
    lambda g, s: s.x + s.y == s.y + s.x,  #92 (line in Coconut source)
    lambda g, s: s.x + (s.y + s.z) == (s.x + s.y) + s.z,  #93 (line in Coconut source)
    lambda g, s: s.x * g.empty == s.x == g.empty * s.x,  #94 (line in Coconut source)
    lambda g, s: s.x * (s.y * s.z) == (s.x * s.y) * s.z,  #95 (line in Coconut source)
    lambda g, s: s.x * (s.y + s.z) == s.x * s.y + s.x * s.z,  #96 (line in Coconut source)
    lambda g, s: (s.x + s.y) * s.z == s.x * s.z + s.y * s.z,  #97 (line in Coconut source)
    lambda g, s: s.x * s.y * s.z == s.x * s.y + s.x * s.z + s.y * s.z,  #98 (line in Coconut source)
    lambda g, s: s.x + s.x == s.x,  #99 (line in Coconut source)
    lambda g, s: s.x + g.empty == s.x,  #100 (line in Coconut source)
    lambda g, s: s.x + s.y + s.x * s.y == s.x * s.y,  #101 (line in Coconut source)
    lambda g, s: s.x * s.x == s.x * s.x * s.x,  #102 (line in Coconut source)
    lambda g, s: hash(s.x + s.y) == hash(s.y + s.x)]  #103 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #91 (line in Coconut source)

BASIC: T.List[Law] = [  #106 (line in Coconut source)
    lambda g, s: s.x <= s.x + s.y <= s.x * s.y,  #107 (line in Coconut source)
    lambda g, s: not g.isEmpty(g.vertex(s.a)),  #108 (line in Coconut source)
    lambda g, s: g.hasVertex(s.a, g.vertex(s.b)) == (s.a == s.b),  #109 (line in Coconut source)
    lambda g, s: g.edge(s.a, s.b) == g.connect(g.vertex(s.a), g.vertex(s.b)),  #110 (line in Coconut source)
    lambda g, s: g.hasEdge(s.a, s.b, g.edge(s.a, s.b)),  #111 (line in Coconut source)
    lambda g, s: g.edgeCount(g.edge(s.a, s.b)) == 1,  #112 (line in Coconut source)
    lambda g, s: g.isEmpty(g.overlay(s.x, s.y)) == g.isEmpty(g.connect(s.x, s.y)) == (  #113 (line in Coconut source)
        g.isEmpty(s.x) and g.isEmpty(s.y)),  #114 (line in Coconut source)
    lambda g, s: g.hasVertex(s.a, s.x + s.y) == g.hasVertex(s.a, s.x * s.y) == (  #116 (line in Coconut source)
        g.hasVertex(s.a, s.x) or g.hasVertex(s.a, s.y)),  #117 (line in Coconut source)
    lambda g, s: g.vertexCount(s.x) <= g.vertexCount(s.x + s.y) <= g.vertexCount(  #119 (line in Coconut source)
        s.x  #120 (line in Coconut source)
    ) + g.vertexCount(s.y),  #121 (line in Coconut source)
    lambda g, s: g.edgeCount(s.x) <= g.edgeCount(s.x + s.y) <= g.edgeCount(  #122 (line in Coconut source)
        s.x  #123 (line in Coconut source)
    ) + g.edgeCount(s.y),  #124 (line in Coconut source)
    lambda g, s: g.edgeCount(s.x * s.y)  #125 (line in Coconut source)
    <= g.vertexCount(s.x) * g.vertexCount(s.y) + g.edgeCount(s.x) + g.edgeCount(s.y),  #126 (line in Coconut source)
    lambda g, s: g.edgeCount(s.x * s.y) >= g.vertexCount(s.x) * g.vertexCount(s.y) // 2,  #127 (line in Coconut source)
    lambda g, s: g.vertices([s.a,]) == g.vertex(s.a),  #128 (line in Coconut source)
    lambda g, s: g.vertices(s.xs) == g.overlays(map(g.vertex, s.xs)),  #129 (line in Coconut source)
    lambda g, s: g.hasVertex(s.a, g.vertices(s.xs)) == (s.a in s.xs),  #130 (line in Coconut source)
    lambda g, s: g.vertexCount(g.vertices(s.xs)) == len(set(s.xs)),  #131 (line in Coconut source)
    lambda g, s: g.vertexSet(g.vertices(s.xs)) == set(s.xs),  #132 (line in Coconut source)
    lambda g, s: g.edges([(s.a, s.b),]) == g.edge(s.a, s.b),  #133 (line in Coconut source)
    lambda g, s: g.edges(s.pairs) == g.overlays(starmap(g.edge, s.pairs)),  #134 (line in Coconut source)
    lambda g, s: g.overlays([s.x,]) == g.connects([s.x,]) == s.x,  #135 (line in Coconut source)
    lambda g, s: g.overlays([s.x, s.y]) == g.overlay(s.x, s.y),  #136 (line in Coconut source)
    lambda g, s: g.connects([s.x, s.y]) == g.connect(s.x, s.y),  #137 (line in Coconut source)
    lambda g, s: g.connects([s.x, s.y, s.z]) == g.connect(s.x, g.connect(s.y, s.z)),  #138 (line in Coconut source)
    lambda g, s: g.stars([(s.a, []),]) == g.vertex(s.a),  #139 (line in Coconut source)
    lambda g, s: g.stars([(s.a, [s.b,]),]) == g.edge(s.a, s.b),  #140 (line in Coconut source)
    lambda g, s: g.stars([(s.a, s.xs), (s.b, s.ys)]) == g.star(s.a, s.xs) + g.star(  #141 (line in Coconut source)
        s.b, s.ys),  #142 (line in Coconut source)
    lambda g, s: g.stars(g.adjacencyList(s.x)) == s.x,  #144 (line in Coconut source)
    lambda g, s: g.isSubgraphOf(g.empty, s.x),  #145 (line in Coconut source)
    lambda g, s: not g.isSubgraphOf(g.vertex(s.a), g.empty),  #146 (line in Coconut source)
    lambda g, s: g.isSubgraphOf(s.x, s.x + s.y) and g.isSubgraphOf(s.x + s.y, s.x * s.y),  #147 (line in Coconut source)
    lambda g, s: g.isSubgraphOf(g.path(s.xs), g.circuit(s.xs)),  #148 (line in Coconut source)
    lambda g, s: s.x <= s.y if g.isSubgraphOf(s.x, s.y) else True,  #149 (line in Coconut source)
    lambda g, s: s.x != s.y if g.isSubgraphOf(s.x, s.y) != g.isSubgraphOf(  #150 (line in Coconut source)
        s.y, s.x  #151 (line in Coconut source)
    ) else True]  #152 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #106 (line in Coconut source)

TO_GRAPH: T.List[Law] = [  #155 (line in Coconut source)
    lambda g, s: g.vertexList(s.x) == sorted(g.vertexSet(s.x)),  #156 (line in Coconut source)
    lambda g, s: g.edgeList(s.x) == sorted(g.edgeSet(s.x)),  #157 (line in Coconut source)
    lambda g, s: g.vertexCount(s.x) == len(g.vertexSet(s.x)),  #158 (line in Coconut source)
    lambda g, s: g.edgeCount(s.x) == len(g.edgeSet(s.x)),  #159 (line in Coconut source)
    lambda g, s: g.vertexCount(s.x) >= g.vertexCount(s.y) if s.x > s.y else True,  #160 (line in Coconut source)
    lambda g, s: not g.hasEdge(s.a, s.b, g.vertex(s.c)),  #161 (line in Coconut source)
    lambda g, s: not g.hasEdge(s.a, s.b, g.removeEdge(s.a, s.b, s.x)),  #162 (line in Coconut source)
    lambda g, s: not g.hasVertex(s.a, g.removeVertex(s.a, s.x)),  #163 (line in Coconut source)
    lambda g, s: all((g.hasEdge(a, b, s.x) for a, b in g.edgeList(s.x))),  #164 (line in Coconut source)
    lambda g, s: g.vertexList(g.vertices(s.xs)) == sorted(set(s.xs)),  #165 (line in Coconut source)
    lambda g, s: g.adjacencyList(g.vertex(s.a)) == [(s.a, []),],  #166 (line in Coconut source)
    lambda g, s: g.vertexSet(g.clique(s.xs)) == set(s.xs),  #167 (line in Coconut source)
    # what ToGraph's functions give, for any of them
    lambda g, s: TG.toGraph(s.x) == TG.foldg(G.empty, G.vertex, G.overlay, G.connect, s.x),  #169 (line in Coconut source)
    lambda g, s: TG.vertexCount(s.x) == g.vertexCount(s.x),  #170 (line in Coconut source)
    lambda g, s: TG.vertexSet(s.x) == TG.foldg(_coconut.frozenset(), lambda x:  #171 (line in Coconut source)
        _coconut.frozenset([x]), (_coconut.operator.or_), (_coconut.operator.or_), s.x  #172 (line in Coconut source)
    ) == g.vertexSet(s.x),  #173 (line in Coconut source)
    lambda g, s: TG.isEmpty(s.x) == TG.foldg(  #174 (line in Coconut source)
        True, const(False), (_coconut_bool_and), (_coconut_bool_and), s.x  #175 (line in Coconut source)
    ) == g.isEmpty(s.x),  #176 (line in Coconut source)
    lambda g, s: TG.hasEdge(s.a, s.b, s.x) == g.hasEdge(s.a, s.b, s.x),  #177 (line in Coconut source)
    lambda g, s: TG.adjacencyList(s.x) == g.adjacencyList(s.x) == AM.adjacencyList(  #178 (line in Coconut source)
        TG.toAdjacencyMap(s.x)),  #179 (line in Coconut source)
    lambda g, s: TG.toAdjacencyMap(TG.toGraph(s.x)) == TG.toAdjacencyMap(s.x),  #181 (line in Coconut source)
    lambda g, s: TG.toAdjacencyMapTranspose(s.x) == AM.transpose(TG.toAdjacencyMap(s.x)),  #182 (line in Coconut source)
    lambda g, s: TG.preSet(s.a, s.x) == AM.preSet(s.a, TG.toAdjacencyMap(s.x)),  #183 (line in Coconut source)
    lambda g, s: TG.postSet(s.a, s.x) == TG.adjacencyMap(s.x).get(s.a, _coconut.frozenset()),  #184 (line in Coconut source)
    lambda g, s: TG.dfs(s.x, s.xs) == Alg.dfs(TG.toAdjacencyMap(s.x), s.xs),  #185 (line in Coconut source)
    lambda g, s: TG.isAcyclic(s.x) == (isinstance)(TG.topSort(s.x), Right),  #186 (line in Coconut source)
    lambda g, s: TG.isDfsForestOf(TG.dfsForest(s.x), s.x)]  #187 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #155 (line in Coconut source)

FAMILIES: T.List[Law] = [  #190 (line in Coconut source)
    lambda g, s: g.path([s.a,]) == g.vertex(s.a),  #191 (line in Coconut source)
    lambda g, s: g.path([s.a, s.b]) == g.edge(s.a, s.b),  #192 (line in Coconut source)
    lambda g, s: g.circuit([s.a,]) == g.edge(s.a, s.a),  #193 (line in Coconut source)
    lambda g, s: g.circuit([s.a, s.b]) == g.edges([(s.a, s.b), (s.b, s.a)]),  #194 (line in Coconut source)
    lambda g, s: g.clique([s.a,]) == g.vertex(s.a),  #195 (line in Coconut source)
    lambda g, s: g.clique([s.a, s.b, s.c]) == g.edges([(s.a, s.b), (s.a, s.c), (s.b, s.c)]),  #196 (line in Coconut source)
    lambda g, s: g.clique(s.xs + s.ys) == g.connect(g.clique(s.xs), g.clique(s.ys)), lambda g, s: g.  #197 (line in Coconut source)
    biclique([s.a,], []) == g.biclique([], [s.a,]) == g.vertex(s.a),  #198 (line in Coconut source)
    lambda g, s: g.biclique(s.xs, s.ys) == g.connect(g.vertices(s.xs), g.vertices(s.ys)),  #199 (line in Coconut source)
    lambda g, s: g.star(s.a, s.ys) == g.connect(g.vertex(s.a), g.vertices(s.ys)),  #200 (line in Coconut source)
    lambda g, s: g.tree(Node(s.a, [])) == g.vertex(s.a),  #201 (line in Coconut source)
    lambda g, s: g.tree(Node(s.a, [Node(s.b, [Node(s.c, []),]),])) == g.path([s.a, s.b, s.c]),  #202 (line in Coconut source)
    lambda g, s: g.tree(Node(s.a, [Node(s.b, []), Node(s.c, [])])) == g.star(  #203 (line in Coconut source)
        s.a, [s.b, s.c]),  #204 (line in Coconut source)
    lambda g, s: g.forest(TG.dfsForest(s.x)) == g.overlays(map(g.tree, TG.dfsForest(s.x)))]  #206 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #190 (line in Coconut source)

CHANGES: T.List[Law] = [  #209 (line in Coconut source)
    lambda g, s: g.removeVertex(s.a, g.vertex(s.a)) == g.empty == g.removeVertex(  #210 (line in Coconut source)
        s.a, g.edge(s.a, s.a)),  #211 (line in Coconut source)
    lambda g, s: g.removeVertex(s.a, g.removeVertex(s.a, s.x)) == g.removeVertex(  #213 (line in Coconut source)
        s.a, s.x  #214 (line in Coconut source)
    ) == g.induce((_coconut_complex_partial(_coconut.operator.ne, {1: s.a}, 2, ())), s.x),  #215 (line in Coconut source)
    lambda g, s: g.removeEdge(s.a, s.b, g.edge(s.a, s.b)) == g.vertices([s.a, s.b]),  #216 (line in Coconut source)
    lambda g, s: g.removeEdge(s.a, s.b, g.removeEdge(s.a, s.b, s.x)) == g.removeEdge(  #217 (line in Coconut source)
        s.a, s.b, s.x),  #218 (line in Coconut source)
    lambda g, s: g.removeEdge(s.a, s.b, g.removeVertex(s.a, s.x)) == g.removeVertex(  #220 (line in Coconut source)
        s.a, s.x),  #221 (line in Coconut source)
    lambda g, s: g.edgeSet(g.removeEdge(s.a, s.b, s.x)) == g.edgeSet(s.x) - g.edgeSet(  #223 (line in Coconut source)
        g.edge(s.a, s.b)),  #224 (line in Coconut source)
    lambda g, s: g.replaceVertex(s.a, s.a, s.x) == s.x == g.mergeVertices(  #226 (line in Coconut source)
        const(False), s.a, s.x),  #227 (line in Coconut source)
    lambda g, s: g.replaceVertex(s.a, s.b, g.vertex(s.a)) == g.vertex(s.b),  #229 (line in Coconut source)
    lambda g, s: g.replaceVertex(s.a, s.b, s.x) == g.mergeVertices((_coconut_complex_partial(_coconut.operator.eq, {1: s.a}, 2, ())), s.b, s.x),  #230 (line in Coconut source)
    lambda g, s: g.induce(const(True), s.x) == s.x and g.induce(  #231 (line in Coconut source)
        const(False), s.x  #232 (line in Coconut source)
    ) == g.empty, lambda g, s: g.  #233 (line in Coconut source)
    induce((_coconut_complex_partial(_coconut.operator.gt, {1: s.a}, 2, ())), g.induce((_coconut_complex_partial(_coconut.operator.lt, {1: s.b}, 2, ())), s.x)) == g.induce(  #234 (line in Coconut source)
        lambda v: s.a < v < s.b, s.x),  #235 (line in Coconut source)
    lambda g, s: g.isSubgraphOf(g.induce((_coconut_complex_partial(_coconut.operator.gt, {1: s.a}, 2, ())), s.x), s.x),  #237 (line in Coconut source)
    lambda g, s: g.induceJust(g.edge(Just(s.a), nothing)) == g.vertex(s.a)]  #238 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #209 (line in Coconut source)

MAPS: T.List[Law] = [  #241 (line in Coconut source)
    lambda g, s: g.gmap(of_int, g.edge(s.a, s.b)) == g.edge(of_int(s.a), of_int(s.b)),  #242 (line in Coconut source)
    lambda g, s: g.gmap(ident, s.x) == s.x,  #243 (line in Coconut source)
    lambda g, s: g.gmap(of_int, g.gmap((_coconut_complex_partial(_coconut.operator.floordiv, {1: 2}, 2, ())), s.x)) == g.gmap(lambda v: of_int(v // 2), s.x),  #244 (line in Coconut source)
    lambda g, s: g.induceJust(  #245 (line in Coconut source)
        g.gmap(lambda v: Just(v) if v > s.a else nothing, s.x)  #246 (line in Coconut source)
    ) == g.induce((_coconut_complex_partial(_coconut.operator.gt, {1: s.a}, 2, ())), s.x)]  #247 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #241 (line in Coconut source)

TRANSPOSE: T.List[Law] = [  #250 (line in Coconut source)
    lambda g, s: g.transpose(g.vertex(s.a)) == g.vertex(s.a),  #251 (line in Coconut source)
    lambda g, s: g.transpose(g.edge(s.a, s.b)) == g.edge(s.b, s.a),  #252 (line in Coconut source)
    lambda g, s: g.transpose(g.transpose(s.x)) == s.x,  #253 (line in Coconut source)
    lambda g, s: g.edgeSet(g.transpose(s.x)) == {(b, a) for a, b in g.edgeList(s.x)},  #254 (line in Coconut source)
    lambda g, s: g.edgeList(g.edges(s.pairs)) == sorted(set(s.pairs))]  #255 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #250 (line in Coconut source)

RELATIONAL: T.List[Law] = [  #258 (line in Coconut source)
    lambda g, s: g.compose(g.empty, s.x) == g.compose(s.x, g.empty) == g.empty,  #259 (line in Coconut source)
    lambda g, s: g.compose(g.vertex(s.a), s.x) == g.compose(s.x, g.vertex(s.a)) == g.empty,  #260 (line in Coconut source)
    lambda g, s: g.compose(s.x, g.compose(s.y, s.z)) == g.compose(g.compose(s.x, s.y), s.z),  #261 (line in Coconut source)
    lambda g, s: g.compose(s.x, s.y + s.z) == g.compose(s.x, s.y) + g.compose(s.x, s.z),  #262 (line in Coconut source)
    lambda g, s: g.compose(s.x + s.y, s.z) == g.compose(s.x, s.z) + g.compose(s.y, s.z),  #263 (line in Coconut source)
    lambda g, s: g.compose(g.edge(s.a, s.b), g.edge(s.b, s.c)) == g.edge(s.a, s.c)]  #264 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #258 (line in Coconut source)

CLOSURES: T.List[Law] = [  #267 (line in Coconut source)
    lambda g, s: g.closure(g.vertex(s.a)) == g.edge(s.a, s.a) == g.closure(  #268 (line in Coconut source)
        g.edge(s.a, s.a)),  #269 (line in Coconut source)
    lambda g, s: g.closure(g.edge(s.a, s.b)) == g.edges(  #271 (line in Coconut source)
        [(s.a, s.a), (s.a, s.b), (s.b, s.b)]),  #272 (line in Coconut source)
    lambda g, s: g.closure(g.path(nub(s.xs))) == g.reflexiveClosure(g.clique(nub(s.xs))),  #274 (line in Coconut source)
    lambda g, s: g.closure(s.x) == g.reflexiveClosure(g.transitiveClosure(s.x)) == g.transitiveClosure(  #275 (line in Coconut source)
        g.reflexiveClosure(s.x)),  #276 (line in Coconut source)
    lambda g, s: g.closure(g.closure(s.x)) == g.closure(s.x),  #278 (line in Coconut source)
    lambda g, s: g.postSet(s.a, g.closure(s.x)) == set(Alg.reachable(s.x, s.a)),  #279 (line in Coconut source)
    lambda g, s: g.symmetricClosure(s.x) == g.overlay(s.x, g.transpose(s.x)),  #280 (line in Coconut source)
    lambda g, s: g.transitiveClosure(g.path(nub(s.xs))) == g.clique(nub(s.xs)),  #281 (line in Coconut source)
    lambda g, s: g.transitiveClosure(g.transitiveClosure(s.x)) == g.transitiveClosure(s.x)]  #282 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #267 (line in Coconut source)


@pytest.mark.parametrize("g", EVERY, ids=(((lambda _coconut_obj: _coconut_obj.__name__) if TYPE_CHECKING else _coconut.operator.attrgetter("__name__"))))  #286 (line in Coconut source)
def test_laws(g: T.Any):  #287 (line in Coconut source)
    assert failures(g, AXIOMS + BASIC + TO_GRAPH + FAMILIES + CHANGES) == []  #288 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_laws)  #286 (line in Coconut source)


@pytest.mark.parametrize("g", DIRECTED, ids=(((lambda _coconut_obj: _coconut_obj.__name__) if TYPE_CHECKING else _coconut.operator.attrgetter("__name__"))))  #291 (line in Coconut source)
def test_directed_laws(g: T.Any):  #292 (line in Coconut source)
    assert failures(g, TRANSPOSE + RELATIONAL) == []  #293 (line in Coconut source)
    if g is not G:  #294 (line in Coconut source)
        assert failures(g, MAPS + CLOSURES) == []  #295 (line in Coconut source)
    assert g.edgeList(g.star(2, [3, 1])) == [(2, 1), (2, 3)]  #296 (line in Coconut source)
    assert g.adjacencyList(g.star(2, [3, 1])) == [(1, []), (2, [1, 3]), (3, [])]  #297 (line in Coconut source)
    assert g.compose(g.path(range(1, 6)), g.path(range(1, 6))) == g.edges(  #298 (line in Coconut source)
        [(1, 3), (2, 4), (3, 5)])  #299 (line in Coconut source)
    assert g.compose(g.circuit(range(1, 6)), g.circuit(range(1, 6))) == g.circuit(  #301 (line in Coconut source)
        [1, 3, 5, 2, 4])  #302 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_directed_laws)  #291 (line in Coconut source)


@pytest.mark.parametrize("g", SYMMETRIC, ids=(((lambda _coconut_obj: _coconut_obj.__name__) if TYPE_CHECKING else _coconut.operator.attrgetter("__name__"))))  #306 (line in Coconut source)
def test_symmetric_laws(g: T.Any):  #307 (line in Coconut source)
    laws: T.List[Law] = [  #308 (line in Coconut source)
        lambda g, s: s.x * s.y == s.y * s.x,  #309 (line in Coconut source)
        lambda g, s: g.edge(s.a, s.b) == g.edge(s.b, s.a) == g.edges(  #310 (line in Coconut source)
            [(s.a, s.b), (s.b, s.a)]),  #311 (line in Coconut source)
        lambda g, s: g.connects([s.x, s.y, s.z]) == g.connects([s.z, s.y, s.x]),  #313 (line in Coconut source)
        lambda g, s: g.path(s.xs) == g.path(s.xs[::-1]) and g.circuit(s.xs) == g.circuit(  #314 (line in Coconut source)
            s.xs[::-1]),  #315 (line in Coconut source)
        lambda g, s: g.clique(s.xs) == g.clique(s.xs[::-1]),  #317 (line in Coconut source)
        lambda g, s: g.edgeList(g.edge(s.a, s.b)) == [(min(s.a, s.b), max(s.a, s.b)),],  #318 (line in Coconut source)
        lambda g, s: g.neighbours(s.a, g.edge(s.a, s.b)) == {s.b} and g.neighbours(  #319 (line in Coconut source)
            s.b, g.edge(s.a, s.b)  #320 (line in Coconut source)
        ) == {s.a},  #321 (line in Coconut source)
        lambda g, s: g.removeEdge(s.a, s.b, s.x) == g.removeEdge(s.b, s.a, s.x),  #322 (line in Coconut source)
        lambda g, s: g.isSubgraphOf(g.edge(s.a, s.b), g.edge(s.b, s.a))]  #323 (line in Coconut source)
    assert failures(g, laws) == []  #325 (line in Coconut source)
    assert g.edgeList(g.star(2, [3, 1])) == [(1, 2), (2, 3)]  #326 (line in Coconut source)
    assert g.adjacencyList(g.star(2, [3, 1])) == [(1, [2,]), (2, [1, 3]), (3, [2,])]  #327 (line in Coconut source)
    assert show(g.edge(2, 1)) == "edge 1 2"  #328 (line in Coconut source)
    assert show(g.path([1, 2, 1])) == "edge 1 2"  #329 (line in Coconut source)
    assert show(g.vertex(1) * 2 * 1) == "edges [(1,1),(1,2)]"  #330 (line in Coconut source)
    assert show(g.vertex(3) * 2 * 1) == "edges [(1,2),(1,3),(2,3)]"  #331 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_symmetric_laws)  #306 (line in Coconut source)


@pytest.mark.parametrize("g", EVERY, ids=(((lambda _coconut_obj: _coconut_obj.__name__) if TYPE_CHECKING else _coconut.operator.attrgetter("__name__"))))  #334 (line in Coconut source)
def test_show_and_order(g: T.Any):  #335 (line in Coconut source)
    v = g.vertex  #336 (line in Coconut source)
    assert [show(x) for x in (  #337 (line in Coconut source)
        g.empty,  #338 (line in Coconut source)
        v(1),  #339 (line in Coconut source)
        v(1) + 2,  #340 (line in Coconut source)
        v(1) * 2,  #341 (line in Coconut source)
        v(1) * 2 * 3,  #342 (line in Coconut source)
        v(1) * 2 + 3,  #343 (line in Coconut source)
        v(-1),  #344 (line in Coconut source)
        v(-1) + v(-2),  #345 (line in Coconut source)
        v(-2) * v(-1),  #346 (line in Coconut source)
        v(-3) * v(-2) + v(-1)  #347 (line in Coconut source)
        )] == [  #348 (line in Coconut source)
        "empty",  #349 (line in Coconut source)
        "vertex 1",  #350 (line in Coconut source)
        "vertices [1,2]",  #351 (line in Coconut source)
        "edge 1 2",  #352 (line in Coconut source)
        "edges [(1,2),(1,3),(2,3)]",  #353 (line in Coconut source)
        "overlay (vertex 3) (edge 1 2)",  #354 (line in Coconut source)
        "vertex (-1)",  #355 (line in Coconut source)
        "vertices [-2,-1]",  #356 (line in Coconut source)
        "edge (-2) (-1)",  #357 (line in Coconut source)
        "overlay (vertex (-1)) (edge (-3) (-2))"  #358 (line in Coconut source)
        ] or g is G  #359 (line in Coconut source)
    assert show(Just(v(1))) == "Just (vertex 1)" or g is G  #360 (line in Coconut source)
    distinct = [  #361 (line in Coconut source)
        v(1),  #362 (line in Coconut source)
        v(2),  #363 (line in Coconut source)
        g.edge(1, 1),  #364 (line in Coconut source)
        v(1) + 2,  #365 (line in Coconut source)
        v(1) + 3,  #366 (line in Coconut source)
        g.edge(1, 2),  #367 (line in Coconut source)
        g.edge(1, 1) + g.edge(2, 2),  #368 (line in Coconut source)
        g.edge(1, 3)]  #369 (line in Coconut source)
    assert v(1) < v(2) < g.edge(1, 2)  #371 (line in Coconut source)
    assert v(3) < g.edge(1, 2)  #372 (line in Coconut source)
    assert v(1) < g.edge(1, 1) < g.edge(1, 2) < g.edge(1, 1) + g.edge(2, 2)  #373 (line in Coconut source)
    assert g.edge(1, 2) < g.edge(1, 3)  #374 (line in Coconut source)
    assert len(set(distinct)) == len(distinct)  #375 (line in Coconut source)
    # numbers are vertices, on either side
    assert 1 * v(2) + 3 == g.edge(1, 2) + v(3)  #377 (line in Coconut source)
    assert "a" + v("b") == g.vertices("ab")  #378 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_show_and_order)  #334 (line in Coconut source)


@pytest.mark.parametrize("g", [AM, R, S], ids=(((lambda _coconut_obj: _coconut_obj.__name__) if TYPE_CHECKING else _coconut.operator.attrgetter("__name__"))))  #381 (line in Coconut source)
def test_consistent(g: T.Any):  #382 (line in Coconut source)
    assert failures(g, [  #383 (line in Coconut source)
        lambda g, s: g.consistent(s.x) and g.consistent(s.x + s.y) and g.consistent(  #384 (line in Coconut source)
            s.x * s.y),  #385 (line in Coconut source)
        lambda g, s: g.consistent(g.edges(s.pairs)) and g.consistent(  #387 (line in Coconut source)
            g.removeVertex(s.a, s.x)),  #388 (line in Coconut source)
        lambda g, s: type(s.x + s.y) is type(s.x * s.y) is type(  #390 (line in Coconut source)
            g.removeEdge(s.a, s.b, s.x)  #391 (line in Coconut source)
        ) is type(g.empty)  #392 (line in Coconut source)
        ]) == []  #393 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_consistent)  #381 (line in Coconut source)


def test_from_adjacency_sets():  #396 (line in Coconut source)
    assert failures(AM, [  #397 (line in Coconut source)
        lambda g, s: g.fromAdjacencySets([(s.a, _coconut.frozenset()),]) == g.vertex(s.a),  #398 (line in Coconut source)
        lambda g, s: g.fromAdjacencySets([(s.a, _coconut.frozenset([s.b])),]) == g.edge(s.a, s.b),  #399 (line in Coconut source)
        lambda g, s: g.fromAdjacencySets([(s.a, _coconut.frozenset([*s.xs])), (s.b, _coconut.frozenset([*s.ys]))]) == g.stars(  #400 (line in Coconut source)
            [(s.a, s.xs), (s.b, s.ys)])  #401 (line in Coconut source)
        ]) == []  #403 (line in Coconut source)



BOX: T.List[Law] = [  #406 (line in Coconut source)
    lambda g, s: mapped(g, lambda p: (p[1], p[0]), g.box(s.x, s.y)) == g.box(s.y, s.x),  #407 (line in Coconut source)
    lambda g, s: g.box(s.x, s.y + s.z) == g.box(s.x, s.y) + g.box(s.x, s.z),  #408 (line in Coconut source)
    lambda g, s: mapped(g, _coconut.operator.itemgetter((0)), g.box(s.x, g.vertex(()))) == s.x,  #409 (line in Coconut source)
    lambda g, s: g.box(s.x, g.empty) == g.empty,  #410 (line in Coconut source)
    lambda g, s: g.transpose(g.box(s.x, s.y)) == g.box(g.transpose(s.x), g.transpose(s.y)),  #411 (line in Coconut source)
    lambda g, s: g.vertexCount(g.box(s.x, s.y)) == g.vertexCount(s.x) * g.vertexCount(s.y),  #412 (line in Coconut source)
    lambda g, s: g.edgeCount(g.box(s.x, s.y))  #413 (line in Coconut source)
    <= g.vertexCount(s.x) * g.edgeCount(s.y) + g.edgeCount(s.x) * g.vertexCount(s.y)]  #414 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #406 (line in Coconut source)


@_coconut_tco  #418 (line in Coconut source)
def mapped(g: T.Any, func: T.Any, x: T.Any) -> T.Any:  #418 (line in Coconut source)
    if g is G:  #419 (line in Coconut source)
        return (fmap)(func, x)  #419 (line in Coconut source)
    return _coconut_tail_call_of(g.gmap)(func, x)  #419 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapped)  #418 (line in Coconut source)


@pytest.mark.parametrize("g", [AM, G, R], ids=(((lambda _coconut_obj: _coconut_obj.__name__) if TYPE_CHECKING else _coconut.operator.attrgetter("__name__"))))  #423 (line in Coconut source)
def test_box(g: T.Any):  #424 (line in Coconut source)
    assert failures(g, BOX) == []  #425 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_box)  #423 (line in Coconut source)


def test_searches():  #428 (line in Coconut source)
    x = AM.edge(1, 2)  #429 (line in Coconut source)
    assert [AM.forest(Alg.bfsForest(x, vs)) for vs in ([0,], [1,], [2,], [0, 1, 2], [2, 1, 0])] == [  #430 (line in Coconut source)
        AM.empty, x, AM.vertex(2), AM.vertices([1, 2]), AM.vertices([1, 2])]  #431 (line in Coconut source)
    big: T.Any = AM.vertex(3) * (AM.vertex(1) + 4) * (AM.vertex(1) + 5)  #433 (line in Coconut source)
    around = AM.circuit(range(1, 6)) + AM.circuit(range(5, 0, -1))  #434 (line in Coconut source)
    assert Alg.bfsForest(big, [1, 4]) == [Node(1, [Node(5, []),]), Node(4, [])]  #435 (line in Coconut source)
    assert AM.forest(Alg.bfsForest(around, [3,])) == AM.path([3, 2, 1]) + AM.path(  #436 (line in Coconut source)
        [3, 4, 5])  #437 (line in Coconut source)
    assert [Alg.bfs(x, vs) for vs in ([0,], [1,], [2,], [1, 2], [2, 1], [])] == [[], [[1,], [2,]], [[2,],], [[1, 2],], [[2, 1],], []]  #439 (line in Coconut source)
    apart = AM.edges([(1, 2), (3, 4), (5, 6)])  #442 (line in Coconut source)
    assert Alg.bfs(apart, [1, 2]) == [[1, 2],]  #443 (line in Coconut source)
    assert Alg.bfs(apart, [1, 3]) == [[1, 3], [2, 4]]  #444 (line in Coconut source)
    assert Alg.bfs(big, [3,]) == [[3,], [1, 4, 5]]  #445 (line in Coconut source)
    assert Alg.bfs(around, [2,]) == [[2,], [1, 3], [5, 4]]  #446 (line in Coconut source)
    assert Alg.dfsForest(AM.edge(1, 1)) == [Node(1, []),]  #447 (line in Coconut source)
    assert AM.forest(Alg.dfsForest(AM.edge(2, 1))) == AM.vertices([1, 2])  #448 (line in Coconut source)
    assert Alg.dfsForest(big) == [Node(1, [Node(5, []),]), Node(3, [Node(4, []),])]  #449 (line in Coconut source)
    assert Alg.dfsForestFrom(big, [1, 4]) == [Node(1, [Node(5, []),]), Node(4, [])]  #450 (line in Coconut source)
    assert Alg.dfs(big, [1, 4]) == [1, 5, 4]  #451 (line in Coconut source)
    assert Alg.dfs(around, [3,]) == [3, 2, 1, 5, 4]  #452 (line in Coconut source)
    assert Alg.reachable(AM.path(range(1, 9)), 4) == [4, 5, 6, 7, 8]  #453 (line in Coconut source)
    assert Alg.reachable(AM.circuit(range(1, 9)), 4) == [4, 5, 6, 7, 8, 1, 2, 3]  #454 (line in Coconut source)
    assert Alg.reachable(AM.edge(1, 2), 3) == []  #455 (line in Coconut source)



@_coconut_tco  #458 (line in Coconut source)
def right_order(x: T.Any, found: T.Any) -> bool:  #458 (line in Coconut source)
    _coconut_case_match_to_0 = found  #458 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #459 (line in Coconut source)
    if TYPE_CHECKING:  #459 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #459 (line in Coconut source)
        _coconut_match_set_name_order = _coconut_sentinel  #459 (line in Coconut source)
        order = _coconut_sentinel  #459 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Right):  #459 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, Right, 'Right', 1)  # type: _coconut_matched_fields  #459 (line in Coconut source)
        if _coconut_match_temp_0 is not None:  #459 (line in Coconut source)
            _coconut_match_set_name_order = _coconut_match_temp_0[0]  #459 (line in Coconut source)
            _coconut_case_match_check_0 = True  #459 (line in Coconut source)
    if _coconut_case_match_check_0:  #459 (line in Coconut source)
        order = _coconut_match_set_name_order  #459 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #459 (line in Coconut source)
        if TYPE_CHECKING:  #459 (line in Coconut source)
            return Alg.isTopSortOf(order, x) and Alg.isAcyclic(x)  #459 (line in Coconut source)
        else:  #459 (line in Coconut source)
            _coconut_tail_operand_0 = Alg.isTopSortOf(order, x)  #459 (line in Coconut source)
            if not _coconut_tail_operand_0:  #459 (line in Coconut source)
                return _coconut_tail_operand_0  #459 (line in Coconut source)
            return _coconut_tail_call_of(Alg.isAcyclic)(x)  #459 (line in Coconut source)

    if _coconut_case_match_check_0 is False:  #460 (line in Coconut source)
        if TYPE_CHECKING:  #460 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #460 (line in Coconut source)
            _coconut_match_set_name_around = _coconut_sentinel  #460 (line in Coconut source)
            around = _coconut_sentinel  #460 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Left):  #460 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_match_fields(_coconut_case_match_to_0, Left, 'Left', 1)  # type: _coconut_matched_fields  #460 (line in Coconut source)
            if _coconut_match_temp_1 is not None:  #460 (line in Coconut source)
                _coconut_match_set_name_around = _coconut_match_temp_1[0]  #460 (line in Coconut source)
                _coconut_case_match_check_0 = True  #460 (line in Coconut source)
        if _coconut_case_match_check_0:  #460 (line in Coconut source)
            around = _coconut_match_set_name_around  #460 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #460 (line in Coconut source)
            return (AM.isSubgraphOf(AM.circuit([around.head, *around.tail]), x)  #461 (line in Coconut source)
                and not Alg.isAcyclic(x))  #462 (line in Coconut source)


    if _coconut_case_match_check_0 is False:  #458 (line in Coconut source)
        if TYPE_CHECKING:  #458 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #458 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Right, 1)[0] or Right) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Left, 1)[0] or Left):  #458 (line in Coconut source)
                _coconut.match_already_handled()  #458 (line in Coconut source)
            else:  #458 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_0)  #458 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #458 (line in Coconut source)

    raise _coconut_MatchError('def right_order(x: T.Any, found: T.Any) -> bool = match found:', _coconut_case_match_to_0)  #458 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(right_order)  #458 (line in Coconut source)


SEARCHES: T.List[Law] = [  #466 (line in Coconut source)
    lambda g, s: g.isSubgraphOf(g.forest(Alg.bfsForest(s.x, s.xs)), s.x),  #467 (line in Coconut source)
    lambda g, s: g.isSubgraphOf(g.forest(Alg.dfsForest(s.x)), s.x),  #468 (line in Coconut source)
    lambda g, s: [  #469 (line in Coconut source)
        sorted(flatten(level))  #470 (line in Coconut source)
        for level in zip_longest(*map(levels, Alg.bfsForest(s.x, s.xs)), fillvalue=[])]  #471 (line in Coconut source)
    == [sorted(level) for level in Alg.bfs(s.x, s.xs)],  #473 (line in Coconut source)
    lambda g, s: Alg.bfsForest(s.x, g.vertexList(s.x)) == [  #474 (line in Coconut source)
        Node(v, []) for v in g.vertexList(s.x)],  #475 (line in Coconut source)
    lambda g, s: Alg.isDfsForestOf(Alg.dfsForest(s.x), s.x),  #477 (line in Coconut source)
    lambda g, s: Alg.dfsForest(g.forest(Alg.dfsForest(s.x))) == Alg.dfsForest(s.x),  #478 (line in Coconut source)
    lambda g, s: Alg.dfsForestFrom(s.x, g.vertexList(s.x)) == Alg.dfsForest(s.x),  #479 (line in Coconut source)
    lambda g, s: g.hasVertex(s.a, s.x) == (s.a in Alg.reachable(s.x, s.a)),  #480 (line in Coconut source)
    lambda g, s: set(Alg.dfs(s.x, s.xs)) == set(  #481 (line in Coconut source)
        flatten((Alg.reachable(s.x, v) for v in s.xs))),  #482 (line in Coconut source)
    lambda g, s: right_order(s.x, Alg.topSort(s.x)),  #484 (line in Coconut source)
    lambda g, s: Alg.isAcyclic(Alg.scc(s.x)),  #485 (line in Coconut source)
    lambda g, s: Alg.isAcyclic(s.x) == (Alg.scc(s.x) == g.gmap(NAM.vertex, s.x)),  #486 (line in Coconut source)
    lambda g, s: all(  #487 (line in Coconut source)
        (set(AM.vertexList(part)) == {v for v in Alg.reachable(s.x, AM.vertexList(part)[0])  #488 (line in Coconut source)
                                      if AM.vertexList(part)[0] in Alg.reachable(s.x, v)}  #489 (line in Coconut source)
        for part in g.vertexList(Alg.scc(s.x))))]  #490 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #466 (line in Coconut source)


def test_search_laws():  #495 (line in Coconut source)
    assert failures(AM, SEARCHES) == []  #496 (line in Coconut source)



def test_orders_and_components():  #499 (line in Coconut source)
    assert Alg.topSort(AM.edge(1, 2) + AM.edge(3, 1)) == Right([3, 1, 2])  #500 (line in Coconut source)
    assert Alg.topSort(AM.path([5, 4, 3, 2, 1])) == Right([5, 4, 3, 2, 1])  #501 (line in Coconut source)
    assert Alg.topSort(AM.edge(1, 2) + AM.edge(2, 1)) == Left(NonEmpty(2, [1,]))  #502 (line in Coconut source)
    assert Alg.topSort(AM.path([5, 4, 3, 2, 1]) + AM.edge(2, 4)) == Left(  #503 (line in Coconut source)
        NonEmpty(4, [3, 2]))  #504 (line in Coconut source)
    assert Alg.topSort(AM.circuit([1, 2, 3])) == Left(NonEmpty(3, [1, 2]))  #506 (line in Coconut source)
    assert Alg.topSort(AM.circuit([1, 2, 3]) + AM.circuit([3, 2, 1])) == Left(  #507 (line in Coconut source)
        NonEmpty(3, [2,]))  #508 (line in Coconut source)
    assert Alg.isTopSortOf([3, 1, 2], AM.edge(1, 2) + AM.edge(3, 1))  #510 (line in Coconut source)
    assert not Alg.isTopSortOf([1, 2, 3], AM.edge(1, 2) + AM.edge(3, 1))  #511 (line in Coconut source)
    assert not Alg.isTopSortOf([], AM.edge(1, 2))  #512 (line in Coconut source)
    assert not Alg.isDfsForestOf([Node(1, []), Node(2, [])], AM.edge(1, 2))  #513 (line in Coconut source)
    assert Alg.isDfsForestOf([Node(1, []), Node(2, [])], AM.vertices([1, 2]))  #514 (line in Coconut source)
    assert Alg.scc(AM.vertex(3) * 1 * 4 * 1 * 5) == AM.edges([  #515 (line in Coconut source)
        (NAM.vertex(3), NAM.vertex(5)),  #516 (line in Coconut source)
        (NAM.vertex(3), NAM.clique1(NonEmpty(1, [4, 1]))),  #517 (line in Coconut source)
        (NAM.clique1(NonEmpty(1, [4, 1])), NAM.vertex(5))])  #518 (line in Coconut source)
    assert Alg.scc(AM.circuit([1, 2, 3])) == AM.vertex(NAM.circuit1(NonEmpty(1, [2, 3])))  #520 (line in Coconut source)
    # neither takes any of the stack
    long = AM.path(range(20000))  #522 (line in Coconut source)
    assert Alg.topSort(long) == Right(list(range(20000)))  #523 (line in Coconut source)
    assert len(Alg.reachable(long, 0)) == 20000  #524 (line in Coconut source)
    assert AM.vertexCount(Alg.scc(long)) == 20000  #525 (line in Coconut source)



def test_expressions():  #528 (line in Coconut source)
    x, y = G.vertex(1) + 2, G.path([1, 2, 3])  #529 (line in Coconut source)
    assert show(x) == "Overlay (Vertex 1) (Vertex 2)"  #530 (line in Coconut source)
    assert G.isSameAs(x + y, x + y)  #531 (line in Coconut source)
    assert not G.isSameAs(x, x + G.empty)  #532 (line in Coconut source)
    assert not G.isSameAs(G.vertex(1) + 2, G.vertex(2) + 1)  #533 (line in Coconut source)
    assert [G.size(g) for g in (G.empty, x, x * y)] == [1, 2, 2 + G.size(y)]  #534 (line in Coconut source)
    assert failures(G, [  #535 (line in Coconut source)
        lambda g, s: g.size(s.x + s.y) == g.size(s.x * s.y) == g.size(s.x) + g.size(  #536 (line in Coconut source)
            s.y  #537 (line in Coconut source)
        ) >= g.vertexCount(s.x + s.y),  #538 (line in Coconut source)
        lambda g, s: g.size(g.compose(s.x, s.y)) <= g.edgeCount(s.x) + g.edgeCount(s.y) + 1,  #539 (line in Coconut source)
        lambda g, s: g.simplify(s.x) == s.x and g.size(g.simplify(s.x)) <= g.size(s.x),  #540 (line in Coconut source)
        lambda g, s: g.size(g.removeEdge(s.a, s.b, s.x)) <= 3 * g.size(s.x),  #541 (line in Coconut source)
        lambda g, s: g.splitVertex(s.a, [], s.x) == g.removeVertex(s.a, s.x),  #542 (line in Coconut source)
        lambda g, s: g.splitVertex(s.a, [s.a,], s.x) == s.x,  #543 (line in Coconut source)
        lambda g, s: g.splitVertex(s.a, [s.b,], s.x) == g.replaceVertex(s.a, s.b, s.x),  #544 (line in Coconut source)
        lambda g, s: g.foldg(  #545 (line in Coconut source)
            g.empty, g.vertex, g.overlay, flip(g.connect), s.x  #546 (line in Coconut source)
        ) == g.transpose(s.x),  #547 (line in Coconut source)
        lambda g, s: bind(s.x, g.vertex) == s.x,  #548 (line in Coconut source)
        lambda g, s: bind(g.edge(s.a, s.b), lambda v: g.star(v, s.xs)) == g.star(  #549 (line in Coconut source)
            s.a, s.xs  #550 (line in Coconut source)
        ) * g.star(s.b, s.xs),  #551 (line in Coconut source)
        lambda g, s: bind(bind(s.x, lambda v: g.edge(v, s.a)), lambda v: g.vertex(v) + s.b)  #552 (line in Coconut source)
        == bind(s.x, lambda w: bind(g.edge(w, s.a), lambda v: g.vertex(v) + s.b)),  #553 (line in Coconut source)
        lambda g, s: g.mesh(s.xs, s.ys) == g.box(g.path(s.xs), g.path(s.ys)),  #554 (line in Coconut source)
        lambda g, s: g.torus(s.xs, s.ys) == g.box(g.circuit(s.xs), g.circuit(s.ys)),  #555 (line in Coconut source)
        # sparsify keeps what can be reached, with few edges
        lambda g, s: sorted(Alg.reachable(g.toAdjacencyMap(s.x), s.a)) == sorted(  #557 (line in Coconut source)
            (v.x  #558 (line in Coconut source)
            for v in Alg.reachable(g.toAdjacencyMap(g.sparsify(s.x)), Right(s.a))  #559 (line in Coconut source)
            if (isinstance)(v, Right))),  #560 (line in Coconut source)
        lambda g, s: g.vertexCount(g.sparsify(s.x)) <= g.vertexCount(s.x) + g.size(s.x) + 1,  #562 (line in Coconut source)
        lambda g, s: g.edgeCount(g.sparsify(s.x)) <= 3 * g.size(s.x) >= g.size(  #563 (line in Coconut source)
            g.sparsify(s.x))  #564 (line in Coconut source)
        ]) == []  #566 (line in Coconut source)
    assert G.splitVertex(1, [0, 1], 1 * (G.vertex(2) + 3)) == (G.vertex(0) + 1) * (  #567 (line in Coconut source)
        G.vertex(2) + 3)  #568 (line in Coconut source)
    assert G.mesh([1, 2], "ab") == G.edges([  #570 (line in Coconut source)
        ((1, "a"), (1, "b")),  #571 (line in Coconut source)
        ((1, "a"), (2, "a")),  #572 (line in Coconut source)
        ((1, "b"), (2, "b")),  #573 (line in Coconut source)
        ((2, "a"), (2, "b"))])  #574 (line in Coconut source)
    assert G.torus([1, 2], "ab") == G.edges([  #576 (line in Coconut source)
        ((1, "a"), (1, "b")),  #577 (line in Coconut source)
        ((1, "a"), (2, "a")),  #578 (line in Coconut source)
        ((1, "b"), (1, "a")),  #579 (line in Coconut source)
        ((1, "b"), (2, "b")),  #580 (line in Coconut source)
        ((2, "a"), (1, "a")),  #581 (line in Coconut source)
        ((2, "a"), (2, "b")),  #582 (line in Coconut source)
        ((2, "b"), (1, "b")),  #583 (line in Coconut source)
        ((2, "b"), (2, "a"))])  #584 (line in Coconut source)
    assert G.deBruijn(0, "ab") == G.edge((), ())  #586 (line in Coconut source)
    assert G.deBruijn(1, []) == G.empty  #587 (line in Coconut source)
    assert (fmap)("".join, G.deBruijn(2, "01")) == G.edges([  #588 (line in Coconut source)
        ("00", "00"),  #589 (line in Coconut source)
        ("00", "01"),  #590 (line in Coconut source)
        ("01", "10"),  #591 (line in Coconut source)
        ("01", "11"),  #592 (line in Coconut source)
        ("10", "00"),  #593 (line in Coconut source)
        ("10", "01"),  #594 (line in Coconut source)
        ("11", "10"),  #595 (line in Coconut source)
        ("11", "11")])  #596 (line in Coconut source)
    assert G.edgeCount(G.deBruijn(3, "012")) == 81  #598 (line in Coconut source)



def test_context():  #601 (line in Coconut source)
    x = G.edge(1, 2)  #602 (line in Coconut source)
    assert G.context(const(False), x) == nothing  #603 (line in Coconut source)
    assert G.context((_coconut_complex_partial(_coconut.operator.eq, {1: 1}, 2, ())), x) == Just(G.Context([], [2,]))  #604 (line in Coconut source)
    assert G.context((_coconut_complex_partial(_coconut.operator.eq, {1: 2}, 2, ())), x) == Just(G.Context([1,], []))  #605 (line in Coconut source)
    assert G.context(const(True), x) == Just(G.Context([1,], [2,]))  #606 (line in Coconut source)
    assert G.context((_coconut_complex_partial(_coconut.operator.eq, {1: 4}, 2, ())), 3 * G.vertex(1) * 4 * 1 * 5) == Just(  #607 (line in Coconut source)
        G.Context([3, 1], [1, 5]))  #608 (line in Coconut source)
    assert G.buildg(lambda e, v, o, c: o(c(v(1), v(2)), e)) == x  #610 (line in Coconut source)



def test_sparsify_kl():  #613 (line in Coconut source)
    r = random.Random(1)  #614 (line in Coconut source)
    for_each = [r.randint(1, 9) for _ in range(20)]  #615 (line in Coconut source)

    def same(n: int) -> bool:  #617 (line in Coconut source)
        r = random.Random(n)  #618 (line in Coconut source)
        es = [(r.randint(1, n), r.randint(1, n)) for _ in range(r.randint(0, 12))]  #619 (line in Coconut source)
        x = G.vertices(range(1, n + 1)) + G.edges(es)  #620 (line in Coconut source)
        sparse = G.sparsifyKL(n, x)  #621 (line in Coconut source)
        return (  #622 (line in Coconut source)
            all(  #623 (line in Coconut source)
                (sorted(TG.reachable(x, v)) == sorted(  #624 (line in Coconut source)
                    (w for w in KL.reachable(sparse, v) if w <= n))  #625 (line in Coconut source)
                for v in range(1, n + 1)))  #627 (line in Coconut source)
            and len(list(KL.edges(sparse))) <= 3 * G.size(x))  #629 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(same, None, lambda: {"int": lambda: int, "bool": lambda: bool})  #617 (line in Coconut source)


    assert all(map(same, for_each))  #632 (line in Coconut source)



def test_nonempty():  #635 (line in Coconut source)
    ns = NonEmpty(1, [2, 3])  #636 (line in Coconut source)
    for_both: T.List[T.Any] = [(NAM, AM, NAM.fromNonEmpty), (NG, G, ident)]  #637 (line in Coconut source)
    both = [([  #638 (line in Coconut source)
        same(n.path1(ns)),  #639 (line in Coconut source)
        same(n.circuit1(ns)),  #640 (line in Coconut source)
        same(n.clique1(ns)),  #641 (line in Coconut source)
        same(n.vertices1(ns)),  #642 (line in Coconut source)
        same(n.biclique1(ns, NonEmpty(4, []))),  #643 (line in Coconut source)
        same(n.edges1(NonEmpty((1, 2), [(2, 3),]))),  #644 (line in Coconut source)
        same(n.overlays1(NonEmpty(n.vertex(1), [n.edge(1, 2),]))),  #645 (line in Coconut source)
        same(n.connects1(NonEmpty(n.vertex(1), [n.vertex(2),]))),  #646 (line in Coconut source)
        same(n.stars1(NonEmpty((1, [2, 3]), [])))], [  #647 (line in Coconut source)
        g.path([1, 2, 3]),  #649 (line in Coconut source)
        g.circuit([1, 2, 3]),  #650 (line in Coconut source)
        g.clique([1, 2, 3]),  #651 (line in Coconut source)
        g.vertices([1, 2, 3]),  #652 (line in Coconut source)
        g.biclique([1, 2, 3], [4,]),  #653 (line in Coconut source)
        g.edges([(1, 2), (2, 3)]),  #654 (line in Coconut source)
        g.edge(1, 2),  #655 (line in Coconut source)
        g.edge(1, 2),  #656 (line in Coconut source)
        g.star(1, [2, 3])  #657 (line in Coconut source)
        ]) for n, g, same in for_both]  #658 (line in Coconut source)
    assert [made for made, _ in both] == [here for _, here in both]  #659 (line in Coconut source)
    assert [  #660 (line in Coconut source)
        n.vertexList1(n.star(3, [2, 1])) == ns  #661 (line in Coconut source)
        and n.toNonEmpty(g.empty) == nothing  #662 (line in Coconut source)
        and n.toNonEmpty(g.vertex(1)) == Just(n.vertex(1))  #663 (line in Coconut source)
        and n.removeVertex1(1, n.vertex(1)) == nothing  #664 (line in Coconut source)
        and n.removeVertex1(1, n.edge(1, 2)) == Just(n.vertex(2))  #665 (line in Coconut source)
        and n.induce1((_coconut_complex_partial(_coconut.operator.lt, {1: 3}, 2, ())), n.path1(ns)) == Just(n.edge(1, 2))  #666 (line in Coconut source)
        and n.induceJust1(n.vertex(nothing)) == nothing  #667 (line in Coconut source)
        and n.induceJust1(n.edge(Just(1), nothing)) == Just(n.vertex(1))  #668 (line in Coconut source)
        for n, g, _ in for_both  #669 (line in Coconut source)
        ] == [True, True]  #670 (line in Coconut source)
    assert show(NAM.path1(ns)) == "edges1 [(1,2),(2,3)]"  #671 (line in Coconut source)
    assert show(NAM.vertices1(ns)) == "vertices1 [1,2,3]"  #672 (line in Coconut source)
    assert NAM.fromNonEmpty(NAM.path1(ns)) == AM.path([1, 2, 3])  #673 (line in Coconut source)
    assert type(NAM.vertex(1) + NAM.vertex(2)) is NAM.AdjacencyMap  #674 (line in Coconut source)
    assert NG.foldg1(ident, (_coconut.operator.add), (_coconut.operator.mul), NG.vertex(2) * 3 + 4) == 10  #675 (line in Coconut source)
    assert NG.overlay1(G.empty, NG.vertex(1)) == NG.vertex(1)  #676 (line in Coconut source)
    assert NG.splitVertex1(1, NonEmpty(5, [6,]), NG.edge(1, 2)) == G.edges(  #677 (line in Coconut source)
        [(5, 2), (6, 2)])  #678 (line in Coconut source)
    assert NG.mesh1(NonEmpty(1, [2,]), NonEmpty("a", [])) == G.edge((1, "a"), (2, "a"))  #680 (line in Coconut source)



def test_relations():  #683 (line in Coconut source)
    x = R.edges([(1, 2), (2, 3)])  #684 (line in Coconut source)
    assert R.domain(x) == {1, 2, 3}  #685 (line in Coconut source)
    assert R.relation(x) == {(1, 2), (2, 3)}  #686 (line in Coconut source)
    assert S.toSymmetric(R.edge(1, 2)) == S.edge(2, 1)  #687 (line in Coconut source)
    assert S.fromSymmetric(S.edge(1, 2)) == R.edges([(1, 2), (2, 1)])  #688 (line in Coconut source)
    assert failures(R, [  #689 (line in Coconut source)
        lambda g, s: S.fromSymmetric(S.toSymmetric(s.x)) == g.symmetricClosure(s.x),  #690 (line in Coconut source)
        lambda g, s: S.vertexCount(S.toSymmetric(s.x)) == g.vertexCount(s.x),  #691 (line in Coconut source)
        lambda g, s: 2 * S.edgeCount(S.toSymmetric(s.x)) >= g.edgeCount(s.x)  #692 (line in Coconut source)
        ]) == []  #693 (line in Coconut source)
    # the laws that each of these relations has as well
    as_reflexive = Reflexive.fromRelation  #695 (line in Coconut source)
    as_transitive = Transitive.fromRelation  #696 (line in Coconut source)
    as_preorder = Preorder.fromRelation  #697 (line in Coconut source)
    assert (  #698 (line in Coconut source)
        as_reflexive(R.vertex(1))  #699 (line in Coconut source)
        == as_reflexive(R.edge(1, 1))  #700 (line in Coconut source)
        != as_reflexive(R.vertex(2)))  #701 (line in Coconut source)
    assert as_transitive(R.path([1, 2, 3])) == as_transitive(R.clique([1, 2, 3]))  #703 (line in Coconut source)
    assert as_transitive(R.vertex(1)) != as_transitive(R.edge(1, 1))  #704 (line in Coconut source)
    assert as_preorder(R.path([1, 2, 3])) == as_preorder(  #705 (line in Coconut source)
        R.reflexiveClosure(R.clique([1, 2, 3])))  #706 (line in Coconut source)
    assert len({as_preorder(R.path([1, 2, 3])), as_preorder(R.clique([1, 2, 3]))}) == 1  #708 (line in Coconut source)
    assert show(as_transitive(R.path([1, 2, 3]))) == "edges [(1,2),(1,3),(2,3)]"  #709 (line in Coconut source)
    assert failures(R, [  #710 (line in Coconut source)
        lambda g, s: as_reflexive(s.x) * as_reflexive(s.y) == as_reflexive(s.x * s.y),  #711 (line in Coconut source)
        lambda g, s: as_transitive(s.x) + as_transitive(s.y) == as_transitive(s.x + s.y),  #712 (line in Coconut source)
        lambda g, s: as_preorder((asTypeOf)(C.path(s.xs), g.empty)) == as_preorder(  #713 (line in Coconut source)
            (asTypeOf)  #714 (line in Coconut source)
        (  #713 (line in Coconut source)
            C.clique(s.xs), g.empty)),  #714 (line in Coconut source)
        lambda g, s: Preorder.toRelation(as_preorder(s.x)) == g.closure(s.x)  #716 (line in Coconut source)
        ]) == []  #717 (line in Coconut source)



def test_undirected():  #720 (line in Coconut source)
    x = U.star(1, [2, 3])  #721 (line in Coconut source)
    assert U.toUndirected(G.edge(1, 2)) == U.edge(2, 1)  #722 (line in Coconut source)
    assert U.fromUndirected(U.edge(1, 2)) == G.edges([(1, 2), (2, 1)])  #723 (line in Coconut source)
    assert U.complement(U.empty) == U.empty  #724 (line in Coconut source)
    assert U.complement(U.edge(1, 1)) == U.edge(1, 1)  #725 (line in Coconut source)
    assert U.complement(U.edge(1, 2)) == U.vertices([1, 2])  #726 (line in Coconut source)
    assert U.complement(x) == U.vertex(1) + U.edge(2, 3)  #727 (line in Coconut source)
    assert U.toRelation(x) == S.star(1, [2, 3])  #728 (line in Coconut source)
    assert failures(U, [  #729 (line in Coconut source)
        lambda g, s: g.complement(g.complement(s.x)) == s.x,  #730 (line in Coconut source)
        lambda g, s: g.toUndirected(g.fromUndirected(s.x)) == s.x,  #731 (line in Coconut source)
        lambda g, s: G.edgeCount(g.fromUndirected(s.x)) <= 2 * g.edgeCount(s.x),  #732 (line in Coconut source)
        lambda g, s: g.foldg(1, const(1), (_coconut.operator.add), (_coconut.operator.add), s.x) == g.size(s.x),  #733 (line in Coconut source)
        lambda g, s: ((fmap)(of_int, s.x)) == U.toUndirected(  #734 (line in Coconut source)
            (fmap)(of_int, s.x.expression))  #735 (line in Coconut source)
        ]) == []  #737 (line in Coconut source)



def test_class():  #740 (line in Coconut source)
    for_any: T.List[T.Any] = [  #741 (line in Coconut source)
        C.empty,  #742 (line in Coconut source)
        C.vertex(1),  #743 (line in Coconut source)
        C.edge(1, 2),  #744 (line in Coconut source)
        C.path([1, 2, 3]),  #745 (line in Coconut source)
        C.clique([1, 2, 3]),  #746 (line in Coconut source)
        C.star(1, [2, 3]),  #747 (line in Coconut source)
        C.overlay(C.vertex(1), C.edge(2, 3)),  #748 (line in Coconut source)
        C.connects([C.vertex(1), C.vertices([2, 3])]),  #749 (line in Coconut source)
        C.circuit([1, 2]),  #750 (line in Coconut source)
        C.tree(Node(1, [Node(2, []),])),  #751 (line in Coconut source)
        C.biclique([1,], [2, 3]),  #752 (line in Coconut source)
        C.overlays([C.vertex(1), C.edges([(2, 1),])])]  #753 (line in Coconut source)
    here = lambda g: [  #755 (line in Coconut source)
        g.empty,  #756 (line in Coconut source)
        g.vertex(1),  #757 (line in Coconut source)
        g.edge(1, 2),  #758 (line in Coconut source)
        g.path([1, 2, 3]),  #759 (line in Coconut source)
        g.clique([1, 2, 3]),  #760 (line in Coconut source)
        g.star(1, [2, 3]),  #761 (line in Coconut source)
        g.vertex(1) + g.edge(2, 3), g.vertex(1) * g.vertices([2, 3]), g.circuit([1, 2]),  #762 (line in Coconut source)
        g.tree(Node(1, [Node(2, []),])), g.biclique([1,], [2, 3]), g.edge(2, 1)]  #763 (line in Coconut source)
    assert (  #765 (line in Coconut source)
        [[(asTypeOf)(x, g.empty) for x in for_any] == here(g) for g in EVERY]  #766 (line in Coconut source)
        == [True,] * len(EVERY))  #767 (line in Coconut source)
    assert C.overlay(AM.vertex(1), C.edge(2, 3)) == AM.vertex(1) + AM.edge(2, 3)  #769 (line in Coconut source)
    assert C.connect(C.vertex(1), G.vertex(2)) == G.edge(1, 2)  #770 (line in Coconut source)
    # graphs in something else are graphs
    assert (asTypeOf)(C.vertex((1, 2)), (AM.empty, G.empty)) == (AM.vertex(1), G.vertex(2))  #772 (line in Coconut source)
    assert C.connect(Just(AM.vertex(1)), C.vertex(2)) == Just(AM.edge(1, 2))  #773 (line in Coconut source)
    assert C.overlay(Just(AM.vertex(1)), nothing) == nothing  #774 (line in Coconut source)
    assert C.overlay(lambda v: AM.vertex(v), C.vertex(2))(1) == AM.vertices([1, 2])  #775 (line in Coconut source)
    assert C.isSubgraphOf(C.vertex(1), AM.edge(1, 2))  #776 (line in Coconut source)



@ordered  #779 (line in Coconut source)
class Todo(_coconut.NamedTuple("Todo", [("priorities", 'T.Mapping[str, int]'), ("graph", 'AM.AdjacencyMap[str]')]), Algebraic):  #780 (line in Coconut source)
    """Algebra.Graph.Example.Todo: a graph of things to do, with priorities."""  #781 (line in Coconut source)

    __slots__ = ()  #780 (line in Coconut source)
    _coconut_is_data = True  #780 (line in Coconut source)
    __match_args__ = ('priorities', 'graph')  #780 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #780 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #780 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #780 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #780 (line in Coconut source)
    def __eq__(self, other):  #780 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #780 (line in Coconut source)
    def __hash__(self):  #780 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #780 (line in Coconut source)
    if not TYPE_CHECKING:  #780 (line in Coconut source)
        priorities: T.Mapping[str, int]  #780 (line in Coconut source)
        graph: AM.AdjacencyMap[str]  #780 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #780 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #780 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #780 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #780 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #780 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (priorities, graph,) = _coconut.data_field_getters(2)  #780 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #780 (line in Coconut source)

    @_coconut_tco  #783 (line in Coconut source)
    def __overlay__(self, other: T.Any) -> Todo:  #783 (line in Coconut source)
        return _coconut_tail_call_of(Todo)(unionWith((_coconut.operator.add), self.priorities, other.priorities), self.graph + other.graph)  #784 (line in Coconut source)


    @_coconut_tco  #786 (line in Coconut source)
    def __connect__(self, other: T.Any) -> Todo:  #786 (line in Coconut source)
        return _coconut_tail_call_of(Todo)(unionWith((_coconut.operator.add), self.priorities, other.priorities), self.graph * other.graph)  #787 (line in Coconut source)


    @staticmethod  #789 (line in Coconut source)
    @_coconut_tco  #790 (line in Coconut source)
    def __vertex__(x: str) -> Todo:  #790 (line in Coconut source)
        return _coconut_tail_call_of(Todo)({x: 0}, AM.vertex(x))  #790 (line in Coconut source)


    @staticmethod  #792 (line in Coconut source)
    @_coconut_tco  #793 (line in Coconut source)
    def __mempty__() -> Todo:  #793 (line in Coconut source)
        return _coconut_tail_call_of(Todo)({}, AM.empty)  #793 (line in Coconut source)


    @_coconut_tco  #795 (line in Coconut source)
    def __orderKey__(self) -> T.Any:  #795 (line in Coconut source)
        return _coconut_tail_call_of(order_of)(self)  #795 (line in Coconut source)


    @_coconut_tco  #797 (line in Coconut source)
    def raised(self, by: int) -> Todo:  #797 (line in Coconut source)
        return _coconut_tail_call_of(self._replace)(  #797 (line in Coconut source)
            priorities={x: p + by for x, p in self.priorities.items()})  #798 (line in Coconut source)


    def close(self, other: Todo) -> Todo:  #801 (line in Coconut source)
        """(~*~): pulls the two together."""  #802 (line in Coconut source)
        return self.raised(-1) * other.raised(1)  #803 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('priorities', 'graph'))  #803 (line in Coconut source)

def order_of(t: Todo) -> T.List[str]:  # type: ignore  #806 (line in Coconut source)
    return [x for _, x in Alg.topSort(AM.gmap(lambda x: (-t.priorities[x], x), t.graph)).x]  # type: ignore  #806 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(order_of)  # type: ignore  #806 (line in Coconut source)


def test_todo():  #811 (line in Coconut source)
    v = Todo.__vertex__  #812 (line in Coconut source)
    shopping = v("presents") + "coat" + v("phone wife").raised(-1) * "scarf"  #813 (line in Coconut source)
    close = v("presents") + "coat" + v("phone wife").close(v("scarf"))  #814 (line in Coconut source)
    trip = lambda todo: todo * "pack" * "travel" + v("scarf") * "coat"  #815 (line in Coconut source)
    expected = ["presents", "phone wife", "scarf", "coat", "pack", "travel"]  #816 (line in Coconut source)
    assert order_of(trip(shopping)) == expected  #817 (line in Coconut source)
    assert order_of(trip(close)) == expected  #818 (line in Coconut source)
    command = "gcc" * (v("-c").close(v("src.c")) + v("-o").close(v("src.o")))  #819 (line in Coconut source)
    assert order_of(command) == ["gcc", "-c", "src.c", "-o", "src.o"]  #820 (line in Coconut source)
    assert order_of(command * "-O2") == ["gcc", "-c", "src.c", "-o", "src.o", "-O2"]  #821 (line in Coconut source)
    assert order_of("gcc" * (v("-c") * "src.c" + v("-o") * "src.o")) == [  #822 (line in Coconut source)
        "gcc", "-c", "-o", "src.c", "src.o"]  #823 (line in Coconut source)



def test_errors():  #827 (line in Coconut source)
    assert (isinstance)(raised(lambda: TG.toAdjacencyMap(1)), TypeError)  #828 (line in Coconut source)
    assert (isinstance)(raised(lambda: AM.vertex(1) + [2,]), TypeError)  #829 (line in Coconut source)
