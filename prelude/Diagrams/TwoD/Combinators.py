#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x3ca0a8f1

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../../prelude-source/Diagrams/TwoD/Combinators.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Diagrams.TwoD.Combinators (the diagrams-lib package): diagrams in rows and
columns.

    circle(1) ||| square(2) === triangle(1)
    vsep(0.5, [hsep(0.1, map(circle, [1, 2])), square(3)]) |> bgFrame$(1, lightblue)

As with all of Coconut's custom operators, ||| and === go from left to right,
so rows inside of columns need parentheses.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev75', '39', True)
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



from prelude.base.classes import mempty  #12 (line in Coconut source)
from prelude.Data.Colour import AlphaColour  #13 (line in Coconut source)
from prelude.Data.Colour import Colour  #13 (line in Coconut source)
from prelude.Diagrams.Attributes import lwO  #14 (line in Coconut source)
from prelude.Diagrams.BoundingBox import boundingBox  #15 (line in Coconut source)
from prelude.Diagrams.BoundingBox import boxFit  #15 (line in Coconut source)
from prelude.Diagrams.Combinators import CatOpts  #16 (line in Coconut source)
from prelude.Diagrams.Combinators import beside  #16 (line in Coconut source)
from prelude.Diagrams.Combinators import cat_  #16 (line in Coconut source)
from prelude.Diagrams.Combinators import extrudeEnvelope  #16 (line in Coconut source)
from prelude.Diagrams.Combinators import frame  #16 (line in Coconut source)
from prelude.Diagrams.Combinators import intrudeEnvelope  #16 (line in Coconut source)
from prelude.Diagrams.Combinators import phantom  #16 (line in Coconut source)
from prelude.Diagrams.Combinators import strut  #16 (line in Coconut source)
from prelude.Diagrams.Combinators import withEnvelope  #16 (line in Coconut source)
from prelude.Diagrams.Core.Envelope import getEnvelope  #27 (line in Coconut source)
from prelude.Diagrams.Core.Transform import Vector  #28 (line in Coconut source)
from prelude.Diagrams.Core.Transform import translate  #28 (line in Coconut source)
from prelude.Diagrams.Core.Types import QDiagram  #29 (line in Coconut source)
from prelude.Diagrams.Query import value  #30 (line in Coconut source)
from prelude.Diagrams.Segment import FLinear  #31 (line in Coconut source)
from prelude.Diagrams.TwoD.Attributes import fc  #32 (line in Coconut source)
from prelude.Diagrams.TwoD.Shapes import rect  #33 (line in Coconut source)
from prelude.Diagrams.TwoD.Transform import scaleX  #34 (line in Coconut source)
from prelude.Diagrams.TwoD.Transform import scaleY  #34 (line in Coconut source)
from prelude.Diagrams.TwoD.Vector import unit_Y  #35 (line in Coconut source)
from prelude.Diagrams.TwoD.Vector import unitX  #35 (line in Coconut source)
from prelude.Linear.Affine import P  #36 (line in Coconut source)
from prelude.Linear.Affine import Point  #36 (line in Coconut source)
from prelude.Linear.V2 import V2  #37 (line in Coconut source)

if TYPE_CHECKING:  #39 (line in Coconut source)
    import typing as T  #39 (line in Coconut source)
else:  #39 (line in Coconut source)
    try:  #39 (line in Coconut source)
        T = _coconut.typing  #39 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #39 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #39 (line in Coconut source)




@_coconut_tco  #46 (line in Coconut source)
def _coconut_op_U7c_U7c_U7c(x: T.Any, y: T.Any) -> T.Any:  #46 (line in Coconut source)
    """
    (|||) :: (Juxtaposable a, Semigroup a) => a -> a -> a
    -- y to the right of x
    """  #50 (line in Coconut source)
    return _coconut_tail_call_of(beside)(unitX, x, y)  #51 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U7c_U7c_U7c)  #46 (line in Coconut source)


