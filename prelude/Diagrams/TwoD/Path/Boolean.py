#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x601236d4

# Compiled with Coconut version 3.4.0-post_dev141
# This file was compiled from ../../../../prelude-source/Diagrams/TwoD/Path/Boolean.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Diagrams.TwoD.Path.Boolean (the diagrams-contrib package): paths around what's
inside of one path or another, or both.

    union(Winding(), circle(1) <> square(1.5))
    difference(Winding(), circle(1), square(1))

The first argument says what's inside of a path (see fillRule). Only loops have
an inside, so lines don't matter, and the results are made of loops. Functions
that end with an underscore take how close two points have to be to be the
same first; the others take a ten millionth of the paths' size.

Haskell's sweeps over the paths with the cubicbezier package. These cut every
segment wherever it meets another, keep the pieces that have the inside of the
result on only one side, and join them.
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



if TYPE_CHECKING:  #18 (line in Coconut source)
    import typing as T  #18 (line in Coconut source)
else:  #18 (line in Coconut source)
    try:  #18 (line in Coconut source)
        T = _coconut.typing  #18 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #18 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #18 (line in Coconut source)
import math as _math  #19 (line in Coconut source)

from prelude.Diagrams.Located import Located  #21 (line in Coconut source)
from prelude.Diagrams.Located import mapLoc  #21 (line in Coconut source)
from prelude.Diagrams.Parametric import section  #22 (line in Coconut source)
from prelude.Diagrams.Path import Path  #23 (line in Coconut source)
from prelude.Diagrams.Path import pathTrails  #23 (line in Coconut source)
from prelude.Diagrams.Path import toPath  #23 (line in Coconut source)
from prelude.Diagrams.Segment import FixedSegment  #24 (line in Coconut source)
from prelude.Diagrams.Segment import FCubic  #24 (line in Coconut source)
from prelude.Diagrams.Segment import FLinear  #24 (line in Coconut source)
from prelude.Diagrams.Tangent import tangentAtEnd  #25 (line in Coconut source)
from prelude.Diagrams.Tangent import tangentAtParam  #25 (line in Coconut source)
from prelude.Diagrams.Tangent import tangentAtStart  #25 (line in Coconut source)
from prelude.Diagrams.Trail import fixTrail  #26 (line in Coconut source)
from prelude.Diagrams.Trail import glueTrail  #26 (line in Coconut source)
from prelude.Diagrams.Trail import isLoop  #26 (line in Coconut source)
from prelude.Diagrams.Trail import Trail  #26 (line in Coconut source)
from prelude.Diagrams.Trail import unfixTrail  #26 (line in Coconut source)
from prelude.Diagrams.TwoD.Path import _windings  #27 (line in Coconut source)
from prelude.Diagrams.TwoD.Path import EvenOdd  #27 (line in Coconut source)
from prelude.Diagrams.TwoD.Path import FillRule  #27 (line in Coconut source)
from prelude.Diagrams.TwoD.Path import Winding  #27 (line in Coconut source)
from prelude.Diagrams.TwoD.Segment import closestParam  #28 (line in Coconut source)
from prelude.Diagrams.TwoD.Segment import segmentSegment  #28 (line in Coconut source)
from prelude.Linear.Affine import P  #29 (line in Coconut source)
from prelude.Linear.Affine import Point  #29 (line in Coconut source)
from prelude.Linear.V2 import V2  #30 (line in Coconut source)


if TYPE_CHECKING:  #33 (line in Coconut source)
    _Loops = _coconut.TypeAliasType("_Loops", '_coconut.typing.Sequence[Located[Trail]]')  # type: _coconut.typing.TypeAlias  #33 (line in Coconut source)
else:  #33 (line in Coconut source)
    _Loops = _coconut_type_alias('_Loops', '_coconut.typing.Sequence[Located[Trail]]', _coconut.globals())  #33 (line in Coconut source)


#: -- whether a point is inside of the result, from whether it's inside of each operand
if TYPE_CHECKING:  #36 (line in Coconut source)
    _Op = _coconut.TypeAliasType("_Op", '_coconut.typing.Callable[[bool, bool], bool]')  # type: _coconut.typing.TypeAlias  #36 (line in Coconut source)
else:  #36 (line in Coconut source)
    _Op = _coconut_type_alias('_Op', '_coconut.typing.Callable[[bool, bool], bool]', _coconut.globals())  #36 (line in Coconut source)



@_coconut_tco  #39 (line in Coconut source)
def union(rule: FillRule, path: T.Any) -> Path:  #39 (line in Coconut source)
    """
    union :: FillRule -> Path V2 Double -> Path V2 Double
    -- around everything that's inside of a path, without the loops in it that cross
    """  #43 (line in Coconut source)
    return _coconut_tail_call_of(union_)(_tolerance(path), rule, path)  #44 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(union)  #39 (line in Coconut source)


@_coconut_tco  #47 (line in Coconut source)
def intersection(rule: FillRule, x: T.Any, y: T.Any) -> Path:  #47 (line in Coconut source)
    """
    intersection :: FillRule -> Path V2 Double -> Path V2 Double -> Path V2 Double
    """  #50 (line in Coconut source)
    return _coconut_tail_call_of(intersection_)(_tolerance(x, y), rule, x, y)  #51 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(intersection)  #47 (line in Coconut source)


@_coconut_tco  #54 (line in Coconut source)
def difference(rule: FillRule, x: T.Any, y: T.Any) -> Path:  #54 (line in Coconut source)
    """
    difference :: FillRule -> Path V2 Double -> Path V2 Double -> Path V2 Double
    -- what's inside of x and not of y
    """  #58 (line in Coconut source)
    return _coconut_tail_call_of(difference_)(_tolerance(x, y), rule, x, y)  #59 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(difference)  #54 (line in Coconut source)


@_coconut_tco  #62 (line in Coconut source)
def exclusion(rule: FillRule, x: T.Any, y: T.Any) -> Path:  #62 (line in Coconut source)
    """
    exclusion :: FillRule -> Path V2 Double -> Path V2 Double -> Path V2 Double
    -- what's inside of only one of them
    """  #66 (line in Coconut source)
    return _coconut_tail_call_of(exclusion_)(_tolerance(x, y), rule, x, y)  #67 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(exclusion)  #62 (line in Coconut source)


