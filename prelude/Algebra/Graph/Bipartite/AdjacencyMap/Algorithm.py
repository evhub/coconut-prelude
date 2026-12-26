#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x433e76fc

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../../../../prelude-source/Algebra/Graph/Bipartite/AdjacencyMap/Algorithm.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Algebra.Graph.Bipartite.AdjacencyMap.Algorithm (from the algebraic-graphs
package): whether a graph is bipartite, and the largest matching of one that
is, with the smallest set of vertices that all of its edges are at.

    detectParts(AM.edges([(1, 2), (2, 3)]))    # Right: 1 and 3 on the left, 2 on the right
    detectParts(AM.circuit([1, 2, 3])) == Left([1, 2, 3])

    jobs = edges([("Ann", "cook"), ("Bob", "cook"), ("Bob", "clean")])
    maxMatching(jobs) == matching([("Ann", "cook"), ("Bob", "clean")])
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev75', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__))))))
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
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-4])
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



if TYPE_CHECKING:  #13 (line in Coconut source)
    import typing as T  #13 (line in Coconut source)
else:  #13 (line in Coconut source)
    try:  #13 (line in Coconut source)
        T = _coconut.typing  #13 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #13 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #13 (line in Coconut source)

from prelude.base.show import showParen  #15 (line in Coconut source)
from prelude.base.show import showsPrec  #15 (line in Coconut source)
from prelude.base.types import Either  #16 (line in Coconut source)
from prelude.base.types import Left  #16 (line in Coconut source)
from prelude.base.types import Right  #16 (line in Coconut source)
from prelude.Algebra.Graph.AdjacencyMap.Algorithm import _is_new  #17 (line in Coconut source)
from prelude.Algebra.Graph.AdjacencyMap.Algorithm import _unlinked  #17 (line in Coconut source)
from prelude.Algebra.Graph.Bipartite.AdjacencyMap import AdjacencyMap  #18 (line in Coconut source)
from prelude.Algebra.Graph.Bipartite.AdjacencyMap import edgeList  #18 (line in Coconut source)
from prelude.Algebra.Graph.Bipartite.AdjacencyMap import hasEdge  #18 (line in Coconut source)
from prelude.Algebra.Graph.Bipartite.AdjacencyMap import leftVertexList  #18 (line in Coconut source)
from prelude.Algebra.Graph.Bipartite.AdjacencyMap import leftVertexSet  #18 (line in Coconut source)
from prelude.Algebra.Graph.Bipartite.AdjacencyMap import rightVertexSet  #18 (line in Coconut source)
from prelude.Algebra.Graph.Bipartite.AdjacencyMap import toBipartiteWith  #18 (line in Coconut source)
from prelude.Algebra.Graph.Internal import ordered  #27 (line in Coconut source)
import prelude.Algebra.Graph.AdjacencyMap as _AM  #28 (line in Coconut source)


#: type OddCycle a = [a]
_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #32 (line in Coconut source)
if TYPE_CHECKING:  #32 (line in Coconut source)
    OddCycle = _coconut.TypeAliasType("OddCycle", 'T.List[_coconut_typevar_A_0]', type_params=(_coconut_typevar_A_0,))  # type: _coconut.typing.TypeAlias  #32 (line in Coconut source)
else:  #32 (line in Coconut source)
    OddCycle = _coconut_type_alias('OddCycle', 'T.List[_coconut_typevar_A_0]', _coconut.globals(), None, None, (_coconut_typevar_A_0,))  #32 (line in Coconut source)



_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #35 (line in Coconut source)

