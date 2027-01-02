#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xae35e285

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../prelude-source/tests/vega_examples.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Some of the visualizations in the tests of Haskell's hvega, and the JSON it makes.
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



import json  #5 (line in Coconut source)

from prelude.base.types import Just  #7 (line in Coconut source)
from prelude.base.types import nothing  #7 (line in Coconut source)
_coconut_star_import_0 = _coconut_star_import(_coconut.globals(), "prelude.Graphics.Vega.VegaLite")  # NOQA (most of it is used)  #8 (line in Coconut source)
from prelude.Graphics.Vega.VegaLite import *  # NOQA (most of it is used)  #8 (line in Coconut source)
_coconut_star_import_0.finish()  # NOQA (most of it is used)  #8 (line in Coconut source)


@_coconut_tco  #11 (line in Coconut source)
def interaction_curhelp() -> VegaLite:  #11 (line in Coconut source)
    return _coconut_tail_call_of(toVegaLite)([  #11 (line in Coconut source)
        width(400),  #12 (line in Coconut source)
        configure(configuration(ViewStyle([ViewCursor(CText()),]))),  #13 (line in Coconut source)
        dataFromUrl(  #14 (line in Coconut source)
            "https://vega.github.io/vega-lite/data/stocks.csv",  #15 (line in Coconut source)
            [CSV(), Parse([("date", FoDate("")),])]),  #16 (line in Coconut source)
        transform(filter(FExpr("datum.symbol==='GOOG'"))),  #18 (line in Coconut source)
        selection(  #19 (line in Coconut source)
            select(  #20 (line in Coconut source)
                "myBrush",  #21 (line in Coconut source)
                Interval(),  #22 (line in Coconut source)
                [Encodings([ChX(),]), SelectionMark([SMCursor(CHelp()),])])),  #23 (line in Coconut source)
        encoding([  #26 (line in Coconut source)
            *position(X(), [PName("date"), PmType(Temporal())]),  #27 (line in Coconut source)
            *position(Y(), [PName("price"), PmType(Quantitative())])]),  #28 (line in Coconut source)
        mark(Line(), [])])  #30 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(interaction_curhelp)  #11 (line in Coconut source)


_EXPECTED_INTERACTION_CURHELP = r"""
{"$schema": "https://vega.github.io/schema/vega-lite/v4.json", "config": {"view":
{"cursor": "text"}}, "data": {"format": {"parse": {"date": "date"}, "type": "csv"},
"url": "https://vega.github.io/vega-lite/data/stocks.csv"}, "encoding": {"x":
{"field": "date", "type": "temporal"}, "y": {"field": "price", "type":
"quantitative"}}, "mark": "line", "selection": {"myBrush": {"encodings": ["x"],
"mark": {"cursor": "help"}, "type": "interval"}}, "transform": [{"filter":
"datum.symbol==='GOOG'"}], "width": 400}
"""  #42 (line in Coconut source)


@_coconut_tco  #45 (line in Coconut source)
def geo_graticule2() -> VegaLite:  #45 (line in Coconut source)
    return _coconut_tail_call_of(toVegaLite)([  #45 (line in Coconut source)
        width(300),  #46 (line in Coconut source)
        height(300),  #47 (line in Coconut source)
        projection([PrType(Orthographic()), PrRotate(-42, -30, 0)]),  #48 (line in Coconut source)
        layer([  #49 (line in Coconut source)
            asSpec([sphere, mark(Geoshape(), [MFill("aliceblue"),])]),  #50 (line in Coconut source)
            asSpec([  #51 (line in Coconut source)
                graticule([GrExtent((0, 0), (90, 90)), GrStep((2, 2)), GrPrecision(2)]),  #52 (line in Coconut source)
                mark(Geoshape(), [MFilled(False), MStrokeWidth(0.3)])])])])  #53 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(geo_graticule2)  #45 (line in Coconut source)


_EXPECTED_GEO_GRATICULE2 = r"""
{"$schema": "https://vega.github.io/schema/vega-lite/v4.json", "height": 300,
"layer": [{"data": {"sphere": true}, "mark": {"fill": "aliceblue", "type":
"geoshape"}}, {"data": {"graticule": {"extent": [[0, 0], [90, 90]], "precision": 2,
"step": [2, 2]}}, "mark": {"filled": false, "strokeWidth": 0.3, "type":
"geoshape"}}], "projection": {"rotate": [-42, -30, 0], "type": "orthographic"},
"width": 300}
"""  #66 (line in Coconut source)


@_coconut_tco  #69 (line in Coconut source)
def conditional_axisdatecondition1() -> VegaLite:  #69 (line in Coconut source)
    return _coconut_tail_call_of(toVegaLite)([  #69 (line in Coconut source)
        width(600),  #70 (line in Coconut source)
        dataFromUrl("https://vega.github.io/vega-lite/data/cars.json", []),  #71 (line in Coconut source)
        encoding([  #72 (line in Coconut source)
            *position(X(), [  #73 (line in Coconut source)
                PName("Year"),  #74 (line in Coconut source)
                PmType(Temporal()),  #75 (line in Coconut source)
                PTimeUnit(TU(Year())),  #76 (line in Coconut source)
                PAxis([AxDataCondition(  #77 (line in Coconut source)
                    FilterOpTrans(  #78 (line in Coconut source)
                        MTimeUnit(TU(MonthDate())),  #79 (line in Coconut source)
                        FEqual("value", DateTime([DTMonth(Jan()), DTDate(1)]))),  #80 (line in Coconut source)
                    CAxGridWidth(4, 1)),])]),  #82 (line in Coconut source)
            *position(  #85 (line in Coconut source)
                Y(),  #86 (line in Coconut source)
                [PName("Miles_per_Gallon"), PmType(Quantitative()), PScale([SZero(False),])])]),  #87 (line in Coconut source)
        mark(ErrorBand(), [MExtent(Iqr()), MInterpolate(Monotone()), MBorders([])])])  #90 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(conditional_axisdatecondition1)  #69 (line in Coconut source)


_EXPECTED_CONDITIONAL_AXISDATECONDITION1 = r"""
{"$schema": "https://vega.github.io/schema/vega-lite/v4.json", "data": {"url":
"https://vega.github.io/vega-lite/data/cars.json"}, "encoding": {"x": {"axis":
{"gridWidth": {"condition": {"test": {"equal": {"date": 1, "month": "Jan"}, "field":
"value", "timeUnit": "monthdate"}, "value": 4}, "value": 1}}, "field": "Year",
"timeUnit": "year", "type": "temporal"}, "y": {"field": "Miles_per_Gallon", "scale":
{"zero": false}, "type": "quantitative"}}, "mark": {"borders": true, "extent":
"iqr", "interpolate": "monotone", "type": "errorband"}, "width": 600}
"""  #102 (line in Coconut source)


@_coconut_tco  #105 (line in Coconut source)
def position_position5() -> VegaLite:  #105 (line in Coconut source)
    return _coconut_tail_call_of(toVegaLite)([  #105 (line in Coconut source)
        dataFromColumns([], dataColumn("empty", Numbers([0,]))),  #106 (line in Coconut source)
        mark(Bar(), [MX(150), MY(150), MX2(200), MY2(200)])])  #107 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(position_position5)  #105 (line in Coconut source)


_EXPECTED_POSITION_POSITION5 = r"""
{"$schema": "https://vega.github.io/schema/vega-lite/v4.json", "data": {"values":
[{"empty": 0}]}, "mark": {"type": "bar", "x": 150, "x2": 200, "y": 150, "y2": 200}}
"""  #114 (line in Coconut source)


@_coconut_tco  #117 (line in Coconut source)
def legend_corners1() -> VegaLite:  #117 (line in Coconut source)
    return _coconut_tail_call_of(toVegaLite)([  #117 (line in Coconut source)
        configure(configuration(LegendStyle([  #118 (line in Coconut source)
            LeSymbolStrokeWidth(1),  #119 (line in Coconut source)
            LeSymbolStrokeColor(""),  #120 (line in Coconut source)
            LeRowPadding(15),  #121 (line in Coconut source)
            LeTitlePadding(20),  #122 (line in Coconut source)
            LeStrokeColor("orange"),  #123 (line in Coconut source)
            LeStrokeWidth(2),  #124 (line in Coconut source)
            LePadding(30),  #125 (line in Coconut source)
            LeStrokeDash([4, 2, 6, 1]),  #126 (line in Coconut source)
            LeCornerRadius(5),  #127 (line in Coconut source)
            LeFillColor("pink"),  #128 (line in Coconut source)
            LeLabelOpacity(0.6),  #129 (line in Coconut source)
            LeLabelFontSize(20),  #130 (line in Coconut source)
            LeLabelColor("fireBrick"),  #131 (line in Coconut source)
            LeLabelFontWeight(W600()),  #132 (line in Coconut source)
            LeLabelBaseline(AlignTop()),  #133 (line in Coconut source)
            LeLabelAlign(AlignRight()),  #134 (line in Coconut source)
            LeLabelOverlap(OGreedy())]))),  #135 (line in Coconut source)
        width(300),  #137 (line in Coconut source)
        height(300),  #138 (line in Coconut source)
        dataFromUrl("https://vega.github.io/vega-lite/data/cars.json", []),  #139 (line in Coconut source)
        encoding([  #140 (line in Coconut source)
            *position(X(), [PName("Horsepower"), PmType(Quantitative())]),  #141 (line in Coconut source)
            *position(Y(), [PName("Miles_per_Gallon"), PmType(Quantitative())]),  #142 (line in Coconut source)
            *color([MName("Origin"), MmType(Nominal())]),  #143 (line in Coconut source)
            *size([MName("Horsepower"), MmType(Quantitative())]),  #144 (line in Coconut source)
            *opacity([MName("Weight_in_lbs"), MmType(Quantitative())])]),  #145 (line in Coconut source)
        mark(Circle(), [])])  #147 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(legend_corners1)  #117 (line in Coconut source)


_EXPECTED_LEGEND_CORNERS1 = r"""
{"$schema": "https://vega.github.io/schema/vega-lite/v4.json", "config": {"legend":
{"cornerRadius": 5, "fillColor": "pink", "labelAlign": "right", "labelBaseline":
"top", "labelColor": "fireBrick", "labelFontSize": 20, "labelFontWeight": 600,
"labelOpacity": 0.6, "labelOverlap": "greedy", "padding": 30, "rowPadding": 15,
"strokeColor": "orange", "strokeDash": [4, 2, 6, 1], "strokeWidth": 2,
"symbolStrokeColor": null, "symbolStrokeWidth": 1, "titlePadding": 20}}, "data":
{"url": "https://vega.github.io/vega-lite/data/cars.json"}, "encoding": {"color":
{"field": "Origin", "type": "nominal"}, "opacity": {"field": "Weight_in_lbs",
"type": "quantitative"}, "size": {"field": "Horsepower", "type": "quantitative"},
"x": {"field": "Horsepower", "type": "quantitative"}, "y": {"field":
"Miles_per_Gallon", "type": "quantitative"}}, "height": 300, "mark": "circle",
"width": 300}
"""  #164 (line in Coconut source)


@_coconut_tco  #167 (line in Coconut source)
def facet_trellisareaseattle() -> VegaLite:  #167 (line in Coconut source)
    return _coconut_tail_call_of(toVegaLite)([  #167 (line in Coconut source)
        description("Average temps in Seattle, by hour"),  #168 (line in Coconut source)
        title("Seattle Annual Temperatures", []),  #169 (line in Coconut source)
        dataFromUrl("https://vega.github.io/vega-lite/data/seattle-temps.csv", []),  #170 (line in Coconut source)
        transform(calculateAs("(hours(datum.date) + 18) % 24", "order")),  #171 (line in Coconut source)
        spacing(1),  #172 (line in Coconut source)
        configure(configuration(Axis([Grid(False), Domain(False)]))),  #173 (line in Coconut source)
        facet([RowBy([  #174 (line in Coconut source)
            FName("date"),  #175 (line in Coconut source)
            FmType(Nominal()),  #176 (line in Coconut source)
            FTimeUnit(TU(Hours())),  #177 (line in Coconut source)
            FSort([ByFieldOp("order", Max()),]),  #178 (line in Coconut source)
            FHeader([  #179 (line in Coconut source)
                HLabelAngle(0),  #180 (line in Coconut source)
                HLabelPadding(2),  #181 (line in Coconut source)
                HTitlePadding(-4),  #182 (line in Coconut source)
                HLabelAlign(AlignLeft()),  #183 (line in Coconut source)
                HLabelExpr(  #184 (line in Coconut source)
                    "hours(datum.value) == 0 ? 'Midnight' : hours(datum.value) == 12 ? 'Noon' : timeFormat(datum.value, '%I:%M %p')")])]),]),  #185 (line in Coconut source)
        specification(asSpec([  #189 (line in Coconut source)
            width(800),  #190 (line in Coconut source)
            height(25),  #191 (line in Coconut source)
            viewBackground([VBNoStroke(),]),  #192 (line in Coconut source)
            mark(Area(), []),  #193 (line in Coconut source)
            encoding([  #194 (line in Coconut source)
                *position(X(), [  #195 (line in Coconut source)
                    PName("date"),  #196 (line in Coconut source)
                    PmType(Temporal()),  #197 (line in Coconut source)
                    PTitle("Month"),  #198 (line in Coconut source)
                    PAxis([AxFormat("%b"),])]),  #199 (line in Coconut source)
                *position(Y(), [  #201 (line in Coconut source)
                    PName("temp"),  #202 (line in Coconut source)
                    PmType(Quantitative()),  #203 (line in Coconut source)
                    PScale([SZero(False),]),  #204 (line in Coconut source)
                    PAxis([AxNoTitle(), AxLabels(False), AxTicks(False)])])])]))])  #205 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(facet_trellisareaseattle)  #167 (line in Coconut source)


_EXPECTED_FACET_TRELLISAREASEATTLE = r"""
{"$schema": "https://vega.github.io/schema/vega-lite/v4.json", "config": {"axis":
{"domain": false, "grid": false}}, "data": {"url":
"https://vega.github.io/vega-lite/data/seattle-temps.csv"}, "description":
"Average temps in Seattle, by hour", "facet": {"row": {"field": "date", "header":
{"labelAlign": "left", "labelAngle": 0, "labelExpr":
"hours(datum.value) == 0 ? 'Midnight' : hours(datum.value) == 12 ? 'Noon' : timeFormat(datum.value, '%I:%M %p')",
"labelPadding": 2, "titlePadding": -4}, "sort": {"field": "order", "op": "max"},
"timeUnit": "hours", "type": "nominal"}}, "spacing": 1, "spec": {"encoding": {"x":
{"axis": {"format": "%b"}, "field": "date", "title": "Month", "type": "temporal"},
"y": {"axis": {"labels": false, "ticks": false, "title": null}, "field": "temp",
"scale": {"zero": false}, "type": "quantitative"}}, "height": 25, "mark": "area",
"view": {"stroke": null}, "width": 800}, "title": "Seattle Annual Temperatures",
"transform": [{"as": "order", "calculate": "(hours(datum.date) + 18) % 24"}]}
"""  #226 (line in Coconut source)


@_coconut_tco  #229 (line in Coconut source)
def bar_baraxisspacesaving() -> VegaLite:  #229 (line in Coconut source)
    return _coconut_tail_call_of(toVegaLite)([  #229 (line in Coconut source)
        description("Bar Chart with a spacing-saving y-axis"),  #230 (line in Coconut source)
        dataFromUrl("https://vega.github.io/vega-lite/data/cars.json", []),  #231 (line in Coconut source)
        heightStep(50),  #232 (line in Coconut source)
        mark(Bar(), [MYOffset(5), MCornerRadiusEnd(2)]),  #233 (line in Coconut source)
        encoding([  #234 (line in Coconut source)
            *position(  #235 (line in Coconut source)
                X(), [PAggregate(Count()), PmType(Quantitative()), PAxis([AxGrid(False),])]),  #236 (line in Coconut source)
            *position(Y(), [  #238 (line in Coconut source)
                PName("Origin"),  #239 (line in Coconut source)
                PmType(Nominal()),  #240 (line in Coconut source)
                PScale([SPadding(0),]),  #241 (line in Coconut source)
                PBand(0.5),  #242 (line in Coconut source)
                PAxis([  #243 (line in Coconut source)
                    AxBandPosition(0),  #244 (line in Coconut source)
                    AxGrid(True),  #245 (line in Coconut source)
                    AxDomain(False),  #246 (line in Coconut source)
                    AxTicks(False),  #247 (line in Coconut source)
                    AxLabelAlign(AlignLeft()),  #248 (line in Coconut source)
                    AxLabelBaseline(AlignMiddle()),  #249 (line in Coconut source)
                    AxLabelPadding(-5),  #250 (line in Coconut source)
                    AxLabelOffset(-15),  #251 (line in Coconut source)
                    AxTitleX(5),  #252 (line in Coconut source)
                    AxTitleY(-5),  #253 (line in Coconut source)
                    AxTitleAngle(0),  #254 (line in Coconut source)
                    AxTitleAlign(AlignLeft())])])])])  #255 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bar_baraxisspacesaving)  #229 (line in Coconut source)


