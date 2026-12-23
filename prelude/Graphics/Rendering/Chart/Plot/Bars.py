#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x6d5cd266

# Compiled with Coconut version 3.4.0-post_dev36
# This file was compiled from ../../../../../prelude-source/Graphics/Rendering/Chart/Plot/Bars.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Graphics.Rendering.Chart.Plot.Bars (the Chart package): bar charts.

    PlotBars(["2023", "2024"], values=addIndexes([[20, 45], [45, 30], [30, 20]]))

plotHBars is for bars that go sideways, whose values are on the x axis.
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



if TYPE_CHECKING:  #9 (line in Coconut source)
    import typing as T  #9 (line in Coconut source)
else:  #9 (line in Coconut source)
    try:  #9 (line in Coconut source)
        T = _coconut.typing  #9 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #9 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #9 (line in Coconut source)

from prelude.base.classes import pure  #11 (line in Coconut source)
from prelude.base.do_notation import do  #12 (line in Coconut source)
from prelude.base.foldable import mapM_  #13 (line in Coconut source)
from prelude.base.instances import defines  #14 (line in Coconut source)
from prelude.base.instances import method  #14 (line in Coconut source)
from prelude.base.show import show  #15 (line in Coconut source)
from prelude.base.types import Just  #16 (line in Coconut source)
from prelude.base.types import Maybe  #16 (line in Coconut source)
from prelude.base.types import Unit  #16 (line in Coconut source)
from prelude.Control.Lens.Lens import field  #17 (line in Coconut source)
from prelude.Control.Lens.Lens import lens  #17 (line in Coconut source)
from prelude.Control.Lens.Type import Lens  #18 (line in Coconut source)
from prelude.Data.Colour import AnyColour  #19 (line in Coconut source)
from prelude.Data.Colour.Names import white  #20 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Backend.Impl import BackendProgram  #21 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Backend.Impl import fillPath  #21 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Backend.Impl import strokePath  #21 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Backend.Impl import withFillStyle  #21 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Backend.Impl import withFontStyle  #21 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Backend.Impl import withLineStyle  #21 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Backend.Types import FillStyle  #29 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Backend.Types import FontStyle  #29 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Backend.Types import HTA_Centre  #29 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Backend.Types import HTextAnchor  #29 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Backend.Types import LineStyle  #29 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Backend.Types import VTA_Bottom  #29 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Backend.Types import VTextAnchor  #29 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Drawing import alignFillPath  #38 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Drawing import alignStrokePath  #38 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Drawing import defaultColorSeq  #38 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Drawing import drawTextR  #38 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Drawing import solidFillStyle  #38 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Drawing import solidLine  #38 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Geometry import Point  #46 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Geometry import PointMapFn  #46 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Geometry import Rect  #46 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Geometry import Vector  #46 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Geometry import pvadd  #46 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Geometry import rectPath  #46 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Plot.Types import Plot  #47 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Plot.Types import mapXY  #47 (line in Coconut source)


# Values:


@_coconut_tco  #53 (line in Coconut source)
def barsIsNull(x: T.Any) -> bool:  #53 (line in Coconut source)
    """
    barsIsNull :: BarsPlotValue a => a -> Bool
    -- whether a value doesn't get a bar (see __barsIsNull__)
    """  #57 (line in Coconut source)
    if (defines)(x, "__barsIsNull__"):  #58 (line in Coconut source)
        return _coconut_tail_call_of(method(x, "__barsIsNull__"))()  #58 (line in Coconut source)
    return x == 0  #58 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(barsIsNull)  #53 (line in Coconut source)


@_coconut_tco  #61 (line in Coconut source)
def barsReference(xs: _coconut.typing.Sequence[T.Any]) -> T.Any:  #61 (line in Coconut source)
    """
    barsReference :: BarsPlotValue a => [a] -> a
    -- where bars start, which is at zero for most values (see __barsReference__)
    """  #65 (line in Coconut source)
    like = xs[0] if xs else 0  #66 (line in Coconut source)
    if (defines)(like, "__barsReference__"):  #67 (line in Coconut source)
        return _coconut_tail_call_of(method(like, "__barsReference__"))(xs)  #67 (line in Coconut source)
    return _coconut_tail_call_of(type(like))(0)  #67 (line in Coconut source)


# Settings:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(barsReference)  #61 (line in Coconut source)


class _coconut_union_PlotBarsStyle(_coconut.union_base):  #73 (line in Coconut source)
    """
    data PlotBarsStyle = BarsStacked | BarsClustered
    -- whether a group's bars are on top of each other, or beside each other
    """  #77 (line in Coconut source)
    __slots__ = ()  #73 (line in Coconut source)
    if TYPE_CHECKING:  #73 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[BarsStacked], _coconut.typing.Type[BarsClustered]], ...]]'  #73 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_PlotBarsStyle]]'  #73 (line in Coconut source)
    else:  #73 (line in Coconut source)
        _coconut_union_variants = ('BarsStacked', 'BarsClustered')  #73 (line in Coconut source)
_coconut.class_named(_coconut_py_str('PlotBarsStyle'))(_coconut_union_PlotBarsStyle)  #73 (line in Coconut source)
class BarsStacked(_coconut_union_PlotBarsStyle, _coconut.collections.namedtuple("BarsStacked", ()), _coconut.union_variant):  #78 (line in Coconut source)
    __slots__ = ()  #78 (line in Coconut source)
    _coconut_is_data = True  #78 (line in Coconut source)
    __match_args__ = ()  #78 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #78 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #78 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #78 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #78 (line in Coconut source)
    def __eq__(self, other):  #78 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #78 (line in Coconut source)
    def __hash__(self):  #78 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #78 (line in Coconut source)
    if not TYPE_CHECKING:  #78 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #78 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #78 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #78 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #78 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #78 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #78 (line in Coconut source)

class BarsClustered(_coconut_union_PlotBarsStyle, _coconut.collections.namedtuple("BarsClustered", ()), _coconut.union_variant):  #79 (line in Coconut source)
    __slots__ = ()  #79 (line in Coconut source)
    _coconut_is_data = True  #79 (line in Coconut source)
    __match_args__ = ()  #79 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #79 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #79 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #79 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #79 (line in Coconut source)
    def __eq__(self, other):  #79 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #79 (line in Coconut source)
    def __hash__(self):  #79 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #79 (line in Coconut source)
    if not TYPE_CHECKING:  #79 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #79 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #79 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #79 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #79 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #79 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #79 (line in Coconut source)



if TYPE_CHECKING:  #73 (line in Coconut source)
    PlotBarsStyle = BarsStacked | BarsClustered  #73 (line in Coconut source)
else:  #73 (line in Coconut source)
    _coconut_union_PlotBarsStyle.__union_variants__ = (BarsStacked, BarsClustered)  #73 (line in Coconut source)
    _coconut_union_PlotBarsStyle.__union__ = _coconut_union_PlotBarsStyle  #73 (line in Coconut source)
    PlotBarsStyle = _coconut_union_PlotBarsStyle  #73 (line in Coconut source)

class _coconut_union_PlotBarsSpacing(_coconut.union_base):  #82 (line in Coconut source)
    """
    data PlotBarsSpacing = BarsFixWidth Double | BarsFixGap Double Double
    -- how wide each bar is, or how wide the gaps between groups are (and the
    --  least width of a group)
    """  #87 (line in Coconut source)
    __slots__ = ()  #82 (line in Coconut source)
    if TYPE_CHECKING:  #82 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[BarsFixWidth], _coconut.typing.Type[BarsFixGap]], ...]]'  #82 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_PlotBarsSpacing]]'  #82 (line in Coconut source)
    else:  #82 (line in Coconut source)
        _coconut_union_variants = ('BarsFixWidth', 'BarsFixGap')  #82 (line in Coconut source)
_coconut.class_named(_coconut_py_str('PlotBarsSpacing'))(_coconut_union_PlotBarsSpacing)  #82 (line in Coconut source)
class BarsFixWidth(_coconut_union_PlotBarsSpacing, _coconut.typing.NamedTuple("BarsFixWidth", [("width", 'float')]), _coconut.union_variant):  #88 (line in Coconut source)
    __slots__ = ()  #88 (line in Coconut source)
    _coconut_is_data = True  #88 (line in Coconut source)
    __match_args__ = ('width',)  #88 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #88 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #88 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #88 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #88 (line in Coconut source)
    def __eq__(self, other):  #88 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #88 (line in Coconut source)
    def __hash__(self):  #88 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #88 (line in Coconut source)
    if not TYPE_CHECKING:  #88 (line in Coconut source)
        width: float  #88 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #88 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #88 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #88 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #88 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #88 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (width,) = _coconut.data_field_getters(1)  #88 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #88 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('width',))  #88 (line in Coconut source)
class BarsFixGap(_coconut_union_PlotBarsSpacing, _coconut.typing.NamedTuple("BarsFixGap", [("gap", 'float'), ("least", 'float')]), _coconut.union_variant):  #89 (line in Coconut source)
    __slots__ = ()  #89 (line in Coconut source)
    _coconut_is_data = True  #89 (line in Coconut source)
    __match_args__ = ('gap', 'least')  #89 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #89 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #89 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #89 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #89 (line in Coconut source)
    def __eq__(self, other):  #89 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #89 (line in Coconut source)
    def __hash__(self):  #89 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #89 (line in Coconut source)
    if not TYPE_CHECKING:  #89 (line in Coconut source)
        gap: float  #89 (line in Coconut source)
        least: float  #89 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #89 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #89 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #89 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #89 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #89 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (gap, least,) = _coconut.data_field_getters(2)  #89 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #89 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('gap', 'least'))  #89 (line in Coconut source)


if TYPE_CHECKING:  #82 (line in Coconut source)
    PlotBarsSpacing = BarsFixWidth | BarsFixGap  #82 (line in Coconut source)
else:  #82 (line in Coconut source)
    _coconut_union_PlotBarsSpacing.__union_variants__ = (BarsFixWidth, BarsFixGap)  #82 (line in Coconut source)
    _coconut_union_PlotBarsSpacing.__union__ = _coconut_union_PlotBarsSpacing  #82 (line in Coconut source)
    PlotBarsSpacing = _coconut_union_PlotBarsSpacing  #82 (line in Coconut source)

class _coconut_union_PlotBarsAlignment(_coconut.union_base):  #92 (line in Coconut source)
    """
    data PlotBarsAlignment = BarsLeft | BarsCentered | BarsRight
    -- which part of a group is at its value
    """  #96 (line in Coconut source)
    __slots__ = ()  #92 (line in Coconut source)
    if TYPE_CHECKING:  #92 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[BarsLeft], _coconut.typing.Type[BarsCentered], _coconut.typing.Type[BarsRight]], ...]]'  #92 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_PlotBarsAlignment]]'  #92 (line in Coconut source)
    else:  #92 (line in Coconut source)
        _coconut_union_variants = ('BarsLeft', 'BarsCentered', 'BarsRight')  #92 (line in Coconut source)
