#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x8a588cc1

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../../../../prelude-source/Diagrams/TwoD/Path/Turtle/Internal.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Diagrams.TwoD.Path.Turtle.Internal (the diagrams-contrib package): what a
turtle does, as functions of its state, which Diagrams.TwoD.Path.Turtle's
actions change. They take the state last, so that they go together with |>.

    startTurtle |> forward$(3) |> left$(90) |> forward$(4) |> getTurtleDiagram
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev142', '39', True)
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



if TYPE_CHECKING:  #9 (line in Coconut source)
    import typing as T  #9 (line in Coconut source)
else:  #9 (line in Coconut source)
    try:  #9 (line in Coconut source)
        T = _coconut.typing  #9 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #9 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #9 (line in Coconut source)
import math as _math  #10 (line in Coconut source)

from prelude.base.classes import mconcat  #12 (line in Coconut source)
from prelude.Data.Colour import Colour  #13 (line in Coconut source)
from prelude.Data.Colour.Names import black  #14 (line in Coconut source)
from prelude.Diagrams.Angle import Angle  #15 (line in Coconut source)
from prelude.Diagrams.Angle import rotate  #15 (line in Coconut source)
from prelude.Diagrams.Attributes import lineWidth  #16 (line in Coconut source)
from prelude.Diagrams.Core.Measure import atLeast  #17 (line in Coconut source)
from prelude.Diagrams.Core.Measure import Measure  #17 (line in Coconut source)
from prelude.Diagrams.Core.Measure import normalized  #17 (line in Coconut source)
from prelude.Diagrams.Core.Measure import output  #17 (line in Coconut source)
from prelude.Diagrams.Core.Points import origin  #18 (line in Coconut source)
from prelude.Diagrams.Core.Types import QDiagram  #19 (line in Coconut source)
from prelude.Diagrams.Located import at  #20 (line in Coconut source)
from prelude.Diagrams.Located import Located  #20 (line in Coconut source)
from prelude.Diagrams.Located import mapLoc  #20 (line in Coconut source)
from prelude.Diagrams.Path import Path  #21 (line in Coconut source)
from prelude.Diagrams.Segment import segOffset  #22 (line in Coconut source)
from prelude.Diagrams.Segment import Segment  #22 (line in Coconut source)
from prelude.Diagrams.Segment import straight  #22 (line in Coconut source)
from prelude.Diagrams.Trail import closeLine  #23 (line in Coconut source)
from prelude.Diagrams.Trail import emptyLine  #23 (line in Coconut source)
from prelude.Diagrams.Trail import isTrailEmpty  #23 (line in Coconut source)
from prelude.Diagrams.Trail import Trail  #23 (line in Coconut source)
from prelude.Diagrams.Trail import trailFromSegments  #23 (line in Coconut source)
from prelude.Diagrams.TrailLike import trailLike  #30 (line in Coconut source)
from prelude.Diagrams.TwoD.Attributes import lineColor  #31 (line in Coconut source)
from prelude.Linear.Affine import P  #32 (line in Coconut source)
from prelude.Linear.Affine import Point  #32 (line in Coconut source)
from prelude.Linear.V2 import V2  #33 (line in Coconut source)


class PenStyle(_coconut.NamedTuple("PenStyle", [("penWidth", 'Measure'), ("penColor", 'Colour')])):  #36 (line in Coconut source)
    """
    data PenStyle n = PenStyle {penWidth :: Measure n, penColor :: Colour Double}
    """  #42 (line in Coconut source)


    __slots__ = ()  #36 (line in Coconut source)
    _coconut_is_data = True  #36 (line in Coconut source)
    __match_args__ = ('penWidth', 'penColor')  #36 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #36 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #36 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #36 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #36 (line in Coconut source)
    def __eq__(self, other):  #36 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #36 (line in Coconut source)
    def __hash__(self):  #36 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #36 (line in Coconut source)
    if not TYPE_CHECKING:  #36 (line in Coconut source)
        penWidth: Measure  #36 (line in Coconut source)
        penColor: Colour  #36 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #36 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #36 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #36 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #36 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #36 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (penWidth, penColor,) = _coconut.data_field_getters(2)  #36 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #36 (line in Coconut source)
    def __new__(cls,  #36 (line in Coconut source)
        penWidth: Measure=atLeast(normalized(0.004), output(0.5)),  #37 (line in Coconut source)
        penColor: Colour=black):  #38 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (penWidth, penColor))  #36 (line in Coconut source)
    if not TYPE_CHECKING:  #36 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1]}  #36 (line in Coconut source)
        _field_defaults = {"penWidth": __new__.__defaults__[0], "penColor": __new__.__defaults__[1]}  #36 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('penWidth', 'penColor'))  #36 (line in Coconut source)