_EXPECTED_BAR_BARAXISSPACESAVING = r"""
{"$schema": "https://vega.github.io/schema/vega-lite/v4.json", "data": {"url":
"https://vega.github.io/vega-lite/data/cars.json"}, "description":
"Bar Chart with a spacing-saving y-axis", "encoding": {"x": {"aggregate": "count",
"axis": {"grid": false}, "type": "quantitative"}, "y": {"axis": {"bandPosition": 0,
"domain": false, "grid": true, "labelAlign": "left", "labelBaseline": "middle",
"labelOffset": -15, "labelPadding": -5, "ticks": false, "titleAlign": "left",
"titleAngle": 0, "titleX": 5, "titleY": -5}, "band": 0.5, "field": "Origin",
"scale": {"padding": 0}, "type": "nominal"}}, "height": {"step": 50}, "mark":
{"cornerRadiusEnd": 2, "type": "bar", "yOffset": 5}}
"""  #272 (line in Coconut source)


@_coconut_tco  #275 (line in Coconut source)
def config_titlecfg3() -> VegaLite:  #275 (line in Coconut source)
    return _coconut_tail_call_of(toVegaLite)([  #275 (line in Coconut source)
        configure(configuration(TitleStyle([  #276 (line in Coconut source)
            TAnchor(AEnd()),  #277 (line in Coconut source)
            TSubtitleColor("red"),  #278 (line in Coconut source)
            TSubtitleFont("serif"),  #279 (line in Coconut source)
            TSubtitleFontSize(10),  #280 (line in Coconut source)
            TSubtitleFontStyle("italic"),  #281 (line in Coconut source)
            TSubtitleFontWeight(W900()),  #282 (line in Coconut source)
            TSubtitleLineHeight(18),  #283 (line in Coconut source)
            TSubtitlePadding(60),  #284 (line in Coconut source)
            TLineHeight(20),  #285 (line in Coconut source)
            TdX(-30),  #286 (line in Coconut source)
            TdY(10)]))),  #287 (line in Coconut source)
        title("Car\nScatter", [TSubtitle("A subtitle\nalso over two lines"),]),  #289 (line in Coconut source)
        dataFromUrl("https://vega.github.io/vega-lite/data/cars.json", []),  #290 (line in Coconut source)
        width(200),  #291 (line in Coconut source)
        height(200),  #292 (line in Coconut source)
        mark(Circle(), []),  #293 (line in Coconut source)
        encoding([  #294 (line in Coconut source)
            *position(X(), [PName("Horsepower"), PmType(Quantitative())]),  #295 (line in Coconut source)
            *position(Y(), [PName("Miles_per_Gallon"), PmType(Quantitative())])])])  #296 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(config_titlecfg3)  #275 (line in Coconut source)


_EXPECTED_CONFIG_TITLECFG3 = r"""
{"$schema": "https://vega.github.io/schema/vega-lite/v4.json", "config": {"title":
{"anchor": "end", "dx": -30, "dy": 10, "lineHeight": 20, "subtitleColor": "red",
"subtitleFont": "serif", "subtitleFontSize": 10, "subtitleFontStyle": "italic",
"subtitleFontWeight": 900, "subtitleLineHeight": 18, "subtitlePadding": 60}},
"data": {"url": "https://vega.github.io/vega-lite/data/cars.json"}, "encoding":
{"x": {"field": "Horsepower", "type": "quantitative"}, "y": {"field":
"Miles_per_Gallon", "type": "quantitative"}}, "height": 200, "mark": "circle",
"title": {"subtitle": ["A subtitle", "also over two lines"], "text": ["Car",
"Scatter"]}, "width": 200}
"""  #311 (line in Coconut source)


@_coconut_tco  #314 (line in Coconut source)
def geo_geo5() -> VegaLite:  #314 (line in Coconut source)
    return _coconut_tail_call_of(toVegaLite)([  #314 (line in Coconut source)
        configure(configuration(ViewStyle([ViewNoStroke(),]))),  #315 (line in Coconut source)
        description(  #316 (line in Coconut source)
            "Population per state, engineers per state, and hurricanes per state"),  #317 (line in Coconut source)
        repeat([RowFields(["population", "engineers", "hurricanes"]),]),  #319 (line in Coconut source)
        resolve(resolution(RScale([(ChColor(), Independent()),]))),  #320 (line in Coconut source)
        specification(asSpec([  #321 (line in Coconut source)
            width(500),  #322 (line in Coconut source)
            height(300),  #323 (line in Coconut source)
            dataFromUrl(  #324 (line in Coconut source)
                "https://vega.github.io/vega-lite/data/population_engineers_hurricanes.csv", []),  #325 (line in Coconut source)
            transform(lookup(  #328 (line in Coconut source)
                "id",  #329 (line in Coconut source)
                dataFromUrl(  #330 (line in Coconut source)
                    "https://vega.github.io/vega-lite/data/us-10m.json",  #331 (line in Coconut source)
                    [TopojsonFeature("states"),]),  #332 (line in Coconut source)
                "id",  #334 (line in Coconut source)
                LuAs("geo"))),  #335 (line in Coconut source)
            projection([PrType(AlbersUsa()),]),  #337 (line in Coconut source)
            mark(Geoshape(), []),  #338 (line in Coconut source)
            encoding([  #339 (line in Coconut source)
                *shape([MName("geo"), MmType(GeoFeature())]),  #340 (line in Coconut source)
                *color([MRepeat(Row()), MmType(Quantitative()), MSort([Descending(),])])])]))])  #341 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(geo_geo5)  #314 (line in Coconut source)


_EXPECTED_GEO_GEO5 = r"""
{"$schema": "https://vega.github.io/schema/vega-lite/v4.json", "config": {"view":
{"stroke": null}}, "description":
"Population per state, engineers per state, and hurricanes per state", "repeat":
{"row": ["population", "engineers", "hurricanes"]}, "resolve": {"scale": {"color":
"independent"}}, "spec": {"data": {"url":
"https://vega.github.io/vega-lite/data/population_engineers_hurricanes.csv"},
"encoding": {"color": {"field": {"repeat": "row"}, "sort": "descending", "type":
"quantitative"}, "shape": {"field": "geo", "type": "geojson"}}, "height": 300,
"mark": "geoshape", "projection": {"type": "albersUsa"}, "transform": [{"as": "geo",
"from": {"data": {"format": {"feature": "states", "type": "topojson"}, "url":
"https://vega.github.io/vega-lite/data/us-10m.json"}, "key": "id"}, "lookup":
"id"}], "width": 500}}
"""  #360 (line in Coconut source)


@_coconut_tco  #363 (line in Coconut source)
def composite_boxplot3() -> VegaLite:  #363 (line in Coconut source)
    return _coconut_tail_call_of(toVegaLite)([  #363 (line in Coconut source)
        dataFromUrl("https://vega.github.io/vega-lite/data/population.json", []),  #364 (line in Coconut source)
        mark(Boxplot(), [  #365 (line in Coconut source)
            MExtent(IqrScale(0.5)),  #366 (line in Coconut source)
            MBox([MColor("firebrick"),]),  #367 (line in Coconut source)
            MOutliers([MColor("black"), MStrokeWidth(0.3), MSize(10)]),  #368 (line in Coconut source)
            MMedian([MSize(18), MFill("black"), MStrokeWidth(0)]),  #369 (line in Coconut source)
            MRule([MStrokeWidth(0.4),]),  #370 (line in Coconut source)
            MTicks([MSize(8),])]),  #371 (line in Coconut source)
        encoding([  #373 (line in Coconut source)
            *position(X(), [PName("age"), PmType(Ordinal())]),  #374 (line in Coconut source)
            *position(  #375 (line in Coconut source)
                Y(),  #376 (line in Coconut source)
                [PName("people"), PmType(Quantitative()), PAxis([AxTitle("Population"),])])])])  #377 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(composite_boxplot3)  #363 (line in Coconut source)


_EXPECTED_COMPOSITE_BOXPLOT3 = r"""
{"$schema": "https://vega.github.io/schema/vega-lite/v4.json", "data": {"url":
"https://vega.github.io/vega-lite/data/population.json"}, "encoding": {"x":
{"field": "age", "type": "ordinal"}, "y": {"axis": {"title": "Population"}, "field":
"people", "type": "quantitative"}}, "mark": {"box": {"color": "firebrick"},
"extent": 0.5, "median": {"fill": "black", "size": 18, "strokeWidth": 0},
"outliers": {"color": "black", "size": 10, "strokeWidth": 0.3}, "rule":
{"strokeWidth": 0.4}, "ticks": {"size": 8}, "type": "boxplot"}}
"""  #391 (line in Coconut source)


@_coconut_tco  #394 (line in Coconut source)
def advanced_transform1() -> VegaLite:  #394 (line in Coconut source)
    return _coconut_tail_call_of(toVegaLite)([  #394 (line in Coconut source)
        description("Cumulative Frequency Distribution"),  #395 (line in Coconut source)
        width(500),  #396 (line in Coconut source)
        dataFromUrl(  #397 (line in Coconut source)
            "https://gicentre.github.io/data/putneyAirQuality2018.csv",  #398 (line in Coconut source)
            [Parse([("NOX", FoNumber()),]),]),  #399 (line in Coconut source)
        transform(  #401 (line in Coconut source)
            window(  #402 (line in Coconut source)
                [([WAggregateOp(Count()),], "cumulativeCount"),], [WSort([WAscending("NOX"),]),])),  #403 (line in Coconut source)
        encoding([  #406 (line in Coconut source)
            *position(  #407 (line in Coconut source)
                X(),  #408 (line in Coconut source)
                [PName("NOX"), PmType(Quantitative()), PTitle("NOX concentration (μg/㎥)")]),  #409 (line in Coconut source)
            *position(Y(), [PName("cumulativeCount"), PmType(Quantitative())])]),  #411 (line in Coconut source)
        mark(Area(), [  #413 (line in Coconut source)
            MFillOpacity(0.5),  #414 (line in Coconut source)
            MFillGradient(  #415 (line in Coconut source)
                GrLinear(),  #416 (line in Coconut source)
                [(0, "white"), (1, "black")],  #417 (line in Coconut source)
                [GrX1(0), GrX2(1), GrY1(1), GrY2(1)]),  #418 (line in Coconut source)
            MStroke("orange"),  #420 (line in Coconut source)
            MStrokeWidth(2),  #421 (line in Coconut source)
            MStrokeOpacity(0.8),  #422 (line in Coconut source)
            MStrokeDash([10, 6, 6, 6]),  #423 (line in Coconut source)
            MStrokeDashOffset(5),  #424 (line in Coconut source)
            MStrokeGradient(  #425 (line in Coconut source)
                GrLinear(),  #426 (line in Coconut source)
                [(0, "orange"), (0.5, "green"), (1, "purple")], [])])])  #427 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(advanced_transform1)  #394 (line in Coconut source)


_EXPECTED_ADVANCED_TRANSFORM1 = r"""
{"$schema": "https://vega.github.io/schema/vega-lite/v4.json", "data": {"format":
{"parse": {"NOX": "number"}}, "url":
"https://gicentre.github.io/data/putneyAirQuality2018.csv"}, "description":
"Cumulative Frequency Distribution", "encoding": {"x": {"field": "NOX", "title":
"NOX concentration (μg/㎥)", "type": "quantitative"}, "y": {"field":
"cumulativeCount", "type": "quantitative"}}, "mark": {"fill": {"gradient": "linear",
"stops": [{"color": "white", "offset": 0}, {"color": "black", "offset": 1}], "x1":
0, "x2": 1, "y1": 1, "y2": 1}, "fillOpacity": 0.5, "stroke": {"gradient": "linear",
"stops": [{"color": "orange", "offset": 0}, {"color": "green", "offset": 0.5},
{"color": "purple", "offset": 1}]}, "strokeDash": [10, 6, 6, 6], "strokeDashOffset":
5, "strokeOpacity": 0.8, "strokeWidth": 2, "type": "area"}, "transform": [{"sort":
[{"field": "NOX", "order": "ascending"}], "window": [{"as": "cumulativeCount", "op":
"count"}]}], "width": 500}
"""  #448 (line in Coconut source)


@_coconut_tco  #451 (line in Coconut source)
def scale_scale7() -> VegaLite:  #451 (line in Coconut source)
    return _coconut_tail_call_of(toVegaLite)([  #451 (line in Coconut source)
        dataFromColumns([],  #452 (line in Coconut source)
            dataColumn(  #454 (line in Coconut source)
                "r",  #455 (line in Coconut source)
                Numbers([100, 200, 300, 400, 500, 600, 700, 800, 900, 1000]))),  #456 (line in Coconut source)
        mark(Point(), []),  #459 (line in Coconut source)
        encoding(size([  #460 (line in Coconut source)
            MName("r"),  #461 (line in Coconut source)
            MmType(Quantitative()),  #462 (line in Coconut source)
            MScale([SRange(RPair(0, 80000)), SType(ScPow()), SExponent(2)]),  #463 (line in Coconut source)
            MLegend([])]))])  #464 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(scale_scale7)  #451 (line in Coconut source)


_EXPECTED_SCALE_SCALE7 = r"""
{"$schema": "https://vega.github.io/schema/vega-lite/v4.json", "data": {"values":
[{"r": 100}, {"r": 200}, {"r": 300}, {"r": 400}, {"r": 500}, {"r": 600}, {"r": 700},
{"r": 800}, {"r": 900}, {"r": 1000}]}, "encoding": {"size": {"field": "r", "legend":
null, "scale": {"exponent": 2, "range": [0, 80000], "type": "pow"}, "type":
"quantitative"}}, "mark": "point"}
"""  #475 (line in Coconut source)


@_coconut_tco  #478 (line in Coconut source)
def conditional_selectionheatmap() -> VegaLite:  #478 (line in Coconut source)
    return _coconut_tail_call_of(toVegaLite)([  #478 (line in Coconut source)
        dataFromColumns([], [  #479 (line in Coconut source)
            *dataColumn("count", Numbers([13, 0, 0, 0, 10, 6, 0, 0, 9])),  #480 (line in Coconut source)
            *dataColumn(  #481 (line in Coconut source)
                "actual",  #482 (line in Coconut source)
                Strings(["A", "A", "A", "B", "B", "B", "C", "C", "C"])),  #483 (line in Coconut source)
            *dataColumn(  #485 (line in Coconut source)
                "predicted",  #486 (line in Coconut source)
                Strings(["A", "B", "C", "A", "B", "C", "A", "B", "C"]))]),  #487 (line in Coconut source)
        selection(select("highlight", Single(), [])),  #490 (line in Coconut source)
        encoding([  #491 (line in Coconut source)
            *position(X(), [PName("predicted"), PmType(Nominal())]),  #492 (line in Coconut source)
            *position(Y(), [PName("actual"), PmType(Nominal())]),  #493 (line in Coconut source)
            *fill([MName("count"), MmType(Quantitative())]),  #494 (line in Coconut source)
            *stroke(  #495 (line in Coconut source)
                [MDataCondition([(  #496 (line in Coconut source)
                        And(  #498 (line in Coconut source)
                            Selection("highlight"),  #499 (line in Coconut source)
                            Expr("length(data(\"highlight_store\"))")),  #500 (line in Coconut source)
                        [MString("black"),]),],  #502 (line in Coconut source)
                    [MNullValue(),]),]),  #504 (line in Coconut source)
            *opacity([  #507 (line in Coconut source)
                    MSelectionCondition(  #509 (line in Coconut source)
                        SelectionName("highlight"), [MNumber(1),], [MNumber(0.5),]),]),  #510 (line in Coconut source)
            *order([  #514 (line in Coconut source)
                    OSelectionCondition(  #516 (line in Coconut source)
                        SelectionName("highlight"), [ONumber(1),], [ONumber(0),]),])]),  #517 (line in Coconut source)
        mark(Rect(), [MStrokeWidth(2),]),  #522 (line in Coconut source)
        configure([  #523 (line in Coconut source)
            *configuration(ScaleStyle([SCBandPaddingInner(0), SCBandPaddingOuter(0)])),  #524 (line in Coconut source)
            *configuration(ViewStyle([ViewStep(40),])),  #525 (line in Coconut source)
            *configuration(RangeStyle([RRamp("yellowgreenblue"),])),  #526 (line in Coconut source)
            *configuration(Axis([Domain(False),]))])])  #527 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(conditional_selectionheatmap)  #478 (line in Coconut source)


