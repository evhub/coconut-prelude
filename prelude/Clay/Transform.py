#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xe559bb67

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../prelude-source/Clay/Transform.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Clay.Transform (from the clay package): transforming elements.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev75', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__)))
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
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-1])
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



from prelude.Clay.Property import _call  #5 (line in Coconut source)
from prelude.Clay.Property import noCommas  #5 (line in Coconut source)
from prelude.Clay.Property import Number  #5 (line in Coconut source)
from prelude.Clay.Property import Value  #5 (line in Coconut source)
from prelude.Clay.Size import _angle  #6 (line in Coconut source)
from prelude.Clay.Size import _length  #6 (line in Coconut source)
from prelude.Clay.Size import Angle  #6 (line in Coconut source)
from prelude.Clay.Size import Length  #6 (line in Coconut source)
from prelude.Clay.Stylesheet import _prefixed  #7 (line in Coconut source)
from prelude.Clay.Stylesheet import Css  #7 (line in Coconut source)


class Transformation(Value):  #10 (line in Coconut source)
    """
    newtype Transformation = Transformation Value
    -- it can be none too
    """  #14 (line in Coconut source)


#: transform :: Transformation -> Css
transform: _coconut.typing.Callable[[Transformation], Css] = _coconut_partial(_prefixed, "transform")  #18 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #18 (line in Coconut source)


class TransformStyle(Value):  #21 (line in Coconut source)
    """
    newtype TransformStyle = TransformStyle Value
    -- it can be inherit, initial, unset too
    """  #25 (line in Coconut source)


#: transformStyle :: TransformStyle -> Css
transformStyle: _coconut.typing.Callable[[TransformStyle], Css] = _coconut_partial(_prefixed, "transform-style")  #29 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #29 (line in Coconut source)

#: flat, preserve3d :: TransformStyle
flat: TransformStyle = TransformStyle("flat")  #32 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #32 (line in Coconut source)
preserve3d: TransformStyle = TransformStyle("preserve-3d")  #33 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #33 (line in Coconut source)


class TransformBox(Value):  #36 (line in Coconut source)
    """
    newtype TransformBox = TransformBox Value
    -- it can be inherit, initial, unset too
    """  #40 (line in Coconut source)


#: transformBox :: TransformBox -> Css
transformBox: _coconut.typing.Callable[[TransformBox], Css] = _coconut_partial(_prefixed, "transform-box")  #44 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #44 (line in Coconut source)

#: transformContentBox, transformBorderBox, fillBox, strokeBox, viewBox :: TransformBox
transformContentBox: TransformBox = TransformBox("contentBox")  #47 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #47 (line in Coconut source)
transformBorderBox: TransformBox = TransformBox("borderBox")  #48 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #48 (line in Coconut source)
fillBox: TransformBox = TransformBox("fillBox")  #49 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #49 (line in Coconut source)
strokeBox: TransformBox = TransformBox("strokeBox")  #50 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #50 (line in Coconut source)
viewBox: TransformBox = TransformBox("viewBox")  #51 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #51 (line in Coconut source)


def scale(x: Number, y: Number) -> Transformation:  #54 (line in Coconut source)
    """
    scale :: Number -> Number -> Transformation
    """  #57 (line in Coconut source)
    return Transformation(_call("scale", x, y).unValue)  #58 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(scale)  #54 (line in Coconut source)


def scaleX(x: Number) -> Transformation:  #61 (line in Coconut source)
    """
    scaleX :: Number -> Transformation
    """  #64 (line in Coconut source)
    return Transformation(_call("scaleX", x).unValue)  #65 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(scaleX)  #61 (line in Coconut source)


def scaleY(y: Number) -> Transformation:  #68 (line in Coconut source)
    """
    scaleY :: Number -> Transformation
    """  #71 (line in Coconut source)
    return Transformation(_call("scaleY", y).unValue)  #72 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(scaleY)  #68 (line in Coconut source)


def scaleZ(z: Number) -> Transformation:  #75 (line in Coconut source)
    """
    scaleZ :: Number -> Transformation
    """  #78 (line in Coconut source)
    return Transformation(_call("scaleZ", z).unValue)  #79 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(scaleZ)  #75 (line in Coconut source)


def scale3d(x: Number, y: Number, z: Number) -> Transformation:  #82 (line in Coconut source)
    """
    scale3d :: Number -> Number -> Number -> Transformation
    """  #85 (line in Coconut source)
    return Transformation(_call("scale3d", x, y, z).unValue)  #86 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(scale3d)  #82 (line in Coconut source)


def rotate(x: _coconut.typing.Union[Angle, Number]) -> Transformation:  #89 (line in Coconut source)
    """
    rotate :: Angle a -> Transformation
    """  #92 (line in Coconut source)
    return Transformation(_call("rotate", _angle(x)).unValue)  #93 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(rotate)  #89 (line in Coconut source)