@_coconut_tco  #70 (line in Coconut source)
def union_(tol: float, rule: FillRule, path: T.Any) -> Path:  #70 (line in Coconut source)
    """
    union' :: Double -> FillRule -> Path V2 Double -> Path V2 Double
    """  #73 (line in Coconut source)
    return _coconut_tail_call_of(Path)(tuple(loopUnion(tol, rule, pathTrails(toPath(path)))))  #74 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(union_)  #70 (line in Coconut source)


@_coconut_tco  #77 (line in Coconut source)
def intersection_(tol: float, rule: FillRule, x: T.Any, y: T.Any) -> Path:  #77 (line in Coconut source)
    """
    intersection' :: Double -> FillRule -> Path V2 Double -> Path V2 Double -> Path V2 Double
    """  #80 (line in Coconut source)
    return _coconut_tail_call_of(_of_paths)(loopIntersection, tol, rule, x, y)  #81 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(intersection_)  #77 (line in Coconut source)


@_coconut_tco  #84 (line in Coconut source)
def difference_(tol: float, rule: FillRule, x: T.Any, y: T.Any) -> Path:  #84 (line in Coconut source)
    """
    difference' :: Double -> FillRule -> Path V2 Double -> Path V2 Double -> Path V2 Double
    """  #87 (line in Coconut source)
    return _coconut_tail_call_of(_of_paths)(loopDifference, tol, rule, x, y)  #88 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(difference_)  #84 (line in Coconut source)


@_coconut_tco  #91 (line in Coconut source)
def exclusion_(tol: float, rule: FillRule, x: T.Any, y: T.Any) -> Path:  #91 (line in Coconut source)
    """
    exclusion' :: Double -> FillRule -> Path V2 Double -> Path V2 Double -> Path V2 Double
    """  #94 (line in Coconut source)
    return _coconut_tail_call_of(_of_paths)(loopExclusion, tol, rule, x, y)  #95 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(exclusion_)  #91 (line in Coconut source)


@_coconut_tco  #98 (line in Coconut source)
def _of_paths(func: T.Any, tol: float, rule: FillRule, x: T.Any, y: T.Any) -> Path:  #98 (line in Coconut source)
    return _coconut_tail_call_of(Path)(tuple(func(tol, rule, pathTrails(toPath(x)), pathTrails(toPath(y)))))  #99 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_of_paths)  #98 (line in Coconut source)


@_coconut_tco  #102 (line in Coconut source)
def loopUnion(tol: float, rule: FillRule, loops: _Loops) -> T.List[Located[Trail]]:  #102 (line in Coconut source)
    """
    loopUnion
        :: Double -> FillRule -> [Located (Trail' Loop V2 Double)] -> [Located (Trail' Loop V2 Double)]
    """  #106 (line in Coconut source)
    return _coconut_tail_call_of(_combined)(lambda x, _: x, tol, rule, loops, [])  #107 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(loopUnion)  #102 (line in Coconut source)


@_coconut_tco  #110 (line in Coconut source)
def loopDifference(  #110 (line in Coconut source)
    tol: float,  #111 (line in Coconut source)
    rule: FillRule,  #112 (line in Coconut source)
    xs: _Loops,  #113 (line in Coconut source)
    ys: _Loops  #114 (line in Coconut source)
    ) -> T.List[Located[Trail]]:  #115 (line in Coconut source)
    """
    loopDifference
        :: Double -> FillRule -> [Located (Trail' Loop V2 Double)]
        -> [Located (Trail' Loop V2 Double)] -> [Located (Trail' Loop V2 Double)]
    """  #120 (line in Coconut source)
    return _coconut_tail_call_of(_combined)(lambda x, y: x and not y, tol, rule, xs, ys)  #121 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(loopDifference)  #110 (line in Coconut source)


@_coconut_tco  #124 (line in Coconut source)
def loopIntersection(  #124 (line in Coconut source)
    tol: float,  #125 (line in Coconut source)
    rule: FillRule,  #126 (line in Coconut source)
    xs: _Loops,  #127 (line in Coconut source)
    ys: _Loops  #128 (line in Coconut source)
    ) -> T.List[Located[Trail]]:  #129 (line in Coconut source)
    """
    loopIntersection
        :: Double -> FillRule -> [Located (Trail' Loop V2 Double)]
        -> [Located (Trail' Loop V2 Double)] -> [Located (Trail' Loop V2 Double)]
    """  #134 (line in Coconut source)
    return _coconut_tail_call_of(_combined)((_coconut_bool_and), tol, rule, xs, ys)  #135 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(loopIntersection)  #124 (line in Coconut source)


@_coconut_tco  #138 (line in Coconut source)
def loopExclusion(  #138 (line in Coconut source)
    tol: float,  #139 (line in Coconut source)
    rule: FillRule,  #140 (line in Coconut source)
    xs: _Loops,  #141 (line in Coconut source)
    ys: _Loops  #142 (line in Coconut source)
    ) -> T.List[Located[Trail]]:  #143 (line in Coconut source)
    """
    loopExclusion
        :: Double -> FillRule -> [Located (Trail' Loop V2 Double)]
        -> [Located (Trail' Loop V2 Double)] -> [Located (Trail' Loop V2 Double)]
    """  #148 (line in Coconut source)
    return _coconut_tail_call_of(_combined)((_coconut.operator.ne), tol, rule, xs, ys)  #149 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(loopExclusion)  #138 (line in Coconut source)


def _tolerance(*paths: T.Any) -> float:  #152 (line in Coconut source)
    return 1e-7 * max((  #152 (line in Coconut source)
            max(abs(s.p1.unP.x - s.p0.unP.x), abs(s.p1.unP.y - s.p0.unP.y))  #154 (line in Coconut source)
            for path in paths  #155 (line in Coconut source)
            for t in pathTrails(toPath(path))  #156 (line in Coconut source)
            for s in fixTrail(t)),  #157 (line in Coconut source)
        default=1)  #159 (line in Coconut source)


# pieces of segments:


#: -- a part of a segment, from one parameter to another (backwards, if the first is greater)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_tolerance)  #152 (line in Coconut source)


