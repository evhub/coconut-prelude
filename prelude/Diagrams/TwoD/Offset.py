#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x847c72c7

# Compiled with Coconut version 3.4.0-post_dev138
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
    _coconut_header_info = ('3.4.0-post_dev138', '39', True)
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
            # (pickling what the header defines needs the name that other processes can import it by)
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-2])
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


class OffsetOpts(_coconut.NamedTuple("OffsetOpts", [("offsetJoin", 'LineJoin'), ("offsetMiterLimit", 'float'), ("offsetEpsilon", 'float')])):  #54 (line in Coconut source)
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
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #54 (line in Coconut source)
    def __hash__(self):  #54 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #54 (line in Coconut source)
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

class ExpandOpts(_coconut.NamedTuple("ExpandOpts", [("expandJoin", 'LineJoin'), ("expandMiterLimit", 'float'), ("expandCap", 'LineCap'), ("expandEpsilon", 'float')])):  #65 (line in Coconut source)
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
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #65 (line in Coconut source)
    def __hash__(self):  #65 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #65 (line in Coconut source)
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
        _coconut_case_fields_0 = _coconut_match_fields(None, Linear, 'Linear', 1)  # type: _coconut_matched_fields  #117 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Cubic, 'Cubic', 3)  # type: _coconut_matched_fields  #118 (line in Coconut source)
        if _coconut.isinstance(segment, Linear):  #117 (line in Coconut source)
            v = _coconut.data_fields_tuple(_coconut.fields_of(Linear)(segment))[0]  #117 (line in Coconut source)
            _coconut_case_segment_0 = segment  #117 (line in Coconut source)
            return (_right(v) * r, [_coconut_case_segment_0,])  #117 (line in Coconut source)
        if _coconut.isinstance(segment, Cubic):  #118 (line in Coconut source)
            a = _coconut.data_fields_tuple(_coconut.fields_of(Cubic)(segment))[0]  #118 (line in Coconut source)
            b = _coconut.data_fields_tuple(_coconut.fields_of(Cubic)(segment))[1]  #118 (line in Coconut source)
            c = _coconut.data_fields_tuple(_coconut.fields_of(Cubic)(segment))[2]  #118 (line in Coconut source)
            _coconut_case_segment_1 = segment  #118 (line in Coconut source)
            start, end = _right(a, b, c) * r, _right(c - b, c - a, c) * r  #119 (line in Coconut source)
            halves = splitAtParam(_coconut_case_segment_1, 0.5)  #120 (line in Coconut source)
            offset = c + end - start  #121 (line in Coconut source)
            single = (lambda f: bezier3(  #122 (line in Coconut source)
                a * f, (b - c) * f + offset, offset))(  #123 (line in Coconut source)
                _factor(r, radiusOfCurvature(_coconut_case_segment_1, 0.5)))  #122 (line in Coconut source)

            @_coconut_tco  #126 (line in Coconut source)
            def far(t: float) -> float:  #126 (line in Coconut source)
                _, after = splitAtParam(_coconut_case_segment_1, t)  #127 (line in Coconut source)
                wanted = atParam(_coconut_case_segment_1, t) + _right(*after) * r  #128 (line in Coconut source)
                return _coconut_tail_call_of(distance)(atParam(single, t) + start, wanted)  #129 (line in Coconut source)

            if not TYPE_CHECKING: _coconut_lazy_annotate_def(far, None, lambda: {"float": lambda: float})  #126 (line in Coconut source)


            if not tries or all((far(t) < epsilon * abs(r) for t in (0.25, 0.5, 0.75))):  #131 (line in Coconut source)
                return (start, [single,])  #132 (line in Coconut source)
            return (  #133 (line in Coconut source)
                start, [  #134 (line in Coconut source)
                    piece  #136 (line in Coconut source)
                    for half in halves  #137 (line in Coconut source)
                    for piece in _offset(epsilon, r, tries - 1, half)[1]])  #138 (line in Coconut source)


        raise _coconut.NotImplementedError  #110 (line in Coconut source)