def rotateX(x: _coconut.typing.Union[Angle, Number]) -> Transformation:  #96 (line in Coconut source)
    """
    rotateX :: Angle a -> Transformation
    """  #99 (line in Coconut source)
    return Transformation(_call("rotateX", _angle(x)).unValue)  #100 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(rotateX)  #96 (line in Coconut source)


def rotateY(y: _coconut.typing.Union[Angle, Number]) -> Transformation:  #103 (line in Coconut source)
    """
    rotateY :: Angle a -> Transformation
    """  #106 (line in Coconut source)
    return Transformation(_call("rotateY", _angle(y)).unValue)  #107 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(rotateY)  #103 (line in Coconut source)


def rotateZ(z: _coconut.typing.Union[Angle, Number]) -> Transformation:  #110 (line in Coconut source)
    """
    rotateZ :: Angle a -> Transformation
    """  #113 (line in Coconut source)
    return Transformation(_call("rotateZ", _angle(z)).unValue)  #114 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(rotateZ)  #110 (line in Coconut source)


def rotate3d(x: Number, y: Number, z: Number, a: _coconut.typing.Union[Angle, Number]) -> Transformation:  #117 (line in Coconut source)
    """
    rotate3d :: Number -> Number -> Number -> Angle a -> Transformation
    """  #120 (line in Coconut source)
    return Transformation(_call("rotate3d", x, y, z, _angle(a)).unValue)  #121 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(rotate3d)  #117 (line in Coconut source)


def translate(x: Length, y: Length) -> Transformation:  #124 (line in Coconut source)
    """
    translate :: Size a -> Size b -> Transformation
    """  #127 (line in Coconut source)
    return Transformation(_call("translate", _length(x), _length(y)).unValue)  #128 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(translate)  #124 (line in Coconut source)


def translateX(x: Length) -> Transformation:  #131 (line in Coconut source)
    """
    translateX :: Size LengthUnit -> Transformation
    """  #134 (line in Coconut source)
    return Transformation(_call("translateX", _length(x)).unValue)  #135 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(translateX)  #131 (line in Coconut source)


def translateY(y: Length) -> Transformation:  #138 (line in Coconut source)
    """
    translateY :: Size LengthUnit -> Transformation
    """  #141 (line in Coconut source)
    return Transformation(_call("translateY", _length(y)).unValue)  #142 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(translateY)  #138 (line in Coconut source)


def translateZ(z: Length) -> Transformation:  #145 (line in Coconut source)
    """
    translateZ :: Size LengthUnit -> Transformation
    """  #148 (line in Coconut source)
    return Transformation(_call("translateZ", _length(z)).unValue)  #149 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(translateZ)  #145 (line in Coconut source)


def translate3d(x: Length, y: Length, z: Length) -> Transformation:  #152 (line in Coconut source)
    """
    translate3d :: Size a -> Size b -> Size LengthUnit -> Transformation
    """  #155 (line in Coconut source)
    return Transformation(_call("translate3d", _length(x), _length(y), _length(z)).unValue)  #156 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(translate3d)  #152 (line in Coconut source)


def skew(x: _coconut.typing.Union[Angle, Number], y: _coconut.typing.Union[Angle, Number]) -> Transformation:  #159 (line in Coconut source)
    """
    skew :: Angle a -> Angle a -> Transformation
    """  #162 (line in Coconut source)
    return Transformation(_call("skew", _angle(x), _angle(y)).unValue)  #163 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(skew)  #159 (line in Coconut source)


def skewX(x: _coconut.typing.Union[Angle, Number]) -> Transformation:  #166 (line in Coconut source)
    """
    skewX :: Angle a -> Transformation
    """  #169 (line in Coconut source)
    return Transformation(_call("skewX", _angle(x)).unValue)  #170 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(skewX)  #166 (line in Coconut source)


def skewY(y: _coconut.typing.Union[Angle, Number]) -> Transformation:  #173 (line in Coconut source)
    """
    skewY :: Angle a -> Transformation
    """  #176 (line in Coconut source)
    return Transformation(_call("skewY", _angle(y)).unValue)  #177 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(skewY)  #173 (line in Coconut source)


def perspective(p: Number) -> Transformation:  #180 (line in Coconut source)
    """
    perspective :: Number -> Transformation
    """  #183 (line in Coconut source)
    return Transformation(_call("perspective", p).unValue)  #184 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(perspective)  #180 (line in Coconut source)