_EXPECTED_CONDITIONAL_SELECTIONHEATMAP = r"""
{"$schema": "https://vega.github.io/schema/vega-lite/v4.json", "config": {"axis":
{"domain": false}, "range": {"ramp": {"scheme": "yellowgreenblue"}}, "scale":
{"bandPaddingInner": 0, "bandPaddingOuter": 0}, "view": {"step": 40}}, "data":
{"values": [{"actual": "A", "count": 13, "predicted": "A"}, {"actual": "A", "count":
0, "predicted": "B"}, {"actual": "A", "count": 0, "predicted": "C"}, {"actual": "B",
"count": 0, "predicted": "A"}, {"actual": "B", "count": 10, "predicted": "B"},
{"actual": "B", "count": 6, "predicted": "C"}, {"actual": "C", "count": 0,
"predicted": "A"}, {"actual": "C", "count": 0, "predicted": "B"}, {"actual": "C",
"count": 9, "predicted": "C"}]}, "encoding": {"fill": {"field": "count", "type":
"quantitative"}, "opacity": {"condition": {"selection": "highlight", "value": 1},
"value": 0.5}, "order": {"condition": {"selection": "highlight", "value": 1},
"value": 0}, "stroke": {"condition": {"test": {"and": [{"selection": "highlight"},
"length(data(\"highlight_store\"))"]}, "value": "black"}, "value": null}, "x":
{"field": "predicted", "type": "nominal"}, "y": {"field": "actual", "type":
"nominal"}}, "mark": {"strokeWidth": 2, "type": "rect"}, "selection": {"highlight":
{"type": "single"}}}
"""  #549 (line in Coconut source)


@_coconut_tco  #552 (line in Coconut source)
def bar_layer_bar_labels_grey() -> VegaLite:  #552 (line in Coconut source)
    return _coconut_tail_call_of(toVegaLite)([  #552 (line in Coconut source)
        width(200),  #553 (line in Coconut source)
        heightStep(16),  #554 (line in Coconut source)
        dataFromUrl("https://vega.github.io/vega-lite/data/movies.json", []),  #555 (line in Coconut source)
        encoding(position(Y(), [PName("Major_Genre"), PmType(Nominal()), PAxis([])])),  #556 (line in Coconut source)
        layer([  #557 (line in Coconut source)
            asSpec([  #558 (line in Coconut source)
                mark(Bar(), [MColor("#ddd"),]),  #559 (line in Coconut source)
                encoding(position(X(), [  #560 (line in Coconut source)
                    PAggregate(Mean()),  #561 (line in Coconut source)
                    PName("IMDB_Rating"),  #562 (line in Coconut source)
                    PmType(Quantitative()),  #563 (line in Coconut source)
                    PScale([SDomain(DNumbers([0, 10])),]),  #564 (line in Coconut source)
                    PTitle("Mean IMDB Ratings")]))]),  #565 (line in Coconut source)
            asSpec([  #568 (line in Coconut source)
                mark(Text(), [MAlign(AlignLeft()), MX(5)]),  #569 (line in Coconut source)
                encoding([  #570 (line in Coconut source)
                    *text([TName("Major_Genre"), TmType(Nominal())]),  #571 (line in Coconut source)
                    *detail([DAggregate(Count()), DmType(Quantitative())])])])])])  #572 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bar_layer_bar_labels_grey)  #552 (line in Coconut source)


_EXPECTED_BAR_LAYER_BAR_LABELS_GREY = r"""
{"$schema": "https://vega.github.io/schema/vega-lite/v4.json", "data": {"url":
"https://vega.github.io/vega-lite/data/movies.json"}, "encoding": {"y": {"axis":
null, "field": "Major_Genre", "type": "nominal"}}, "height": {"step": 16}, "layer":
[{"encoding": {"x": {"aggregate": "mean", "field": "IMDB_Rating", "scale":
{"domain": [0, 10]}, "title": "Mean IMDB Ratings", "type": "quantitative"}}, "mark":
{"color": "#ddd", "type": "bar"}}, {"encoding": {"detail": {"aggregate": "count",
"type": "quantitative"}, "text": {"field": "Major_Genre", "type": "nominal"}},
"mark": {"align": "left", "type": "text", "x": 5}}], "width": 200}
"""  #588 (line in Coconut source)


@_coconut_tco  #591 (line in Coconut source)
def viewcomposition_columns4() -> VegaLite:  #591 (line in Coconut source)
    return _coconut_tail_call_of(toVegaLite)([  #591 (line in Coconut source)
        configure(configuration(HeaderStyle([]))),  #592 (line in Coconut source)
        dataFromUrl("https://vega.github.io/vega-lite/data/population.json", []),  #593 (line in Coconut source)
        transform([  #594 (line in Coconut source)
            *filter(FExpr("datum.year == 2000")),  #595 (line in Coconut source)
            *calculateAs("datum.sex == 2 ? 'Female' : 'Male'", "gender")]),  #596 (line in Coconut source)
        encoding([  #598 (line in Coconut source)
            *column([  #599 (line in Coconut source)
                    FName("gender"),  #601 (line in Coconut source)
                    FmType(Nominal()),  #602 (line in Coconut source)
                    FHeader([  #603 (line in Coconut source)
                        HTitleFontSize(20),  #604 (line in Coconut source)
                        HTitleFontWeight(Normal()),  #605 (line in Coconut source)
                        HTitlePadding(-27),  #606 (line in Coconut source)
                        HLabelBaseline(AlignLineBottom()),  #607 (line in Coconut source)
                        HLabelFontSize(15),  #608 (line in Coconut source)
                        HLabelFontWeight(Bold()),  #609 (line in Coconut source)
                        HLabelLineHeight(14),  #610 (line in Coconut source)
                        HLabelPadding(40)]),  #611 (line in Coconut source)
                    FSpacing(0)]),  #613 (line in Coconut source)
            *position(X(), [PName("age"), PmType(Ordinal())]),  #616 (line in Coconut source)
            *position(Y(), [  #617 (line in Coconut source)
                PName("people"),  #618 (line in Coconut source)
                PmType(Quantitative()),  #619 (line in Coconut source)
                PAggregate(Sum()),  #620 (line in Coconut source)
                PAxis([AxTitle("Population"),])]),  #621 (line in Coconut source)
            *color([  #623 (line in Coconut source)
                    MName("gender"),  #625 (line in Coconut source)
                    MmType(Nominal()),  #626 (line in Coconut source)
                    MScale([SRange(RStrings(["#CC9933", "#3399CC"])),])])]),  #627 (line in Coconut source)
        mark(Bar(), []),  #631 (line in Coconut source)
        widthStep(17)])  #632 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(viewcomposition_columns4)  #591 (line in Coconut source)


_EXPECTED_VIEWCOMPOSITION_COLUMNS4 = r"""
{"$schema": "https://vega.github.io/schema/vega-lite/v4.json", "config": {"header":
{}}, "data": {"url": "https://vega.github.io/vega-lite/data/population.json"},
"encoding": {"color": {"field": "gender", "scale": {"range": ["#CC9933",
"#3399CC"]}, "type": "nominal"}, "column": {"field": "gender", "header":
{"labelBaseline": "line-bottom", "labelFontSize": 15, "labelFontWeight": "bold",
"labelLineHeight": 14, "labelPadding": 40, "titleFontSize": 20, "titleFontWeight":
"normal", "titlePadding": -27}, "spacing": 0, "type": "nominal"}, "x": {"field":
"age", "type": "ordinal"}, "y": {"aggregate": "sum", "axis": {"title":
"Population"}, "field": "people", "type": "quantitative"}}, "mark": "bar",
"transform": [{"filter": "datum.year == 2000"}, {"as": "gender", "calculate":
"datum.sex == 2 ? 'Female' : 'Male'"}], "width": {"step": 17}}
"""  #648 (line in Coconut source)


@_coconut_tco  #651 (line in Coconut source)
def data_impute2() -> VegaLite:  #651 (line in Coconut source)
    return _coconut_tail_call_of(toVegaLite)([  #651 (line in Coconut source)
        dataFromColumns([], [  #652 (line in Coconut source)
            *dataColumn("a", Numbers([0, 0, 1, 1, 2, 2, 3])),  #653 (line in Coconut source)
            *dataColumn("b", Numbers([28, 91, 43, 55, 81, 53, 19])),  #654 (line in Coconut source)
            *dataColumn("c", Numbers([0, 1, 0, 1, 0, 1, 0]))]),  #655 (line in Coconut source)
        transform(  #657 (line in Coconut source)
            impute(  #658 (line in Coconut source)
                "b", "a", [ImMethod(ImMean()), ImGroupBy(["c",]), ImFrame(Just(-2), Just(2))])),  #659 (line in Coconut source)
        mark(Line(), []),  #662 (line in Coconut source)
        encoding([  #663 (line in Coconut source)
            *position(  #664 (line in Coconut source)
                X(), [PName("a"), PmType(Quantitative()), PScale([SNice(NTickCount(1)),])]),  #665 (line in Coconut source)
            *position(Y(), [PName("b"), PmType(Quantitative())]),  #667 (line in Coconut source)
            *color([MName("c"), MmType(Nominal())])])])  #668 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(data_impute2)  #651 (line in Coconut source)


_EXPECTED_DATA_IMPUTE2 = r"""
{"$schema": "https://vega.github.io/schema/vega-lite/v4.json", "data": {"values":
[{"a": 0, "b": 28, "c": 0}, {"a": 0, "b": 91, "c": 1}, {"a": 1, "b": 43, "c": 0},
{"a": 1, "b": 55, "c": 1}, {"a": 2, "b": 81, "c": 0}, {"a": 2, "b": 53, "c": 1},
{"a": 3, "b": 19, "c": 0}]}, "encoding": {"color": {"field": "c", "type":
"nominal"}, "x": {"field": "a", "scale": {"nice": 1}, "type": "quantitative"}, "y":
{"field": "b", "type": "quantitative"}}, "mark": "line", "transform": [{"frame":
[-2, 2], "groupby": ["c"], "impute": "b", "key": "a", "method": "mean"}]}
"""  #681 (line in Coconut source)


@_coconut_tco  #684 (line in Coconut source)
def axis_axis6c() -> VegaLite:  #684 (line in Coconut source)
    return _coconut_tail_call_of(toVegaLite)([  #684 (line in Coconut source)
        configure([  #685 (line in Coconut source)
            *configuration(  #686 (line in Coconut source)
                AxisQuantitative(AxXY(), [  #687 (line in Coconut source)
                    DomainColor("orange"),  #688 (line in Coconut source)
                    GridColor("seagreen"),  #689 (line in Coconut source)
                    LabelFont("Comic Sans MS"),  #690 (line in Coconut source)
                    LabelOffset(10),  #691 (line in Coconut source)
                    TickOffset(10)])),  #692 (line in Coconut source)
            *configuration(  #695 (line in Coconut source)
                AxisTemporal(AxXY(), [  #696 (line in Coconut source)
                    DomainColor("brown"),  #697 (line in Coconut source)
                    DomainDash([4, 2]),  #698 (line in Coconut source)
                    Grid(False),  #699 (line in Coconut source)
                    LabelColor("purple")])),  #700 (line in Coconut source)
            *configuration(  #703 (line in Coconut source)
                PointStyle([  #704 (line in Coconut source)
                    MStroke("black"),  #705 (line in Coconut source)
                    MStrokeOpacity(0.4),  #706 (line in Coconut source)
                    MStrokeWidth(1),  #707 (line in Coconut source)
                    MFill("yellow")])),  #708 (line in Coconut source)
            *configuration(LineStyle([MStroke("gray"), MStrokeWidth(2)]))]),  #711 (line in Coconut source)
        dataFromColumns([], [  #713 (line in Coconut source)
            *dataColumn(  #714 (line in Coconut source)
                "date",  #715 (line in Coconut source)
                Strings([  #716 (line in Coconut source)
                    "2019-01-01 09:00:00", "2019-01-02 09:00:00",  #717 (line in Coconut source)
                    "2019-01-03 09:00:00", "2019-01-04 09:00:00",  #718 (line in Coconut source)
                    "2019-01-05 09:00:00", "2019-01-06 09:00:00",  #719 (line in Coconut source)
                    "2019-01-07 09:00:00", "2019-01-08 09:00:00",  #720 (line in Coconut source)
                    "2019-01-09 09:00:00", "2019-01-10 09:00:00",  #721 (line in Coconut source)
                    "2019-01-11 09:00:00", "2019-01-12 09:00:00"])),  #722 (line in Coconut source)
            *dataColumn("y", Numbers([1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12]))]),  #725 (line in Coconut source)
        encoding([  #727 (line in Coconut source)
            *position(X(), [  #728 (line in Coconut source)
                PAxis([AxValues(DateTimes([  #729 (line in Coconut source)
                    [DTYear(2019), DTMonth(Jan()), DTDate(4)],  #730 (line in Coconut source)
                    [DTYear(2019), DTMonth(Jan()), DTDate(8)],  #731 (line in Coconut source)
                    [DTYear(2019), DTMonth(Jan()), DTDate(20)]])),]),  #732 (line in Coconut source)
                PName("date"),  #734 (line in Coconut source)
                PmType(Temporal())]),  #735 (line in Coconut source)
            *position(Y(), [PName("y"), PmType(Quantitative())])]),  #737 (line in Coconut source)
        mark(Line(), [MPoint(PMMarker([])),])])  #739 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(axis_axis6c)  #684 (line in Coconut source)


_EXPECTED_AXIS_AXIS6C = r"""
{"$schema": "https://vega.github.io/schema/vega-lite/v4.json", "config":
{"axisQuantitative": {"domainColor": "orange", "gridColor": "seagreen", "labelFont":
"Comic Sans MS", "labelOffset": 10, "tickOffset": 10}, "axisTemporal":
{"domainColor": "brown", "domainDash": [4, 2], "grid": false, "labelColor":
"purple"}, "line": {"stroke": "gray", "strokeWidth": 2}, "point": {"fill": "yellow",
"stroke": "black", "strokeOpacity": 0.4, "strokeWidth": 1}}, "data": {"values":
[{"date": "2019-01-01 09:00:00", "y": 1}, {"date": "2019-01-02 09:00:00", "y": 2},
{"date": "2019-01-03 09:00:00", "y": 3}, {"date": "2019-01-04 09:00:00", "y": 4},
{"date": "2019-01-05 09:00:00", "y": 5}, {"date": "2019-01-06 09:00:00", "y": 6},
{"date": "2019-01-07 09:00:00", "y": 7}, {"date": "2019-01-08 09:00:00", "y": 8},
{"date": "2019-01-09 09:00:00", "y": 9}, {"date": "2019-01-10 09:00:00", "y": 10},
{"date": "2019-01-11 09:00:00", "y": 11}, {"date": "2019-01-12 09:00:00", "y":
12}]}, "encoding": {"x": {"axis": {"values": [{"date": 4, "month": "Jan", "year":
2019}, {"date": 8, "month": "Jan", "year": 2019}, {"date": 20, "month": "Jan",
"year": 2019}]}, "field": "date", "type": "temporal"}, "y": {"field": "y", "type":
"quantitative"}}, "mark": {"point": true, "type": "line"}}
"""  #760 (line in Coconut source)


@_coconut_tco  #763 (line in Coconut source)
def sort_stack1() -> VegaLite:  #763 (line in Coconut source)
    return _coconut_tail_call_of(toVegaLite)([  #763 (line in Coconut source)
        dataFromUrl("https://vega.github.io/vega-lite/data/cars.json", []),  #764 (line in Coconut source)
        transform([  #765 (line in Coconut source)
            *aggregate([opAs(Count(), "", "count_*"),], ["Origin", "Cylinders"]),  #766 (line in Coconut source)
            *stack(  #767 (line in Coconut source)
                "count_*", [],  #768 (line in Coconut source)
                "stack_count_Origin1",  #770 (line in Coconut source)
                "stack_count_Origin2",  #771 (line in Coconut source)
                [StOffset(StNormalize()), StSort([WAscending("Origin"),])]),  #772 (line in Coconut source)
            *window([  #774 (line in Coconut source)
                    ([WAggregateOp(Min()), WField("stack_count_Origin1")], "x"),  #776 (line in Coconut source)
                    ([WAggregateOp(Max()), WField("stack_count_Origin2")], "x2")],  #777 (line in Coconut source)
                [WFrame(nothing, nothing), WGroupBy(["Origin",])]),  #779 (line in Coconut source)
            *stack(  #781 (line in Coconut source)
                "count_*",  #782 (line in Coconut source)
                ["Origin",],  #783 (line in Coconut source)
                "y",  #784 (line in Coconut source)
                "y2",  #785 (line in Coconut source)
                [StOffset(StNormalize()), StSort([WAscending("Cylinders"),])])]),  #786 (line in Coconut source)
        encoding([  #789 (line in Coconut source)
            *position(X(), [PName("x"), PmType(Quantitative()), PAxis([])]),  #790 (line in Coconut source)
            *position(X2(), [PName("x2"),]),  #791 (line in Coconut source)
            *position(Y(), [PName("y"), PmType(Quantitative()), PAxis([])]),  #792 (line in Coconut source)
            *position(Y2(), [PName("y2"),]),  #793 (line in Coconut source)
            *color([MName("Origin"), MmType(Nominal())]),  #794 (line in Coconut source)
            *opacity([MName("Cylinders"), MmType(Quantitative()), MLegend([])]),  #795 (line in Coconut source)
            *tooltips([  #796 (line in Coconut source)
                    [TName("Origin"), TmType(Nominal())],  #798 (line in Coconut source)
                    [TName("Cylinders"), TmType(Quantitative())]])]),  #799 (line in Coconut source)
        mark(Rect(), [])])  #803 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sort_stack1)  #763 (line in Coconut source)