_coconut.class_named(_coconut_py_str('PlotBarsAlignment'))(_coconut_union_PlotBarsAlignment)  #92 (line in Coconut source)
class BarsLeft(_coconut_union_PlotBarsAlignment, _coconut.collections.namedtuple("BarsLeft", ()), _coconut.union_variant):  #97 (line in Coconut source)
    __slots__ = ()  #97 (line in Coconut source)
    _coconut_is_data = True  #97 (line in Coconut source)
    __match_args__ = ()  #97 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #97 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #97 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #97 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #97 (line in Coconut source)
    def __eq__(self, other):  #97 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #97 (line in Coconut source)
    def __hash__(self):  #97 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #97 (line in Coconut source)
    if not TYPE_CHECKING:  #97 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #97 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #97 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #97 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #97 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #97 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #97 (line in Coconut source)

class BarsCentered(_coconut_union_PlotBarsAlignment, _coconut.collections.namedtuple("BarsCentered", ()), _coconut.union_variant):  #98 (line in Coconut source)
    __slots__ = ()  #98 (line in Coconut source)
    _coconut_is_data = True  #98 (line in Coconut source)
    __match_args__ = ()  #98 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #98 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #98 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #98 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #98 (line in Coconut source)
    def __eq__(self, other):  #98 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #98 (line in Coconut source)
    def __hash__(self):  #98 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #98 (line in Coconut source)
    if not TYPE_CHECKING:  #98 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #98 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #98 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #98 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #98 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #98 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #98 (line in Coconut source)

class BarsRight(_coconut_union_PlotBarsAlignment, _coconut.collections.namedtuple("BarsRight", ()), _coconut.union_variant):  #99 (line in Coconut source)
    __slots__ = ()  #99 (line in Coconut source)
    _coconut_is_data = True  #99 (line in Coconut source)
    __match_args__ = ()  #99 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #99 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #99 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #99 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #99 (line in Coconut source)
    def __eq__(self, other):  #99 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #99 (line in Coconut source)
    def __hash__(self):  #99 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #99 (line in Coconut source)
    if not TYPE_CHECKING:  #99 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #99 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #99 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #99 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #99 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #99 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #99 (line in Coconut source)



if TYPE_CHECKING:  #92 (line in Coconut source)
    PlotBarsAlignment = BarsLeft | BarsCentered | BarsRight  #92 (line in Coconut source)
else:  #92 (line in Coconut source)
    _coconut_union_PlotBarsAlignment.__union_variants__ = (BarsLeft, BarsCentered, BarsRight)  #92 (line in Coconut source)
    _coconut_union_PlotBarsAlignment.__union__ = _coconut_union_PlotBarsAlignment  #92 (line in Coconut source)
    PlotBarsAlignment = _coconut_union_PlotBarsAlignment  #92 (line in Coconut source)

class _coconut_union_BarHorizAnchor(_coconut.union_base):  #102 (line in Coconut source)
    """
    data BarHorizAnchor = BHA_Left | BHA_Centre | BHA_Right
    """  #105 (line in Coconut source)
    __slots__ = ()  #102 (line in Coconut source)
    if TYPE_CHECKING:  #102 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[BHA_Left], _coconut.typing.Type[BHA_Centre], _coconut.typing.Type[BHA_Right]], ...]]'  #102 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_BarHorizAnchor]]'  #102 (line in Coconut source)
    else:  #102 (line in Coconut source)
        _coconut_union_variants = ('BHA_Left', 'BHA_Centre', 'BHA_Right')  #102 (line in Coconut source)
_coconut.class_named(_coconut_py_str('BarHorizAnchor'))(_coconut_union_BarHorizAnchor)  #102 (line in Coconut source)
class BHA_Left(_coconut_union_BarHorizAnchor, _coconut.collections.namedtuple("BHA_Left", ()), _coconut.union_variant):  #106 (line in Coconut source)
    __slots__ = ()  #106 (line in Coconut source)
    _coconut_is_data = True  #106 (line in Coconut source)
    __match_args__ = ()  #106 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #106 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #106 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #106 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #106 (line in Coconut source)
    def __eq__(self, other):  #106 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #106 (line in Coconut source)
    def __hash__(self):  #106 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #106 (line in Coconut source)
    if not TYPE_CHECKING:  #106 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #106 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #106 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #106 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #106 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #106 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #106 (line in Coconut source)

class BHA_Centre(_coconut_union_BarHorizAnchor, _coconut.collections.namedtuple("BHA_Centre", ()), _coconut.union_variant):  #107 (line in Coconut source)
    __slots__ = ()  #107 (line in Coconut source)
    _coconut_is_data = True  #107 (line in Coconut source)
    __match_args__ = ()  #107 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #107 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #107 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #107 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #107 (line in Coconut source)
    def __eq__(self, other):  #107 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #107 (line in Coconut source)
    def __hash__(self):  #107 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #107 (line in Coconut source)
    if not TYPE_CHECKING:  #107 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #107 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #107 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #107 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #107 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #107 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #107 (line in Coconut source)

class BHA_Right(_coconut_union_BarHorizAnchor, _coconut.collections.namedtuple("BHA_Right", ()), _coconut.union_variant):  #108 (line in Coconut source)
    __slots__ = ()  #108 (line in Coconut source)
    _coconut_is_data = True  #108 (line in Coconut source)
    __match_args__ = ()  #108 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #108 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #108 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #108 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #108 (line in Coconut source)
    def __eq__(self, other):  #108 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #108 (line in Coconut source)
    def __hash__(self):  #108 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #108 (line in Coconut source)
    if not TYPE_CHECKING:  #108 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #108 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #108 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #108 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #108 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #108 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #108 (line in Coconut source)



if TYPE_CHECKING:  #102 (line in Coconut source)
    BarHorizAnchor = BHA_Left | BHA_Centre | BHA_Right  #102 (line in Coconut source)
else:  #102 (line in Coconut source)
    _coconut_union_BarHorizAnchor.__union_variants__ = (BHA_Left, BHA_Centre, BHA_Right)  #102 (line in Coconut source)
    _coconut_union_BarHorizAnchor.__union__ = _coconut_union_BarHorizAnchor  #102 (line in Coconut source)
    BarHorizAnchor = _coconut_union_BarHorizAnchor  #102 (line in Coconut source)

class _coconut_union_BarVertAnchor(_coconut.union_base):  #111 (line in Coconut source)
    """
    data BarVertAnchor = BVA_Bottom | BVA_Centre | BVA_Top
    """  #114 (line in Coconut source)
    __slots__ = ()  #111 (line in Coconut source)
    if TYPE_CHECKING:  #111 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[BVA_Bottom], _coconut.typing.Type[BVA_Centre], _coconut.typing.Type[BVA_Top]], ...]]'  #111 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_BarVertAnchor]]'  #111 (line in Coconut source)
    else:  #111 (line in Coconut source)
        _coconut_union_variants = ('BVA_Bottom', 'BVA_Centre', 'BVA_Top')  #111 (line in Coconut source)
_coconut.class_named(_coconut_py_str('BarVertAnchor'))(_coconut_union_BarVertAnchor)  #111 (line in Coconut source)
class BVA_Bottom(_coconut_union_BarVertAnchor, _coconut.collections.namedtuple("BVA_Bottom", ()), _coconut.union_variant):  #115 (line in Coconut source)
    __slots__ = ()  #115 (line in Coconut source)
    _coconut_is_data = True  #115 (line in Coconut source)
    __match_args__ = ()  #115 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #115 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #115 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #115 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #115 (line in Coconut source)
    def __eq__(self, other):  #115 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #115 (line in Coconut source)
    def __hash__(self):  #115 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #115 (line in Coconut source)
    if not TYPE_CHECKING:  #115 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #115 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #115 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #115 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #115 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #115 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #115 (line in Coconut source)

class BVA_Centre(_coconut_union_BarVertAnchor, _coconut.collections.namedtuple("BVA_Centre", ()), _coconut.union_variant):  #116 (line in Coconut source)
    __slots__ = ()  #116 (line in Coconut source)
    _coconut_is_data = True  #116 (line in Coconut source)
    __match_args__ = ()  #116 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #116 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #116 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #116 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #116 (line in Coconut source)
    def __eq__(self, other):  #116 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #116 (line in Coconut source)
    def __hash__(self):  #116 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #116 (line in Coconut source)
    if not TYPE_CHECKING:  #116 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #116 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #116 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #116 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #116 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #116 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #116 (line in Coconut source)

class BVA_Top(_coconut_union_BarVertAnchor, _coconut.collections.namedtuple("BVA_Top", ()), _coconut.union_variant):  #117 (line in Coconut source)
    __slots__ = ()  #117 (line in Coconut source)
    _coconut_is_data = True  #117 (line in Coconut source)
    __match_args__ = ()  #117 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #117 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #117 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #117 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #117 (line in Coconut source)
    def __eq__(self, other):  #117 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #117 (line in Coconut source)
    def __hash__(self):  #117 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #117 (line in Coconut source)
    if not TYPE_CHECKING:  #117 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #117 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #117 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #117 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #117 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #117 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #117 (line in Coconut source)



if TYPE_CHECKING:  #111 (line in Coconut source)
    BarVertAnchor = BVA_Bottom | BVA_Centre | BVA_Top  #111 (line in Coconut source)
else:  #111 (line in Coconut source)
    _coconut_union_BarVertAnchor.__union_variants__ = (BVA_Bottom, BVA_Centre, BVA_Top)  #111 (line in Coconut source)
    _coconut_union_BarVertAnchor.__union__ = _coconut_union_BarVertAnchor  #111 (line in Coconut source)
    BarVertAnchor = _coconut_union_BarVertAnchor  #111 (line in Coconut source)

if TYPE_CHECKING:  #120 (line in Coconut source)
    ItemStyle = _coconut.TypeAliasType("ItemStyle", '(_coconut.typing.Tuple[FillStyle, Maybe[LineStyle]])')  # type: _coconut.typing.TypeAlias  #120 (line in Coconut source)
else:  #120 (line in Coconut source)
    ItemStyle = _coconut_type_alias('ItemStyle', '(_coconut.typing.Tuple[FillStyle, Maybe[LineStyle]])', _coconut.globals())  #120 (line in Coconut source)



