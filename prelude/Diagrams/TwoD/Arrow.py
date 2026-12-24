#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x8176fb3f

# Compiled with Coconut version 3.4.0-post_dev37
# This file was compiled from ../../../prelude-source/Diagrams/TwoD/Arrow.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Diagrams.TwoD.Arrow (the diagrams-lib package): arrows, on their own or
between parts of a diagram that have names.

    arrowBetween(p2(0, 0), p2(3, 1))
    arrowAt_(ArrowOpts(arrowHead=tri, arrowShaft=arcT(xDir, quarterTurn)), origin, V2(2, 0))
    d |> connectOutside$("a", "b")

Their heads and tails are as large as they'd be if the whole diagram were a
certain size, and stay in proportion if an arrow is scaled.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev37', '39', True)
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


from prelude.base.operators import _coconut_op_U3c_U3e  #16 (line in Coconut source)
from prelude.Control.Applicative import liftA2  #17 (line in Coconut source)
from prelude.Control.Lens.Lens import lens  #18 (line in Coconut source)
from prelude.Control.Lens.Internal import plain  #19 (line in Coconut source)
from prelude.Control.Lens.Traversal import Traversal  #20 (line in Coconut source)
from prelude.base.types import Just  #21 (line in Coconut source)
from prelude.Data.Colour import black  #22 (line in Coconut source)
from prelude.Data.Maybe import fromMaybe  #23 (line in Coconut source)
from prelude.Diagrams.Angle import Angle  #24 (line in Coconut source)
from prelude.Diagrams.Angle import _get_theta  #24 (line in Coconut source)
from prelude.Diagrams.Angle import rotate  #24 (line in Coconut source)
from prelude.Diagrams.Attributes import LineWidth  #25 (line in Coconut source)
from prelude.Diagrams.Attributes import Opacity  #25 (line in Coconut source)
from prelude.Diagrams.Attributes import lwO  #25 (line in Coconut source)
from prelude.Diagrams.Attributes import medium  #25 (line in Coconut source)
from prelude.Diagrams.Attributes import none  #25 (line in Coconut source)
from prelude.Diagrams.Attributes import normal  #25 (line in Coconut source)
from prelude.Diagrams.Attributes import opacity  #25 (line in Coconut source)
from prelude.Diagrams.Core.Envelope import getEnvelope  #26 (line in Coconut source)
from prelude.Diagrams.Core.HasOrigin import moveOriginBy  #27 (line in Coconut source)
from prelude.Diagrams.Core.HasOrigin import moveTo  #27 (line in Coconut source)
from prelude.Diagrams.Core.Measure import Measure  #28 (line in Coconut source)
from prelude.Diagrams.Core.Measure import fromMeasured  #28 (line in Coconut source)
from prelude.Diagrams.Core.Measure import scaleLocal  #28 (line in Coconut source)
from prelude.Diagrams.Core.Points import origin  #29 (line in Coconut source)
from prelude.Diagrams.Core.Style import Style  #30 (line in Coconut source)
from prelude.Diagrams.Core.Style import applyStyle  #30 (line in Coconut source)
from prelude.Diagrams.Core.Style import getAttr  #30 (line in Coconut source)
from prelude.Diagrams.Core.Style import unmeasureAttrs  #30 (line in Coconut source)
from prelude.Diagrams.Core.Trace import maxTraceP  #31 (line in Coconut source)
from prelude.Diagrams.Core.Trace import traceP  #31 (line in Coconut source)
from prelude.Diagrams.Core.Trace import traceV  #31 (line in Coconut source)
from prelude.Diagrams.Core.Transform import Vector  #32 (line in Coconut source)
from prelude.Diagrams.Core.Transform import avgScale  #32 (line in Coconut source)
from prelude.Diagrams.Core.Transform import isReflection  #32 (line in Coconut source)
from prelude.Diagrams.Core.Transform import papply  #32 (line in Coconut source)
from prelude.Diagrams.Core.Transform import scale  #32 (line in Coconut source)
from prelude.Diagrams.Core.Transform import transform  #32 (line in Coconut source)
from prelude.Diagrams.Core.Types import DelayedLeaf  #33 (line in Coconut source)
from prelude.Diagrams.Core.Types import DownAnnots  #33 (line in Coconut source)
from prelude.Diagrams.Core.Types import QDiagram  #33 (line in Coconut source)
from prelude.Diagrams.Core.Types import atop  #33 (line in Coconut source)
from prelude.Diagrams.Core.Types import location  #33 (line in Coconut source)
from prelude.Diagrams.Core.Types import mkQD  #33 (line in Coconut source)
from prelude.Diagrams.Core.Types import withName  #33 (line in Coconut source)
from prelude.Diagrams.Located import at  #34 (line in Coconut source)
from prelude.Diagrams.Parametric import atEnd  #35 (line in Coconut source)
from prelude.Diagrams.Parametric import atStart  #35 (line in Coconut source)
from prelude.Diagrams.Path import Path  #36 (line in Coconut source)
from prelude.Diagrams.Solve.Polynomial import quadForm  #37 (line in Coconut source)
from prelude.Diagrams.Tangent import tangentAtEnd  #38 (line in Coconut source)
from prelude.Diagrams.Tangent import tangentAtStart  #38 (line in Coconut source)
from prelude.Diagrams.Trail import Trail  #39 (line in Coconut source)
from prelude.Diagrams.Trail import toLocTrail  #39 (line in Coconut source)
from prelude.Diagrams.Trail import toTrail  #39 (line in Coconut source)
from prelude.Diagrams.Trail import trailFromOffsets  #39 (line in Coconut source)
from prelude.Diagrams.Trail import trailOffset  #39 (line in Coconut source)
from prelude.Diagrams.TwoD.Arrowheads import ArrowHT  #40 (line in Coconut source)
from prelude.Diagrams.TwoD.Arrowheads import dart  #40 (line in Coconut source)
from prelude.Diagrams.TwoD.Arrowheads import noTail  #40 (line in Coconut source)
from prelude.Diagrams.TwoD.Attributes import LineTexture  #41 (line in Coconut source)
from prelude.Diagrams.TwoD.Attributes import _fillTexture  #41 (line in Coconut source)
from prelude.Diagrams.TwoD.Attributes import _lineTexture  #41 (line in Coconut source)
from prelude.Diagrams.TwoD.Attributes import fc  #41 (line in Coconut source)
from prelude.Diagrams.TwoD.Attributes import fillTexture  #41 (line in Coconut source)
from prelude.Diagrams.TwoD.Path import stroke  #42 (line in Coconut source)
from prelude.Diagrams.TwoD.Transform import reflectY  #43 (line in Coconut source)
from prelude.Diagrams.TwoD.Vector import angleV  #44 (line in Coconut source)
from prelude.Diagrams.TwoD.Vector import unit_X  #44 (line in Coconut source)
from prelude.Diagrams.TwoD.Vector import unitX  #44 (line in Coconut source)
from prelude.Linear.Affine import P  #45 (line in Coconut source)
from prelude.Linear.Affine import Point  #45 (line in Coconut source)
from prelude.Linear.Metric import norm  #46 (line in Coconut source)
from prelude.Linear.Metric import signorm  #46 (line in Coconut source)
from prelude.Linear.V2 import V2  #47 (line in Coconut source)


