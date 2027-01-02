#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xe65bbcf5

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../prelude-source/tests/granite_examples.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
The charts that the granite package's own tests compare with what they should be.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev144', '39', True)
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



import math  #5 (line in Coconut source)

from prelude.base.types import Just  #7 (line in Coconut source)
from prelude.base.types import nothing  #7 (line in Coconut source)
from prelude.Granite.Chart import lineChart  #8 (line in Coconut source)
from prelude.Granite.Chart import scatterChart  #8 (line in Coconut source)
from prelude.Granite.Color import BrightBlue  #9 (line in Coconut source)
from prelude.Granite.Color import BrightGreen  #9 (line in Coconut source)
from prelude.Granite.Color import BrightMagenta  #9 (line in Coconut source)
from prelude.Granite.Color import BrightRed  #9 (line in Coconut source)
from prelude.Granite.Color import BrightYellow  #9 (line in Coconut source)
from prelude.Granite.Render.Scene import MArc  #16 (line in Coconut source)
from prelude.Granite.Render.Scene import MCircle  #16 (line in Coconut source)
from prelude.Granite.Render.Scene import MPolyline  #16 (line in Coconut source)
from prelude.Granite.Render.Scene import MRect  #16 (line in Coconut source)
from prelude.Granite.Render.Scene import MText  #16 (line in Coconut source)
from prelude.Granite.Render.Scene import Point  #16 (line in Coconut source)
from prelude.Granite.Render.Scene import Rect  #16 (line in Coconut source)
from prelude.Granite.Render.Scene import Scene  #16 (line in Coconut source)
from prelude.Granite.Render.Scene import Style  #16 (line in Coconut source)
from prelude.Granite.Render.Scene import TextStyle  #16 (line in Coconut source)
from prelude.Granite.Spec import Base10  #28 (line in Coconut source)
from prelude.Granite.Spec import BinByCount  #28 (line in Coconut source)
from prelude.Granite.Spec import Chart  #28 (line in Coconut source)
from prelude.Granite.Spec import ColCat  #28 (line in Coconut source)
from prelude.Granite.Spec import ColNum  #28 (line in Coconut source)
from prelude.Granite.Spec import ColumnRef  #28 (line in Coconut source)
from prelude.Granite.Spec import CoordFlip  #28 (line in Coconut source)
from prelude.Granite.Spec import CoordPolar  #28 (line in Coconut source)
from prelude.Granite.Spec import DataFrame  #28 (line in Coconut source)
from prelude.Granite.Spec import FacetWrap  #28 (line in Coconut source)
from prelude.Granite.Spec import Geom  #28 (line in Coconut source)
from prelude.Granite.Spec import GeomArc  #28 (line in Coconut source)
from prelude.Granite.Spec import GeomBar  #28 (line in Coconut source)
from prelude.Granite.Spec import GeomBoxplot  #28 (line in Coconut source)
from prelude.Granite.Spec import GeomDensity  #28 (line in Coconut source)
from prelude.Granite.Spec import GeomErrorbar  #28 (line in Coconut source)
from prelude.Granite.Spec import GeomHistogram  #28 (line in Coconut source)
from prelude.Granite.Spec import GeomPoint  #28 (line in Coconut source)
from prelude.Granite.Spec import GeomRibbon  #28 (line in Coconut source)
from prelude.Granite.Spec import GeomText  #28 (line in Coconut source)
from prelude.Granite.Spec import GeomTile  #28 (line in Coconut source)
from prelude.Granite.Spec import Hex  #28 (line in Coconut source)
from prelude.Granite.Spec import Layer  #28 (line in Coconut source)
from prelude.Granite.Spec import Mapping  #28 (line in Coconut source)
from prelude.Granite.Spec import PolarCCW  #28 (line in Coconut source)
from prelude.Granite.Spec import PosDodge  #28 (line in Coconut source)
from prelude.Granite.Spec import PosStack  #28 (line in Coconut source)
from prelude.Granite.Spec import ScalesFixed  #28 (line in Coconut source)
from prelude.Granite.Spec import ScalesFree  #28 (line in Coconut source)
from prelude.Granite.Spec import SColorContinuous  #28 (line in Coconut source)
from prelude.Granite.Spec import SizeChars  #28 (line in Coconut source)
from prelude.Granite.Spec import SizeResponsive  #28 (line in Coconut source)
from prelude.Granite.Spec import SLog  #28 (line in Coconut source)
from prelude.Granite.Spec import SReverse  #28 (line in Coconut source)
from prelude.Granite.Spec import Stat  #28 (line in Coconut source)
from prelude.Granite.Spec import StatBin  #28 (line in Coconut source)
from prelude.Granite.Spec import StatIdentity  #28 (line in Coconut source)
from prelude.Granite.Spec import ThetaX  #28 (line in Coconut source)
from prelude.Granite.Spec import defLayer  #28 (line in Coconut source)
from prelude.Granite.Spec import defScaleOpts  #28 (line in Coconut source)
from prelude.Granite.Spec import defScales  #28 (line in Coconut source)
from prelude.Granite.Spec import fromColumns  #28 (line in Coconut source)


@_coconut_tco  #74 (line in Coconut source)
def frame(**columns: _coconut.typing.Sequence[(_coconut.typing.Union[str, float])]) -> DataFrame:  #74 (line in Coconut source)
    """Columns of numbers, or of text."""  #75 (line in Coconut source)
    return _coconut_tail_call_of(fromColumns)([(  #76 (line in Coconut source)
                name,  #79 (line in Coconut source)
                ColCat([x for x in xs if (_coconut.isinstance)(x  #80 (line in Coconut source)
                , str)])  #82 (line in Coconut source)
                if (_coconut.isinstance)(xs[0], str)  #81 (line in Coconut source)
                else ColNum([x for x in xs if not _coconut.isinstance(x, str)]))  #82 (line in Coconut source)
            for name, xs in columns.items()])  #84 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(frame)  #74 (line in Coconut source)


