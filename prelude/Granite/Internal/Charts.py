#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x7eeec283

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../prelude-source/Granite/Internal/Charts.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Granite.Internal.Charts: the quick charts that are made of a `Chart`'s layers.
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



from prelude.base.types import Just  #5 (line in Coconut source)
from prelude.base.types import nothing  #5 (line in Coconut source)
from prelude.Granite.Data.Frame import ColCat  #6 (line in Coconut source)
from prelude.Granite.Data.Frame import ColNum  #6 (line in Coconut source)
from prelude.Granite.Data.Frame import Column  #6 (line in Coconut source)
from prelude.Granite.Data.Frame import DataFrame  #6 (line in Coconut source)
from prelude.Granite.Data.Frame import fromColumns  #6 (line in Coconut source)
from prelude.Granite.Internal.Types import Plot  #7 (line in Coconut source)
from prelude.Granite.Spec import AesDefaults  #8 (line in Coconut source)
from prelude.Granite.Spec import BinByCount  #8 (line in Coconut source)
from prelude.Granite.Spec import Chart  #8 (line in Coconut source)
from prelude.Granite.Spec import ColumnRef  #8 (line in Coconut source)
from prelude.Granite.Spec import Coord  #8 (line in Coconut source)
from prelude.Granite.Spec import CoordCartesian  #8 (line in Coconut source)
from prelude.Granite.Spec import CoordFlip  #8 (line in Coconut source)
from prelude.Granite.Spec import CoordPolar  #8 (line in Coconut source)
from prelude.Granite.Spec import Geom  #8 (line in Coconut source)
from prelude.Granite.Spec import GeomBar  #8 (line in Coconut source)
from prelude.Granite.Spec import GeomDensity  #8 (line in Coconut source)
from prelude.Granite.Spec import GeomErrorbar  #8 (line in Coconut source)
from prelude.Granite.Spec import GeomHistogram  #8 (line in Coconut source)
from prelude.Granite.Spec import GeomLine  #8 (line in Coconut source)
from prelude.Granite.Spec import GeomPoint  #8 (line in Coconut source)
from prelude.Granite.Spec import GeomRibbon  #8 (line in Coconut source)
from prelude.Granite.Spec import Layer  #8 (line in Coconut source)
from prelude.Granite.Spec import Mapping  #8 (line in Coconut source)
from prelude.Granite.Spec import PolarCCW  #8 (line in Coconut source)
from prelude.Granite.Spec import SizeChars  #8 (line in Coconut source)
from prelude.Granite.Spec import StatBin  #8 (line in Coconut source)
from prelude.Granite.Spec import StatIdentity  #8 (line in Coconut source)
from prelude.Granite.Spec import ThetaX  #8 (line in Coconut source)
from prelude.Granite.Spec import defLayer  #8 (line in Coconut source)


@_coconut_tco  #36 (line in Coconut source)
def _plot(  #36 (line in Coconut source)
    plot: Plot,  #37 (line in Coconut source)
    layers: _coconut.typing.Sequence[Layer],  #38 (line in Coconut source)
    frame: DataFrame=DataFrame(()),  #39 (line in Coconut source)
    coord: Coord=CoordCartesian()  #40 (line in Coconut source)
    ) -> Chart:  #41 (line in Coconut source)
    return _coconut_tail_call_of(Chart)(  #42 (line in Coconut source)
        chartData=frame,  #43 (line in Coconut source)
        chartLayers=layers,  #44 (line in Coconut source)
        chartCoord=coord,  #45 (line in Coconut source)
        chartTitle=Just(plot.plotTitle) if plot.plotTitle else nothing,  #46 (line in Coconut source)
        chartSize=SizeChars(plot.widthChars, plot.heightChars))  #47 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_plot)  #36 (line in Coconut source)


@_coconut_tco  #51 (line in Coconut source)
def _layer(geom: Geom, frame: DataFrame, alpha: _coconut.typing.Optional[float]=None, **columns: str) -> Layer:  #51 (line in Coconut source)
    """A layer with data of its own, and the columns of its mapping by their names."""  #52 (line in Coconut source)
    return _coconut_tail_call_of(defLayer(geom)._replace)(  #53 (line in Coconut source)
        layerData=Just(frame),  #54 (line in Coconut source)
        layerMapping=Mapping(  #55 (line in Coconut source)
            **{f"aes{field}": Just(ColumnRef(name)) for field, name in columns.items()}),  #56 (line in Coconut source)
        layerAesDef=AesDefaults(defAlpha=nothing if alpha is None else Just(alpha)))  #58 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_layer)  #51 (line in Coconut source)


@_coconut_tco  #62 (line in Coconut source)
def _frame(**columns: _coconut.typing.Sequence[float]) -> DataFrame:  #62 (line in Coconut source)
    return _coconut_tail_call_of(fromColumns)([(name, ColNum(xs)) for name, xs in columns.items()])  #63 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_frame)  #62 (line in Coconut source)