#: straightShaft :: Trail V2 n
straightShaft = trailFromOffsets([unitX,])  #51 (line in Coconut source)


class ArrowOpts(_coconut.typing.NamedTuple("ArrowOpts", [("arrowHead", 'ArrowHT'), ("arrowTail", 'ArrowHT'), ("arrowShaft", '_coconut.typing.Union[Trail, QDiagram]'), ("headGap", 'Measure'), ("tailGap", 'Measure'), ("headStyle", 'Style'), ("headLength", 'Measure'), ("tailStyle", 'Style'), ("tailLength", 'Measure'), ("shaftStyle", 'Style')])):  #54 (line in Coconut source)
    """
    data ArrowOpts n = ArrowOpts
        { _arrowHead, _arrowTail, _arrowShaft, _headGap, _tailGap, _headStyle
        , _headLength, _tailStyle, _tailLength, _shaftStyle }
    -- the shaft is scaled and turned to go from one end to the other, so that
    --  only its shape matters
    """  #72 (line in Coconut source)


    __slots__ = ()  #54 (line in Coconut source)
    _coconut_is_data = True  #54 (line in Coconut source)
    __match_args__ = ('arrowHead', 'arrowTail', 'arrowShaft', 'headGap', 'tailGap', 'headStyle', 'headLength', 'tailStyle', 'tailLength', 'shaftStyle')  #54 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #54 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #54 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #54 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #54 (line in Coconut source)
    def __eq__(self, other):  #54 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #54 (line in Coconut source)
    def __hash__(self):  #54 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #54 (line in Coconut source)
    if not TYPE_CHECKING:  #54 (line in Coconut source)
        arrowHead: ArrowHT  #54 (line in Coconut source)
        arrowTail: ArrowHT  #54 (line in Coconut source)
        arrowShaft: _coconut.typing.Union[Trail, QDiagram]  #54 (line in Coconut source)
        headGap: Measure  #54 (line in Coconut source)
        tailGap: Measure  #54 (line in Coconut source)
        headStyle: Style  #54 (line in Coconut source)
        headLength: Measure  #54 (line in Coconut source)
        tailStyle: Style  #54 (line in Coconut source)
        tailLength: Measure  #54 (line in Coconut source)
        shaftStyle: Style  #54 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #54 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #54 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #54 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #54 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #54 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (arrowHead, arrowTail, arrowShaft, headGap, tailGap, headStyle, headLength, tailStyle, tailLength, shaftStyle,) = _coconut.data_field_getters(10)  #54 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #54 (line in Coconut source)
    def __new__(cls,  #54 (line in Coconut source)
        arrowHead: ArrowHT=dart,  #55 (line in Coconut source)
        arrowTail: ArrowHT=noTail,  #56 (line in Coconut source)
        arrowShaft: _coconut.typing.Union[Trail, QDiagram]=straightShaft,  #57 (line in Coconut source)
        headGap: Measure=none,  #58 (line in Coconut source)
        tailGap: Measure=none,  #59 (line in Coconut source)
        headStyle: Style=Style(),  #60 (line in Coconut source)
        headLength: Measure=normal,  #61 (line in Coconut source)
        tailStyle: Style=Style(),  #62 (line in Coconut source)
        tailLength: Measure=normal,  #63 (line in Coconut source)
        shaftStyle: Style=Style()):  #64 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (arrowHead, arrowTail, arrowShaft, headGap, tailGap, headStyle, headLength, tailStyle, tailLength, shaftStyle))  #54 (line in Coconut source)
    if not TYPE_CHECKING:  #54 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2], 3: __new__.__defaults__[3], 4: __new__.__defaults__[4], 5: __new__.__defaults__[5], 6: __new__.__defaults__[6], 7: __new__.__defaults__[7], 8: __new__.__defaults__[8], 9: __new__.__defaults__[9]}  #54 (line in Coconut source)
        _field_defaults = {"arrowHead": __new__.__defaults__[0], "arrowTail": __new__.__defaults__[1], "arrowShaft": __new__.__defaults__[2], "headGap": __new__.__defaults__[3], "tailGap": __new__.__defaults__[4], "headStyle": __new__.__defaults__[5], "headLength": __new__.__defaults__[6], "tailStyle": __new__.__defaults__[7], "tailLength": __new__.__defaults__[8], "shaftStyle": __new__.__defaults__[9]}  #54 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('arrowHead', 'arrowTail', 'arrowShaft', 'headGap', 'tailGap', 'headStyle', 'headLength', 'tailStyle', 'tailLength', 'shaftStyle'))  #54 (line in Coconut source)