@_coconut_tco  #89 (line in Coconut source)
def layer(geom: Geom, stat: _coconut.typing.Optional[Stat]=None, **columns: str) -> Layer:  #89 (line in Coconut source)
    """A layer of the chart's data, by the columns of its mapping."""  #90 (line in Coconut source)
    _coconut_where_plain_0 = defLayer(geom)._replace(  #92 (line in Coconut source)
        layerMapping=Mapping(**{  #93 (line in Coconut source)
                f"aes{field}": Just(ColumnRef(name))  #95 (line in Coconut source)
                for field, name in columns.items()}))  #96 (line in Coconut source)


    return _coconut_tail_call_of(_coconut_where_plain_0._replace)(layerStat=(_coconut_where_plain_0.layerStat if stat is None else stat))  #91 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(layer)  #89 (line in Coconut source)


@_coconut_tco  #102 (line in Coconut source)
def chart(title: str, w: int, h: int, df: DataFrame, *layers: Layer) -> Chart:  #102 (line in Coconut source)
    return _coconut_tail_call_of(Chart)(  #103 (line in Coconut source)
        chartData=df,  #104 (line in Coconut source)
        chartLayers=layers,  #105 (line in Coconut source)
        chartTitle=Just(title),  #106 (line in Coconut source)
        chartSize=SizeChars(w, h))  #107 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(chart)  #102 (line in Coconut source)


plain = StatIdentity()  #111 (line in Coconut source)

two_series = scatterChart([  #113 (line in Coconut source)
        ("A", [(0, 0), (1, 1), (2, 4), (3, 9), (4, 16)]),  #115 (line in Coconut source)
        ("B", [(0, 1), (1, 3), (2, 6), (3, 10), (4, 15)])],  #116 (line in Coconut source)
    Just("Random points"))  #118 (line in Coconut source)
sine = lineChart(  #120 (line in Coconut source)
    [("sine", [(i / 2, math.sin(i / 2)) for i in range(13)]),], Just("sin(x)"))  #121 (line in Coconut source)
bar_basic = chart(  #123 (line in Coconut source)
    "Bars",  #124 (line in Coconut source)
    40,  #125 (line in Coconut source)
    14,  #126 (line in Coconut source)
    frame(x=[0, 1, 2, 3], y=[12, 7, 18, 9]),  #127 (line in Coconut source)
    layer(GeomBar(), plain, X="x", Y="y"))  #128 (line in Coconut source)
NAMES = [  #130 (line in Coconut source)
    "GHC.Core.Opt.Simplify.Iteration.Inline.Worker",  #131 (line in Coconut source)
    "mkFastStringBytes",  #132 (line in Coconut source)
    "GHC.Tc.Solver.Monad",  #133 (line in Coconut source)
    "GHC.CmmToAsm.X86.Ppr",  #134 (line in Coconut source)
    "GHC.Stg.Unarise",  #135 (line in Coconut source)
    "GHC.HsToCore.Match.Constructor"]  #136 (line in Coconut source)
long_names = chart(  #138 (line in Coconut source)
    "Allocation by function",  #139 (line in Coconut source)
    44,  #140 (line in Coconut source)
    16,  #141 (line in Coconut source)
    frame(fn=NAMES, mb=[29.0, 18.5, 12.3, 9.1, 6.4, 4.2]),  #142 (line in Coconut source)
    layer(GeomBar(), plain, X="fn", Y="mb"))  #143 (line in Coconut source)
stacked = chart(  #145 (line in Coconut source)
    "Sales by quarter (stacked)",  #146 (line in Coconut source)
    60,  #147 (line in Coconut source)
    16,  #148 (line in Coconut source)
    frame(  #149 (line in Coconut source)
        quarter=[q for q in range(4) for _i in range(3)],  #150 (line in Coconut source)
        product=["Product A", "Product B", "Product C"] * 4,  #151 (line in Coconut source)
        sales=[12, 8, 4, 15, 10, 6, 18, 12, 8, 22, 14, 10]),  #152 (line in Coconut source)
    layer(  #154 (line in Coconut source)
        GeomBar(), plain, X="quarter", Y="sales", Group="product", Fill="product"  #155 (line in Coconut source)
    )._replace(layerPosition=PosStack()))  #156 (line in Coconut source)
SAMPLE = [  #158 (line in Coconut source)
    1.0,  #159 (line in Coconut source)
    1.2,  #160 (line in Coconut source)
    1.3,  #161 (line in Coconut source)
    1.4,  #162 (line in Coconut source)
    1.5,  #163 (line in Coconut source)
    1.7,  #164 (line in Coconut source)
    2.0,  #165 (line in Coconut source)
    2.1,  #166 (line in Coconut source)
    2.2,  #167 (line in Coconut source)
    2.3,  #168 (line in Coconut source)
    2.5,  #169 (line in Coconut source)
    2.8,  #170 (line in Coconut source)
    3.0,  #171 (line in Coconut source)
    3.1,  #172 (line in Coconut source)
    3.3,  #173 (line in Coconut source)
    3.4,  #174 (line in Coconut source)
    3.7,  #175 (line in Coconut source)
    3.9,  #176 (line in Coconut source)
    4.0,  #177 (line in Coconut source)
    4.2]  #178 (line in Coconut source)