else:  #110 (line in Coconut source)
    @_coconut_match_params('0 epsilon, r, tries, segment', {"epsilon": 'float', "r": 'float', "tries": 'int', "segment": 'Segment', "return": '(_coconut.typing.Tuple[Vector, T.List[Segment]])'})  #110 (line in Coconut source)
    def _offset(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #110 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #110 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #110 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #110 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #110 (line in Coconut source)
        if not _coconut_match_check_0:  #117 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #117 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ("r" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("segment" in _coconut_match_kwargs)):  #117 (line in Coconut source)
                _coconut_match_set_name_r = _coconut_match_args[1]  #117 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("segment")  #117 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, Linear if TYPE_CHECKING or _coconut_type(Linear) is _coconut_type else _coconut_checkable(Linear)):  #117 (line in Coconut source)
                    _coconut_match_set_name_segment = _coconut_match_temp_0  #117 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_fields(_coconut_match_temp_0, Linear, 'Linear', 1)  # type: _coconut_matched_fields  #117 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #117 (line in Coconut source)
                        _coconut_match_set_name_v = _coconut_match_temp_1[0]  #117 (line in Coconut source)
                        if not _coconut_match_kwargs:  #117 (line in Coconut source)
                            _coconut_match_check_0 = True  #117 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_1 is None:  #117 (line in Coconut source)
                        _coconut_match_check_0 = None  #117 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_0, Linear, 'Linear', 1, ())  #117 (line in Coconut source)
            if _coconut_match_check_0:  #117 (line in Coconut source)
                r = _coconut_match_set_name_r  #117 (line in Coconut source)
                segment = _coconut_match_set_name_segment  #117 (line in Coconut source)
                v = _coconut_match_set_name_v  #117 (line in Coconut source)

                return (_right(v) * r, [segment,])  #117 (line in Coconut source)

        if not _coconut_match_check_0:  #118 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #118 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len <= 4) and ((_coconut_match_args_len > 0) != ("epsilon" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("r" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("tries" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("segment" in _coconut_match_kwargs)):  #118 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("epsilon")  #118 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("r")  #118 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("tries")  #118 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("segment")  #118 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_5, Cubic if TYPE_CHECKING or _coconut_type(Cubic) is _coconut_type else _coconut_checkable(Cubic)):  #118 (line in Coconut source)
                    _coconut_match_set_name_epsilon = _coconut_match_temp_2  #118 (line in Coconut source)
                    _coconut_match_set_name_r = _coconut_match_temp_3  #118 (line in Coconut source)
                    _coconut_match_set_name_tries = _coconut_match_temp_4  #118 (line in Coconut source)
                    _coconut_match_set_name_segment = _coconut_match_temp_5  #118 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_fields(_coconut_match_temp_5, Cubic, 'Cubic', 3)  # type: _coconut_matched_fields  #118 (line in Coconut source)
                    if _coconut_match_temp_6 is not None:  #118 (line in Coconut source)
                        _coconut_match_set_name_a = _coconut_match_temp_6[0]  #118 (line in Coconut source)
                        _coconut_match_set_name_b = _coconut_match_temp_6[1]  #118 (line in Coconut source)
                        _coconut_match_set_name_c = _coconut_match_temp_6[2]  #118 (line in Coconut source)
                        if not _coconut_match_kwargs:  #118 (line in Coconut source)
                            _coconut_match_check_0 = True  #118 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_6 is None:  #118 (line in Coconut source)
                        _coconut_match_check_0 = None  #118 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_5, Cubic, 'Cubic', 3, ())  #118 (line in Coconut source)
            if _coconut_match_check_0:  #118 (line in Coconut source)
                epsilon = _coconut_match_set_name_epsilon  #118 (line in Coconut source)
                r = _coconut_match_set_name_r  #118 (line in Coconut source)
                tries = _coconut_match_set_name_tries  #118 (line in Coconut source)
                segment = _coconut_match_set_name_segment  #118 (line in Coconut source)
                a = _coconut_match_set_name_a  #118 (line in Coconut source)
                b = _coconut_match_set_name_b  #118 (line in Coconut source)
                c = _coconut_match_set_name_c  #118 (line in Coconut source)

                start, end = _right(a, b, c) * r, _right(c - b, c - a, c) * r  #119 (line in Coconut source)
                halves = splitAtParam(segment, 0.5)  #120 (line in Coconut source)
                offset = c + end - start  #121 (line in Coconut source)
                single = (lambda f: bezier3(  #122 (line in Coconut source)
                    a * f, (b - c) * f + offset, offset))(  #123 (line in Coconut source)
                    _factor(r, radiusOfCurvature(segment, 0.5)))  #122 (line in Coconut source)

                @_coconut_tco  #126 (line in Coconut source)
                def far(t: float) -> float:  #126 (line in Coconut source)
                    _, after = splitAtParam(segment, t)  #127 (line in Coconut source)
                    wanted = atParam(segment, t) + _right(*after) * r  #128 (line in Coconut source)
                    return _coconut_tail_call_of(distance)(atParam(single, t) + start, wanted)  #129 (line in Coconut source)

                if not TYPE_CHECKING: _coconut_lazy_annotate_def(far, None, lambda: {"float": lambda: float})  #126 (line in Coconut source)


                if not tries or all((far(t) < epsilon * abs(r) for t in (0.25, 0.5, 0.75))):  #131 (line in Coconut source)
                    return (start, [single,])  #132 (line in Coconut source)
                return (start, [  #134 (line in Coconut source)
                        piece  #136 (line in Coconut source)
                        for half in halves  #137 (line in Coconut source)
                        for piece in _offset(epsilon, r, tries - 1, half)[1]])  #138 (line in Coconut source)



        if not _coconut_match_check_0:  #110 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _offset', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #110 (line in Coconut source)




if TYPE_CHECKING:  #143 (line in Coconut source)
    def _factor(r: float, radius: PosInf[float]) -> float:  #143 (line in Coconut source)
        """How much longer a curve is at a distance from it."""  #143 (line in Coconut source)

        _coconut_case_fields_2 = _coconut_match_fields(None, PosFinite, 'PosFinite', 1)  # type: _coconut_matched_fields  #146 (line in Coconut source)
        if _coconut.isinstance(radius, PosFinite):  #146 (line in Coconut source)
            _coconut_case_radius_0 = _coconut.data_fields_tuple(_coconut.fields_of(PosFinite)(radius))[0]  #146 (line in Coconut source)
            if _coconut_case_radius_0:  #146 (line in Coconut source)
                return 1 + r / _coconut_case_radius_0  #146 (line in Coconut source)
        return 1  #147 (line in Coconut source)


# trails:


else:  #143 (line in Coconut source)
    @_coconut_match_params('2 r, radius', {"r": 'float', "radius": 'PosInf[float]', "return": 'float'})  #143 (line in Coconut source)
    def _factor(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #143 (line in Coconut source)
        """How much longer a curve is at a distance from it."""  #143 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #143 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #143 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #143 (line in Coconut source)
        if not _coconut_match_check_1:  #146 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("r" not in _coconut_match_kwargs):  #146 (line in Coconut source)
                _coconut_match_set_name_r = _coconut_match_args[0]  #146 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[1]  #146 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_7, PosFinite if TYPE_CHECKING or _coconut_type(PosFinite) is _coconut_type else _coconut_checkable(PosFinite)):  #146 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_fields(_coconut_match_temp_7, PosFinite, 'PosFinite', 1)  # type: _coconut_matched_fields  #146 (line in Coconut source)
                    if _coconut_match_temp_8 is not None:  #146 (line in Coconut source)
                        _coconut_match_set_name_radius = _coconut_match_temp_8[0]  #146 (line in Coconut source)
                        if not _coconut_match_kwargs:  #146 (line in Coconut source)
                            _coconut_match_check_1 = True  #146 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_8 is None:  #146 (line in Coconut source)
                        _coconut_match_check_1 = None  #146 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_7, PosFinite, 'PosFinite', 1, ())  #146 (line in Coconut source)
            if _coconut_match_check_1:  #146 (line in Coconut source)
                r = _coconut_match_set_name_r  #146 (line in Coconut source)
                radius = _coconut_match_set_name_radius  #146 (line in Coconut source)
                if radius:  #146 (line in Coconut source)

                    return 1 + r / radius  #146 (line in Coconut source)
                else:  #146 (line in Coconut source)
                    _coconut_match_check_1 = False  #146 (line in Coconut source)

        if not _coconut_match_check_1:  #147 (line in Coconut source)
            if _coconut_match_args_len == 2:  #147 (line in Coconut source)
                if not _coconut_match_kwargs:  #147 (line in Coconut source)
                    _coconut_match_check_1 = True  #147 (line in Coconut source)
            if _coconut_match_check_1:  #147 (line in Coconut source)

                return 1  #147 (line in Coconut source)






        if not _coconut_match_check_1:  #143 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _factor', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_1 is None and _coconut_match_left_out_1)  #143 (line in Coconut source)




@_coconut_tco  #153 (line in Coconut source)
def _joined(  #153 (line in Coconut source)
    join: LineJoin,  #154 (line in Coconut source)
    limit: float,  #155 (line in Coconut source)
    r: float,  #156 (line in Coconut source)
    corner: Point,  #157 (line in Coconut source)
    p: Point,  #158 (line in Coconut source)
    q: Point  #159 (line in Coconut source)
    ) -> T.List[Segment]:  #160 (line in Coconut source)
    """From p to q, which are both at a distance of r from the corner."""  #161 (line in Coconut source)
    before, after = p.unP - corner.unP, q.unP - corner.unP  #162 (line in Coconut source)
    # (when it goes straight back, both sides are outside)
    outside = cross2(before, after) / r > -1e-9 * abs(r)  #164 (line in Coconut source)
    _coconut_case_match_to_0 = join  #165 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #166 (line in Coconut source)
    if TYPE_CHECKING:  #166 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #166 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, LineJoinRound if TYPE_CHECKING or _coconut_type(LineJoinRound) is _coconut_type else _coconut_checkable(LineJoinRound)):  #166 (line in Coconut source)
        _coconut_match_temp_9 = _coconut_match_fields(_coconut_case_match_to_0, LineJoinRound, 'LineJoinRound', 0)  # type: _coconut_matched_fields  #166 (line in Coconut source)
        if _coconut_match_temp_9 is not None:  #166 (line in Coconut source)
            _coconut_case_match_check_0 = True  #166 (line in Coconut source)
    if _coconut_case_match_check_0 and not (outside):  #166 (line in Coconut source)
        _coconut_case_match_check_0 = False  #166 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #166 (line in Coconut source)
        if TYPE_CHECKING:  #166 (line in Coconut source)
            assert outside  #166 (line in Coconut source)
        return _coconut_tail_call_of(_arc)(r, corner, p, q)  #167 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #168 (line in Coconut source)
        if TYPE_CHECKING:  #168 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #168 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, LineJoinMiter if TYPE_CHECKING or _coconut_type(LineJoinMiter) is _coconut_type else _coconut_checkable(LineJoinMiter)):  #168 (line in Coconut source)
            _coconut_match_temp_10 = _coconut_match_fields(_coconut_case_match_to_0, LineJoinMiter, 'LineJoinMiter', 0)  # type: _coconut_matched_fields  #168 (line in Coconut source)
            if _coconut_match_temp_10 is not None:  #168 (line in Coconut source)
                _coconut_case_match_check_0 = True  #168 (line in Coconut source)
        if _coconut_case_match_check_0 and not (outside):  #168 (line in Coconut source)
            _coconut_case_match_check_0 = False  #168 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #168 (line in Coconut source)
            if TYPE_CHECKING:  #168 (line in Coconut source)
                assert outside  #168 (line in Coconut source)
            # the lines through p and q, which are perpendicular to those from the corner, meet there
            middle = before + after  #170 (line in Coconut source)
            tip = corner.unP + middle * (  #171 (line in Coconut source)
                2 * r * r / (middle.x * middle.x + middle.y * middle.y or 1))  #172 (line in Coconut source)
            return (  #174 (line in Coconut source)
                [straight(tip - p.unP), straight(q.unP - tip)]  #175 (line in Coconut source)
                if norm(middle) > 1e-9 * abs(r) and distance(tip, q.unP) <= abs(  #176 (line in Coconut source)
                    limit * r)  #177 (line in Coconut source)
                else [straight(q.unP - p.unP),])  #179 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #181 (line in Coconut source)
        return [straight(q.unP - p.unP),]  #182 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_joined)  #153 (line in Coconut source)


def _arc(r: float, center: Point, p: Point, q: Point) -> T.List[Segment]:  #185 (line in Coconut source)
    """Around a point, counterclockwise if r is positive."""  #186 (line in Coconut source)
    start, end = dirBetween(center, p), dirBetween(center, q)  #187 (line in Coconut source)
    sweep = (  #188 (line in Coconut source)
        normalizeAngle(_get_theta(end) - _get_theta(start))  #189 (line in Coconut source)
        if r > 0  #190 (line in Coconut source)
        else -normalizeAngle(_get_theta(start) - _get_theta(end)))  #191 (line in Coconut source)
    return list(scale(abs(r), arcT(start, sweep)).segments)  #193 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_arc)  #185 (line in Coconut source)


@_coconut_tco  #196 (line in Coconut source)
def _offset_trail(  #196 (line in Coconut source)
    join: LineJoin,  #197 (line in Coconut source)
    limit: float,  #198 (line in Coconut source)
    epsilon: float,  #199 (line in Coconut source)
    r: float,  #200 (line in Coconut source)
    trail: Located[Trail]  #201 (line in Coconut source)
    ) -> Located[Trail]:  #202 (line in Coconut source)
    segments = trailLocSegments(trail)  #203 (line in Coconut source)
    if not segments:  #204 (line in Coconut source)
        return trail  #205 (line in Coconut source)
    loop = isLoop(trail)  #206 (line in Coconut source)
    parts = [  #207 (line in Coconut source)
        (x.loc, x.loc.unP + start, pieces)  #208 (line in Coconut source)
        for x in segments  #209 (line in Coconut source)
        for start, pieces in [_offset(epsilon, r, 24, x.unLoc),]]  #210 (line in Coconut source)
    _, first, _ = parts[0]  #212 (line in Coconut source)

    def connected(  #214 (line in Coconut source)
        part: (_coconut.typing.Tuple[Point, Vector, T.List[Segment]]),  #215 (line in Coconut source)
        after: (_coconut.typing.Tuple[Point, Vector, T.List[Segment]])  #216 (line in Coconut source)
        ) -> T.List[Segment]:  #217 (line in Coconut source)
        _, start, pieces = part  #218 (line in Coconut source)
        corner, target, _ = after  #219 (line in Coconut source)
        end = start + sum((atEnd(piece) for piece in pieces), V2(0, 0))  #220 (line in Coconut source)
        return pieces + (  #221 (line in Coconut source)
            _joined(join, limit, r, corner, P(end), P(target))  #222 (line in Coconut source)
            if distance(end, target) > epsilon * 1e-3  #223 (line in Coconut source)
            else [])  #224 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(connected, None, lambda: {"_coconut": lambda: _coconut, "Point": lambda: Point, "Vector": lambda: Vector, "T": lambda: T, "Segment": lambda: Segment})  #214 (line in Coconut source)


    followers = [*parts[1:], parts[0]] if loop else parts[1:]  #227 (line in Coconut source)
    line = trailFromSegments(flatten([  #228 (line in Coconut source)
        *starmap(connected, zip(parts, followers)), *([] if loop else [parts[-1][2],])]))  #229 (line in Coconut source)
    return _coconut_tail_call_of(at)(glueTrail(line) if loop else line, P(first))  #231 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_offset_trail)  #196 (line in Coconut source)


@_coconut_tco  #234 (line in Coconut source)
def offsetTrail(r: float, trail: T.Any) -> Located[Trail]:  #234 (line in Coconut source)
    """
    offsetTrail :: RealFloat n => n -> Located (Trail V2 n) -> Located (Trail V2 n)
    """  #237 (line in Coconut source)
    return _coconut_tail_call_of(offsetTrail_)(OffsetOpts(), r, trail)  #238 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(offsetTrail)  #234 (line in Coconut source)


@_coconut_tco  #241 (line in Coconut source)
def offsetTrail_(opts: OffsetOpts, r: float, trail: T.Any) -> Located[Trail]:  #241 (line in Coconut source)
    """
    offsetTrail' :: RealFloat n => OffsetOpts n -> n -> Located (Trail V2 n) -> Located (Trail V2 n)
    """  #244 (line in Coconut source)
    return _coconut_tail_call_of(_offset_trail)(*opts, r, toLocTrail(trail))  #245 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(offsetTrail_)  #241 (line in Coconut source)


@_coconut_tco  #248 (line in Coconut source)
def offsetPath(r: float, path: T.Any) -> Path:  #248 (line in Coconut source)
    """
    offsetPath :: RealFloat n => n -> Path V2 n -> Path V2 n
    """  #251 (line in Coconut source)
    return _coconut_tail_call_of(offsetPath_)(OffsetOpts(), r, path)  #252 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(offsetPath)  #248 (line in Coconut source)


@_coconut_tco  #255 (line in Coconut source)
def offsetPath_(opts: OffsetOpts, r: float, path: T.Any) -> Path:  #255 (line in Coconut source)
    """
    offsetPath' :: RealFloat n => OffsetOpts n -> n -> Path V2 n -> Path V2 n
    """  #258 (line in Coconut source)
    return _coconut_tail_call_of(Path)(tuple((offsetTrail_(opts, r, trail) for trail in toPath(path).trails)))  #259 (line in Coconut source)


# outlines:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(offsetPath_)  #255 (line in Coconut source)


if TYPE_CHECKING:  #265 (line in Coconut source)
    @_coconut_tco  #265 (line in Coconut source)
    def _cap(cap: LineCap, r: float, end: Point, p: Point, q: Point) -> T.List[Segment]:  #265 (line in Coconut source)
        """From p to q, around the end of a line."""  #265 (line in Coconut source)

        _coconut_case_fields_3 = _coconut_match_fields(None, LineCapButt, 'LineCapButt', 0)  # type: _coconut_matched_fields  #268 (line in Coconut source)
        _coconut_case_fields_4 = _coconut_match_fields(None, LineCapRound, 'LineCapRound', 0)  # type: _coconut_matched_fields  #269 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(LineCapButt, _coconut.typing.cast(LineCapButt, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #268 (line in Coconut source)
        if _coconut.is_instance(cap, _coconut_case_instance_0):  #268 (line in Coconut source)
            return [straight(q.unP - p.unP),]  #268 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(LineCapRound, _coconut.typing.cast(LineCapRound, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #269 (line in Coconut source)
        if _coconut.is_instance(cap, _coconut_case_instance_1):  #269 (line in Coconut source)
            return _arc(r, end, p, q)  #269 (line in Coconut source)
        beyond = perp(p.unP - end.unP)  #271 (line in Coconut source)
        return [straight(beyond), straight(q.unP - p.unP), straight(-beyond)]  #272 (line in Coconut source)


else:  #265 (line in Coconut source)
    @_coconut_tco  #265 (line in Coconut source)
    @_coconut_match_params('1 cap, r, end, p, q', {"cap": 'LineCap', "r": 'float', "end": 'Point', "p": 'Point', "q": 'Point', "return": 'T.List[Segment]'})  #265 (line in Coconut source)
    def _cap(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #265 (line in Coconut source)
        """From p to q, around the end of a line."""  #265 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #265 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #265 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #265 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #265 (line in Coconut source)
        if not _coconut_match_check_2:  #268 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #268 (line in Coconut source)
            if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 5) and ((_coconut_match_args_len > 3) != ("p" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 4) != ("q" in _coconut_match_kwargs)):  #268 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[0]  #268 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("p")  #268 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[4] if _coconut_match_args_len > 4 else _coconut_match_kwargs.pop("q")  #268 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_11, LineCapButt if TYPE_CHECKING or _coconut_type(LineCapButt) is _coconut_type else _coconut_checkable(LineCapButt)):  #268 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_fields(_coconut_match_temp_11, LineCapButt, 'LineCapButt', 0)  # type: _coconut_matched_fields  #268 (line in Coconut source)
                    _coconut_match_set_name_p = _coconut_match_temp_12  #268 (line in Coconut source)
                    _coconut_match_set_name_q = _coconut_match_temp_13  #268 (line in Coconut source)
                    if _coconut_match_temp_14 is not None:  #268 (line in Coconut source)
                        if not _coconut_match_kwargs:  #268 (line in Coconut source)
                            _coconut_match_check_2 = True  #268 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_14 is None:  #268 (line in Coconut source)
                        _coconut_match_check_2 = None  #268 (line in Coconut source)
                        _coconut_match_left_out_2 = (_coconut_match_temp_11, LineCapButt, 'LineCapButt', 0, ())  #268 (line in Coconut source)
            if _coconut_match_check_2:  #268 (line in Coconut source)
                p = _coconut_match_set_name_p  #268 (line in Coconut source)
                q = _coconut_match_set_name_q  #268 (line in Coconut source)

                return [straight(q.unP - p.unP),]  #268 (line in Coconut source)

        if not _coconut_match_check_2:  #269 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #269 (line in Coconut source)
            if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 5) and ((_coconut_match_args_len > 1) != ("r" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("end" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("p" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 4) != ("q" in _coconut_match_kwargs)):  #269 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[0]  #269 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("r")  #269 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("end")  #269 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("p")  #269 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[4] if _coconut_match_args_len > 4 else _coconut_match_kwargs.pop("q")  #269 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_15, LineCapRound if TYPE_CHECKING or _coconut_type(LineCapRound) is _coconut_type else _coconut_checkable(LineCapRound)):  #269 (line in Coconut source)
                    _coconut_match_temp_20 = _coconut_match_fields(_coconut_match_temp_15, LineCapRound, 'LineCapRound', 0)  # type: _coconut_matched_fields  #269 (line in Coconut source)
                    _coconut_match_set_name_r = _coconut_match_temp_16  #269 (line in Coconut source)
                    _coconut_match_set_name_end = _coconut_match_temp_17  #269 (line in Coconut source)
                    _coconut_match_set_name_p = _coconut_match_temp_18  #269 (line in Coconut source)
                    _coconut_match_set_name_q = _coconut_match_temp_19  #269 (line in Coconut source)
                    if _coconut_match_temp_20 is not None:  #269 (line in Coconut source)
                        if not _coconut_match_kwargs:  #269 (line in Coconut source)
                            _coconut_match_check_2 = True  #269 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_20 is None:  #269 (line in Coconut source)
                        _coconut_match_check_2 = None  #269 (line in Coconut source)
                        _coconut_match_left_out_2 = (_coconut_match_temp_15, LineCapRound, 'LineCapRound', 0, ())  #269 (line in Coconut source)
            if _coconut_match_check_2:  #269 (line in Coconut source)
                r = _coconut_match_set_name_r  #269 (line in Coconut source)
                end = _coconut_match_set_name_end  #269 (line in Coconut source)
                p = _coconut_match_set_name_p  #269 (line in Coconut source)
                q = _coconut_match_set_name_q  #269 (line in Coconut source)

                return _coconut_tail_call_of(_arc)(r, end, p, q)  #269 (line in Coconut source)

        if not _coconut_match_check_2:  #270 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #270 (line in Coconut source)
            if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 5) and ((_coconut_match_args_len > 2) != ("end" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("p" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 4) != ("q" in _coconut_match_kwargs)):  #270 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("end")  #270 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("p")  #270 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[4] if _coconut_match_args_len > 4 else _coconut_match_kwargs.pop("q")  #270 (line in Coconut source)
                _coconut_match_set_name_end = _coconut_match_temp_21  #270 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_22  #270 (line in Coconut source)
                _coconut_match_set_name_q = _coconut_match_temp_23  #270 (line in Coconut source)
                if not _coconut_match_kwargs:  #270 (line in Coconut source)
                    _coconut_match_check_2 = True  #270 (line in Coconut source)
            if _coconut_match_check_2:  #270 (line in Coconut source)
                end = _coconut_match_set_name_end  #270 (line in Coconut source)
                p = _coconut_match_set_name_p  #270 (line in Coconut source)
                q = _coconut_match_set_name_q  #270 (line in Coconut source)

                beyond = perp(p.unP - end.unP)  #271 (line in Coconut source)
                return [straight(beyond), straight(q.unP - p.unP), straight(-beyond)]  #272 (line in Coconut source)



        if not _coconut_match_check_2:  #265 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _cap', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_2 is None and _coconut_match_left_out_2)  #265 (line in Coconut source)




@_coconut_tco  #275 (line in Coconut source)
def expandTrail(r: float, trail: T.Any) -> Path:  #275 (line in Coconut source)
    """
    expandTrail :: RealFloat n => n -> Located (Trail V2 n) -> Path V2 n
    -- everything that's as close as that, if it's filled with Winding
    """  #279 (line in Coconut source)
    return _coconut_tail_call_of(expandTrail_)(ExpandOpts(), r, trail)  #280 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(expandTrail)  #275 (line in Coconut source)


@_coconut_tco  #283 (line in Coconut source)
def expandTrail_(opts: ExpandOpts, r: float, trail: T.Any) -> Path:  #283 (line in Coconut source)
    """
    expandTrail' :: RealFloat n => ExpandOpts n -> n -> Located (Trail V2 n) -> Path V2 n
    """  #286 (line in Coconut source)
    assert r >= 0, "expandTrail_: a negative distance"  #287 (line in Coconut source)
    located = toLocTrail(trail)  #288 (line in Coconut source)
    sides = [  #289 (line in Coconut source)
        _offset_trail(  #290 (line in Coconut source)
            opts.expandJoin, opts.expandMiterLimit, opts.expandEpsilon, side, located)  #291 (line in Coconut source)
        for side in (r, -r)]  #293 (line in Coconut source)
    right, left = sides  #295 (line in Coconut source)
    if isLoop(located):  #296 (line in Coconut source)
        return _coconut_tail_call_of(Path)((right, reverseDomain(left)))  #297 (line in Coconut source)
    outline = [  #298 (line in Coconut source)
        *_cap(opts.expandCap, r, atStart(located), atStart(left), atStart(right)),  #299 (line in Coconut source)
        *right.unLoc.segments,  #300 (line in Coconut source)
        *_cap(opts.expandCap, r, atEnd(located), atEnd(right), atEnd(left)),  #301 (line in Coconut source)
        *reverseDomain(left).unLoc.segments]  #302 (line in Coconut source)
    return _coconut_tail_call_of(toPath)(at(glueTrail(trailFromSegments(outline)), atStart(left)))  #304 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(expandTrail_)  #283 (line in Coconut source)


@_coconut_tco  #307 (line in Coconut source)
def expandPath(r: float, path: T.Any) -> Path:  #307 (line in Coconut source)
    """
    expandPath :: RealFloat n => n -> Path V2 n -> Path V2 n
    """  #310 (line in Coconut source)
    return _coconut_tail_call_of(expandPath_)(ExpandOpts(), r, path)  #311 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(expandPath)  #307 (line in Coconut source)


@_coconut_tco  #314 (line in Coconut source)
def expandPath_(opts: ExpandOpts, r: float, path: T.Any) -> Path:  #314 (line in Coconut source)
    """
    expandPath' :: RealFloat n => ExpandOpts n -> n -> Path V2 n -> Path V2 n
    """  #317 (line in Coconut source)
    return _coconut_tail_call_of(Path)(  #318 (line in Coconut source)
        tuple(  #319 (line in Coconut source)
            (x  #320 (line in Coconut source)
            for trail in toPath(path).trails  #321 (line in Coconut source)
            for x in expandTrail_(opts, r, trail).trails)))  #322 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(expandPath_)  #314 (line in Coconut source)


__all__ = [  #327 (line in Coconut source)
    "offsetSegment",  #328 (line in Coconut source)
    "OffsetOpts",  #329 (line in Coconut source)
    "offsetJoin",  #330 (line in Coconut source)
    "offsetMiterLimit",  #331 (line in Coconut source)
    "offsetEpsilon",  #332 (line in Coconut source)
    "offsetTrail",  #333 (line in Coconut source)
    "offsetTrail_",  #334 (line in Coconut source)
    "offsetPath",  #335 (line in Coconut source)
    "offsetPath_",  #336 (line in Coconut source)
    "ExpandOpts",  #337 (line in Coconut source)
    "expandJoin",  #338 (line in Coconut source)
    "expandMiterLimit",  #339 (line in Coconut source)
    "expandCap",  #340 (line in Coconut source)
    "expandEpsilon",  #341 (line in Coconut source)
    "expandTrail",  #342 (line in Coconut source)
    "expandTrail_",  #343 (line in Coconut source)
    "expandPath",  #344 (line in Coconut source)
    "expandPath_"]  #345 (line in Coconut source)
