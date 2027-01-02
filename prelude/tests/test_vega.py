#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xa84c7221

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../prelude-source/tests/test_vega.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Graphics.Vega.VegaLite: Haskell's visualizations, whose JSON is the same, and options
that they don't have.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev142', '39', True)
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



import json  #6 (line in Coconut source)
if TYPE_CHECKING:  #7 (line in Coconut source)
    import typing as T  #7 (line in Coconut source)
else:  #7 (line in Coconut source)
    try:  #7 (line in Coconut source)
        T = _coconut.typing  #7 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #7 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #7 (line in Coconut source)

import pytest  #9 (line in Coconut source)

from prelude.base.io import unIO  #11 (line in Coconut source)
from prelude.base.types import Just  #12 (line in Coconut source)
from prelude.base.types import nothing  #12 (line in Coconut source)
from prelude.Data.Aeson import encode  #13 (line in Coconut source)
from prelude.Data.Aeson import toJSON  #13 (line in Coconut source)
_coconut_star_import_0 = _coconut_star_import(_coconut.globals(), "prelude.Graphics.Vega.VegaLite")  # NOQA (most of it is used)  #14 (line in Coconut source)
from prelude.Graphics.Vega.VegaLite import *  # NOQA (most of it is used)  #14 (line in Coconut source)
_coconut_star_import_0.finish()  # NOQA (most of it is used)  #14 (line in Coconut source)
from prelude.tests.vega_examples import EXAMPLES  #15 (line in Coconut source)


@_coconut_tco  #18 (line in Coconut source)
def _json(x: T.Any) -> T.Any:  #18 (line in Coconut source)
    return _coconut_tail_call_of(json.loads)(encode(toJSON(x)))  #18 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_json)  #18 (line in Coconut source)


def _pairs(x: T.Any) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[str, T.Any])]:  #21 (line in Coconut source)
    return [(name, _json(y)) for name, y in x.__pairs__()]  #21 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_pairs)  #21 (line in Coconut source)


@pytest.mark.parametrize("_name, plot, expected", EXAMPLES, ids=map(_coconut.operator.itemgetter((0)), EXAMPLES))  #24 (line in Coconut source)
def test_examples(_name, plot, expected):  #25 (line in Coconut source)
    assert _json(plot) == expected  #26 (line in Coconut source)



def test_builders():  #29 (line in Coconut source)
    """Lists that are joined, or in Haskell's way, with the rest last."""  #30 (line in Coconut source)
    horsepower: _coconut.typing.Sequence[PositionChannel] = [PName("Horsepower"), PmType(Quantitative())]  #31 (line in Coconut source)
    origin: _coconut.typing.Sequence[MarkChannel] = [MName("Origin"),]  #32 (line in Coconut source)
    joined = encoding([*position(X(), horsepower), *color(origin)])  #33 (line in Coconut source)
    assert joined == encoding(position(X(), horsepower) + color(origin))  #34 (line in Coconut source)
    assert joined == encoding(position(X(), horsepower, color(origin, [])))  #35 (line in Coconut source)
    assert _json(joined[1]) == {  #36 (line in Coconut source)
        "x": {"field": "Horsepower", "type": "quantitative"},  #37 (line in Coconut source)
        "color": {"field": "Origin"}}  #38 (line in Coconut source)
    assert _json(transform([])[1]) is None  #40 (line in Coconut source)



def test_mark_options():  #43 (line in Coconut source)
    parts = [MBorders, MBox, MMedian, MOutliers, MRule, MTicks]  #44 (line in Coconut source)
    names = ["borders", "box", "median", "outliers", "rule", "ticks"]  #45 (line in Coconut source)
    assert [_pairs(part([])) for part in parts] == [[(name, True),] for name in names]  #46 (line in Coconut source)
    assert [_pairs(part([MFill("red"),])) for part in parts] == [  #47 (line in Coconut source)
        [(name, {"fill": "red"}),] for name in names]  #48 (line in Coconut source)
    extents: T.Any = [  #50 (line in Coconut source)
        ConfidenceInterval(), StdErr(), StdDev(), Iqr(), ExRange(), IqrScale(3)]  #51 (line in Coconut source)
    assert [_pairs(MExtent(extent)) for extent in extents] == [  #53 (line in Coconut source)
        [("extent", x),] for x in ("ci", "stderr", "stdev", "iqr", "min-max", 3)]  #54 (line in Coconut source)
    assert _pairs(MTooltip(TTNone())) == [("tooltip", None),]  #56 (line in Coconut source)
    assert _json(mark(Arc(), [MInnerRadius(20), MCursor(CZoomIn())])[1]) == {  #57 (line in Coconut source)
        "type": "arc", "innerRadius": 20, "cursor": "zoom-in"}  #58 (line in Coconut source)