class TurtlePath(_coconut.NamedTuple("TurtlePath", [("penStyle", 'PenStyle'), ("turtleTrail", 'Located[Trail]')])):  #45 (line in Coconut source)
    """
    data TurtlePath n = TurtlePath {penStyle :: PenStyle n, turtleTrail :: Located (Trail V2 n)}
    """  #48 (line in Coconut source)


    __slots__ = ()  #45 (line in Coconut source)
    _coconut_is_data = True  #45 (line in Coconut source)
    __match_args__ = ('penStyle', 'turtleTrail')  #45 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #45 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #45 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #45 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #45 (line in Coconut source)
    def __eq__(self, other):  #45 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #45 (line in Coconut source)
    def __hash__(self):  #45 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #45 (line in Coconut source)
    if not TYPE_CHECKING:  #45 (line in Coconut source)
        penStyle: PenStyle  #45 (line in Coconut source)
        turtleTrail: Located[Trail]  #45 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #45 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #45 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #45 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #45 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #45 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (penStyle, turtleTrail,) = _coconut.data_field_getters(2)  #45 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #45 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('penStyle', 'turtleTrail'))  #45 (line in Coconut source)

class TurtleState(_coconut.NamedTuple("TurtleState", [("isPenDown", 'bool'), ("penPos", 'Point'), ("heading", 'Angle'), ("currTrail", 'Located[Trail]'), ("currPenStyle", 'PenStyle'), ("paths", '_coconut.typing.Sequence[TurtlePath]')])):  #51 (line in Coconut source)
    """
    data TurtleState n = TurtleState
        { isPenDown :: Bool, penPos :: P2 n, heading :: Angle n
        , currTrail :: Located (Trail' Line V2 n), currPenStyle :: PenStyle n
        , paths :: [TurtlePath n] }
    -- where paths has what's done, with the newest first, and currTrail what's being drawn
    """  #65 (line in Coconut source)


    #: startTurtle :: TurtleState n
    #: -- a turtle at the origin that faces right, with its pen down
    __slots__ = ()  #51 (line in Coconut source)
    _coconut_is_data = True  #51 (line in Coconut source)
    __match_args__ = ('isPenDown', 'penPos', 'heading', 'currTrail', 'currPenStyle', 'paths')  #51 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #51 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #51 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #51 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #51 (line in Coconut source)
    def __eq__(self, other):  #51 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #51 (line in Coconut source)
    def __hash__(self):  #51 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #51 (line in Coconut source)
    if not TYPE_CHECKING:  #51 (line in Coconut source)
        isPenDown: bool  #51 (line in Coconut source)
        penPos: Point  #51 (line in Coconut source)
        heading: Angle  #51 (line in Coconut source)
        currTrail: Located[Trail]  #51 (line in Coconut source)
        currPenStyle: PenStyle  #51 (line in Coconut source)
        paths: _coconut.typing.Sequence[TurtlePath]  #51 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #51 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #51 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #51 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #51 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #51 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (isPenDown, penPos, heading, currTrail, currPenStyle, paths,) = _coconut.data_field_getters(6)  #51 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #51 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('isPenDown', 'penPos', 'heading', 'currTrail', 'currPenStyle', 'paths'))  #51 (line in Coconut source)

startTurtle = TurtleState(True, origin, Angle(0), at(emptyLine, origin), PenStyle(), ())  #70 (line in Coconut source)


@_coconut_tco  #73 (line in Coconut source)
def moveTurtle(s: Segment, t: TurtleState) -> TurtleState:  #73 (line in Coconut source)
    """
    moveTurtle :: Segment Closed V2 n -> TurtleState n -> TurtleState n
    -- along a segment, as if the turtle faced right
    """  #77 (line in Coconut source)
    turned = rotate(t.heading, s)  #78 (line in Coconut source)
    there = P(t.penPos.unP + segOffset(turned))  #79 (line in Coconut source)
    if t.isPenDown:  #85 (line in Coconut source)
        return _coconut_tail_call_of(t._replace)(  #81 (line in Coconut source)
                penPos=there,  #82 (line in Coconut source)
                currTrail=mapLoc(_coconut.operator.methodcaller("__mappend__", trailFromSegments([turned,])), t.currTrail))  #83 (line in Coconut source)
    return _coconut_tail_call_of(t._replace)(penPos=there)  #85 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(moveTurtle)  #73 (line in Coconut source)


@_coconut_tco  #90 (line in Coconut source)
def forward(x: float, t: TurtleState) -> TurtleState:  #90 (line in Coconut source)
    """
    forward :: n -> TurtleState n -> TurtleState n
    """  #93 (line in Coconut source)
    return _coconut_tail_call_of(moveTurtle)(straight(V2(x, 0)), t)  #94 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(forward)  #90 (line in Coconut source)


