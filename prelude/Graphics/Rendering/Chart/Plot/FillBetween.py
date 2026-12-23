#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x3c404e32

# Compiled with Coconut version 3.4.0-post_dev36
# This file was compiled from ../../../../../prelude-source/Graphics/Rendering/Chart/Plot/FillBetween.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Graphics.Rendering.Chart.Plot.FillBetween (the Chart package): the area between
two lines, such as for how sure an estimate is.

    PlotFillBetween("95%", values=[(x, (lo(x), hi(x))) for x in xs])
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev36', '39', True)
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



from prelude.base.types import Just  #8 (line in Coconut source)
from prelude.base.types import Maybe  #8 (line in Coconut source)
from prelude.base.types import Unit  #8 (line in Coconut source)
from prelude.base.types import nothing  #8 (line in Coconut source)
from prelude.Control.Lens.Lens import field  #9 (line in Coconut source)
from prelude.Control.Lens.Type import Lens  #10 (line in Coconut source)
from prelude.Data.Colour.SRGB import sRGB  #11 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Backend.Impl import BackendProgram  #12 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Backend.Impl import fillPath  #12 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Backend.Impl import withFillStyle  #12 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Backend.Impl import withLineStyle  #12 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Backend.Types import FillStyle  #13 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Backend.Types import LineStyle  #13 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Drawing import fillPointPath  #14 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Drawing import solidFillStyle  #14 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Drawing import strokePointPath  #14 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Geometry import PointMapFn  #15 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Geometry import rectPath  #15 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Plot.Types import Plot  #16 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Plot.Types import mapXY  #16 (line in Coconut source)