def _item_style(color: AnyColour) -> ItemStyle:  #123 (line in Coconut source)
    return (solidFillStyle(color), Just(solidLine(1, white)))  #123 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_item_style)  #123 (line in Coconut source)


_coconut_typevar_X_0 = _coconut.typing.TypeVar("_coconut_typevar_X_0", infer_variance=True)  #126 (line in Coconut source)
_coconut_typevar_Y_0 = _coconut.typing.TypeVar("_coconut_typevar_Y_0", infer_variance=True)  #126 (line in Coconut source)
if TYPE_CHECKING:  #126 (line in Coconut source)
    class _coconut_data_fields_PlotBars(_coconut.typing.Tuple['_coconut.typing.Sequence[str]', '_coconut.typing.Sequence[(_coconut.typing.Tuple[_coconut_typevar_X_0, _coconut.typing.Sequence[(_coconut.typing.Union[_coconut_typevar_Y_0, (_coconut.typing.Tuple[_coconut_typevar_Y_0, str])])]])]', 'PlotBarsStyle', '_coconut.typing.Iterable[ItemStyle]', 'PlotBarsSpacing', 'PlotBarsAlignment', 'float', 'BarHorizAnchor', 'BarVertAnchor', 'HTextAnchor', 'VTextAnchor', 'float', 'FontStyle', 'Vector'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_X_0, _coconut_typevar_Y_0]):  #126 (line in Coconut source)
        __match_args__ = ('titles', 'values', 'style', 'item_styles', 'spacing', 'alignment', 'singleton_width', 'label_bar_hanchor', 'label_bar_vanchor', 'label_text_hanchor', 'label_text_vanchor', 'label_angle', 'label_style', 'label_offset')  #126 (line in Coconut source)
        def __new__(cls,  #126 (line in Coconut source)
            titles: '_coconut.typing.Sequence[str]',  #127 (line in Coconut source)
            values: '_coconut.typing.Sequence[(_coconut.typing.Tuple[_coconut_typevar_X_0, _coconut.typing.Sequence[(_coconut.typing.Union[_coconut_typevar_Y_0, (_coconut.typing.Tuple[_coconut_typevar_Y_0, str])])]])]',  #128 (line in Coconut source)
            style: 'PlotBarsStyle',  #129 (line in Coconut source)
            item_styles: '_coconut.typing.Iterable[ItemStyle]',  #130 (line in Coconut source)
            spacing: 'PlotBarsSpacing',  #131 (line in Coconut source)
            alignment: 'PlotBarsAlignment',  #132 (line in Coconut source)
            singleton_width: 'float',  #133 (line in Coconut source)
            label_bar_hanchor: 'BarHorizAnchor',  #134 (line in Coconut source)
            label_bar_vanchor: 'BarVertAnchor',  #135 (line in Coconut source)
            label_text_hanchor: 'HTextAnchor',  #136 (line in Coconut source)
            label_text_vanchor: 'VTextAnchor',  #137 (line in Coconut source)
            label_angle: 'float',  #138 (line in Coconut source)
            label_style: 'FontStyle',  #139 (line in Coconut source)
            label_offset: 'Vector'):  #140 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #126 (line in Coconut source)
        @_coconut.property  #126 (line in Coconut source)
        def titles(self) -> '_coconut.typing.Sequence[str]':  #126 (line in Coconut source)
            raise _coconut.NotImplementedError()  #126 (line in Coconut source)
        @_coconut.property  #126 (line in Coconut source)
        def values(self) -> '_coconut.typing.Sequence[(_coconut.typing.Tuple[_coconut_typevar_X_0, _coconut.typing.Sequence[(_coconut.typing.Union[_coconut_typevar_Y_0, (_coconut.typing.Tuple[_coconut_typevar_Y_0, str])])]])]':  #126 (line in Coconut source)
            raise _coconut.NotImplementedError()  #126 (line in Coconut source)
        @_coconut.property  #126 (line in Coconut source)
        def style(self) -> 'PlotBarsStyle':  #126 (line in Coconut source)
            raise _coconut.NotImplementedError()  #126 (line in Coconut source)
        @_coconut.property  #126 (line in Coconut source)
        def item_styles(self) -> '_coconut.typing.Iterable[ItemStyle]':  #126 (line in Coconut source)
            raise _coconut.NotImplementedError()  #126 (line in Coconut source)
        @_coconut.property  #126 (line in Coconut source)
        def spacing(self) -> 'PlotBarsSpacing':  #126 (line in Coconut source)
            raise _coconut.NotImplementedError()  #126 (line in Coconut source)
        @_coconut.property  #126 (line in Coconut source)
        def alignment(self) -> 'PlotBarsAlignment':  #126 (line in Coconut source)
            raise _coconut.NotImplementedError()  #126 (line in Coconut source)
        @_coconut.property  #126 (line in Coconut source)
        def singleton_width(self) -> 'float':  #126 (line in Coconut source)
            raise _coconut.NotImplementedError()  #126 (line in Coconut source)
        @_coconut.property  #126 (line in Coconut source)
        def label_bar_hanchor(self) -> 'BarHorizAnchor':  #126 (line in Coconut source)
            raise _coconut.NotImplementedError()  #126 (line in Coconut source)
        @_coconut.property  #126 (line in Coconut source)
        def label_bar_vanchor(self) -> 'BarVertAnchor':  #126 (line in Coconut source)
            raise _coconut.NotImplementedError()  #126 (line in Coconut source)
        @_coconut.property  #126 (line in Coconut source)
        def label_text_hanchor(self) -> 'HTextAnchor':  #126 (line in Coconut source)
            raise _coconut.NotImplementedError()  #126 (line in Coconut source)
        @_coconut.property  #126 (line in Coconut source)
        def label_text_vanchor(self) -> 'VTextAnchor':  #126 (line in Coconut source)
            raise _coconut.NotImplementedError()  #126 (line in Coconut source)
        @_coconut.property  #126 (line in Coconut source)
        def label_angle(self) -> 'float':  #126 (line in Coconut source)
            raise _coconut.NotImplementedError()  #126 (line in Coconut source)
        @_coconut.property  #126 (line in Coconut source)
        def label_style(self) -> 'FontStyle':  #126 (line in Coconut source)
            raise _coconut.NotImplementedError()  #126 (line in Coconut source)
        @_coconut.property  #126 (line in Coconut source)
        def label_offset(self) -> 'Vector':  #126 (line in Coconut source)
            raise _coconut.NotImplementedError()  #126 (line in Coconut source)
else:  #126 (line in Coconut source)
    class _coconut_data_fields_PlotBars(_coconut.typing.NamedTuple("PlotBars", [("titles", '_coconut.typing.Sequence[str]'), ("values", '_coconut.typing.Sequence[(_coconut.typing.Tuple[_coconut_typevar_X_0, _coconut.typing.Sequence[(_coconut.typing.Union[_coconut_typevar_Y_0, (_coconut.typing.Tuple[_coconut_typevar_Y_0, str])])]])]'), ("style", 'PlotBarsStyle'), ("item_styles", '_coconut.typing.Iterable[ItemStyle]'), ("spacing", 'PlotBarsSpacing'), ("alignment", 'PlotBarsAlignment'), ("singleton_width", 'float'), ("label_bar_hanchor", 'BarHorizAnchor'), ("label_bar_vanchor", 'BarVertAnchor'), ("label_text_hanchor", 'HTextAnchor'), ("label_text_vanchor", 'VTextAnchor'), ("label_angle", 'float'), ("label_style", 'FontStyle'), ("label_offset", 'Vector')]), _coconut.typing.Generic[_coconut_typevar_X_0, _coconut_typevar_Y_0]):  #126 (line in Coconut source)
        __slots__ = ()  #126 (line in Coconut source)
