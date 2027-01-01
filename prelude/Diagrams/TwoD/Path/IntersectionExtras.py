#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x1db4ed75

# Compiled with Coconut version 3.4.0-post_dev141
# This file was compiled from ../../../../prelude-source/Diagrams/TwoD/Path/IntersectionExtras.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Diagrams.TwoD.Path.IntersectionExtras (the diagrams-contrib package): where
paths cross each other, as parameters of them, and cutting them there.

    intersectParams(circle(1), hrule(4))
    cutBy(circle(1), hrule(4))      # two halves of a circle
    onSections(explodeIntersections(star), [[lc$(c) for c in colors]])

Functions that end with an underscore take how close two points have to be to
be the same, which is 1e-8 for the others.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev141', '39', True)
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
from __coconut__ import *  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _coconut_unionable, _coconut_except_star, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_iter, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_lazy_list, _coconut_isinstance, _coconut_checkable, _coconut_matched_class, _coconut_self_match_types, _coconut_self_match, _coconut_iterable_types, _coconut_match_take, _coconut_match_rest, _coconut_match_iterators, _coconut_pattern_iterators, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_fields_eq, _coconut_fields_hash, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_chain, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotated, _coconut_lazy_annotated_method, _coconut_lazy_annotated_in, _coconut_lazy_annotate_namespace, _coconut_type_alias, _coconut_star_import, _coconut_header_vars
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

from prelude.base.classes import mconcat  #15 (line in Coconut source)
from prelude.Diagrams.Core.Types import QDiagram  #16 (line in Coconut source)
from prelude.Diagrams.Located import Located  #17 (line in Coconut source)
from prelude.Diagrams.Parametric import section  #18 (line in Coconut source)
from prelude.Diagrams.Path import pathTrails  #19 (line in Coconut source)
from prelude.Diagrams.Path import toPath  #19 (line in Coconut source)
from prelude.Diagrams.Segment import FixedSegment  #20 (line in Coconut source)
from prelude.Diagrams.Trail import fixTrail  #21 (line in Coconut source)
from prelude.Diagrams.Trail import toLocTrail  #21 (line in Coconut source)
from prelude.Diagrams.Trail import Trail  #21 (line in Coconut source)
from prelude.Diagrams.Trail import unfixTrail  #21 (line in Coconut source)
from prelude.Diagrams.TwoD.Path import stroke  #22 (line in Coconut source)
from prelude.Diagrams.TwoD.Segment import segmentSegment  #23 (line in Coconut source)


_eps = 1e-8  #26 (line in Coconut source)


@_coconut_tco  #29 (line in Coconut source)
def intersectParams(  #29 (line in Coconut source)
    x: T.Any,  #30 (line in Coconut source)
    y: T.Any) -> (  #31 (line in Coconut source)
    _coconut.typing.Tuple[T.List[T.List[float]], T.List[T.List[float]]]):  #32 (line in Coconut source)
    """
    intersectParams :: (ToPath t, ToPath s) => t -> s -> ([[n]], [[n]])
    -- where each of the trails of x is crossed by y, and each of y's by x
    """  #36 (line in Coconut source)
    return _coconut_tail_call_of(intersectParams_)(_eps, x, y)  #37 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(intersectParams)  #29 (line in Coconut source)


def intersectParams_(  #40 (line in Coconut source)
    eps: float,  #41 (line in Coconut source)
    x: T.Any,  #42 (line in Coconut source)
    y: T.Any) -> (  #43 (line in Coconut source)
    _coconut.typing.Tuple[T.List[T.List[float]], T.List[T.List[float]]]):  #44 (line in Coconut source)
    """
    intersectParams' :: (ToPath t, ToPath s) => n -> t -> s -> ([[n]], [[n]])
    """  #47 (line in Coconut source)
    there, others = pathTrails(toPath(x)), pathTrails(toPath(y))  #48 (line in Coconut source)
    hits = [[intersectParamsT_(eps, a, b) for b in others] for a in there]  #49 (line in Coconut source)
    return (  #50 (line in Coconut source)
        [[p for ps, _ in row for p in ps] for row in hits],  #51 (line in Coconut source)
        [[p for row in hits for p in row[i][1]] for i in range(len(others))])  #52 (line in Coconut source)


#: intersectParamsP :: Path V2 n -> Path V2 n -> ([[n]], [[n]])
if not TYPE_CHECKING: _coconut_lazy_annotate_def(intersectParams_)  #40 (line in Coconut source)


intersectParamsP = intersectParams  #57 (line in Coconut source)

