#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x6559294b

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../prelude-source/Clay/Gradient.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Clay.Gradient (from the clay package): gradients, which are images for backgrounds.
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



if TYPE_CHECKING:  #5 (line in Coconut source)
    import typing as T  #5 (line in Coconut source)
else:  #5 (line in Coconut source)
    try:  #5 (line in Coconut source)
        T = _coconut.typing  #5 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #5 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #5 (line in Coconut source)

from prelude.Clay.Background import BackgroundImage  #7 (line in Coconut source)
from prelude.Clay.Background import Direction  #7 (line in Coconut source)
from prelude.Clay.Background import location  #7 (line in Coconut source)
from prelude.Clay.Background import sideLeft  #7 (line in Coconut source)
from prelude.Clay.Background import sideTop  #7 (line in Coconut source)
from prelude.Clay.Background import straight  #7 (line in Coconut source)
from prelude.Clay.Color import Colored  #15 (line in Coconut source)
from prelude.Clay.Common import browsers  #16 (line in Coconut source)
from prelude.Clay.Property import _call  #17 (line in Coconut source)
from prelude.Clay.Property import merge  #17 (line in Coconut source)
from prelude.Clay.Property import noCommas  #17 (line in Coconut source)
from prelude.Clay.Property import Value  #17 (line in Coconut source)
from prelude.Clay.Size import _length  #18 (line in Coconut source)
from prelude.Clay.Size import _percent  #18 (line in Coconut source)
from prelude.Clay.Size import Length  #18 (line in Coconut source)
from prelude.Clay.Size import Percent  #18 (line in Coconut source)

#: type Ramp = [(Color, Size Percentage)]
#: -- colors, and how far along they are
if TYPE_CHECKING:  #22 (line in Coconut source)
    Ramp = _coconut.TypeAliasType("Ramp", '_coconut.typing.Sequence[(_coconut.typing.Tuple[Colored, Percent])]')  # type: _coconut.typing.TypeAlias  #22 (line in Coconut source)
else:  #22 (line in Coconut source)
    Ramp = _coconut_type_alias('Ramp', '_coconut.typing.Sequence[(_coconut.typing.Tuple[Colored, Percent])]', _coconut.globals())  #22 (line in Coconut source)



@_coconut_tco  #25 (line in Coconut source)
def _gradient(name: str, *args: T.Any, ramp: Ramp) -> BackgroundImage:  #25 (line in Coconut source)
    return _coconut_tail_call_of(BackgroundImage)(merge(  #26 (line in Coconut source)
        browsers, _call(name, *args, *((c, _percent(at)) for c, at in ramp)).unValue))  #27 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_gradient)  #25 (line in Coconut source)


class Radial(Value):  #31 (line in Coconut source)
    """
    newtype Radial = Radial Value
    """  #34 (line in Coconut source)


class Extend(Value):  #37 (line in Coconut source)
    """
    newtype Extend = Extend Value
    """  #40 (line in Coconut source)


#: closestSide, closestCorner, farthestSide, farthestCorner :: Extend
closestSide: Extend = Extend("closest-side")  #44 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #44 (line in Coconut source)
closestCorner: Extend = Extend("closest-corner")  #45 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #45 (line in Coconut source)
farthestSide: Extend = Extend("farthest-side")  #46 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #46 (line in Coconut source)
farthestCorner: Extend = Extend("farthest-corner")  #47 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #47 (line in Coconut source)


@_coconut_tco  #50 (line in Coconut source)
def linearGradient(d: Direction, ramp: Ramp) -> BackgroundImage:  #50 (line in Coconut source)
    """
    linearGradient :: Direction -> Ramp -> BackgroundImage
    """  #53 (line in Coconut source)
    return _coconut_tail_call_of(_gradient)("linear-gradient", d, ramp=ramp)  #54 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(linearGradient)  #50 (line in Coconut source)


@_coconut_tco  #57 (line in Coconut source)
def repeatingLinearGradient(d: Direction, ramp: Ramp) -> BackgroundImage:  #57 (line in Coconut source)
    """
    repeatingLinearGradient :: Direction -> Ramp -> BackgroundImage
    """  #60 (line in Coconut source)
    return _coconut_tail_call_of(_gradient)("repeating-linear-gradient", d, ramp=ramp)  #61 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(repeatingLinearGradient)  #57 (line in Coconut source)


@_coconut_tco  #64 (line in Coconut source)
def hGradient(start: Colored, end: Colored) -> BackgroundImage:  #64 (line in Coconut source)
    """
    hGradient :: Color -> Color -> BackgroundImage
    -- from left to right
    """  #68 (line in Coconut source)
    return _coconut_tail_call_of(linearGradient)(straight(sideLeft), [(start, 0), (end, 100)])  #69 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hGradient)  #64 (line in Coconut source)