_EXPECTED_SORT_STACK1 = r"""
{"$schema": "https://vega.github.io/schema/vega-lite/v4.json", "data": {"url":
"https://vega.github.io/vega-lite/data/cars.json"}, "encoding": {"color": {"field":
"Origin", "type": "nominal"}, "opacity": {"field": "Cylinders", "legend": null,
"type": "quantitative"}, "tooltip": [{"field": "Origin", "type": "nominal"},
{"field": "Cylinders", "type": "quantitative"}], "x": {"axis": null, "field": "x",
"type": "quantitative"}, "x2": {"field": "x2"}, "y": {"axis": null, "field": "y",
"type": "quantitative"}, "y2": {"field": "y2"}}, "mark": "rect", "transform":
[{"aggregate": [{"as": "count_*", "op": "count"}], "groupby": ["Origin",
"Cylinders"]}, {"as": ["stack_count_Origin1", "stack_count_Origin2"], "groupby": [],
"offset": "normalize", "sort": [{"field": "Origin", "order": "ascending"}], "stack":
"count_*"}, {"frame": [null, null], "groupby": ["Origin"], "window": [{"as": "x",
"field": "stack_count_Origin1", "op": "min"}, {"as": "x2", "field":
"stack_count_Origin2", "op": "max"}]}, {"as": ["y", "y2"], "groupby": ["Origin"],
"offset": "normalize", "sort": [{"field": "Cylinders", "order": "ascending"}],
"stack": "count_*"}]}
"""  #823 (line in Coconut source)


@_coconut_tco  #826 (line in Coconut source)
def fillstroke_geo1() -> VegaLite:  #826 (line in Coconut source)
    return _coconut_tail_call_of(toVegaLite)([  #826 (line in Coconut source)
        width(300),  #827 (line in Coconut source)
        height(300),  #828 (line in Coconut source)
        dataFromJson(  #829 (line in Coconut source)
            geoFeatureCollection([  #830 (line in Coconut source)
                geometry(  #831 (line in Coconut source)
                    GeoPolygon([[(-2, 58), (3, 58), (3, 53), (-2, 53), (-2, 58)],]), []),  #832 (line in Coconut source)
                geometry(GeoLine([(4, 52), (4, 59), (-3, 59)]), [])]), []),  #835 (line in Coconut source)
        mark(Geoshape(), [])])  #839 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fillstroke_geo1)  #826 (line in Coconut source)


_EXPECTED_FILLSTROKE_GEO1 = r"""
{"$schema": "https://vega.github.io/schema/vega-lite/v4.json", "data": {"values":
{"features": [{"geometry": {"coordinates": [[[-2, 58], [3, 58], [3, 53], [-2, 53],
[-2, 58]]], "type": "Polygon"}, "type": "Feature"}, {"geometry": {"coordinates":
[[4, 52], [4, 59], [-3, 59]], "type": "LineString"}, "type": "Feature"}], "type":
"FeatureCollection"}}, "height": 300, "mark": "geoshape", "width": 300}
"""  #849 (line in Coconut source)


@_coconut_tco  #852 (line in Coconut source)
def image_image1() -> VegaLite:  #852 (line in Coconut source)
    return _coconut_tail_call_of(toVegaLite)([  #852 (line in Coconut source)
        dataFromColumns([], [  #853 (line in Coconut source)
            *dataColumn("x", Numbers([0.5, 1.5, 2.5])),  #854 (line in Coconut source)
            *dataColumn("y", Numbers([0.5, 1.5, 2.5]))]),  #855 (line in Coconut source)
        encoding([  #857 (line in Coconut source)
            *position(X(), [PName("x"), PmType(Quantitative())]),  #858 (line in Coconut source)
            *position(Y(), [PName("y"), PmType(Quantitative())]),  #859 (line in Coconut source)
            *url([HString("https://vega.github.io/vega-lite/data/ffox.png"),])]),  #860 (line in Coconut source)
        mark(Image(), [MWidth(25), MHeight(25)])])  #862 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(image_image1)  #852 (line in Coconut source)


_EXPECTED_IMAGE_IMAGE1 = r"""
{"$schema": "https://vega.github.io/schema/vega-lite/v4.json", "data": {"values":
[{"x": 0.5, "y": 0.5}, {"x": 1.5, "y": 1.5}, {"x": 2.5, "y": 2.5}]}, "encoding":
{"url": {"value": "https://vega.github.io/vega-lite/data/ffox.png"}, "x": {"field":
"x", "type": "quantitative"}, "y": {"field": "y", "type": "quantitative"}}, "mark":
{"height": 25, "type": "image", "width": 25}}
"""  #872 (line in Coconut source)


@_coconut_tco  #875 (line in Coconut source)
def bar_initialletter() -> VegaLite:  #875 (line in Coconut source)
    return _coconut_tail_call_of(toVegaLite)([  #875 (line in Coconut source)
        description("Using `labelExpr` to show only initial letters of month names."),  #876 (line in Coconut source)
        width(400),  #877 (line in Coconut source)
        height(300),  #878 (line in Coconut source)
        dataFromUrl("https://vega.github.io/vega-lite/data/seattle-weather.csv", []),  #879 (line in Coconut source)
        mark(Bar(), [  #880 (line in Coconut source)
            MBlend(BMDifference()),  #881 (line in Coconut source)
            MColorGradient(GrLinear(), [(0, "orange"), (1, "cyan")], []),  #882 (line in Coconut source)
            MCornerRadius(10),  #883 (line in Coconut source)
            MStroke("yellow"),  #884 (line in Coconut source)
            MStrokeWidth(4),  #885 (line in Coconut source)
            MTooltip(TTData())]),  #886 (line in Coconut source)
        encoding([  #888 (line in Coconut source)
            *position(X(), [  #889 (line in Coconut source)
                PName("date"),  #890 (line in Coconut source)
                PmType(Temporal()),  #891 (line in Coconut source)
                PTimeUnit(TU(Month())),  #892 (line in Coconut source)
                PAxis([AxLabelAlign(AlignLeft()), AxLabelExpr("datum.label[0]")])]),  #893 (line in Coconut source)
            *position(  #895 (line in Coconut source)
                Y(), [PName("precipitation"), PmType(Quantitative()), PAggregate(Mean())])])])  #896 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bar_initialletter)  #875 (line in Coconut source)


_EXPECTED_BAR_INITIALLETTER = r"""
{"$schema": "https://vega.github.io/schema/vega-lite/v4.json", "data": {"url":
"https://vega.github.io/vega-lite/data/seattle-weather.csv"}, "description":
"Using `labelExpr` to show only initial letters of month names.", "encoding": {"x":
{"axis": {"labelAlign": "left", "labelExpr": "datum.label[0]"}, "field": "date",
"timeUnit": "month", "type": "temporal"}, "y": {"aggregate": "mean", "field":
"precipitation", "type": "quantitative"}}, "height": 300, "mark": {"blend":
"difference", "color": {"gradient": "linear", "stops": [{"color": "orange",
"offset": 0}, {"color": "cyan", "offset": 1}]}, "cornerRadius": 10, "stroke":
"yellow", "strokeWidth": 4, "tooltip": {"content": "data"}, "type": "bar"}, "width":
400}
"""  #913 (line in Coconut source)


@_coconut_tco  #916 (line in Coconut source)
def advanced_density2() -> VegaLite:  #916 (line in Coconut source)
    return _coconut_tail_call_of(toVegaLite)([  #916 (line in Coconut source)
        width(400),  #917 (line in Coconut source)
        height(100),  #918 (line in Coconut source)
        dataFromUrl("https://vega.github.io/vega-lite/data/iris.json", []),  #919 (line in Coconut source)
        transform([  #920 (line in Coconut source)
            *foldAs(  #921 (line in Coconut source)
                ["petalWidth", "petalLength", "sepalWidth", "sepalLength"],  #922 (line in Coconut source)
                "measurement",  #923 (line in Coconut source)
                "value"),  #924 (line in Coconut source)
            *density(  #926 (line in Coconut source)
                "value",  #927 (line in Coconut source)
                [DnBandwidth(0.3), DnGroupBy(["measurement",]), DnExtent(0, 8), DnSteps(200)])]),  #928 (line in Coconut source)
        encoding([  #931 (line in Coconut source)
            *position(  #932 (line in Coconut source)
                X(), [PName("value"), PmType(Quantitative()), PTitle("width/length (cm)")]),  #933 (line in Coconut source)
            *position(Y(), [PName("density"), PmType(Quantitative())]),  #935 (line in Coconut source)
            *color([MName("measurement"), MmType(Nominal())])]),  #936 (line in Coconut source)
        mark(Area(), [MOpacity(0.5),])])  #938 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(advanced_density2)  #916 (line in Coconut source)


_EXPECTED_ADVANCED_DENSITY2 = r"""
{"$schema": "https://vega.github.io/schema/vega-lite/v4.json", "data": {"url":
"https://vega.github.io/vega-lite/data/iris.json"}, "encoding": {"color": {"field":
"measurement", "type": "nominal"}, "x": {"field": "value", "title":
"width/length (cm)", "type": "quantitative"}, "y": {"field": "density", "type":
"quantitative"}}, "height": 100, "mark": {"opacity": 0.5, "type": "area"},
"transform": [{"as": ["measurement", "value"], "fold": ["petalWidth", "petalLength",
"sepalWidth", "sepalLength"]}, {"bandwidth": 0.3, "density": "value", "extent": [0,
8], "groupby": ["measurement"], "steps": 200}], "width": 400}
"""  #951 (line in Coconut source)


@_coconut_tco  #954 (line in Coconut source)
def repeat_nested_concat_align() -> VegaLite:  #954 (line in Coconut source)
    return _coconut_tail_call_of(toVegaLite)([  #954 (line in Coconut source)
        description("Nested concatenation aligned by setting axis minExtent"),  #955 (line in Coconut source)
        dataFromUrl("https://vega.github.io/vega-lite/data/movies.json", []),  #956 (line in Coconut source)
        vConcat([  #957 (line in Coconut source)
            asSpec([  #958 (line in Coconut source)
                title("Ratings", []),  #959 (line in Coconut source)
                repeat([ColumnFields(["Rotten_Tomatoes_Rating", "IMDB_Rating"]),]),  #960 (line in Coconut source)
                specification(asSpec([  #961 (line in Coconut source)
                    width(150),  #962 (line in Coconut source)
                    height(50),  #963 (line in Coconut source)
                    mark(Bar(), []),  #964 (line in Coconut source)
                    encoding([  #965 (line in Coconut source)
                        *position(  #966 (line in Coconut source)
                            X(),  #967 (line in Coconut source)
                            [PRepeat(Column()), PBin([MaxBins(20),]), PmType(Quantitative())]),  #968 (line in Coconut source)
                        *position(Y(), [PAggregate(Count()), PmType(Quantitative())])])]))]),  #970 (line in Coconut source)
            asSpec([  #974 (line in Coconut source)
                title("Gross", []),  #975 (line in Coconut source)
                repeat([ColumnFields(["US_Gross", "Worldwide_Gross"]),]),  #976 (line in Coconut source)
                specification(asSpec([  #977 (line in Coconut source)
                    width(150),  #978 (line in Coconut source)
                    height(50),  #979 (line in Coconut source)
                    mark(Bar(), []),  #980 (line in Coconut source)
                    encoding([  #981 (line in Coconut source)
                        *position(  #982 (line in Coconut source)
                            X(),  #983 (line in Coconut source)
                            [PRepeat(Column()), PBin([MaxBins(20),]), PmType(Quantitative())]),  #984 (line in Coconut source)
                        *position(Y(), [PAggregate(Count()), PmType(Quantitative())])])]))])]),  #986 (line in Coconut source)
        configure([  #991 (line in Coconut source)
            *configuration(CountTitleStyle("Count")),  #992 (line in Coconut source)
            *configuration(AxisX([TitleLimit(150),])),  #993 (line in Coconut source)
            *configuration(AxisY([MinExtent(40),]))])])  #994 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(repeat_nested_concat_align)  #954 (line in Coconut source)


_EXPECTED_REPEAT_NESTED_CONCAT_ALIGN = r"""
{"$schema": "https://vega.github.io/schema/vega-lite/v4.json", "config": {"axisX":
{"titleLimit": 150}, "axisY": {"minExtent": 40}, "countTitle": "Count"}, "data":
{"url": "https://vega.github.io/vega-lite/data/movies.json"}, "description":
"Nested concatenation aligned by setting axis minExtent", "vconcat": [{"repeat":
{"column": ["Rotten_Tomatoes_Rating", "IMDB_Rating"]}, "spec": {"encoding": {"x":
{"bin": {"maxbins": 20}, "field": {"repeat": "column"}, "type": "quantitative"},
"y": {"aggregate": "count", "type": "quantitative"}}, "height": 50, "mark": "bar",
"width": 150}, "title": "Ratings"}, {"repeat": {"column": ["US_Gross",
"Worldwide_Gross"]}, "spec": {"encoding": {"x": {"bin": {"maxbins": 20}, "field":
{"repeat": "column"}, "type": "quantitative"}, "y": {"aggregate": "count", "type":
"quantitative"}}, "height": 50, "mark": "bar", "width": 150}, "title": "Gross"}]}
"""  #1011 (line in Coconut source)


@_coconut_tco  #1014 (line in Coconut source)
def conditional_selectioncondition5() -> VegaLite:  #1014 (line in Coconut source)
    return _coconut_tail_call_of(toVegaLite)([  #1014 (line in Coconut source)
        dataFromUrl("https://vega.github.io/vega-lite/data/cars.json", []),  #1015 (line in Coconut source)
        selection(select("mySelection", Interval(), [  #1016 (line in Coconut source)
            Clear("mouseup"),  #1017 (line in Coconut source)
            Empty(),  #1018 (line in Coconut source)
            On("[mousedown[!event.shiftKey], mouseup] > mousemove"),  #1019 (line in Coconut source)
            Translate("[mousedown[!event.shiftKey], mouseup] > mousemove")])),  #1020 (line in Coconut source)
        mark(Rect(), [MCursor(CGrab()),]),  #1022 (line in Coconut source)
        encoding([  #1023 (line in Coconut source)
            *position(Y(), [PName("Origin"), PmType(Ordinal())]),  #1024 (line in Coconut source)
            *position(X(), [PName("Cylinders"), PmType(Ordinal())]),  #1025 (line in Coconut source)
            *color(  #1026 (line in Coconut source)
                [MSelectionCondition(  #1027 (line in Coconut source)
                    SelectionName("mySelection"),  #1028 (line in Coconut source)
                    [MAggregate(Count()), MName("*"), MmType(Quantitative())],  #1029 (line in Coconut source)
                    [MString("gray"),]),])])])  #1030 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(conditional_selectioncondition5)  #1014 (line in Coconut source)


_EXPECTED_CONDITIONAL_SELECTIONCONDITION5 = r"""
{"$schema": "https://vega.github.io/schema/vega-lite/v4.json", "data": {"url":
"https://vega.github.io/vega-lite/data/cars.json"}, "encoding": {"color":
{"condition": {"aggregate": "count", "field": "*", "selection": "mySelection",
"type": "quantitative"}, "value": "gray"}, "x": {"field": "Cylinders", "type":
"ordinal"}, "y": {"field": "Origin", "type": "ordinal"}}, "mark": {"cursor": "grab",
"type": "rect"}, "selection": {"mySelection": {"clear": "mouseup", "empty": "none",
"on": "[mousedown[!event.shiftKey], mouseup] > mousemove", "translate":
"[mousedown[!event.shiftKey], mouseup] > mousemove", "type": "interval"}}}
"""  #1046 (line in Coconut source)


