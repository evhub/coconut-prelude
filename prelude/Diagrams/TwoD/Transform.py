#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xf4d9c57c

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../../prelude-source/Diagrams/TwoD/Transform.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Diagrams.TwoD.Transform (the diagrams-lib package): turning, scaling,
moving, reflecting, and shearing things in the plane.

    square(1) |> scaleX$(2) |> rotate$(45 @@ deg) |> translateY$(3)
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



from prelude.Control.Lens.Iso import iso  #8 (line in Coconut source)
from prelude.Control.Lens.Type import Iso  #9 (line in Coconut source)
from prelude.Diagrams.Angle import Angle  # NOQA (re-exported)  #10 (line in Coconut source)
from prelude.Diagrams.Angle import _get_theta  # NOQA (re-exported)  #10 (line in Coconut source)
from prelude.Diagrams.Angle import rotate  # NOQA (re-exported)  #10 (line in Coconut source)
from prelude.Diagrams.Angle import rotation  # NOQA (re-exported)  #10 (line in Coconut source)
from prelude.Diagrams.Core.Envelope import diameter  #11 (line in Coconut source)
from prelude.Diagrams.Core.Transform import Transformation  # NOQA (re-exported)  #12 (line in Coconut source)
from prelude.Diagrams.Core.Transform import Vector  # NOQA (re-exported)  #12 (line in Coconut source)
from prelude.Diagrams.Core.Transform import inv  # NOQA (re-exported)  #12 (line in Coconut source)
from prelude.Diagrams.Core.Transform import scale  # NOQA (re-exported)  #12 (line in Coconut source)
from prelude.Diagrams.Core.Transform import scaling  # NOQA (re-exported)  #12 (line in Coconut source)
from prelude.Diagrams.Core.Transform import transform  # NOQA (re-exported)  #12 (line in Coconut source)
from prelude.Diagrams.Core.Transform import translate  # NOQA (re-exported)  #12 (line in Coconut source)
from prelude.Diagrams.Core.Transform import translation  # NOQA (re-exported)  #12 (line in Coconut source)
from prelude.Diagrams.Direction import Direction  #22 (line in Coconut source)
from prelude.Diagrams.TwoD.Types import T2  #23 (line in Coconut source)
from prelude.Diagrams.TwoD.Vector import unitX  #24 (line in Coconut source)
from prelude.Diagrams.TwoD.Vector import unitY  #24 (line in Coconut source)
from prelude.Linear.Affine import Point  #25 (line in Coconut source)
from prelude.Linear.V2 import V2  #26 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #29 (line in Coconut source)

@_coconut_tco  #33 (line in Coconut source)
def rotateBy(turns: float, x: _coconut_typevar_A_0) -> _coconut_typevar_A_0:  #29 (line in Coconut source)
    """
    rotateBy :: Transformable t => n -> t -> t
    -- by some part of a turn
    """  #33 (line in Coconut source)
    return _coconut_tail_call_of(rotate)(Angle(turns * 6.283185307179586), x)  #34 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(rotateBy)  #29 (line in Coconut source)


@_coconut_tco  #37 (line in Coconut source)
def rotated(a: Angle) -> Iso:  #37 (line in Coconut source)
    """
    rotated :: Angle n -> Iso a b a b
    -- to work on something as if it were turned
    """  #41 (line in Coconut source)
    return _coconut_tail_call_of(iso)(_coconut_partial(rotate, a), _coconut_partial(rotate, -a))  #42 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(rotated)  #37 (line in Coconut source)


@_coconut_tco  #45 (line in Coconut source)
def _around(p: Point, t: T2) -> T2:  #45 (line in Coconut source)
    """What t does if p is the origin."""  #46 (line in Coconut source)
    return _coconut_tail_call_of(translation(p.unP).__mappend__(t).__mappend__)(translation(V2(-p.unP.x, -p.unP.y)))  #47 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_around)  #45 (line in Coconut source)


