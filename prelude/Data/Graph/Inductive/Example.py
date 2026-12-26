#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xbfa76c00

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../../../prelude-source/Data/Graph/Inductive/Example.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Graph.Inductive.Example: example graphs, and functions that make regular
ones. The names of the larger ones are from the pages of the books that
they're in: clr for Cormen, Leiserson, and Rivest's Introduction to
Algorithms, and kin for Kingston's Algorithms and Data Structures.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev75', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__)))))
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
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-3])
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



if TYPE_CHECKING:  #8 (line in Coconut source)
    import typing as T  #8 (line in Coconut source)
else:  #8 (line in Coconut source)
    try:  #8 (line in Coconut source)
        T = _coconut.typing  #8 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #8 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #8 (line in Coconut source)

from prelude.base.enum import enumFrom  #10 (line in Coconut source)
from prelude.base.types import Unit  #11 (line in Coconut source)
from prelude.Data.Graph.Inductive.Graph import Edge  #12 (line in Coconut source)
from prelude.Data.Graph.Inductive.Graph import Gr  #12 (line in Coconut source)
from prelude.Data.Graph.Inductive.Graph import LNode  #12 (line in Coconut source)
from prelude.Data.Graph.Inductive.Graph import UEdge  #12 (line in Coconut source)
from prelude.Data.Graph.Inductive.Graph import UNode  #12 (line in Coconut source)
from prelude.Data.Graph.Inductive.Graph import buildGr  #12 (line in Coconut source)
from prelude.Data.Graph.Inductive.Graph import mkGraph  #12 (line in Coconut source)
from prelude.Data.Graph.Inductive.Graph import mkUGraph  #12 (line in Coconut source)


def genUNodes(n: int) -> T.List[UNode]:  #24 (line in Coconut source)
    """
    genUNodes :: Int -> [UNode]
    """  #27 (line in Coconut source)
    return [(v, ()) for v in range(1, n + 1)]  #28 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(genUNodes)  #24 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #31 (line in Coconut source)

def genLNodes(x: _coconut_typevar_A_0, n: int) -> T.List[LNode[_coconut_typevar_A_0]]:  #31 (line in Coconut source)
    """
    genLNodes :: Enum a => a -> Int -> [LNode a]
    -- n nodes labeled with x and what follows it
    """  #35 (line in Coconut source)
    return (list)(_coconut_iter_getitem(enumerate(enumFrom(x), 1), _coconut.slice(None, n)))  #36 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(genLNodes)  #31 (line in Coconut source)


def labUEdges(es: _coconut.typing.Iterable[Edge]) -> T.List[UEdge]:  #39 (line in Coconut source)
    """
    labUEdges :: [Edge] -> [UEdge]
    """  #42 (line in Coconut source)
    return [(v, w, ()) for v, w in es]  #43 (line in Coconut source)


#: noEdges :: [UEdge]
if not TYPE_CHECKING: _coconut_lazy_annotate_def(labUEdges)  #39 (line in Coconut source)


noEdges: T.List[UEdge] = []  #47 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #47 (line in Coconut source)

a: Gr[str, Unit] = mkGraph([(1, "a"),], noEdges)  #49 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #49 (line in Coconut source)
b: Gr[str, Unit] = mkGraph(enumerate("ab", 1), noEdges)  #50 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #50 (line in Coconut source)
c: Gr[str, Unit] = mkGraph(enumerate("abc", 1), noEdges)  #51 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #51 (line in Coconut source)
e: Gr[str, Unit] = mkGraph(enumerate("ab", 1), labUEdges([(1, 2),]))  #52 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #52 (line in Coconut source)
e3: Gr[Unit, str] = mkGraph(genUNodes(2), [(1, 2, "a"), (1, 2, "b"), (1, 2, "a")])  #53 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #53 (line in Coconut source)
loop: Gr[str, Unit] = mkGraph([(1, "a"),], labUEdges([(1, 1),]))  #54 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #54 (line in Coconut source)
ab: Gr[str, Unit] = mkGraph(enumerate("ab", 1), labUEdges([(1, 2), (2, 1)]))  #55 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #55 (line in Coconut source)
abb: Gr[str, Unit] = mkGraph(enumerate("ab", 1), labUEdges([(2, 2),]))  #56 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #56 (line in Coconut source)
cyc3: Gr[str, str] = buildGr([  #57 (line in Coconut source)
    ([("ca", 3),], 1, "a", [("ab", 2),]),  #58 (line in Coconut source)
    ([], 2, "b", [("bc", 3),]),  #59 (line in Coconut source)
    ([], 3, "c", [])])  #60 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #57 (line in Coconut source)