@_coconut_tco  #66 (line in Coconut source)
def areaChart(series: _coconut.typing.Sequence[(_coconut.typing.Tuple[str, _coconut.typing.Sequence[(_coconut.typing.Tuple[float, float])]])], plot: Plot) -> Chart:  #66 (line in Coconut source)
    """
    areaChart :: [(Text, [(Double, Double)])] -> … -> Chart
    """  #69 (line in Coconut source)
    return _coconut_tail_call_of(_plot)(  #70 (line in Coconut source)
        plot, [  #71 (line in Coconut source)
            layer  #73 (line in Coconut source)
            for name, points in series  #74 (line in Coconut source)
            for frame in [  #75 (line in Coconut source)
                _frame(  #76 (line in Coconut source)
                    x=[x for x, _ in points],  #77 (line in Coconut source)
                    y=[y for _, y in points],  #78 (line in Coconut source)
                    ymin=[0.0,] * len(points)),]  #79 (line in Coconut source)
            for layer in (  #82 (line in Coconut source)
                _layer(  #83 (line in Coconut source)
                    GeomRibbon(), frame, 0.35, X="x", Ymin="ymin", Ymax="y", Group=name),  #84 (line in Coconut source)
                _layer(GeomLine(), frame, X="x", Y="y", Group=name))])  #86 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(areaChart)  #66 (line in Coconut source)


@_coconut_tco  #92 (line in Coconut source)
def ribbonChart(series: _coconut.typing.Sequence[(_coconut.typing.Tuple[str, _coconut.typing.Sequence[(_coconut.typing.Tuple[float, float, float])]])], plot: Plot) -> Chart:  #92 (line in Coconut source)
    """
    ribbonChart :: [(Text, [(Double, Double, Double)])] -> … -> Chart
    """  #95 (line in Coconut source)
    return _coconut_tail_call_of(_plot)(  #96 (line in Coconut source)
        plot, [  #97 (line in Coconut source)
            _layer(  #99 (line in Coconut source)
                GeomRibbon(),  #100 (line in Coconut source)
                _frame(  #101 (line in Coconut source)
                    x=[x for x, _, _ in points],  #102 (line in Coconut source)
                    ymin=[low for _, low, _ in points],  #103 (line in Coconut source)
                    ymax=[high for _, _, high in points]),  #104 (line in Coconut source)
                0.4,  #106 (line in Coconut source)
                X="x",  #107 (line in Coconut source)
                Ymin="ymin",  #108 (line in Coconut source)
                Ymax="ymax",  #109 (line in Coconut source)
                Group=name)  #110 (line in Coconut source)
            for name, points in series])  #112 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ribbonChart)  #92 (line in Coconut source)


@_coconut_tco  #117 (line in Coconut source)
def densityChart(series: _coconut.typing.Sequence[(_coconut.typing.Tuple[str, _coconut.typing.Sequence[float]])], plot: Plot) -> Chart:  #117 (line in Coconut source)
    """
    densityChart :: [(Text, [Double])] -> … -> Chart
    """  #120 (line in Coconut source)
    return _coconut_tail_call_of(_plot)(  #121 (line in Coconut source)
        plot, [  #122 (line in Coconut source)
            _layer(GeomDensity(), _frame(x=xs), X="x", Y="density", Group=name)  #124 (line in Coconut source)
            for name, xs in series])  #125 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(densityChart)  #117 (line in Coconut source)


@_coconut_tco  #130 (line in Coconut source)
def errorBarsChart(  #130 (line in Coconut source)
    series: _coconut.typing.Sequence[(_coconut.typing.Tuple[str, _coconut.typing.Sequence[(_coconut.typing.Tuple[float, float, float, float])]])],  #131 (line in Coconut source)
    plot: Plot  #132 (line in Coconut source)
    ) -> Chart:  #133 (line in Coconut source)
    """
    errorBarsChart :: [(Text, [(Double, Double, Double, Double)])] -> … -> Chart
    """  #136 (line in Coconut source)
    return _coconut_tail_call_of(_plot)(  #137 (line in Coconut source)
        plot, [  #138 (line in Coconut source)
            _layer(geom, frame, X="x", Y="y", Ymin="lo", Ymax="hi", Group=name)  #140 (line in Coconut source)
            for name, rows in series  #141 (line in Coconut source)
            for frame in [  #142 (line in Coconut source)
                _frame(  #143 (line in Coconut source)
                    x=[x for x, _, _, _ in rows],  #144 (line in Coconut source)
                    y=[y for _, y, _, _ in rows],  #145 (line in Coconut source)
                    lo=[low for _, _, low, _ in rows],  #146 (line in Coconut source)
                    hi=[high for _, _, _, high in rows]),]  #147 (line in Coconut source)
            for geom in (GeomErrorbar(), GeomPoint())])  #150 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(errorBarsChart)  #130 (line in Coconut source)