@_coconut_tco  #50 (line in Coconut source)
def rotationAround(p: Point, a: Angle) -> T2:  #50 (line in Coconut source)
    """
    rotationAround :: P2 n -> Angle n -> T2 n
    """  #53 (line in Coconut source)
    return _coconut_tail_call_of(_around)(p, rotation(a))  #54 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(rotationAround)  #50 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #57 (line in Coconut source)

@_coconut_tco  #60 (line in Coconut source)
def rotateAround(p: Point, a: Angle, x: _coconut_typevar_A_1) -> _coconut_typevar_A_1:  #57 (line in Coconut source)
    """
    rotateAround :: Transformable t => P2 n -> Angle n -> t -> t
    """  #60 (line in Coconut source)
    return _coconut_tail_call_of(transform)(rotationAround(p, a), x)  #61 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(rotateAround)  #57 (line in Coconut source)


@_coconut_tco  #64 (line in Coconut source)
def rotationTo(d: Direction) -> T2:  #64 (line in Coconut source)
    """
    rotationTo :: Direction V2 n -> T2 n
    -- which turns the x axis to be in that direction
    """  #68 (line in Coconut source)
    return _coconut_tail_call_of(rotation)(_get_theta(d))  #69 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(rotationTo)  #64 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #72 (line in Coconut source)

@_coconut_tco  #75 (line in Coconut source)
def rotateTo(d: Direction, x: _coconut_typevar_A_2) -> _coconut_typevar_A_2:  #72 (line in Coconut source)
    """
    rotateTo :: Transformable t => Direction V2 n -> t -> t
    """  #75 (line in Coconut source)
    return _coconut_tail_call_of(transform)(rotationTo(d), x)  #76 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(rotateTo)  #72 (line in Coconut source)


def _nonzero(name: str, s: float) -> float:  #79 (line in Coconut source)
    if s == 0:  #80 (line in Coconut source)
        raise ValueError(f"{name}: can't scale by zero")  #81 (line in Coconut source)
    return s  #82 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_nonzero)  #79 (line in Coconut source)


@_coconut_tco  #85 (line in Coconut source)
def scalingX(s: float) -> Transformation:  #85 (line in Coconut source)
    """
    scalingX :: n -> Transformation v n
    """  #88 (line in Coconut source)
    return _coconut_tail_call_of(Transformation)(_nonzero("scalingX", s), 0, 0, 1, 0, 0)  #89 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(scalingX)  #85 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #92 (line in Coconut source)

@_coconut_tco  #95 (line in Coconut source)
def scaleX(s: float, x: _coconut_typevar_A_3) -> _coconut_typevar_A_3:  #92 (line in Coconut source)
    """
    scaleX :: Transformable t => n -> t -> t
    """  #95 (line in Coconut source)
    return _coconut_tail_call_of(transform)(scalingX(s), x)  #96 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(scaleX)  #92 (line in Coconut source)


@_coconut_tco  #99 (line in Coconut source)
def scalingY(s: float) -> Transformation:  #99 (line in Coconut source)
    """
    scalingY :: n -> Transformation v n
    """  #102 (line in Coconut source)
    return _coconut_tail_call_of(Transformation)(1, 0, 0, _nonzero("scalingY", s), 0, 0)  #103 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(scalingY)  #99 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #106 (line in Coconut source)

@_coconut_tco  #109 (line in Coconut source)
def scaleY(s: float, x: _coconut_typevar_A_4) -> _coconut_typevar_A_4:  #106 (line in Coconut source)
    """
    scaleY :: Transformable t => n -> t -> t
    """  #109 (line in Coconut source)
    return _coconut_tail_call_of(transform)(scalingY(s), x)  #110 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(scaleY)  #106 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #113 (line in Coconut source)

@_coconut_tco  #117 (line in Coconut source)
def scaleToX(width: float, x: _coconut_typevar_A_5) -> _coconut_typevar_A_5:  #113 (line in Coconut source)
    """
    scaleToX :: (Enveloped t, Transformable t) => n -> t -> t
    -- makes something as wide as that, without changing how high it is
    """  #117 (line in Coconut source)
    return _coconut_tail_call_of(scaleX)(width / diameter(unitX, x), x)  #118 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(scaleToX)  #113 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #121 (line in Coconut source)