GRID = [(x, y, math.sin(x / 2) + math.cos(y / 2)) for x in range(5) for y in range(5)]  #180 (line in Coconut source)
heat = chart(  #181 (line in Coconut source)
    "Heatmap",  #182 (line in Coconut source)
    48,  #183 (line in Coconut source)
    16,  #184 (line in Coconut source)
    frame(  #185 (line in Coconut source)
        x=[x for x, _, _ in GRID],  #186 (line in Coconut source)
        y=[y for _, y, _ in GRID],  #187 (line in Coconut source)
        z=[z for _, _, z in GRID],  #188 (line in Coconut source)
        label=[str(round(z * 10) / 10) for _, _, z in GRID]),  #189 (line in Coconut source)
    layer(GeomTile(), plain, X="x", Y="y", Fill="z"))  #191 (line in Coconut source)

CHARTS = {  #194 (line in Coconut source)
    "scatter-basic": two_series,  #195 (line in Coconut source)
    "scatter-no-title": two_series._replace(chartTitle=nothing),  #196 (line in Coconut source)
    "scatter-alpha": chart(  #197 (line in Coconut source)
        "Alpha by weight",  #198 (line in Coconut source)
        40,  #199 (line in Coconut source)
        14,  #200 (line in Coconut source)
        frame(x=range(5), y=range(5), w=range(1, 6)),  #201 (line in Coconut source)
        layer(GeomPoint(), X="x", Y="y", Alpha="w")),  #202 (line in Coconut source)
    "line-basic": sine,  #204 (line in Coconut source)
    "scatter-log-y": two_series._replace(  #205 (line in Coconut source)
        chartScales=defScales._replace(scaleY=SLog(Base10(), defScaleOpts)),  #206 (line in Coconut source)
        chartTitle=Just("Log Y")),  #207 (line in Coconut source)
    "scatter-responsive": two_series._replace(  #209 (line in Coconut source)
        chartSize=SizeResponsive(1.6), chartTitle=Just("Responsive")),  #210 (line in Coconut source)
    "line-reverse-y": sine._replace(  #212 (line in Coconut source)
        chartScales=defScales._replace(scaleY=SReverse(defScales.scaleY)),  #213 (line in Coconut source)
        chartTitle=Just("Reverse Y")),  #214 (line in Coconut source)
    "line-coord-flip": lineChart(  #216 (line in Coconut source)
        [("y=2x", [(x, 2 * x) for x in range(5)]),], Just("CoordFlip")  #217 (line in Coconut source)
    )._replace(chartCoord=CoordFlip()),  #218 (line in Coconut source)
    "polar-rose": lineChart([(  #219 (line in Coconut source)
                "r = |sin(2θ)|", [  #222 (line in Coconut source)
                    (t, abs(math.sin(2 * t)))  #224 (line in Coconut source)
                    for i in range(33)  #225 (line in Coconut source)
                    for t in [i / 32 * 2 * math.pi,]]),],  #226 (line in Coconut source)
        Just("Polar rose")  #230 (line in Coconut source)
    )._replace(chartCoord=CoordPolar(ThetaX(), 0, PolarCCW()), chartSize=SizeChars(40, 20)),  #231 (line in Coconut source)
    "facet-wrap": chart(  #232 (line in Coconut source)
        "Faceted by series",  #233 (line in Coconut source)
        70,  #234 (line in Coconut source)
        18,  #235 (line in Coconut source)
        frame(  #236 (line in Coconut source)
            x=[0, 1, 2, 3] * 3,  #237 (line in Coconut source)
            y=[1, 4, 9, 16, 0, 2, 4, 6, 5, 4, 3, 2],  #238 (line in Coconut source)
            series=[*"AAAABBBBCCCC",]),  #239 (line in Coconut source)
        layer(GeomPoint(), X="x", Y="y")  #241 (line in Coconut source)
    )._replace(chartFacet=FacetWrap(ColumnRef("series"), Just(3), nothing, ScalesFixed())),  #242 (line in Coconut source)
    "bar-basic": bar_basic,  #243 (line in Coconut source)
    "bar-long-names": long_names,  #244 (line in Coconut source)
    "bar-long-names-flip": long_names._replace(  #245 (line in Coconut source)
        chartCoord=CoordFlip(), chartTitle=Just("Allocation (flipped)")),  #246 (line in Coconut source)
    "thin-numeric-x": lineChart(  #248 (line in Coconut source)
        [("alloc", [(i * 1.5e6, i * 1.5e6 / 1.0e5) for i in range(5)]),],  #249 (line in Coconut source)
        Just("Bytes allocated")  #250 (line in Coconut source)
    )._replace(chartSize=SizeChars(30, 14)),  #251 (line in Coconut source)
    "facet-long-names": chart(  #252 (line in Coconut source)
        "Faceted long names",  #253 (line in Coconut source)
        70,  #254 (line in Coconut source)
        18,  #255 (line in Coconut source)
        frame(  #256 (line in Coconut source)
            fn=NAMES[:4],  #257 (line in Coconut source)
            phase=["before", "before", "after", "after"],  #258 (line in Coconut source)
            mb=[29.0, 18.5, 12.3, 9.1]),  #259 (line in Coconut source)
        layer(GeomBar(), plain, X="fn", Y="mb")  #261 (line in Coconut source)
    )._replace(chartFacet=FacetWrap(ColumnRef("phase"), Just(2), nothing, ScalesFree())),  #262 (line in Coconut source)
    "hist-basic": chart(  #263 (line in Coconut source)
        "Histogram",  #264 (line in Coconut source)
        44,  #265 (line in Coconut source)
        14,  #266 (line in Coconut source)
        frame(x=[1.0, 1.2, 1.8, 2.0, 2.3, 2.7, 3.1, 3.4, 3.8, 4.2] * 5),  #267 (line in Coconut source)
        layer(GeomHistogram(), StatBin(BinByCount(8)), X="x", Y="count")),  #268 (line in Coconut source)
    "box-basic": chart(  #270 (line in Coconut source)
        "Boxplot",  #271 (line in Coconut source)
        40,  #272 (line in Coconut source)
        16,  #273 (line in Coconut source)
        frame(  #274 (line in Coconut source)
            g=[g for g in range(3) for _i in range(9)],  #275 (line in Coconut source)
            y=[v + 2 * g for g in range(3) for v in range(1, 10)]),  #276 (line in Coconut source)
        layer(GeomBoxplot(), X="g", Y="y")),  #278 (line in Coconut source)
    "pie-basic": chart(  #280 (line in Coconut source)
        "Pie",  #281 (line in Coconut source)
        30,  #282 (line in Coconut source)
        16,  #283 (line in Coconut source)
        frame(slice=[*"ABCD",], value=[40, 25, 20, 15]),  #284 (line in Coconut source)
        layer(GeomArc(), Y="value")),  #285 (line in Coconut source)
    "heatmap-continuous": chart(  #287 (line in Coconut source)
        "Continuous heatmap",  #288 (line in Coconut source)
        40,  #289 (line in Coconut source)
        14,  #290 (line in Coconut source)
        frame(  #291 (line in Coconut source)
            x=[x for x in range(4) for _y in range(4)],  #292 (line in Coconut source)
            y=[*range(4),] * 4,  #293 (line in Coconut source)
            z=[x + y for x in range(4) for y in range(4)]),  #294 (line in Coconut source)
        layer(GeomTile(), plain, X="x", Y="y", Fill="z")  #296 (line in Coconut source)
    )._replace(  #297 (line in Coconut source)
        chartScales=defScales._replace(  #298 (line in Coconut source)
            scaleFill=Just(  #299 (line in Coconut source)
                SColorContinuous([Hex("#2166ac"), Hex("#f7f7f7"), Hex("#b2182b")])))),  #300 (line in Coconut source)
    "empty": Chart(),  #304 (line in Coconut source)
    "plotly-bar-horizontal": chart(  #305 (line in Coconut source)
        "Top 5 (horizontal)",  #306 (line in Coconut source)
        60,  #307 (line in Coconut source)
        16,  #308 (line in Coconut source)
        frame(item=range(5), value=[82, 67, 45, 33, 21]),  #309 (line in Coconut source)
        layer(GeomBar(), plain, X="item", Y="value")  #310 (line in Coconut source)
    )._replace(chartCoord=CoordFlip()),  #311 (line in Coconut source)
    "plotly-bar-stacked": stacked,  #312 (line in Coconut source)
    "plotly-bar-grouped": stacked._replace(  #313 (line in Coconut source)
        chartLayers=[stacked.chartLayers[0]._replace(layerPosition=PosDodge(0.25)),],  #314 (line in Coconut source)
        chartTitle=Just("Sales by quarter (grouped)")),  #315 (line in Coconut source)
    "plotly-area-filled": chart(  #317 (line in Coconut source)
        "Filled area",  #318 (line in Coconut source)
        56,  #319 (line in Coconut source)
        14,  #320 (line in Coconut source)
        frame(x=range(13), ymin=[0,] * 13, ymax=[math.sin(x / 2) + 2 for x in range(13)]),  #321 (line in Coconut source)
        layer(GeomRibbon(), X="x", Ymin="ymin", Ymax="ymax")),  #322 (line in Coconut source)
    "plotly-error-bars": chart(  #324 (line in Coconut source)
        "Measurements ± CI",  #325 (line in Coconut source)
        56,  #326 (line in Coconut source)
        14,  #327 (line in Coconut source)
        frame(  #328 (line in Coconut source)
            x=[1, 2, 3, 4, 5],  #329 (line in Coconut source)
            y=[2.1, 3.5, 5.2, 4.7, 6.1],  #330 (line in Coconut source)
            lo=[1.5, 2.8, 4.6, 4.0, 5.3],  #331 (line in Coconut source)
            hi=[2.7, 4.2, 5.8, 5.4, 6.9]), *(  #332 (line in Coconut source)
            layer(geom, plain, X="x", Y="y", Ymin="lo", Ymax="hi")  #335 (line in Coconut source)
            for geom in (GeomErrorbar(), GeomPoint()))),  #336 (line in Coconut source)
    "plotly-density": chart(  #339 (line in Coconut source)
        "Density (KDE)",  #340 (line in Coconut source)
        56,  #341 (line in Coconut source)
        14,  #342 (line in Coconut source)
        frame(x=SAMPLE),  #343 (line in Coconut source)
        layer(GeomDensity(), X="x", Y="density")),  #344 (line in Coconut source)
    "plotly-distplot": chart(  #346 (line in Coconut source)
        "Distribution",  #347 (line in Coconut source)
        56,  #348 (line in Coconut source)
        16,  #349 (line in Coconut source)
        frame(x=SAMPLE),  #350 (line in Coconut source)
        layer(GeomHistogram(), StatBin(BinByCount(8)), X="x", Y="count"),  #351 (line in Coconut source)
        layer(GeomDensity(), X="x", Y="density")),  #352 (line in Coconut source)
    "plotly-heatmap": heat,  #354 (line in Coconut source)
    "plotly-heatmap-annotated": heat._replace(  #355 (line in Coconut source)
        chartLayers=[  #356 (line in Coconut source)
            *heat.chartLayers,  #357 (line in Coconut source)
            layer(GeomText(), plain, X="x", Y="y", Label="label")],  #358 (line in Coconut source)
        chartTitle=Just("Annotated heatmap")),  #360 (line in Coconut source)
    "plotly-funnel": chart(  #362 (line in Coconut source)
        "Sales funnel",  #363 (line in Coconut source)
        60,  #364 (line in Coconut source)
        14,  #365 (line in Coconut source)
        frame(stage=range(5), count=[1000, 720, 480, 220, 120]),  #366 (line in Coconut source)
        layer(GeomBar(), plain, X="stage", Y="count")  #367 (line in Coconut source)
    )._replace(chartCoord=CoordFlip()),  #368 (line in Coconut source)
    "plotly-waterfall": chart(  #369 (line in Coconut source)
        "Waterfall",  #370 (line in Coconut source)
        60,  #371 (line in Coconut source)
        14,  #372 (line in Coconut source)
        frame(  #373 (line in Coconut source)
            x=range(6),  #374 (line in Coconut source)
            y=[100, 130, 180, 175, 195, 195],  #375 (line in Coconut source)
            __ybase=[0, 100, 130, 180, 175, 0]),  #376 (line in Coconut source)
        layer(GeomBar(), plain, X="x", Y="y"))}  #378 (line in Coconut source)

