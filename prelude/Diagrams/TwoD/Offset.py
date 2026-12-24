#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xe00af9a4

# Compiled with Coconut version 3.4.0-post_dev39
# This file was compiled from ../../../prelude-source/Diagrams/TwoD/Offset.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Diagrams.TwoD.Offset (the diagrams-lib package): curves at a distance from
others, and outlines of what a pen would draw along them.

    stroke(offsetTrail(0.2, trail))
    stroke(expandPath_(ExpandOpts(expandCap=LineCapRound()), 0.2, hrule(2)))

A positive distance is to the right of a trail. Where it turns away from that
side there's a gap, which a LineJoin fills; on the other side, the parts are
only connected by lines.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev39', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__))))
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



if TYPE_CHECKING:  #13 (line in Coconut source)
    import typing as T  #13 (line in Coconut source)
else:  #13 (line in Coconut source)
    try:  #13 (line in Coconut source)
        T = _coconut.typing  #13 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #13 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #13 (line in Coconut source)

from prelude.Control.Lens.Lens import lens  #15 (line in Coconut source)
from prelude.Data.Monoid.Inf import PosFinite  #16 (line in Coconut source)
from prelude.Data.Monoid.Inf import PosInf  #16 (line in Coconut source)
from prelude.Diagrams.Angle import _get_theta  #17 (line in Coconut source)
from prelude.Diagrams.Angle import normalizeAngle  #17 (line in Coconut source)
from prelude.Diagrams.Attributes import LineCap  #18 (line in Coconut source)
from prelude.Diagrams.Attributes import LineCapButt  #18 (line in Coconut source)
from prelude.Diagrams.Attributes import LineCapRound  #18 (line in Coconut source)
from prelude.Diagrams.Attributes import LineJoin  #18 (line in Coconut source)
from prelude.Diagrams.Attributes import LineJoinMiter  #18 (line in Coconut source)
from prelude.Diagrams.Attributes import LineJoinRound  #18 (line in Coconut source)
from prelude.Diagrams.Core.Transform import Vector  #26 (line in Coconut source)
from prelude.Diagrams.Core.Transform import scale  #26 (line in Coconut source)
from prelude.Diagrams.Direction import dirBetween  #27 (line in Coconut source)
from prelude.Diagrams.Located import Located  #28 (line in Coconut source)
from prelude.Diagrams.Located import at  #28 (line in Coconut source)
from prelude.Diagrams.Parametric import atEnd  #29 (line in Coconut source)
from prelude.Diagrams.Parametric import atParam  #29 (line in Coconut source)
from prelude.Diagrams.Parametric import atStart  #29 (line in Coconut source)
from prelude.Diagrams.Parametric import reverseDomain  #29 (line in Coconut source)
from prelude.Diagrams.Parametric import splitAtParam  #29 (line in Coconut source)
from prelude.Diagrams.Path import Path  #36 (line in Coconut source)
from prelude.Diagrams.Path import toPath  #36 (line in Coconut source)
from prelude.Diagrams.Segment import Cubic  #37 (line in Coconut source)
from prelude.Diagrams.Segment import Linear  #37 (line in Coconut source)
from prelude.Diagrams.Segment import Segment  #37 (line in Coconut source)
from prelude.Diagrams.Segment import bezier3  #37 (line in Coconut source)
from prelude.Diagrams.Segment import straight  #37 (line in Coconut source)
from prelude.Diagrams.Trail import Trail  #38 (line in Coconut source)
from prelude.Diagrams.Trail import glueTrail  #38 (line in Coconut source)
from prelude.Diagrams.Trail import isLoop  #38 (line in Coconut source)
from prelude.Diagrams.Trail import toLocTrail  #38 (line in Coconut source)
from prelude.Diagrams.Trail import trailFromSegments  #38 (line in Coconut source)
from prelude.Diagrams.Trail import trailLocSegments  #38 (line in Coconut source)
from prelude.Diagrams.TwoD.Arc import arcT  #46 (line in Coconut source)
from prelude.Diagrams.TwoD.Curvature import radiusOfCurvature  #47 (line in Coconut source)
from prelude.Diagrams.TwoD.Vector import cross2  #48 (line in Coconut source)
from prelude.Linear.Affine import P  #49 (line in Coconut source)
from prelude.Linear.Affine import Point  #49 (line in Coconut source)
from prelude.Linear.Metric import distance  #50 (line in Coconut source)
from prelude.Linear.Metric import norm  #50 (line in Coconut source)
from prelude.Linear.Metric import signorm  #50 (line in Coconut source)
from prelude.Linear.V2 import V2  #51 (line in Coconut source)
from prelude.Linear.V2 import perp  #51 (line in Coconut source)


