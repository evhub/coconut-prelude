#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xb2a9fc19

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../prelude-source/Granite/Internal/Svg.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Granite.Internal.Svg: the quick charts as SVG, without a `Chart`.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev144', '39', True)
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



from itertools import accumulate  #5 (line in Coconut source)
import math  #6 (line in Coconut source)
if TYPE_CHECKING:  #7 (line in Coconut source)
    import typing as T  #7 (line in Coconut source)
else:  #7 (line in Coconut source)
    try:  #7 (line in Coconut source)
        T = _coconut.typing  #7 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #7 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #7 (line in Coconut source)

from prelude.Granite.Color import Blue  #9 (line in Coconut source)
from prelude.Granite.Color import BrightBlue  #9 (line in Coconut source)
from prelude.Granite.Color import BrightCyan  #9 (line in Coconut source)
from prelude.Granite.Color import BrightGreen  #9 (line in Coconut source)
from prelude.Granite.Color import BrightRed  #9 (line in Coconut source)
from prelude.Granite.Color import BrightYellow  #9 (line in Coconut source)
from prelude.Granite.Color import Color  #9 (line in Coconut source)
from prelude.Granite.Color import Cyan  #9 (line in Coconut source)
from prelude.Granite.Color import Green  #9 (line in Coconut source)
from prelude.Granite.Color import Magenta  #9 (line in Coconut source)
from prelude.Granite.Color import Red  #9 (line in Coconut source)
from prelude.Granite.Color import Yellow  #9 (line in Coconut source)
from prelude.Granite.Color import colorHex  #9 (line in Coconut source)
from prelude.Granite.Format import fixed  #24 (line in Coconut source)
from prelude.Granite.Internal.Gauss import Standard  #25 (line in Coconut source)
from prelude.Granite.Internal.Gauss import sigmas  #25 (line in Coconut source)
from prelude.Granite.Internal.Gauss import standard  #25 (line in Coconut source)
from prelude.Granite.Internal.Gauss import wrapped  #25 (line in Coconut source)
from prelude.Granite.Internal.Terminal import binCounts  #26 (line in Coconut source)
from prelude.Granite.Internal.Terminal import boxRange  #26 (line in Coconut source)
from prelude.Granite.Internal.Types import AxisEnv  #27 (line in Coconut source)
from prelude.Granite.Internal.Types import Bins  #27 (line in Coconut source)
from prelude.Granite.Internal.Types import LegendBottom  #27 (line in Coconut source)
from prelude.Granite.Internal.Types import LegendNone  #27 (line in Coconut source)
from prelude.Granite.Internal.Types import LegendPos  #27 (line in Coconut source)
from prelude.Granite.Internal.Types import LegendRight  #27 (line in Coconut source)
from prelude.Granite.Internal.Types import Plot  #27 (line in Coconut source)
from prelude.Granite.Internal.Types import boundsXY  #27 (line in Coconut source)
from prelude.Granite.Internal.Types import defPlot  #27 (line in Coconut source)
from prelude.Granite.Internal.Util import clamp  #38 (line in Coconut source)
from prelude.Granite.Internal.Util import eps  #38 (line in Coconut source)
from prelude.Granite.Internal.Util import normalize  #38 (line in Coconut source)
from prelude.Granite.Internal.Util import quartiles  #38 (line in Coconut source)
from prelude.Granite.Internal.Util import showD  #38 (line in Coconut source)
from prelude.Granite.Internal.Util import ticks1D  #38 (line in Coconut source)
from prelude.Granite.Render.Svg import attr  #46 (line in Coconut source)
from prelude.Granite.Render.Svg import slicePath  #46 (line in Coconut source)
from prelude.Granite.Render.Svg import svgCircle  #46 (line in Coconut source)
from prelude.Granite.Render.Svg import svgDoc  #46 (line in Coconut source)
from prelude.Granite.Render.Svg import svgLine  #46 (line in Coconut source)
from prelude.Granite.Render.Svg import svgPath  #46 (line in Coconut source)
from prelude.Granite.Render.Svg import svgPolyline  #46 (line in Coconut source)
from prelude.Granite.Render.Svg import svgRect  #46 (line in Coconut source)
from prelude.Granite.Render.Svg import svgText  #46 (line in Coconut source)

_FONT = 11  #58 (line in Coconut source)
_TITLE = 14  #59 (line in Coconut source)


class _Layout(_coconut.NamedTuple("_Layout", [("w", 'float'), ("h", 'float'), ("x", 'float'), ("y", 'float'), ("wide", 'float'), ("high", 'float')])):  #62 (line in Coconut source)
    """How big a picture is, and where the data is in it."""  #63 (line in Coconut source)

    __slots__ = ()  #62 (line in Coconut source)
    _coconut_is_data = True  #62 (line in Coconut source)
    __match_args__ = ('w', 'h', 'x', 'y', 'wide', 'high')  #62 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #62 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #62 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #62 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #62 (line in Coconut source)
    def __eq__(self, other):  #62 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #62 (line in Coconut source)
    def __hash__(self):  #62 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #62 (line in Coconut source)
    if not TYPE_CHECKING:  #62 (line in Coconut source)
        w: float  #62 (line in Coconut source)
        h: float  #62 (line in Coconut source)
        x: float  #62 (line in Coconut source)
        y: float  #62 (line in Coconut source)
        wide: float  #62 (line in Coconut source)
        high: float  #62 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #62 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #62 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #62 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #62 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #62 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (w, h, x, y, wide, high,) = _coconut.data_field_getters(6)  #62 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #62 (line in Coconut source)

    @property  #65 (line in Coconut source)
    def bottom(self) -> float:  #66 (line in Coconut source)
        return self.y + self.high  #66 (line in Coconut source)


    def across(self, low: float, high: float, v: float) -> float:  #68 (line in Coconut source)
        return self.x + (v - low) / (high - low + eps) * self.wide  #69 (line in Coconut source)


    def up(self, low: float, high: float, v: float) -> float:  #71 (line in Coconut source)
        return self.bottom - (v - low) / (high - low + eps) * self.high  #72 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('w', 'h', 'x', 'y', 'wide', 'high'))  #72 (line in Coconut source)

def _layout(plot: Plot) -> _Layout:  #75 (line in Coconut source)
    _coconut_where_wide_0 = plot.widthChars * 10  #77 (line in Coconut source)
    _coconut_where_high_0 = plot.heightChars * 16  #78 (line in Coconut source)
    _coconut_where_left_0 = plot.leftMargin * 10 + 10  #79 (line in Coconut source)
    _coconut_where_top_0 = _TITLE + 20 if plot.plotTitle else 10  #80 (line in Coconut source)
    _coconut_where_right_0 = 120 if (isinstance)(plot.legendPos, LegendRight) else 20  #81 (line in Coconut source)
    _coconut_where_bottom_0 = (  #82 (line in Coconut source)
        plot.bottomMargin * 16  #83 (line in Coconut source)
        + 10  #84 (line in Coconut source)
        + (30 if (isinstance)(plot.legendPos, LegendBottom) else 0))  #85 (line in Coconut source)


    return _Layout(_coconut_where_left_0 + _coconut_where_wide_0 + _coconut_where_right_0, _coconut_where_top_0 + _coconut_where_high_0 + _coconut_where_bottom_0, _coconut_where_left_0, _coconut_where_top_0, _coconut_where_wide_0, _coconut_where_high_0)  #76 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_layout)  #75 (line in Coconut source)