class PlotBars(_coconut_data_fields_PlotBars[_coconut_typevar_X_0, _coconut_typevar_Y_0], _coconut.typing.Generic[_coconut_typevar_X_0, _coconut_typevar_Y_0]):  #126 (line in Coconut source)
    """
    data PlotBars x y = PlotBars {_plot_bars_settings, _plot_bars_titles, _plot_bars_values_with_labels}
    -- groups of bars at some values, each of which is a number, or a number
    --  and its label. The settings are fields of this too; bars have white
    --  outlines, to keep them apart, and black ones in Haskell
    """  #147 (line in Coconut source)
    __slots__ = ()  #126 (line in Coconut source)
    _coconut_is_data = True  #126 (line in Coconut source)
    __match_args__ = ('titles', 'values', 'style', 'item_styles', 'spacing', 'alignment', 'singleton_width', 'label_bar_hanchor', 'label_bar_vanchor', 'label_text_hanchor', 'label_text_vanchor', 'label_angle', 'label_style', 'label_offset')  #126 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #126 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #126 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #126 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #126 (line in Coconut source)
    def __eq__(self, other):  #126 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #126 (line in Coconut source)
    def __hash__(self):  #126 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #126 (line in Coconut source)
    if not TYPE_CHECKING:  #126 (line in Coconut source)
        titles: _coconut.typing.Sequence[str]  #126 (line in Coconut source)
        values: _coconut.typing.Sequence[(_coconut.typing.Tuple[_coconut_typevar_X_0, _coconut.typing.Sequence[(_coconut.typing.Union[_coconut_typevar_Y_0, (_coconut.typing.Tuple[_coconut_typevar_Y_0, str])])]])]  #126 (line in Coconut source)
        style: PlotBarsStyle  #126 (line in Coconut source)
        item_styles: _coconut.typing.Iterable[ItemStyle]  #126 (line in Coconut source)
        spacing: PlotBarsSpacing  #126 (line in Coconut source)
        alignment: PlotBarsAlignment  #126 (line in Coconut source)
        singleton_width: float  #126 (line in Coconut source)
        label_bar_hanchor: BarHorizAnchor  #126 (line in Coconut source)
        label_bar_vanchor: BarVertAnchor  #126 (line in Coconut source)
        label_text_hanchor: HTextAnchor  #126 (line in Coconut source)
        label_text_vanchor: VTextAnchor  #126 (line in Coconut source)
        label_angle: float  #126 (line in Coconut source)
        label_style: FontStyle  #126 (line in Coconut source)
        label_offset: Vector  #126 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #126 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #126 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #126 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #126 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #126 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (titles, values, style, item_styles, spacing, alignment, singleton_width, label_bar_hanchor, label_bar_vanchor, label_text_hanchor, label_text_vanchor, label_angle, label_style, label_offset,) = _coconut.data_field_getters(14)  #126 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #126 (line in Coconut source)
    def __new__(cls,  #126 (line in Coconut source)
        titles: _coconut.typing.Sequence[str]=(),  #127 (line in Coconut source)
        values: _coconut.typing.Sequence[(_coconut.typing.Tuple[_coconut_typevar_X_0, _coconut.typing.Sequence[(_coconut.typing.Union[_coconut_typevar_Y_0, (_coconut.typing.Tuple[_coconut_typevar_Y_0, str])])]])]=(),  #128 (line in Coconut source)
        style: PlotBarsStyle=BarsClustered(),  #129 (line in Coconut source)
        item_styles: _coconut.typing.Iterable[ItemStyle]=cycle(map(_item_style, _coconut_iter_getitem(defaultColorSeq, _coconut.slice(None, 8)))),  #130 (line in Coconut source)
        spacing: PlotBarsSpacing=BarsFixGap(10, 2),  #131 (line in Coconut source)
        alignment: PlotBarsAlignment=BarsCentered(),  #132 (line in Coconut source)
        singleton_width: float=20.0,  #133 (line in Coconut source)
        label_bar_hanchor: BarHorizAnchor=BHA_Centre(),  #134 (line in Coconut source)
        label_bar_vanchor: BarVertAnchor=BVA_Top(),  #135 (line in Coconut source)
        label_text_hanchor: HTextAnchor=HTA_Centre(),  #136 (line in Coconut source)
        label_text_vanchor: VTextAnchor=VTA_Bottom(),  #137 (line in Coconut source)
        label_angle: float=0.0,  #138 (line in Coconut source)
        label_style: FontStyle=FontStyle(),  #139 (line in Coconut source)
        label_offset: Vector=Vector(0, 0)):  #140 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (titles, values, style, item_styles, spacing, alignment, singleton_width, label_bar_hanchor, label_bar_vanchor, label_text_hanchor, label_text_vanchor, label_angle, label_style, label_offset))  #126 (line in Coconut source)
    if not TYPE_CHECKING:  #126 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2], 3: __new__.__defaults__[3], 4: __new__.__defaults__[4], 5: __new__.__defaults__[5], 6: __new__.__defaults__[6], 7: __new__.__defaults__[7], 8: __new__.__defaults__[8], 9: __new__.__defaults__[9], 10: __new__.__defaults__[10], 11: __new__.__defaults__[11], 12: __new__.__defaults__[12], 13: __new__.__defaults__[13]}  #126 (line in Coconut source)
        _field_defaults = {"titles": __new__.__defaults__[0], "values": __new__.__defaults__[1], "style": __new__.__defaults__[2], "item_styles": __new__.__defaults__[3], "spacing": __new__.__defaults__[4], "alignment": __new__.__defaults__[5], "singleton_width": __new__.__defaults__[6], "label_bar_hanchor": __new__.__defaults__[7], "label_bar_vanchor": __new__.__defaults__[8], "label_text_hanchor": __new__.__defaults__[9], "label_text_vanchor": __new__.__defaults__[10], "label_angle": __new__.__defaults__[11], "label_style": __new__.__defaults__[12], "label_offset": __new__.__defaults__[13]}  #126 (line in Coconut source)

    @_coconut_tco  #148 (line in Coconut source)
    def __toPlot__(self) -> Plot[_coconut_typevar_X_0, _coconut_typevar_Y_0]:  #148 (line in Coconut source)
        return _coconut_tail_call_of(plotBars)(self)  #148 (line in Coconut source)


#: plot_bars_titles :: Lens' (PlotBars x y) [String]

    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('titles', 'values', 'style', 'item_styles', 'spacing', 'alignment', 'singleton_width', 'label_bar_hanchor', 'label_bar_vanchor', 'label_text_hanchor', 'label_text_vanchor', 'label_angle', 'label_style', 'label_offset'))  #148 (line in Coconut source)

plot_bars_titles: Lens = field("titles")  #152 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #152 (line in Coconut source)
#: plot_bars_style :: Lens' (PlotBars x y) PlotBarsStyle
plot_bars_style: Lens = field("style")  #154 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #154 (line in Coconut source)
#: plot_bars_item_styles :: Lens' (PlotBars x y) [(FillStyle, Maybe LineStyle)]
plot_bars_item_styles: Lens = field("item_styles")  #156 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #156 (line in Coconut source)
#: plot_bars_spacing :: Lens' (PlotBars x y) PlotBarsSpacing
plot_bars_spacing: Lens = field("spacing")  #158 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #158 (line in Coconut source)
#: plot_bars_alignment :: Lens' (PlotBars x y) PlotBarsAlignment
plot_bars_alignment: Lens = field("alignment")  #160 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #160 (line in Coconut source)
#: plot_bars_singleton_width :: Lens' (PlotBars x y) Double
#: -- how much room there is for a group if it's the only one
plot_bars_singleton_width: Lens = field("singleton_width")  #163 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #163 (line in Coconut source)
#: plot_bars_label_bar_hanchor :: Lens' (PlotBars x y) BarHorizAnchor
plot_bars_label_bar_hanchor: Lens = field("label_bar_hanchor")  #165 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #165 (line in Coconut source)
#: plot_bars_label_bar_vanchor :: Lens' (PlotBars x y) BarVertAnchor
plot_bars_label_bar_vanchor: Lens = field("label_bar_vanchor")  #167 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #167 (line in Coconut source)
#: plot_bars_label_text_hanchor :: Lens' (PlotBars x y) HTextAnchor
plot_bars_label_text_hanchor: Lens = field("label_text_hanchor")  #169 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #169 (line in Coconut source)
#: plot_bars_label_text_vanchor :: Lens' (PlotBars x y) VTextAnchor
plot_bars_label_text_vanchor: Lens = field("label_text_vanchor")  #171 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #171 (line in Coconut source)
#: plot_bars_label_angle :: Lens' (PlotBars x y) Double
plot_bars_label_angle: Lens = field("label_angle")  #173 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #173 (line in Coconut source)
#: plot_bars_label_style :: Lens' (PlotBars x y) FontStyle
plot_bars_label_style: Lens = field("label_style")  #175 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #175 (line in Coconut source)
#: plot_bars_label_offset :: Lens' (PlotBars x y) Vector
plot_bars_label_offset: Lens = field("label_offset")  #177 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #177 (line in Coconut source)


if TYPE_CHECKING:  #180 (line in Coconut source)
    def _with_label(value: T.Any) -> (_coconut.typing.Tuple[T.Any, str]):  #180 (line in Coconut source)

        _coconut_case_item_0 = value  #182 (line in Coconut source)
        if _coconut.bool():  #182 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_0, (_coconut.str, _coconut.bytes))  #182 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_0) == 2  #182 (line in Coconut source)
            _coconut_case_item_1 = _coconut_case_item_0[1]  # pyright: ignore[reportGeneralTypeIssues]  #182 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_1, str)  #182 (line in Coconut source)
            _coconut_case_value_0 = _coconut_case_item_0[0]  # pyright: ignore[reportGeneralTypeIssues]  #182 (line in Coconut source)
            label = _coconut_case_item_1  #182 (line in Coconut source)
            if type(_coconut_case_value_0) is not str:  #182 (line in Coconut source)
                return (_coconut_case_value_0, label)  #182 (line in Coconut source)
        _coconut_case_value_1 = _coconut_sentinel  #183 (line in Coconut source)
        return (_coconut_case_value_1, "")  #183 (line in Coconut source)


else:  #180 (line in Coconut source)
    @_coconut_match_params('0 value', {"value": 'T.Any', "return": '(_coconut.typing.Tuple[T.Any, str])'})  #180 (line in Coconut source)
    def _with_label(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #180 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #180 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #180 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #180 (line in Coconut source)
        if not _coconut_match_check_0:  #182 (line in Coconut source)
            if _coconut_match_args_len == 1:  #182 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #182 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_0) == 2):  #182 (line in Coconut source)
                    _coconut_match_set_name_value = _coconut_match_temp_0[0]  #182 (line in Coconut source)
                    _coconut_match_set_name_label = _coconut_match_temp_0[1]  #182 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_temp_0[1]  #182 (line in Coconut source)
                    if (_coconut.isinstance(_coconut_match_temp_1, str)) and ((str is _coconut.str or _coconut_match_fields(_coconut_match_temp_1, str, 'str', 0) is not None)):  #182 (line in Coconut source)
                        if not _coconut_match_kwargs:  #182 (line in Coconut source)
                            _coconut_match_check_0 = True  #182 (line in Coconut source)
            if _coconut_match_check_0:  #182 (line in Coconut source)
                value = _coconut_match_set_name_value  #182 (line in Coconut source)
                label = _coconut_match_set_name_label  #182 (line in Coconut source)
                if type(value) is not str:  #182 (line in Coconut source)
                    if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #182 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _with_label:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #182 (line in Coconut source)

                    return (value, label)  #182 (line in Coconut source)
                else:  #182 (line in Coconut source)
                    _coconut_match_check_0 = False  #182 (line in Coconut source)

        if not _coconut_match_check_0:  #183 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("value" in _coconut_match_kwargs)):  #183 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("value")  #183 (line in Coconut source)
                _coconut_match_set_name_value = _coconut_match_temp_2  #183 (line in Coconut source)
                if not _coconut_match_kwargs:  #183 (line in Coconut source)
                    _coconut_match_check_0 = True  #183 (line in Coconut source)
            if _coconut_match_check_0:  #183 (line in Coconut source)
                value = _coconut_match_set_name_value  #183 (line in Coconut source)

                return (value, "")  #183 (line in Coconut source)



        if _coconut_match_check_0 is False:  #180 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _with_label:', _coconut_match_args, _coconut_match_kwargs)  #180 (line in Coconut source)




if TYPE_CHECKING:  #186 (line in Coconut source)
    _Group = _coconut.TypeAliasType("_Group", '(_coconut.typing.Tuple[T.Any, _coconut.typing.Sequence[(_coconut.typing.Tuple[T.Any, str])]])')  # type: _coconut.typing.TypeAlias  #186 (line in Coconut source)
else:  #186 (line in Coconut source)
    _Group = _coconut_type_alias('_Group', '(_coconut.typing.Tuple[T.Any, _coconut.typing.Sequence[(_coconut.typing.Tuple[T.Any, str])]])', _coconut.globals())  #186 (line in Coconut source)



def _groups(p: PlotBars) -> _coconut.typing.Sequence[_Group]:  #189 (line in Coconut source)
    return [(k, [_with_label(v) for v in vs]) for k, vs in p.values]  #189 (line in Coconut source)


#: plot_bars_values_with_labels :: Lens' (PlotBars x y) [(x, [(y, String)])]
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_groups)  #189 (line in Coconut source)


plot_bars_values_with_labels: Lens = lens(_groups, lambda p, values: p._replace(values=values))  #193 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #193 (line in Coconut source)