@_coconut_tco  #75 (line in Coconut source)
def _field(name: str) -> T.Any:  #75 (line in Coconut source)
    return _coconut_tail_call_of(lens)(lambda opts: getattr(opts, name), lambda opts, x: opts._replace(**{name: x}))  #75 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_field)  #75 (line in Coconut source)


arrowHead = _field("arrowHead")  #78 (line in Coconut source)
arrowTail = _field("arrowTail")  #79 (line in Coconut source)
arrowShaft = _field("arrowShaft")  #80 (line in Coconut source)
headGap = _field("headGap")  #81 (line in Coconut source)
tailGap = _field("tailGap")  #82 (line in Coconut source)
headStyle = _field("headStyle")  #83 (line in Coconut source)
headLength = _field("headLength")  #84 (line in Coconut source)
tailStyle = _field("tailStyle")  #85 (line in Coconut source)
tailLength = _field("tailLength")  #86 (line in Coconut source)
shaftStyle = _field("shaftStyle")  #87 (line in Coconut source)


def _pair(head: str, tail: str) -> Traversal:  #90 (line in Coconut source)
    return _coconut_lambda_partial(plain, lambda k, opts: liftA2(  #90 (line in Coconut source)
        lambda x, y: opts._replace(**{head: x, tail: y}), k(getattr(opts, head)), k(getattr(opts, tail))))  #91 (line in Coconut source)