@_coconut_tco  #1049 (line in Coconut source)
def data_data2() -> VegaLite:  #1049 (line in Coconut source)
    return _coconut_tail_call_of(toVegaLite)([  #1049 (line in Coconut source)
        dataFromRows([], [  #1050 (line in Coconut source)
            *dataRow([("cat", Str("a")), ("val", Number(10))]),  #1051 (line in Coconut source)
            *dataRow([("cat", Str("b")), ("val", Number(18))]),  #1052 (line in Coconut source)
            *dataRow([("cat", Str("c")), ("val", Number(12))])]),  #1053 (line in Coconut source)
        encoding([  #1055 (line in Coconut source)
            *position(X(), [PName("cat"), PmType(Nominal())]),  #1056 (line in Coconut source)
            *position(Y(), [PName("val"), PmType(Quantitative())])]),  #1057 (line in Coconut source)
        mark(Bar(), [])])  #1059 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(data_data2)  #1049 (line in Coconut source)


_EXPECTED_DATA_DATA2 = r"""
{"$schema": "https://vega.github.io/schema/vega-lite/v4.json", "data": {"values":
[{"cat": "a", "val": 10}, {"cat": "b", "val": 18}, {"cat": "c", "val": 12}]},
"encoding": {"x": {"field": "cat", "type": "nominal"}, "y": {"field": "val", "type":
"quantitative"}}, "mark": "bar"}
"""  #1068 (line in Coconut source)


@_coconut_tco  #1071 (line in Coconut source)
def scale_axislimit() -> VegaLite:  #1071 (line in Coconut source)
    return _coconut_tail_call_of(toVegaLite)([  #1071 (line in Coconut source)
        dataFromUrl("https://vega.github.io/vega-lite/data/cars.json", []),  #1072 (line in Coconut source)
        encoding([  #1073 (line in Coconut source)
            *position(X(), [  #1074 (line in Coconut source)
                PName("Horsepower"),  #1075 (line in Coconut source)
                PmType(Quantitative()),  #1076 (line in Coconut source)
                PScale([SDomainOpt(DMin(-10)), SDomainOpt(DMax(300))])]),  #1077 (line in Coconut source)
            *position(Y(), [  #1079 (line in Coconut source)
                PName("Miles_per_Gallon"),  #1080 (line in Coconut source)
                PmType(Quantitative()),  #1081 (line in Coconut source)
                PScale([SRange(RMin(220)), SRange(RMax(10))])]),  #1082 (line in Coconut source)
            *size([MName("Acceleration"), MmType(Quantitative()), MBin([])]),  #1084 (line in Coconut source)
            *opacity([MName("Acceleration"), MmType(Quantitative()), MBin([])])]),  #1085 (line in Coconut source)
        mark(Point(), [MFilled(True), MStroke("white"), MStrokeWidth(0.4)])])  #1087 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(scale_axislimit)  #1071 (line in Coconut source)


_EXPECTED_SCALE_AXISLIMIT = r"""
{"$schema": "https://vega.github.io/schema/vega-lite/v4.json", "data": {"url":
"https://vega.github.io/vega-lite/data/cars.json"}, "encoding": {"opacity": {"bin":
true, "field": "Acceleration", "type": "quantitative"}, "size": {"bin": true,
"field": "Acceleration", "type": "quantitative"}, "x": {"field": "Horsepower",
"scale": {"domainMax": 300, "domainMin": -10}, "type": "quantitative"}, "y":
{"field": "Miles_per_Gallon", "scale": {"rangeMax": 10, "rangeMin": 220}, "type":
"quantitative"}}, "mark": {"filled": true, "stroke": "white", "strokeWidth": 0.4,
"type": "point"}}
"""  #1100 (line in Coconut source)


@_coconut_tco  #1103 (line in Coconut source)
def scatter_smoothing1() -> VegaLite:  #1103 (line in Coconut source)
    return _coconut_tail_call_of(toVegaLite)([  #1103 (line in Coconut source)
        description("How can we 'smooth' data?"),  #1104 (line in Coconut source)
        width(300),  #1105 (line in Coconut source)
        height(300),  #1106 (line in Coconut source)
        dataFromUrl("https://vega.github.io/vega-lite/data/movies.json", []),  #1107 (line in Coconut source)
        encoding([  #1108 (line in Coconut source)
            *position(X(), [PName("Rotten_Tomatoes_Rating"), PmType(Quantitative())]),  #1109 (line in Coconut source)
            *position(Y(), [PName("IMDB_Rating"), PmType(Quantitative())])]),  #1110 (line in Coconut source)
        layer([  #1112 (line in Coconut source)
            asSpec([mark(Point(), [MFilled(True), MOpacity(0.3)]),]),  #1113 (line in Coconut source)
            asSpec([  #1114 (line in Coconut source)
                transform(  #1115 (line in Coconut source)
                    loess("IMDB_Rating", "Rotten_Tomatoes_Rating", [LsBandwidth(0.1),])),  #1116 (line in Coconut source)
                mark(Line(), [MColor("firebrick"),])]),  #1118 (line in Coconut source)
            asSpec([  #1120 (line in Coconut source)
                transform(  #1121 (line in Coconut source)
                    regression(  #1122 (line in Coconut source)
                        "IMDB_Rating",  #1123 (line in Coconut source)
                        "Rotten_Tomatoes_Rating",  #1124 (line in Coconut source)
                        [RgMethod(RgPoly()), RgOrder(3), RgExtent(10, 90)])),  #1125 (line in Coconut source)
                mark(Line(), [MColor("orange"),])])])])  #1128 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(scatter_smoothing1)  #1103 (line in Coconut source)


_EXPECTED_SCATTER_SMOOTHING1 = r"""
{"$schema": "https://vega.github.io/schema/vega-lite/v4.json", "data": {"url":
"https://vega.github.io/vega-lite/data/movies.json"}, "description":
"How can we 'smooth' data?", "encoding": {"x": {"field": "Rotten_Tomatoes_Rating",
"type": "quantitative"}, "y": {"field": "IMDB_Rating", "type": "quantitative"}},
"height": 300, "layer": [{"mark": {"filled": true, "opacity": 0.3, "type":
"point"}}, {"mark": {"color": "firebrick", "type": "line"}, "transform":
[{"bandwidth": 0.1, "loess": "IMDB_Rating", "on": "Rotten_Tomatoes_Rating"}]},
{"mark": {"color": "orange", "type": "line"}, "transform": [{"extent": [10, 90],
"method": "poly", "on": "Rotten_Tomatoes_Rating", "order": 3, "regression":
"IMDB_Rating"}]}], "width": 300}
"""  #1145 (line in Coconut source)


@_coconut_tco  #1148 (line in Coconut source)
def conditional_axiscondition3() -> VegaLite:  #1148 (line in Coconut source)
    return _coconut_tail_call_of(toVegaLite)([  #1148 (line in Coconut source)
        width(600),  #1149 (line in Coconut source)
        height(600),  #1150 (line in Coconut source)
        dataFromUrl("https://vega.github.io/vega-lite/data/movies.json", []),  #1151 (line in Coconut source)
        mark(Point(), [MOpacity(0.1),]),  #1152 (line in Coconut source)
        encoding([  #1153 (line in Coconut source)
            *position(X(), [  #1154 (line in Coconut source)
                PName("IMDB_Rating"),  #1155 (line in Coconut source)
                PmType(Quantitative()),  #1156 (line in Coconut source)
                PAxis([  #1157 (line in Coconut source)
                    AxTickCount(20),  #1158 (line in Coconut source)
                    AxDataCondition(  #1159 (line in Coconut source)
                        Expr("datum.value <= 2"),  #1160 (line in Coconut source)
                        CAxLabelColor("red", "blue")),  #1161 (line in Coconut source)
                    AxDataCondition(  #1163 (line in Coconut source)
                        Expr("datum.value <= 1"),  #1164 (line in Coconut source)
                        CAxLabelAlign(AlignRight(), AlignLeft())),  #1165 (line in Coconut source)
                    AxDataCondition(  #1167 (line in Coconut source)
                        Expr("datum.value <= 3"),  #1168 (line in Coconut source)
                        CAxLabelBaseline(AlignTop(), AlignBottom())),  #1169 (line in Coconut source)
                    AxDataCondition(  #1171 (line in Coconut source)
                        Expr("datum.value <= 4"),  #1172 (line in Coconut source)
                        CAxLabelFont("serif", "sans-serif")),  #1173 (line in Coconut source)
                    AxDataCondition(Expr("datum.value <= 6"), CAxLabelFontSize(12, 18)),  #1175 (line in Coconut source)
                    AxDataCondition(  #1176 (line in Coconut source)
                        Expr("datum.value <=8"),  #1177 (line in Coconut source)
                        CAxLabelFontStyle("normal", "italic")),  #1178 (line in Coconut source)
                    AxDataCondition(  #1180 (line in Coconut source)
                        Expr("datum.label =='4.0'"),  #1181 (line in Coconut source)
                        CAxLabelFontWeight(Bold(), W100())),  #1182 (line in Coconut source)
                    AxDataCondition(Expr("datum.value >=9"), CAxLabelOpacity(0.3, 0.8))])]),  #1184 (line in Coconut source)
            *position(Y(), [PName("Rotten_Tomatoes_Rating"), PmType(Quantitative())])])])  #1187 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(conditional_axiscondition3)  #1148 (line in Coconut source)


_EXPECTED_CONDITIONAL_AXISCONDITION3 = r"""
{"$schema": "https://vega.github.io/schema/vega-lite/v4.json", "data": {"url":
"https://vega.github.io/vega-lite/data/movies.json"}, "encoding": {"x": {"axis":
{"labelAlign": {"condition": {"test": "datum.value <= 1", "value": "right"},
"value": "left"}, "labelBaseline": {"condition": {"test": "datum.value <= 3",
"value": "top"}, "value": "bottom"}, "labelColor": {"condition": {"test":
"datum.value <= 2", "value": "red"}, "value": "blue"}, "labelFont": {"condition":
{"test": "datum.value <= 4", "value": "serif"}, "value": "sans-serif"},
"labelFontSize": {"condition": {"test": "datum.value <= 6", "value": 12}, "value":
18}, "labelFontStyle": {"condition": {"test": "datum.value <=8", "value": "normal"},
"value": "italic"}, "labelFontWeight": {"condition": {"test": "datum.label =='4.0'",
"value": "bold"}, "value": 100}, "labelOpacity": {"condition": {"test":
"datum.value >=9", "value": 0.3}, "value": 0.8}, "tickCount": 20}, "field":
"IMDB_Rating", "type": "quantitative"}, "y": {"field": "Rotten_Tomatoes_Rating",
"type": "quantitative"}}, "height": 600, "mark": {"opacity": 0.1, "type": "point"},
"width": 600}
"""  #1208 (line in Coconut source)


@_coconut_tco  #1211 (line in Coconut source)
def interaction_interaction7() -> VegaLite:  #1211 (line in Coconut source)
    return _coconut_tail_call_of(toVegaLite)([  #1211 (line in Coconut source)
        description("Drag the sliders to highlight points"),  #1212 (line in Coconut source)
        dataFromUrl("https://vega.github.io/vega-lite/data/cars.json", []),  #1213 (line in Coconut source)
        transform(calculateAs("year(datum.Year)", "Year")),  #1214 (line in Coconut source)
        encoding([  #1215 (line in Coconut source)
            *position(X(), [PName("Horsepower"), PmType(Quantitative())]),  #1216 (line in Coconut source)
            *position(Y(), [PName("Miles_per_Gallon"), PmType(Quantitative())])]),  #1217 (line in Coconut source)
        layer([  #1219 (line in Coconut source)
            asSpec([  #1220 (line in Coconut source)
                selection(select("CylYr", Single(), [  #1221 (line in Coconut source)
                    Fields(["Cylinders", "Year"]),  #1222 (line in Coconut source)
                    SInit([("Cylinders", Number(4)), ("Year", Number(1977))]),  #1223 (line in Coconut source)
                    Bind([  #1224 (line in Coconut source)
                        IRange(  #1225 (line in Coconut source)
                            "Cylinders",  #1226 (line in Coconut source)
                            [InName("Cylinders "), InMin(3), InMax(8), InStep(1)]),  #1227 (line in Coconut source)
                        IRange(  #1229 (line in Coconut source)
                            "Year", [InName("Year "), InMin(1969), InMax(1981), InStep(1)])])])),  #1230 (line in Coconut source)
                mark(Circle(), []),  #1234 (line in Coconut source)
                encoding(color([MSelectionCondition(  #1235 (line in Coconut source)
                    SelectionName("CylYr"),  #1236 (line in Coconut source)
                    [MName("Origin"), MmType(Nominal())],  #1237 (line in Coconut source)
                    [MString("grey"),]),]))]),  #1238 (line in Coconut source)
            asSpec([  #1241 (line in Coconut source)
                transform(filter(FSelection("CylYr"))),  #1242 (line in Coconut source)
                mark(Circle(), []),  #1243 (line in Coconut source)
                encoding([  #1244 (line in Coconut source)
                    *color([MName("Origin"), MmType(Nominal())]),  #1245 (line in Coconut source)
                    *size([MNumber(100),])])])])])  #1246 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(interaction_interaction7)  #1211 (line in Coconut source)


_EXPECTED_INTERACTION_INTERACTION7 = r"""
{"$schema": "https://vega.github.io/schema/vega-lite/v4.json", "data": {"url":
"https://vega.github.io/vega-lite/data/cars.json"}, "description":
"Drag the sliders to highlight points", "encoding": {"x": {"field": "Horsepower",
"type": "quantitative"}, "y": {"field": "Miles_per_Gallon", "type":
"quantitative"}}, "layer": [{"encoding": {"color": {"condition": {"field": "Origin",
"selection": "CylYr", "type": "nominal"}, "value": "grey"}}, "mark": "circle",
"selection": {"CylYr": {"bind": {"Cylinders": {"input": "range", "max": 8, "min": 3,
"name": "Cylinders ", "step": 1}, "Year": {"input": "range", "max": 1981, "min":
1969, "name": "Year ", "step": 1}}, "fields": ["Cylinders", "Year"], "init":
{"Cylinders": 4, "Year": 1977}, "type": "single"}}}, {"encoding": {"color":
{"field": "Origin", "type": "nominal"}, "size": {"value": 100}}, "mark": "circle",
"transform": [{"filter": {"selection": "CylYr"}}]}], "transform": [{"as": "Year",
"calculate": "year(datum.Year)"}]}
"""  #1267 (line in Coconut source)


@_coconut_tco  #1270 (line in Coconut source)
def legend_legend10() -> VegaLite:  #1270 (line in Coconut source)
    return _coconut_tail_call_of(toVegaLite)([  #1270 (line in Coconut source)
        width(300),  #1271 (line in Coconut source)
        height(300),  #1272 (line in Coconut source)
        dataFromUrl("https://vega.github.io/vega-lite/data/cars.json", []),  #1273 (line in Coconut source)
        encoding([  #1274 (line in Coconut source)
            *position(X(), [PName("Horsepower"), PmType(Quantitative())]),  #1275 (line in Coconut source)
            *position(Y(), [PName("Miles_per_Gallon"), PmType(Quantitative())]),  #1276 (line in Coconut source)
            *color([  #1277 (line in Coconut source)
                    MName("Origin"),  #1279 (line in Coconut source)
                    MmType(Nominal()),  #1280 (line in Coconut source)
                    MLegend([LOrient(LONone()), LeX(232), LeY(5)])])]),  #1281 (line in Coconut source)
        mark(Circle(), [])])  #1285 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(legend_legend10)  #1270 (line in Coconut source)


_EXPECTED_LEGEND_LEGEND10 = r"""
{"$schema": "https://vega.github.io/schema/vega-lite/v4.json", "data": {"url":
"https://vega.github.io/vega-lite/data/cars.json"}, "encoding": {"color": {"field":
"Origin", "legend": {"legendX": 232, "legendY": 5, "orient": "none"}, "type":
"nominal"}, "x": {"field": "Horsepower", "type": "quantitative"}, "y": {"field":
"Miles_per_Gallon", "type": "quantitative"}}, "height": 300, "mark": "circle",
"width": 300}
"""  #1296 (line in Coconut source)