#: intersectParamsP' :: n -> Path V2 n -> Path V2 n -> ([[n]], [[n]])
intersectParamsP_ = intersectParams_  #60 (line in Coconut source)


@_coconut_tco  #63 (line in Coconut source)
def intersectParamsT(x: T.Any, y: T.Any) -> (_coconut.typing.Tuple[T.List[float], T.List[float]]):  #63 (line in Coconut source)
    """
    intersectParamsT :: Located (Trail V2 n) -> Located (Trail V2 n) -> ([n], [n])
    """  #66 (line in Coconut source)
    return _coconut_tail_call_of(intersectParamsT_)(_eps, x, y)  #67 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(intersectParamsT)  #63 (line in Coconut source)


def intersectParamsT_(eps: float, x: T.Any, y: T.Any) -> (_coconut.typing.Tuple[T.List[float], T.List[float]]):  #70 (line in Coconut source)
    """
    intersectParamsT' :: n -> Located (Trail V2 n) -> Located (Trail V2 n) -> ([n], [n])
    """  #73 (line in Coconut source)
    ps, qs = intersectParamsTS_(eps, x, y)  #74 (line in Coconut source)
    return (_of_trail(ps), _of_trail(qs))  #75 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(intersectParamsT_)  #70 (line in Coconut source)


def _of_trail(segments: T.List[T.List[float]]) -> T.List[float]:  #78 (line in Coconut source)
    return [(i + p) / len(segments) for i, ps in enumerate(segments) for p in ps]  #79 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_of_trail)  #78 (line in Coconut source)


@_coconut_tco  #83 (line in Coconut source)
def intersectParamsTS(  #83 (line in Coconut source)
    x: T.Any,  #84 (line in Coconut source)
    y: T.Any) -> (  #85 (line in Coconut source)
    _coconut.typing.Tuple[T.List[T.List[float]], T.List[T.List[float]]]):  #86 (line in Coconut source)
    """
    intersectParamsTS :: Located (Trail V2 n) -> Located (Trail V2 n) -> ([[n]], [[n]])
    -- for each of the segments of both trails
    """  #90 (line in Coconut source)
    return _coconut_tail_call_of(intersectParamsTS_)(_eps, x, y)  #91 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(intersectParamsTS)  #83 (line in Coconut source)


def intersectParamsTS_(  #94 (line in Coconut source)
    eps: float,  #95 (line in Coconut source)
    x: T.Any,  #96 (line in Coconut source)
    y: T.Any) -> (  #97 (line in Coconut source)
    _coconut.typing.Tuple[T.List[T.List[float]], T.List[T.List[float]]]):  #98 (line in Coconut source)
    """
    intersectParamsTS' :: n -> Located (Trail V2 n) -> Located (Trail V2 n) -> ([[n]], [[n]])
    -- a trail isn't crossed where its own segments meet
    """  #102 (line in Coconut source)
    there, others = fixTrail(toLocTrail(x)), fixTrail(toLocTrail(y))  #103 (line in Coconut source)
    same = there == others  #104 (line in Coconut source)

    def crossed(i: int, j: int) -> T.List[(_coconut.typing.Tuple[float, float])]:  #106 (line in Coconut source)
        if there[i] == others[j]:  #107 (line in Coconut source)
            return []  #108 (line in Coconut source)
        meet = same and abs(i - j) in (1, len(there) - 1)  #109 (line in Coconut source)
        return [  #110 (line in Coconut source)
            (p, q)  #111 (line in Coconut source)
            for p, q, _ in segmentSegment(eps, there[i], others[j])  #112 (line in Coconut source)
            if not (meet and min(p, q) < eps and max(p, q) > 1 - eps)]  #113 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(crossed, None, lambda: {"int": lambda: int, "T": lambda: T, "_coconut": lambda: _coconut, "float": lambda: float})  #106 (line in Coconut source)


    hits = [[crossed(i, j) for j in range(len(others))] for i in range(len(there))]  #116 (line in Coconut source)
    return (  #117 (line in Coconut source)
        [[p for found in row for p, _ in found] for row in hits],  #118 (line in Coconut source)
        [[q for row in hits for _, q in row[j]] for j in range(len(others))])  #119 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(intersectParamsTS_)  #94 (line in Coconut source)


@_coconut_tco  #123 (line in Coconut source)
def cutBy(x: T.Any, y: T.Any) -> T.List[T.List[Located[Trail]]]:  #123 (line in Coconut source)
    """
    cutBy :: (ToPath t, ToPath s) => t -> s -> [[Located (Trail V2 n)]]
    -- the parts of each of the trails of x between where y crosses it
    """  #127 (line in Coconut source)
    return _coconut_tail_call_of(cutBy_)(_eps, x, y)  #128 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cutBy)  #123 (line in Coconut source)


