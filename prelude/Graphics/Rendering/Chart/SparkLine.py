#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xeaf26bf9

# Compiled with Coconut version 3.4.0-post_dev36
# This file was compiled from ../../../../prelude-source/Graphics/Rendering/Chart/SparkLine.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Graphics.Rendering.Chart.SparkLine (the Chart package): small charts without
axes, that fit in a line of text.

    SparkLine(smoothSpark, [3, 5, 8, 6])

This was made from Hitesh Jasani's library, as Haskell's was.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev36', '39', True)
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



if TYPE_CHECKING:  #10 (line in Coconut source)
    import typing as T  #10 (line in Coconut source)
else:  #10 (line in Coconut source)
    try:  #10 (line in Coconut source)
        T = _coconut.typing  #10 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #10 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #10 (line in Coconut source)

from prelude.base.classes import pure  #12 (line in Coconut source)
from prelude.base.do_notation import do  #13 (line in Coconut source)
from prelude.base.foldable import mapM_  #14 (line in Coconut source)
from prelude.Data.Colour import AnyColour  #15 (line in Coconut source)
from prelude.Data.Colour.Names import grey  #16 (line in Coconut source)
from prelude.Data.Colour.Names import white  #16 (line in Coconut source)
from prelude.Data.Colour.SRGB import sRGB24read  #17 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Backend.Impl import BackendProgram  #18 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Backend.Impl import fillPath  #18 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Backend.Impl import withFillStyle  #18 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Backend.Impl import withLineStyle  #18 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Drawing import solidFillStyle  #19 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Drawing import solidLine  #19 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Drawing import strokePointPath  #19 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Geometry import Point  #20 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Geometry import Rect  #20 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Geometry import rectPath  #20 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Renderable import PickFn  #21 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Renderable import Renderable  #21 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Renderable import nullPickFn  #21 (line in Coconut source)


class SparkOptions(_coconut.typing.NamedTuple("SparkOptions", [("so_smooth", 'bool'), ("so_step", 'int'), ("so_height", 'int'), ("so_limits", '(_coconut.typing.Tuple[float, float])'), ("so_bgColor", 'AnyColour'), ("so_minColor", 'AnyColour'), ("so_maxColor", 'AnyColour'), ("so_lastColor", 'AnyColour'), ("so_minMarker", 'bool'), ("so_maxMarker", 'bool'), ("so_lastMarker", 'bool')])):  #24 (line in Coconut source)
    """
    data SparkOptions = SparkOptions {so_smooth, so_step, so_height, so_limits, so_bgColor, so_minColor, so_maxColor, so_lastColor, so_minMarker, so_maxMarker, so_lastMarker}
    -- a line or bars, how far apart the values are, and markers for the least,
    --  the greatest, and the last of them
    """  #41 (line in Coconut source)


#: smoothSpark :: SparkOptions
    __slots__ = ()  #24 (line in Coconut source)
    _coconut_is_data = True  #24 (line in Coconut source)
    __match_args__ = ('so_smooth', 'so_step', 'so_height', 'so_limits', 'so_bgColor', 'so_minColor', 'so_maxColor', 'so_lastColor', 'so_minMarker', 'so_maxMarker', 'so_lastMarker')  #24 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #24 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #24 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #24 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #24 (line in Coconut source)
    def __eq__(self, other):  #24 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #24 (line in Coconut source)
    def __hash__(self):  #24 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #24 (line in Coconut source)
    if not TYPE_CHECKING:  #24 (line in Coconut source)
        so_smooth: bool  #24 (line in Coconut source)
        so_step: int  #24 (line in Coconut source)
        so_height: int  #24 (line in Coconut source)
        so_limits: (_coconut.typing.Tuple[float, float])  #24 (line in Coconut source)
        so_bgColor: AnyColour  #24 (line in Coconut source)
        so_minColor: AnyColour  #24 (line in Coconut source)
        so_maxColor: AnyColour  #24 (line in Coconut source)
        so_lastColor: AnyColour  #24 (line in Coconut source)
        so_minMarker: bool  #24 (line in Coconut source)
        so_maxMarker: bool  #24 (line in Coconut source)
        so_lastMarker: bool  #24 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #24 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #24 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #24 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #24 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #24 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (so_smooth, so_step, so_height, so_limits, so_bgColor, so_minColor, so_maxColor, so_lastColor, so_minMarker, so_maxMarker, so_lastMarker,) = _coconut.data_field_getters(11)  #24 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #24 (line in Coconut source)
    def __new__(cls,  #24 (line in Coconut source)
        so_smooth: bool=True,  #25 (line in Coconut source)
        so_step: int=2,  #26 (line in Coconut source)
        so_height: int=20,  #27 (line in Coconut source)
        so_limits: (_coconut.typing.Tuple[float, float])=(0, 100),  #28 (line in Coconut source)
        so_bgColor: AnyColour=white,  #29 (line in Coconut source)
        so_minColor: AnyColour=sRGB24read("#ec4647"),  #30 (line in Coconut source)
        so_maxColor: AnyColour=sRGB24read("#008a17"),  #31 (line in Coconut source)
        so_lastColor: AnyColour=sRGB24read("#257de0"),  #32 (line in Coconut source)
        so_minMarker: bool=True,  #33 (line in Coconut source)
        so_maxMarker: bool=True,  #34 (line in Coconut source)
        so_lastMarker: bool=True):  #35 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (so_smooth, so_step, so_height, so_limits, so_bgColor, so_minColor, so_maxColor, so_lastColor, so_minMarker, so_maxMarker, so_lastMarker))  #24 (line in Coconut source)
    if not TYPE_CHECKING:  #24 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2], 3: __new__.__defaults__[3], 4: __new__.__defaults__[4], 5: __new__.__defaults__[5], 6: __new__.__defaults__[6], 7: __new__.__defaults__[7], 8: __new__.__defaults__[8], 9: __new__.__defaults__[9], 10: __new__.__defaults__[10]}  #24 (line in Coconut source)
        _field_defaults = {"so_smooth": __new__.__defaults__[0], "so_step": __new__.__defaults__[1], "so_height": __new__.__defaults__[2], "so_limits": __new__.__defaults__[3], "so_bgColor": __new__.__defaults__[4], "so_minColor": __new__.__defaults__[5], "so_maxColor": __new__.__defaults__[6], "so_lastColor": __new__.__defaults__[7], "so_minMarker": __new__.__defaults__[8], "so_maxMarker": __new__.__defaults__[9], "so_lastMarker": __new__.__defaults__[10]}  #24 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('so_smooth', 'so_step', 'so_height', 'so_limits', 'so_bgColor', 'so_minColor', 'so_maxColor', 'so_lastColor', 'so_minMarker', 'so_maxMarker', 'so_lastMarker'))  #24 (line in Coconut source)