@_coconut_tco  #41 (line in Coconut source)
def detectParts(g: _AM.AdjacencyMap[_coconut_typevar_A_1]) -> Either[T.List[_coconut_typevar_A_1], AdjacencyMap[_coconut_typevar_A_1, _coconut_typevar_A_1]]:  #35 (line in Coconut source)
    """
    detectParts :: Ord a => AM.AdjacencyMap a -> Either (OddCycle a) (AdjacencyMap a a)
    -- the vertices of a graph (without the directions of its edges) in two
    --  parts, with none of the edges inside one of them, or a cycle of odd
    --  length if there aren't any
    """  #41 (line in Coconut source)
    both = _AM.symmetricClosure(g)  #42 (line in Coconut source)
    on_left: T.Dict[_coconut_typevar_A_1, bool] = {}  #43 (line in Coconut source)

    def step(stack: T.Any) -> _coconut.typing.Optional[(_coconut.typing.Tuple[T.Any, T.Any])]:  #45 (line in Coconut source)
        """Puts a vertex in a part, and gives how it was reached if it's already in the other one."""  #46 (line in Coconut source)
        if not stack:  #47 (line in Coconut source)
            return None  #48 (line in Coconut source)
        (x, left, way), rest = stack  #49 (line in Coconut source)
        if x in on_left:  #50 (line in Coconut source)
            return ((x, way) if on_left[x] != left else (), rest)  #51 (line in Coconut source)
        on_left[x] = left  # NOQA (it's only used here)  #52 (line in Coconut source)
        return ((), reduce(lambda below, y: ((y, not left, (x, way)), below), reversed(sorted(_AM.postSet(x, both))), rest))  # type: ignore  #53 (line in Coconut source)

    # (a vertex that's a root has no way there, and starts a part unless it's been reached already)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(step, None, lambda: {"T": lambda: T, "_coconut": lambda: _coconut})  #45 (line in Coconut source)


    def search(x: _coconut_typevar_A_1) -> T.Any:  #58 (line in Coconut source)
        return (() if x in on_left else next(filter(None, unfold(step, ((x, True, ()), ()))), ()))  #59 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(search, None, lambda: {"_coconut_typevar_A_1": lambda: _coconut_typevar_A_1, "T": lambda: T})  #58 (line in Coconut source)


    wrong = next(filter(None, map(search, _AM.vertexList(both))), ())  #62 (line in Coconut source)
    if not wrong:  #63 (line in Coconut source)
        return _coconut_tail_call_of(Right)(toBipartiteWith(lambda x: Left(x) if on_left[x] else Right(x), both))  #64 (line in Coconut source)
    end, way = wrong  #65 (line in Coconut source)
    return _coconut_tail_call_of(Left)(list(dropwhile((_coconut_complex_partial(_coconut.operator.ne, {1: end}, 2, ())), _unlinked(way))))  #66 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(detectParts)  #35 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #70 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #70 (line in Coconut source)