_coconut_typevar_X_0 = _coconut.typing.TypeVar("_coconut_typevar_X_0", infer_variance=True)  #19 (line in Coconut source)
_coconut_typevar_Y_0 = _coconut.typing.TypeVar("_coconut_typevar_Y_0", infer_variance=True)  #19 (line in Coconut source)
if TYPE_CHECKING:  #19 (line in Coconut source)
    class _coconut_data_fields_PlotFillBetween(_coconut.typing.Tuple['str', '_coconut.typing.Sequence[(_coconut.typing.Tuple[_coconut_typevar_X_0, (_coconut.typing.Tuple[_coconut_typevar_Y_0, _coconut_typevar_Y_0])])]', 'FillStyle', 'Maybe[LineStyle]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_X_0, _coconut_typevar_Y_0]):  #19 (line in Coconut source)
        __match_args__ = ('title', 'values', 'style', 'line')  #19 (line in Coconut source)
        def __new__(cls,  #19 (line in Coconut source)
            title: 'str',  #20 (line in Coconut source)
            values: '_coconut.typing.Sequence[(_coconut.typing.Tuple[_coconut_typevar_X_0, (_coconut.typing.Tuple[_coconut_typevar_Y_0, _coconut_typevar_Y_0])])]',  #21 (line in Coconut source)
            style: 'FillStyle',  #22 (line in Coconut source)
            line: 'Maybe[LineStyle]'):  #23 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #19 (line in Coconut source)
        @_coconut.property  #19 (line in Coconut source)
        def title(self) -> 'str':  #19 (line in Coconut source)
            raise _coconut.NotImplementedError()  #19 (line in Coconut source)
        @_coconut.property  #19 (line in Coconut source)
        def values(self) -> '_coconut.typing.Sequence[(_coconut.typing.Tuple[_coconut_typevar_X_0, (_coconut.typing.Tuple[_coconut_typevar_Y_0, _coconut_typevar_Y_0])])]':  #19 (line in Coconut source)
            raise _coconut.NotImplementedError()  #19 (line in Coconut source)
        @_coconut.property  #19 (line in Coconut source)
        def style(self) -> 'FillStyle':  #19 (line in Coconut source)
            raise _coconut.NotImplementedError()  #19 (line in Coconut source)
        @_coconut.property  #19 (line in Coconut source)
        def line(self) -> 'Maybe[LineStyle]':  #19 (line in Coconut source)
            raise _coconut.NotImplementedError()  #19 (line in Coconut source)
else:  #19 (line in Coconut source)
    class _coconut_data_fields_PlotFillBetween(_coconut.typing.NamedTuple("PlotFillBetween", [("title", 'str'), ("values", '_coconut.typing.Sequence[(_coconut.typing.Tuple[_coconut_typevar_X_0, (_coconut.typing.Tuple[_coconut_typevar_Y_0, _coconut_typevar_Y_0])])]'), ("style", 'FillStyle'), ("line", 'Maybe[LineStyle]')]), _coconut.typing.Generic[_coconut_typevar_X_0, _coconut_typevar_Y_0]):  #19 (line in Coconut source)
        __slots__ = ()  #19 (line in Coconut source)
class PlotFillBetween(_coconut_data_fields_PlotFillBetween[_coconut_typevar_X_0, _coconut_typevar_Y_0], _coconut.typing.Generic[_coconut_typevar_X_0, _coconut_typevar_Y_0]):  #19 (line in Coconut source)
    """
    data PlotFillBetween x y = PlotFillBetween {_plot_fillbetween_title, _plot_fillbetween_style, _plot_fillbetween_line, _plot_fillbetween_values}
    """  #27 (line in Coconut source)

    __slots__ = ()  #19 (line in Coconut source)
    _coconut_is_data = True  #19 (line in Coconut source)
    __match_args__ = ('title', 'values', 'style', 'line')  #19 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #19 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #19 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #19 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #19 (line in Coconut source)
    def __eq__(self, other):  #19 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #19 (line in Coconut source)
    def __hash__(self):  #19 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #19 (line in Coconut source)
    if not TYPE_CHECKING:  #19 (line in Coconut source)
        title: str  #19 (line in Coconut source)
        values: _coconut.typing.Sequence[(_coconut.typing.Tuple[_coconut_typevar_X_0, (_coconut.typing.Tuple[_coconut_typevar_Y_0, _coconut_typevar_Y_0])])]  #19 (line in Coconut source)
        style: FillStyle  #19 (line in Coconut source)
        line: Maybe[LineStyle]  #19 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #19 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #19 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #19 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #19 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #19 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (title, values, style, line,) = _coconut.data_field_getters(4)  #19 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #19 (line in Coconut source)
    def __new__(cls,  #19 (line in Coconut source)
        title: str="",  #20 (line in Coconut source)
        values: _coconut.typing.Sequence[(_coconut.typing.Tuple[_coconut_typevar_X_0, (_coconut.typing.Tuple[_coconut_typevar_Y_0, _coconut_typevar_Y_0])])]=(),  #21 (line in Coconut source)
        style: FillStyle=solidFillStyle(sRGB(0.5, 0.5, 1.0)),  #22 (line in Coconut source)
        line: Maybe[LineStyle]=nothing):  #23 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (title, values, style, line))  #19 (line in Coconut source)
    if not TYPE_CHECKING:  #19 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2], 3: __new__.__defaults__[3]}  #19 (line in Coconut source)
        _field_defaults = {"title": __new__.__defaults__[0], "values": __new__.__defaults__[1], "style": __new__.__defaults__[2], "line": __new__.__defaults__[3]}  #19 (line in Coconut source)

    @_coconut_tco  #29 (line in Coconut source)
    def __toPlot__(self) -> Plot[_coconut_typevar_X_0, _coconut_typevar_Y_0]:  #29 (line in Coconut source)
        return _coconut_tail_call_of(Plot)(_coconut_partial(  #30 (line in Coconut source)
            _render, self),  #31 (line in Coconut source)
            [(self.title, lambda r: withFillStyle(self.style, fillPath(rectPath(r)))),],  #32 (line in Coconut source)
            ([x for x, _ in self.values], [y for _, ys in self.values for y in ys]))  #33 (line in Coconut source)


#: plot_fillbetween_title :: Lens' (PlotFillBetween x y) String

    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('title', 'values', 'style', 'line'))  #30 (line in Coconut source)

plot_fillbetween_title: Lens = field("title")  #38 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #38 (line in Coconut source)
#: plot_fillbetween_style :: Lens' (PlotFillBetween x y) FillStyle
plot_fillbetween_style: Lens = field("style")  #40 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #40 (line in Coconut source)
#: plot_fillbetween_line :: Lens' (PlotFillBetween x y) (Maybe LineStyle)
plot_fillbetween_line: Lens = field("line")  #42 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #42 (line in Coconut source)
#: plot_fillbetween_values :: Lens' (PlotFillBetween x y) [(x, (y, y))]
plot_fillbetween_values: Lens = field("values")  #44 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #44 (line in Coconut source)


_coconut_typevar_X_1 = _coconut.typing.TypeVar("_coconut_typevar_X_1", infer_variance=True)  #47 (line in Coconut source)
_coconut_typevar_Y_1 = _coconut.typing.TypeVar("_coconut_typevar_Y_1", infer_variance=True)  #47 (line in Coconut source)

@_coconut_tco  #47 (line in Coconut source)
def _render(p: PlotFillBetween[_coconut_typevar_X_1, _coconut_typevar_Y_1], place: PointMapFn[_coconut_typevar_X_1, _coconut_typevar_Y_1]) -> BackendProgram[Unit]:  #47 (line in Coconut source)
    points = [  #48 (line in Coconut source)
        *(mapXY(place, x, y) for x, (y, _) in p.values),  #49 (line in Coconut source)
        *(mapXY(place, x, y) for x, (_, y) in reversed(p.values)),  #50 (line in Coconut source)
        *(mapXY(place, x, y) for x, (y, _) in p.values[:1])]  #51 (line in Coconut source)
    filled = withFillStyle(p.style, fillPointPath(points))  #53 (line in Coconut source)
    _coconut_case_match_to_0 = p.line  #54 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #55 (line in Coconut source)
    if TYPE_CHECKING:  #55 (line in Coconut source)
        _coconut_match_set_name_style = _coconut_sentinel  #55 (line in Coconut source)
        style = _coconut_sentinel  #55 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Just):  #55 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #55 (line in Coconut source)
        if _coconut_match_temp_0 is not None:  #55 (line in Coconut source)
            _coconut_match_set_name_style = _coconut_match_temp_0[0]  #55 (line in Coconut source)
            _coconut_case_match_check_0 = True  #55 (line in Coconut source)
    if _coconut_case_match_check_0:  #55 (line in Coconut source)
        style = _coconut_match_set_name_style  #55 (line in Coconut source)
    if _coconut_case_match_check_0 and not (points):  #55 (line in Coconut source)
        _coconut_case_match_check_0 = False  #55 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #55 (line in Coconut source)
        if TYPE_CHECKING:  #55 (line in Coconut source)
            assert points  #55 (line in Coconut source)
        return _coconut_tail_call_of(filled.__bind__)(lambda _: withLineStyle(style, strokePointPath(points)))  #55 (line in Coconut source)
    return filled  #56 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_render)  #47 (line in Coconut source)


__all__ = [  #59 (line in Coconut source)
    "PlotFillBetween",  #60 (line in Coconut source)
    "plot_fillbetween_title",  #61 (line in Coconut source)
    "plot_fillbetween_style",  #62 (line in Coconut source)
    "plot_fillbetween_line",  #63 (line in Coconut source)
    "plot_fillbetween_values"]  #64 (line in Coconut source)