def cutBy_(eps: float, x: T.Any, y: T.Any) -> T.List[T.List[Located[Trail]]]:  #131 (line in Coconut source)
    """
    cutBy' :: (ToPath t, ToPath s) => n -> t -> s -> [[Located (Trail V2 n)]]
    """  #134 (line in Coconut source)
    return [cutTBy_(eps, t, y) for t in pathTrails(toPath(x))]  #135 (line in Coconut source)


#: cutPBy :: Path V2 n -> Path V2 n -> [[Located (Trail V2 n)]]
if not TYPE_CHECKING: _coconut_lazy_annotate_def(cutBy_)  #131 (line in Coconut source)


cutPBy = cutBy  #139 (line in Coconut source)

#: cutPBy' :: n -> Path V2 n -> Path V2 n -> [[Located (Trail V2 n)]]
cutPBy_ = cutBy_  #142 (line in Coconut source)


@_coconut_tco  #145 (line in Coconut source)
def cutTBy(t: T.Any, path: T.Any) -> T.List[Located[Trail]]:  #145 (line in Coconut source)
    """
    cutTBy :: Located (Trail V2 n) -> Path V2 n -> [Located (Trail V2 n)]
    """  #148 (line in Coconut source)
    return _coconut_tail_call_of(cutTBy_)(_eps, t, path)  #149 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cutTBy)  #145 (line in Coconut source)


def cutTBy_(eps: float, t: T.Any, path: T.Any) -> T.List[Located[Trail]]:  #152 (line in Coconut source)
    """
    cutTBy' :: n -> Located (Trail V2 n) -> Path V2 n -> [Located (Trail V2 n)]
    """  #155 (line in Coconut source)
    trail = toLocTrail(t)  #156 (line in Coconut source)
    crossed = sorted(  #157 (line in Coconut source)
        (p  #158 (line in Coconut source)
        for other in pathTrails(toPath(path))  #159 (line in Coconut source)
        for p in intersectParamsT_(eps, trail, other)[0]))  #160 (line in Coconut source)
    inside = [p for p in crossed if eps < p < 1 - eps]  #162 (line in Coconut source)
    places = [  #163 (line in Coconut source)
        p  #164 (line in Coconut source)
        for before, p in windowsof(2, [-1.0, *inside])  #165 (line in Coconut source)
        if p - before >= eps]  #166 (line in Coconut source)
    if not places:  #168 (line in Coconut source)
        return [trail,]  #169 (line in Coconut source)
    parts = [section(trail, p, q) for p, q in windowsof(2, [0.0, *places, 1.0])]  #170 (line in Coconut source)
    first, last = fixTrail(parts[0]), fixTrail(parts[-1])  #171 (line in Coconut source)
    gap = first[0].p0.unP - last[-1].p1.unP  #172 (line in Coconut source)
    # a loop that isn't cut where it starts goes on there:
    return (  #174 (line in Coconut source)
        [unfixTrail([*last, *first]), *parts[1:-1]]  #175 (line in Coconut source)
        if len(inside) == len(crossed) and abs(complex(*gap)) < eps  #176 (line in Coconut source)
        else parts)  #177 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cutTBy_)  #152 (line in Coconut source)


def explodeSegments(path: T.Any) -> T.List[T.List[Located[Trail]]]:  #181 (line in Coconut source)
    """
    explodeSegments :: Path v n -> [[Located (Trail v n)]]
    -- each of the segments of each of its trails
    """  #185 (line in Coconut source)
    return [[unfixTrail([x,]) for x in fixTrail(t)] for t in pathTrails(toPath(path))]  #186 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(explodeSegments)  #181 (line in Coconut source)


@_coconut_tco  #189 (line in Coconut source)
def explodeIntersections(path: T.Any) -> T.List[T.List[Located[Trail]]]:  #189 (line in Coconut source)
    """
    explodeIntersections :: Path V2 n -> [[Located (Trail V2 n)]]
    -- its trails, cut wherever the path crosses itself
    """  #193 (line in Coconut source)
    return _coconut_tail_call_of(explodeIntersections_)(_eps, path)  #194 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(explodeIntersections)  #189 (line in Coconut source)