PRIMITIVES = Scene(  #382 (line in Coconut source)
    240,  #383 (line in Coconut source)
    120, [  #384 (line in Coconut source)
        MRect(Rect(10, 10, 40, 30), Style(styleFill=Just(BrightBlue))),  #386 (line in Coconut source)
        MCircle(Point(120, 50), 12, Style(styleFill=Just(BrightRed))),  #387 (line in Coconut source)
        MPolyline(  #388 (line in Coconut source)
            [Point(20, 100), Point(80, 80), Point(140, 90), Point(220, 70)],  #389 (line in Coconut source)
            Style(styleStroke=Just(BrightGreen), styleStrokeWidth=2)),  #390 (line in Coconut source)
        MText(Point(120, 25), "Primitives", TextStyle(textFill=BrightYellow)),  #392 (line in Coconut source)
        MArc(Point(200, 50), 20, 0, 1.5, Style(styleFill=Just(BrightMagenta)))])  #393 (line in Coconut source)

# What they are in Haskell: each SVG's SHA-256, and the charts in a terminal, without
# their colors or the spaces at the ends of lines

SVGS = {  #400 (line in Coconut source)
    "bar-basic": "a6ad368e8661939888e6696aaf202342d756fa841196812f3f9a07cc3ced7052",  #401 (line in Coconut source)
    "bar-long-names-flip": "8cb5d7b7ecdbec4d5d1c98dc2c920957665b46e98d6be03c0cb93dee00f62ddc",  #402 (line in Coconut source)
    "bar-long-names": "4372289355d1feba896b9ae63c49d6c338eb3ee9457a03c62e8dc5e350da40c4",  #403 (line in Coconut source)
    "box-basic": "88de2211da6db50bd35f3bcf35664a15d60d85fe4631be7ccb863192170a49a3",  #404 (line in Coconut source)
    "empty": "5633f4b71ac738cf7443ec0467f0116933493def81a09fe060e8ea79d9e3c917",  #405 (line in Coconut source)
    "facet-long-names": "3c63b522132e481c344a3588c7ee7f83f9080e1af0c468dc806f1e0e7a3b13f2",  #406 (line in Coconut source)
    "facet-wrap": "73500724ae12804c7186b0ede27c7aec155c06e61a878d6d5895e11a216c8a55",  #407 (line in Coconut source)
    "heatmap-continuous": "16d79790b7373ad654d65b2cf23979963cf5aefbf75478133983033d199f4ca2",  #408 (line in Coconut source)
    "hist-basic": "628358c7c451e938d1e527f5d1ec7580a140b087689a63ab94f545d666dd1856",  #409 (line in Coconut source)
    "line-basic": "5d63a2935bfa8f9545870987d5ad5c7ad2a4d00a8703e5cb3d21152bbdcc2e4f",  #410 (line in Coconut source)
    "line-coord-flip": "448ee7450579b9acb6f2a27639862d372734fb6641879cdba7a80714e1452ede",  #411 (line in Coconut source)
    "line-reverse-y": "c5998de6bc3944b19bbbc5f79987066e0dc285682c9720f27ec56d8dbb9bde6c",  #412 (line in Coconut source)
    "pie-basic": "2282fdad016b503c57f517431d364f30a8a8a78ab13ce22533f0e44b73efea59",  #413 (line in Coconut source)
    "plotly-area-filled": "e1027423b4ea47152b5d6d71635e8db07216621f40239490827c6828bfb6be9d",  #414 (line in Coconut source)
    "plotly-bar-grouped": "c2c17f0374b028eea23f0e1ad9d6c6da474240d573f1dabb9ccdd2511126d9f8",  #415 (line in Coconut source)
    "plotly-bar-horizontal": "def2d2c6dd328fdedce1449def0a88bfe789d4d1adb9a658c1c976e6aef5c7d9",  #416 (line in Coconut source)
    "plotly-bar-stacked": "c56f116c4d66c344a2b828c390d999427953f1e0f4ee9c274435c6136c39603a",  #417 (line in Coconut source)
    "plotly-density": "1b229c0010a58a72bc173a2277f41320cd2c98f60b923568234f2f286a823510",  #418 (line in Coconut source)
    "plotly-distplot": "d12479815aa16230b6337811795017a43b7eb59371f99fa6ca14073e63614870",  #419 (line in Coconut source)
    "plotly-error-bars": "19460e0e64c6d1bbf1d42b38ecd2b26b9b28d680b418e5620955d96c48a98aef",  #420 (line in Coconut source)
    "plotly-funnel": "75100e7beecd92611199b06355c9e271eb9722d1c4dfd7e0482f03e713b8fc60",  #421 (line in Coconut source)
    "plotly-heatmap-annotated": "16db2dcb7a8079805ce93d20c554073725860d54581b74727528f4c23baf3a6e",  #422 (line in Coconut source)
    "plotly-heatmap": "2efe8d629d854a8e058c758844a7751b781c17bdd112ece01bfad3f1d177f1e2",  #423 (line in Coconut source)
    "plotly-waterfall": "67c66d8cc0f34025afabe71a5dd397bc8813783303be9d0ea32c702cacdfea71",  #424 (line in Coconut source)
    "polar-rose": "463187bf1cebfa5217c11b3cba42e9e2185fcc60150204a91e87a251125f59ac",  #425 (line in Coconut source)
    "primitives": "f9c1945e91813946a1b3ac25dd97cab7b8f6cb60137ade043cb9aa68d9a8b042",  #426 (line in Coconut source)
    "scatter-alpha": "d65ab5b4ec5a4667fb3ac9879fe4c2580b9d223aa1a9ec63004b64848119633b",  #427 (line in Coconut source)
    "scatter-basic": "58b3ab710797ca18e2f1f581c4735e1864321ee684344e0fd2e214fdba99d035",  #428 (line in Coconut source)
    "scatter-log-y": "290e3b32e36b63db397a26705908c2beab3b55c4e7574553d309249523fbc1cf",  #429 (line in Coconut source)
    "scatter-no-title": "2e0392ab8292c6cb05c3091a3aff6b807febdf386091573b5f37e66bc6d4519c",  #430 (line in Coconut source)
    "scatter-responsive": "09a416e82e003532147a26e6511c6e5f8526f0c8bccf5ac1b48e7d1bda6f2818",  #431 (line in Coconut source)
    "thin-numeric-x": "33a2250d65715053a2d76f19e78e14c556be22c7564e957627feb04d5cf90349"}  #432 (line in Coconut source)