#: plot_bars_values :: Lens' (PlotBars x y) [(x, [y])]
plot_bars_values: Lens = lens(  #196 (line in Coconut source)
    lambda p: [(k, [v for v, _ in vs]) for k, vs in _groups(p)], lambda p, values: p._replace(values=values))  #197 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #196 (line in Coconut source)


def addLabels(values: _coconut.typing.Sequence[(_coconut.typing.Tuple[T.Any, _coconut.typing.Sequence[T.Any]])]) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[T.Any, _coconut.typing.Sequence[(_coconut.typing.Tuple[T.Any, str])]])]:  #201 (line in Coconut source)
    """
    addLabels :: Show y => [(x, [y])] -> [(x, [(y, String)])]
    """  #204 (line in Coconut source)
    return [(k, [(v, show(v)) for v in vs]) for k, vs in values]  #205 (line in Coconut source)


# Plots:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(addLabels)  #201 (line in Coconut source)


_coconut_typevar_X_1 = _coconut.typing.TypeVar("_coconut_typevar_X_1", infer_variance=True)  #211 (line in Coconut source)
_coconut_typevar_Y_1 = _coconut.typing.TypeVar("_coconut_typevar_Y_1", infer_variance=True)  #211 (line in Coconut source)

@_coconut_tco  #211 (line in Coconut source)
def plotBars(p: PlotBars[_coconut_typevar_X_1, _coconut_typevar_Y_1]) -> Plot[_coconut_typevar_X_1, _coconut_typevar_Y_1]:  #211 (line in Coconut source)
    """
    plotBars :: BarsPlotValue y => PlotBars x y -> Plot x y
    """  #214 (line in Coconut source)

    @_coconut_tco  #216 (line in Coconut source)
    def rect(place: PointMapFn, offset: float, size: float, k: T.Any, v0: T.Any, v1: T.Any) -> Rect:  #216 (line in Coconut source)
        end = mapXY(place, k, v1)  #217 (line in Coconut source)
        return _coconut_tail_call_of(Rect)(Point(end.x + offset, mapXY(place, k, v0).y), Point(end.x + offset + size, end.y))  #218 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(rect, None, lambda: {"PointMapFn": lambda: PointMapFn, "float": lambda: float, "T": lambda: T, "Rect": lambda: Rect})  #216 (line in Coconut source)


    keys, values = _points(p)  #220 (line in Coconut source)
    return _coconut_tail_call_of(_plot)(p, rect, lambda place, k, v: mapXY(place, k, v).x, (keys, values))  #221 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(plotBars)  #211 (line in Coconut source)


_coconut_typevar_X_2 = _coconut.typing.TypeVar("_coconut_typevar_X_2", infer_variance=True)  #224 (line in Coconut source)
_coconut_typevar_Y_2 = _coconut.typing.TypeVar("_coconut_typevar_Y_2", infer_variance=True)  #224 (line in Coconut source)

@_coconut_tco  #224 (line in Coconut source)
def plotHBars(p: PlotBars[_coconut_typevar_Y_2, _coconut_typevar_X_2]) -> Plot[_coconut_typevar_X_2, _coconut_typevar_Y_2]:  #224 (line in Coconut source)
    """
    plotHBars :: BarsPlotValue x => PlotBars y x -> Plot x y
    """  #227 (line in Coconut source)

    @_coconut_tco  #229 (line in Coconut source)
    def rect(place: PointMapFn, offset: float, size: float, k: T.Any, v0: T.Any, v1: T.Any) -> Rect:  #229 (line in Coconut source)
        end = mapXY(place, v1, k)  #230 (line in Coconut source)
        return _coconut_tail_call_of(Rect)(Point(mapXY(place, v0, k).x, end.y + offset), Point(end.x, end.y + offset + size))  #231 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(rect, None, lambda: {"PointMapFn": lambda: PointMapFn, "float": lambda: float, "T": lambda: T, "Rect": lambda: Rect})  #229 (line in Coconut source)


    keys, values = _points(p)  #233 (line in Coconut source)
    return _coconut_tail_call_of(_plot)(p, rect, lambda place, k, v: mapXY(place, v, k).y, (values, keys))  #234 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(plotHBars)  #224 (line in Coconut source)


if TYPE_CHECKING:  #237 (line in Coconut source)
    _RectOf = _coconut.TypeAliasType("_RectOf", '_coconut.typing.Callable[[PointMapFn, float, float, T.Any, T.Any, T.Any], Rect]')  # type: _coconut.typing.TypeAlias  #237 (line in Coconut source)
else:  #237 (line in Coconut source)
    _RectOf = _coconut_type_alias('_RectOf', '_coconut.typing.Callable[[PointMapFn, float, float, T.Any, T.Any, T.Any], Rect]', _coconut.globals())  #237 (line in Coconut source)

if TYPE_CHECKING:  #238 (line in Coconut source)
    _PlaceOf = _coconut.TypeAliasType("_PlaceOf", '_coconut.typing.Callable[[PointMapFn, T.Any, T.Any], float]')  # type: _coconut.typing.TypeAlias  #238 (line in Coconut source)
else:  #238 (line in Coconut source)
    _PlaceOf = _coconut_type_alias('_PlaceOf', '_coconut.typing.Callable[[PointMapFn, T.Any, T.Any], float]', _coconut.globals())  #238 (line in Coconut source)



@_coconut_tco  #241 (line in Coconut source)
def _plot(p: PlotBars, rect: _RectOf, key_at: _PlaceOf, points: (_coconut.typing.Tuple[_coconut.typing.Sequence[T.Any], _coconut.typing.Sequence[T.Any]])) -> Plot[T.Any, T.Any]:  #241 (line in Coconut source)
    return _coconut_tail_call_of(Plot)(  #242 (line in Coconut source)
        lambda place: _render(p, _coconut_partial(rect, place), _coconut_partial(key_at, place)),  #243 (line in Coconut source)
        [(title, _coconut_partial(_in_legend, fill)) for title, (fill, _) in zip(p.titles, p.item_styles)],  #244 (line in Coconut source)
        points)  #245 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_plot)  #241 (line in Coconut source)


@_coconut_tco  #249 (line in Coconut source)
def _in_legend(fill: FillStyle, r: Rect) -> BackendProgram[Unit]:  #249 (line in Coconut source)
    return _coconut_tail_call_of(withFillStyle)(fill, fillPath(rectPath(r)))  #249 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_in_legend)  #249 (line in Coconut source)


def _stack(vs: _coconut.typing.Sequence[(_coconut.typing.Tuple[T.Any, str])]) -> _coconut.typing.Sequence[T.Any]:  #252 (line in Coconut source)
    return list(scan((_coconut.operator.add), (v for v, _ in vs)))  #252 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_stack)  #252 (line in Coconut source)


def _starts(p: PlotBars) -> _coconut.typing.Sequence[T.Any]:  #255 (line in Coconut source)
    """The values that decide where bars start."""  #256 (line in Coconut source)
    return [  #257 (line in Coconut source)
        v for _, vs in _groups(p)  #258 (line in Coconut source)
        for v in (  #259 (line in Coconut source)
            _coconut_iter_getitem(((filter)(lambda v: not barsIsNull(v), _stack(vs))), (_coconut.slice(None, 1))) if p.style == BarsStacked() else (v for v, _ in vs))]  #260 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_starts)  #255 (line in Coconut source)


def _points(p: PlotBars) -> (_coconut.typing.Tuple[_coconut.typing.Sequence[T.Any], _coconut.typing.Sequence[T.Any]]):  #265 (line in Coconut source)
    return (  #266 (line in Coconut source)
        [k for k, _ in p.values],  #267 (line in Coconut source)
        [barsReference(_starts(p)),] + [  #268 (line in Coconut source)
            v for _, vs in _groups(p) for v in (_stack(vs) if p.style == BarsStacked() else [v for v, _ in vs])])  #269 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_points)  #265 (line in Coconut source)


class _Bar(_coconut.typing.NamedTuple("_Bar", [("start", 'T.Any'), ("end", 'T.Any'), ("offset", 'float'), ("label", 'str'), ("style", 'ItemStyle')])):  #274 (line in Coconut source)
    """One bar of a group, and where it goes beside the group's key."""  #275 (line in Coconut source)


    __slots__ = ()  #274 (line in Coconut source)
    _coconut_is_data = True  #274 (line in Coconut source)
    __match_args__ = ('start', 'end', 'offset', 'label', 'style')  #274 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #274 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #274 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #274 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #274 (line in Coconut source)
    def __eq__(self, other):  #274 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #274 (line in Coconut source)
    def __hash__(self):  #274 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #274 (line in Coconut source)
    if not TYPE_CHECKING:  #274 (line in Coconut source)
        start: T.Any  #274 (line in Coconut source)
        end: T.Any  #274 (line in Coconut source)
        offset: float  #274 (line in Coconut source)
        label: str  #274 (line in Coconut source)
        style: ItemStyle  #274 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #274 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #274 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #274 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #274 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #274 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (start, end, offset, label, style,) = _coconut.data_field_getters(5)  #274 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #274 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('start', 'end', 'offset', 'label', 'style'))  #274 (line in Coconut source)