#: gaps, gap, lengths :: Traversal' (ArrowOpts n) (Measure n)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_pair)  #90 (line in Coconut source)


gaps = _pair("headGap", "tailGap")  #96 (line in Coconut source)
gap = gaps  #97 (line in Coconut source)
lengths = _pair("headLength", "tailLength")  #98 (line in Coconut source)

#: headTexture, tailTexture, shaftTexture :: Lens' (ArrowOpts n) (Texture n)
headTexture = _coconut_forward_compose(_fillTexture, headStyle)  #101 (line in Coconut source)
tailTexture = _coconut_forward_compose(_fillTexture, tailStyle)  #102 (line in Coconut source)
shaftTexture = _coconut_forward_compose(_lineTexture, shaftStyle)  #103 (line in Coconut source)


def _width(path: Path) -> float:  #106 (line in Coconut source)
    """How far a path goes to both sides of the origin."""  #107 (line in Coconut source)
    return sum(((norm)(fromMaybe(V2(0, 0), traceV(origin, v, path))) for v in (unitX, unit_X)))  #108 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_width)  #106 (line in Coconut source)


@_coconut_tco  #111 (line in Coconut source)
def _joint_style(shaft: Style) -> Style:  #111 (line in Coconut source)
    """The shaft's colour, for what's filled."""  #112 (line in Coconut source)
    line = getAttr(LineTexture, shaft)  #113 (line in Coconut source)
    filled = fillTexture(line.x.getLineTexture, Style()) if (isinstance)(line, Just) else fc(black, Style())  #114 (line in Coconut source)
    _coconut_case_match_to_0 = getAttr(Opacity, shaft)  #115 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #116 (line in Coconut source)
    if TYPE_CHECKING:  #116 (line in Coconut source)
        _coconut_match_set_name_o = _coconut_sentinel  #116 (line in Coconut source)
        o = _coconut_sentinel  #116 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Just):  #116 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #116 (line in Coconut source)
        if _coconut_match_temp_0 is not None:  #116 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_match_temp_0[0]  #116 (line in Coconut source)
            if _coconut.isinstance(_coconut_match_temp_1, Opacity):  #116 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_fields(_coconut_match_temp_1, Opacity, 'Opacity', 1)  # type: _coconut_matched_fields  #116 (line in Coconut source)
                if _coconut_match_temp_2 is not None:  #116 (line in Coconut source)
                    _coconut_match_set_name_o = _coconut_match_temp_2[0]  #116 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #116 (line in Coconut source)
    if _coconut_case_match_check_0:  #116 (line in Coconut source)
        o = _coconut_match_set_name_o  #116 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #116 (line in Coconut source)
        return _coconut_tail_call_of(opacity)(o, filled)  #117 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #118 (line in Coconut source)
        return filled  #119 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_joint_style)  #111 (line in Coconut source)


def _end(  #122 (line in Coconut source)
    make: ArrowHT, length: float, width: float, outwards: Vector, style: Style, shaft: Style, mirrored: bool  #123 (line in Coconut source)
    ) -> (_coconut.typing.Tuple[QDiagram, float]):  #124 (line in Coconut source)
    """A head or a tail, whose joint starts at the origin, and how much of the arrow it takes up."""  #125 (line in Coconut source)
    end, joint = make(length, width)  #126 (line in Coconut source)
    joint_width = _width(joint)  #127 (line in Coconut source)
    drawn = (_coconut_op_U3c_U3e)(applyStyle(_joint_style(shaft), stroke(joint)), applyStyle(fc(black, style), stroke(end)))  #128 (line in Coconut source)
    return (  #129 (line in Coconut source)
        (lwO)(0, (moveOriginBy)(outwards * joint_width, (reflectY(drawn) if mirrored else drawn))),  #130 (line in Coconut source)
        _width(end) + joint_width)  #131 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_end)  #122 (line in Coconut source)