@_coconut_tco  #72 (line in Coconut source)
def vGradient(start: Colored, end: Colored) -> BackgroundImage:  #72 (line in Coconut source)
    """
    vGradient :: Color -> Color -> BackgroundImage
    -- from top to bottom
    """  #76 (line in Coconut source)
    return _coconut_tail_call_of(linearGradient)(straight(sideTop), [(start, 0), (end, 100)])  #77 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(vGradient)  #72 (line in Coconut source)


@_coconut_tco  #80 (line in Coconut source)
def hRepeatingGradient(start: Colored, end: Colored) -> BackgroundImage:  #80 (line in Coconut source)
    """
    hRepeatingGradient :: Color -> Color -> BackgroundImage
    -- from left to right
    """  #84 (line in Coconut source)
    return _coconut_tail_call_of(repeatingLinearGradient)(straight(sideLeft), [(start, 0), (end, 100)])  #85 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hRepeatingGradient)  #80 (line in Coconut source)


@_coconut_tco  #88 (line in Coconut source)
def vRepeatingGradient(start: Colored, end: Colored) -> BackgroundImage:  #88 (line in Coconut source)
    """
    vRepeatingGradient :: Color -> Color -> BackgroundImage
    -- from top to bottom
    """  #92 (line in Coconut source)
    return _coconut_tail_call_of(repeatingLinearGradient)(straight(sideTop), [(start, 0), (end, 100)])  #93 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(vRepeatingGradient)  #88 (line in Coconut source)


def circle(extend: Extend) -> Radial:  #96 (line in Coconut source)
    """
    circle :: Extend -> Radial
    """  #99 (line in Coconut source)
    return Radial(noCommas(("circle", extend)).unValue)  #100 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(circle)  #96 (line in Coconut source)


def ellipse(extend: Extend) -> Radial:  #103 (line in Coconut source)
    """
    ellipse :: Extend -> Radial
    """  #106 (line in Coconut source)
    return Radial(noCommas(("ellipse", extend)).unValue)  #107 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ellipse)  #103 (line in Coconut source)


@_coconut_tco  #110 (line in Coconut source)
def circular(radius: Length) -> Radial:  #110 (line in Coconut source)
    """
    circular :: Size LengthUnit -> Radial
    """  #113 (line in Coconut source)
    return _coconut_tail_call_of(elliptical)(radius, radius)  #114 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(circular)  #110 (line in Coconut source)


def elliptical(rx: Length, ry: Length) -> Radial:  #117 (line in Coconut source)
    """
    elliptical :: Size a -> Size a -> Radial
    """  #120 (line in Coconut source)
    return Radial(noCommas((_length(rx), _length(ry))).unValue)  #121 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(elliptical)  #117 (line in Coconut source)


@_coconut_tco  #124 (line in Coconut source)
def radialGradient(center: T.Any, shape: Radial, ramp: Ramp) -> BackgroundImage:  #124 (line in Coconut source)
    """
    radialGradient :: Loc l => l -> Radial -> Ramp -> BackgroundImage
    """  #127 (line in Coconut source)
    return _coconut_tail_call_of(_gradient)("radial-gradient", location(center), shape, ramp=ramp)  #128 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(radialGradient)  #124 (line in Coconut source)


@_coconut_tco  #131 (line in Coconut source)
def repeatingRadialGradient(  #131 (line in Coconut source)
    center: T.Any,  #132 (line in Coconut source)
    shape: Radial,  #133 (line in Coconut source)
    ramp: Ramp  #134 (line in Coconut source)
    ) -> BackgroundImage:  #135 (line in Coconut source)
    """
    repeatingRadialGradient :: Loc l => l -> Radial -> Ramp -> BackgroundImage
    """  #138 (line in Coconut source)
    return _coconut_tail_call_of(_gradient)("repeating-radial-gradient", location(center), shape, ramp=ramp)  #139 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(repeatingRadialGradient)  #131 (line in Coconut source)


__all__ = [  #142 (line in Coconut source)
    "closestSide",  #143 (line in Coconut source)
    "closestCorner",  #144 (line in Coconut source)
    "farthestSide",  #145 (line in Coconut source)
    "farthestCorner",  #146 (line in Coconut source)
    "Ramp",  #147 (line in Coconut source)
    "Radial",  #148 (line in Coconut source)
    "Extend",  #149 (line in Coconut source)
    "linearGradient",  #150 (line in Coconut source)
    "repeatingLinearGradient",  #151 (line in Coconut source)
    "hGradient",  #152 (line in Coconut source)
    "vGradient",  #153 (line in Coconut source)
    "hRepeatingGradient",  #154 (line in Coconut source)
    "vRepeatingGradient",  #155 (line in Coconut source)
    "circle",  #156 (line in Coconut source)
    "ellipse",  #157 (line in Coconut source)
    "circular",  #158 (line in Coconut source)
    "elliptical",  #159 (line in Coconut source)
    "radialGradient",  #160 (line in Coconut source)
    "repeatingRadialGradient"]  #161 (line in Coconut source)