smoothSpark: SparkOptions = SparkOptions()  #45 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #45 (line in Coconut source)

#: barSpark :: SparkOptions
barSpark: SparkOptions = SparkOptions(so_smooth=False)  #48 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #48 (line in Coconut source)


class SparkLine(_coconut.typing.NamedTuple("SparkLine", [("sl_options", 'SparkOptions'), ("sl_data", '_coconut.typing.Sequence[float]')])):  #51 (line in Coconut source)
    """
    data SparkLine = SparkLine {sl_options :: SparkOptions, sl_data :: [Double]}
    """  #54 (line in Coconut source)
    __slots__ = ()  #51 (line in Coconut source)
    _coconut_is_data = True  #51 (line in Coconut source)
    __match_args__ = ('sl_options', 'sl_data')  #51 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #51 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #51 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #51 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #51 (line in Coconut source)
    def __eq__(self, other):  #51 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #51 (line in Coconut source)
    def __hash__(self):  #51 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #51 (line in Coconut source)
    if not TYPE_CHECKING:  #51 (line in Coconut source)
        sl_options: SparkOptions  #51 (line in Coconut source)
        sl_data: _coconut.typing.Sequence[float]  #51 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #51 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #51 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #51 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #51 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #51 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (sl_options, sl_data,) = _coconut.data_field_getters(2)  #51 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #51 (line in Coconut source)

    @_coconut_tco  #55 (line in Coconut source)
    def __toRenderable__(self) -> Renderable[T.Any]:  #55 (line in Coconut source)
        return _coconut_tail_call_of(sparkLineToRenderable)(self)  #55 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('sl_options', 'sl_data'))  #55 (line in Coconut source)

def sparkWidth(s: SparkLine) -> int:  #58 (line in Coconut source)
    """
    sparkWidth :: SparkLine -> Int
    """  #61 (line in Coconut source)
    return 4 + s.sl_options.so_step * (len(s.sl_data) - 1) + (0 if s.sl_options.so_smooth else 2 * len(s.sl_data))  #62 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sparkWidth)  #58 (line in Coconut source)


def sparkSize(s: SparkLine) -> (_coconut.typing.Tuple[int, int]):  #65 (line in Coconut source)
    """
    sparkSize :: SparkLine -> (Int, Int)
    """  #68 (line in Coconut source)
    return (sparkWidth(s), s.sl_options.so_height)  #69 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sparkSize)  #65 (line in Coconut source)


@_coconut_tco  #72 (line in Coconut source)
def sparkLineToRenderable(s: SparkLine) -> Renderable[T.Any]:  #72 (line in Coconut source)
    """
    sparkLineToRenderable :: SparkLine -> Renderable ()
    """  #75 (line in Coconut source)
    return _coconut_tail_call_of(Renderable)(pure(sparkSize(s)), lambda _: renderSparkLine(s))  #76 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sparkLineToRenderable)  #72 (line in Coconut source)