@_coconut_tco  #89 (line in Coconut source)
def _document(plot: Plot, lay: _Layout, *parts: str) -> str:  #89 (line in Coconut source)
    """A picture with its title."""  #90 (line in Coconut source)
    return _coconut_tail_call_of(svgDoc)(  #91 (line in Coconut source)
        lay.w,  #92 (line in Coconut source)
        lay.h, (  #93 (line in Coconut source)
            svgText(  #95 (line in Coconut source)
                lay.x + lay.wide / 2, lay.y - 8, "middle", "#222", _TITLE, plot.plotTitle)  #96 (line in Coconut source)
            if plot.plotTitle  #98 (line in Coconut source)
            else "")  #99 (line in Coconut source)
        + "".join(parts))  #101 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_document)  #89 (line in Coconut source)


@_coconut_tco  #105 (line in Coconut source)
def _label(x: float, y: float, anchor: str, text: str, color: str="#555") -> str:  #105 (line in Coconut source)
    return _coconut_tail_call_of(svgText)(x, y, anchor, color, _FONT, text)  #106 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_label)  #105 (line in Coconut source)


def _y_axis(plot: Plot, lay: _Layout, low: float, high: float) -> str:  #109 (line in Coconut source)
    """Both axes' lines, with the numbers at the one to the left."""  #110 (line in Coconut source)
    return svgLine(lay.x, lay.bottom, lay.x + lay.wide, lay.bottom, "#aaa", 1) + svgLine(  #111 (line in Coconut source)
        lay.x, lay.y, lay.x, lay.bottom, "#aaa", 1  #112 (line in Coconut source)
        ) + "".join(  #113 (line in Coconut source)
        [svgLine(lay.x, y, lay.x - 4, y, "#aaa", 1)  #114 (line in Coconut source)
        + _label(  #115 (line in Coconut source)
            lay.x - 8,  #116 (line in Coconut source)
            y + 4,  #117 (line in Coconut source)
            "end",  #118 (line in Coconut source)
            plot.yFormatter(  #119 (line in Coconut source)
                AxisEnv((low, high), i, plot.yNumTicks), max(1, plot.leftMargin), v))  #120 (line in Coconut source)
        + svgLine(lay.x, y, lay.x + lay.wide, y, "#eee", 0.5)  #123 (line in Coconut source)
        for i, (at, v) in enumerate(  #124 (line in Coconut source)
            ticks1D(round(lay.high), plot.yNumTicks, (low, high), True))  #125 (line in Coconut source)
        for y in [lay.y + at / max(1, lay.high - 1) * lay.high,]])  #127 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_y_axis)  #109 (line in Coconut source)