dag3: Gr[str, Unit] = mkGraph(enumerate("abc", 1), labUEdges([(1, 3),]))  #62 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #62 (line in Coconut source)
dag4: Gr[int, Unit] = mkGraph(  #63 (line in Coconut source)
    genLNodes(1, 4), labUEdges([(1, 2), (1, 4), (2, 3), (2, 4), (4, 3)]))  #64 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #63 (line in Coconut source)
d1: Gr[int, int] = mkGraph(genLNodes(1, 2), [(1, 2, 1),])  #66 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #66 (line in Coconut source)
d3: Gr[int, int] = mkGraph(genLNodes(1, 3), [(1, 2, 1), (1, 3, 4), (2, 3, 2)])  #67 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #67 (line in Coconut source)
g3: Gr[str, str] = buildGr([  #68 (line in Coconut source)
    ([("left", 2), ("up", 3)], 1, "a", [("right", 2),]),  #69 (line in Coconut source)
    ([], 2, "b", [("down", 3),]),  #70 (line in Coconut source)
    ([], 3, "c", [])])  #71 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #68 (line in Coconut source)
g3b: Gr[str, str] = buildGr([  #73 (line in Coconut source)
    ([("down", 2),], 3, "c", [("up", 1),]),  #74 (line in Coconut source)
    ([("right", 1),], 2, "b", [("left", 1),]),  #75 (line in Coconut source)
    ([], 1, "a", [])])  #76 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #73 (line in Coconut source)


@_coconut_tco  #80 (line in Coconut source)
def ucycle(n: int) -> Gr[Unit, Unit]:  #80 (line in Coconut source)
    """
    ucycle :: Graph gr => Int -> gr () ()
    -- a cycle of n nodes
    """  #84 (line in Coconut source)
    return _coconut_tail_call_of(mkUGraph)(range(1, n + 1), [(v, v % n + 1) for v in range(1, n + 1)])  #85 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ucycle)  #80 (line in Coconut source)


@_coconut_tco  #88 (line in Coconut source)
def star(n: int) -> Gr[Unit, Unit]:  #88 (line in Coconut source)
    """
    star :: Graph gr => Int -> gr () ()
    -- an edge from the first node to each of the others
    """  #92 (line in Coconut source)
    return _coconut_tail_call_of(mkUGraph)(range(1, n + 1), [(1, v) for v in range(2, n + 1)])  #93 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(star)  #88 (line in Coconut source)


clr479: Gr[str, Unit] = mkGraph(  #96 (line in Coconut source)
    genLNodes("u", 6),  #97 (line in Coconut source)
    labUEdges([(1, 2), (1, 4), (2, 5), (3, 5), (3, 6), (4, 2), (5, 4), (6, 6)]))  #98 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #96 (line in Coconut source)
clr486: Gr[str, Unit] = mkGraph(  #100 (line in Coconut source)
    enumerate(  #101 (line in Coconut source)
        ("shorts", "socks", "watch", "pants", "shoes", "shirt", "belt", "tie", "jacket"),  #102 (line in Coconut source)
        1),  #103 (line in Coconut source)
    labUEdges([(1, 4), (1, 5), (2, 5), (4, 5), (4, 7), (6, 7), (6, 8), (7, 9), (8, 9)]))  #105 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #100 (line in Coconut source)
clr489: Gr[str, Unit] = mkGraph(genLNodes("a", 8), labUEdges([  #107 (line in Coconut source)
    (1, 2),  #108 (line in Coconut source)
    (2, 3),  #109 (line in Coconut source)
    (2, 5),  #110 (line in Coconut source)
    (2, 6),  #111 (line in Coconut source)
    (3, 4),  #112 (line in Coconut source)
    (3, 7),  #113 (line in Coconut source)
    (4, 3),  #114 (line in Coconut source)
    (4, 8),  #115 (line in Coconut source)
    (5, 1),  #116 (line in Coconut source)
    (5, 6),  #117 (line in Coconut source)
    (6, 7),  #118 (line in Coconut source)
    (7, 6),  #119 (line in Coconut source)
    (7, 8),  #120 (line in Coconut source)
    (8, 8)]))  #121 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #107 (line in Coconut source)