if TYPE_CHECKING:  #70 (line in Coconut source)
    class _coconut_data_fields_Matching(_coconut.typing.Tuple['frozendict[_coconut_typevar_A_2, _coconut_typevar_B_0]', 'frozendict[_coconut_typevar_B_0, _coconut_typevar_A_2]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_2, _coconut_typevar_B_0]):  #70 (line in Coconut source)
        __match_args__ = ('pairOfLeft', 'pairOfRight')  #70 (line in Coconut source)
        def __new__(cls, pairOfLeft: 'frozendict[_coconut_typevar_A_2, _coconut_typevar_B_0]', pairOfRight: 'frozendict[_coconut_typevar_B_0, _coconut_typevar_A_2]'):  #70 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #70 (line in Coconut source)
        @_coconut.property  #70 (line in Coconut source)
        def pairOfLeft(self) -> 'frozendict[_coconut_typevar_A_2, _coconut_typevar_B_0]':  #70 (line in Coconut source)
            raise _coconut.NotImplementedError()  #70 (line in Coconut source)
        @_coconut.property  #70 (line in Coconut source)
        def pairOfRight(self) -> 'frozendict[_coconut_typevar_B_0, _coconut_typevar_A_2]':  #70 (line in Coconut source)
            raise _coconut.NotImplementedError()  #70 (line in Coconut source)
else:  #70 (line in Coconut source)
    class _coconut_data_fields_Matching(_coconut.NamedTuple("Matching", [("pairOfLeft", 'frozendict[_coconut_typevar_A_2, _coconut_typevar_B_0]'), ("pairOfRight", 'frozendict[_coconut_typevar_B_0, _coconut_typevar_A_2]')]), _coconut.typing.Generic[_coconut_typevar_A_2, _coconut_typevar_B_0]):  #70 (line in Coconut source)
        __slots__ = ()  #70 (line in Coconut source)
@ordered  #69 (line in Coconut source)
class Matching(_coconut_data_fields_Matching[_coconut_typevar_A_2, _coconut_typevar_B_0], _coconut.typing.Generic[_coconut_typevar_A_2, _coconut_typevar_B_0]):  #70 (line in Coconut source)
    """
    data Matching a b = Matching {pairOfLeft :: Map a b, pairOfRight :: Map b a}
    -- edges with no vertex in common
    """  #74 (line in Coconut source)
    __slots__ = ()  #70 (line in Coconut source)
    _coconut_is_data = True  #70 (line in Coconut source)
    __match_args__ = ('pairOfLeft', 'pairOfRight')  #70 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #70 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #70 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #70 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #70 (line in Coconut source)
    def __eq__(self, other):  #70 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #70 (line in Coconut source)
    def __hash__(self):  #70 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #70 (line in Coconut source)
    if not TYPE_CHECKING:  #70 (line in Coconut source)
        pairOfLeft: frozendict[_coconut_typevar_A_2, _coconut_typevar_B_0]  #70 (line in Coconut source)
        pairOfRight: frozendict[_coconut_typevar_B_0, _coconut_typevar_A_2]  #70 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #70 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #70 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #70 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #70 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #70 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (pairOfLeft, pairOfRight,) = _coconut.data_field_getters(2)  #70 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #70 (line in Coconut source)

    def __orderKey__(self) -> T.Any:  # type: ignore  #75 (line in Coconut source)
        return sorted(self.pairOfLeft.items())  # type: ignore  #75 (line in Coconut source)


    @_coconut_tco  #77 (line in Coconut source)
    def __showsPrec__(self, d: int) -> (_coconut.typing.Callable[[str], str]):  #77 (line in Coconut source)
        return _coconut_tail_call_of(showParen)(d > 10, lambda s: "matching " + showsPrec(11, self.__orderKey__())(s))  #78 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('pairOfLeft', 'pairOfRight'))  #78 (line in Coconut source)

_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #81 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #81 (line in Coconut source)

def matching(pairs: _coconut.typing.Iterable[(_coconut.typing.Tuple[_coconut_typevar_A_3, _coconut_typevar_B_1])]) -> Matching[_coconut_typevar_A_3, _coconut_typevar_B_1]:  #81 (line in Coconut source)
    """matching :: (Ord a, Ord b) => [(a, b)] -> Matching a b -- where a later pair replaces those that share a vertex"""  #82 (line in Coconut source)
    return reduce(_with_pair, pairs, Matching(_coconut_frozendict(), _coconut_frozendict()))  #83 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(matching)  #81 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #86 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #86 (line in Coconut source)

@_coconut_tco  #87 (line in Coconut source)
def _with_pair(m: Matching[_coconut_typevar_A_4, _coconut_typevar_B_2], pair: (_coconut.typing.Tuple[_coconut_typevar_A_4, _coconut_typevar_B_2])) -> Matching[_coconut_typevar_A_4, _coconut_typevar_B_2]:  #86 (line in Coconut source)
    x, y = pair  #87 (line in Coconut source)
    lefts = {a: b for a, b in m.pairOfLeft.items() if a != x and b != y} | {x: y}  #88 (line in Coconut source)
    return _coconut_tail_call_of(Matching)(frozendict(lefts), frozendict({b: a for a, b in lefts.items()}))  #89 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_pair)  #86 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #92 (line in Coconut source)
_coconut_typevar_B_3 = _coconut.typing.TypeVar("_coconut_typevar_B_3", infer_variance=True)  #92 (line in Coconut source)

def isMatchingOf(m: Matching[_coconut_typevar_A_5, _coconut_typevar_B_3], g: AdjacencyMap[_coconut_typevar_A_5, _coconut_typevar_B_3]) -> bool:  #92 (line in Coconut source)
    """isMatchingOf :: (Ord a, Ord b) => Matching a b -> AdjacencyMap a b -> Bool"""  #93 (line in Coconut source)
    return consistentMatching(m) and all((hasEdge(x, y, g) for x, y in m.pairOfLeft.items()))  #94 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isMatchingOf)  #92 (line in Coconut source)


def matchingSize(m: Matching[T.Any, T.Any]) -> int:  #97 (line in Coconut source)
    """matchingSize :: Matching a b -> Int"""  #98 (line in Coconut source)
    return len(m.pairOfLeft)  #99 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(matchingSize)  #97 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #102 (line in Coconut source)
_coconut_typevar_B_4 = _coconut.typing.TypeVar("_coconut_typevar_B_4", infer_variance=True)  #102 (line in Coconut source)

@_coconut_tco  #103 (line in Coconut source)
def maxMatching(g: AdjacencyMap[_coconut_typevar_A_6, _coconut_typevar_B_4]) -> Matching[_coconut_typevar_A_6, _coconut_typevar_B_4]:  #102 (line in Coconut source)
    """maxMatching :: (Ord a, Ord b) => AdjacencyMap a b -> Matching a b -- one of the largest"""  #103 (line in Coconut source)
    return _coconut_tail_call_of(_improved)(g, Matching(_coconut_frozendict(), _coconut_frozendict()))  #104 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(maxMatching)  #102 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #107 (line in Coconut source)
_coconut_typevar_B_5 = _coconut.typing.TypeVar("_coconut_typevar_B_5", infer_variance=True)  #107 (line in Coconut source)

@_coconut_tco  #108 (line in Coconut source)
def _improved(g: AdjacencyMap[_coconut_typevar_A_7, _coconut_typevar_B_5], m: Matching[_coconut_typevar_A_7, _coconut_typevar_B_5]) -> Matching[_coconut_typevar_A_7, _coconut_typevar_B_5]:  #107 (line in Coconut source)
    """Adds pairs to a matching until it's as large as it can be."""  #108 (line in Coconut source)
    # which left vertex each right one was reached from, and which unmatched one each left one was
    reached_from: T.Dict[_coconut_typevar_B_5, _coconut_typevar_A_7] = {}  #110 (line in Coconut source)
    root = {x: x for x in leftVertexList(g) if x not in m.pairOfLeft}  #111 (line in Coconut source)
    # an unmatched right vertex that was reached from each unmatched left one
    ends: T.Dict[_coconut_typevar_A_7, _coconut_typevar_B_5] = {}  #113 (line in Coconut source)

    def reach(x: _coconut_typevar_A_7, y: _coconut_typevar_B_5) -> T.List[_coconut_typevar_A_7]:  #115 (line in Coconut source)
        reached_from[y] = x  # NOQA (these only last for one search)  #116 (line in Coconut source)
        if y in m.pairOfRight:  #117 (line in Coconut source)
            following = m.pairOfRight[y]  #118 (line in Coconut source)
            root[following] = root[x]  # NOQA  #119 (line in Coconut source)
            return [following,]  #120 (line in Coconut source)
        ends.setdefault(root[x], y)  # NOQA  #121 (line in Coconut source)
        return []  #122 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(reach, None, lambda: {"_coconut_typevar_A_7": lambda: _coconut_typevar_A_7, "_coconut_typevar_B_5": lambda: _coconut_typevar_B_5, "T": lambda: T})  #115 (line in Coconut source)


    def spread(xs: T.List[_coconut_typevar_A_7]) -> T.List[_coconut_typevar_A_7]:  #124 (line in Coconut source)
        return [z for x in xs for y in sorted(g.leftAdjacencyMap[x]) if y not in reached_from for z in reach(x, y)]  # type: ignore  #125 (line in Coconut source)

    # (the searches from each of them don't share any vertices, so all of the ways that are found can be used at once)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(spread, None, lambda: {"T": lambda: T, "_coconut_typevar_A_7": lambda: _coconut_typevar_A_7})  #124 (line in Coconut source)


    consume(takewhile(bool, iterate(spread, list(root))))  #128 (line in Coconut source)
    if not ends:  #129 (line in Coconut source)
        return m  #130 (line in Coconut source)

    @_coconut_tco  #132 (line in Coconut source)
    def way_to(end: _coconut_typevar_B_5) -> _coconut.typing.Iterable[(_coconut.typing.Tuple[_coconut_typevar_A_7, _coconut_typevar_B_5])]:  #132 (line in Coconut source)
        return _coconut_tail_call_of(unfold)(  #133 (line in Coconut source)
            lambda y: None if y is None else (  #134 (line in Coconut source)
                (reached_from[y], y), m.pairOfLeft.get(reached_from[y])),  #135 (line in Coconut source)
            end)  #137 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(way_to, None, lambda: {"_coconut_typevar_B_5": lambda: _coconut_typevar_B_5, "_coconut": lambda: _coconut, "_coconut_typevar_A_7": lambda: _coconut_typevar_A_7})  #132 (line in Coconut source)


    pairs = m.pairOfLeft | dict(flatten(map(way_to, ends.values())))  #140 (line in Coconut source)
    return _coconut_tail_call_of(_improved)(  #141 (line in Coconut source)
        g, Matching(frozendict(pairs), frozendict({y: x for x, y in pairs.items()})))  #142 (line in Coconut source)


#: type VertexCover a b = (Set a, Set b)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_improved)  #107 (line in Coconut source)


_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #147 (line in Coconut source)
_coconut_typevar_B_6 = _coconut.typing.TypeVar("_coconut_typevar_B_6", infer_variance=True)  #147 (line in Coconut source)
if TYPE_CHECKING:  #147 (line in Coconut source)
    VertexCover = _coconut.TypeAliasType("VertexCover", '(_coconut.typing.Tuple[T.FrozenSet[_coconut_typevar_A_8], T.FrozenSet[_coconut_typevar_B_6]])', type_params=(_coconut_typevar_A_8, _coconut_typevar_B_6,))  # type: _coconut.typing.TypeAlias  #147 (line in Coconut source)
else:  #147 (line in Coconut source)
    VertexCover = _coconut_type_alias('VertexCover', '(_coconut.typing.Tuple[T.FrozenSet[_coconut_typevar_A_8], T.FrozenSet[_coconut_typevar_B_6]])', _coconut.globals(), None, None, (_coconut_typevar_A_8, _coconut_typevar_B_6,))  #147 (line in Coconut source)


#: type IndependentSet a b = (Set a, Set b)
_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #150 (line in Coconut source)
_coconut_typevar_B_7 = _coconut.typing.TypeVar("_coconut_typevar_B_7", infer_variance=True)  #150 (line in Coconut source)
if TYPE_CHECKING:  #150 (line in Coconut source)
    IndependentSet = _coconut.TypeAliasType("IndependentSet", '(_coconut.typing.Tuple[T.FrozenSet[_coconut_typevar_A_9], T.FrozenSet[_coconut_typevar_B_7]])', type_params=(_coconut_typevar_A_9, _coconut_typevar_B_7,))  # type: _coconut.typing.TypeAlias  #150 (line in Coconut source)
else:  #150 (line in Coconut source)
    IndependentSet = _coconut_type_alias('IndependentSet', '(_coconut.typing.Tuple[T.FrozenSet[_coconut_typevar_A_9], T.FrozenSet[_coconut_typevar_B_7]])', _coconut.globals(), None, None, (_coconut_typevar_A_9, _coconut_typevar_B_7,))  #150 (line in Coconut source)



_coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", infer_variance=True)  #153 (line in Coconut source)
_coconut_typevar_B_8 = _coconut.typing.TypeVar("_coconut_typevar_B_8", infer_variance=True)  #153 (line in Coconut source)

def isVertexCoverOf(  #153 (line in Coconut source)
    cover: (_coconut.typing.Tuple[T.AbstractSet[_coconut_typevar_A_10], T.AbstractSet[_coconut_typevar_B_8]]),  #154 (line in Coconut source)
    g: AdjacencyMap[_coconut_typevar_A_10, _coconut_typevar_B_8]  #155 (line in Coconut source)
    ) -> bool:  #156 (line in Coconut source)
    """isVertexCoverOf :: (Ord a, Ord b) => (Set a, Set b) -> AdjacencyMap a b -> Bool -- whether every edge is at one of these"""  #157 (line in Coconut source)
    xs, ys = cover  #158 (line in Coconut source)
    return (  #159 (line in Coconut source)
        xs <= leftVertexSet(g)  #160 (line in Coconut source)
        and ys <= rightVertexSet(g)  #161 (line in Coconut source)
        and all((x in xs or y in ys for x, y in edgeList(g))))  #162 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isVertexCoverOf)  #153 (line in Coconut source)


def vertexCoverSize(cover: (_coconut.typing.Tuple[T.AbstractSet[T.Any], T.AbstractSet[T.Any]])) -> int:  #166 (line in Coconut source)
    """vertexCoverSize :: VertexCover a b -> Int"""  #167 (line in Coconut source)
    return sum(map(len, cover))  #168 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(vertexCoverSize)  #166 (line in Coconut source)


_coconut_typevar_A_11 = _coconut.typing.TypeVar("_coconut_typevar_A_11", infer_variance=True)  #171 (line in Coconut source)
_coconut_typevar_B_9 = _coconut.typing.TypeVar("_coconut_typevar_B_9", infer_variance=True)  #171 (line in Coconut source)

def minVertexCover(g: AdjacencyMap[_coconut_typevar_A_11, _coconut_typevar_B_9]) -> (_coconut.typing.Tuple[T.FrozenSet[_coconut_typevar_A_11], T.FrozenSet[_coconut_typevar_B_9]]):  #171 (line in Coconut source)
    """minVertexCover :: (Ord a, Ord b) => AdjacencyMap a b -> VertexCover a b -- as large as maxMatching"""  #172 (line in Coconut source)
    return augmentingPath(maxMatching(g), g).x  # type: ignore  #173 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(minVertexCover)  #171 (line in Coconut source)


_coconut_typevar_A_12 = _coconut.typing.TypeVar("_coconut_typevar_A_12", infer_variance=True)  #176 (line in Coconut source)
_coconut_typevar_B_10 = _coconut.typing.TypeVar("_coconut_typevar_B_10", infer_variance=True)  #176 (line in Coconut source)

def isIndependentSetOf(  #176 (line in Coconut source)
    chosen: (_coconut.typing.Tuple[T.AbstractSet[_coconut_typevar_A_12], T.AbstractSet[_coconut_typevar_B_10]]),  #177 (line in Coconut source)
    g: AdjacencyMap[_coconut_typevar_A_12, _coconut_typevar_B_10]  #178 (line in Coconut source)
    ) -> bool:  #179 (line in Coconut source)
    """isIndependentSetOf :: (Ord a, Ord b) => (Set a, Set b) -> AdjacencyMap a b -> Bool -- whether there's no edge between these"""  #180 (line in Coconut source)
    xs, ys = chosen  #181 (line in Coconut source)
    return (  #182 (line in Coconut source)
        xs <= leftVertexSet(g)  #183 (line in Coconut source)
        and ys <= rightVertexSet(g)  #184 (line in Coconut source)
        and not any((x in xs and y in ys for x, y in edgeList(g))))  #185 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isIndependentSetOf)  #176 (line in Coconut source)


def independentSetSize(chosen: (_coconut.typing.Tuple[T.AbstractSet[T.Any], T.AbstractSet[T.Any]])) -> int:  #189 (line in Coconut source)
    """independentSetSize :: IndependentSet a b -> Int"""  #190 (line in Coconut source)
    return sum(map(len, chosen))  #191 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(independentSetSize)  #189 (line in Coconut source)


_coconut_typevar_A_13 = _coconut.typing.TypeVar("_coconut_typevar_A_13", infer_variance=True)  #194 (line in Coconut source)
_coconut_typevar_B_11 = _coconut.typing.TypeVar("_coconut_typevar_B_11", infer_variance=True)  #194 (line in Coconut source)

def maxIndependentSet(g: AdjacencyMap[_coconut_typevar_A_13, _coconut_typevar_B_11]) -> (_coconut.typing.Tuple[T.FrozenSet[_coconut_typevar_A_13], T.FrozenSet[_coconut_typevar_B_11]]):  #194 (line in Coconut source)
    """maxIndependentSet :: (Ord a, Ord b) => AdjacencyMap a b -> IndependentSet a b"""  #195 (line in Coconut source)
    xs, ys = minVertexCover(g)  #196 (line in Coconut source)
    return (leftVertexSet(g) - xs, rightVertexSet(g) - ys)  #197 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(maxIndependentSet)  #194 (line in Coconut source)


_coconut_typevar_A_14 = _coconut.typing.TypeVar("_coconut_typevar_A_14", infer_variance=True)  #200 (line in Coconut source)
_coconut_typevar_B_12 = _coconut.typing.TypeVar("_coconut_typevar_B_12", infer_variance=True)  #200 (line in Coconut source)

@_coconut_tco  #209 (line in Coconut source)
def augmentingPath(  #200 (line in Coconut source)
    m: Matching[_coconut_typevar_A_14, _coconut_typevar_B_12],  #201 (line in Coconut source)
    g: AdjacencyMap[_coconut_typevar_A_14, _coconut_typevar_B_12]  #202 (line in Coconut source)
    ) -> Either[(_coconut.typing.Tuple[T.FrozenSet[_coconut_typevar_A_14], T.FrozenSet[_coconut_typevar_B_12]]), T.List[_coconut.typing.Union[_coconut_typevar_A_14, _coconut_typevar_B_12]]]:  #203 (line in Coconut source)
    """
    augmentingPath :: (Ord a, Ord b) => Matching a b -> AdjacencyMap a b -> Either (VertexCover a b) (List a b)
    -- a path from an unmatched vertex to another, of edges that are and
    --  aren't in the matching by turns, so there's a larger one; or, if
    --  there's none, a vertex cover of the same size, which proves it
    """  #209 (line in Coconut source)
    seen_left: T.Set[_coconut_typevar_A_14] = set()  #210 (line in Coconut source)
    seen_right: T.Set[_coconut_typevar_B_12] = set()  #211 (line in Coconut source)

    def visit(x: _coconut_typevar_A_14, way: T.Any, rest: T.Any) -> T.Any:  #213 (line in Coconut source)
        """Goes on to everything next to a left vertex."""  #214 (line in Coconut source)
        if not _is_new(seen_left, x):  #215 (line in Coconut source)
            return rest  #216 (line in Coconut source)
        return reduce(lambda below, y: ((y, (y, (x, way))), below), reversed(sorted(g.leftAdjacencyMap[x])), rest)  # type: ignore  #217 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(visit, None, lambda: {"_coconut_typevar_A_14": lambda: _coconut_typevar_A_14, "T": lambda: T})  #213 (line in Coconut source)


    def step(stack: T.Any) -> _coconut.typing.Optional[(_coconut.typing.Tuple[T.Any, T.Any])]:  #221 (line in Coconut source)
        if not stack:  #222 (line in Coconut source)
            return None  #223 (line in Coconut source)
        (y, way), rest = stack  #224 (line in Coconut source)
        _is_new(seen_right, y)  #225 (line in Coconut source)
        if y not in m.pairOfRight:  #226 (line in Coconut source)
            return (way, rest)  #227 (line in Coconut source)
        return ((), visit(m.pairOfRight[y], way, rest))  #228 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(step, None, lambda: {"T": lambda: T, "_coconut": lambda: _coconut})  #221 (line in Coconut source)


    def search(x: _coconut_typevar_A_14) -> T.Any:  #230 (line in Coconut source)
        return next(filter(None, unfold(step, visit(x, (), ()))), ())  #230 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(search, None, lambda: {"_coconut_typevar_A_14": lambda: _coconut_typevar_A_14, "T": lambda: T})  #230 (line in Coconut source)


    found = next(  #232 (line in Coconut source)
        filter(  #233 (line in Coconut source)
            None, map(search, (x for x in leftVertexList(g) if x not in m.pairOfLeft))), ())  #234 (line in Coconut source)
    if found:  #240 (line in Coconut source)
        return _coconut_tail_call_of(Right)(_unlinked(found))  #239 (line in Coconut source)
    return _coconut_tail_call_of(Left)((leftVertexSet(g) - seen_left, frozenset(seen_right)))  #241 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(augmentingPath)  #200 (line in Coconut source)


def consistentMatching(m: Matching[T.Any, T.Any]) -> bool:  #245 (line in Coconut source)
    """consistentMatching :: (Ord a, Ord b) => Matching a b -> Bool -- whether both maps have the same pairs"""  #246 (line in Coconut source)
    return m.pairOfLeft == {x: y for y, x in m.pairOfRight.items()}  #247 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(consistentMatching)  #245 (line in Coconut source)


__all__ = [  #250 (line in Coconut source)
    "detectParts",  #251 (line in Coconut source)
    "Matching",  #252 (line in Coconut source)
    "matching",  #253 (line in Coconut source)
    "isMatchingOf",  #254 (line in Coconut source)
    "matchingSize",  #255 (line in Coconut source)
    "maxMatching",  #256 (line in Coconut source)
    "isVertexCoverOf",  #257 (line in Coconut source)
    "vertexCoverSize",  #258 (line in Coconut source)
    "minVertexCover",  #259 (line in Coconut source)
    "isIndependentSetOf",  #260 (line in Coconut source)
    "independentSetSize",  #261 (line in Coconut source)
    "maxIndependentSet",  #262 (line in Coconut source)
    "augmentingPath",  #263 (line in Coconut source)
    "consistentMatching",  #264 (line in Coconut source)
    "OddCycle",  #265 (line in Coconut source)
    "VertexCover",  #266 (line in Coconut source)
    "IndependentSet"]  #267 (line in Coconut source)