@_coconut_tco  #54 (line in Coconut source)
def _coconut_op_U3d_U3d_U3d(x: T.Any, y: T.Any) -> T.Any:  #54 (line in Coconut source)
    """
    (===) :: (Juxtaposable a, Semigroup a) => a -> a -> a
    -- y below x
    """  #58 (line in Coconut source)
    return _coconut_tail_call_of(beside)(unit_Y, x, y)  #59 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3d_U3d_U3d)  #54 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #62 (line in Coconut source)

@_coconut_tco  #66 (line in Coconut source)
def hcat(xs: _coconut.typing.Iterable[_coconut_typevar_A_0]) -> _coconut_typevar_A_0:  #62 (line in Coconut source)
    """
    hcat :: (HasOrigin a, Juxtaposable a, Monoid a) => [a] -> a
    -- in a row, from left to right
    """  #66 (line in Coconut source)
    return _coconut_tail_call_of(cat_)(unitX, CatOpts(), xs)  #67 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hcat)  #62 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #70 (line in Coconut source)

@_coconut_tco  #73 (line in Coconut source)
def hcat_(opts: CatOpts, xs: _coconut.typing.Iterable[_coconut_typevar_A_1]) -> _coconut_typevar_A_1:  #70 (line in Coconut source)
    """
    hcat' :: (HasOrigin a, Juxtaposable a, Monoid a) => CatOpts n -> [a] -> a
    """  #73 (line in Coconut source)
    return _coconut_tail_call_of(cat_)(unitX, opts, xs)  #74 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hcat_)  #70 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #77 (line in Coconut source)

@_coconut_tco  #81 (line in Coconut source)
def hsep(s: float, xs: _coconut.typing.Iterable[_coconut_typevar_A_2]) -> _coconut_typevar_A_2:  #77 (line in Coconut source)
    """
    hsep :: (HasOrigin a, Juxtaposable a, Monoid a) => n -> [a] -> a
    -- with s between them
    """  #81 (line in Coconut source)
    return _coconut_tail_call_of(cat_)(unitX, CatOpts(sep=s), xs)  #82 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hsep)  #77 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #85 (line in Coconut source)

@_coconut_tco  #89 (line in Coconut source)
def vcat(xs: _coconut.typing.Iterable[_coconut_typevar_A_3]) -> _coconut_typevar_A_3:  #85 (line in Coconut source)
    """
    vcat :: (HasOrigin a, Juxtaposable a, Monoid a) => [a] -> a
    -- in a column, from top to bottom
    """  #89 (line in Coconut source)
    return _coconut_tail_call_of(cat_)(unit_Y, CatOpts(), xs)  #90 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(vcat)  #85 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #93 (line in Coconut source)

@_coconut_tco  #96 (line in Coconut source)
def vcat_(opts: CatOpts, xs: _coconut.typing.Iterable[_coconut_typevar_A_4]) -> _coconut_typevar_A_4:  #93 (line in Coconut source)
    """
    vcat' :: (HasOrigin a, Juxtaposable a, Monoid a) => CatOpts n -> [a] -> a
    """  #96 (line in Coconut source)
    return _coconut_tail_call_of(cat_)(unit_Y, opts, xs)  #97 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(vcat_)  #93 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #100 (line in Coconut source)

@_coconut_tco  #103 (line in Coconut source)
def vsep(s: float, xs: _coconut.typing.Iterable[_coconut_typevar_A_5]) -> _coconut_typevar_A_5:  #100 (line in Coconut source)
    """
    vsep :: (HasOrigin a, Juxtaposable a, Monoid a) => n -> [a] -> a
    """  #103 (line in Coconut source)
    return _coconut_tail_call_of(cat_)(unit_Y, CatOpts(sep=s), xs)  #104 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(vsep)  #100 (line in Coconut source)


@_coconut_tco  #107 (line in Coconut source)
def strutR2(v: Vector) -> QDiagram:  #107 (line in Coconut source)
    """
    strutR2 :: V2 n -> QDiagram b V2 n m
    -- a strut that also has a trace
    """  #111 (line in Coconut source)
    return _coconut_tail_call_of(phantom)(FLinear(P(v * 0.5), P(v * -0.5)))  #112 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(strutR2)  #107 (line in Coconut source)