@_coconut_tco  #124 (line in Coconut source)
def scaleToY(height: float, x: _coconut_typevar_A_6) -> _coconut_typevar_A_6:  #121 (line in Coconut source)
    """
    scaleToY :: (Enveloped t, Transformable t) => n -> t -> t
    """  #124 (line in Coconut source)
    return _coconut_tail_call_of(scaleY)(height / diameter(unitY, x), x)  #125 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(scaleToY)  #121 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #128 (line in Coconut source)

@_coconut_tco  #132 (line in Coconut source)
def scaleUToX(width: float, x: _coconut_typevar_A_7) -> _coconut_typevar_A_7:  #128 (line in Coconut source)
    """
    scaleUToX :: (Enveloped t, Transformable t) => n -> t -> t
    -- makes something as wide as that, and higher by as much
    """  #132 (line in Coconut source)
    return _coconut_tail_call_of(scale)(width / diameter(unitX, x), x)  #133 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(scaleUToX)  #128 (line in Coconut source)


_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #136 (line in Coconut source)

@_coconut_tco  #139 (line in Coconut source)
def scaleUToY(height: float, x: _coconut_typevar_A_8) -> _coconut_typevar_A_8:  #136 (line in Coconut source)
    """
    scaleUToY :: (Enveloped t, Transformable t) => n -> t -> t
    """  #139 (line in Coconut source)
    return _coconut_tail_call_of(scale)(height / diameter(unitY, x), x)  #140 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(scaleUToY)  #136 (line in Coconut source)


@_coconut_tco  #143 (line in Coconut source)
def translationX(d: float) -> Transformation:  #143 (line in Coconut source)
    """
    translationX :: n -> Transformation v n
    """  #146 (line in Coconut source)
    return _coconut_tail_call_of(translation)(V2(d, 0))  #147 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(translationX)  #143 (line in Coconut source)


_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #150 (line in Coconut source)

@_coconut_tco  #153 (line in Coconut source)
def translateX(d: float, x: _coconut_typevar_A_9) -> _coconut_typevar_A_9:  #150 (line in Coconut source)
    """
    translateX :: Transformable t => n -> t -> t
    """  #153 (line in Coconut source)
    return _coconut_tail_call_of(transform)(translationX(d), x)  #154 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(translateX)  #150 (line in Coconut source)


@_coconut_tco  #157 (line in Coconut source)
def translationY(d: float) -> Transformation:  #157 (line in Coconut source)
    """
    translationY :: n -> Transformation v n
    """  #160 (line in Coconut source)
    return _coconut_tail_call_of(translation)(V2(0, d))  #161 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(translationY)  #157 (line in Coconut source)


_coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", infer_variance=True)  #164 (line in Coconut source)

@_coconut_tco  #167 (line in Coconut source)
def translateY(d: float, x: _coconut_typevar_A_10) -> _coconut_typevar_A_10:  #164 (line in Coconut source)
    """
    translateY :: Transformable t => n -> t -> t
    """  #167 (line in Coconut source)
    return _coconut_tail_call_of(transform)(translationY(d), x)  #168 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(translateY)  #164 (line in Coconut source)


@_coconut_tco  #171 (line in Coconut source)
def scalingRotationTo(v: Vector) -> T2:  #171 (line in Coconut source)
    """
    scalingRotationTo :: V2 n -> T2 n
    -- which takes unitX to v
    """  #175 (line in Coconut source)
    return _coconut_tail_call_of(Transformation)(v.x, -v.y, v.y, v.x, 0, 0)  #176 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(scalingRotationTo)  #171 (line in Coconut source)


_coconut_typevar_A_11 = _coconut.typing.TypeVar("_coconut_typevar_A_11", infer_variance=True)  #179 (line in Coconut source)