class OffsetOpts(_coconut.typing.NamedTuple("OffsetOpts", [("offsetJoin", 'LineJoin'), ("offsetMiterLimit", 'float'), ("offsetEpsilon", 'float')])):  #54 (line in Coconut source)
    """
    data OffsetOpts d = OffsetOpts { _offsetJoin :: LineJoin, _offsetMiterLimit, _offsetEpsilon :: d }
    -- a curve's offset may be wrong by epsilon times the distance
    """  #62 (line in Coconut source)


    __slots__ = ()  #54 (line in Coconut source)
    _coconut_is_data = True  #54 (line in Coconut source)
    __match_args__ = ('offsetJoin', 'offsetMiterLimit', 'offsetEpsilon')  #54 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #54 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #54 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #54 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #54 (line in Coconut source)
    def __eq__(self, other):  #54 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #54 (line in Coconut source)
    def __hash__(self):  #54 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #54 (line in Coconut source)
    if not TYPE_CHECKING:  #54 (line in Coconut source)
        offsetJoin: LineJoin  #54 (line in Coconut source)
        offsetMiterLimit: float  #54 (line in Coconut source)
        offsetEpsilon: float  #54 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #54 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #54 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #54 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #54 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #54 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (offsetJoin, offsetMiterLimit, offsetEpsilon,) = _coconut.data_field_getters(3)  #54 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #54 (line in Coconut source)
    def __new__(cls,  #54 (line in Coconut source)
        offsetJoin: LineJoin=LineJoinMiter(),  #55 (line in Coconut source)
        offsetMiterLimit: float=10,  #56 (line in Coconut source)
        offsetEpsilon: float=0.01):  #57 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (offsetJoin, offsetMiterLimit, offsetEpsilon))  #54 (line in Coconut source)
    if not TYPE_CHECKING:  #54 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2]}  #54 (line in Coconut source)
        _field_defaults = {"offsetJoin": __new__.__defaults__[0], "offsetMiterLimit": __new__.__defaults__[1], "offsetEpsilon": __new__.__defaults__[2]}  #54 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('offsetJoin', 'offsetMiterLimit', 'offsetEpsilon'))  #54 (line in Coconut source)

class ExpandOpts(_coconut.typing.NamedTuple("ExpandOpts", [("expandJoin", 'LineJoin'), ("expandMiterLimit", 'float'), ("expandCap", 'LineCap'), ("expandEpsilon", 'float')])):  #65 (line in Coconut source)
    """
    data ExpandOpts d = ExpandOpts
        { _expandJoin :: LineJoin, _expandMiterLimit :: d, _expandCap :: LineCap, _expandEpsilon :: d }
    """  #74 (line in Coconut source)


    __slots__ = ()  #65 (line in Coconut source)
    _coconut_is_data = True  #65 (line in Coconut source)
    __match_args__ = ('expandJoin', 'expandMiterLimit', 'expandCap', 'expandEpsilon')  #65 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #65 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #65 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #65 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #65 (line in Coconut source)
    def __eq__(self, other):  #65 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #65 (line in Coconut source)
    def __hash__(self):  #65 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #65 (line in Coconut source)
    if not TYPE_CHECKING:  #65 (line in Coconut source)
        expandJoin: LineJoin  #65 (line in Coconut source)
        expandMiterLimit: float  #65 (line in Coconut source)
        expandCap: LineCap  #65 (line in Coconut source)
        expandEpsilon: float  #65 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #65 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #65 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #65 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #65 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #65 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (expandJoin, expandMiterLimit, expandCap, expandEpsilon,) = _coconut.data_field_getters(4)  #65 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #65 (line in Coconut source)
    def __new__(cls,  #65 (line in Coconut source)
        expandJoin: LineJoin=LineJoinMiter(),  #66 (line in Coconut source)
        expandMiterLimit: float=10,  #67 (line in Coconut source)
        expandCap: LineCap=LineCapButt(),  #68 (line in Coconut source)
        expandEpsilon: float=0.01):  #69 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (expandJoin, expandMiterLimit, expandCap, expandEpsilon))  #65 (line in Coconut source)
    if not TYPE_CHECKING:  #65 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2], 3: __new__.__defaults__[3]}  #65 (line in Coconut source)
        _field_defaults = {"expandJoin": __new__.__defaults__[0], "expandMiterLimit": __new__.__defaults__[1], "expandCap": __new__.__defaults__[2], "expandEpsilon": __new__.__defaults__[3]}  #65 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('expandJoin', 'expandMiterLimit', 'expandCap', 'expandEpsilon'))  #65 (line in Coconut source)

@_coconut_tco  #77 (line in Coconut source)
def _field(name: str) -> T.Any:  #77 (line in Coconut source)
    return _coconut_tail_call_of(lens)(  #77 (line in Coconut source)
        lambda opts: getattr(opts, name), lambda opts, x: opts._replace(**{name: x}))  #78 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_field)  #77 (line in Coconut source)


offsetJoin = _field("offsetJoin")  #82 (line in Coconut source)
offsetMiterLimit = _field("offsetMiterLimit")  #83 (line in Coconut source)
offsetEpsilon = _field("offsetEpsilon")  #84 (line in Coconut source)
expandJoin = _field("expandJoin")  #85 (line in Coconut source)
expandMiterLimit = _field("expandMiterLimit")  #86 (line in Coconut source)
expandCap = _field("expandCap")  #87 (line in Coconut source)
expandEpsilon = _field("expandEpsilon")  #88 (line in Coconut source)


# segments:


def _right(*vs: Vector) -> Vector:  #94 (line in Coconut source)
    """What's to the right of the first of some vectors that has a direction."""  #95 (line in Coconut source)
    v = next((v for v in vs if norm(v) > 1e-12), V2(0, 0))  #96 (line in Coconut source)
    return -signorm(perp(v))  #97 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_right)  #94 (line in Coconut source)