@_coconut_tco  #197 (line in Coconut source)
def explodeIntersections_(eps: float, path: T.Any) -> T.List[T.List[Located[Trail]]]:  #197 (line in Coconut source)
    """
    explodeIntersections' :: n -> Path V2 n -> [[Located (Trail V2 n)]]
    """  #200 (line in Coconut source)
    return _coconut_tail_call_of(cutBy_)(eps, path, path)  #201 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(explodeIntersections_)  #197 (line in Coconut source)


@_coconut_tco  #204 (line in Coconut source)
def explodeBoth(path: T.Any) -> T.List[T.List[T.List[Located[Trail]]]]:  #204 (line in Coconut source)
    """
    explodeBoth :: Path V2 n -> [[[Located (Trail V2 n)]]]
    -- the parts of each of the segments of each of its trails
    """  #208 (line in Coconut source)
    return _coconut_tail_call_of(explodeBoth_)(_eps, path)  #209 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(explodeBoth)  #204 (line in Coconut source)


def explodeBoth_(eps: float, path: T.Any) -> T.List[T.List[T.List[Located[Trail]]]]:  #212 (line in Coconut source)
    """
    explodeBoth' :: n -> Path V2 n -> [[[Located (Trail V2 n)]]]
    """  #215 (line in Coconut source)
    return [[cutTBy_(eps, x, path) for x in xs] for xs in explodeSegments(path)]  #216 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(explodeBoth_)  #212 (line in Coconut source)


if TYPE_CHECKING:  #219 (line in Coconut source)
    @_coconut_tco  #219 (line in Coconut source)
    def onSections(parts: T.Any, funcs: T.Any) -> QDiagram:  #219 (line in Coconut source)
        """
    onSections :: OnSections ps fs b n => ps -> fs -> QDiagram b V2 n Any
    -- draws each of the parts that the functions above give, with a function
    --  for each (any Iterable, such as a cycle of colors)
    """  #219 (line in Coconut source)

        part = parts  #226 (line in Coconut source)
        func = funcs  #226 (line in Coconut source)
        if callable(func):  #226 (line in Coconut source)
            return T.cast(  #226 (line in Coconut source)
                QDiagram, func(_stroked(part)))  #227 (line in Coconut source)
        return mconcat([onSections(x, f) for x, f in zip(parts, funcs)])  #229 (line in Coconut source)