@_coconut_tco  #115 (line in Coconut source)
def strutX(d: float) -> QDiagram:  #115 (line in Coconut source)
    """
    strutX :: n -> QDiagram b v n m
    -- an empty diagram that's d wide
    """  #119 (line in Coconut source)
    return _coconut_tail_call_of(strut)(V2(d, 0))  #120 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(strutX)  #115 (line in Coconut source)


@_coconut_tco  #123 (line in Coconut source)
def strutY(d: float) -> QDiagram:  #123 (line in Coconut source)
    """
    strutY :: n -> QDiagram b v n m
    -- an empty diagram that's d high
    """  #127 (line in Coconut source)
    return _coconut_tail_call_of(strut)(V2(0, d))  #128 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(strutY)  #123 (line in Coconut source)


@_coconut_tco  #131 (line in Coconut source)
def padX(s: float, d: QDiagram) -> QDiagram:  #131 (line in Coconut source)
    """
    padX :: n -> QDiagram b v n m -> QDiagram b v n m
    """  #134 (line in Coconut source)
    return _coconut_tail_call_of(withEnvelope)(scaleX(s, getEnvelope(d)), d)  #135 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(padX)  #131 (line in Coconut source)


@_coconut_tco  #138 (line in Coconut source)
def padY(s: float, d: QDiagram) -> QDiagram:  #138 (line in Coconut source)
    """
    padY :: n -> QDiagram b v n m -> QDiagram b v n m
    """  #141 (line in Coconut source)
    return _coconut_tail_call_of(withEnvelope)(scaleY(s, getEnvelope(d)), d)  #142 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(padY)  #138 (line in Coconut source)


@_coconut_tco  #145 (line in Coconut source)
def _extruded(v: Vector, s: float, d: QDiagram) -> QDiagram:  #145 (line in Coconut source)
    if s >= 0:  #146 (line in Coconut source)
        return _coconut_tail_call_of(extrudeEnvelope)(v * s, d)  #146 (line in Coconut source)
    return _coconut_tail_call_of(intrudeEnvelope)(v * -s, d)  #146 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_extruded)  #145 (line in Coconut source)


@_coconut_tco  #149 (line in Coconut source)
def extrudeLeft(s: float, d: QDiagram) -> QDiagram:  #149 (line in Coconut source)
    """
    extrudeLeft :: n -> QDiagram b V2 n m -> QDiagram b V2 n m
    -- makes a diagram take up s more room to its left, or less
    """  #153 (line in Coconut source)
    return _coconut_tail_call_of(_extruded)(V2(-1, 0), s, d)  #154 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(extrudeLeft)  #149 (line in Coconut source)


@_coconut_tco  #157 (line in Coconut source)
def extrudeRight(s: float, d: QDiagram) -> QDiagram:  #157 (line in Coconut source)
    """
    extrudeRight :: n -> QDiagram b V2 n m -> QDiagram b V2 n m
    """  #160 (line in Coconut source)
    return _coconut_tail_call_of(_extruded)(V2(1, 0), s, d)  #161 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(extrudeRight)  #157 (line in Coconut source)


@_coconut_tco  #164 (line in Coconut source)
def extrudeBottom(s: float, d: QDiagram) -> QDiagram:  #164 (line in Coconut source)
    """
    extrudeBottom :: n -> QDiagram b V2 n m -> QDiagram b V2 n m
    """  #167 (line in Coconut source)
    return _coconut_tail_call_of(_extruded)(V2(0, -1), s, d)  #168 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(extrudeBottom)  #164 (line in Coconut source)


@_coconut_tco  #171 (line in Coconut source)
def extrudeTop(s: float, d: QDiagram) -> QDiagram:  #171 (line in Coconut source)
    """
    extrudeTop :: n -> QDiagram b V2 n m -> QDiagram b V2 n m
    """  #174 (line in Coconut source)
    return _coconut_tail_call_of(_extruded)(V2(0, 1), s, d)  #175 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(extrudeTop)  #171 (line in Coconut source)