TEXTS = {  #435 (line in Coconut source)
    "bar-basic": """

              Bars
     │           █████       ██
     │           █████       ██series 0
15.0 │           █████
     │█████      █████
10.0 │█████      █████
     │█████      ██████████
     │█████████████████████
 5.0 │█████████████████████
     │█████████████████████
     │█████████████████████
 0.0 ┼───────────────────────
       0.0   1.0  2.0  3.0
""",  #451 (line in Coconut source)
    "box-basic": """

             Boxplot
     │                  ⡀    ██
     │                  ⡇    ██series 0
     │          ⢠    ⡤⠤⠤⠧⠤⠤⡄
10.0 │          ⢸    ⡇     ⡇
     │   ⢰    ⡖⠒⠚⠒⠒⢲ ⡗⠒⠒⠒⠒⠒⡇
     │   ⢸    ⡇    ⢸ ⡇     ⡇
     │⢰⠒⠒⠚⠒⠒⢲ ⡗⠒⠒⠒⠒⢺ ⠓⠒⠒⡖⠒⠒⠃
     │⢸     ⢸ ⡇    ⢸    ⡇
 5.0 │⢸⠉⠉⠉⠉⠉⢹ ⠉⠉⢹⠉⠉⠉    ⠁
     │⢸⣀⣀⣀⣀⣀⣸   ⢸
     │   ⢸
     │   ⢸
     ┼───────────────────────
        0.0    1.0     2.0
""",  #469 (line in Coconut source)
    "facet-wrap": """

                       Faceted by series
                                                           ██
              A                B                 C         ██series 0
      │              ⣠⡀│                 │
 15.0 │           15.0 │            15.0 │
      │                │                 │
      │                │                 │
 10.0 │         ⢀ 10.0 │            10.0 │
      │         ⠙⠁     │                 │
      │                │               ⡀ │
  5.0 │            5.0 │             5.0 │⡀
      │    ⠺⠂          │         ⠐⠗      │    ⠺⠂   ⢀
      │                │    ⠠⡦           │         ⠙⠁   ⢴⠄
      │⠂               │⡀                │
  0.0 ┼────────────0.0─┼─────────────0.0─┼────────────────
     0.0  1.0  2.0  3.00.0  1.0  2.0  3.0.0  1.0  2.0  3.0
""",  #488 (line in Coconut source)
    "hist-basic": """

              Histogram
10.0 │████  ████            ███  ██
     │████  ████            ███  ██series 0
     │████  ████            ███
     │████  ████            ███
     │████  ████            ███
 5.0 │████  ███████████████████
     │████  ███████████████████
     │████  ███████████████████
     │████  ███████████████████
     │█████████████████████████
 0.0 ┼───────────────────────────
     1.0     2.0    3.0     4.0
""",  #504 (line in Coconut source)
    "line-basic": """

                       sin(x)
     │           ⣀                               ██
 1.0 │        ⢀⠔⠊ ⠉⠒⠤⡀                           ██sine
     │       ⡰⠁      ⠑⡄
     │      ⡜         ⠈⢆
     │    ⢀⠎           ⠈⢆
     │   ⢀⠎             ⠈⡆
     │   ⡎               ⠘⡄
     │  ⡜                 ⠘⡄
 0.0 │ ⠘                   ⠘⡄
     │                      ⠘⡄
     │                       ⠘⡄              ⢀⠆
     │                        ⠱⡀            ⢀⠎
     │                         ⠱⡀          ⢀⠎
     │                          ⠱⡀        ⢀⠎
     │                           ⠑⢄⡀     ⡰⠁
-1.0 │                             ⠈⠢⠤⠤⠤⠊
     ┼───────────────────────────────────────────
      0.0          2.0          4.0          6.0
""",  #526 (line in Coconut source)
    "line-coord-flip": """

                      CoordFlip
     │ ⢀                                         ██
 0.0 │  ⠑⠢⡀                                      ██y=2x
     │    ⠈⠒⢄
     │       ⠉⠢⡀
 1.0 │         ⠈⠑⢄
     │            ⠉⠢⡀
     │              ⠈⠑⢄⡀
     │                 ⠈⠢⣀
 2.0 │                    ⠑⠤⡀
     │                      ⠈⠒⢄⡀
     │                         ⠈⠒⢄
     │                            ⠉⠢⢄
 3.0 │                               ⠑⠢⡀
     │                                 ⠈⠒⢄
     │                                    ⠉⠢⡀
 4.0 │                                      ⠈⠑⠄
     ┼───────────────────────────────────────────
      0.0       2.0      4.0       6.0       8.0
""",  #548 (line in Coconut source)
    "plotly-area-filled": """

                   Filled area
 3.0 │        ⣀⡠⠤⢄⣀⡀                         ██
     │     ⡠⠔⠉     ⠈⠑⠤⡀                      ██series 0
     │   ⡠⠊           ⠈⢢
 2.0 │ ⡠⠊               ⠑⢄
     │ ⡇                  ⠑⢄             ⢀⡄
     │ ⡇                    ⠑⠤⡀        ⣀⠔⠁⡇
 1.0 │ ⡇                      ⠈⠒⠤⣀⣀⠤⠤⠒⠉   ⡇
     │ ⡇                                  ⡇
     │ ⡇                                  ⡇
     │ ⣇⣀⣀⣀⣀⣀⣀⣀⣀⣀⣀⣀⣀⣀⣀⣀⣀⣀⣀⣀⣀⣀⣀⣀⣀⣀⣀⣀⣀⣀⣀⣀⣀⣀⣀⡇
 0.0 ┼───────────────────────────────────────
      0.0           5.0           10.0
""",  #564 (line in Coconut source)
    "plotly-bar-grouped": """

             Sales by quarter (grouped)
     │                                ███        ██
20.0 │                                ███        ██Product A
     │                      ███       ███        ██Product B
     │                      ███       ███        ██Product C
     │           ███        ███       ██████
     │ ███       ███        █████     ██████
10.0 │ ███       ██████     █████     ████████
     │ ██████    ██████     ████████  ████████
     │ ██████    █████████  ████████  ████████
     │ ████████  █████████  ████████  ████████
     │ ████████  █████████  ████████  ████████
 0.0 │ ████████  █████████  ████████  ████████
     ┼───────────────────────────────────────────
          0.0       1.0       2.0        3.0
""",  #582 (line in Coconut source)
    "plotly-bar-horizontal": """

                 Top 5 (horizontal)
     │ ███████████████████████████████████████   ██
 0.0 │ ███████████████████████████████████████   ██series 0
     │ ███████████████████████████████████████
     │ ████████████████████████████████
     │ ████████████████████████████████
     │ ██████████████████████
 2.0 │ ██████████████████████
     │ ██████████████████████
     │ ████████████████
     │ ████████████████
     │ ███████████
 4.0 │ ███████████
     ┼───────────────────────────────────────────
      0.0     20.0      40.0     60.0      80.0
""",  #600 (line in Coconut source)
    "plotly-bar-stacked": """

             Sales by quarter (stacked)
     │                               █████████   ██
     │                               █████████   ██Product A
40.0 │                     █████████ █████████   ██Product B
     │                     █████████ █████████   ██Product C
     │           █████████ █████████ █████████
     │ █████████ █████████ █████████ █████████
     │ █████████ █████████ █████████ █████████
20.0 │ █████████ █████████ █████████ █████████
     │ █████████ █████████ █████████ █████████
     │ █████████ █████████ █████████ █████████
     │ █████████ █████████ █████████ █████████
 0.0 │ █████████ █████████ █████████ █████████
     ┼───────────────────────────────────────────
          0.0       1.0       2.0        3.0
""",  #618 (line in Coconut source)
    "plotly-density": """

                  Density (KDE)
 0.3 │              ⣀⡤⢤⣀⡀                    ██
     │            ⢀⠞⠁   ⠈⠙⠒⠢⢄⡀               ██series 0
     │           ⢠⠊          ⠈⢦
 0.2 │          ⢀⠎             ⠣⡀
     │          ⡜               ⠱⡀
     │         ⡰⠁                ⢱
 0.1 │        ⢰⠁                  ⠱⡀
     │       ⢠⠃                    ⢣
     │      ⡠⠃                      ⠳⣀
     │ ⣀⣀⣠⠤⠚⠁                        ⠈⠲⠤⣀⣀⡀
 0.0 ┼───────────────────────────────────────
          0.0       2.0        4.0       6.0
""",  #634 (line in Coconut source)
    "plotly-distplot": """

                  Distribution
 3.0 │           ████ ███ ███ ███            ██
     │           ████ ███ ███ ███            ██series 0
     │           ████ ███ ███ ███            ██series 1
     │           ████ ███ ███ ███
 2.0 │           ████████ ███████
     │           ████████ ███████
     │           ████████ ███████
     │           ████████ ███████
 1.0 │           ████████████████
     │           ████████████████
     │           ████████████████
 0.0 │  ⣀⣀⣀⣀⡠⠤⠤⠒⠊████████████████⠒⠲⠤⠤⣄⣀⣀⣀⣀
     ┼───────────────────────────────────────
          0.0       2.0       4.0       6.0
""",  #652 (line in Coconut source)
    "plotly-error-bars": """

                Measurements ± CI
     │                                ⠤⢤⠤    ██
     │                                 ⢸     ██series 0
 6.0 │                 ⠠⢤⠤⠄            ⢹⠁    ██series 1
     │                  ⢼⠄     ⠒⡖⠂    ⠒⠚⠒
     │                 ⠠⠼⠤⠄    ⠐⡗
 4.0 │          ⠐⢲⠒            ⠤⠧⠄
     │           ⢼⠄
     │   ⣀⣀⣀    ⠠⠼⠤
     │   ⢀⣇
 2.0 │   ⣀⣇⣀
     ┼───────────────────────────────────────
                2.0            4.0
""",  #668 (line in Coconut source)
    "plotly-funnel": """

                    Sales funnel
     │ ███████████████████████████████████████   ██
 0.0 │ ███████████████████████████████████████   ██series 0
     │ ███████████████████████████████████████
     │ █████████████████████████████
     │ ███████████████████
 2.0 │ ███████████████████
     │ █████████
     │ █████████
     │ █████
 4.0 │ █████
     ┼───────────────────────────────────────────
      0.0               500.0              1000.0
""",  #684 (line in Coconut source)
    "plotly-heatmap-annotated": """

                 Annotated heatmap
     │███████████████████████████████████████
 4.0 │██-0.4█████0.1████0.4█████0.6█████0.5██
     │███████████████████████████████████████
     │███0.1█████0.6████0.9█████1.1█████1.0██
     │███████████████████████████████████████
     │███████████████████████████████████████
 2.0 │███0.5█████1.0████1.4█████1.5█████1.4██
     │███████████████████████████████████████
     │███0.9█████1.4████1.7█████1.9█████1.8██
     │███████████████████████████████████████
     │███1.0█████1.5████1.8█████2.0█████1.9██
 0.0 │███████████████████████████████████████
     ┼─────────────────────────────────────────
         0.0            2.0             4.0
""",  #702 (line in Coconut source)
    "plotly-heatmap": """

                      Heatmap
     │███████████████████████████████████████
 4.0 │███████████████████████████████████████
     │███████████████████████████████████████
     │███████████████████████████████████████
     │███████████████████████████████████████
     │███████████████████████████████████████
 2.0 │███████████████████████████████████████
     │███████████████████████████████████████
     │███████████████████████████████████████
     │███████████████████████████████████████
     │███████████████████████████████████████
 0.0 │███████████████████████████████████████
     ┼─────────────────────────────────────────
         0.0            2.0             4.0
""",  #720 (line in Coconut source)
    "plotly-waterfall": """

                      Waterfall
00.0 │                            ████████████   ██
     │              ██████ ██████ ████████████   ██series 0
     │              ██████              ██████
     │        ████████████              ██████
     │        ██████                    ██████
00.0 │ ██████ ██████                    ██████
     │ ██████                           ██████
     │ ██████                           ██████
     │ ██████                           ██████
     │ ██████                           ██████
 0.0 ┼───────────────────────────────────────────
         0.0          2.0          4.0
""",  #736 (line in Coconut source)
    "polar-rose": """

           Polar rose
                             ██
         2.0⣀⣤⠶⠶⠶⠶⠶⢦⣄⡀       ██r = |sin(
         ⢀⢔⢟⠉       ⡨⠽⢷⡢⡀
        ⣠⡾⠕⠬⣆     ⢠⠊   ⢫⠺⣄
       ⡰⡝   ⠈⢗⡄⣀⣀⣠⣃    ⡸ ⠱⣇
      ⢠⡟⠱⡀   ⡜⢏⢢ ⡎ ⠉⢢ ⢠⠃  ⢫⡆
     ⢀⡷⠁ ⠱⡀⢀⠎ ⠈⢎⣆⠇   ⡵⡁ ⢀⣀⠤0.0
     ⢸⡇   ⠈⡞⢄⡀ ⠈⢿⣀⡠⣔⡪⠤⢳⠉⠁  ⢸⡇
     ⢸⡇    ⡇⢀⡨⠭⠕⣺0.0  0.5  1.0
     ⢸⡇   ⡠⠵⡁ ⢀⠔⡿⡀ ⠑⠢⣀⠎    ⢸⡇
      ⢿⡀⢀⠎  ⠣⡠⠃⢰⠁⡇  ⢀⠜⢕⢄⡀ ⢠⡻
      ⠘⡵⡎  ⢀⠎⠉⡢⢇⣀⣣⡠⠔⠉  ⡇⠈⢢⣷⠁
       ⠘⣿⣀⡔⢁⡠⠜    ⢇    ⢸⢀⢮6.0
       4.0⡭⡁      ⠈⠢⡀⢀⣀⡮⡞⠁
          ⠈⠪⢦⡤⢄⣀⡀ ⣀⣀⠬⣕⠕⠉
             ⠈⠉⠑⠚⠛⠒⠉⠉
""",  #756 (line in Coconut source)
    "primitives": """
 ████
 ████       Primitives
 ████      ⢠⣦
           ⠹⡿⠁       ⢀⡇
                   ⣀⣒⠮⠄
    ⣀⠤⠔⠊⠉⠑⠒⠒⠢⠤⠤⠒⠒⠉⠉
  ⠒⠉
""",  #765 (line in Coconut source)
    "scatter-basic": """

                    Random points
     │                                       ⢀⣄  ██
     │                                       ⢀⣅  ██A
15.0 │                                        ⠁  ██B
     │
     │
     │
10.0 │                              ⠺⠂
     │                              ⠺⠂
     │
     │                    ⢀
     │                    ⠙⠁
 5.0 │                    ⣠⡀
     │          ⢀⣄        ⠈
     │           ⠁
     │ ⢴⠄       ⠠⡦
 0.0 │ ⢴⠄
     ┼───────────────────────────────────────────
      0.0       1.0      2.0       3.0       4.0
"""}  #787 (line in Coconut source)