class _Piece(_coconut.NamedTuple("_Piece", [("source", 'FixedSegment'), ("start", 'float'), ("end", 'float')])):  #167 (line in Coconut source)
    __slots__ = ()  #167 (line in Coconut source)
    _coconut_is_data = True  #167 (line in Coconut source)
    __match_args__ = ('source', 'start', 'end')  #167 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #167 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #167 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #167 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #167 (line in Coconut source)
    def __eq__(self, other):  #167 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #167 (line in Coconut source)
    def __hash__(self):  #167 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #167 (line in Coconut source)
    if not TYPE_CHECKING:  #167 (line in Coconut source)
        source: FixedSegment  #167 (line in Coconut source)
        start: float  #167 (line in Coconut source)
        end: float  #167 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #167 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #167 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #167 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #167 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #167 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (source, start, end,) = _coconut.data_field_getters(3)  #167 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #167 (line in Coconut source)

    @_coconut_tco  #168 (line in Coconut source)
    def segment(self) -> FixedSegment:  #168 (line in Coconut source)
        return _coconut_tail_call_of(section)(self.source, self.start, self.end)  #168 (line in Coconut source)


    def reversed(self) -> _Piece:  #170 (line in Coconut source)
        return _Piece(self.source, self.end, self.start)  #170 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('source', 'start', 'end'))  #170 (line in Coconut source)

def _combined(  #173 (line in Coconut source)
    op: _Op,  #174 (line in Coconut source)
    tol: float,  #175 (line in Coconut source)
    rule: FillRule,  #176 (line in Coconut source)
    xs: _Loops,  #177 (line in Coconut source)
    ys: _Loops  #178 (line in Coconut source)
    ) -> T.List[Located[Trail]]:  #179 (line in Coconut source)
    x_loops, y_loops = [t for t in xs if isLoop(t)], [t for t in ys if isLoop(t)]  #180 (line in Coconut source)
    inside = _inside(op, rule, x_loops, y_loops)  #181 (line in Coconut source)
    segments = [  #182 (line in Coconut source)
        s  #183 (line in Coconut source)
        for t in (*x_loops, *y_loops)  #184 (line in Coconut source)
        for segment in fixTrail(t)  #185 (line in Coconut source)
        for s in _halves(segment)  #186 (line in Coconut source)
        if _size(s) > tol]  #187 (line in Coconut source)
    pieces = [  #189 (line in Coconut source)
        kept  #190 (line in Coconut source)
        for piece in _cut(tol, segments)  #191 (line in Coconut source)
        for kept in _boundary(20 * tol, inside, piece)]  #192 (line in Coconut source)
    return [  #194 (line in Coconut source)
        mapLoc(glueTrail, unfixTrail([p.segment() for p in joined]))  #195 (line in Coconut source)
        for loop in _loops(_named_ends(10 * tol, pieces))  #196 (line in Coconut source)
        for joined in [_merged(tol, loop),]  #197 (line in Coconut source)
        if joined]  #198 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_combined)  #173 (line in Coconut source)


if TYPE_CHECKING:  #202 (line in Coconut source)
    def _halves(s: FixedSegment) -> T.List[FixedSegment]:  #202 (line in Coconut source)
        """A curve in two parts, since it could cross itself."""  #202 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, FLinear, 'FLinear', 2)  # type: _coconut_matched_fields  #205 (line in Coconut source)
        if _coconut.isinstance(s, FLinear):  #205 (line in Coconut source)
            _coconut_case_s_0 = s  #205 (line in Coconut source)
            return [_coconut_case_s_0,]  #205 (line in Coconut source)
        return [section(s, 0, 0.5), section(s, 0.5, 1)]  #206 (line in Coconut source)