@_coconut_tco  #100 (line in Coconut source)
def offsetSegment(epsilon: float, r: float, segment: Segment) -> Located[Trail]:  #100 (line in Coconut source)
    """
    offsetSegment :: RealFloat n => n -> n -> Segment Closed V2 n -> Located (Trail V2 n)
    -- how far off it may be (in terms of the distance), the distance, and
    --  what starts at the origin
    """  #105 (line in Coconut source)
    start, pieces = _offset(epsilon, r, 24, segment)  #106 (line in Coconut source)
    return _coconut_tail_call_of(at)(trailFromSegments(pieces), P(start))  #107 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(offsetSegment)  #100 (line in Coconut source)


if TYPE_CHECKING:  #110 (line in Coconut source)
    def _offset(epsilon: float, r: float, tries: int, segment: Segment) -> (_coconut.typing.Tuple[Vector, T.List[Segment]]):  #110 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #110 (line in Coconut source)
            if _coconut.isinstance(segment, _coconut.unhandled_data_type(Linear, 1)[0] or Linear) or _coconut.isinstance(segment, _coconut.unhandled_data_type(Cubic, 3)[0] or Cubic):  #110 (line in Coconut source)
                pass  #110 (line in Coconut source)
            else:  #110 (line in Coconut source)
                _coconut.match_must_be_total(segment)  #110 (line in Coconut source)
        _coconut_case_fields_0 = _coconut_match_fields(None, Linear, 'Linear', 1)  # type: _coconut_matched_fields  #112 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Cubic, 'Cubic', 3)  # type: _coconut_matched_fields  #113 (line in Coconut source)
        if _coconut.isinstance(segment, Linear):  #112 (line in Coconut source)
            v = _coconut.fields_of(Linear)(segment)[0]  #112 (line in Coconut source)
            _coconut_case_segment_0 = segment  #112 (line in Coconut source)
            return (_right(v) * r, [_coconut_case_segment_0,])  #112 (line in Coconut source)
        if _coconut.isinstance(segment, Cubic):  #113 (line in Coconut source)
            a = _coconut.fields_of(Cubic)(segment)[0]  #113 (line in Coconut source)
            b = _coconut.fields_of(Cubic)(segment)[1]  #113 (line in Coconut source)
            c = _coconut.fields_of(Cubic)(segment)[2]  #113 (line in Coconut source)
            _coconut_case_segment_1 = segment  #113 (line in Coconut source)
            start, end = _right(a, b, c) * r, _right(c - b, c - a, c) * r  #114 (line in Coconut source)
            halves = splitAtParam(_coconut_case_segment_1, 0.5)  #115 (line in Coconut source)
            offset = c + end - start  #116 (line in Coconut source)
            single = (lambda f: bezier3(  #117 (line in Coconut source)
                a * f, (b - c) * f + offset, offset))(  #118 (line in Coconut source)
                _factor(r, radiusOfCurvature(_coconut_case_segment_1, 0.5)))  #117 (line in Coconut source)

            @_coconut_tco  #121 (line in Coconut source)
            def far(t: float) -> float:  #121 (line in Coconut source)
                _, after = splitAtParam(_coconut_case_segment_1, t)  #122 (line in Coconut source)
                wanted = atParam(_coconut_case_segment_1, t) + _right(*after) * r  #123 (line in Coconut source)
                return _coconut_tail_call_of(distance)(atParam(single, t) + start, wanted)  #124 (line in Coconut source)

            if not TYPE_CHECKING: _coconut_lazy_annotate_def(far, None, lambda: {"float": lambda: float})  #121 (line in Coconut source)


            if not tries or all((far(t) < epsilon * abs(r) for t in (0.25, 0.5, 0.75))):  #126 (line in Coconut source)
                return (start, [single,])  #127 (line in Coconut source)
            return (  #128 (line in Coconut source)
                start, [  #129 (line in Coconut source)
                    piece  #131 (line in Coconut source)
                    for half in halves  #132 (line in Coconut source)
                    for piece in _offset(epsilon, r, tries - 1, half)[1]])  #133 (line in Coconut source)


        raise _coconut.NotImplementedError  #110 (line in Coconut source)