else:  #219 (line in Coconut source)
    @_coconut_tco  #219 (line in Coconut source)
    @_coconut_match_params('0 parts, funcs', {"parts": 'T.Any', "funcs": 'T.Any', "return": 'QDiagram'})  #219 (line in Coconut source)
    def onSections(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #219 (line in Coconut source)
        """
    onSections :: OnSections ps fs b n => ps -> fs -> QDiagram b V2 n Any
    -- draws each of the parts that the functions above give, with a function
    --  for each (any Iterable, such as a cycle of colors)
    """  #219 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #219 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #219 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #219 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #219 (line in Coconut source)
        if not _coconut_match_check_0:  #226 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #226 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("part" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #226 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("part")  #226 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #226 (line in Coconut source)
                _coconut_match_set_name_part = _coconut_match_temp_0  #226 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_1  #226 (line in Coconut source)
                if not _coconut_match_kwargs:  #226 (line in Coconut source)
                    _coconut_match_check_0 = True  #226 (line in Coconut source)
            if _coconut_match_check_0:  #226 (line in Coconut source)
                part = _coconut_match_set_name_part  #226 (line in Coconut source)
                func = _coconut_match_set_name_func  #226 (line in Coconut source)
                if callable(func):  #226 (line in Coconut source)

                    return T.cast(  #226 (line in Coconut source)
                        QDiagram, func(_stroked(part)))  #227 (line in Coconut source)
                else:  #226 (line in Coconut source)
                    _coconut_match_check_0 = False  #226 (line in Coconut source)

        if not _coconut_match_check_0:  #229 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #229 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("parts" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("funcs" in _coconut_match_kwargs)):  #229 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("parts")  #229 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("funcs")  #229 (line in Coconut source)
                _coconut_match_set_name_parts = _coconut_match_temp_2  #229 (line in Coconut source)
                _coconut_match_set_name_funcs = _coconut_match_temp_3  #229 (line in Coconut source)
                if not _coconut_match_kwargs:  #229 (line in Coconut source)
                    _coconut_match_check_0 = True  #229 (line in Coconut source)
            if _coconut_match_check_0:  #229 (line in Coconut source)
                parts = _coconut_match_set_name_parts  #229 (line in Coconut source)
                funcs = _coconut_match_set_name_funcs  #229 (line in Coconut source)

                return _coconut_tail_call_of(mconcat)([onSections(x, f) for x, f in zip(parts, funcs)])  #229 (line in Coconut source)



        if _coconut_match_check_0 is False:  #219 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def onSections', _coconut_match_args, _coconut_match_kwargs)  #219 (line in Coconut source)




if TYPE_CHECKING:  #232 (line in Coconut source)
    @_coconut_tco  #232 (line in Coconut source)
    def _stroked(part: T.Any) -> QDiagram:  #232 (line in Coconut source)

        _coconut_case_instance_0 = _coconut.instance_of(QDiagram, _coconut.typing.cast(QDiagram, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #234 (line in Coconut source)
        if _coconut.is_instance(part, _coconut_case_instance_0):  #234 (line in Coconut source)
            d = part  #234 (line in Coconut source)
            return d  #234 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(FixedSegment, _coconut.typing.cast(FixedSegment, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #235 (line in Coconut source)
        if _coconut.is_instance(part, _coconut_case_instance_1):  #235 (line in Coconut source)
            _coconut_case_x_0 = part  #235 (line in Coconut source)
            return stroke(unfixTrail([_coconut_case_x_0,]))  #235 (line in Coconut source)
        _coconut_case_x_1 = part  #236 (line in Coconut source)
        return stroke(_coconut_case_x_1)  #236 (line in Coconut source)


else:  #232 (line in Coconut source)
    @_coconut_tco  #232 (line in Coconut source)
    @_coconut_match_params('1 part', {"part": 'T.Any', "return": 'QDiagram'})  #232 (line in Coconut source)
    def _stroked(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #232 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #232 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #232 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #232 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #232 (line in Coconut source)
        if not _coconut_match_check_1:  #234 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #234 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("d" in _coconut_match_kwargs)):  #234 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("d")  #234 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_4, QDiagram):  #234 (line in Coconut source)
                    _coconut_match_set_name_d = _coconut_match_temp_4  #234 (line in Coconut source)
                    if not _coconut_match_kwargs:  #234 (line in Coconut source)
                        _coconut_match_check_1 = True  #234 (line in Coconut source)
            if _coconut_match_check_1:  #234 (line in Coconut source)
                d = _coconut_match_set_name_d  #234 (line in Coconut source)

                return d  #234 (line in Coconut source)

        if not _coconut_match_check_1:  #235 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #235 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #235 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #235 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_5, FixedSegment):  #235 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_5  #235 (line in Coconut source)
                    if not _coconut_match_kwargs:  #235 (line in Coconut source)
                        _coconut_match_check_1 = True  #235 (line in Coconut source)
            if _coconut_match_check_1:  #235 (line in Coconut source)
                x = _coconut_match_set_name_x  #235 (line in Coconut source)

                return _coconut_tail_call_of(stroke)(unfixTrail([x,]))  #235 (line in Coconut source)

        if not _coconut_match_check_1:  #236 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #236 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #236 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #236 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_6  #236 (line in Coconut source)
                if not _coconut_match_kwargs:  #236 (line in Coconut source)
                    _coconut_match_check_1 = True  #236 (line in Coconut source)
            if _coconut_match_check_1:  #236 (line in Coconut source)
                x = _coconut_match_set_name_x  #236 (line in Coconut source)

                return _coconut_tail_call_of(stroke)(x)  #236 (line in Coconut source)



        if _coconut_match_check_1 is False:  #232 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _stroked', _coconut_match_args, _coconut_match_kwargs)  #232 (line in Coconut source)




__all__ = [  #239 (line in Coconut source)
    "cutBy",  #240 (line in Coconut source)
    "cutBy_",  #241 (line in Coconut source)
    "cutPBy",  #242 (line in Coconut source)
    "cutPBy_",  #243 (line in Coconut source)
    "cutTBy",  #244 (line in Coconut source)
    "cutTBy_",  #245 (line in Coconut source)
    "explodeBoth",  #246 (line in Coconut source)
    "explodeBoth_",  #247 (line in Coconut source)
    "explodeIntersections",  #248 (line in Coconut source)
    "explodeIntersections_",  #249 (line in Coconut source)
    "explodeSegments",  #250 (line in Coconut source)
    "intersectParams",  #251 (line in Coconut source)
    "intersectParams_",  #252 (line in Coconut source)
    "intersectParamsP",  #253 (line in Coconut source)
    "intersectParamsP_",  #254 (line in Coconut source)
    "intersectParamsT",  #255 (line in Coconut source)
    "intersectParamsT_",  #256 (line in Coconut source)
    "intersectParamsTS",  #257 (line in Coconut source)
    "intersectParamsTS_",  #258 (line in Coconut source)
    "onSections"]  #259 (line in Coconut source)