def _bars(p: PlotBars, reference: T.Any, size: float, widest: int, vs: _coconut.typing.Sequence[(_coconut.typing.Tuple[T.Any, str])]) -> _coconut.typing.Sequence[_Bar]:  #278 (line in Coconut source)
    """The bars that are drawn of one group."""  #279 (line in Coconut source)
    slots = 1 if p.style == BarsStacked() else widest  #280 (line in Coconut source)
    _coconut_case_match_to_0 = p.alignment  #281 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #282 (line in Coconut source)
    if TYPE_CHECKING:  #282 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #282 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, BarsLeft):  #282 (line in Coconut source)
        _coconut_match_temp_3 = _coconut_case_match_to_0 if _coconut_type(_coconut_case_match_to_0) is BarsLeft and _coconut.len(_coconut_case_match_to_0) == 0 else _coconut_match_data_fields(_coconut_case_match_to_0, BarsLeft, 'BarsLeft', 0)  #282 (line in Coconut source)
        if _coconut_match_temp_3 is not None:  #282 (line in Coconut source)
            _coconut_case_match_check_0 = True  #282 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #282 (line in Coconut source)
        if TYPE_CHECKING:  #282 (line in Coconut source)
            try: assert _coconut.isinstance(p.alignment, BarsLeft)  #282 (line in Coconut source)
            finally: pass  #282 (line in Coconut source)
        first = 0.0  #282 (line in Coconut source)
    else:  #283 (line in Coconut source)
        if TYPE_CHECKING:  #283 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #283 (line in Coconut source)
            try: assert not _coconut.isinstance(p.alignment, BarsLeft)  #283 (line in Coconut source)
            finally: pass  #283 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, BarsRight):  #283 (line in Coconut source)
            _coconut_match_temp_4 = _coconut_case_match_to_0 if _coconut_type(_coconut_case_match_to_0) is BarsRight and _coconut.len(_coconut_case_match_to_0) == 0 else _coconut_match_data_fields(_coconut_case_match_to_0, BarsRight, 'BarsRight', 0)  #283 (line in Coconut source)
            if _coconut_match_temp_4 is not None:  #283 (line in Coconut source)
                _coconut_case_match_check_0 = True  #283 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #283 (line in Coconut source)
            if TYPE_CHECKING:  #283 (line in Coconut source)
                try: assert _coconut.isinstance(p.alignment, BarsRight)  #283 (line in Coconut source)
                finally: pass  #283 (line in Coconut source)
            first = -slots * size  #283 (line in Coconut source)
        else:  #284 (line in Coconut source)
            if TYPE_CHECKING:  #284 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #284 (line in Coconut source)
                try: assert not _coconut.isinstance(p.alignment, BarsRight)  #284 (line in Coconut source)
                finally: pass  #284 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, BarsCentered):  #284 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_case_match_to_0 if _coconut_type(_coconut_case_match_to_0) is BarsCentered and _coconut.len(_coconut_case_match_to_0) == 0 else _coconut_match_data_fields(_coconut_case_match_to_0, BarsCentered, 'BarsCentered', 0)  #284 (line in Coconut source)
                if _coconut_match_temp_5 is not None:  #284 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #284 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #284 (line in Coconut source)
                if TYPE_CHECKING:  #284 (line in Coconut source)
                    try: assert _coconut.isinstance(p.alignment, BarsCentered)  #284 (line in Coconut source)
                    finally: pass  #284 (line in Coconut source)
                first = -slots * size / 2  #284 (line in Coconut source)
            else:  #281 (line in Coconut source)
                if TYPE_CHECKING:  #281 (line in Coconut source)
                    _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #281 (line in Coconut source)
                    if _coconut.isinstance(_coconut_case_match_to_0, BarsLeft) or _coconut.isinstance(_coconut_case_match_to_0, BarsRight) or _coconut.isinstance(_coconut_case_match_to_0, BarsCentered):  #281 (line in Coconut source)
                        _coconut.match_already_handled()  #281 (line in Coconut source)
                    else:  #281 (line in Coconut source)
                        _coconut.match_must_be_total(_coconut_case_match_to_0)  #281 (line in Coconut source)
                        _coconut.match_unhandled(_coconut_case_match_to_0)  #281 (line in Coconut source)

                if _coconut_case_match_check_0 is False:  #281 (line in Coconut source)
                    raise _coconut_MatchError('first = match p.alignment:', _coconut_case_match_to_0)  #281 (line in Coconut source)

    stacked = [reference if barsIsNull(v) else v for v in _stack(vs)]  #285 (line in Coconut source)
    ends = [(start, end) for start, end in zip([reference, *stacked], stacked)] if p.style == BarsStacked() else [  #286 (line in Coconut source)
        (reference, v) for v, _ in vs]  #287 (line in Coconut source)
    return [  #289 (line in Coconut source)
        _Bar(start, end, first + (0 if p.style == BarsStacked() else i * size), text, style)  #290 (line in Coconut source)
        for i, ((start, end), (_, text), style) in enumerate(zip(ends, vs, p.item_styles))  #291 (line in Coconut source)
        if (start < end if p.style == BarsStacked() else not barsIsNull(end))]  #292 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_bars)  #278 (line in Coconut source)