@_coconut_tco  #182 (line in Coconut source)
def scaleRotateTo(v: Vector, x: _coconut_typevar_A_11) -> _coconut_typevar_A_11:  #179 (line in Coconut source)
    """
    scaleRotateTo :: Transformable t => V2 n -> t -> t
    """  #182 (line in Coconut source)
    return _coconut_tail_call_of(transform)(scalingRotationTo(v), x)  #183 (line in Coconut source)


#: reflectionX :: Transformation v n
#: -- which swaps left and right
if not TYPE_CHECKING: _coconut_lazy_annotate_def(scaleRotateTo)  #179 (line in Coconut source)


reflectionX = Transformation(-1, 0, 0, 1, 0, 0)  #188 (line in Coconut source)

#: reflectionY :: Transformation v n
#: -- which swaps up and down
reflectionY = Transformation(1, 0, 0, -1, 0, 0)  #192 (line in Coconut source)

#: reflectionXY :: Transformation v n
#: -- which swaps x and y
reflectionXY = Transformation(0, 1, 1, 0, 0, 0)  #196 (line in Coconut source)


_coconut_typevar_A_12 = _coconut.typing.TypeVar("_coconut_typevar_A_12", infer_variance=True)  #199 (line in Coconut source)

@_coconut_tco  #202 (line in Coconut source)
def reflectX(x: _coconut_typevar_A_12) -> _coconut_typevar_A_12:  #199 (line in Coconut source)
    """
    reflectX :: Transformable t => t -> t
    """  #202 (line in Coconut source)
    return _coconut_tail_call_of(transform)(reflectionX, x)  #203 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(reflectX)  #199 (line in Coconut source)


_coconut_typevar_A_13 = _coconut.typing.TypeVar("_coconut_typevar_A_13", infer_variance=True)  #206 (line in Coconut source)

@_coconut_tco  #209 (line in Coconut source)
def reflectY(x: _coconut_typevar_A_13) -> _coconut_typevar_A_13:  #206 (line in Coconut source)
    """
    reflectY :: Transformable t => t -> t
    """  #209 (line in Coconut source)
    return _coconut_tail_call_of(transform)(reflectionY, x)  #210 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(reflectY)  #206 (line in Coconut source)


_coconut_typevar_A_14 = _coconut.typing.TypeVar("_coconut_typevar_A_14", infer_variance=True)  #213 (line in Coconut source)

@_coconut_tco  #216 (line in Coconut source)
def reflectXY(x: _coconut_typevar_A_14) -> _coconut_typevar_A_14:  #213 (line in Coconut source)
    """
    reflectXY :: Transformable t => t -> t
    """  #216 (line in Coconut source)
    return _coconut_tail_call_of(transform)(reflectionXY, x)  #217 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(reflectXY)  #213 (line in Coconut source)


@_coconut_tco  #220 (line in Coconut source)
def reflectionAbout(p: Point, d: Direction) -> T2:  #220 (line in Coconut source)
    """
    reflectionAbout :: P2 n -> Direction V2 n -> T2 n
    -- in the line through p in that direction
    """  #224 (line in Coconut source)
    turned = rotationTo(d)  #225 (line in Coconut source)
    return _coconut_tail_call_of(_around)(p, turned.__mappend__(reflectionY).__mappend__(inv(turned)))  #226 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(reflectionAbout)  #220 (line in Coconut source)


_coconut_typevar_A_15 = _coconut.typing.TypeVar("_coconut_typevar_A_15", infer_variance=True)  #229 (line in Coconut source)

@_coconut_tco  #232 (line in Coconut source)
def reflectAbout(p: Point, d: Direction, x: _coconut_typevar_A_15) -> _coconut_typevar_A_15:  #229 (line in Coconut source)
    """
    reflectAbout :: Transformable t => P2 n -> Direction V2 n -> t -> t
    """  #232 (line in Coconut source)
    return _coconut_tail_call_of(transform)(reflectionAbout(p, d), x)  #233 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(reflectAbout)  #229 (line in Coconut source)