@_coconut_tco  #97 (line in Coconut source)
def backward(x: float, t: TurtleState) -> TurtleState:  #97 (line in Coconut source)
    """
    backward :: n -> TurtleState n -> TurtleState n
    """  #100 (line in Coconut source)
    return _coconut_tail_call_of(moveTurtle)(straight(V2(-x, 0)), t)  #101 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(backward)  #97 (line in Coconut source)


@_coconut_tco  #104 (line in Coconut source)
def _degrees(d: float) -> Angle:  #104 (line in Coconut source)
    return _coconut_tail_call_of(Angle)(_math.radians(d))  #104 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_degrees)  #104 (line in Coconut source)


@_coconut_tco  #107 (line in Coconut source)
def left(d: float, t: TurtleState) -> TurtleState:  #107 (line in Coconut source)
    """
    left :: n -> TurtleState n -> TurtleState n
    -- turns by some degrees
    """  #111 (line in Coconut source)
    return _coconut_tail_call_of(t._replace)(heading=t.heading + _degrees(d))  #112 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(left)  #107 (line in Coconut source)


@_coconut_tco  #115 (line in Coconut source)
def right(d: float, t: TurtleState) -> TurtleState:  #115 (line in Coconut source)
    """
    right :: n -> TurtleState n -> TurtleState n
    """  #118 (line in Coconut source)
    return _coconut_tail_call_of(t._replace)(heading=t.heading - _degrees(d))  #119 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(right)  #115 (line in Coconut source)


@_coconut_tco  #122 (line in Coconut source)
def setHeading(d: float, t: TurtleState) -> TurtleState:  #122 (line in Coconut source)
    """
    setHeading :: n -> TurtleState n -> TurtleState n
    -- in degrees from facing right, where 90 is up
    """  #126 (line in Coconut source)
    return _coconut_tail_call_of(t._replace)(heading=_degrees(d))  #127 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setHeading)  #122 (line in Coconut source)


@_coconut_tco  #130 (line in Coconut source)
def towards(p: Point, t: TurtleState) -> TurtleState:  #130 (line in Coconut source)
    """
    towards :: P2 n -> TurtleState n -> TurtleState n
    -- turns to face a point (Haskell's mixes up x and y)
    """  #134 (line in Coconut source)
    _coconut_where_v_0 = p.unP - t.penPos.unP  #136 (line in Coconut source)


    return _coconut_tail_call_of(t._replace)(heading=Angle(_math.atan2(_coconut_where_v_0.y, _coconut_where_v_0.x)))  #135 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(towards)  #130 (line in Coconut source)


def _add_trail(t: TurtleState, trail: Located[Trail]) -> _coconut.typing.Sequence[TurtlePath]:  #139 (line in Coconut source)
    return t.paths if isTrailEmpty(trail) else (TurtlePath(t.currPenStyle, trail), *t.paths)  #140 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_add_trail)  #139 (line in Coconut source)


@_coconut_tco  #143 (line in Coconut source)
def penHop(t: TurtleState) -> TurtleState:  #143 (line in Coconut source)
    """
    penHop :: TurtleState n -> TurtleState n
    -- starts another trail where the turtle is
    """  #147 (line in Coconut source)
    return _coconut_tail_call_of(t._replace)(currTrail=at(emptyLine, t.penPos), paths=_add_trail(t, t.currTrail))  #148 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(penHop)  #143 (line in Coconut source)


@_coconut_tco  #151 (line in Coconut source)
def penUp(t: TurtleState) -> TurtleState:  #151 (line in Coconut source)
    """
    penUp :: TurtleState n -> TurtleState n
    """  #154 (line in Coconut source)
    if t.isPenDown:  #155 (line in Coconut source)
        return _coconut_tail_call_of(penHop(t)._replace)(isPenDown=False)  #155 (line in Coconut source)
    return t  #155 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(penUp)  #151 (line in Coconut source)


@_coconut_tco  #158 (line in Coconut source)
def penDown(t: TurtleState) -> TurtleState:  #158 (line in Coconut source)
    """
    penDown :: TurtleState n -> TurtleState n
    """  #161 (line in Coconut source)
    if t.isPenDown:  #162 (line in Coconut source)
        return t  #162 (line in Coconut source)
    return _coconut_tail_call_of(penHop(t)._replace)(isPenDown=True)  #162 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(penDown)  #158 (line in Coconut source)