else:  #202 (line in Coconut source)
    @_coconut_match_params('0 s', {"s": 'FixedSegment', "return": 'T.List[FixedSegment]'})  #202 (line in Coconut source)
    def _halves(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #202 (line in Coconut source)
        """A curve in two parts, since it could cross itself."""  #202 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #202 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #202 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #202 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #202 (line in Coconut source)
        if not _coconut_match_check_0:  #205 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #205 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("s" in _coconut_match_kwargs)):  #205 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("s")  #205 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, FLinear if TYPE_CHECKING or _coconut_type(FLinear) is _coconut_type else _coconut_checkable(FLinear)):  #205 (line in Coconut source)
                    _coconut_match_set_name_s = _coconut_match_temp_0  #205 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_fields(_coconut_match_temp_0, FLinear, 'FLinear', 2)  # type: _coconut_matched_fields  #205 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #205 (line in Coconut source)
                        if not _coconut_match_kwargs:  #205 (line in Coconut source)
                            _coconut_match_check_0 = True  #205 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_1 is None:  #205 (line in Coconut source)
                        _coconut_match_check_0 = None  #205 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_0, FLinear, 'FLinear', 2, ())  #205 (line in Coconut source)
            if _coconut_match_check_0:  #205 (line in Coconut source)
                s = _coconut_match_set_name_s  #205 (line in Coconut source)

                return [s,]  #205 (line in Coconut source)

        if not _coconut_match_check_0:  #206 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #206 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("s" in _coconut_match_kwargs)):  #206 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("s")  #206 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_match_temp_2  #206 (line in Coconut source)
                if not _coconut_match_kwargs:  #206 (line in Coconut source)
                    _coconut_match_check_0 = True  #206 (line in Coconut source)
            if _coconut_match_check_0:  #206 (line in Coconut source)
                s = _coconut_match_set_name_s  #206 (line in Coconut source)

                return [section(s, 0, 0.5), section(s, 0.5, 1)]  #206 (line in Coconut source)



        if not _coconut_match_check_0:  #202 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _halves', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #202 (line in Coconut source)




if TYPE_CHECKING:  #209 (line in Coconut source)
    def _points(s: FixedSegment) -> _coconut.typing.Sequence[Point]:  #209 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #209 (line in Coconut source)
            if _coconut.isinstance(s, _coconut.unhandled_data_type(FLinear, 2)[0] or FLinear) or _coconut.isinstance(s, _coconut.unhandled_data_type(FCubic, 4)[0] or FCubic):  #209 (line in Coconut source)
                pass  #209 (line in Coconut source)
            else:  #209 (line in Coconut source)
                _coconut.match_must_be_total(s)  #209 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, FLinear, 'FLinear', 2)  # type: _coconut_matched_fields  #211 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, FCubic, 'FCubic', 4)  # type: _coconut_matched_fields  #212 (line in Coconut source)
        if _coconut.isinstance(s, FLinear):  #211 (line in Coconut source)
            _coconut_case_p_0 = _coconut.data_fields_tuple(_coconut.fields_of(FLinear)(s))[0]  #211 (line in Coconut source)
            _coconut_case_q_0 = _coconut.data_fields_tuple(_coconut.fields_of(FLinear)(s))[1]  #211 (line in Coconut source)
            return (_coconut_case_p_0, _coconut_case_q_0)  #211 (line in Coconut source)
        if _coconut.isinstance(s, FCubic):  #212 (line in Coconut source)
            _coconut_case_p_1 = _coconut.data_fields_tuple(_coconut.fields_of(FCubic)(s))[0]  #212 (line in Coconut source)
            c1 = _coconut.data_fields_tuple(_coconut.fields_of(FCubic)(s))[1]  #212 (line in Coconut source)
            c2 = _coconut.data_fields_tuple(_coconut.fields_of(FCubic)(s))[2]  #212 (line in Coconut source)
            _coconut_case_q_1 = _coconut.data_fields_tuple(_coconut.fields_of(FCubic)(s))[3]  #212 (line in Coconut source)
            return (_coconut_case_p_1, c1, c2, _coconut_case_q_1)  #212 (line in Coconut source)


        raise _coconut.NotImplementedError  #209 (line in Coconut source)
else:  #209 (line in Coconut source)
    @_coconut_match_params('1 s', {"s": 'FixedSegment', "return": '_coconut.typing.Sequence[Point]'})  #209 (line in Coconut source)
    def _points(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #209 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #209 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #209 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #209 (line in Coconut source)
        if not _coconut_match_check_1:  #211 (line in Coconut source)
            if _coconut_match_args_len == 1:  #211 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0]  #211 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_3, FLinear if TYPE_CHECKING or _coconut_type(FLinear) is _coconut_type else _coconut_checkable(FLinear)):  #211 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_fields(_coconut_match_temp_3, FLinear, 'FLinear', 2)  # type: _coconut_matched_fields  #211 (line in Coconut source)
                    if _coconut_match_temp_4 is not None:  #211 (line in Coconut source)
                        _coconut_match_set_name_p = _coconut_match_temp_4[0]  #211 (line in Coconut source)
                        _coconut_match_set_name_q = _coconut_match_temp_4[1]  #211 (line in Coconut source)
                        if not _coconut_match_kwargs:  #211 (line in Coconut source)
                            _coconut_match_check_1 = True  #211 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_4 is None:  #211 (line in Coconut source)
                        _coconut_match_check_1 = None  #211 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_3, FLinear, 'FLinear', 2, ())  #211 (line in Coconut source)
            if _coconut_match_check_1:  #211 (line in Coconut source)
                p = _coconut_match_set_name_p  #211 (line in Coconut source)
                q = _coconut_match_set_name_q  #211 (line in Coconut source)

                return (p, q)  #211 (line in Coconut source)

        if not _coconut_match_check_1:  #212 (line in Coconut source)
            if _coconut_match_args_len == 1:  #212 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[0]  #212 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_5, FCubic if TYPE_CHECKING or _coconut_type(FCubic) is _coconut_type else _coconut_checkable(FCubic)):  #212 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_fields(_coconut_match_temp_5, FCubic, 'FCubic', 4)  # type: _coconut_matched_fields  #212 (line in Coconut source)
                    if _coconut_match_temp_6 is not None:  #212 (line in Coconut source)
                        _coconut_match_set_name_p = _coconut_match_temp_6[0]  #212 (line in Coconut source)
                        _coconut_match_set_name_c1 = _coconut_match_temp_6[1]  #212 (line in Coconut source)
                        _coconut_match_set_name_c2 = _coconut_match_temp_6[2]  #212 (line in Coconut source)
                        _coconut_match_set_name_q = _coconut_match_temp_6[3]  #212 (line in Coconut source)
                        if not _coconut_match_kwargs:  #212 (line in Coconut source)
                            _coconut_match_check_1 = True  #212 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_6 is None:  #212 (line in Coconut source)
                        _coconut_match_check_1 = None  #212 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_5, FCubic, 'FCubic', 4, ())  #212 (line in Coconut source)
            if _coconut_match_check_1:  #212 (line in Coconut source)
                p = _coconut_match_set_name_p  #212 (line in Coconut source)
                c1 = _coconut_match_set_name_c1  #212 (line in Coconut source)
                c2 = _coconut_match_set_name_c2  #212 (line in Coconut source)
                q = _coconut_match_set_name_q  #212 (line in Coconut source)

                return (p, c1, c2, q)  #212 (line in Coconut source)



        if not _coconut_match_check_1:  #209 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _points', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_1 is None and _coconut_match_left_out_1)  #209 (line in Coconut source)




def _box(s: FixedSegment) -> (_coconut.typing.Tuple[float, float, float, float]):  #215 (line in Coconut source)
    xs, ys = zip(*(p.unP for p in _points(s)))  #216 (line in Coconut source)
    return (min(xs), min(ys), max(xs), max(ys))  #217 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_box)  #215 (line in Coconut source)


def _size(s: FixedSegment) -> float:  #220 (line in Coconut source)
    x0, y0, x1, y1 = _box(s)  #221 (line in Coconut source)
    return max(x1 - x0, y1 - y0)  #222 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_size)  #220 (line in Coconut source)


def _cut(tol: float, segments: T.List[FixedSegment]) -> T.List[_Piece]:  #225 (line in Coconut source)
    """Cuts segments wherever they cross others, or one of them ends on another."""  #226 (line in Coconut source)
    boxes = list(map(_box, segments))  #227 (line in Coconut source)

    def near(i: int, k: int) -> bool:  #229 (line in Coconut source)
        (x0, y0, x1, y1), (u0, v0, u1, v1) = boxes[i], boxes[k]  #230 (line in Coconut source)
        return (  #231 (line in Coconut source)
            x0 <= u1 + tol and u0 <= x1 + tol and y0 <= v1 + tol and v0 <= y1 + tol)  #232 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(near, None, lambda: {"int": lambda: int, "bool": lambda: bool})  #229 (line in Coconut source)


    def places(i: int) -> T.List[float]:  #235 (line in Coconut source)
        s = segments[i]  #236 (line in Coconut source)
        others = [segments[k] for k in range(len(segments)) if k != i and near(i, k)]  #237 (line in Coconut source)
        return [  #238 (line in Coconut source)
            *(p for other in others for p, _, _ in segmentSegment(tol, s, other)), *(  #239 (line in Coconut source)
                p  #241 (line in Coconut source)
                for other in others  #242 (line in Coconut source)
                for end in (other.p0, other.p1)  #243 (line in Coconut source)
                for p in closestParam(s, end)  #244 (line in Coconut source)
                if _distance(s.__atParam__(p), end) < 10 * tol)]  #245 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(places, None, lambda: {"int": lambda: int, "T": lambda: T, "float": lambda: float})  #235 (line in Coconut source)


    return [  #249 (line in Coconut source)
        _Piece(s, p, q)  #250 (line in Coconut source)
        for i, s in enumerate(segments)  #251 (line in Coconut source)
        for p, q in windowsof(2, _apart(10 * tol / _size(s), places(i)))]  #252 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_cut)  #225 (line in Coconut source)


def _apart(eps: float, ps: T.List[float]) -> T.List[float]:  #256 (line in Coconut source)
    """Parameters in order from 0 to 1, without any that are almost the same."""  #257 (line in Coconut source)
    inside = sorted((p for p in ps if eps < p < 1 - eps))  #258 (line in Coconut source)
    return [0, *(p for before, p in windowsof(2, [0, *inside]) if p - before > eps), 1]  #259 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_apart)  #256 (line in Coconut source)


@_coconut_tco  #262 (line in Coconut source)
def _distance(p: Point, q: Point) -> float:  #262 (line in Coconut source)
    return _coconut_tail_call_of(_math.hypot)(  #262 (line in Coconut source)
        p.unP.x - q.unP.x, p.unP.y - q.unP.y)  #263 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_distance)  #262 (line in Coconut source)


def _inside(op: _Op, rule: FillRule, xs: _Loops, ys: _Loops) -> _coconut.typing.Callable[[Point], bool]:  #267 (line in Coconut source)
    of_x, of_y = _windings(xs), _windings(ys)  #268 (line in Coconut source)
    return lambda p: op(_fills(rule, of_x(p)), _fills(rule, of_y(p)))  #269 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_inside)  #267 (line in Coconut source)


if TYPE_CHECKING:  #272 (line in Coconut source)
    def _fills(rule: FillRule, winding: int) -> bool:  #272 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #272 (line in Coconut source)
            if _coconut.isinstance(rule, _coconut.unhandled_data_type(Winding, 0)[0] or Winding) or _coconut.isinstance(rule, _coconut.unhandled_data_type(EvenOdd, 0)[0] or EvenOdd):  #272 (line in Coconut source)
                pass  #272 (line in Coconut source)
            else:  #272 (line in Coconut source)
                _coconut.match_must_be_total(rule)  #272 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, Winding, 'Winding', 0)  # type: _coconut_matched_fields  #274 (line in Coconut source)
        _coconut_case_fields_4 = _coconut_match_fields(None, EvenOdd, 'EvenOdd', 0)  # type: _coconut_matched_fields  #275 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(Winding, _coconut.typing.cast(Winding, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #274 (line in Coconut source)
        if _coconut.is_instance(rule, _coconut_case_instance_0):  #274 (line in Coconut source)
            _coconut_case_n_0 = winding  #274 (line in Coconut source)
            return _coconut_case_n_0 != 0  #274 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(EvenOdd, _coconut.typing.cast(EvenOdd, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #275 (line in Coconut source)
        if _coconut.is_instance(rule, _coconut_case_instance_1):  #275 (line in Coconut source)
            _coconut_case_n_1 = winding  #275 (line in Coconut source)
            return _coconut_case_n_1 % 2 == 1  #275 (line in Coconut source)


        raise _coconut.NotImplementedError  #272 (line in Coconut source)
else:  #272 (line in Coconut source)
    @_coconut_match_params('2 rule, winding', {"rule": 'FillRule', "winding": 'int', "return": 'bool'})  #272 (line in Coconut source)
    def _fills(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #272 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #272 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #272 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #272 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #272 (line in Coconut source)
        if not _coconut_match_check_2:  #274 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #274 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("n" in _coconut_match_kwargs)):  #274 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[0]  #274 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("n")  #274 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_7, Winding if TYPE_CHECKING or _coconut_type(Winding) is _coconut_type else _coconut_checkable(Winding)):  #274 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_fields(_coconut_match_temp_7, Winding, 'Winding', 0)  # type: _coconut_matched_fields  #274 (line in Coconut source)
                    _coconut_match_set_name_n = _coconut_match_temp_8  #274 (line in Coconut source)
                    if _coconut_match_temp_9 is not None:  #274 (line in Coconut source)
                        if not _coconut_match_kwargs:  #274 (line in Coconut source)
                            _coconut_match_check_2 = True  #274 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_9 is None:  #274 (line in Coconut source)
                        _coconut_match_check_2 = None  #274 (line in Coconut source)
                        _coconut_match_left_out_2 = (_coconut_match_temp_7, Winding, 'Winding', 0, ())  #274 (line in Coconut source)
            if _coconut_match_check_2:  #274 (line in Coconut source)
                n = _coconut_match_set_name_n  #274 (line in Coconut source)

                return n != 0  #274 (line in Coconut source)

        if not _coconut_match_check_2:  #275 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #275 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("n" in _coconut_match_kwargs)):  #275 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[0]  #275 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("n")  #275 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_10, EvenOdd if TYPE_CHECKING or _coconut_type(EvenOdd) is _coconut_type else _coconut_checkable(EvenOdd)):  #275 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_fields(_coconut_match_temp_10, EvenOdd, 'EvenOdd', 0)  # type: _coconut_matched_fields  #275 (line in Coconut source)
                    _coconut_match_set_name_n = _coconut_match_temp_11  #275 (line in Coconut source)
                    if _coconut_match_temp_12 is not None:  #275 (line in Coconut source)
                        if not _coconut_match_kwargs:  #275 (line in Coconut source)
                            _coconut_match_check_2 = True  #275 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_12 is None:  #275 (line in Coconut source)
                        _coconut_match_check_2 = None  #275 (line in Coconut source)
                        _coconut_match_left_out_2 = (_coconut_match_temp_10, EvenOdd, 'EvenOdd', 0, ())  #275 (line in Coconut source)
            if _coconut_match_check_2:  #275 (line in Coconut source)
                n = _coconut_match_set_name_n  #275 (line in Coconut source)

                return n % 2 == 1  #275 (line in Coconut source)



        if not _coconut_match_check_2:  #272 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _fills', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_2 is None and _coconut_match_left_out_2)  #272 (line in Coconut source)




def _boundary(  #278 (line in Coconut source)
    eps: float,  #279 (line in Coconut source)
    inside: _coconut.typing.Callable[[Point], bool],  #280 (line in Coconut source)
    piece: _Piece  #281 (line in Coconut source)
    ) -> T.List[_Piece]:  #282 (line in Coconut source)
    """A piece if it's around the result, such that the inside is on its left."""  #283 (line in Coconut source)
    # where a line from a point goes through the end of a segment, rounding can
    #  be wrong about whether it's crossed, so this asks at three places
    left, right = (  #286 (line in Coconut source)
        _mostly(  #287 (line in Coconut source)
            [inside(_beside(piece, part, side)) for part in (0.31, 0.47, 0.74)])  #288 (line in Coconut source)
        for side in (eps, -eps))  #290 (line in Coconut source)
    return [] if left == right else [piece if left else piece.reversed(),]  #292 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_boundary)  #278 (line in Coconut source)


def _mostly(votes: _coconut.typing.Sequence[bool]) -> bool:  #295 (line in Coconut source)
    return sum(votes) > len(votes) / 2  #295 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_mostly)  #295 (line in Coconut source)


@_coconut_tco  #298 (line in Coconut source)
def _beside(piece: _Piece, part: float, left: float) -> Point:  #298 (line in Coconut source)
    """A point at some part of a piece, and some distance to the left of it."""  #299 (line in Coconut source)
    t = piece.start + (piece.end - piece.start) * part  #300 (line in Coconut source)
    p, v = piece.source.__atParam__(t).unP, tangentAtParam(piece.source, t)  #301 (line in Coconut source)
    size = left / _math.hypot(v.x, v.y)  #302 (line in Coconut source)
    return _coconut_tail_call_of(P)(V2(p.x - v.y * size, p.y + v.x * size))  #303 (line in Coconut source)


# joining them:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_beside)  #298 (line in Coconut source)


@_coconut_tco  #309 (line in Coconut source)
def _groups(eps: float, xs: T.List[float]) -> T.Mapping[float, int]:  #309 (line in Coconut source)
    """Numbers for xs, which are the same for those that are close."""  #310 (line in Coconut source)
    there = sorted(set(xs))  #311 (line in Coconut source)
    gaps = [int(y - x > eps) for x, y in windowsof(2, there)]  #312 (line in Coconut source)
    return _coconut_tail_call_of(frozendict)(zip(there, scan((_coconut.operator.add), gaps, 0)))  #313 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_groups)  #309 (line in Coconut source)


def _named_ends(eps: float, pieces: T.List[_Piece]) -> T.List[(_coconut.typing.Tuple[_Piece, T.Any, T.Any])]:  #316 (line in Coconut source)
    """Pieces with names for their ends, which are only there once if they're on each other."""  #317 (line in Coconut source)
    places = [  #318 (line in Coconut source)
        tuple((piece.source.__atParam__(t).unP for t in (piece.start, piece.end)))  #319 (line in Coconut source)
        for piece in pieces]  #320 (line in Coconut source)
    middles = [  #322 (line in Coconut source)
        piece.source.__atParam__((piece.start + piece.end) / 2).unP for piece in pieces]  #323 (line in Coconut source)
    every = [*middles, *(v for pair in places for v in pair)]  #325 (line in Coconut source)
    xs, ys = _groups(eps, [v.x for v in every]), _groups(eps, [v.y for v in every])  #326 (line in Coconut source)
    name = lambda v: (xs[v.x], ys[v.y])  #327 (line in Coconut source)
    once = {  #328 (line in Coconut source)
        (name(p), name(q), name(m)): piece  #329 (line in Coconut source)
        for piece, (p, q), m in zip(pieces, places, middles)}  #330 (line in Coconut source)
    return [(piece, p, q) for (p, q, _), piece in once.items() if p != q]  #332 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_named_ends)  #316 (line in Coconut source)


def _loops(pieces: T.List[(_coconut.typing.Tuple[_Piece, T.Any, T.Any])]) -> T.List[T.List[_Piece]]:  #335 (line in Coconut source)
    """
    Goes from each piece to another that starts where it ends: of those, the one
    that has only the inside between them, so that loops touch, but don't cross.
    """  #339 (line in Coconut source)
    starting = collectby(_coconut.operator.itemgetter((1)), (map)(lambda i: (i, pieces[i][1]), range(len(pieces))), _coconut.operator.itemgetter((0)))  #340 (line in Coconut source)

    def after(i: int) -> _coconut.typing.Optional[int]:  #342 (line in Coconut source)
        piece, _, end = pieces[i]  #343 (line in Coconut source)
        back = -tangentAtEnd(piece.segment())  #344 (line in Coconut source)
        return min(  #345 (line in Coconut source)
            starting[end] if end in starting else (),  #346 (line in Coconut source)
            key=lambda k: _clockwise(back, tangentAtStart(pieces[k][0].segment())),  #347 (line in Coconut source)
            default=None)  #348 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(after, None, lambda: {"int": lambda: int, "_coconut": lambda: _coconut})  #342 (line in Coconut source)


    nexts = list(map(after, range(len(pieces))))  #351 (line in Coconut source)
    return [  #352 (line in Coconut source)
        [pieces[i][0] for i in loop] for loop in _cycles(nexts, 0, frozenset(), [])]  #353 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_loops)  #335 (line in Coconut source)


def _clockwise(u: T.Any, v: T.Any) -> float:  #357 (line in Coconut source)
    """How far to turn right from u to v, where it's a whole turn rather than nothing."""  #358 (line in Coconut source)
    turn = _math.atan2(u.y * v.x - u.x * v.y, u.x * v.x + u.y * v.y) % _math.tau  #359 (line in Coconut source)
    return turn if turn > 1e-9 else _math.tau  #360 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_clockwise)  #357 (line in Coconut source)


@_coconut_tco  #363 (line in Coconut source)
def _cycles(  #363 (line in Coconut source)
    nexts: T.List[_coconut.typing.Optional[int]],  #364 (line in Coconut source)
    i: int,  #365 (line in Coconut source)
    done: T.FrozenSet[int],  #366 (line in Coconut source)
    found: T.List[T.List[int]]  #367 (line in Coconut source)
    ) -> T.List[T.List[int]]:  #368 (line in Coconut source)
    """The loops in a mapping from places to the next ones."""  #369 (line in Coconut source)
    while True:  #363 (line in Coconut source)
        if i >= len(nexts):  #370 (line in Coconut source)
            return found  #371 (line in Coconut source)
        if i in done:  #372 (line in Coconut source)
            try:  #373 (line in Coconut source)
                _coconut_tre_check_0 = _cycles is _coconut_recursive_func_0  #373 (line in Coconut source)
            except _coconut.NameError:  #373 (line in Coconut source)
                _coconut_tre_check_0 = False  #373 (line in Coconut source)
            if not TYPE_CHECKING and _coconut_tre_check_0:  #373 (line in Coconut source)
                (nexts, i, done, found,) = (nexts, i + 1, done, found,)  #373 (line in Coconut source)
                continue  #373 (line in Coconut source)
            else:  #373 (line in Coconut source)
                return _coconut_tail_call_of(_cycles)(nexts, i + 1, done, found)  #373 (line in Coconut source)

        loop, closed = _walk(nexts, i, i, done, [])  #374 (line in Coconut source)
        try:  #375 (line in Coconut source)
            _coconut_tre_check_0 = _cycles is _coconut_recursive_func_0  #375 (line in Coconut source)
        except _coconut.NameError:  #375 (line in Coconut source)
            _coconut_tre_check_0 = False  #375 (line in Coconut source)
        if not TYPE_CHECKING and _coconut_tre_check_0:  #375 (line in Coconut source)
            (nexts, i, done, found,) = (nexts, i + 1, done | _coconut.frozenset([*loop]), [*found, loop] if closed else found,)  #375 (line in Coconut source)
            continue  #375 (line in Coconut source)
        else:  #375 (line in Coconut source)
            return _coconut_tail_call_of(_cycles)(nexts, i + 1, done | _coconut.frozenset([*loop]), [*found, loop] if closed else found)  #375 (line in Coconut source)
        return None  #363 (line in Coconut source)


_coconut_recursive_func_0 = _cycles  #363 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_cycles)  #363 (line in Coconut source)


@_coconut_tco  #378 (line in Coconut source)
def _walk(  #378 (line in Coconut source)
    nexts: T.List[_coconut.typing.Optional[int]],  #379 (line in Coconut source)
    first: int,  #380 (line in Coconut source)
    i: _coconut.typing.Optional[int],  #381 (line in Coconut source)
    done: T.FrozenSet[int],  #382 (line in Coconut source)
    loop: T.List[int]) -> (  #383 (line in Coconut source)
    _coconut.typing.Tuple[T.List[int], bool]):  #384 (line in Coconut source)
    while True:  #378 (line in Coconut source)
        if i is None or i in done:  #385 (line in Coconut source)
            return (loop, False)  #386 (line in Coconut source)
        onward = nexts[i]  #387 (line in Coconut source)
        if onward == first:  #390 (line in Coconut source)
            return ([*loop, i], True)  #389 (line in Coconut source)
        try:  #391 (line in Coconut source)
            _coconut_tre_check_0 = _walk is _coconut_recursive_func_1  #391 (line in Coconut source)
        except _coconut.NameError:  #391 (line in Coconut source)
            _coconut_tre_check_0 = False  #391 (line in Coconut source)
        if not TYPE_CHECKING and _coconut_tre_check_0:  #391 (line in Coconut source)
            (nexts, first, i, done, loop,) = (nexts, first, onward, done | _coconut.frozenset([i]), [*loop, i],)  #391 (line in Coconut source)
            continue  #391 (line in Coconut source)
        else:  #391 (line in Coconut source)
            return _coconut_tail_call_of(_walk)(nexts, first, onward, done | _coconut.frozenset([i]), [*loop, i])  #391 (line in Coconut source)
        return None  #378 (line in Coconut source)


_coconut_recursive_func_1 = _walk  #378 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_walk)  #378 (line in Coconut source)


def _merged(tol: float, loop: T.List[_Piece]) -> T.List[_Piece]:  #395 (line in Coconut source)
    """Joins pieces again that were cut for nothing."""  #396 (line in Coconut source)
    joined = reduce(  #397 (line in Coconut source)
        lambda done, piece: _add_piece(tol, done, piece), loop, [])  #398 (line in Coconut source)
    if len(joined) < 3:  #400 (line in Coconut source)
        return joined  #401 (line in Coconut source)
    around = _joined(tol, joined[-1], joined[0])  #402 (line in Coconut source)
    return joined if around is None else [around, *joined[1:-1]]  #403 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_merged)  #395 (line in Coconut source)


def _add_piece(tol: float, done: T.List[_Piece], piece: _Piece) -> T.List[_Piece]:  #406 (line in Coconut source)
    both = _joined(tol, done[-1], piece) if done else None  #407 (line in Coconut source)
    return [*done, piece] if both is None else [*done[:-1], both]  #408 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_add_piece)  #406 (line in Coconut source)


if TYPE_CHECKING:  #411 (line in Coconut source)
    def _joined(tol: float, x: _Piece, y: _Piece) -> _coconut.typing.Optional[_Piece]:  #411 (line in Coconut source)

        _coconut_case_fields_5 = _coconut_match_fields(None, FLinear, 'FLinear', 2)  # type: _coconut_matched_fields  #416 (line in Coconut source)
        if x.source == y.source and abs(x.end - y.start) < 1e-6:  #413 (line in Coconut source)
            return _Piece(  #413 (line in Coconut source)
                x.source, x.start, y.end)  #414 (line in Coconut source)
        if _coconut.isinstance(x, _Piece) and _coconut.isinstance(x.source, FLinear) and _coconut.isinstance(y, _Piece) and _coconut.isinstance(y.source, FLinear) and _coconut.bool():  #416 (line in Coconut source)
            _coconut_case_x_0 = x  #416 (line in Coconut source)
            _coconut_case_y_0 = y  #416 (line in Coconut source)
            start, middle, end = _coconut_case_x_0.segment().p0, _coconut_case_x_0.segment().p1, _coconut_case_y_0.segment().p1  #417 (line in Coconut source)
            u, v = middle.unP - start.unP, end.unP - middle.unP  #418 (line in Coconut source)
            straight = (  #419 (line in Coconut source)
                abs(u.x * v.y - u.y * v.x) < tol * _math.hypot(*(u + v))  #420 (line in Coconut source)
                and u.x * v.x + u.y * v.y > 0)  #421 (line in Coconut source)
            return _Piece(FLinear(start, end), 0, 1) if straight else None  #423 (line in Coconut source)
        return None  #424 (line in Coconut source)


else:  #411 (line in Coconut source)
    @_coconut_match_params('0 tol, x, y', {"tol": 'float', "x": '_Piece', "y": '_Piece', "return": '_coconut.typing.Optional[_Piece]'})  #411 (line in Coconut source)
    def _joined(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #411 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #411 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #411 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #411 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #411 (line in Coconut source)
        if not _coconut_match_check_3:  #413 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #413 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("tol" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("y" in _coconut_match_kwargs)):  #413 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tol")  #413 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #413 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("y")  #413 (line in Coconut source)
                _coconut_match_set_name_tol = _coconut_match_temp_13  #413 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_14  #413 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_match_temp_15  #413 (line in Coconut source)
                if not _coconut_match_kwargs:  #413 (line in Coconut source)
                    _coconut_match_check_3 = True  #413 (line in Coconut source)
            if _coconut_match_check_3:  #413 (line in Coconut source)
                tol = _coconut_match_set_name_tol  #413 (line in Coconut source)
                x = _coconut_match_set_name_x  #413 (line in Coconut source)
                y = _coconut_match_set_name_y  #413 (line in Coconut source)
                if x.source == y.source and abs(x.end - y.start) < 1e-6:  #413 (line in Coconut source)

                    return _Piece(  #413 (line in Coconut source)
                        x.source, x.start, y.end)  #414 (line in Coconut source)
                else:  #413 (line in Coconut source)
                    _coconut_match_check_3 = False  #413 (line in Coconut source)

        if not _coconut_match_check_3:  #416 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #416 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("tol" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("y" in _coconut_match_kwargs)):  #416 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tol")  #416 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #416 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("y")  #416 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_17, _Piece)) and (_coconut.isinstance(_coconut_match_temp_18, _Piece)):  #416 (line in Coconut source)
                    _coconut_match_set_name_tol = _coconut_match_temp_16  #416 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_17  #416 (line in Coconut source)
                    _coconut_match_temp_19 = _coconut_match_temp_17 if _coconut_type(_coconut_match_temp_17) is _Piece and _coconut.len(_coconut_match_temp_17) == 3 else _coconut_match_data_fields(_coconut_match_temp_17, _Piece, '_Piece', 3)  #416 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_18  #416 (line in Coconut source)
                    _coconut_match_temp_20 = _coconut_match_temp_18 if _coconut_type(_coconut_match_temp_18) is _Piece and _coconut.len(_coconut_match_temp_18) == 3 else _coconut_match_data_fields(_coconut_match_temp_18, _Piece, '_Piece', 3)  #416 (line in Coconut source)
                    if (_coconut_match_temp_19 is not None) and (_coconut_match_temp_20 is not None):  #416 (line in Coconut source)
                        _coconut_match_temp_21 = _coconut_match_temp_19[0]  #416 (line in Coconut source)
                        _coconut_match_temp_22 = _coconut_match_temp_20[0]  #416 (line in Coconut source)
                        if (_coconut.isinstance(_coconut_match_temp_21, FLinear if TYPE_CHECKING or _coconut_type(FLinear) is _coconut_type else _coconut_checkable(FLinear))) and (_coconut.isinstance(_coconut_match_temp_22, FLinear if TYPE_CHECKING or _coconut_type(FLinear) is _coconut_type else _coconut_checkable(FLinear))):  #416 (line in Coconut source)
                            _coconut_match_temp_23 = _coconut_match_fields(_coconut_match_temp_21, FLinear, 'FLinear', 2)  # type: _coconut_matched_fields  #416 (line in Coconut source)
                            _coconut_match_temp_24 = _coconut_match_fields(_coconut_match_temp_22, FLinear, 'FLinear', 2)  # type: _coconut_matched_fields  #416 (line in Coconut source)
                            if (_coconut_match_temp_23 is not None) and (_coconut_match_temp_24 is not None):  #416 (line in Coconut source)
                                if not _coconut_match_kwargs:  #416 (line in Coconut source)
                                    _coconut_match_check_3 = True  #416 (line in Coconut source)
                            elif not TYPE_CHECKING and _coconut_match_temp_23 is None:  #416 (line in Coconut source)
                                _coconut_match_check_3 = None  #416 (line in Coconut source)
                                _coconut_match_left_out_3 = (_coconut_match_temp_21, FLinear, 'FLinear', 2, ())  #416 (line in Coconut source)
            if _coconut_match_check_3:  #416 (line in Coconut source)
                tol = _coconut_match_set_name_tol  #416 (line in Coconut source)
                x = _coconut_match_set_name_x  #416 (line in Coconut source)
                y = _coconut_match_set_name_y  #416 (line in Coconut source)

                start, middle, end = x.segment().p0, x.segment().p1, y.segment().p1  #417 (line in Coconut source)
                u, v = middle.unP - start.unP, end.unP - middle.unP  #418 (line in Coconut source)
                straight = (  #419 (line in Coconut source)
                    abs(u.x * v.y - u.y * v.x) < tol * _math.hypot(*(u + v))  #420 (line in Coconut source)
                    and u.x * v.x + u.y * v.y > 0)  #421 (line in Coconut source)
                return _Piece(FLinear(start, end), 0, 1) if straight else None  #423 (line in Coconut source)

        if not _coconut_match_check_3:  #424 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #424 (line in Coconut source)
            if _coconut_match_args_len == 3:  #424 (line in Coconut source)
                if not _coconut_match_kwargs:  #424 (line in Coconut source)
                    _coconut_match_check_3 = True  #424 (line in Coconut source)
            if _coconut_match_check_3:  #424 (line in Coconut source)

                return None  #424 (line in Coconut source)



        if not _coconut_match_check_3:  #411 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _joined', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_3 is None and _coconut_match_left_out_3)  #411 (line in Coconut source)




__all__ = [  #427 (line in Coconut source)
    "difference",  #428 (line in Coconut source)
    "difference_",  #429 (line in Coconut source)
    "exclusion",  #430 (line in Coconut source)
    "exclusion_",  #431 (line in Coconut source)
    "intersection",  #432 (line in Coconut source)
    "intersection_",  #433 (line in Coconut source)
    "loopDifference",  #434 (line in Coconut source)
    "loopExclusion",  #435 (line in Coconut source)
    "loopIntersection",  #436 (line in Coconut source)
    "loopUnion",  #437 (line in Coconut source)
    "union",  #438 (line in Coconut source)
    "union_"]  #439 (line in Coconut source)