@_coconut_tco  #178 (line in Coconut source)
def rectEnvelope(p: Point, v: Vector, d: QDiagram) -> QDiagram:  #178 (line in Coconut source)
    """
    rectEnvelope :: Point V2 n -> V2 n -> QDiagram b V2 n m -> QDiagram b V2 n m
    -- with a rectangle for an envelope: its lower left corner, and its size
    """  #182 (line in Coconut source)
    return _coconut_tail_call_of(withEnvelope)(translate(p.unP + v * 0.5, getEnvelope(rect(v.x, v.y))), d)  #183 (line in Coconut source)


#: crop :: Point V2 n -> V2 n -> QDiagram b V2 n m -> QDiagram b V2 n m
#: -- when it's for a whole picture, what's outside isn't seen
if not TYPE_CHECKING: _coconut_lazy_annotate_def(rectEnvelope)  #178 (line in Coconut source)


crop = rectEnvelope  #188 (line in Coconut source)


@_coconut_tco  #191 (line in Coconut source)
def boundingRect(x: T.Any) -> QDiagram:  #191 (line in Coconut source)
    """
    boundingRect :: (Enveloped a, TrailLike t) => a -> t
    -- a rectangle around something
    """  #195 (line in Coconut source)
    return _coconut_tail_call_of(boxFit)(boundingBox(x), rect(1, 1))  #196 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(boundingRect)  #191 (line in Coconut source)


@_coconut_tco  #199 (line in Coconut source)
def bg(c: _coconut.typing.Union[Colour, AlphaColour], d: QDiagram) -> QDiagram:  #199 (line in Coconut source)
    """
    bg :: Colour Double -> QDiagram b V2 n q -> QDiagram b V2 n q
    -- a diagram on a background
    """  #203 (line in Coconut source)
    return _coconut_tail_call_of(d.__mappend__)(  #204 (line in Coconut source)
        (value)(mempty,  #208 (line in Coconut source)
        (fc)(c,  #207 (line in Coconut source)
        (lwO)(0,  #206 (line in Coconut source)
        boundingRect(d)))))  #205 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bg)  #199 (line in Coconut source)


@_coconut_tco  #212 (line in Coconut source)
def bgFrame(s: float, c: _coconut.typing.Union[Colour, AlphaColour], d: QDiagram) -> QDiagram:  #212 (line in Coconut source)
    """
    bgFrame :: n -> Colour Double -> QDiagram b V2 n q -> QDiagram b V2 n q
    -- on a background that's s larger on every side
    """  #216 (line in Coconut source)
    return _coconut_tail_call_of(d.__mappend__)(  #217 (line in Coconut source)
        (value)(mempty,  #221 (line in Coconut source)
        (fc)(c,  #220 (line in Coconut source)
        (lwO)(0,  #219 (line in Coconut source)
        boundingRect(frame(s, d))))))  #218 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bgFrame)  #212 (line in Coconut source)


__all__ = ["_coconut_op_U7c_U7c_U7c", "_coconut_op_U3d_U3d_U3d",  #225 (line in Coconut source)
    "hcat",  #228 (line in Coconut source)
    "hcat_",  #229 (line in Coconut source)
    "hsep",  #230 (line in Coconut source)
    "vcat",  #231 (line in Coconut source)
    "vcat_",  #232 (line in Coconut source)
    "vsep",  #233 (line in Coconut source)
    "strutR2",  #234 (line in Coconut source)
    "strutX",  #235 (line in Coconut source)
    "strutY",  #236 (line in Coconut source)
    "padX",  #237 (line in Coconut source)
    "padY",  #238 (line in Coconut source)
    "extrudeLeft",  #239 (line in Coconut source)
    "extrudeRight",  #240 (line in Coconut source)
    "extrudeBottom",  #241 (line in Coconut source)
    "extrudeTop",  #242 (line in Coconut source)
    "rectEnvelope",  #243 (line in Coconut source)
    "crop",  #244 (line in Coconut source)
    "boundingRect",  #245 (line in Coconut source)
    "bg",  #246 (line in Coconut source)
    "bgFrame"]  #247 (line in Coconut source)