@_coconut_tco  #1299 (line in Coconut source)
def area_lasagna() -> VegaLite:  #1299 (line in Coconut source)
    return _coconut_tail_call_of(toVegaLite)([  #1299 (line in Coconut source)
        transform(filter(FExpr("datum.symbol !== 'GOOG'"))),  #1300 (line in Coconut source)
        width(300),  #1301 (line in Coconut source)
        height(100),  #1302 (line in Coconut source)
        dataFromUrl("https://vega.github.io/vega-lite/data/stocks.csv", []),  #1303 (line in Coconut source)
        mark(Rect(), []),  #1304 (line in Coconut source)
        encoding([  #1305 (line in Coconut source)
            *position(X(), [  #1306 (line in Coconut source)
                PTimeUnit(TU(YearMonthDate())),  #1307 (line in Coconut source)
                PName("date"),  #1308 (line in Coconut source)
                PmType(Ordinal()),  #1309 (line in Coconut source)
                PTitle("Time"),  #1310 (line in Coconut source)
                PAxis([  #1311 (line in Coconut source)
                    AxFormat("%Y"),  #1312 (line in Coconut source)
                    AxLabelAngle(0),  #1313 (line in Coconut source)
                    AxLabelOverlap(ONone()),  #1314 (line in Coconut source)
                    AxDataCondition(  #1315 (line in Coconut source)
                        FilterOpTrans(  #1316 (line in Coconut source)
                            MTimeUnit(TU(MonthDate())),  #1317 (line in Coconut source)
                            FEqual("value", DateTime([DTMonthNum(1), DTDate(1)]))),  #1318 (line in Coconut source)
                        CAxLabelColor("black", "")),  #1320 (line in Coconut source)
                    AxDataCondition(  #1322 (line in Coconut source)
                        FilterOpTrans(  #1323 (line in Coconut source)
                            MTimeUnit(TU(MonthDate())),  #1324 (line in Coconut source)
                            FEqual("value", DateTime([DTMonthNum(1), DTDate(1)]))),  #1325 (line in Coconut source)
                        CAxTickColor("black", ""))])]),  #1327 (line in Coconut source)
            *position(Y(), [PName("symbol"), PmType(Nominal()), PNoTitle()]),  #1331 (line in Coconut source)
            *color([  #1332 (line in Coconut source)
                    MAggregate(Sum()),  #1334 (line in Coconut source)
                    MName("price"),  #1335 (line in Coconut source)
                    MmType(Quantitative()),  #1336 (line in Coconut source)
                    MTitle("Price")])])])  #1337 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(area_lasagna)  #1299 (line in Coconut source)


_EXPECTED_AREA_LASAGNA = r"""
{"$schema": "https://vega.github.io/schema/vega-lite/v4.json", "data": {"url":
"https://vega.github.io/vega-lite/data/stocks.csv"}, "encoding": {"color":
{"aggregate": "sum", "field": "price", "title": "Price", "type": "quantitative"},
"x": {"axis": {"format": "%Y", "labelAngle": 0, "labelColor": {"condition": {"test":
{"equal": {"date": 1, "month": 1}, "field": "value", "timeUnit": "monthdate"},
"value": "black"}, "value": null}, "labelOverlap": false, "tickColor": {"condition":
{"test": {"equal": {"date": 1, "month": 1}, "field": "value", "timeUnit":
"monthdate"}, "value": "black"}, "value": null}}, "field": "date", "timeUnit":
"yearmonthdate", "title": "Time", "type": "ordinal"}, "y": {"field": "symbol",
"title": null, "type": "nominal"}}, "height": 100, "mark": "rect", "transform":
[{"filter": "datum.symbol !== 'GOOG'"}], "width": 300}
"""  #1356 (line in Coconut source)


@_coconut_tco  #1359 (line in Coconut source)
def geo_scribblemap1() -> VegaLite:  #1359 (line in Coconut source)
    return _coconut_tail_call_of(toVegaLite)([  #1359 (line in Coconut source)
        title("US connected zip codes", []),  #1360 (line in Coconut source)
        configure([  #1361 (line in Coconut source)
            *configuration(  #1362 (line in Coconut source)
                TitleStyle([TFont("Roboto"), TFontWeight(W300()), TFontSize(28)])),  #1363 (line in Coconut source)
            *configuration(ViewStyle([ViewNoStroke(),]))]),  #1365 (line in Coconut source)
        width(1000),  #1367 (line in Coconut source)
        height(600),  #1368 (line in Coconut source)
        projection([PrType(AlbersUsa()),]),  #1369 (line in Coconut source)
        dataFromUrl("https://vega.github.io/vega-lite/data/zipcodes.csv", []),  #1370 (line in Coconut source)
        transform([  #1371 (line in Coconut source)
            *filter(  #1372 (line in Coconut source)
                FExpr(  #1373 (line in Coconut source)
                    "datum.latitude != '' && datum.county != 'Honolulu' && datum.state !='AS'&& datum.state !='FM'&& datum.state !='PW'&& datum.state !='MH'&& datum.state !='GU'&& datum.state !='MP'&& datum.state !='VI'&& datum.state !='PR'")),  #1374 (line in Coconut source)
            *calculateAs(  #1377 (line in Coconut source)
                "datum.state == 'HI' ? 'hi' : (datum.state == 'AK' ? 'ak' : 'continent')",  #1378 (line in Coconut source)
                "conterminous")]),  #1379 (line in Coconut source)
        mark(Line(), [MStrokeWidth(0.2), MInterpolate(Monotone())]),  #1382 (line in Coconut source)
        encoding([  #1383 (line in Coconut source)
            *position(Longitude(), [PName("longitude"), PmType(Quantitative())]),  #1384 (line in Coconut source)
            *position(Latitude(), [PName("latitude"), PmType(Quantitative())]),  #1385 (line in Coconut source)
            *order([OName("zip_code"), OmType(Quantitative())]),  #1386 (line in Coconut source)
            *color([MString("#666"),]),  #1387 (line in Coconut source)
            *detail([DName("conterminous"), DmType(Nominal())])])])  #1388 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(geo_scribblemap1)  #1359 (line in Coconut source)


_EXPECTED_GEO_SCRIBBLEMAP1 = r"""
{"$schema": "https://vega.github.io/schema/vega-lite/v4.json", "config": {"title":
{"font": "Roboto", "fontSize": 28, "fontWeight": 300}, "view": {"stroke": null}},
"data": {"url": "https://vega.github.io/vega-lite/data/zipcodes.csv"}, "encoding":
{"color": {"value": "#666"}, "detail": {"field": "conterminous", "type": "nominal"},
"latitude": {"field": "latitude", "type": "quantitative"}, "longitude": {"field":
"longitude", "type": "quantitative"}, "order": {"field": "zip_code", "type":
"quantitative"}}, "height": 600, "mark": {"interpolate": "monotone", "strokeWidth":
0.2, "type": "line"}, "projection": {"type": "albersUsa"}, "title":
"US connected zip codes", "transform": [{"filter":
"datum.latitude != '' && datum.county != 'Honolulu' && datum.state !='AS'&& datum.state !='FM'&& datum.state !='PW'&& datum.state !='MH'&& datum.state !='GU'&& datum.state !='MP'&& datum.state !='VI'&& datum.state !='PR'"},
{"as": "conterminous", "calculate":
"datum.state == 'HI' ? 'hi' : (datum.state == 'AK' ? 'ak' : 'continent')"}],
"width": 1000}
"""  #1407 (line in Coconut source)


@_coconut_tco  #1410 (line in Coconut source)
def legend_limits1() -> VegaLite:  #1410 (line in Coconut source)
    return _coconut_tail_call_of(toVegaLite)([  #1410 (line in Coconut source)
        width(300),  #1411 (line in Coconut source)
        height(300),  #1412 (line in Coconut source)
        configure(configuration(LegendStyle([  #1413 (line in Coconut source)
            LeSymbolLimit(1),  #1414 (line in Coconut source)
            LeUnselectedOpacity(0.1)]))),  #1415 (line in Coconut source)
        selection(  #1417 (line in Coconut source)
            select(  #1418 (line in Coconut source)
                "sel", Multi(), [On("click"), BindLegend(BLFieldEvent("Origin", "dblclick"))])),  #1419 (line in Coconut source)
        dataFromUrl("https://vega.github.io/vega-lite/data/cars.json", []),  #1422 (line in Coconut source)
        encoding([  #1423 (line in Coconut source)
            *position(X(), [PName("Horsepower"), PmType(Quantitative())]),  #1424 (line in Coconut source)
            *position(Y(), [PName("Miles_per_Gallon"), PmType(Quantitative())]),  #1425 (line in Coconut source)
            *shape([MName("Origin"), MmType(Nominal())]),  #1426 (line in Coconut source)
            *color([MName("Origin"), MmType(Nominal())]),  #1427 (line in Coconut source)
            *size(  #1428 (line in Coconut source)
                [MSelectionCondition(SelectionName("sel"), [MNumber(100),], [MNumber(20),]),])]),  #1429 (line in Coconut source)
        mark(Point(), [MFilled(True),])])  #1432 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(legend_limits1)  #1410 (line in Coconut source)


_EXPECTED_LEGEND_LIMITS1 = r"""
{"$schema": "https://vega.github.io/schema/vega-lite/v4.json", "config": {"legend":
{"symbolLimit": 1, "unselectedOpacity": 0.1}}, "data": {"url":
"https://vega.github.io/vega-lite/data/cars.json"}, "encoding": {"color": {"field":
"Origin", "type": "nominal"}, "shape": {"field": "Origin", "type": "nominal"},
"size": {"condition": {"selection": "sel", "value": 100}, "value": 20}, "x":
{"field": "Horsepower", "type": "quantitative"}, "y": {"field": "Miles_per_Gallon",
"type": "quantitative"}}, "height": 300, "mark": {"filled": true, "type": "point"},
"selection": {"sel": {"bind": {"legend": "dblclick"}, "fields": ["Origin"], "on":
"click", "type": "multi"}}, "width": 300}
"""  #1446 (line in Coconut source)


@_coconut_tco  #1449 (line in Coconut source)
def advanced_advanced5() -> VegaLite:  #1449 (line in Coconut source)
    return _coconut_tail_call_of(toVegaLite)([  #1449 (line in Coconut source)
        description(  #1450 (line in Coconut source)
            "Line chart showing ranks over time for thw World Cup 2018 Group F teams"),  #1451 (line in Coconut source)
        title(  #1453 (line in Coconut source)
            "World Cup 2018: Group F Rankings", [TFrame(FrBounds()), TFontStyle("italic")]),  #1454 (line in Coconut source)
        dataFromColumns([], [  #1456 (line in Coconut source)
            *dataColumn(  #1457 (line in Coconut source)
                "team",  #1458 (line in Coconut source)
                Strings([  #1459 (line in Coconut source)
                    "Germany", "Mexico", "South Korea", "Sweden", "Germany", "Mexico",  #1460 (line in Coconut source)
                    "South Korea", "Sweden", "Germany", "Mexico", "South Korea",  #1461 (line in Coconut source)
                    "Sweden"])),  #1462 (line in Coconut source)
            *dataColumn("matchday", Numbers([1, 1, 1, 1, 2, 2, 2, 2, 3, 3, 3, 3])),  #1465 (line in Coconut source)
            *dataColumn("point", Numbers([0, 3, 0, 3, 3, 6, 0, 3, 3, 6, 3, 6])),  #1466 (line in Coconut source)
            *dataColumn("diff", Numbers([-1, 1, -1, 1, 0, 2, -2, 0, -2, -1, 0, 3]))]),  #1467 (line in Coconut source)
        transform(  #1469 (line in Coconut source)
            window(  #1470 (line in Coconut source)
                [([WOp(Rank()),], "rank"),],  #1471 (line in Coconut source)
                [WSort([WDescending("point"), WDescending("diff")]), WGroupBy(["matchday",])])),  #1472 (line in Coconut source)
        encoding([  #1475 (line in Coconut source)
            *position(X(), [PName("matchday"), PmType(Ordinal())]),  #1476 (line in Coconut source)
            *position(Y(), [PName("rank"), PmType(Ordinal())]),  #1477 (line in Coconut source)
            *color([  #1478 (line in Coconut source)
                    MName("team"),  #1480 (line in Coconut source)
                    MmType(Nominal()),  #1481 (line in Coconut source)
                    MScale(categoricalDomainMap([  #1482 (line in Coconut source)
                        ("Germany", "black"),  #1483 (line in Coconut source)
                        ("Mexico", "#127153"),  #1484 (line in Coconut source)
                        ("South Korea", "#c91a3c"),  #1485 (line in Coconut source)
                        ("Sweden", "#0c71ab")]))])]),  #1486 (line in Coconut source)
        mark(Line(), [MOrient(Vertical()),])])  #1491 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(advanced_advanced5)  #1449 (line in Coconut source)


_EXPECTED_ADVANCED_ADVANCED5 = r"""
{"$schema": "https://vega.github.io/schema/vega-lite/v4.json", "data": {"values":
[{"diff": -1, "matchday": 1, "point": 0, "team": "Germany"}, {"diff": 1, "matchday":
1, "point": 3, "team": "Mexico"}, {"diff": -1, "matchday": 1, "point": 0, "team":
"South Korea"}, {"diff": 1, "matchday": 1, "point": 3, "team": "Sweden"}, {"diff":
0, "matchday": 2, "point": 3, "team": "Germany"}, {"diff": 2, "matchday": 2,
"point": 6, "team": "Mexico"}, {"diff": -2, "matchday": 2, "point": 0, "team":
"South Korea"}, {"diff": 0, "matchday": 2, "point": 3, "team": "Sweden"}, {"diff":
-2, "matchday": 3, "point": 3, "team": "Germany"}, {"diff": -1, "matchday": 3,
"point": 6, "team": "Mexico"}, {"diff": 0, "matchday": 3, "point": 3, "team":
"South Korea"}, {"diff": 3, "matchday": 3, "point": 6, "team": "Sweden"}]},
"description":
"Line chart showing ranks over time for thw World Cup 2018 Group F teams",
"encoding": {"color": {"field": "team", "scale": {"domain": ["Germany", "Mexico",
"South Korea", "Sweden"], "range": ["black", "#127153", "#c91a3c", "#0c71ab"]},
"type": "nominal"}, "x": {"field": "matchday", "type": "ordinal"}, "y": {"field":
"rank", "type": "ordinal"}}, "mark": {"orient": "vertical", "type": "line"},
"title": {"fontStyle": "italic", "frame": "bounds", "text":
"World Cup 2018: Group F Rankings"}, "transform": [{"groupby": ["matchday"], "sort":
[{"field": "point", "order": "descending"}, {"field": "diff", "order":
"descending"}], "window": [{"as": "rank", "op": "rank"}]}]}
"""  #1516 (line in Coconut source)


@_coconut_tco  #1519 (line in Coconut source)
def config_padding() -> VegaLite:  #1519 (line in Coconut source)
    return _coconut_tail_call_of(toVegaLite)([  #1519 (line in Coconut source)
        title("Car Scatter", []),  #1520 (line in Coconut source)
        configure([  #1521 (line in Coconut source)
            *configuration(AutosizeStyle([AFit(),])),  #1522 (line in Coconut source)
            *configuration(PaddingStyle(PEdges(90, 60, 30, 0)))]),  #1523 (line in Coconut source)
        dataFromUrl("https://vega.github.io/vega-lite/data/cars.json", []),  #1525 (line in Coconut source)
        width(200),  #1526 (line in Coconut source)
        height(200),  #1527 (line in Coconut source)
        mark(Point(), [MSize(100),]),  #1528 (line in Coconut source)
        encoding([  #1529 (line in Coconut source)
            *position(X(), [PName("Horsepower"), PmType(Quantitative())]),  #1530 (line in Coconut source)
            *position(Y(), [PName("Miles_per_Gallon"), PmType(Quantitative())]),  #1531 (line in Coconut source)
            *color([MName("Cylinders"), MmType(Ordinal())]),  #1532 (line in Coconut source)
            *shape([MName("Origin"), MmType(Nominal())])])])  #1533 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(config_padding)  #1519 (line in Coconut source)


_EXPECTED_CONFIG_PADDING = r"""
{"$schema": "https://vega.github.io/schema/vega-lite/v4.json", "config":
{"autosize": {"type": "fit"}, "padding": {"bottom": 0, "left": 90, "right": 30,
"top": 60}}, "data": {"url": "https://vega.github.io/vega-lite/data/cars.json"},
"encoding": {"color": {"field": "Cylinders", "type": "ordinal"}, "shape": {"field":
"Origin", "type": "nominal"}, "x": {"field": "Horsepower", "type": "quantitative"},
"y": {"field": "Miles_per_Gallon", "type": "quantitative"}}, "height": 200, "mark":
{"size": 100, "type": "point"}, "title": "Car Scatter", "width": 200}
"""  #1546 (line in Coconut source)