@do  #296 (line in Coconut source)
async def _render(  #297 (line in Coconut source)
    p: PlotBars, rect: _coconut.typing.Callable[[float, float, T.Any, T.Any, T.Any], Rect], key_at: _coconut.typing.Callable[[T.Any, T.Any], float]  #298 (line in Coconut source)
    ) -> BackendProgram[Unit]:  #299 (line in Coconut source)
    groups = _groups(p)  #300 (line in Coconut source)
    reference = barsReference(_starts(p))  #301 (line in Coconut source)
    widest = max((len(vs) for _, vs in groups), default=0)  #302 (line in Coconut source)
    places = sorted({key_at(k, reference) for k, _ in groups})  #303 (line in Coconut source)
    room = min((b - a for a, b in zip(places, places[1:])), default=p.singleton_width)  #304 (line in Coconut source)
    _coconut_case_match_to_1 = p.spacing  #305 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #306 (line in Coconut source)
    if TYPE_CHECKING:  #306 (line in Coconut source)
        _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #306 (line in Coconut source)
        _coconut_match_set_name_width = _coconut_sentinel  #306 (line in Coconut source)
        width = _coconut_sentinel  #306 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_1, BarsFixWidth):  #306 (line in Coconut source)
        _coconut_match_temp_6 = _coconut_case_match_to_1 if _coconut_type(_coconut_case_match_to_1) is BarsFixWidth and _coconut.len(_coconut_case_match_to_1) == 1 else _coconut_match_data_fields(_coconut_case_match_to_1, BarsFixWidth, 'BarsFixWidth', 1)  #306 (line in Coconut source)
        if _coconut_match_temp_6 is not None:  #306 (line in Coconut source)
            _coconut_match_set_name_width = _coconut_match_temp_6[0]  #306 (line in Coconut source)
            _coconut_case_match_check_1 = True  #306 (line in Coconut source)
    if _coconut_case_match_check_1:  #306 (line in Coconut source)
        width = _coconut_match_set_name_width  #306 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #306 (line in Coconut source)
        if TYPE_CHECKING:  #306 (line in Coconut source)
            try: assert _coconut.isinstance(p.spacing, BarsFixWidth)  #306 (line in Coconut source)
            finally: pass  #306 (line in Coconut source)
        size = width  #306 (line in Coconut source)
    else:  #307 (line in Coconut source)
        if TYPE_CHECKING:  #307 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #307 (line in Coconut source)
            try: assert not _coconut.isinstance(p.spacing, BarsFixWidth)  #307 (line in Coconut source)
            finally: pass  #307 (line in Coconut source)
            _coconut_match_set_name_gap = _coconut_sentinel  #307 (line in Coconut source)
            _coconut_match_set_name_least = _coconut_sentinel  #307 (line in Coconut source)
            gap = _coconut_sentinel  #307 (line in Coconut source)
            least = _coconut_sentinel  #307 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, BarsFixGap):  #307 (line in Coconut source)
            _coconut_match_temp_7 = _coconut_case_match_to_1 if _coconut_type(_coconut_case_match_to_1) is BarsFixGap and _coconut.len(_coconut_case_match_to_1) == 2 else _coconut_match_data_fields(_coconut_case_match_to_1, BarsFixGap, 'BarsFixGap', 2)  #307 (line in Coconut source)
            if _coconut_match_temp_7 is not None:  #307 (line in Coconut source)
                _coconut_match_set_name_gap = _coconut_match_temp_7[0]  #307 (line in Coconut source)
                _coconut_match_set_name_least = _coconut_match_temp_7[1]  #307 (line in Coconut source)
                _coconut_case_match_check_1 = True  #307 (line in Coconut source)
        if _coconut_case_match_check_1:  #307 (line in Coconut source)
            gap = _coconut_match_set_name_gap  #307 (line in Coconut source)
            least = _coconut_match_set_name_least  #307 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #307 (line in Coconut source)
            if TYPE_CHECKING:  #307 (line in Coconut source)
                try: assert _coconut.isinstance(p.spacing, BarsFixGap)  #307 (line in Coconut source)
                finally: pass  #307 (line in Coconut source)
            size = max(room - gap, least) / (widest if p.style == BarsClustered() and widest else 1)  #307 (line in Coconut source)
        else:  #305 (line in Coconut source)
            if TYPE_CHECKING:  #305 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #305 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_1, BarsFixWidth) or _coconut.isinstance(_coconut_case_match_to_1, BarsFixGap):  #305 (line in Coconut source)
                    _coconut.match_already_handled()  #305 (line in Coconut source)
                else:  #305 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_case_match_to_1)  #305 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_case_match_to_1)  #305 (line in Coconut source)

            if _coconut_case_match_check_1 is False:  #305 (line in Coconut source)
                raise _coconut_MatchError('size = match p.spacing:', _coconut_case_match_to_1)  #305 (line in Coconut source)

    drawn = [(k, bar) for k, vs in groups for bar in _bars(p, reference, size, widest, vs)]  #308 (line in Coconut source)
    boxes = [(rect(bar.offset, size, k, bar.start, bar.end), bar) for k, bar in drawn]  #309 (line in Coconut source)
    if TYPE_CHECKING:  #310 (line in Coconut source)
        _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([(withFillStyle(bar.style[0], alignFillPath(rectPath(r)).__bind__(fillPath))) for [r, bar] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #311 (line in Coconut source)
    else:  #310 (line in Coconut source)
        @_coconut_tco  #310 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #310 (line in Coconut source)
        def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #310 (line in Coconut source)
            _coconut_match_check_1 = False  #310 (line in Coconut source)
            if TYPE_CHECKING:  #310 (line in Coconut source)
                _coconut_match_set_name_r = _coconut_sentinel  #310 (line in Coconut source)
                _coconut_match_set_name_bar = _coconut_sentinel  #310 (line in Coconut source)
                r = _coconut_sentinel  #310 (line in Coconut source)
                bar = _coconut_sentinel  #310 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #311 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #310 (line in Coconut source)
            if _coconut_match_args_len == 1:  #310 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0]  #310 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_8, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_8, _coconut.list) or _coconut.isinstance(_coconut_match_temp_8, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_8) == 2):  #310 (line in Coconut source)
                    _coconut_match_set_name_r = _coconut_match_temp_8[0]  #310 (line in Coconut source)
                    _coconut_match_set_name_bar = _coconut_match_temp_8[1]  #310 (line in Coconut source)
                    if not _coconut_match_kwargs:  #310 (line in Coconut source)
                        _coconut_match_check_1 = True  #310 (line in Coconut source)
            if _coconut_match_check_1:  #310 (line in Coconut source)
                r = _coconut_match_set_name_r  #310 (line in Coconut source)
                bar = _coconut_match_set_name_bar  #310 (line in Coconut source)
            if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_8, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_8, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_8, _coconut.str_like_types)):  #310 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'(def ((r, bar)) => withFillStyle(bar.style[0], alignFillPath(rectPath(r)).__bind__(fillPath))), boxes\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #310 (line in Coconut source)
            if _coconut_match_check_1 is False:  #310 (line in Coconut source)
                raise _coconut_FunctionMatchError('(def ((r, bar)) => withFillStyle(bar.style[0], alignFillPath(rectPath(r)).__bind__(fillPath))), boxes', _coconut_match_args, _coconut_match_kwargs)  #310 (line in Coconut source)
            return _coconut_tail_call_of(withFillStyle)(bar.style[0], alignFillPath(rectPath(r)).__bind__(fillPath))  #311 (line in Coconut source)

    await mapM_(  #310 (line in Coconut source)
        (((lambda _coconut_lambda_arg_0: ([(withFillStyle(bar.style[0], alignFillPath(rectPath(r)).__bind__(fillPath))) for [r, bar] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0)), boxes)  #311 (line in Coconut source)
    if TYPE_CHECKING:  #313 (line in Coconut source)
        _coconut_lambda_1 = (lambda _coconut_lambda_arg_0: ([(_outlined(bar.style[1], r)) for [r, bar] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #313 (line in Coconut source)
    else:  #313 (line in Coconut source)
        @_coconut_tco  #313 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #313 (line in Coconut source)
        def _coconut_lambda_1(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #313 (line in Coconut source)
            _coconut_match_check_2 = False  #313 (line in Coconut source)
            if TYPE_CHECKING:  #313 (line in Coconut source)
                _coconut_match_set_name_r = _coconut_sentinel  #313 (line in Coconut source)
                _coconut_match_set_name_bar = _coconut_sentinel  #313 (line in Coconut source)
                r = _coconut_sentinel  #313 (line in Coconut source)
                bar = _coconut_sentinel  #313 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #313 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #313 (line in Coconut source)
            if _coconut_match_args_len == 1:  #313 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[0]  #313 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_9, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_9, _coconut.list) or _coconut.isinstance(_coconut_match_temp_9, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_9) == 2):  #313 (line in Coconut source)
                    _coconut_match_set_name_r = _coconut_match_temp_9[0]  #313 (line in Coconut source)
                    _coconut_match_set_name_bar = _coconut_match_temp_9[1]  #313 (line in Coconut source)
                    if not _coconut_match_kwargs:  #313 (line in Coconut source)
                        _coconut_match_check_2 = True  #313 (line in Coconut source)
            if _coconut_match_check_2:  #313 (line in Coconut source)
                r = _coconut_match_set_name_r  #313 (line in Coconut source)
                bar = _coconut_match_set_name_bar  #313 (line in Coconut source)
            if _coconut_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_9, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_9, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_9, _coconut.str_like_types)):  #313 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'await mapM_((def ((r, bar)) => _outlined(bar.style[1], r)), boxes)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #313 (line in Coconut source)
            if _coconut_match_check_2 is False:  #313 (line in Coconut source)
                raise _coconut_FunctionMatchError('await mapM_((def ((r, bar)) => _outlined(bar.style[1], r)), boxes)', _coconut_match_args, _coconut_match_kwargs)  #313 (line in Coconut source)
            return _coconut_tail_call_of(_outlined)(bar.style[1], r)  #313 (line in Coconut source)

    await mapM_((((lambda _coconut_lambda_arg_0: ([(_outlined(bar.style[1], r)) for [r, bar] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_1)), boxes)  #313 (line in Coconut source)
    if TYPE_CHECKING:  #314 (line in Coconut source)
        _coconut_lambda_2 = (lambda _coconut_lambda_arg_0: ([(drawTextR(  #315 (line in Coconut source)
                p.label_text_hanchor,  #316 (line in Coconut source)
                p.label_text_vanchor,  #317 (line in Coconut source)
                p.label_angle,  #318 (line in Coconut source)
                pvadd(_corner(p.label_bar_hanchor, p.label_bar_vanchor, r), p.label_offset),  #319 (line in Coconut source)
                bar.label)) for [r, bar] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #320 (line in Coconut source)
    else:  #314 (line in Coconut source)
        @_coconut_tco  #314 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #314 (line in Coconut source)
        def _coconut_lambda_2(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #314 (line in Coconut source)
            _coconut_match_check_3 = False  #314 (line in Coconut source)
            if TYPE_CHECKING:  #314 (line in Coconut source)
                _coconut_match_set_name_r = _coconut_sentinel  #314 (line in Coconut source)
                _coconut_match_set_name_bar = _coconut_sentinel  #314 (line in Coconut source)
                r = _coconut_sentinel  #314 (line in Coconut source)
                bar = _coconut_sentinel  #314 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #315 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #314 (line in Coconut source)
            if _coconut_match_args_len == 1:  #314 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[0]  #314 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_10, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_10, _coconut.list) or _coconut.isinstance(_coconut_match_temp_10, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_10) == 2):  #314 (line in Coconut source)
                    _coconut_match_set_name_r = _coconut_match_temp_10[0]  #314 (line in Coconut source)
                    _coconut_match_set_name_bar = _coconut_match_temp_10[1]  #314 (line in Coconut source)
                    if not _coconut_match_kwargs:  #314 (line in Coconut source)
                        _coconut_match_check_3 = True  #314 (line in Coconut source)
            if _coconut_match_check_3:  #314 (line in Coconut source)
                r = _coconut_match_set_name_r  #314 (line in Coconut source)
                bar = _coconut_match_set_name_bar  #314 (line in Coconut source)
            if _coconut_match_check_3 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_10, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_10, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_10, _coconut.str_like_types)):  #314 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'(def ((r, bar)) => drawTextR(\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #314 (line in Coconut source)
            if _coconut_match_check_3 is False:  #314 (line in Coconut source)
                raise _coconut_FunctionMatchError('(def ((r, bar)) => drawTextR(', _coconut_match_args, _coconut_match_kwargs)  #314 (line in Coconut source)
            return _coconut_tail_call_of(drawTextR)(  #315 (line in Coconut source)
                    p.label_text_hanchor,  #316 (line in Coconut source)
                    p.label_text_vanchor,  #317 (line in Coconut source)
                    p.label_angle,  #318 (line in Coconut source)
                    pvadd(_corner(p.label_bar_hanchor, p.label_bar_vanchor, r), p.label_offset),  #319 (line in Coconut source)
                    bar.label)  #320 (line in Coconut source)

    return withFontStyle(p.label_style, mapM_(  #314 (line in Coconut source)
        (((lambda _coconut_lambda_arg_0: ([(drawTextR(  #315 (line in Coconut source)
            p.label_text_hanchor,  #316 (line in Coconut source)
            p.label_text_vanchor,  #317 (line in Coconut source)
            p.label_angle,  #318 (line in Coconut source)
            pvadd(_corner(p.label_bar_hanchor, p.label_bar_vanchor, r), p.label_offset),  #319 (line in Coconut source)
            bar.label)) for  #320 (line in Coconut source)
        [r, bar] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_2)),  #315 (line in Coconut source)
        [(r, bar) for r, bar in boxes if bar.label]))  #322 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_render)  #296 (line in Coconut source)


if TYPE_CHECKING:  #326 (line in Coconut source)
    @_coconut_tco  #326 (line in Coconut source)
    def _outlined(style: Maybe[LineStyle], r: Rect) -> BackendProgram[Unit]:  #326 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #328 (line in Coconut source)
        if _coconut.isinstance(style, Just):  #328 (line in Coconut source)
            _coconut_case_style_0 = _coconut.fields_of(Just)(style)[0]  #328 (line in Coconut source)
            return withLineStyle(_coconut_case_style_0, alignStrokePath(rectPath(r)).__bind__(strokePath))  #328 (line in Coconut source)
        return pure(())  #329 (line in Coconut source)


else:  #326 (line in Coconut source)
    @_coconut_tco  #326 (line in Coconut source)
    @_coconut_match_params('1 style, r', {"style": 'Maybe[LineStyle]', "r": 'Rect', "return": 'BackendProgram[Unit]'})  #327 (line in Coconut source)
    def _outlined(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #326 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #326 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #326 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #326 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #326 (line in Coconut source)
        if not _coconut_match_check_4:  #328 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #328 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("r" in _coconut_match_kwargs)):  #328 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[0]  #328 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("r")  #328 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_11, Just):  #328 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_fields(_coconut_match_temp_11, Just, 'Just', 1)  # type: _coconut_matched_fields  #328 (line in Coconut source)
                    _coconut_match_set_name_r = _coconut_match_temp_12  #328 (line in Coconut source)
                    if _coconut_match_temp_13 is not None:  #328 (line in Coconut source)
                        _coconut_match_set_name_style = _coconut_match_temp_13[0]  #328 (line in Coconut source)
                        if not _coconut_match_kwargs:  #328 (line in Coconut source)
                            _coconut_match_check_4 = True  #328 (line in Coconut source)
            if _coconut_match_check_4:  #328 (line in Coconut source)
                style = _coconut_match_set_name_style  #328 (line in Coconut source)
                r = _coconut_match_set_name_r  #328 (line in Coconut source)

                return _coconut_tail_call_of(withLineStyle)(style, alignStrokePath(rectPath(r)).__bind__(strokePath))  #328 (line in Coconut source)

        if not _coconut_match_check_4:  #329 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #329 (line in Coconut source)
            if _coconut_match_args_len == 2:  #329 (line in Coconut source)
                if not _coconut_match_kwargs:  #329 (line in Coconut source)
                    _coconut_match_check_4 = True  #329 (line in Coconut source)
            if _coconut_match_check_4:  #329 (line in Coconut source)

                return _coconut_tail_call_of(pure)(())  #329 (line in Coconut source)



        if _coconut_match_check_4 is False:  #326 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _outlined:', _coconut_match_args, _coconut_match_kwargs)  #326 (line in Coconut source)




@_coconut_tco  #332 (line in Coconut source)
def _corner(across: BarHorizAnchor, up: BarVertAnchor, r: Rect) -> Point:  #332 (line in Coconut source)
    _coconut_case_match_to_2 = across  #333 (line in Coconut source)
    _coconut_case_match_check_2 = False  # type: _coconut.bool  #334 (line in Coconut source)
    if TYPE_CHECKING:  #334 (line in Coconut source)
        _coconut_case_match_to_2_orig = _coconut_case_match_to_2  #334 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_2, BHA_Left):  #334 (line in Coconut source)
        _coconut_match_temp_14 = _coconut_case_match_to_2 if _coconut_type(_coconut_case_match_to_2) is BHA_Left and _coconut.len(_coconut_case_match_to_2) == 0 else _coconut_match_data_fields(_coconut_case_match_to_2, BHA_Left, 'BHA_Left', 0)  #334 (line in Coconut source)
        if _coconut_match_temp_14 is not None:  #334 (line in Coconut source)
            _coconut_case_match_check_2 = True  #334 (line in Coconut source)
    if _coconut_case_match_check_2 is True:  #334 (line in Coconut source)
        if TYPE_CHECKING:  #334 (line in Coconut source)
            try: assert _coconut.isinstance(across, BHA_Left)  #334 (line in Coconut source)
            finally: pass  #334 (line in Coconut source)
        x = r.start.x  #334 (line in Coconut source)
    else:  #335 (line in Coconut source)
        if TYPE_CHECKING:  #335 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #335 (line in Coconut source)
            try: assert not _coconut.isinstance(across, BHA_Left)  #335 (line in Coconut source)
            finally: pass  #335 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, BHA_Right):  #335 (line in Coconut source)
            _coconut_match_temp_15 = _coconut_case_match_to_2 if _coconut_type(_coconut_case_match_to_2) is BHA_Right and _coconut.len(_coconut_case_match_to_2) == 0 else _coconut_match_data_fields(_coconut_case_match_to_2, BHA_Right, 'BHA_Right', 0)  #335 (line in Coconut source)
            if _coconut_match_temp_15 is not None:  #335 (line in Coconut source)
                _coconut_case_match_check_2 = True  #335 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #335 (line in Coconut source)
            if TYPE_CHECKING:  #335 (line in Coconut source)
                try: assert _coconut.isinstance(across, BHA_Right)  #335 (line in Coconut source)
                finally: pass  #335 (line in Coconut source)
            x = r.end.x  #335 (line in Coconut source)
        else:  #336 (line in Coconut source)
            if TYPE_CHECKING:  #336 (line in Coconut source)
                _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #336 (line in Coconut source)
                try: assert not _coconut.isinstance(across, BHA_Right)  #336 (line in Coconut source)
                finally: pass  #336 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_2, BHA_Centre):  #336 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_case_match_to_2 if _coconut_type(_coconut_case_match_to_2) is BHA_Centre and _coconut.len(_coconut_case_match_to_2) == 0 else _coconut_match_data_fields(_coconut_case_match_to_2, BHA_Centre, 'BHA_Centre', 0)  #336 (line in Coconut source)
                if _coconut_match_temp_16 is not None:  #336 (line in Coconut source)
                    _coconut_case_match_check_2 = True  #336 (line in Coconut source)
            if _coconut_case_match_check_2 is True:  #336 (line in Coconut source)
                if TYPE_CHECKING:  #336 (line in Coconut source)
                    try: assert _coconut.isinstance(across, BHA_Centre)  #336 (line in Coconut source)
                    finally: pass  #336 (line in Coconut source)
                x = (r.start.x + r.end.x) / 2  #336 (line in Coconut source)
            else:  #333 (line in Coconut source)
                if TYPE_CHECKING:  #333 (line in Coconut source)
                    _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #333 (line in Coconut source)
                    if _coconut.isinstance(_coconut_case_match_to_2, BHA_Left) or _coconut.isinstance(_coconut_case_match_to_2, BHA_Right) or _coconut.isinstance(_coconut_case_match_to_2, BHA_Centre):  #333 (line in Coconut source)
                        _coconut.match_already_handled()  #333 (line in Coconut source)
                    else:  #333 (line in Coconut source)
                        _coconut.match_must_be_total(_coconut_case_match_to_2)  #333 (line in Coconut source)
                        _coconut.match_unhandled(_coconut_case_match_to_2)  #333 (line in Coconut source)

                if _coconut_case_match_check_2 is False:  #333 (line in Coconut source)
                    raise _coconut_MatchError('x = match across:', _coconut_case_match_to_2)  #333 (line in Coconut source)

    _coconut_case_match_to_3 = up  #337 (line in Coconut source)
    _coconut_case_match_check_3 = False  # type: _coconut.bool  #338 (line in Coconut source)
    if TYPE_CHECKING:  #338 (line in Coconut source)
        _coconut_case_match_to_3_orig = _coconut_case_match_to_3  #338 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_3, BVA_Bottom):  #338 (line in Coconut source)
        _coconut_match_temp_17 = _coconut_case_match_to_3 if _coconut_type(_coconut_case_match_to_3) is BVA_Bottom and _coconut.len(_coconut_case_match_to_3) == 0 else _coconut_match_data_fields(_coconut_case_match_to_3, BVA_Bottom, 'BVA_Bottom', 0)  #338 (line in Coconut source)
        if _coconut_match_temp_17 is not None:  #338 (line in Coconut source)
            _coconut_case_match_check_3 = True  #338 (line in Coconut source)
    if _coconut_case_match_check_3 is True:  #338 (line in Coconut source)
        if TYPE_CHECKING:  #338 (line in Coconut source)
            try: assert _coconut.isinstance(up, BVA_Bottom)  #338 (line in Coconut source)
            finally: pass  #338 (line in Coconut source)
        y = r.start.y  #338 (line in Coconut source)
    else:  #339 (line in Coconut source)
        if TYPE_CHECKING:  #339 (line in Coconut source)
            _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #339 (line in Coconut source)
            try: assert not _coconut.isinstance(up, BVA_Bottom)  #339 (line in Coconut source)
            finally: pass  #339 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_3, BVA_Top):  #339 (line in Coconut source)
            _coconut_match_temp_18 = _coconut_case_match_to_3 if _coconut_type(_coconut_case_match_to_3) is BVA_Top and _coconut.len(_coconut_case_match_to_3) == 0 else _coconut_match_data_fields(_coconut_case_match_to_3, BVA_Top, 'BVA_Top', 0)  #339 (line in Coconut source)
            if _coconut_match_temp_18 is not None:  #339 (line in Coconut source)
                _coconut_case_match_check_3 = True  #339 (line in Coconut source)
        if _coconut_case_match_check_3 is True:  #339 (line in Coconut source)
            if TYPE_CHECKING:  #339 (line in Coconut source)
                try: assert _coconut.isinstance(up, BVA_Top)  #339 (line in Coconut source)
                finally: pass  #339 (line in Coconut source)
            y = r.end.y  #339 (line in Coconut source)
        else:  #340 (line in Coconut source)
            if TYPE_CHECKING:  #340 (line in Coconut source)
                _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #340 (line in Coconut source)
                try: assert not _coconut.isinstance(up, BVA_Top)  #340 (line in Coconut source)
                finally: pass  #340 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_3, BVA_Centre):  #340 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_case_match_to_3 if _coconut_type(_coconut_case_match_to_3) is BVA_Centre and _coconut.len(_coconut_case_match_to_3) == 0 else _coconut_match_data_fields(_coconut_case_match_to_3, BVA_Centre, 'BVA_Centre', 0)  #340 (line in Coconut source)
                if _coconut_match_temp_19 is not None:  #340 (line in Coconut source)
                    _coconut_case_match_check_3 = True  #340 (line in Coconut source)
            if _coconut_case_match_check_3 is True:  #340 (line in Coconut source)
                if TYPE_CHECKING:  #340 (line in Coconut source)
                    try: assert _coconut.isinstance(up, BVA_Centre)  #340 (line in Coconut source)
                    finally: pass  #340 (line in Coconut source)
                y = (r.start.y + r.end.y) / 2  #340 (line in Coconut source)
            else:  #337 (line in Coconut source)
                if TYPE_CHECKING:  #337 (line in Coconut source)
                    _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #337 (line in Coconut source)
                    if _coconut.isinstance(_coconut_case_match_to_3, BVA_Bottom) or _coconut.isinstance(_coconut_case_match_to_3, BVA_Top) or _coconut.isinstance(_coconut_case_match_to_3, BVA_Centre):  #337 (line in Coconut source)
                        _coconut.match_already_handled()  #337 (line in Coconut source)
                    else:  #337 (line in Coconut source)
                        _coconut.match_must_be_total(_coconut_case_match_to_3)  #337 (line in Coconut source)
                        _coconut.match_unhandled(_coconut_case_match_to_3)  #337 (line in Coconut source)

                if _coconut_case_match_check_3 is False:  #337 (line in Coconut source)
                    raise _coconut_MatchError('y = match up:', _coconut_case_match_to_3)  #337 (line in Coconut source)

    return _coconut_tail_call_of(Point)(x, y)  #341 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_corner)  #332 (line in Coconut source)


__all__ = [  #344 (line in Coconut source)
    "barsIsNull",  #345 (line in Coconut source)
    "barsReference",  #346 (line in Coconut source)
    "PlotBarsStyle",  #347 (line in Coconut source)
    "BarsStacked",  #348 (line in Coconut source)
    "BarsClustered",  #349 (line in Coconut source)
    "PlotBarsSpacing",  #350 (line in Coconut source)
    "BarsFixWidth",  #351 (line in Coconut source)
    "BarsFixGap",  #352 (line in Coconut source)
    "PlotBarsAlignment",  #353 (line in Coconut source)
    "BarsLeft",  #354 (line in Coconut source)
    "BarsCentered",  #355 (line in Coconut source)
    "BarsRight",  #356 (line in Coconut source)
    "BarHorizAnchor",  #357 (line in Coconut source)
    "BHA_Left",  #358 (line in Coconut source)
    "BHA_Centre",  #359 (line in Coconut source)
    "BHA_Right",  #360 (line in Coconut source)
    "BarVertAnchor",  #361 (line in Coconut source)
    "BVA_Bottom",  #362 (line in Coconut source)
    "BVA_Centre",  #363 (line in Coconut source)
    "BVA_Top",  #364 (line in Coconut source)
    "ItemStyle",  #365 (line in Coconut source)
    "PlotBars",  #366 (line in Coconut source)
    "plot_bars_titles",  #367 (line in Coconut source)
    "plot_bars_style",  #368 (line in Coconut source)
    "plot_bars_item_styles",  #369 (line in Coconut source)
    "plot_bars_spacing",  #370 (line in Coconut source)
    "plot_bars_alignment",  #371 (line in Coconut source)
    "plot_bars_singleton_width",  #372 (line in Coconut source)
    "plot_bars_label_bar_hanchor",  #373 (line in Coconut source)
    "plot_bars_label_bar_vanchor",  #374 (line in Coconut source)
    "plot_bars_label_text_hanchor",  #375 (line in Coconut source)
    "plot_bars_label_text_vanchor",  #376 (line in Coconut source)
    "plot_bars_label_angle",  #377 (line in Coconut source)
    "plot_bars_label_style",  #378 (line in Coconut source)
    "plot_bars_label_offset",  #379 (line in Coconut source)
    "plot_bars_values_with_labels",  #380 (line in Coconut source)
    "plot_bars_values",  #381 (line in Coconut source)
    "addLabels",  #382 (line in Coconut source)
    "plotBars",  #383 (line in Coconut source)
    "plotHBars"]  #384 (line in Coconut source)