@_coconut_tco  #155 (line in Coconut source)
def funnelChart(stages: _coconut.typing.Sequence[(_coconut.typing.Tuple[str, float])], plot: Plot) -> Chart:  #155 (line in Coconut source)
    """
    funnelChart :: [(Text, Double)] -> … -> Chart
    """  #158 (line in Coconut source)
    return _coconut_tail_call_of(_bars)(  #159 (line in Coconut source)
        plot,  #160 (line in Coconut source)
        CoordFlip(), [  #161 (line in Coconut source)
            ("stage", ColCat([name for name, _ in stages])),  #163 (line in Coconut source)
            ("value", ColNum([v for _, v in stages]))])  #164 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(funnelChart)  #155 (line in Coconut source)


@_coconut_tco  #169 (line in Coconut source)
def _bars(plot: Plot, coord: Coord, columns: _coconut.typing.Sequence[(_coconut.typing.Tuple[str, Column])]) -> Chart:  #169 (line in Coconut source)
    """Bars of the second column by the first."""  #170 (line in Coconut source)
    return _coconut_tail_call_of(_plot)(  #171 (line in Coconut source)
        plot, [  #172 (line in Coconut source)
            defLayer(GeomBar())._replace(  #174 (line in Coconut source)
                layerMapping=Mapping(  #175 (line in Coconut source)
                    aesX=Just(ColumnRef(columns[0][0])),  #176 (line in Coconut source)
                    aesY=Just(ColumnRef(columns[1][0]))),  #177 (line in Coconut source)
                layerStat=StatIdentity()),],  #179 (line in Coconut source)
        fromColumns(columns),  #182 (line in Coconut source)
        coord)  #183 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_bars)  #169 (line in Coconut source)


@_coconut_tco  #187 (line in Coconut source)
def polarLineChart(series: _coconut.typing.Sequence[(_coconut.typing.Tuple[str, _coconut.typing.Sequence[(_coconut.typing.Tuple[float, float])]])], plot: Plot) -> Chart:  #187 (line in Coconut source)
    """
    polarLineChart :: [(Text, [(Double, Double)])] -> … -> Chart
    """  #190 (line in Coconut source)
    return _coconut_tail_call_of(_plot)(  #191 (line in Coconut source)
        plot, [  #192 (line in Coconut source)
            _layer(  #194 (line in Coconut source)
                GeomLine(),  #195 (line in Coconut source)
                _frame(theta=[t for t, _ in points], r=[r for _, r in points]),  #196 (line in Coconut source)
                X="theta",  #197 (line in Coconut source)
                Y="r",  #198 (line in Coconut source)
                Group=name)  #199 (line in Coconut source)
            for name, points in series],  #201 (line in Coconut source)
        coord=CoordPolar(ThetaX(), 0, PolarCCW()))  #203 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(polarLineChart)  #187 (line in Coconut source)


@_coconut_tco  #207 (line in Coconut source)
def waterfallChart(rows: _coconut.typing.Sequence[(_coconut.typing.Tuple[str, float, float])], plot: Plot) -> Chart:  #207 (line in Coconut source)
    """
    waterfallChart :: [(Text, Double, Double)] -> … -> Chart
    """  #210 (line in Coconut source)
    return _coconut_tail_call_of(_bars)(  #211 (line in Coconut source)
        plot,  #212 (line in Coconut source)
        CoordCartesian(), [  #213 (line in Coconut source)
            ("x", ColCat([name for name, _, _ in rows])),  #215 (line in Coconut source)
            ("y", ColNum([end for _, _, end in rows])),  #216 (line in Coconut source)
            ("__ybase", ColNum([start for _, start, _ in rows]))])  #217 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(waterfallChart)  #207 (line in Coconut source)


@_coconut_tco  #222 (line in Coconut source)
def distPlotChart(series: _coconut.typing.Sequence[(_coconut.typing.Tuple[str, _coconut.typing.Sequence[float]])], plot: Plot) -> Chart:  #222 (line in Coconut source)
    """
    distPlotChart :: [(Text, [Double])] -> … -> Chart
    -- a histogram with a density over it
    """  #226 (line in Coconut source)
    return _coconut_tail_call_of(_plot)(  #227 (line in Coconut source)
        plot, [  #228 (line in Coconut source)
            layer  #230 (line in Coconut source)
            for name, xs in series  #231 (line in Coconut source)
            for frame in [_frame(x=xs),]  #232 (line in Coconut source)
            for layer in (  #233 (line in Coconut source)
                _layer(  #234 (line in Coconut source)
                    GeomHistogram(), frame, 0.6, X="x", Y="count", Group=name  #235 (line in Coconut source)
                )._replace(layerStat=StatBin(BinByCount(20))),  #236 (line in Coconut source)
                _layer(GeomDensity(), frame, X="x", Y="density", Group=name))])  #237 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(distPlotChart)  #222 (line in Coconut source)


__all__ = [  #243 (line in Coconut source)
    "areaChart",  #244 (line in Coconut source)
    "densityChart",  #245 (line in Coconut source)
    "distPlotChart",  #246 (line in Coconut source)
    "errorBarsChart",  #247 (line in Coconut source)
    "funnelChart",  #248 (line in Coconut source)
    "polarLineChart",  #249 (line in Coconut source)
    "ribbonChart",  #250 (line in Coconut source)
    "waterfallChart"]  #251 (line in Coconut source)