@_coconut_tco  #1549 (line in Coconut source)
def interaction_interaction2() -> VegaLite:  #1549 (line in Coconut source)
    return _coconut_tail_call_of(toVegaLite)([  #1549 (line in Coconut source)
        description("Scatterplot with external links and tooltips"),  #1550 (line in Coconut source)
        dataFromUrl("https://vega.github.io/vega-lite/data/cars.json", []),  #1551 (line in Coconut source)
        transform(calculateAs(  #1552 (line in Coconut source)
            "'https://www.google.com/search?q=' + datum.Name",  #1553 (line in Coconut source)
            "url")),  #1554 (line in Coconut source)
        mark(Point(), []),  #1556 (line in Coconut source)
        encoding([  #1557 (line in Coconut source)
            *position(X(), [PName("Horsepower"), PmType(Quantitative())]),  #1558 (line in Coconut source)
            *position(Y(), [PName("Miles_per_Gallon"), PmType(Quantitative())]),  #1559 (line in Coconut source)
            *color([MName("Origin"), MmType(Nominal())]),  #1560 (line in Coconut source)
            *tooltip([TName("Name"), TmType(Nominal())]),  #1561 (line in Coconut source)
            *hyperlink([HName("url"), HmType(Nominal())])])])  #1562 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(interaction_interaction2)  #1549 (line in Coconut source)


_EXPECTED_INTERACTION_INTERACTION2 = r"""
{"$schema": "https://vega.github.io/schema/vega-lite/v4.json", "data": {"url":
"https://vega.github.io/vega-lite/data/cars.json"}, "description":
"Scatterplot with external links and tooltips", "encoding": {"color": {"field":
"Origin", "type": "nominal"}, "href": {"field": "url", "type": "nominal"},
"tooltip": {"field": "Name", "type": "nominal"}, "x": {"field": "Horsepower",
"type": "quantitative"}, "y": {"field": "Miles_per_Gallon", "type":
"quantitative"}}, "mark": "point", "transform": [{"as": "url", "calculate":
"'https://www.google.com/search?q=' + datum.Name"}]}
"""  #1576 (line in Coconut source)


@_coconut_tco  #1579 (line in Coconut source)
def axis_axisstylex() -> VegaLite:  #1579 (line in Coconut source)
    return _coconut_tail_call_of(toVegaLite)([  #1579 (line in Coconut source)
        configure(configuration(AxisNamedStyles([(  #1580 (line in Coconut source)
            "x-style", [  #1581 (line in Coconut source)
                AxDomainColor("orange"),  #1583 (line in Coconut source)
                AxGridColor("lightgreen"),  #1584 (line in Coconut source)
                AxLabelExpr(  #1585 (line in Coconut source)
                    "if (datum.value <= 100, 'low:' + datum.label, 'high:' + datum.label)")]),]))),  #1586 (line in Coconut source)
        dataFromUrl("https://vega.github.io/vega-lite/data/cars.json", []),  #1590 (line in Coconut source)
        encoding([  #1591 (line in Coconut source)
            *position(  #1592 (line in Coconut source)
                X(),  #1593 (line in Coconut source)
                [PName("Horsepower"), PmType(Quantitative()), PAxis([AxStyle(["x-style",]),])]),  #1594 (line in Coconut source)
            *position(Y(), [PName("Miles_per_Gallon"), PmType(Quantitative())]),  #1596 (line in Coconut source)
            *color([MName("Origin"), MmType(Nominal()), MLegend([])])]),  #1597 (line in Coconut source)
        mark(Point(), [])])  #1599 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(axis_axisstylex)  #1579 (line in Coconut source)


_EXPECTED_AXIS_AXISSTYLEX = r"""
{"$schema": "https://vega.github.io/schema/vega-lite/v4.json", "config": {"style":
{"x-style": {"domainColor": "orange", "gridColor": "lightgreen", "labelExpr":
"if (datum.value <= 100, 'low:' + datum.label, 'high:' + datum.label)"}}}, "data":
{"url": "https://vega.github.io/vega-lite/data/cars.json"}, "encoding": {"color":
{"field": "Origin", "legend": null, "type": "nominal"}, "x": {"axis": {"style":
"x-style"}, "field": "Horsepower", "type": "quantitative"}, "y": {"field":
"Miles_per_Gallon", "type": "quantitative"}}, "mark": "point"}
"""  #1611 (line in Coconut source)


@_coconut_tco  #1614 (line in Coconut source)
def conditional_markcondition1() -> VegaLite:  #1614 (line in Coconut source)
    return _coconut_tail_call_of(toVegaLite)([  #1614 (line in Coconut source)
        configure(configuration(MarkStyle([MRemoveInvalid(False),]))),  #1615 (line in Coconut source)
        dataFromUrl("https://vega.github.io/vega-lite/data/movies.json", []),  #1616 (line in Coconut source)
        mark(Point(), [MTooltip(TTEncoding()),]),  #1617 (line in Coconut source)
        encoding([  #1618 (line in Coconut source)
            *position(X(), [PName("IMDB_Rating"), PmType(Quantitative())]),  #1619 (line in Coconut source)
            *position(Y(), [PName("Rotten_Tomatoes_Rating"), PmType(Quantitative())]),  #1620 (line in Coconut source)
            *color(  #1621 (line in Coconut source)
                [MDataCondition([(  #1622 (line in Coconut source)
                        Or(  #1624 (line in Coconut source)
                            Expr("datum.IMDB_Rating === null"),  #1625 (line in Coconut source)
                            Expr("datum.Rotten_Tomatoes_Rating === null")),  #1626 (line in Coconut source)
                        [MString("#ddd"),]),],  #1628 (line in Coconut source)
                    [MString("#0099ee"),]),])])])  #1630 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(conditional_markcondition1)  #1614 (line in Coconut source)


_EXPECTED_CONDITIONAL_MARKCONDITION1 = r"""
{"$schema": "https://vega.github.io/schema/vega-lite/v4.json", "config": {"mark":
{"invalid": null}}, "data": {"url":
"https://vega.github.io/vega-lite/data/movies.json"}, "encoding": {"color":
{"condition": {"test": {"or": ["datum.IMDB_Rating === null",
"datum.Rotten_Tomatoes_Rating === null"]}, "value": "#ddd"}, "value": "#0099ee"},
"x": {"field": "IMDB_Rating", "type": "quantitative"}, "y": {"field":
"Rotten_Tomatoes_Rating", "type": "quantitative"}}, "mark": {"tooltip": {"content":
"encoding"}, "type": "point"}}
"""  #1646 (line in Coconut source)


@_coconut_tco  #1649 (line in Coconut source)
def scale_scale5() -> VegaLite:  #1649 (line in Coconut source)
    return _coconut_tail_call_of(toVegaLite)([  #1649 (line in Coconut source)
        dataFromColumns([],  #1650 (line in Coconut source)
            dataColumn("b", Numbers([28, 55, 43, 91, 81, 53, 19, 87, 52]))),  #1652 (line in Coconut source)
        encoding([  #1654 (line in Coconut source)
            *position(Y(), [  #1655 (line in Coconut source)
                PName("b"),  #1656 (line in Coconut source)
                PmType(Nominal()),  #1657 (line in Coconut source)
                PSort([]),  #1658 (line in Coconut source)
                PAxis([AxTicks(False), AxDomain(False), AxNoTitle()])]),  #1659 (line in Coconut source)
            *size([  #1661 (line in Coconut source)
                    MName("b"),  #1663 (line in Coconut source)
                    MmType(Quantitative()),  #1664 (line in Coconut source)
                    MScale([  #1665 (line in Coconut source)
                        SType(ScThreshold()),  #1666 (line in Coconut source)
                        SDomain(DNumbers([30, 70])),  #1667 (line in Coconut source)
                        SRange(RNumbers([80, 200, 320]))])]),  #1668 (line in Coconut source)
            *color([  #1672 (line in Coconut source)
                    MName("b"),  #1674 (line in Coconut source)
                    MmType(Quantitative()),  #1675 (line in Coconut source)
                    MScale([  #1676 (line in Coconut source)
                        SType(ScThreshold()),  #1677 (line in Coconut source)
                        SDomain(DNumbers([30, 70])),  #1678 (line in Coconut source)
                        SScheme("viridis", [])]),  #1679 (line in Coconut source)
                    MLegend([LTitle("Threshold"),])])]),  #1681 (line in Coconut source)
        mark(Circle(), [])])  #1685 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(scale_scale5)  #1649 (line in Coconut source)


_EXPECTED_SCALE_SCALE5 = r"""
{"$schema": "https://vega.github.io/schema/vega-lite/v4.json", "data": {"values":
[{"b": 28}, {"b": 55}, {"b": 43}, {"b": 91}, {"b": 81}, {"b": 53}, {"b": 19}, {"b":
87}, {"b": 52}]}, "encoding": {"color": {"field": "b", "legend": {"title":
"Threshold"}, "scale": {"domain": [30, 70], "scheme": "viridis", "type":
"threshold"}, "type": "quantitative"}, "size": {"field": "b", "scale": {"domain":
[30, 70], "range": [80, 200, 320], "type": "threshold"}, "type": "quantitative"},
"y": {"axis": {"domain": false, "ticks": false, "title": null}, "field": "b",
"sort": null, "type": "nominal"}}, "mark": "circle"}
"""  #1698 (line in Coconut source)


@_coconut_tco  #1701 (line in Coconut source)
def data_pivot1() -> VegaLite:  #1701 (line in Coconut source)
    return _coconut_tail_call_of(toVegaLite)([  #1701 (line in Coconut source)
        repeatFlow(["gold", "silver"]),  #1702 (line in Coconut source)
        specification(asSpec([  #1703 (line in Coconut source)
            dataFromColumns([], [  #1704 (line in Coconut source)
                *dataColumn("country", Strings(["USA", "USA", "Canada", "Canada"])),  #1705 (line in Coconut source)
                *dataColumn("medalType", Strings(["gold", "silver", "gold", "silver"])),  #1706 (line in Coconut source)
                *dataColumn("count", Numbers([10, 20, 7, 26]))]),  #1707 (line in Coconut source)
            transform(pivot("medalType", "count", [PiGroupBy(["country",]),])),  #1709 (line in Coconut source)
            encoding([  #1710 (line in Coconut source)
                *position(X(), [PName("country"), PmType(Nominal())]),  #1711 (line in Coconut source)
                *position(Y(), [PRepeat(Flow()), PmType(Quantitative())]),  #1712 (line in Coconut source)
                *color([MName("country"), MmType(Nominal())])]),  #1713 (line in Coconut source)
            mark(Bar(), [])]))])  #1715 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(data_pivot1)  #1701 (line in Coconut source)


_EXPECTED_DATA_PIVOT1 = r"""
{"$schema": "https://vega.github.io/schema/vega-lite/v4.json", "repeat": ["gold",
"silver"], "spec": {"data": {"values": [{"count": 10, "country": "USA", "medalType":
"gold"}, {"count": 20, "country": "USA", "medalType": "silver"}, {"count": 7,
"country": "Canada", "medalType": "gold"}, {"count": 26, "country": "Canada",
"medalType": "silver"}]}, "encoding": {"color": {"field": "country", "type":
"nominal"}, "x": {"field": "country", "type": "nominal"}, "y": {"field": {"repeat":
"repeat"}, "type": "quantitative"}}, "mark": "bar", "transform": [{"groupby":
["country"], "pivot": "medalType", "value": "count"}]}}
"""  #1729 (line in Coconut source)


@_coconut_tco  #1732 (line in Coconut source)
def position_position12r() -> VegaLite:  #1732 (line in Coconut source)
    return _coconut_tail_call_of(toVegaLite)([  #1732 (line in Coconut source)
        width(400),  #1733 (line in Coconut source)
        dataFromColumns([], [  #1734 (line in Coconut source)
            *dataColumn("cat", Numbers([1, 2, 3, 4, 5])),  #1735 (line in Coconut source)
            *dataColumn("val", Numbers([10, 20, 30, 15, 12])),  #1736 (line in Coconut source)
            *dataColumn("empty", Numbers([0,]))]),  #1737 (line in Coconut source)
        encoding([  #1739 (line in Coconut source)
            *position(X(), [  #1740 (line in Coconut source)
                PName("cat"),  #1741 (line in Coconut source)
                PmType(Ordinal()),  #1742 (line in Coconut source)
                PScale([SAlign(10), SPaddingInner(0.5), SReverse(True)])]),  #1743 (line in Coconut source)
            *position(Y(), [PName("val"), PmType(Quantitative())])]),  #1745 (line in Coconut source)
        mark(Bar(), [])])  #1747 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(position_position12r)  #1732 (line in Coconut source)


_EXPECTED_POSITION_POSITION12R = r"""
{"$schema": "https://vega.github.io/schema/vega-lite/v4.json", "data": {"values":
[{"cat": 1, "empty": 0, "val": 10}, {"cat": 2, "val": 20}, {"cat": 3, "val": 30},
{"cat": 4, "val": 15}, {"cat": 5, "val": 12}]}, "encoding": {"x": {"field": "cat",
"scale": {"align": 1, "paddingInner": 0.5, "reverse": true}, "type": "ordinal"},
"y": {"field": "val", "type": "quantitative"}}, "mark": "bar", "width": 400}
"""  #1757 (line in Coconut source)


@_coconut_tco  #1760 (line in Coconut source)
def geo_graticule3() -> VegaLite:  #1760 (line in Coconut source)
    return _coconut_tail_call_of(toVegaLite)([  #1760 (line in Coconut source)
        width(300),  #1761 (line in Coconut source)
        height(300),  #1762 (line in Coconut source)
        projection([PrType(Orthographic()), PrRotate(-42, -30, 0)]),  #1763 (line in Coconut source)
        layer([  #1764 (line in Coconut source)
            asSpec([sphere, mark(Geoshape(), [MFill("aliceblue"),])]),  #1765 (line in Coconut source)
            asSpec([  #1766 (line in Coconut source)
                graticule([  #1767 (line in Coconut source)
                    GrExtentMajor((0, 0), (90, 90)),  #1768 (line in Coconut source)
                    GrExtentMinor((0, 0), (90, 75.01)),  #1769 (line in Coconut source)
                    GrStepMinor((2, 2))]),  #1770 (line in Coconut source)
                mark(Geoshape(), [MFilled(False), MStrokeWidth(0.3)])])])])  #1772 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(geo_graticule3)  #1760 (line in Coconut source)


_EXPECTED_GEO_GRATICULE3 = r"""
{"$schema": "https://vega.github.io/schema/vega-lite/v4.json", "height": 300,
"layer": [{"data": {"sphere": true}, "mark": {"fill": "aliceblue", "type":
"geoshape"}}, {"data": {"graticule": {"extentMajor": [[0, 0], [90, 90]],
"extentMinor": [[0, 0], [90, 75.01]], "stepMinor": [2, 2]}}, "mark": {"filled":
false, "strokeWidth": 0.3, "type": "geoshape"}}], "projection": {"rotate": [-42,
-30, 0], "type": "orthographic"}, "width": 300}
"""  #1785 (line in Coconut source)


@_coconut_tco  #1788 (line in Coconut source)
def axis_multiline() -> VegaLite:  #1788 (line in Coconut source)
    return _coconut_tail_call_of(toVegaLite)([  #1788 (line in Coconut source)
        dataFromUrl("https://vega.github.io/vega-lite/data/cars.json", []),  #1789 (line in Coconut source)
        encoding([  #1790 (line in Coconut source)
            *position(X(), [  #1791 (line in Coconut source)
                PName("Horsepower"),  #1792 (line in Coconut source)
                PmType(Quantitative()),  #1793 (line in Coconut source)
                PAxis([  #1794 (line in Coconut source)
                    AxLabelExpr("datum.label + ' horses'"),  #1795 (line in Coconut source)
                    AxLabelLineHeight(22),  #1796 (line in Coconut source)
                    AxLabelFontSize(11)])]),  #1797 (line in Coconut source)
            *position(Y(), [  #1800 (line in Coconut source)
                PName("Miles_per_Gallon"),  #1801 (line in Coconut source)
                PmType(Quantitative()),  #1802 (line in Coconut source)
                PAxis([AxLabelExpr("datum.label+' mpg'"), AxLabelFontSize(22)])]),  #1803 (line in Coconut source)
            *color([MName("Origin"), MmType(Nominal()), MLegend([])])]),  #1805 (line in Coconut source)
        mark(Point(), []),  #1807 (line in Coconut source)
        configure([  #1808 (line in Coconut source)
            *configuration(LineBreakStyle(" ")),  #1809 (line in Coconut source)
            *configuration(Axis([LabelLineHeight(20),]))])])  #1810 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(axis_multiline)  #1788 (line in Coconut source)