def _x_axis(plot: Plot, lay: _Layout, low: float, high: float) -> str:  #131 (line in Coconut source)
    """The numbers below."""  #132 (line in Coconut source)
    return "".join(  #133 (line in Coconut source)
        [svgLine(x, lay.bottom, x, lay.bottom + 4, "#aaa", 1)  #134 (line in Coconut source)
        + _label(  #135 (line in Coconut source)
            x,  #136 (line in Coconut source)
            lay.bottom + 16,  #137 (line in Coconut source)
            "middle",  #138 (line in Coconut source)
            plot.xFormatter(  #139 (line in Coconut source)
                AxisEnv((low, high), i, plot.xNumTicks),  #140 (line in Coconut source)
                max(1, round(lay.wide) // max(1, plot.xNumTicks)),  #141 (line in Coconut source)
                v))  #142 (line in Coconut source)
        + svgLine(x, lay.y, x, lay.bottom, "#eee", 0.5)  #145 (line in Coconut source)
        for i, (at, v) in enumerate(  #146 (line in Coconut source)
            ticks1D(round(lay.wide), plot.xNumTicks, (low, high), False))  #147 (line in Coconut source)
        for x in [lay.x + at / max(1, lay.wide - 1) * lay.wide,]])  #149 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_x_axis)  #131 (line in Coconut source)


def _x_names(lay: _Layout, names: _coconut.typing.Sequence[str]) -> str:  #153 (line in Coconut source)
    """The names of categories below."""  #154 (line in Coconut source)
    return "".join(  #155 (line in Coconut source)
        [_label(  #156 (line in Coconut source)
            lay.x + (i + 0.5) * lay.wide / len(names), lay.bottom + 16, "middle", name)  #157 (line in Coconut source)
        for i, name in enumerate(names)])  #159 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_x_names)  #153 (line in Coconut source)


if TYPE_CHECKING:  #163 (line in Coconut source)
    def _legend(place: LegendPos, lay: _Layout, entries: _coconut.typing.Iterable[(_coconut.typing.Tuple[str, Color])]) -> str:  #163 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #163 (line in Coconut source)
            if _coconut.isinstance(place, _coconut.unhandled_data_type(LegendNone, 0)[0] or LegendNone) or _coconut.isinstance(place, _coconut.unhandled_data_type(LegendRight, 0)[0] or LegendRight) or _coconut.isinstance(place, _coconut.unhandled_data_type(LegendBottom, 0)[0] or LegendBottom):  #163 (line in Coconut source)
                pass  #163 (line in Coconut source)
            else:  #163 (line in Coconut source)
                _coconut.match_must_be_total(place)  #163 (line in Coconut source)
        _coconut_case_fields_0 = _coconut_match_fields(None, LegendNone, 'LegendNone', 0)  # type: _coconut_matched_fields  #165 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, LegendRight, 'LegendRight', 0)  # type: _coconut_matched_fields  #166 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, LegendBottom, 'LegendBottom', 0)  # type: _coconut_matched_fields  #171 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(LegendNone, _coconut.typing.cast(LegendNone, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #165 (line in Coconut source)
        if _coconut.is_instance(place, _coconut_case_instance_0):  #165 (line in Coconut source)
            return ""  #165 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(LegendRight, _coconut.typing.cast(LegendRight, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #166 (line in Coconut source)
        if _coconut.is_instance(place, _coconut_case_instance_1):  #166 (line in Coconut source)
            return "".join(  #167 (line in Coconut source)
                [_entry(lay.x + lay.wide + 15, lay.y + 5 + i * 20, name, color, 10)  #168 (line in Coconut source)
                for i, (name, color) in enumerate(entries)])  #169 (line in Coconut source)
        _coconut_case_instance_2 = _coconut.instance_of(LegendBottom, _coconut.typing.cast(LegendBottom, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #171 (line in Coconut source)
        if _coconut.is_instance(place, _coconut_case_instance_2):  #171 (line in Coconut source)
            _coconut_where_found_0 = list(entries)  #176 (line in Coconut source)
            _coconut_where_widths_0 = [30 + len(name) * 7 for name, _ in _coconut_where_found_0]  #177 (line in Coconut source)
            _coconut_where_starts_0 = accumulate([lay.x + (lay.wide - sum(_coconut_where_widths_0)) / 2, *_coconut_where_widths_0])  #178 (line in Coconut source)


            return "".join(  #172 (line in Coconut source)
                [_entry(x, lay.h - 19, name, color, 10)  #173 (line in Coconut source)
                for x, (name, color) in zip(_coconut_where_starts_0, _coconut_where_found_0)])  #174 (line in Coconut source)

        raise _coconut.NotImplementedError  #163 (line in Coconut source)
else:  #163 (line in Coconut source)
    @_coconut_match_params('1 place, lay, entries', {"place": 'LegendPos', "lay": '_Layout', "entries": '_coconut.typing.Iterable[(_coconut.typing.Tuple[str, Color])]', "return": 'str'})  #163 (line in Coconut source)
    def _legend(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #163 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #163 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #163 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #163 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #163 (line in Coconut source)
        if not _coconut_match_check_0:  #165 (line in Coconut source)
            if _coconut_match_args_len == 3:  #165 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #165 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, LegendNone if TYPE_CHECKING or _coconut_type(LegendNone) is _coconut_type else _coconut_checkable(LegendNone)):  #165 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_fields(_coconut_match_temp_0, LegendNone, 'LegendNone', 0)  # type: _coconut_matched_fields  #165 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #165 (line in Coconut source)
                        if not _coconut_match_kwargs:  #165 (line in Coconut source)
                            _coconut_match_check_0 = True  #165 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_1 is None:  #165 (line in Coconut source)
                        _coconut_match_check_0 = None  #165 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_0, LegendNone, 'LegendNone', 0, ())  #165 (line in Coconut source)
            if _coconut_match_check_0:  #165 (line in Coconut source)

                return ""  #165 (line in Coconut source)

        if not _coconut_match_check_0:  #166 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #166 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("lay" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("entries" in _coconut_match_kwargs)):  #166 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0]  #166 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("lay")  #166 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("entries")  #166 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, LegendRight if TYPE_CHECKING or _coconut_type(LegendRight) is _coconut_type else _coconut_checkable(LegendRight)):  #166 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_fields(_coconut_match_temp_2, LegendRight, 'LegendRight', 0)  # type: _coconut_matched_fields  #166 (line in Coconut source)
                    _coconut_match_set_name_lay = _coconut_match_temp_3  #166 (line in Coconut source)
                    _coconut_match_set_name_entries = _coconut_match_temp_4  #166 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #166 (line in Coconut source)
                        if not _coconut_match_kwargs:  #166 (line in Coconut source)
                            _coconut_match_check_0 = True  #166 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_5 is None:  #166 (line in Coconut source)
                        _coconut_match_check_0 = None  #166 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_2, LegendRight, 'LegendRight', 0, ())  #166 (line in Coconut source)
            if _coconut_match_check_0:  #166 (line in Coconut source)
                lay = _coconut_match_set_name_lay  #166 (line in Coconut source)
                entries = _coconut_match_set_name_entries  #166 (line in Coconut source)

                return "".join(  #167 (line in Coconut source)
                    [_entry(lay.x + lay.wide + 15, lay.y + 5 + i * 20, name, color, 10)  #168 (line in Coconut source)
                    for i, (name, color) in enumerate(entries)])  #169 (line in Coconut source)

        if not _coconut_match_check_0:  #171 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #171 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("lay" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("entries" in _coconut_match_kwargs)):  #171 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0]  #171 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("lay")  #171 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("entries")  #171 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_6, LegendBottom if TYPE_CHECKING or _coconut_type(LegendBottom) is _coconut_type else _coconut_checkable(LegendBottom)):  #171 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_fields(_coconut_match_temp_6, LegendBottom, 'LegendBottom', 0)  # type: _coconut_matched_fields  #171 (line in Coconut source)
                    _coconut_match_set_name_lay = _coconut_match_temp_7  #171 (line in Coconut source)
                    _coconut_match_set_name_entries = _coconut_match_temp_8  #171 (line in Coconut source)
                    if _coconut_match_temp_9 is not None:  #171 (line in Coconut source)
                        if not _coconut_match_kwargs:  #171 (line in Coconut source)
                            _coconut_match_check_0 = True  #171 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_9 is None:  #171 (line in Coconut source)
                        _coconut_match_check_0 = None  #171 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_6, LegendBottom, 'LegendBottom', 0, ())  #171 (line in Coconut source)
            if _coconut_match_check_0:  #171 (line in Coconut source)
                lay = _coconut_match_set_name_lay  #171 (line in Coconut source)
                entries = _coconut_match_set_name_entries  #171 (line in Coconut source)

                _coconut_where_found_0 = list(entries)  #176 (line in Coconut source)
                _coconut_where_widths_0 = [30 + len(name) * 7 for name, _ in _coconut_where_found_0]  #177 (line in Coconut source)
                _coconut_where_starts_0 = accumulate([lay.x + (lay.wide - sum(_coconut_where_widths_0)) / 2, *_coconut_where_widths_0])  #178 (line in Coconut source)


                return "".join(  #172 (line in Coconut source)
                    [_entry(x, lay.h - 19, name, color, 10)  #173 (line in Coconut source)
                    for x, (name, color) in zip(_coconut_where_starts_0, _coconut_where_found_0)])  #174 (line in Coconut source)


        if not _coconut_match_check_0:  #163 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _legend', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #163 (line in Coconut source)




def _entry(x: float, y: float, name: str, color: Color, down: float) -> str:  #181 (line in Coconut source)
    return svgRect(x, y, 12, 12, colorHex(color)) + _label(x + 16, y + down, "start", name)  #182 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_entry)  #181 (line in Coconut source)


@_coconut_tco  #185 (line in Coconut source)
def scatter(sers: _coconut.typing.Sequence[(_coconut.typing.Tuple[str, _coconut.typing.Sequence[(_coconut.typing.Tuple[float, float])]])], plot: Plot=defPlot) -> str:  #185 (line in Coconut source)
    """
    scatter :: [(Text, [(Double, Double)])] -> Plot -> Text
    """  #188 (line in Coconut source)
    _coconut_where_lay_0 = _layout(plot)  #203 (line in Coconut source)
    _coconut_where_xmin_0, _coconut_where_xmax_0, _coconut_where_ymin_0, _coconut_where_ymax_0 = boundsXY(  #204 (line in Coconut source)
        plot, [p for _, points in sers for p in points])  #205 (line in Coconut source)
    _coconut_where_styled_0 = list(zip(sers, cycle(plot.colorPalette)))  #207 (line in Coconut source)


    return _coconut_tail_call_of(_document)(  #189 (line in Coconut source)
        plot,  #190 (line in Coconut source)
        _coconut_where_lay_0,  #191 (line in Coconut source)
        _y_axis(plot, _coconut_where_lay_0, _coconut_where_ymin_0, _coconut_where_ymax_0),  #192 (line in Coconut source)
        _x_axis(plot, _coconut_where_lay_0, _coconut_where_xmin_0, _coconut_where_xmax_0), *(  #193 (line in Coconut source)
            svgCircle(  #195 (line in Coconut source)
                _coconut_where_lay_0.across(_coconut_where_xmin_0, _coconut_where_xmax_0, x), _coconut_where_lay_0.up(_coconut_where_ymin_0, _coconut_where_ymax_0, y), 3, colorHex(color))  #196 (line in Coconut source)
            for (_, points), color in  #198 (line in Coconut source)
            _coconut_where_styled_0 for x, y in points),  #199 (line in Coconut source)
        _legend(plot.legendPos, _coconut_where_lay_0, [(name, color) for (name, _), color in _coconut_where_styled_0]))  #201 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(scatter)  #185 (line in Coconut source)


@_coconut_tco  #210 (line in Coconut source)
def lineGraph(sers: _coconut.typing.Sequence[(_coconut.typing.Tuple[str, _coconut.typing.Sequence[(_coconut.typing.Tuple[float, float])]])], plot: Plot=defPlot) -> str:  #210 (line in Coconut source)
    """
    lineGraph :: [(Text, [(Double, Double)])] -> Plot -> Text
    """  #213 (line in Coconut source)
    _coconut_where_lay_1 = _layout(plot)  #232 (line in Coconut source)
    _coconut_where_xmin_1, _coconut_where_xmax_1, _coconut_where_ymin_1, _coconut_where_ymax_1 = boundsXY(  #233 (line in Coconut source)
        plot, [p for _, points in sers for p in points])  #234 (line in Coconut source)
    _coconut_where_styled_1 = list(zip(sers, cycle(plot.colorPalette)))  #236 (line in Coconut source)


    return _coconut_tail_call_of(_document)(  #214 (line in Coconut source)
        plot,  #215 (line in Coconut source)
        _coconut_where_lay_1,  #216 (line in Coconut source)
        _y_axis(plot, _coconut_where_lay_1, _coconut_where_ymin_1, _coconut_where_ymax_1),  #217 (line in Coconut source)
        _x_axis(plot, _coconut_where_lay_1, _coconut_where_xmin_1, _coconut_where_xmax_1), *(  #218 (line in Coconut source)
            svgPolyline([  #220 (line in Coconut source)
                    (_coconut_where_lay_1.across(_coconut_where_xmin_1, _coconut_where_xmax_1, x), _coconut_where_lay_1.up(_coconut_where_ymin_1, _coconut_where_ymax_1, y))  #222 (line in Coconut source)
                    for x, y in sorted(points, key=_coconut.operator.itemgetter((0)))],  #223 (line in Coconut source)
                colorHex(color),  #225 (line in Coconut source)
                2)  #226 (line in Coconut source)
            for (_, points), color in _coconut_where_styled_1),  #228 (line in Coconut source)
        _legend(plot.legendPos, _coconut_where_lay_1, [(name, color) for (name, _), color in _coconut_where_styled_1]))  #230 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(lineGraph)  #210 (line in Coconut source)


@_coconut_tco  #239 (line in Coconut source)
def bars(kvs: _coconut.typing.Sequence[(_coconut.typing.Tuple[str, float])], plot: Plot=defPlot) -> str:  #239 (line in Coconut source)
    """
    bars :: [(Text, Double)] -> Plot -> Text
    """  #242 (line in Coconut source)
    _coconut_where_lay_2 = _layout(plot)  #262 (line in Coconut source)
    _coconut_where_most_0 = max((abs(v) for _, v in kvs), default=1)  #263 (line in Coconut source)
    _coconut_where_group_0 = _coconut_where_lay_2.wide / max(1, len(kvs))  #264 (line in Coconut source)
    _coconut_where_styled_2 = list(zip(kvs, cycle(plot.colorPalette)))  #265 (line in Coconut source)


    return _coconut_tail_call_of(_document)(  #243 (line in Coconut source)
        plot,  #244 (line in Coconut source)
        _coconut_where_lay_2,  #245 (line in Coconut source)
        _y_axis(plot, _coconut_where_lay_2, 0, _coconut_where_most_0),  #246 (line in Coconut source)
        _x_names(_coconut_where_lay_2, [name for name, _ in kvs]), *(  #247 (line in Coconut source)
            svgRect(  #249 (line in Coconut source)
                _coconut_where_lay_2.x + i * _coconut_where_group_0 + _coconut_where_group_0 * 0.15,  #250 (line in Coconut source)
                _coconut_where_lay_2.bottom - height,  #251 (line in Coconut source)
                _coconut_where_group_0 * (1 - 2 * 0.15),  #252 (line in Coconut source)
                height,  #253 (line in Coconut source)
                colorHex(color),  #254 (line in Coconut source)
                attr("rx", "2"))  #255 (line in Coconut source)
            for i, ((_, v), color) in enumerate(_coconut_where_styled_2)  #257 (line in Coconut source)
            for height in [abs(v) / (_coconut_where_most_0 + eps) * _coconut_where_lay_2.high,]),  #258 (line in Coconut source)
        _legend(plot.legendPos, _coconut_where_lay_2, [(name, color) for (name, _), color in _coconut_where_styled_2]))  #260 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(bars)  #239 (line in Coconut source)


@_coconut_tco  #268 (line in Coconut source)
def stackedBars(categories: _coconut.typing.Sequence[(_coconut.typing.Tuple[str, _coconut.typing.Sequence[(_coconut.typing.Tuple[str, float])]])], plot: Plot=defPlot) -> str:  #268 (line in Coconut source)
    """
    stackedBars :: [(Text, [(Text, Double)])] -> Plot -> Text
    """  #271 (line in Coconut source)
    _coconut_where_lay_3 = _layout(plot)  #292 (line in Coconut source)
    _coconut_where_most_1 = max([1e-12, *(sum((v for _, v in parts)) for _, parts in categories)])  #293 (line in Coconut source)
    _coconut_where_group_1 = _coconut_where_lay_3.wide / max(1, len(categories))  #294 (line in Coconut source)
    _coconut_where_colors_0 = dict(  #295 (line in Coconut source)
        zip(  #296 (line in Coconut source)
            [name for _, parts in categories[:1] for name, _ in parts],  #297 (line in Coconut source)
            cycle(plot.colorPalette)))  #298 (line in Coconut source)


    return _coconut_tail_call_of(_document)(  #272 (line in Coconut source)
        plot,  #273 (line in Coconut source)
        _coconut_where_lay_3,  #274 (line in Coconut source)
        _y_axis(plot, _coconut_where_lay_3, 0, _coconut_where_most_1),  #275 (line in Coconut source)
        _x_names(_coconut_where_lay_3, [name for name, _ in categories]), *(  #276 (line in Coconut source)
            svgRect(  #278 (line in Coconut source)
                _coconut_where_lay_3.x + i * _coconut_where_group_1 + _coconut_where_group_1 * 0.1,  #279 (line in Coconut source)
                _coconut_where_lay_3.bottom - end * _coconut_where_lay_3.high,  #280 (line in Coconut source)
                _coconut_where_group_1 * (1 - 2 * 0.1),  #281 (line in Coconut source)
                (end - start) * _coconut_where_lay_3.high,  #282 (line in Coconut source)
                colorHex(_coconut_where_colors_0.get(name, BrightBlue)),  #283 (line in Coconut source)
                attr("rx", "1"))  #284 (line in Coconut source)
            for i, (_, parts) in enumerate(categories)  #286 (line in Coconut source)
            for heights in [list(accumulate([0.0, *(v / _coconut_where_most_1 for _, v in parts)])),]  #287 (line in Coconut source)
            for (name, _), start, end in zip(parts, heights, heights[1:])),  #288 (line in Coconut source)
        _legend(plot.legendPos, _coconut_where_lay_3, _coconut_where_colors_0.items()))  #290 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(stackedBars)  #268 (line in Coconut source)


@_coconut_tco  #303 (line in Coconut source)
def histogram(bins: Bins, xs: _coconut.typing.Sequence[float], plot: Plot=defPlot) -> str:  #303 (line in Coconut source)
    """
    histogram :: Bins -> [Double] -> Plot -> Text
    """  #306 (line in Coconut source)
    _coconut_where_lay_4 = _layout(plot)  #325 (line in Coconut source)
    _coconut_where_counts_0 = binCounts(bins, xs)  #326 (line in Coconut source)
    _coconut_where_most_2 = max(1, *_coconut_where_counts_0)  #327 (line in Coconut source)
    _coconut_where_width_0 = _coconut_where_lay_4.wide / bins.nBins  #328 (line in Coconut source)


    return _coconut_tail_call_of(_document)(  #307 (line in Coconut source)
        plot,  #308 (line in Coconut source)
        _coconut_where_lay_4,  #309 (line in Coconut source)
        _y_axis(plot, _coconut_where_lay_4, 0, _coconut_where_most_2),  #310 (line in Coconut source)
        _x_axis(plot, _coconut_where_lay_4, bins.lo, bins.hi), *(  #311 (line in Coconut source)
            svgRect(  #313 (line in Coconut source)
                _coconut_where_lay_4.x + i *  #314 (line in Coconut source)
                _coconut_where_width_0, _coconut_where_lay_4.bottom - height,  #315 (line in Coconut source)
                _coconut_where_width_0 - 1,  #316 (line in Coconut source)
                height,  #317 (line in Coconut source)
                colorHex(BrightCyan))  #318 (line in Coconut source)
            for i, size in enumerate(_coconut_where_counts_0)  #320 (line in Coconut source)
            for height in [size / (_coconut_where_most_2 + eps) * _coconut_where_lay_4.high,]),  #321 (line in Coconut source)
        _legend(plot.legendPos, _coconut_where_lay_4, [("count", BrightCyan),]))  #323 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(histogram)  #303 (line in Coconut source)


@_coconut_tco  #331 (line in Coconut source)
def pie(parts: _coconut.typing.Sequence[(_coconut.typing.Tuple[str, float])], plot: Plot=defPlot) -> str:  #331 (line in Coconut source)
    """
    pie :: [(Text, Double)] -> Plot -> Text
    """  #334 (line in Coconut source)
    _coconut_where_lay_5 = _layout(plot)  #354 (line in Coconut source)
    _coconut_where_cx_0 = _coconut_where_lay_5.x + _coconut_where_lay_5.wide / 2  #355 (line in Coconut source)
    _coconut_where_cy_0 = _coconut_where_lay_5.y + _coconut_where_lay_5.high / 2  #356 (line in Coconut source)
    _coconut_where_r_0 = min(_coconut_where_lay_5.wide / 2, _coconut_where_lay_5.high / 2) * 0.85  #357 (line in Coconut source)
    _coconut_where_sizes_0 = normalize(parts)  #358 (line in Coconut source)
    _coconut_where_named_0 = list(zip([name for name, _ in _coconut_where_sizes_0], cycle(plot.colorPalette)))  #359 (line in Coconut source)
    _coconut_where_angles_0 = list(accumulate([0.0, *(part * 2 * math.pi for _, part in _coconut_where_sizes_0)]))  #360 (line in Coconut source)


    return _coconut_tail_call_of(_document)(  #335 (line in Coconut source)
        plot,  #336 (line in Coconut source)
        _coconut_where_lay_5, *(  #337 (line in Coconut source)
            svgPath(  #339 (line in Coconut source)
                slicePath(  #340 (line in Coconut source)
                    (_coconut_where_cx_0, _coconut_where_cy_0),  #341 (line in Coconut source)
                    _coconut_where_r_0, (_coconut_where_cx_0 + _coconut_where_r_0 * math.cos(start), _coconut_where_cy_0 - _coconut_where_r_0 * math.sin(start)),  #343 (line in Coconut source)
                    (_coconut_where_cx_0 + _coconut_where_r_0 * math.cos(end), _coconut_where_cy_0 - _coconut_where_r_0 * math.sin(end)),  #344 (line in Coconut source)
                    end - start > math.pi),  #345 (line in Coconut source)
                colorHex(color),  #347 (line in Coconut source)
                attr("stroke", "white") + attr("stroke-width", "2"))  #348 (line in Coconut source)
            for (_, color), start, end in zip(_coconut_where_named_0, _coconut_where_angles_0, _coconut_where_angles_0[1:])),  #350 (line in Coconut source)
        _legend(plot.legendPos, _coconut_where_lay_5, _coconut_where_named_0))  #352 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(pie)  #331 (line in Coconut source)


_HEAT = (  #363 (line in Coconut source)
    Blue,  #364 (line in Coconut source)
    BrightBlue,  #365 (line in Coconut source)
    Cyan,  #366 (line in Coconut source)
    BrightCyan,  #367 (line in Coconut source)
    Green,  #368 (line in Coconut source)
    BrightGreen,  #369 (line in Coconut source)
    BrightYellow,  #370 (line in Coconut source)
    Yellow,  #371 (line in Coconut source)
    Magenta,  #372 (line in Coconut source)
    BrightRed,  #373 (line in Coconut source)
    Red)  #374 (line in Coconut source)


@_coconut_tco  #378 (line in Coconut source)
def _heat(low: float, high: float, v: float) -> str:  #378 (line in Coconut source)
    return _coconut_tail_call_of(colorHex)(  #379 (line in Coconut source)
        _HEAT[len(_HEAT) // 2]  #380 (line in Coconut source)
        if high - low < eps  #381 (line in Coconut source)
        else _HEAT[math.floor(clamp(0, 1, (v - low) / (high - low)) * (len(_HEAT) - 1))])  #382 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_heat)  #378 (line in Coconut source)


@_coconut_tco  #386 (line in Coconut source)
def heatmap(matrix: _coconut.typing.Sequence[_coconut.typing.Sequence[float]], plot: Plot=defPlot) -> str:  #386 (line in Coconut source)
    """
    heatmap :: [[Double]] -> Plot -> Text
    -- with the first row at the bottom
    """  #390 (line in Coconut source)
    _coconut_where_lay_6 = _layout(plot)  #424 (line in Coconut source)
    _coconut_where_columns_0 = max(_coconut.map(len, matrix[:1]), default=0)  #425 (line in Coconut source)
    _coconut_where_width_1 = _coconut_where_lay_6.wide / max(1, _coconut_where_columns_0)  #426 (line in Coconut source)
    _coconut_where_height_0 = _coconut_where_lay_6.high / max(1, len(matrix))  #427 (line in Coconut source)
    _coconut_where_values_0 = [v for row in matrix for v in row]  #428 (line in Coconut source)
    _coconut_where_low_0, _coconut_where_high_1 = min(_coconut_where_values_0, default=0), max(_coconut_where_values_0, default=1)  #429 (line in Coconut source)


    return _coconut_tail_call_of(_document)(  #391 (line in Coconut source)
        plot,  #392 (line in Coconut source)
        _coconut_where_lay_6, *(  #393 (line in Coconut source)
            svgRect(  #395 (line in Coconut source)
                _coconut_where_lay_6.x + j * _coconut_where_width_1, _coconut_where_lay_6.y + i * _coconut_where_height_0, _coconut_where_width_1, _coconut_where_height_0, _heat(_coconut_where_low_0, _coconut_where_high_1, v))  #396 (line in Coconut source)
            for i, row in enumerate(reversed(matrix))  #398 (line in Coconut source)
            for j, v in enumerate(row)), *(  #399 (line in Coconut source)
            _label(_coconut_where_lay_6.x + (j + 0.5) * _coconut_where_width_1, _coconut_where_lay_6.bottom + 16, "middle", str(j))  #402 (line in Coconut source)
            for j in range(_coconut_where_columns_0)), *(  #403 (line in Coconut source)
            _label(  #406 (line in Coconut source)
                _coconut_where_lay_6.x - 8,  #407 (line in Coconut source)
                _coconut_where_lay_6.y + (i + 0.5) * _coconut_where_height_0 + 4,  #408 (line in Coconut source)
                "end",  #409 (line in Coconut source)
                str(len(matrix) - 1 - i))  #410 (line in Coconut source)
            for i in range(len(matrix))),  #412 (line in Coconut source)
        svgRect(  #414 (line in Coconut source)
            _coconut_where_lay_6.x,  #415 (line in Coconut source)
            _coconut_where_lay_6.y,  #416 (line in Coconut source)
            _coconut_where_lay_6.wide,  #417 (line in Coconut source)
            _coconut_where_lay_6.high,  #418 (line in Coconut source)
            "none",  #419 (line in Coconut source)
            attr("stroke", "#aaa") + attr("stroke-width", "1")),  #420 (line in Coconut source)
        _heat_legend(_coconut_where_lay_6, _coconut_where_low_0, _coconut_where_high_1))  #422 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(heatmap)  #386 (line in Coconut source)


def _heat_legend(lay: _Layout, low: float, high: float) -> str:  #432 (line in Coconut source)
    _coconut_where_width_2 = min(200, lay.wide * 0.5)  #443 (line in Coconut source)
    _coconut_where_x_0 = lay.x + (lay.wide - _coconut_where_width_2) / 2  #444 (line in Coconut source)
    _coconut_where_y_0 = lay.h - 22  #445 (line in Coconut source)


    return _label(_coconut_where_x_0 - 5, _coconut_where_y_0 + 10, "end", fixed(2, low)) + "".join(  #433 (line in Coconut source)
        [svgRect(  #434 (line in Coconut source)
            _coconut_where_x_0 + i * _coconut_where_width_2 / 20,  #435 (line in Coconut source)
            _coconut_where_y_0, _coconut_where_width_2 / 20,  #437 (line in Coconut source)
            12,  #438 (line in Coconut source)
            _heat(low, high, low + i / 20 * (high - low)))  #439 (line in Coconut source)
        for i in range(20)]  #441 (line in Coconut source)
        ) + _label(_coconut_where_x_0 + _coconut_where_width_2 + 5, _coconut_where_y_0 + 10, "start", fixed(2, high))  #442 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_heat_legend)  #432 (line in Coconut source)


@_coconut_tco  #448 (line in Coconut source)
def boxPlot(datasets: _coconut.typing.Sequence[(_coconut.typing.Tuple[str, _coconut.typing.Sequence[float]])], plot: Plot=defPlot) -> str:  #448 (line in Coconut source)
    """
    boxPlot :: [(Text, [Double])] -> Plot -> Text
    """  #451 (line in Coconut source)
    _coconut_where_lay_7 = _layout(plot)  #468 (line in Coconut source)
    _coconut_where_low_1, _coconut_where_high_2 = boxRange(datasets)  #469 (line in Coconut source)
    _coconut_where_group_2 = _coconut_where_lay_7.wide / max(1, len(datasets))  #470 (line in Coconut source)
    _coconut_where_styled_3 = list(zip(datasets, cycle(plot.colorPalette)))  #471 (line in Coconut source)


    return _coconut_tail_call_of(_document)(  #452 (line in Coconut source)
        plot,  #453 (line in Coconut source)
        _coconut_where_lay_7,  #454 (line in Coconut source)
        _y_axis(plot, _coconut_where_lay_7, _coconut_where_low_1, _coconut_where_high_2),  #455 (line in Coconut source)
        _x_names(_coconut_where_lay_7, [name for name, _ in datasets]), *(  #456 (line in Coconut source)
            _box(  #458 (line in Coconut source)
                _coconut_where_lay_7.x + i * _coconut_where_group_2 + _coconut_where_group_2 * (1 - 0.6) / 2, _coconut_where_group_2 * 0.6,  #459 (line in Coconut source)
                [_coconut_where_lay_7.up(_coconut_where_low_1, _coconut_where_high_2, v) for v in quartiles(xs)],  #461 (line in Coconut source)
                colorHex(color))  #462 (line in Coconut source)
            for i, ((_, xs), color) in enumerate(_coconut_where_styled_3)),  #464 (line in Coconut source)
        _legend(plot.legendPos, _coconut_where_lay_7, [(name, color) for (name, _), color in _coconut_where_styled_3]))  #466 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(boxPlot)  #448 (line in Coconut source)


def _box(x: float, width: float, ys: _coconut.typing.Sequence[float], color: str) -> str:  #474 (line in Coconut source)
    """A box from its left edge, and where its five numbers are."""  #475 (line in Coconut source)
    _coconut_where_least_0, _coconut_where_first_0, _coconut_where_median_0, _coconut_where_third_0, _coconut_where_most_3 = ys  #496 (line in Coconut source)
    _coconut_where_middle_0 = x + width / 2  #497 (line in Coconut source)


    # A population


    return "".join([  #476 (line in Coconut source)
            svgLine(_coconut_where_middle_0, _coconut_where_least_0, _coconut_where_middle_0, _coconut_where_first_0, color, 1.5),  #478 (line in Coconut source)
            svgLine(x + width * 0.25, _coconut_where_least_0, x + width * 0.75, _coconut_where_least_0, color, 1.5),  #479 (line in Coconut source)
            svgLine(_coconut_where_middle_0, _coconut_where_third_0, _coconut_where_middle_0, _coconut_where_most_3, color, 1.5),  #480 (line in Coconut source)
            svgLine(x + width * 0.25, _coconut_where_most_3, x + width * 0.75, _coconut_where_most_3, color, 1.5),  #481 (line in Coconut source)
            svgRect(  #482 (line in Coconut source)
                x,  #483 (line in Coconut source)
                _coconut_where_third_0,  #484 (line in Coconut source)
                width,  #485 (line in Coconut source)
                _coconut_where_first_0 - _coconut_where_third_0,  #486 (line in Coconut source)
                color,  #487 (line in Coconut source)
                attr("fill-opacity", "0.3")  #488 (line in Coconut source)
                + attr("stroke", color)  #489 (line in Coconut source)
                + attr("stroke-width", "1.5")  #490 (line in Coconut source)
                + attr("rx", "2")),  #491 (line in Coconut source)
            svgLine(x, _coconut_where_median_0, x + width, _coconut_where_median_0, color, 2.5)])  #493 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_box)  #474 (line in Coconut source)


@_coconut_tco  #503 (line in Coconut source)
def gauss(population: _coconut.typing.Sequence[float], markers: _coconut.typing.Sequence[(_coconut.typing.Tuple[str, float])], plot: Plot=defPlot) -> str:  #503 (line in Coconut source)
    """
    gauss :: [Double] -> [(Text, Double)] -> Plot -> Text
    -- the density of a population, and where some are in it, in standard deviations
    """  #507 (line in Coconut source)
    _coconut_where_lay_8 = _layout(plot)  #553 (line in Coconut source)
    _coconut_where_found_1 = standard(population, markers)  #554 (line in Coconut source)
    _coconut_where_columns_1 = max(4, plot.widthChars)  #555 (line in Coconut source)
    _coconut_where_size_0 = max(8, plot.widthChars * 3)  #556 (line in Coconut source)
    _coconut_where_places_0 = [  #557 (line in Coconut source)
        _coconut_where_found_1.low + i / _coconut_where_size_0 * (_coconut_where_found_1.high - _coconut_where_found_1.low) for i in range(_coconut_where_size_0 + 1)]  #558 (line in Coconut source)
    _coconut_where_densities_0 = [_coconut_where_found_1.density(z) for z in _coconut_where_places_0]  #560 (line in Coconut source)
    _coconut_where_most_4 = max(_coconut_where_densities_0) + eps  #561 (line in Coconut source)

    @_coconut_tco  #563 (line in Coconut source)
    def _coconut_where_across_0(z: float) -> float:  #563 (line in Coconut source)
        return _coconut_tail_call_of(_coconut_where_lay_8.across)(_coconut_where_found_1.low, _coconut_where_found_1.high, z)  #563 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_where_across_0, None, lambda: {"float": lambda: float})  #563 (line in Coconut source)


    def _coconut_where_up_0(density: float) -> float:  #565 (line in Coconut source)
        return _coconut_where_lay_8.bottom - density / _coconut_where_most_4 * 0.9 * _coconut_where_lay_8.high  #565 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_where_up_0, None, lambda: {"float": lambda: float})  #565 (line in Coconut source)


    _coconut_where_curve_0 = [(_coconut_where_across_0(z), _coconut_where_up_0(density)) for z, density in zip(_coconut_where_places_0, _coconut_where_densities_0)]  #567 (line in Coconut source)


    return _coconut_tail_call_of(_document)(  #508 (line in Coconut source)
        plot,  #509 (line in Coconut source)
        _coconut_where_lay_8,  #510 (line in Coconut source)
        svgPath(  #511 (line in Coconut source)
            " ".join([  #512 (line in Coconut source)
                    f"M {showD(_coconut_where_curve_0[0][0])} {showD(_coconut_where_lay_8.bottom)}",  #514 (line in Coconut source)
                    *(f"L {showD(x)} {showD(y)}" for x, y in _coconut_where_curve_0),  #515 (line in Coconut source)
                    f"L {showD(_coconut_where_curve_0[-1][0])} {showD(_coconut_where_lay_8.bottom)} Z"]),  #516 (line in Coconut source)
            "#dfe4e8",  #519 (line in Coconut source)
            attr("fill-opacity", "0.6")),  #520 (line in Coconut source)
        svgLine(_coconut_where_across_0(0),  #522 (line in Coconut source)
            _coconut_where_lay_8.y, _coconut_where_across_0(0),  #524 (line in Coconut source)
            _coconut_where_lay_8.bottom,  #526 (line in Coconut source)
            "#cfd6dc",  #527 (line in Coconut source)
            1,  #528 (line in Coconut source)
            attr("stroke-dasharray", "3 4")), *(  #529 (line in Coconut source)
            svgCircle(x, y, 1.3, "#aeb4bb")  #532 (line in Coconut source)
            for i in range(_coconut_where_columns_1)  #533 (line in Coconut source)
            for z in [_coconut_where_found_1.low + (i + 0.5) / _coconut_where_columns_1 * (_coconut_where_found_1.high - _coconut_where_found_1.low),]  #534 (line in Coconut source)
            for x, y in _sprinkled(  #535 (line in Coconut source)
                _coconut_where_lay_8, i, _coconut_where_across_0(z), _coconut_where_up_0(_coconut_where_found_1.density(z)), _coconut_where_lay_8.wide / _coconut_where_columns_1)),  #536 (line in Coconut source)
        svgPolyline(_coconut_where_curve_0, "#5b6770", 2),  #539 (line in Coconut source)
        svgLine(_coconut_where_lay_8.x, _coconut_where_lay_8.bottom, _coconut_where_lay_8.x + _coconut_where_lay_8.wide, _coconut_where_lay_8.bottom, "#aaa", 1), *(  #540 (line in Coconut source)
            svgLine(_coconut_where_across_0(k), _coconut_where_lay_8.bottom, _coconut_where_across_0(k), _coconut_where_lay_8.bottom + 5, "#aaa", 1)  #542 (line in Coconut source)
            + _label(_coconut_where_across_0(k), _coconut_where_lay_8.bottom + 18, "middle", f"{k}σ", "#777")  #543 (line in Coconut source)
            for k in range(math.ceil(_coconut_where_found_1.low), math.floor(_coconut_where_found_1.high) + 1)  #544 (line in Coconut source)
            if k != 0),  #545 (line in Coconut source)
        _label(_coconut_where_across_0(0), _coconut_where_lay_8.bottom + 18, "middle", "average", "#999"),  #547 (line in Coconut source)
        svgText(_coconut_where_across_0(0),  #548 (line in Coconut source)
            _coconut_where_lay_8.bottom + 32, "middle", "#bbb", _FONT - 1, fixed(2, _coconut_where_found_1.mean)),  #549 (line in Coconut source)
        *_marks(_coconut_where_lay_8, _coconut_where_found_1, _coconut_where_across_0))  #551 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(gauss)  #503 (line in Coconut source)


def _sprinkled(  #570 (line in Coconut source)
    lay: _Layout,  #571 (line in Coconut source)
    column: int,  #572 (line in Coconut source)
    x: float,  #573 (line in Coconut source)
    top: float,  #574 (line in Coconut source)
    width: float  #575 (line in Coconut source)
    ) -> T.List[(_coconut.typing.Tuple[float, float])]:  #576 (line in Coconut source)
    """Dots below the curve, at random but always the same."""  #577 (line in Coconut source)
    _coconut_where_rows_0 = max(0, math.floor((lay.bottom - top) / 14))  #589 (line in Coconut source)


    return [(  #578 (line in Coconut source)
            x + (_random(k * 3 + 1) - 0.5) * width,  #580 (line in Coconut source)
            top + (row + 0.5) / _coconut_where_rows_0 * (lay.bottom - top) + (  #581 (line in Coconut source)
                _random(k * 5 + 2) - 0.5  #582 (line in Coconut source)
            ) * 14)  #583 (line in Coconut source)
        for row in range(_coconut_where_rows_0)  #585 (line in Coconut source)
        for k in [column * 1000 + row,]  #586 (line in Coconut source)
        if abs(_hashed(k * 31 + 7)) % 100 < 78]  #587 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_sprinkled)  #570 (line in Coconut source)


@_coconut_tco  #592 (line in Coconut source)
def _hashed(k: int) -> int:  #592 (line in Coconut source)
    return _coconut_tail_call_of(wrapped)((k * 1103515245 + 12345) * 1103515245 + 12345)  #593 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_hashed)  #592 (line in Coconut source)


def _random(k: int) -> float:  #596 (line in Coconut source)
    return abs(_hashed(k)) % 1000 / 1000  #596 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_random)  #596 (line in Coconut source)


def _marks(lay: _Layout, found: Standard, across: _coconut.typing.Callable[[float], float]) -> T.List[str]:  #599 (line in Coconut source)
    """A line for each mark, with its name as far up as it has to be."""  #600 (line in Coconut source)
    def _coconut_where_put_0(before: T.Any, mark: (_coconut.typing.Tuple[str, float])) -> T.Any:  #610 (line in Coconut source)
        _coconut_where_x_1 = across(mark[1])  #612 (line in Coconut source)
        _coconut_where_text_0 = f"{mark[0]} {sigmas(mark[1])}"  #613 (line in Coconut source)
        # the end of the last name in each row
        _coconut_where_ends_0 = {r: at + len(t) * 6.2 / 2 for r, at, t, _ in before}  #615 (line in Coconut source)
        _coconut_where_row_0 = next(  #616 (line in Coconut source)
            (r  #617 (line in Coconut source)
            for r in count()  #618 (line in Coconut source)
            if _coconut_where_x_1 - len(_coconut_where_text_0) * 6.2 / 2 > _coconut_where_ends_0.get(r, -math.inf) + 6))  #619 (line in Coconut source)

        return (*before, (_coconut_where_row_0, _coconut_where_x_1, _coconut_where_text_0, mark[1]))  #611 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_where_put_0, None, lambda: {"T": lambda: T, "_coconut": lambda: _coconut, "str": lambda: str, "float": lambda: float})  #610 (line in Coconut source)


    _coconut_where_placed_0 = reduce(_coconut_where_put_0, sorted(found.marks, key=lambda mark: across(mark[1])), ())  #622 (line in Coconut source)


    return [  #601 (line in Coconut source)
        svgLine(x, lay.bottom, x, y + 4, color, 1.8 if highest else 1)  #602 (line in Coconut source)
        + svgCircle(x, lay.bottom, 6 if highest else 3, color)  #603 (line in Coconut source)
        + svgText(x, y, _anchor(lay, x), color, _FONT + 2 if highest else _FONT, text)  #604 (line in Coconut source)
        for row, x, text, z in  #605 (line in Coconut source)
        _coconut_where_placed_0 for y in [lay.y + 12 + row * 15,]  #606 (line in Coconut source)
        for highest in [found.is_highest(z),]  #607 (line in Coconut source)
        for color in ["#ff2e88" if highest else "#3a86c8",]]  #608 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_marks)  #599 (line in Coconut source)


def _anchor(lay: _Layout, x: float) -> str:  #625 (line in Coconut source)
    return ("end"  #626 (line in Coconut source)
        if x > lay.x + lay.wide * 0.82  #627 (line in Coconut source)
        else "start"  #628 (line in Coconut source)
        if x < lay.x + lay.wide * 0.18  #629 (line in Coconut source)
        else "middle")  #630 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_anchor)  #625 (line in Coconut source)


__all__ = [  #634 (line in Coconut source)
    "bars",  #635 (line in Coconut source)
    "boxPlot",  #636 (line in Coconut source)
    "gauss",  #637 (line in Coconut source)
    "heatmap",  #638 (line in Coconut source)
    "histogram",  #639 (line in Coconut source)
    "lineGraph",  #640 (line in Coconut source)
    "pie",  #641 (line in Coconut source)
    "scatter",  #642 (line in Coconut source)
    "stackedBars"]  #643 (line in Coconut source)