@_coconut_tco  #236 (line in Coconut source)
def shearingX(d: float) -> T2:  #236 (line in Coconut source)
    """
    shearingX :: n -> T2 n
    -- which moves things to the right by d times how far up they are
    """  #240 (line in Coconut source)
    return _coconut_tail_call_of(Transformation)(1, d, 0, 1, 0, 0)  #241 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(shearingX)  #236 (line in Coconut source)


_coconut_typevar_A_16 = _coconut.typing.TypeVar("_coconut_typevar_A_16", infer_variance=True)  #244 (line in Coconut source)

@_coconut_tco  #247 (line in Coconut source)
def shearX(d: float, x: _coconut_typevar_A_16) -> _coconut_typevar_A_16:  #244 (line in Coconut source)
    """
    shearX :: Transformable t => n -> t -> t
    """  #247 (line in Coconut source)
    return _coconut_tail_call_of(transform)(shearingX(d), x)  #248 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(shearX)  #244 (line in Coconut source)


@_coconut_tco  #251 (line in Coconut source)
def shearingY(d: float) -> T2:  #251 (line in Coconut source)
    """
    shearingY :: n -> T2 n
    """  #254 (line in Coconut source)
    return _coconut_tail_call_of(Transformation)(1, 0, d, 1, 0, 0)  #255 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(shearingY)  #251 (line in Coconut source)


_coconut_typevar_A_17 = _coconut.typing.TypeVar("_coconut_typevar_A_17", infer_variance=True)  #258 (line in Coconut source)

@_coconut_tco  #261 (line in Coconut source)
def shearY(d: float, x: _coconut_typevar_A_17) -> _coconut_typevar_A_17:  #258 (line in Coconut source)
    """
    shearY :: Transformable t => n -> t -> t
    """  #261 (line in Coconut source)
    return _coconut_tail_call_of(transform)(shearingY(d), x)  #262 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(shearY)  #258 (line in Coconut source)


__all__ = [  #265 (line in Coconut source)
    "T2",  #266 (line in Coconut source)
    "rotation",  #267 (line in Coconut source)
    "rotate",  #268 (line in Coconut source)
    "rotateBy",  #269 (line in Coconut source)
    "rotated",  #270 (line in Coconut source)
    "rotationAround",  #271 (line in Coconut source)
    "rotateAround",  #272 (line in Coconut source)
    "rotationTo",  #273 (line in Coconut source)
    "rotateTo",  #274 (line in Coconut source)
    "scalingX",  #275 (line in Coconut source)
    "scaleX",  #276 (line in Coconut source)
    "scalingY",  #277 (line in Coconut source)
    "scaleY",  #278 (line in Coconut source)
    "scaling",  #279 (line in Coconut source)
    "scale",  #280 (line in Coconut source)
    "scaleToX",  #281 (line in Coconut source)
    "scaleToY",  #282 (line in Coconut source)
    "scaleUToX",  #283 (line in Coconut source)
    "scaleUToY",  #284 (line in Coconut source)
    "translationX",  #285 (line in Coconut source)
    "translateX",  #286 (line in Coconut source)
    "translationY",  #287 (line in Coconut source)
    "translateY",  #288 (line in Coconut source)
    "translation",  #289 (line in Coconut source)
    "translate",  #290 (line in Coconut source)
    "scalingRotationTo",  #291 (line in Coconut source)
    "scaleRotateTo",  #292 (line in Coconut source)
    "reflectionX",  #293 (line in Coconut source)
    "reflectX",  #294 (line in Coconut source)
    "reflectionY",  #295 (line in Coconut source)
    "reflectY",  #296 (line in Coconut source)
    "reflectionXY",  #297 (line in Coconut source)
    "reflectXY",  #298 (line in Coconut source)
    "reflectionAbout",  #299 (line in Coconut source)
    "reflectAbout",  #300 (line in Coconut source)
    "shearingX",  #301 (line in Coconut source)
    "shearX",  #302 (line in Coconut source)
    "shearingY",  #303 (line in Coconut source)
    "shearY"]  #304 (line in Coconut source)