def matrix(  #187 (line in Coconut source)
    u: Number,  #188 (line in Coconut source)
    v: Number,  #189 (line in Coconut source)
    w: Number,  #190 (line in Coconut source)
    x: Number,  #191 (line in Coconut source)
    y: Number,  #192 (line in Coconut source)
    z: Number  #193 (line in Coconut source)
    ) -> Transformation:  #194 (line in Coconut source)
    """
    matrix :: Number -> Number -> Number -> Number -> Number -> Number -> Transformation
    """  #197 (line in Coconut source)
    return Transformation(_call("matrix", u, v, w, x, y, z).unValue)  #198 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(matrix)  #187 (line in Coconut source)


def matrix3d(  #201 (line in Coconut source)
    w0: Number,  #202 (line in Coconut source)
    x0: Number,  #203 (line in Coconut source)
    y0: Number,  #204 (line in Coconut source)
    z0: Number,  #205 (line in Coconut source)
    w1: Number,  #206 (line in Coconut source)
    x1: Number,  #207 (line in Coconut source)
    y1: Number,  #208 (line in Coconut source)
    z1: Number,  #209 (line in Coconut source)
    w2: Number,  #210 (line in Coconut source)
    x2: Number,  #211 (line in Coconut source)
    y2: Number,  #212 (line in Coconut source)
    z2: Number,  #213 (line in Coconut source)
    w3: Number,  #214 (line in Coconut source)
    x3: Number,  #215 (line in Coconut source)
    y3: Number,  #216 (line in Coconut source)
    z3: Number  #217 (line in Coconut source)
    ) -> Transformation:  #218 (line in Coconut source)
    """
    matrix3d :: Number -> Number -> Number -> Number -> Number -> Number -> Number -> Number -> Number -> Number -> Number -> Number -> Number -> Number -> Number -> Number -> Transformation
    """  #221 (line in Coconut source)
    return Transformation(  #222 (line in Coconut source)
        _call(  #223 (line in Coconut source)
            "matrix3d", w0, x0, y0, z0, w1, x1, y1, z1, w2, x2, y2, z2, w3, x3, y3, z3  #224 (line in Coconut source)
        ).unValue)  #225 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(matrix3d)  #201 (line in Coconut source)


@_coconut_tco  #229 (line in Coconut source)
def transforms(xs: _coconut.typing.Sequence[Transformation]) -> Css:  #229 (line in Coconut source)
    """
    transforms :: [Transformation] -> Css
    """  #232 (line in Coconut source)
    return _coconut_tail_call_of(_prefixed)("transform", noCommas(xs))  #233 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(transforms)  #229 (line in Coconut source)


@_coconut_tco  #236 (line in Coconut source)
def transformOrigin(sizes: _coconut.typing.Sequence[Length]) -> Css:  #236 (line in Coconut source)
    """
    transformOrigin :: [Size a] -> Css
    """  #239 (line in Coconut source)
    return _coconut_tail_call_of(_prefixed)("transform-origin", noCommas(map(_length, sizes)))  #240 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(transformOrigin)  #236 (line in Coconut source)


__all__ = [  #243 (line in Coconut source)
    "transform",  #244 (line in Coconut source)
    "transformStyle",  #245 (line in Coconut source)
    "flat",  #246 (line in Coconut source)
    "preserve3d",  #247 (line in Coconut source)
    "transformBox",  #248 (line in Coconut source)
    "transformContentBox",  #249 (line in Coconut source)
    "transformBorderBox",  #250 (line in Coconut source)
    "fillBox",  #251 (line in Coconut source)
    "strokeBox",  #252 (line in Coconut source)
    "viewBox",  #253 (line in Coconut source)
    "Transformation",  #254 (line in Coconut source)
    "TransformStyle",  #255 (line in Coconut source)
    "TransformBox",  #256 (line in Coconut source)
    "scale",  #257 (line in Coconut source)
    "scaleX",  #258 (line in Coconut source)
    "scaleY",  #259 (line in Coconut source)
    "scaleZ",  #260 (line in Coconut source)
    "scale3d",  #261 (line in Coconut source)
    "rotate",  #262 (line in Coconut source)
    "rotateX",  #263 (line in Coconut source)
    "rotateY",  #264 (line in Coconut source)
    "rotateZ",  #265 (line in Coconut source)
    "rotate3d",  #266 (line in Coconut source)
    "translate",  #267 (line in Coconut source)
    "translateX",  #268 (line in Coconut source)
    "translateY",  #269 (line in Coconut source)
    "translateZ",  #270 (line in Coconut source)
    "translate3d",  #271 (line in Coconut source)
    "skew",  #272 (line in Coconut source)
    "skewX",  #273 (line in Coconut source)
    "skewY",  #274 (line in Coconut source)
    "perspective",  #275 (line in Coconut source)
    "matrix",  #276 (line in Coconut source)
    "matrix3d",  #277 (line in Coconut source)
    "transforms",  #278 (line in Coconut source)
    "transformOrigin"]  #279 (line in Coconut source)