def _spine(shaft: Trail, tailWidth: float, headWidth: float, size: float) -> Vector:  #135 (line in Coconut source)
    """From one end of an arrow to the other, for a shaft that's scaled by size."""  #136 (line in Coconut source)
    return (  #137 (line in Coconut source)
        signorm(tangentAtStart(shaft)) * tailWidth  #138 (line in Coconut source)
        + trailOffset(shaft) * size  #139 (line in Coconut source)
        + signorm(tangentAtEnd(shaft)) * headWidth)  #140 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_spine)  #135 (line in Coconut source)


def _scale_factor(shaft: Trail, tailWidth: float, headWidth: float, length: float) -> float:  #144 (line in Coconut source)
    """How much to scale the shaft by, so that all of the arrow has a length."""  #145 (line in Coconut source)
    ends = signorm(tangentAtStart(shaft)) * tailWidth + signorm(tangentAtEnd(shaft)) * headWidth  #146 (line in Coconut source)
    v = trailOffset(shaft)  #147 (line in Coconut source)
    return max(quadForm(  #148 (line in Coconut source)
        v.x * v.x + v.y * v.y, 2 * (v.x * ends.x + v.y * ends.y), ends.x * ends.x + ends.y * ends.y - length * length)  #149 (line in Coconut source)
        , default=1)  #150 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_scale_factor)  #144 (line in Coconut source)


@_coconut_tco  #153 (line in Coconut source)
def arrow(length: float) -> QDiagram:  #153 (line in Coconut source)
    """
    arrow :: n -> QDiagram b V2 n Any
    -- from the origin to the right
    """  #157 (line in Coconut source)
    return _coconut_tail_call_of(arrow_)(ArrowOpts(), length)  #158 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(arrow)  #153 (line in Coconut source)


@_coconut_tco  #161 (line in Coconut source)
def arrow_(opts: ArrowOpts, length: float) -> QDiagram:  #161 (line in Coconut source)
    """
    arrow' :: ArrowOpts n -> n -> QDiagram b V2 n Any
    """  #164 (line in Coconut source)
    shaft = toTrail(opts.arrowShaft)  #165 (line in Coconut source)
    along = trailOffset(shaft)  #166 (line in Coconut source)
    level = rotate(-_get_theta(along), shaft)  #167 (line in Coconut source)
# (its head and tail aren't part of the envelope, since it's not known yet how large they are)
    return _coconut_tail_call_of(mkQD)(  #169 (line in Coconut source)
        DelayedLeaf(_coconut_partial(_drawn_arrow, opts, level, length)), getEnvelope(at(scale(length / norm(along), level), origin)))  #170 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(arrow_)  #161 (line in Coconut source)


@_coconut_tco  #174 (line in Coconut source)
def _drawn_arrow(  #174 (line in Coconut source)
    opts: ArrowOpts, level: Trail, length: float, done: DownAnnots, globalUnit: float, normalUnit: float  #175 (line in Coconut source)
    ) -> QDiagram:  #176 (line in Coconut source)
    t, style = done.transformation, done.style  #177 (line in Coconut source)
    start, end = papply(t, origin), papply(t, P(V2(length, 0)))  #178 (line in Coconut source)
    from_measure = lambda m: fromMeasured(globalUnit, normalUnit, scaleLocal(avgScale(t), m))  #179 (line in Coconut source)
    shaft_style = (applyStyle)(style, opts.shaftStyle.__transform__(t))  #180 (line in Coconut source)
    line = getAttr(LineTexture, style)  #181 (line in Coconut source)
    coloured = lambda own: fillTexture(line.x.getLineTexture, own) if (isinstance)(line, Just) else own  #182 (line in Coconut source)
    width = (  #183 (line in Coconut source)
        (fromMaybe)(fromMeasured(globalUnit, normalUnit, medium),  #185 (line in Coconut source)
        getAttr(LineWidth, unmeasureAttrs(globalUnit, normalUnit, shaft_style)).__fmap__(((lambda _coconut_obj: _coconut_obj.getLineWidth) if TYPE_CHECKING else _coconut.operator.attrgetter("getLineWidth")))))  #184 (line in Coconut source)
    shaft = transform(t, level)  #187 (line in Coconut source)
    mirrored = isReflection(t)  #188 (line in Coconut source)
    head, head_width = _end(  #189 (line in Coconut source)
        opts.arrowHead, from_measure(opts.headLength), width, unit_X, coloured(opts.headStyle), shaft_style, mirrored)  #190 (line in Coconut source)
    tail, tail_width = _end(  #192 (line in Coconut source)
        opts.arrowTail, from_measure(opts.tailLength), width, unitX, coloured(opts.tailStyle), shaft_style, mirrored)  #193 (line in Coconut source)
    before, after = tail_width + from_measure(opts.tailGap), head_width + from_measure(opts.headGap)  #195 (line in Coconut source)
    size = _scale_factor(shaft, before, after, norm(end.unP - start.unP))  #196 (line in Coconut source)
    scaled = scale(size, shaft)  #197 (line in Coconut source)
    start_angle, end_angle = _get_theta(tangentAtStart(shaft)), _get_theta(tangentAtEnd(shaft))  #198 (line in Coconut source)
    return _coconut_tail_call_of((moveTo))(start,  #199 (line in Coconut source)
        (rotate)(_get_theta(end.unP - start.unP) - _get_theta(_spine(shaft, before, after, size)),  #204 (line in Coconut source)
        (moveOriginBy)(angleV(start_angle) * -before, (_coconut_op_U3c_U3e)((_coconut_op_U3c_U3e)(  #203 (line in Coconut source)
        ((moveTo)(P(trailOffset(scaled)), (rotate)(end_angle, head))),  #200 (line in Coconut source)
        rotate(start_angle, tail)),  #201 (line in Coconut source)
        applyStyle(shaft_style, stroke(at(scaled, origin)))))))  #202 (line in Coconut source)