else:  #110 (line in Coconut source)
    @_coconut_match_params('0 epsilon, r, tries, segment', {"epsilon": 'float', "r": 'float', "tries": 'int', "segment": 'Segment', "return": '(_coconut.typing.Tuple[Vector, T.List[Segment]])'})  #110 (line in Coconut source)
    def _offset(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #110 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #110 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #110 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #110 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #110 (line in Coconut source)
        if not _coconut_match_check_0:  #112 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #112 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ("r" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("segment" in _coconut_match_kwargs)):  #112 (line in Coconut source)
                _coconut_match_set_name_r = _coconut_match_args[1]  #112 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("segment")  #112 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, Linear):  #112 (line in Coconut source)
                    _coconut_match_set_name_segment = _coconut_match_temp_0  #112 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_fields(_coconut_match_temp_0, Linear, 'Linear', 1)  # type: _coconut_matched_fields  #112 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #112 (line in Coconut source)
                        _coconut_match_set_name_v = _coconut_match_temp_1[0]  #112 (line in Coconut source)
                        if not _coconut_match_kwargs:  #112 (line in Coconut source)
                            _coconut_match_check_0 = True  #112 (line in Coconut source)
            if _coconut_match_check_0:  #112 (line in Coconut source)
                r = _coconut_match_set_name_r  #112 (line in Coconut source)
                segment = _coconut_match_set_name_segment  #112 (line in Coconut source)
                v = _coconut_match_set_name_v  #112 (line in Coconut source)

                return (_right(v) * r, [segment,])  #112 (line in Coconut source)

        if not _coconut_match_check_0:  #113 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #113 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len <= 4) and ((_coconut_match_args_len > 0) != ("epsilon" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("r" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("tries" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("segment" in _coconut_match_kwargs)):  #113 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("epsilon")  #113 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("r")  #113 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("tries")  #113 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("segment")  #113 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_5, Cubic):  #113 (line in Coconut source)
                    _coconut_match_set_name_epsilon = _coconut_match_temp_2  #113 (line in Coconut source)
                    _coconut_match_set_name_r = _coconut_match_temp_3  #113 (line in Coconut source)
                    _coconut_match_set_name_tries = _coconut_match_temp_4  #113 (line in Coconut source)
                    _coconut_match_set_name_segment = _coconut_match_temp_5  #113 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_fields(_coconut_match_temp_5, Cubic, 'Cubic', 3)  # type: _coconut_matched_fields  #113 (line in Coconut source)
                    if _coconut_match_temp_6 is not None:  #113 (line in Coconut source)
                        _coconut_match_set_name_a = _coconut_match_temp_6[0]  #113 (line in Coconut source)
                        _coconut_match_set_name_b = _coconut_match_temp_6[1]  #113 (line in Coconut source)
                        _coconut_match_set_name_c = _coconut_match_temp_6[2]  #113 (line in Coconut source)
                        if not _coconut_match_kwargs:  #113 (line in Coconut source)
                            _coconut_match_check_0 = True  #113 (line in Coconut source)
            if _coconut_match_check_0:  #113 (line in Coconut source)
                epsilon = _coconut_match_set_name_epsilon  #113 (line in Coconut source)
                r = _coconut_match_set_name_r  #113 (line in Coconut source)
                tries = _coconut_match_set_name_tries  #113 (line in Coconut source)
                segment = _coconut_match_set_name_segment  #113 (line in Coconut source)
                a = _coconut_match_set_name_a  #113 (line in Coconut source)
                b = _coconut_match_set_name_b  #113 (line in Coconut source)
                c = _coconut_match_set_name_c  #113 (line in Coconut source)

                start, end = _right(a, b, c) * r, _right(c - b, c - a, c) * r  #114 (line in Coconut source)
                halves = splitAtParam(segment, 0.5)  #115 (line in Coconut source)
                offset = c + end - start  #116 (line in Coconut source)
                single = (lambda f: bezier3(  #117 (line in Coconut source)
                    a * f, (b - c) * f + offset, offset))(  #118 (line in Coconut source)
                    _factor(r, radiusOfCurvature(segment, 0.5)))  #117 (line in Coconut source)

                @_coconut_tco  #121 (line in Coconut source)
                def far(t: float) -> float:  #121 (line in Coconut source)
                    _, after = splitAtParam(segment, t)  #122 (line in Coconut source)
                    wanted = atParam(segment, t) + _right(*after) * r  #123 (line in Coconut source)
                    return _coconut_tail_call_of(distance)(atParam(single, t) + start, wanted)  #124 (line in Coconut source)

                if not TYPE_CHECKING: _coconut_lazy_annotate_def(far, None, lambda: {"float": lambda: float})  #121 (line in Coconut source)


                if not tries or all((far(t) < epsilon * abs(r) for t in (0.25, 0.5, 0.75))):  #126 (line in Coconut source)
                    return (start, [single,])  #127 (line in Coconut source)
                return (start, [  #129 (line in Coconut source)
                        piece  #131 (line in Coconut source)
                        for half in halves  #132 (line in Coconut source)
                        for piece in _offset(epsilon, r, tries - 1, half)[1]])  #133 (line in Coconut source)



        if _coconut_match_check_0 is False:  #110 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _offset:', _coconut_match_args, _coconut_match_kwargs)  #110 (line in Coconut source)




if TYPE_CHECKING:  #138 (line in Coconut source)
    def _factor(r: float, radius: PosInf[float]) -> float:  #138 (line in Coconut source)
        """How much longer a curve is at a distance from it."""  #138 (line in Coconut source)

        _coconut_case_fields_2 = _coconut_match_fields(None, PosFinite, 'PosFinite', 1)  # type: _coconut_matched_fields  #141 (line in Coconut source)
        if _coconut.isinstance(radius, PosFinite):  #141 (line in Coconut source)
            _coconut_case_radius_0 = _coconut.fields_of(PosFinite)(radius)[0]  #141 (line in Coconut source)
            if _coconut_case_radius_0:  #141 (line in Coconut source)
                return 1 + r / _coconut_case_radius_0  #141 (line in Coconut source)
        return 1  #142 (line in Coconut source)


# trails:


else:  #138 (line in Coconut source)
    @_coconut_match_params('2 r, radius', {"r": 'float', "radius": 'PosInf[float]', "return": 'float'})  #138 (line in Coconut source)
    def _factor(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #138 (line in Coconut source)
        """How much longer a curve is at a distance from it."""  #138 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #138 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #138 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #138 (line in Coconut source)
        if not _coconut_match_check_1:  #141 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("r" not in _coconut_match_kwargs):  #141 (line in Coconut source)
                _coconut_match_set_name_r = _coconut_match_args[0]  #141 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[1]  #141 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_7, PosFinite):  #141 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_fields(_coconut_match_temp_7, PosFinite, 'PosFinite', 1)  # type: _coconut_matched_fields  #141 (line in Coconut source)
                    if _coconut_match_temp_8 is not None:  #141 (line in Coconut source)
                        _coconut_match_set_name_radius = _coconut_match_temp_8[0]  #141 (line in Coconut source)
                        if not _coconut_match_kwargs:  #141 (line in Coconut source)
                            _coconut_match_check_1 = True  #141 (line in Coconut source)
            if _coconut_match_check_1:  #141 (line in Coconut source)
                r = _coconut_match_set_name_r  #141 (line in Coconut source)
                radius = _coconut_match_set_name_radius  #141 (line in Coconut source)
                if radius:  #141 (line in Coconut source)

                    return 1 + r / radius  #141 (line in Coconut source)
                else:  #141 (line in Coconut source)
                    _coconut_match_check_1 = False  #141 (line in Coconut source)

        if not _coconut_match_check_1:  #142 (line in Coconut source)
            if _coconut_match_args_len == 2:  #142 (line in Coconut source)
                if not _coconut_match_kwargs:  #142 (line in Coconut source)
                    _coconut_match_check_1 = True  #142 (line in Coconut source)
            if _coconut_match_check_1:  #142 (line in Coconut source)

                return 1  #142 (line in Coconut source)






        if _coconut_match_check_1 is False:  #138 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _factor:', _coconut_match_args, _coconut_match_kwargs)  #138 (line in Coconut source)




@_coconut_tco  #148 (line in Coconut source)
def _joined(  #148 (line in Coconut source)
    join: LineJoin,  #149 (line in Coconut source)
    limit: float,  #150 (line in Coconut source)
    r: float,  #151 (line in Coconut source)
    corner: Point,  #152 (line in Coconut source)
    p: Point,  #153 (line in Coconut source)
    q: Point  #154 (line in Coconut source)
    ) -> T.List[Segment]:  #155 (line in Coconut source)
    """From p to q, which are both at a distance of r from the corner."""  #156 (line in Coconut source)
    before, after = p.unP - corner.unP, q.unP - corner.unP  #157 (line in Coconut source)
# (when it goes straight back, both sides are outside)
    outside = cross2(before, after) / r > -1e-9 * abs(r)  #159 (line in Coconut source)
    _coconut_case_match_to_0 = join  #160 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #161 (line in Coconut source)
    if TYPE_CHECKING:  #161 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #161 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, LineJoinRound):  #161 (line in Coconut source)
        _coconut_match_temp_9 = _coconut_match_fields(_coconut_case_match_to_0, LineJoinRound, 'LineJoinRound', 0)  # type: _coconut_matched_fields  #161 (line in Coconut source)
        if _coconut_match_temp_9 is not None:  #161 (line in Coconut source)
            _coconut_case_match_check_0 = True  #161 (line in Coconut source)
    if _coconut_case_match_check_0 and not (outside):  #161 (line in Coconut source)
        _coconut_case_match_check_0 = False  #161 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #161 (line in Coconut source)
        if TYPE_CHECKING:  #161 (line in Coconut source)
            assert outside  #161 (line in Coconut source)
        return _coconut_tail_call_of(_arc)(r, corner, p, q)  #162 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #163 (line in Coconut source)
        if TYPE_CHECKING:  #163 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #163 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, LineJoinMiter):  #163 (line in Coconut source)
            _coconut_match_temp_10 = _coconut_match_fields(_coconut_case_match_to_0, LineJoinMiter, 'LineJoinMiter', 0)  # type: _coconut_matched_fields  #163 (line in Coconut source)
            if _coconut_match_temp_10 is not None:  #163 (line in Coconut source)
                _coconut_case_match_check_0 = True  #163 (line in Coconut source)
        if _coconut_case_match_check_0 and not (outside):  #163 (line in Coconut source)
            _coconut_case_match_check_0 = False  #163 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #163 (line in Coconut source)
            if TYPE_CHECKING:  #163 (line in Coconut source)
                assert outside  #163 (line in Coconut source)
            middle = before + after  #165 (line in Coconut source)
            tip = corner.unP + middle * (  #166 (line in Coconut source)
                2 * r * r / (middle.x * middle.x + middle.y * middle.y or 1))  #167 (line in Coconut source)
            return (  #169 (line in Coconut source)
                [straight(tip - p.unP), straight(q.unP - tip)]  #170 (line in Coconut source)
                if norm(middle) > 1e-9 * abs(r) and distance(tip, q.unP) <= abs(  #171 (line in Coconut source)
                    limit * r)  #172 (line in Coconut source)
                else [straight(q.unP - p.unP),])  #174 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #176 (line in Coconut source)
        return [straight(q.unP - p.unP),]  #177 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_joined)  #148 (line in Coconut source)


def _arc(r: float, center: Point, p: Point, q: Point) -> T.List[Segment]:  #180 (line in Coconut source)
    """Around a point, counterclockwise if r is positive."""  #181 (line in Coconut source)
    start, end = dirBetween(center, p), dirBetween(center, q)  #182 (line in Coconut source)
    sweep = (  #183 (line in Coconut source)
        normalizeAngle(_get_theta(end) - _get_theta(start))  #184 (line in Coconut source)
        if r > 0  #185 (line in Coconut source)
        else -normalizeAngle(_get_theta(start) - _get_theta(end)))  #186 (line in Coconut source)
    return list(scale(abs(r), arcT(start, sweep)).segments)  #188 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_arc)  #180 (line in Coconut source)


@_coconut_tco  #191 (line in Coconut source)
def _offset_trail(  #191 (line in Coconut source)
    join: LineJoin,  #192 (line in Coconut source)
    limit: float,  #193 (line in Coconut source)
    epsilon: float,  #194 (line in Coconut source)
    r: float,  #195 (line in Coconut source)
    trail: Located[Trail]  #196 (line in Coconut source)
    ) -> Located[Trail]:  #197 (line in Coconut source)
    segments = trailLocSegments(trail)  #198 (line in Coconut source)
    if not segments:  #199 (line in Coconut source)
        return trail  #200 (line in Coconut source)
    loop = isLoop(trail)  #201 (line in Coconut source)
    parts = [  #202 (line in Coconut source)
        (x.loc, x.loc.unP + start, pieces)  #203 (line in Coconut source)
        for x in segments  #204 (line in Coconut source)
        for start, pieces in [_offset(epsilon, r, 24, x.unLoc),]]  #205 (line in Coconut source)
    _, first, _ = parts[0]  #207 (line in Coconut source)

    def connected(part: (_coconut.typing.Tuple[Point, Vector, T.List[Segment]]), after: (_coconut.typing.Tuple[Point, Vector, T.List[Segment]])) -> T.List[Segment]:  #209 (line in Coconut source)
        _, start, pieces = part  #210 (line in Coconut source)
        corner, target, _ = after  #211 (line in Coconut source)
        end = start + sum((atEnd(piece) for piece in pieces), V2(0, 0))  #212 (line in Coconut source)
        return pieces + (  #213 (line in Coconut source)
            _joined(join, limit, r, corner, P(end), P(target))  #214 (line in Coconut source)
            if distance(end, target) > epsilon * 1e-3  #215 (line in Coconut source)
            else [])  #216 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(connected, None, lambda: {"_coconut": lambda: _coconut, "Point": lambda: Point, "Vector": lambda: Vector, "T": lambda: T, "Segment": lambda: Segment})  #209 (line in Coconut source)


    followers = [*parts[1:], parts[0]] if loop else parts[1:]  #219 (line in Coconut source)
    line = trailFromSegments(flatten([  #220 (line in Coconut source)
        *starmap(connected, zip(parts, followers)), *([] if loop else [parts[-1][2],])]))  #221 (line in Coconut source)
    return _coconut_tail_call_of(at)(glueTrail(line) if loop else line, P(first))  #223 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_offset_trail)  #191 (line in Coconut source)


@_coconut_tco  #226 (line in Coconut source)
def offsetTrail(r: float, trail: T.Any) -> Located[Trail]:  #226 (line in Coconut source)
    """
    offsetTrail :: RealFloat n => n -> Located (Trail V2 n) -> Located (Trail V2 n)
    """  #229 (line in Coconut source)
    return _coconut_tail_call_of(offsetTrail_)(OffsetOpts(), r, trail)  #230 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(offsetTrail)  #226 (line in Coconut source)


@_coconut_tco  #233 (line in Coconut source)
def offsetTrail_(opts: OffsetOpts, r: float, trail: T.Any) -> Located[Trail]:  #233 (line in Coconut source)
    """
    offsetTrail' :: RealFloat n => OffsetOpts n -> n -> Located (Trail V2 n) -> Located (Trail V2 n)
    """  #236 (line in Coconut source)
    return _coconut_tail_call_of(_offset_trail)(*opts, r, toLocTrail(trail))  #237 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(offsetTrail_)  #233 (line in Coconut source)


@_coconut_tco  #240 (line in Coconut source)
def offsetPath(r: float, path: T.Any) -> Path:  #240 (line in Coconut source)
    """
    offsetPath :: RealFloat n => n -> Path V2 n -> Path V2 n
    """  #243 (line in Coconut source)
    return _coconut_tail_call_of(offsetPath_)(OffsetOpts(), r, path)  #244 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(offsetPath)  #240 (line in Coconut source)


@_coconut_tco  #247 (line in Coconut source)
def offsetPath_(opts: OffsetOpts, r: float, path: T.Any) -> Path:  #247 (line in Coconut source)
    """
    offsetPath' :: RealFloat n => OffsetOpts n -> n -> Path V2 n -> Path V2 n
    """  #250 (line in Coconut source)
    return _coconut_tail_call_of(Path)(tuple((offsetTrail_(opts, r, trail) for trail in toPath(path).trails)))  #251 (line in Coconut source)


# outlines:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(offsetPath_)  #247 (line in Coconut source)


if TYPE_CHECKING:  #257 (line in Coconut source)
    @_coconut_tco  #257 (line in Coconut source)
    def _cap(cap: LineCap, r: float, end: Point, p: Point, q: Point) -> T.List[Segment]:  #257 (line in Coconut source)
        """From p to q, around the end of a line."""  #257 (line in Coconut source)

        _coconut_case_fields_3 = _coconut_match_fields(None, LineCapButt, 'LineCapButt', 0)  # type: _coconut_matched_fields  #260 (line in Coconut source)
        _coconut_case_fields_4 = _coconut_match_fields(None, LineCapRound, 'LineCapRound', 0)  # type: _coconut_matched_fields  #261 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(LineCapButt, _coconut.typing.cast(LineCapButt, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #260 (line in Coconut source)
        if _coconut.is_instance(cap, _coconut_case_instance_0):  #260 (line in Coconut source)
            return [straight(q.unP - p.unP),]  #260 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(LineCapRound, _coconut.typing.cast(LineCapRound, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #261 (line in Coconut source)
        if _coconut.is_instance(cap, _coconut_case_instance_1):  #261 (line in Coconut source)
            return _arc(r, end, p, q)  #261 (line in Coconut source)
        beyond = perp(p.unP - end.unP)  #263 (line in Coconut source)
        return [straight(beyond), straight(q.unP - p.unP), straight(-beyond)]  #264 (line in Coconut source)


else:  #257 (line in Coconut source)
    @_coconut_tco  #257 (line in Coconut source)
    @_coconut_match_params('1 cap, r, end, p, q', {"cap": 'LineCap', "r": 'float', "end": 'Point', "p": 'Point', "q": 'Point', "return": 'T.List[Segment]'})  #258 (line in Coconut source)
    def _cap(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #257 (line in Coconut source)
        """From p to q, around the end of a line."""  #257 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #257 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #257 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #257 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #257 (line in Coconut source)
        if not _coconut_match_check_2:  #260 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #260 (line in Coconut source)
            if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 5) and ((_coconut_match_args_len > 3) != ("p" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 4) != ("q" in _coconut_match_kwargs)):  #260 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[0]  #260 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("p")  #260 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[4] if _coconut_match_args_len > 4 else _coconut_match_kwargs.pop("q")  #260 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_11, LineCapButt):  #260 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_fields(_coconut_match_temp_11, LineCapButt, 'LineCapButt', 0)  # type: _coconut_matched_fields  #260 (line in Coconut source)
                    _coconut_match_set_name_p = _coconut_match_temp_12  #260 (line in Coconut source)
                    _coconut_match_set_name_q = _coconut_match_temp_13  #260 (line in Coconut source)
                    if _coconut_match_temp_14 is not None:  #260 (line in Coconut source)
                        if not _coconut_match_kwargs:  #260 (line in Coconut source)
                            _coconut_match_check_2 = True  #260 (line in Coconut source)
            if _coconut_match_check_2:  #260 (line in Coconut source)
                p = _coconut_match_set_name_p  #260 (line in Coconut source)
                q = _coconut_match_set_name_q  #260 (line in Coconut source)

                return [straight(q.unP - p.unP),]  #260 (line in Coconut source)

        if not _coconut_match_check_2:  #261 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #261 (line in Coconut source)
            if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 5) and ((_coconut_match_args_len > 1) != ("r" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("end" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("p" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 4) != ("q" in _coconut_match_kwargs)):  #261 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[0]  #261 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("r")  #261 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("end")  #261 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("p")  #261 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[4] if _coconut_match_args_len > 4 else _coconut_match_kwargs.pop("q")  #261 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_15, LineCapRound):  #261 (line in Coconut source)
                    _coconut_match_temp_20 = _coconut_match_fields(_coconut_match_temp_15, LineCapRound, 'LineCapRound', 0)  # type: _coconut_matched_fields  #261 (line in Coconut source)
                    _coconut_match_set_name_r = _coconut_match_temp_16  #261 (line in Coconut source)
                    _coconut_match_set_name_end = _coconut_match_temp_17  #261 (line in Coconut source)
                    _coconut_match_set_name_p = _coconut_match_temp_18  #261 (line in Coconut source)
                    _coconut_match_set_name_q = _coconut_match_temp_19  #261 (line in Coconut source)
                    if _coconut_match_temp_20 is not None:  #261 (line in Coconut source)
                        if not _coconut_match_kwargs:  #261 (line in Coconut source)
                            _coconut_match_check_2 = True  #261 (line in Coconut source)
            if _coconut_match_check_2:  #261 (line in Coconut source)
                r = _coconut_match_set_name_r  #261 (line in Coconut source)
                end = _coconut_match_set_name_end  #261 (line in Coconut source)
                p = _coconut_match_set_name_p  #261 (line in Coconut source)
                q = _coconut_match_set_name_q  #261 (line in Coconut source)

                return _coconut_tail_call_of(_arc)(r, end, p, q)  #261 (line in Coconut source)

        if not _coconut_match_check_2:  #262 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #262 (line in Coconut source)
            if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 5) and ((_coconut_match_args_len > 2) != ("end" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("p" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 4) != ("q" in _coconut_match_kwargs)):  #262 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("end")  #262 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("p")  #262 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[4] if _coconut_match_args_len > 4 else _coconut_match_kwargs.pop("q")  #262 (line in Coconut source)
                _coconut_match_set_name_end = _coconut_match_temp_21  #262 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_22  #262 (line in Coconut source)
                _coconut_match_set_name_q = _coconut_match_temp_23  #262 (line in Coconut source)
                if not _coconut_match_kwargs:  #262 (line in Coconut source)
                    _coconut_match_check_2 = True  #262 (line in Coconut source)
            if _coconut_match_check_2:  #262 (line in Coconut source)
                end = _coconut_match_set_name_end  #262 (line in Coconut source)
                p = _coconut_match_set_name_p  #262 (line in Coconut source)
                q = _coconut_match_set_name_q  #262 (line in Coconut source)

                beyond = perp(p.unP - end.unP)  #263 (line in Coconut source)
                return [straight(beyond), straight(q.unP - p.unP), straight(-beyond)]  #264 (line in Coconut source)



        if _coconut_match_check_2 is False:  #257 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _cap:', _coconut_match_args, _coconut_match_kwargs)  #257 (line in Coconut source)




@_coconut_tco  #267 (line in Coconut source)
def expandTrail(r: float, trail: T.Any) -> Path:  #267 (line in Coconut source)
    """
    expandTrail :: RealFloat n => n -> Located (Trail V2 n) -> Path V2 n
    -- everything that's as close as that, if it's filled with Winding
    """  #271 (line in Coconut source)
    return _coconut_tail_call_of(expandTrail_)(ExpandOpts(), r, trail)  #272 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(expandTrail)  #267 (line in Coconut source)


@_coconut_tco  #275 (line in Coconut source)
def expandTrail_(opts: ExpandOpts, r: float, trail: T.Any) -> Path:  #275 (line in Coconut source)
    """
    expandTrail' :: RealFloat n => ExpandOpts n -> n -> Located (Trail V2 n) -> Path V2 n
    """  #278 (line in Coconut source)
    assert r >= 0, "expandTrail_: a negative distance"  #279 (line in Coconut source)
    located = toLocTrail(trail)  #280 (line in Coconut source)
    sides = [  #281 (line in Coconut source)
        _offset_trail(  #282 (line in Coconut source)
            opts.expandJoin, opts.expandMiterLimit, opts.expandEpsilon, side, located)  #283 (line in Coconut source)
        for side in (r, -r)]  #285 (line in Coconut source)
    right, left = sides  #287 (line in Coconut source)
    if isLoop(located):  #288 (line in Coconut source)
        return _coconut_tail_call_of(Path)((right, reverseDomain(left)))  #289 (line in Coconut source)
    outline = [  #290 (line in Coconut source)
        *_cap(opts.expandCap, r, atStart(located), atStart(left), atStart(right)),  #291 (line in Coconut source)
        *right.unLoc.segments,  #292 (line in Coconut source)
        *_cap(opts.expandCap, r, atEnd(located), atEnd(right), atEnd(left)),  #293 (line in Coconut source)
        *reverseDomain(left).unLoc.segments]  #294 (line in Coconut source)
    return _coconut_tail_call_of(toPath)(at(glueTrail(trailFromSegments(outline)), atStart(left)))  #296 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(expandTrail_)  #275 (line in Coconut source)


@_coconut_tco  #299 (line in Coconut source)
def expandPath(r: float, path: T.Any) -> Path:  #299 (line in Coconut source)
    """
    expandPath :: RealFloat n => n -> Path V2 n -> Path V2 n
    """  #302 (line in Coconut source)
    return _coconut_tail_call_of(expandPath_)(ExpandOpts(), r, path)  #303 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(expandPath)  #299 (line in Coconut source)


@_coconut_tco  #306 (line in Coconut source)
def expandPath_(opts: ExpandOpts, r: float, path: T.Any) -> Path:  #306 (line in Coconut source)
    """
    expandPath' :: RealFloat n => ExpandOpts n -> n -> Path V2 n -> Path V2 n
    """  #309 (line in Coconut source)
    return _coconut_tail_call_of(Path)(  #310 (line in Coconut source)
        tuple(  #311 (line in Coconut source)
            (x  #312 (line in Coconut source)
            for trail in toPath(path).trails  #313 (line in Coconut source)
            for x in expandTrail_(opts, r, trail).trails)))  #314 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(expandPath_)  #306 (line in Coconut source)


__all__ = [  #319 (line in Coconut source)
    "offsetSegment",  #320 (line in Coconut source)
    "OffsetOpts",  #321 (line in Coconut source)
    "offsetJoin",  #322 (line in Coconut source)
    "offsetMiterLimit",  #323 (line in Coconut source)
    "offsetEpsilon",  #324 (line in Coconut source)
    "offsetTrail",  #325 (line in Coconut source)
    "offsetTrail_",  #326 (line in Coconut source)
    "offsetPath",  #327 (line in Coconut source)
    "offsetPath_",  #328 (line in Coconut source)
    "ExpandOpts",  #329 (line in Coconut source)
    "expandJoin",  #330 (line in Coconut source)
    "expandMiterLimit",  #331 (line in Coconut source)
    "expandCap",  #332 (line in Coconut source)
    "expandEpsilon",  #333 (line in Coconut source)
    "expandTrail",  #334 (line in Coconut source)
    "expandTrail_",  #335 (line in Coconut source)
    "expandPath",  #336 (line in Coconut source)
    "expandPath_"]  #337 (line in Coconut source)