clr508: Gr[str, int] = mkGraph(genLNodes("a", 9), [  #123 (line in Coconut source)
    (1, 2, 4), (1, 8, 8), (2, 3, 8), (2, 8, 11), (3, 4, 7), (3, 6, 4), (3, 9, 2),  #124 (line in Coconut source)
    (4, 5, 9), (4, 6, 14), (5, 6, 10), (6, 7, 2), (7, 8, 1), (7, 9, 6), (8, 9, 7)])  #125 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #123 (line in Coconut source)
clr528: Gr[str, int] = mkGraph([(1, "s"), (2, "u"), (3, "v"), (4, "x"), (5, "y")], [  #127 (line in Coconut source)
    (1, 2, 10), (1, 4, 5), (2, 3, 1), (2, 4, 2), (3, 5, 4),  #128 (line in Coconut source)
    (4, 2, 3), (4, 3, 9), (4, 5, 2), (5, 1, 7), (5, 3, 6)])  #129 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #127 (line in Coconut source)
clr595: Gr[int, int] = mkGraph(genLNodes(1, 6), [  #131 (line in Coconut source)
    (1, 2, 16), (1, 3, 13), (2, 3, 10), (2, 4, 12), (3, 2, 4),  #132 (line in Coconut source)
    (3, 5, 14), (4, 3, 9), (4, 6, 20), (5, 4, 7), (5, 6, 4)])  #133 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #131 (line in Coconut source)
gr1: Gr[int, int] = mkGraph(genLNodes(1, 10), [  #135 (line in Coconut source)
    (1, 2, 12), (1, 3, 1), (1, 4, 2), (2, 3, 1), (2, 5, 7), (2, 6, 5), (3, 6, 1),  #136 (line in Coconut source)
    (3, 7, 7), (4, 3, 3), (4, 6, 2), (4, 7, 5), (5, 3, 2), (5, 6, 3), (5, 8, 3),  #137 (line in Coconut source)
    (6, 7, 2), (6, 8, 3), (6, 9, 1), (7, 9, 9), (8, 9, 1), (8, 10, 4), (9, 10, 11)])  #138 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #135 (line in Coconut source)
kin248: Gr[int, Unit] = mkGraph(genLNodes(1, 10), labUEdges([  #140 (line in Coconut source)
    (1, 2), (1, 4), (1, 7), (2, 4), (2, 5), (3, 4), (3, 10), (4, 5), (4, 8), (5, 2),  #141 (line in Coconut source)
    (5, 3), (6, 7), (7, 6), (7, 8), (8, 10), (9, 9), (9, 10), (10, 8), (10, 9)]))  #142 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #140 (line in Coconut source)
vor: Gr[str, int] = mkGraph(enumerate(("A", "B", "C", "H1", "H2", "D", "E", "F"), 1), [  #144 (line in Coconut source)
    (1, 4, 3), (2, 3, 3), (2, 4, 3), (4, 2, 4), (4, 6, 2), (5, 2, 5), (5, 3, 6),  #145 (line in Coconut source)
    (5, 7, 5), (5, 8, 6), (6, 5, 3), (6, 7, 2), (7, 8, 3), (8, 7, 3)])  #146 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #144 (line in Coconut source)


__all__ = [  #150 (line in Coconut source)
    "genUNodes",  #151 (line in Coconut source)
    "genLNodes",  #152 (line in Coconut source)
    "labUEdges",  #153 (line in Coconut source)
    "noEdges",  #154 (line in Coconut source)
    "a",  #155 (line in Coconut source)
    "b",  #156 (line in Coconut source)
    "c",  #157 (line in Coconut source)
    "e",  #158 (line in Coconut source)
    "e3",  #159 (line in Coconut source)
    "loop",  #160 (line in Coconut source)
    "ab",  #161 (line in Coconut source)
    "abb",  #162 (line in Coconut source)
    "cyc3",  #163 (line in Coconut source)
    "dag3",  #164 (line in Coconut source)
    "dag4",  #165 (line in Coconut source)
    "d1",  #166 (line in Coconut source)
    "d3",  #167 (line in Coconut source)
    "g3",  #168 (line in Coconut source)
    "g3b",  #169 (line in Coconut source)
    "ucycle",  #170 (line in Coconut source)
    "star",  #171 (line in Coconut source)
    "clr479",  #172 (line in Coconut source)
    "clr486",  #173 (line in Coconut source)
    "clr489",  #174 (line in Coconut source)
    "clr508",  #175 (line in Coconut source)
    "clr528",  #176 (line in Coconut source)
    "clr595",  #177 (line in Coconut source)
    "gr1",  #178 (line in Coconut source)
    "kin248",  #179 (line in Coconut source)
    "vor"]  #180 (line in Coconut source)