# between places:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_drawn_arrow)  #174 (line in Coconut source)


@_coconut_tco  #212 (line in Coconut source)
def arrowBetween(start: Point, end: Point) -> QDiagram:  #212 (line in Coconut source)
    """
    arrowBetween :: Point V2 n -> Point V2 n -> QDiagram b V2 n Any
    """  #215 (line in Coconut source)
    return _coconut_tail_call_of(arrowBetween_)(ArrowOpts(), start, end)  #216 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(arrowBetween)  #212 (line in Coconut source)


@_coconut_tco  #219 (line in Coconut source)
def arrowBetween_(opts: ArrowOpts, start: Point, end: Point) -> QDiagram:  #219 (line in Coconut source)
    """
    arrowBetween' :: ArrowOpts n -> Point V2 n -> Point V2 n -> QDiagram b V2 n Any
    """  #222 (line in Coconut source)
    return _coconut_tail_call_of(arrowAt_)(opts, start, end.unP - start.unP)  #223 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(arrowBetween_)  #219 (line in Coconut source)


@_coconut_tco  #226 (line in Coconut source)
def arrowAt(start: Point, v: Vector) -> QDiagram:  #226 (line in Coconut source)
    """
    arrowAt :: Point V2 n -> V2 n -> QDiagram b V2 n Any
    """  #229 (line in Coconut source)
    return _coconut_tail_call_of(arrowAt_)(ArrowOpts(), start, v)  #230 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(arrowAt)  #226 (line in Coconut source)


@_coconut_tco  #233 (line in Coconut source)
def arrowAt_(opts: ArrowOpts, start: Point, v: Vector) -> QDiagram:  #233 (line in Coconut source)
    """
    arrowAt' :: ArrowOpts n -> Point V2 n -> V2 n -> QDiagram b V2 n Any
    """  #236 (line in Coconut source)
    return _coconut_tail_call_of((moveTo))(start,  #237 (line in Coconut source)
        (rotate)(_get_theta(v),  #239 (line in Coconut source)
        arrow_(opts, norm(v))))  #238 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(arrowAt_)  #233 (line in Coconut source)


@_coconut_tco  #244 (line in Coconut source)
def arrowV(v: Vector) -> QDiagram:  #244 (line in Coconut source)
    """
    arrowV :: V2 n -> QDiagram b V2 n Any
    -- from the origin
    """  #248 (line in Coconut source)
    return _coconut_tail_call_of(arrowAt)(origin, v)  #249 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(arrowV)  #244 (line in Coconut source)


@_coconut_tco  #252 (line in Coconut source)
def arrowV_(opts: ArrowOpts, v: Vector) -> QDiagram:  #252 (line in Coconut source)
    """
    arrowV' :: ArrowOpts n -> V2 n -> QDiagram b V2 n Any
    """  #255 (line in Coconut source)
    return _coconut_tail_call_of(arrowAt_)(opts, origin, v)  #256 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(arrowV_)  #252 (line in Coconut source)