@_coconut_tco  #165 (line in Coconut source)
def closeCurrent(t: TurtleState) -> TurtleState:  #165 (line in Coconut source)
    """
    closeCurrent :: TurtleState n -> TurtleState n
    -- goes back to where the current trail started, which makes it a loop
    """  #169 (line in Coconut source)
    _coconut_where_start_0 = t.currTrail.loc  #179 (line in Coconut source)


    if t.isPenDown:  #176 (line in Coconut source)
        return _coconut_tail_call_of(t._replace)(  #171 (line in Coconut source)
                penPos=_coconut_where_start_0,  #172 (line in Coconut source)
                currTrail=at(emptyLine, _coconut_where_start_0),  #173 (line in Coconut source)
                paths=_add_trail(t, mapLoc(closeLine, t.currTrail)))  #174 (line in Coconut source)
    return t  #176 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(closeCurrent)  #165 (line in Coconut source)


@_coconut_tco  #182 (line in Coconut source)
def setPenPos(p: Point, t: TurtleState) -> TurtleState:  #182 (line in Coconut source)
    """
    setPenPos :: P2 n -> TurtleState n -> TurtleState n
    -- goes there without drawing
    """  #186 (line in Coconut source)
    return _coconut_tail_call_of(penHop)(t._replace(penPos=p))  #187 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setPenPos)  #182 (line in Coconut source)


@_coconut_tco  #190 (line in Coconut source)
def _styled(t: TurtleState, **changes: T.Any) -> TurtleState:  #190 (line in Coconut source)
    _coconut_where_hopped_0 = penHop(t)  #192 (line in Coconut source)


    return _coconut_tail_call_of(_coconut_where_hopped_0._replace)(currPenStyle=t.currPenStyle._replace(**changes))  #191 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_styled)  #190 (line in Coconut source)


@_coconut_tco  #195 (line in Coconut source)
def setPenWidth(w: Measure, t: TurtleState) -> TurtleState:  #195 (line in Coconut source)
    """
    setPenWidth :: Measure n -> TurtleState n -> TurtleState n
    """  #198 (line in Coconut source)
    return _coconut_tail_call_of(_styled)(t, penWidth=w)  #199 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setPenWidth)  #195 (line in Coconut source)


@_coconut_tco  #202 (line in Coconut source)
def setPenColour(c: Colour, t: TurtleState) -> TurtleState:  #202 (line in Coconut source)
    """
    setPenColour :: Colour Double -> TurtleState n -> TurtleState n
    """  #205 (line in Coconut source)
    return _coconut_tail_call_of(_styled)(t, penColor=c)  #206 (line in Coconut source)


#: setPenColor :: Colour Double -> TurtleState n -> TurtleState n
if not TYPE_CHECKING: _coconut_lazy_annotate_def(setPenColour)  #202 (line in Coconut source)


setPenColor = setPenColour  #210 (line in Coconut source)


@_coconut_tco  #213 (line in Coconut source)
def getTurtleDiagram(t: TurtleState) -> QDiagram:  #213 (line in Coconut source)
    """
    getTurtleDiagram :: TurtleState n -> QDiagram b V2 n Any
    """  #216 (line in Coconut source)
    return _coconut_tail_call_of(mconcat)(  #217 (line in Coconut source)
        [(lineColor)(path.penStyle.penColor,  #220 (line in Coconut source)
        (lineWidth)(path.penStyle.penWidth,  #219 (line in Coconut source)
        trailLike(path.turtleTrail)))  #218 (line in Coconut source)
        for path in penUp(t).paths])  #221 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getTurtleDiagram)  #213 (line in Coconut source)


@_coconut_tco  #225 (line in Coconut source)
def getTurtlePath(t: TurtleState) -> Path:  #225 (line in Coconut source)
    """
    getTurtlePath :: TurtleState n -> Path V2 n
    """  #228 (line in Coconut source)
    return _coconut_tail_call_of(Path)(tuple((path.turtleTrail for path in penUp(t).paths)))  #229 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getTurtlePath)  #225 (line in Coconut source)


__all__ = [  #232 (line in Coconut source)
    "backward",  #233 (line in Coconut source)
    "closeCurrent",  #234 (line in Coconut source)
    "forward",  #235 (line in Coconut source)
    "getTurtleDiagram",  #236 (line in Coconut source)
    "getTurtlePath",  #237 (line in Coconut source)
    "left",  #238 (line in Coconut source)
    "moveTurtle",  #239 (line in Coconut source)
    "penDown",  #240 (line in Coconut source)
    "penHop",  #241 (line in Coconut source)
    "PenStyle",  #242 (line in Coconut source)
    "penUp",  #243 (line in Coconut source)
    "right",  #244 (line in Coconut source)
    "setHeading",  #245 (line in Coconut source)
    "setPenColor",  #246 (line in Coconut source)
    "setPenColour",  #247 (line in Coconut source)
    "setPenPos",  #248 (line in Coconut source)
    "setPenWidth",  #249 (line in Coconut source)
    "startTurtle",  #250 (line in Coconut source)
    "towards",  #251 (line in Coconut source)
    "TurtlePath",  #252 (line in Coconut source)
    "TurtleState"]  #253 (line in Coconut source)