@do  #79 (line in Coconut source)
async def renderSparkLine(s: SparkLine) -> BackendProgram[PickFn[T.Any]]:  #80 (line in Coconut source)
    """
    renderSparkLine :: SparkLine -> BackendProgram (PickFn ())
    """  #83 (line in Coconut source)
    options = s.sl_options  #84 (line in Coconut source)
    width, height = sparkSize(s)  #85 (line in Coconut source)
    low, high = options.so_limits  #86 (line in Coconut source)
    step = options.so_step + (0 if options.so_smooth else 2)  #87 (line in Coconut source)
    points = [  #88 (line in Coconut source)
        Point(1 + i * step, height - (y - low) * (height - 4) / (high - low + 1)) for i, y in enumerate(s.sl_data)]  #89 (line in Coconut source)
    box = lambda x0, y0, x1, y1: fillPath(rectPath(Rect(Point(x0, y0), Point(x1, y1))))  #91 (line in Coconut source)
    await withFillStyle(solidFillStyle(options.so_bgColor), box(0, 0, width, height))  #92 (line in Coconut source)
    if options.so_smooth:  #93 (line in Coconut source)
        await withLineStyle(solidLine(1, grey), strokePointPath(points))  #94 (line in Coconut source)
    else:  #95 (line in Coconut source)
        await withFillStyle(solidFillStyle(grey), mapM_(lambda p: box(p.x - 1, p.y, p.x + 1, height), points))  #96 (line in Coconut source)
    markers = [  #97 (line in Coconut source)
        (options.so_minMarker, options.so_minColor, max(points, key=((lambda _coconut_obj: _coconut_obj.y) if TYPE_CHECKING else _coconut.operator.attrgetter("y")))),  #98 (line in Coconut source)
        (options.so_maxMarker, options.so_maxColor, min(points, key=((lambda _coconut_obj: _coconut_obj.y) if TYPE_CHECKING else _coconut.operator.attrgetter("y")))),  #99 (line in Coconut source)
        (options.so_lastMarker, options.so_lastColor, points[-1])  #100 (line in Coconut source)
        ] if points else []  #101 (line in Coconut source)
    if TYPE_CHECKING:  #102 (line in Coconut source)
        _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([(withFillStyle(solidFillStyle(color), box(p.x - 1, p.y - 1, p.x + 1, p.y + 1))) for [color, p] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #103 (line in Coconut source)
    else:  #102 (line in Coconut source)
        @_coconut_tco  #102 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #102 (line in Coconut source)
        def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #102 (line in Coconut source)
            _coconut_match_check_0 = False  #102 (line in Coconut source)
            if TYPE_CHECKING:  #102 (line in Coconut source)
                _coconut_match_set_name_color = _coconut_sentinel  #102 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_sentinel  #102 (line in Coconut source)
                color = _coconut_sentinel  #102 (line in Coconut source)
                p = _coconut_sentinel  #102 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #103 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #102 (line in Coconut source)
            if _coconut_match_args_len == 1:  #102 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #102 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_0) == 2):  #102 (line in Coconut source)
                    _coconut_match_set_name_color = _coconut_match_temp_0[0]  #102 (line in Coconut source)
                    _coconut_match_set_name_p = _coconut_match_temp_0[1]  #102 (line in Coconut source)
                    if not _coconut_match_kwargs:  #102 (line in Coconut source)
                        _coconut_match_check_0 = True  #102 (line in Coconut source)
            if _coconut_match_check_0:  #102 (line in Coconut source)
                color = _coconut_match_set_name_color  #102 (line in Coconut source)
                p = _coconut_match_set_name_p  #102 (line in Coconut source)
            if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #102 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'(def ((color, p)) => withFillStyle(solidFillStyle(color), box(p.x - 1, p.y - 1, p.x + 1, p.y + 1))),\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #102 (line in Coconut source)
            if _coconut_match_check_0 is False:  #102 (line in Coconut source)
                raise _coconut_FunctionMatchError('(def ((color, p)) => withFillStyle(solidFillStyle(color), box(p.x - 1, p.y - 1, p.x + 1, p.y + 1))),', _coconut_match_args, _coconut_match_kwargs)  #102 (line in Coconut source)
            return _coconut_tail_call_of(withFillStyle)(solidFillStyle(color), box(p.x - 1, p.y - 1, p.x + 1, p.y + 1))  #103 (line in Coconut source)

    await mapM_(  #102 (line in Coconut source)
        (((lambda _coconut_lambda_arg_0: ([(withFillStyle(solidFillStyle(color), box(p.x - 1, p.y - 1, p.x + 1, p.y + 1))) for [color, p] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0)),  #103 (line in Coconut source)
        [(color, p) for shown, color, p in markers if shown])  #104 (line in Coconut source)
    return pure(nullPickFn)  #106 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(renderSparkLine)  #79 (line in Coconut source)


__all__ = [  #109 (line in Coconut source)
    "SparkOptions",  #110 (line in Coconut source)
    "smoothSpark",  #111 (line in Coconut source)
    "barSpark",  #112 (line in Coconut source)
    "SparkLine",  #113 (line in Coconut source)
    "sparkWidth",  #114 (line in Coconut source)
    "sparkSize",  #115 (line in Coconut source)
    "sparkLineToRenderable",  #116 (line in Coconut source)
    "renderSparkLine"]  #117 (line in Coconut source)