def test_configuration():  #62 (line in Coconut source)
    styles: T.Any = [  #63 (line in Coconut source)
        ArcStyle, AreaStyle, BarStyle, BoxplotStyle, CircleStyle, ErrorBandStyle,  #64 (line in Coconut source)
        ErrorBarStyle, GeoshapeStyle, ImageStyle, LineStyle, MarkStyle, PointStyle,  #65 (line in Coconut source)
        RectStyle, RuleStyle, SquareStyle, TextStyle, TickStyle, TrailStyle]  #66 (line in Coconut source)
    assert [_pairs(style([MOpacity(1),])) for style in styles] == [  #68 (line in Coconut source)
        [(style.__name__.replace("Style", "").lower(), {"opacity": 1}),]  #69 (line in Coconut source)
        for style in styles]  #70 (line in Coconut source)
    ends: T.Any = [Axis, AxisBottom, AxisLeft, AxisRight, AxisTop, AxisX, AxisY]  #72 (line in Coconut source)
    assert [_pairs(axis([Ticks(False),]))[0][0] for axis in ends] == [  #73 (line in Coconut source)
        "axis", "axisBottom", "axisLeft", "axisRight", "axisTop", "axisX", "axisY"]  #74 (line in Coconut source)
    kinds: T.Any = [AxisBand, AxisDiscrete, AxisPoint, AxisQuantitative, AxisTemporal]  #76 (line in Coconut source)
    assert [_pairs(axis(AxXY(), []))[0][0] for axis in kinds] == [  #77 (line in Coconut source)
        "axisBand", "axisDiscrete", "axisPoint", "axisQuantitative", "axisTemporal"]  #78 (line in Coconut source)
    assert _pairs(AxisBand(AxY(), [])) == [("axisYBand", {}),]  #80 (line in Coconut source)
    headers: T.Any = [  #81 (line in Coconut source)
        HeaderStyle, HeaderColumnStyle, HeaderFacetStyle, HeaderRowStyle]  #82 (line in Coconut source)
    assert [_pairs(header([HLabelLimit(9),])) for header in headers] == [  #84 (line in Coconut source)
        [(name, {"labelLimit": 9}),]  #85 (line in Coconut source)
        for name in ("header", "headerColumn", "headerFacet", "headerRow")]  #86 (line in Coconut source)
    assert _pairs(ScaleStyle([SCBandPaddingInner(0.2),])) == [  #88 (line in Coconut source)
        ("scale", {"bandPaddingInner": 0.2}),]  #89 (line in Coconut source)
    assert _pairs(ViewStyle([ViewBackgroundStyle([VBFill("red"),]), ViewFill("")])) == [  #91 (line in Coconut source)
        ("view", {"fill": None}),]  #92 (line in Coconut source)



def test_transformations():  #96 (line in Coconut source)
    methods: T.Any = [ImMin, ImMax, ImMean, ImMedian, ImValue]  #97 (line in Coconut source)
    assert [_pairs(ImMethod(method())) for method in methods] == [  #98 (line in Coconut source)
        [("method", name),] for name in ("min", "max", "mean", "median", "value")]  #99 (line in Coconut source)
    assert _json(transform([  #101 (line in Coconut source)
        *window([([WAggregateOp(Sum()), WField("x")], "y"),], [WFrame(nothing, Just(0)),]),  #102 (line in Coconut source)
        *filter(FRange("x", NumberRangeLL(2))),  #103 (line in Coconut source)
        *filter(FGreaterThanEq("x", Number(3)))  #104 (line in Coconut source)
        ])[1]) == [  #105 (line in Coconut source)
        {"window": [{"as": "y", "op": "sum", "field": "x"},], "frame": [None, 0]},  #106 (line in Coconut source)
        {"filter": {"field": "x", "range": [2, None]}},  #107 (line in Coconut source)
        {"filter": {"field": "x", "gte": 3}}]  #108 (line in Coconut source)



def test_names_and_times():  #112 (line in Coconut source)
    units: T.Any = [TU(YearMonth()), TUMaxBins(3), Utc(Day())]  #113 (line in Coconut source)
    assert [_json(unit) for unit in units] == [  #114 (line in Coconut source)
        "yearmonth", {"maxbins": 3}, "utcday"]  #115 (line in Coconut source)
    assert _json(TUStep(2, Hours())) == {"step": 2, "unit": "hours"}  #117 (line in Coconut source)
    assert _json(DateTime([DTYear(2019), DTMonth(Jun()), DTDay(Mon())])) == {  #118 (line in Coconut source)
        "year": 2019, "month": "Jun", "day": "Mon"}  #119 (line in Coconut source)
    assert _json([CubeHelix(0.5), HclLong()]) == [  #121 (line in Coconut source)
        {"type": "cubehelix", "gamma": 0.5}, {"type": "hcl-long"}]  #122 (line in Coconut source)



def test_pages(tmp_path):  #126 (line in Coconut source)
    plot = toVegaLite([  #127 (line in Coconut source)
        description("</script>"),  #128 (line in Coconut source)
        dataFromColumns([], dataColumn("x", Numbers([1, 2, 3]))),  #129 (line in Coconut source)
        mark(Tick()),  #130 (line in Coconut source)
        encoding(position(X(), [PName("x"), PmType(Quantitative())]))])  #131 (line in Coconut source)
    page = toHtml(plot)  #133 (line in Coconut source)
    assert "vega-embed" in page, TYPE_CHECKING or _coconut_assert_msg('"vega-embed" in page', 'page', page)  #134 (line in Coconut source)
    assert page.count("</script>") == toHtml(toVegaLite([])).count("</script>")  #135 (line in Coconut source)
    path = tmp_path / "plot.html"  #136 (line in Coconut source)
    unIO(toHtmlFile(str(path), plot))  #137 (line in Coconut source)
    assert path.read_text(encoding="utf-8") == page  #138 (line in Coconut source)