@_coconut_tco  #259 (line in Coconut source)
def arrowFromLocatedTrail(trail: T.Any) -> QDiagram:  #259 (line in Coconut source)
    """
    arrowFromLocatedTrail :: Located (Trail V2 n) -> QDiagram b V2 n Any
    -- along a trail
    """  #263 (line in Coconut source)
    return _coconut_tail_call_of(arrowFromLocatedTrail_)(ArrowOpts(), trail)  #264 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(arrowFromLocatedTrail)  #259 (line in Coconut source)


@_coconut_tco  #267 (line in Coconut source)
def arrowFromLocatedTrail_(opts: ArrowOpts, trail: T.Any) -> QDiagram:  #267 (line in Coconut source)
    """
    arrowFromLocatedTrail' :: ArrowOpts n -> Located (Trail V2 n) -> QDiagram b V2 n Any
    """  #270 (line in Coconut source)
    located = toLocTrail(trail)  #271 (line in Coconut source)
    return _coconut_tail_call_of(arrowBetween_)(opts._replace(arrowShaft=located.unLoc), atStart(located), atEnd(located))  #272 (line in Coconut source)


# between names:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(arrowFromLocatedTrail_)  #267 (line in Coconut source)


@_coconut_tco  #278 (line in Coconut source)
def _connected(  #278 (line in Coconut source)
    opts: ArrowOpts,  #279 (line in Coconut source)
    ends: _coconut.typing.Callable[[T.Any, T.Any], (_coconut.typing.Tuple[Point, Point])],  #280 (line in Coconut source)
    n1: T.Any,  #281 (line in Coconut source)
    n2: T.Any,  #282 (line in Coconut source)
    d: QDiagram,  #283 (line in Coconut source)
    ) -> QDiagram:  #284 (line in Coconut source)
    return _coconut_tail_call_of(withName)(n1, lambda sub1, d1: withName(n2, lambda sub2, d2: atop(arrowBetween_(opts, *ends(sub1, sub2)), d2), d1), d)  #285 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_connected)  #278 (line in Coconut source)


@_coconut_tco  #288 (line in Coconut source)
def connect(n1: T.Any, n2: T.Any, d: QDiagram) -> QDiagram:  #288 (line in Coconut source)
    """
    connect :: (IsName n1, IsName n2) => n1 -> n2 -> QDiagram b V2 n Any -> QDiagram b V2 n Any
    -- from the origin of what has one name to the origin of another
    """  #292 (line in Coconut source)
    return _coconut_tail_call_of(connect_)(ArrowOpts(), n1, n2, d)  #293 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(connect)  #288 (line in Coconut source)


@_coconut_tco  #296 (line in Coconut source)
def connect_(opts: ArrowOpts, n1: T.Any, n2: T.Any, d: QDiagram) -> QDiagram:  #296 (line in Coconut source)
    """
    connect'
        :: (IsName n1, IsName n2) => ArrowOpts n -> n1 -> n2 -> QDiagram b V2 n Any -> QDiagram b V2 n Any
    """  #300 (line in Coconut source)
    return _coconut_tail_call_of(_connected)(opts, lambda x, y: (location(x), location(y)), n1, n2, d)  #301 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(connect_)  #296 (line in Coconut source)


@_coconut_tco  #304 (line in Coconut source)
def connectPerim(n1: T.Any, n2: T.Any, a1: Angle, a2: Angle, d: QDiagram) -> QDiagram:  #304 (line in Coconut source)
    """
    connectPerim
        :: (IsName n1, IsName n2) => n1 -> n2 -> Angle n -> Angle n -> QDiagram b V2 n Any -> QDiagram b V2 n Any
    -- from the edge of one, at an angle from its origin, to the edge of another
    """  #309 (line in Coconut source)
    return _coconut_tail_call_of(connectPerim_)(ArrowOpts(), n1, n2, a1, a2, d)  #310 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(connectPerim)  #304 (line in Coconut source)