_EXPECTED_AXIS_MULTILINE = r"""
{"$schema": "https://vega.github.io/schema/vega-lite/v4.json", "config": {"axis":
{"labelLineHeight": 20}, "lineBreak": " "}, "data": {"url":
"https://vega.github.io/vega-lite/data/cars.json"}, "encoding": {"color": {"field":
"Origin", "legend": null, "type": "nominal"}, "x": {"axis": {"labelExpr":
"datum.label + ' horses'", "labelFontSize": 11, "labelLineHeight": 22}, "field":
"Horsepower", "type": "quantitative"}, "y": {"axis": {"labelExpr":
"datum.label+' mpg'", "labelFontSize": 22}, "field": "Miles_per_Gallon", "type":
"quantitative"}}, "mark": "point"}
"""  #1824 (line in Coconut source)


@_coconut_tco  #1827 (line in Coconut source)
def textformat_textformat1() -> VegaLite:  #1827 (line in Coconut source)
    return _coconut_tail_call_of(toVegaLite)([  #1827 (line in Coconut source)
        width(600),  #1828 (line in Coconut source)
        height(400),  #1829 (line in Coconut source)
        dataFromColumns([], [  #1830 (line in Coconut source)
            *dataColumn(  #1831 (line in Coconut source)
                "a",  #1832 (line in Coconut source)
                Strings([  #1833 (line in Coconut source)
                    "1981", "1982", "1983", "1984", "1985", "1986", "1987", "1988",  #1834 (line in Coconut source)
                    "1989", "1990", "1991", "1992", "1993", "1994", "1995", "1996",  #1835 (line in Coconut source)
                    "1997", "1998", "1999", "2000", "2001"])),  #1836 (line in Coconut source)
            *dataColumn(  #1839 (line in Coconut source)
                "b",  #1840 (line in Coconut source)
                Numbers([  #1841 (line in Coconut source)
                    2011, 2010, 2009, 2008, 2007, 2006, 2005, 2004, 2003, 2002, 2001,  #1842 (line in Coconut source)
                    2000, 1999, 1998, 1997, 1996, 1995, 1994, 1993, 1992, 1991]))]),  #1843 (line in Coconut source)
        layer([  #1847 (line in Coconut source)
            asSpec([  #1848 (line in Coconut source)
                mark(Circle(), []),  #1849 (line in Coconut source)
                encoding([  #1850 (line in Coconut source)
                    *position(X(), [PName("a"), PmType(Temporal())]),  #1851 (line in Coconut source)
                    *position(Y(), [PName("b"), PmType(Quantitative())])])]),  #1852 (line in Coconut source)
            asSpec([  #1855 (line in Coconut source)
                mark(Text(), [MdY(4), MdX(22)]),  #1856 (line in Coconut source)
                encoding([  #1857 (line in Coconut source)
                    *position(X(), [  #1858 (line in Coconut source)
                        PName("a"),  #1859 (line in Coconut source)
                        PmType(Temporal()),  #1860 (line in Coconut source)
                        PAxis([AxFormatAsTemporal(), AxFormat("%y")])]),  #1861 (line in Coconut source)
                    *position(Y(), [  #1863 (line in Coconut source)
                        PName("b"),  #1864 (line in Coconut source)
                        PmType(Quantitative()),  #1865 (line in Coconut source)
                        PScale([SZero(False),]),  #1866 (line in Coconut source)
                        PAxis([AxFormatAsNum(), AxFormat(".2f")])]),  #1867 (line in Coconut source)
                    *text([  #1869 (line in Coconut source)
                            TName("a"),  #1871 (line in Coconut source)
                            TmType(Temporal()),  #1872 (line in Coconut source)
                            TFormatAsTemporal(),  #1873 (line in Coconut source)
                            TFormat("%b `%y")]),  #1874 (line in Coconut source)
                    *color([  #1877 (line in Coconut source)
                            MName("a"),  #1879 (line in Coconut source)
                            MmType(Temporal()),  #1880 (line in Coconut source)
                            MLegend([LFormatAsTemporal(), LFormat("%b %Y")])])])])])])  #1881 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(textformat_textformat1)  #1827 (line in Coconut source)


_EXPECTED_TEXTFORMAT_TEXTFORMAT1 = r"""
{"$schema": "https://vega.github.io/schema/vega-lite/v4.json", "data": {"values":
[{"a": "1981", "b": 2011}, {"a": "1982", "b": 2010}, {"a": "1983", "b": 2009}, {"a":
"1984", "b": 2008}, {"a": "1985", "b": 2007}, {"a": "1986", "b": 2006}, {"a":
"1987", "b": 2005}, {"a": "1988", "b": 2004}, {"a": "1989", "b": 2003}, {"a":
"1990", "b": 2002}, {"a": "1991", "b": 2001}, {"a": "1992", "b": 2000}, {"a":
"1993", "b": 1999}, {"a": "1994", "b": 1998}, {"a": "1995", "b": 1997}, {"a":
"1996", "b": 1996}, {"a": "1997", "b": 1995}, {"a": "1998", "b": 1994}, {"a":
"1999", "b": 1993}, {"a": "2000", "b": 1992}, {"a": "2001", "b": 1991}]}, "height":
400, "layer": [{"encoding": {"x": {"field": "a", "type": "temporal"}, "y": {"field":
"b", "type": "quantitative"}}, "mark": "circle"}, {"encoding": {"color": {"field":
"a", "legend": {"format": "%b %Y", "formatType": "time"}, "type": "temporal"},
"text": {"field": "a", "format": "%b `%y", "formatType": "time", "type":
"temporal"}, "x": {"axis": {"format": "%y", "formatType": "time"}, "field": "a",
"type": "temporal"}, "y": {"axis": {"format": ".2f", "formatType": "number"},
"field": "b", "scale": {"zero": false}, "type": "quantitative"}}, "mark": {"dx": 22,
"dy": 4, "type": "text"}}], "width": 600}
"""  #1907 (line in Coconut source)


@_coconut_tco  #1910 (line in Coconut source)
def multi_selectandzoom() -> VegaLite:  #1910 (line in Coconut source)
    return _coconut_tail_call_of(toVegaLite)([  #1910 (line in Coconut source)
        dataSequenceAs(0, 6.28, 0.1, "theta"),  #1911 (line in Coconut source)
        transform(calculateAs("cos(datum.theta)", "y")),  #1912 (line in Coconut source)
        vConcat([  #1913 (line in Coconut source)
            asSpec([  #1914 (line in Coconut source)
                encoding([  #1915 (line in Coconut source)
                    *position(X(), [PName("theta"), PmType(Quantitative()), PAxis([])]),  #1916 (line in Coconut source)
                    *position(Y(), [PName("y"), PmType(Quantitative()), PAxis([])])]),  #1917 (line in Coconut source)
                mark(Line(), []),  #1919 (line in Coconut source)
                selection(select("brush", Interval(), [  #1920 (line in Coconut source)
                    Encodings([ChX(), ChY()]),  #1921 (line in Coconut source)
                    SInitInterval(  #1922 (line in Coconut source)
                        Just((Number(0.2), Number(6))),  #1923 (line in Coconut source)
                        Just((Number(-0.8), Number(0.8))))]))]),  #1924 (line in Coconut source)
            asSpec([  #1928 (line in Coconut source)
                encoding([  #1929 (line in Coconut source)
                    *position(X(), [  #1930 (line in Coconut source)
                        PName("theta"),  #1931 (line in Coconut source)
                        PmType(Quantitative()),  #1932 (line in Coconut source)
                        PScale([SDomainOpt(DSelectionField("brush", "theta")),])]),  #1933 (line in Coconut source)
                    *position(Y(), [  #1935 (line in Coconut source)
                        PName("y"),  #1936 (line in Coconut source)
                        PmType(Quantitative()),  #1937 (line in Coconut source)
                        PScale([SDomainOpt(DSelectionChannel("brush", ChY())),])])]),  #1938 (line in Coconut source)
                mark(Circle(), [])])])])  #1941 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(multi_selectandzoom)  #1910 (line in Coconut source)


_EXPECTED_MULTI_SELECTANDZOOM = r"""
{"$schema": "https://vega.github.io/schema/vega-lite/v4.json", "data": {"sequence":
{"as": "theta", "start": 0, "step": 0.1, "stop": 6.28}}, "transform": [{"as": "y",
"calculate": "cos(datum.theta)"}], "vconcat": [{"encoding": {"x": {"axis": null,
"field": "theta", "type": "quantitative"}, "y": {"axis": null, "field": "y", "type":
"quantitative"}}, "mark": "line", "selection": {"brush": {"encodings": ["x", "y"],
"init": {"x": [0.2, 6], "y": [-0.8, 0.8]}, "type": "interval"}}}, {"encoding": {"x":
{"field": "theta", "scale": {"domain": {"field": "theta", "selection": "brush"}},
"type": "quantitative"}, "y": {"field": "y", "scale": {"domain": {"encoding": "y",
"selection": "brush"}}, "type": "quantitative"}}, "mark": "circle"}]}
"""  #1957 (line in Coconut source)


#: each visualization, and its JSON
EXAMPLES: _coconut.typing.Sequence[(_coconut.typing.Tuple[str, VegaLite, object])] = [  #1961 (line in Coconut source)
    (name, example(), json.loads(expected))  #1962 (line in Coconut source)
    for name, example, expected in [  #1963 (line in Coconut source)
        ("interaction_curhelp", interaction_curhelp, _EXPECTED_INTERACTION_CURHELP),  #1964 (line in Coconut source)
        ("geo_graticule2", geo_graticule2, _EXPECTED_GEO_GRATICULE2), (  #1965 (line in Coconut source)
            "conditional_axisdatecondition1",  #1967 (line in Coconut source)
            conditional_axisdatecondition1,  #1968 (line in Coconut source)
            _EXPECTED_CONDITIONAL_AXISDATECONDITION1),  #1969 (line in Coconut source)
        ("position_position5", position_position5, _EXPECTED_POSITION_POSITION5),  #1971 (line in Coconut source)
        ("legend_corners1", legend_corners1, _EXPECTED_LEGEND_CORNERS1), (  #1972 (line in Coconut source)
            "facet_trellisareaseattle",  #1974 (line in Coconut source)
            facet_trellisareaseattle,  #1975 (line in Coconut source)
            _EXPECTED_FACET_TRELLISAREASEATTLE), (  #1976 (line in Coconut source)
            "bar_baraxisspacesaving",  #1979 (line in Coconut source)
            bar_baraxisspacesaving,  #1980 (line in Coconut source)
            _EXPECTED_BAR_BARAXISSPACESAVING),  #1981 (line in Coconut source)
        ("config_titlecfg3", config_titlecfg3, _EXPECTED_CONFIG_TITLECFG3),  #1983 (line in Coconut source)
        ("geo_geo5", geo_geo5, _EXPECTED_GEO_GEO5),  #1984 (line in Coconut source)
        ("composite_boxplot3", composite_boxplot3, _EXPECTED_COMPOSITE_BOXPLOT3),  #1985 (line in Coconut source)
        ("advanced_transform1", advanced_transform1, _EXPECTED_ADVANCED_TRANSFORM1),  #1986 (line in Coconut source)
        ("scale_scale7", scale_scale7, _EXPECTED_SCALE_SCALE7), (  #1987 (line in Coconut source)
            "conditional_selectionheatmap",  #1989 (line in Coconut source)
            conditional_selectionheatmap,  #1990 (line in Coconut source)
            _EXPECTED_CONDITIONAL_SELECTIONHEATMAP), (  #1991 (line in Coconut source)
            "bar_layer_bar_labels_grey",  #1994 (line in Coconut source)
            bar_layer_bar_labels_grey,  #1995 (line in Coconut source)
            _EXPECTED_BAR_LAYER_BAR_LABELS_GREY), (  #1996 (line in Coconut source)
            "viewcomposition_columns4",  #1999 (line in Coconut source)
            viewcomposition_columns4,  #2000 (line in Coconut source)
            _EXPECTED_VIEWCOMPOSITION_COLUMNS4),  #2001 (line in Coconut source)
        ("data_impute2", data_impute2, _EXPECTED_DATA_IMPUTE2),  #2003 (line in Coconut source)
        ("axis_axis6c", axis_axis6c, _EXPECTED_AXIS_AXIS6C),  #2004 (line in Coconut source)
        ("sort_stack1", sort_stack1, _EXPECTED_SORT_STACK1),  #2005 (line in Coconut source)
        ("fillstroke_geo1", fillstroke_geo1, _EXPECTED_FILLSTROKE_GEO1),  #2006 (line in Coconut source)
        ("image_image1", image_image1, _EXPECTED_IMAGE_IMAGE1),  #2007 (line in Coconut source)
        ("bar_initialletter", bar_initialletter, _EXPECTED_BAR_INITIALLETTER),  #2008 (line in Coconut source)
        ("advanced_density2", advanced_density2, _EXPECTED_ADVANCED_DENSITY2), (  #2009 (line in Coconut source)
            "repeat_nested_concat_align",  #2011 (line in Coconut source)
            repeat_nested_concat_align,  #2012 (line in Coconut source)
            _EXPECTED_REPEAT_NESTED_CONCAT_ALIGN), (  #2013 (line in Coconut source)
            "conditional_selectioncondition5",  #2016 (line in Coconut source)
            conditional_selectioncondition5,  #2017 (line in Coconut source)
            _EXPECTED_CONDITIONAL_SELECTIONCONDITION5),  #2018 (line in Coconut source)
        ("data_data2", data_data2, _EXPECTED_DATA_DATA2),  #2020 (line in Coconut source)
        ("scale_axislimit", scale_axislimit, _EXPECTED_SCALE_AXISLIMIT),  #2021 (line in Coconut source)
        ("scatter_smoothing1", scatter_smoothing1, _EXPECTED_SCATTER_SMOOTHING1), (  #2022 (line in Coconut source)
            "conditional_axiscondition3",  #2024 (line in Coconut source)
            conditional_axiscondition3,  #2025 (line in Coconut source)
            _EXPECTED_CONDITIONAL_AXISCONDITION3), (  #2026 (line in Coconut source)
            "interaction_interaction7",  #2029 (line in Coconut source)
            interaction_interaction7,  #2030 (line in Coconut source)
            _EXPECTED_INTERACTION_INTERACTION7),  #2031 (line in Coconut source)
        ("legend_legend10", legend_legend10, _EXPECTED_LEGEND_LEGEND10),  #2033 (line in Coconut source)
        ("area_lasagna", area_lasagna, _EXPECTED_AREA_LASAGNA),  #2034 (line in Coconut source)
        ("geo_scribblemap1", geo_scribblemap1, _EXPECTED_GEO_SCRIBBLEMAP1),  #2035 (line in Coconut source)
        ("legend_limits1", legend_limits1, _EXPECTED_LEGEND_LIMITS1),  #2036 (line in Coconut source)
        ("advanced_advanced5", advanced_advanced5, _EXPECTED_ADVANCED_ADVANCED5),  #2037 (line in Coconut source)
        ("config_padding", config_padding, _EXPECTED_CONFIG_PADDING), (  #2038 (line in Coconut source)
            "interaction_interaction2",  #2040 (line in Coconut source)
            interaction_interaction2,  #2041 (line in Coconut source)
            _EXPECTED_INTERACTION_INTERACTION2),  #2042 (line in Coconut source)
        ("axis_axisstylex", axis_axisstylex, _EXPECTED_AXIS_AXISSTYLEX), (  #2044 (line in Coconut source)
            "conditional_markcondition1",  #2046 (line in Coconut source)
            conditional_markcondition1,  #2047 (line in Coconut source)
            _EXPECTED_CONDITIONAL_MARKCONDITION1),  #2048 (line in Coconut source)
        ("scale_scale5", scale_scale5, _EXPECTED_SCALE_SCALE5),  #2050 (line in Coconut source)
        ("data_pivot1", data_pivot1, _EXPECTED_DATA_PIVOT1),  #2051 (line in Coconut source)
        ("position_position12r", position_position12r, _EXPECTED_POSITION_POSITION12R),  #2052 (line in Coconut source)
        ("geo_graticule3", geo_graticule3, _EXPECTED_GEO_GRATICULE3),  #2053 (line in Coconut source)
        ("axis_multiline", axis_multiline, _EXPECTED_AXIS_MULTILINE), (  #2054 (line in Coconut source)
            "textformat_textformat1",  #2056 (line in Coconut source)
            textformat_textformat1,  #2057 (line in Coconut source)
            _EXPECTED_TEXTFORMAT_TEXTFORMAT1),  #2058 (line in Coconut source)
        ("multi_selectandzoom", multi_selectandzoom, _EXPECTED_MULTI_SELECTANDZOOM)]]  #2060 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #1961 (line in Coconut source)