@_coconut_tco  #313 (line in Coconut source)
def connectPerim_(opts: ArrowOpts, n1: T.Any, n2: T.Any, a1: Angle, a2: Angle, d: QDiagram) -> QDiagram:  #313 (line in Coconut source)
    """
    connectPerim'
        :: (IsName n1, IsName n2)
        => ArrowOpts n -> n1 -> n2 -> Angle n -> Angle n -> QDiagram b V2 n Any -> QDiagram b V2 n Any
    """  #318 (line in Coconut source)
    edge = lambda sub, a: fromMaybe(location(sub), maxTraceP(location(sub), angleV(a), sub))  #319 (line in Coconut source)
    return _coconut_tail_call_of(_connected)(opts, lambda x, y: (edge(x, a1), edge(y, a2)), n1, n2, d)  #320 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(connectPerim_)  #313 (line in Coconut source)


@_coconut_tco  #323 (line in Coconut source)
def connectOutside(n1: T.Any, n2: T.Any, d: QDiagram) -> QDiagram:  #323 (line in Coconut source)
    """
    connectOutside :: (IsName n1, IsName n2) => n1 -> n2 -> QDiagram b V2 n Any -> QDiagram b V2 n Any
    -- on the line between their origins, but only from edge to edge
    """  #327 (line in Coconut source)
    return _coconut_tail_call_of(connectOutside_)(ArrowOpts(), n1, n2, d)  #328 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(connectOutside)  #323 (line in Coconut source)


@_coconut_tco  #331 (line in Coconut source)
def connectOutside_(opts: ArrowOpts, n1: T.Any, n2: T.Any, d: QDiagram) -> QDiagram:  #331 (line in Coconut source)
    """
    connectOutside'
        :: (IsName n1, IsName n2) => ArrowOpts n -> n1 -> n2 -> QDiagram b V2 n Any -> QDiagram b V2 n Any
    """  #335 (line in Coconut source)

    def ends(x: T.Any, y: T.Any) -> (_coconut.typing.Tuple[Point, Point]):  #337 (line in Coconut source)
        start, end = location(x), location(y)  #338 (line in Coconut source)
        v = end.unP - start.unP  #339 (line in Coconut source)
        middle = P(start.unP + v * 0.5)  #340 (line in Coconut source)
        return (fromMaybe(start, traceP(middle, -v, x)), fromMaybe(end, traceP(middle, v, y)))  #341 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(ends, None, lambda: {"T": lambda: T, "_coconut": lambda: _coconut, "Point": lambda: Point})  #337 (line in Coconut source)


    return _coconut_tail_call_of(_connected)(opts, ends, n1, n2, d)  #343 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(connectOutside_)  #331 (line in Coconut source)


__all__ = [  #346 (line in Coconut source)
    "arrow",  #347 (line in Coconut source)
    "arrow_",  #348 (line in Coconut source)
    "arrowAt",  #349 (line in Coconut source)
    "arrowAt_",  #350 (line in Coconut source)
    "arrowBetween",  #351 (line in Coconut source)
    "arrowBetween_",  #352 (line in Coconut source)
    "arrowV",  #353 (line in Coconut source)
    "arrowV_",  #354 (line in Coconut source)
    "arrowFromLocatedTrail",  #355 (line in Coconut source)
    "arrowFromLocatedTrail_",  #356 (line in Coconut source)
    "connect",  #357 (line in Coconut source)
    "connect_",  #358 (line in Coconut source)
    "connectPerim",  #359 (line in Coconut source)
    "connectPerim_",  #360 (line in Coconut source)
    "connectOutside",  #361 (line in Coconut source)
    "connectOutside_",  #362 (line in Coconut source)
    "ArrowOpts",  #363 (line in Coconut source)
    "arrowHead",  #364 (line in Coconut source)
    "arrowTail",  #365 (line in Coconut source)
    "arrowShaft",  #366 (line in Coconut source)
    "headGap",  #367 (line in Coconut source)
    "tailGap",  #368 (line in Coconut source)
    "gaps",  #369 (line in Coconut source)
    "gap",  #370 (line in Coconut source)
    "headTexture",  #371 (line in Coconut source)
    "headStyle",  #372 (line in Coconut source)
    "headLength",  #373 (line in Coconut source)
    "tailTexture",  #374 (line in Coconut source)
    "tailStyle",  #375 (line in Coconut source)
    "tailLength",  #376 (line in Coconut source)
    "lengths",  #377 (line in Coconut source)
    "shaftTexture",  #378 (line in Coconut source)
    "shaftStyle",  #379 (line in Coconut source)
    "straightShaft"]  #380 (line in Coconut source)
