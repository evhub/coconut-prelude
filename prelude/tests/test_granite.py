#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x30fd0a09

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../prelude-source/tests/test_granite.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Granite, compared with what Haskell's granite package makes of the charts in its tests.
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



import hashlib  #5 (line in Coconut source)
import math  #6 (line in Coconut source)
import re  #7 (line in Coconut source)
if TYPE_CHECKING:  #8 (line in Coconut source)
    import typing as T  #8 (line in Coconut source)
else:  #8 (line in Coconut source)
    try:  #8 (line in Coconut source)
        T = _coconut.typing  #8 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #8 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #8 (line in Coconut source)
from xml.etree import ElementTree  #9 (line in Coconut source)

import pytest  #11 (line in Coconut source)

from prelude.base.classes import liftA2  #13 (line in Coconut source)
from prelude.base.types import Just  #14 (line in Coconut source)
from prelude.base.types import nothing  #14 (line in Coconut source)
from prelude.Data.Maybe import fromJust  #15 (line in Coconut source)
import prelude.Granite as Terminal  #16 (line in Coconut source)
from prelude.Granite import AxisEnv  #17 (line in Coconut source)
from prelude.Granite import Blue  #17 (line in Coconut source)
from prelude.Granite import BrightBlue  #17 (line in Coconut source)
from prelude.Granite import Color  #17 (line in Coconut source)
from prelude.Granite import Default  #17 (line in Coconut source)
from prelude.Granite import FlameNode  #17 (line in Coconut source)
from prelude.Granite import LegendBottom  #17 (line in Coconut source)
from prelude.Granite import LegendNone  #17 (line in Coconut source)
from prelude.Granite import LegendRight  #17 (line in Coconut source)
from prelude.Granite import Plot  #17 (line in Coconut source)
from prelude.Granite import Red  #17 (line in Coconut source)
from prelude.Granite import ansiCode  #17 (line in Coconut source)
from prelude.Granite import ansiOff  #17 (line in Coconut source)
from prelude.Granite import ansiOn  #17 (line in Coconut source)
from prelude.Granite import bins  #17 (line in Coconut source)
from prelude.Granite import defFlameOpts  #17 (line in Coconut source)
from prelude.Granite import defPlot  #17 (line in Coconut source)
from prelude.Granite import flameDiff  #17 (line in Coconut source)
from prelude.Granite import paint  #17 (line in Coconut source)
from prelude.Granite import series  #17 (line in Coconut source)
from prelude.Granite.Chart import scatterChart  #39 (line in Coconut source)
from prelude.Granite.Figure import Above  #40 (line in Coconut source)
from prelude.Granite.Figure import Beside  #40 (line in Coconut source)
from prelude.Granite.Figure import above  #40 (line in Coconut source)
from prelude.Granite.Figure import beside  #40 (line in Coconut source)
from prelude.Granite.Figure import figureToScene  #40 (line in Coconut source)
from prelude.Granite.Figure import hconcat  #40 (line in Coconut source)
from prelude.Granite.Figure import renderFigureSvg  #40 (line in Coconut source)
from prelude.Granite.Figure import renderFigureTerminal  #40 (line in Coconut source)
from prelude.Granite.Figure import single  #40 (line in Coconut source)
from prelude.Granite.Figure import vconcat  #40 (line in Coconut source)
from prelude.Granite.Internal.Gauss import wrapped  #52 (line in Coconut source)
from prelude.Granite.Position import applyPosition  #53 (line in Coconut source)
from prelude.Granite.Render.Pipeline import renderChartSvg  #54 (line in Coconut source)
from prelude.Granite.Render.Pipeline import renderChartTerminal  #54 (line in Coconut source)
from prelude.Granite.Render.Scene import MRect  #55 (line in Coconut source)
from prelude.Granite.Render.Scene import MTranslate  #55 (line in Coconut source)
from prelude.Granite.Render.Scene import Rect  #55 (line in Coconut source)
from prelude.Granite.Render.Scene import Scene  #55 (line in Coconut source)
from prelude.Granite.Render.Scene import Mark  #55 (line in Coconut source)
from prelude.Granite.Render.Scene import Style  #55 (line in Coconut source)
import prelude.Granite.Render.Svg as RenderSvg  #63 (line in Coconut source)
import prelude.Granite.Render.Terminal as RenderTerminal  #64 (line in Coconut source)
from prelude.Granite.Scale import niceNum  #65 (line in Coconut source)
from prelude.Granite.Scale import niceTicks  #65 (line in Coconut source)
from prelude.Granite.Scale import train  #65 (line in Coconut source)
from prelude.Granite.Spec import Base10  #66 (line in Coconut source)
from prelude.Granite.Spec import BinByCount  #66 (line in Coconut source)
from prelude.Granite.Spec import BinByEdges  #66 (line in Coconut source)
from prelude.Granite.Spec import BinByWidth  #66 (line in Coconut source)
from prelude.Granite.Spec import Chart  #66 (line in Coconut source)
from prelude.Granite.Spec import ColNum  #66 (line in Coconut source)
from prelude.Granite.Spec import DataFrame  #66 (line in Coconut source)
from prelude.Granite.Spec import Expand  #66 (line in Coconut source)
from prelude.Granite.Spec import GeomBar  #66 (line in Coconut source)
from prelude.Granite.Spec import PosDodge  #66 (line in Coconut source)
from prelude.Granite.Spec import PosFill  #66 (line in Coconut source)
from prelude.Granite.Spec import PosIdentity  #66 (line in Coconut source)
from prelude.Granite.Spec import PosJitter  #66 (line in Coconut source)
from prelude.Granite.Spec import PosStack  #66 (line in Coconut source)
from prelude.Granite.Spec import SIdentity  #66 (line in Coconut source)
from prelude.Granite.Spec import SizePixels  #66 (line in Coconut source)
from prelude.Granite.Spec import SizeResponsive  #66 (line in Coconut source)
from prelude.Granite.Spec import SLinear  #66 (line in Coconut source)
from prelude.Granite.Spec import SLog  #66 (line in Coconut source)
from prelude.Granite.Spec import SReverse  #66 (line in Coconut source)
from prelude.Granite.Spec import SSqrt  #66 (line in Coconut source)
from prelude.Granite.Spec import SumMean  #66 (line in Coconut source)
from prelude.Granite.Spec import SumMedian  #66 (line in Coconut source)
from prelude.Granite.Spec import SumSum  #66 (line in Coconut source)
from prelude.Granite.Spec import defScaleOpts  #66 (line in Coconut source)
from prelude.Granite.Spec import lookupColumn  #66 (line in Coconut source)
from prelude.Granite.Stat import binData  #94 (line in Coconut source)
from prelude.Granite.Stat import boxplotSummary  #94 (line in Coconut source)
from prelude.Granite.Stat import countByCategory  #94 (line in Coconut source)
from prelude.Granite.Stat import kdeData  #94 (line in Coconut source)
from prelude.Granite.Stat import smoothLm  #94 (line in Coconut source)
from prelude.Granite.Stat import smoothMovingAvg  #94 (line in Coconut source)
from prelude.Granite.Stat import summarizeByCategory  #94 (line in Coconut source)
import prelude.Granite.String as String  #103 (line in Coconut source)
import prelude.Granite.Svg as Svg  #104 (line in Coconut source)
from prelude.Test.QuickCheck import Gen  #105 (line in Coconut source)
from prelude.Test.QuickCheck import assertProperty  #105 (line in Coconut source)
from prelude.Test.QuickCheck import choose  #105 (line in Coconut source)
from prelude.Test.QuickCheck import forAll  #105 (line in Coconut source)
from prelude.tests.granite_examples import CHARTS  #106 (line in Coconut source)
from prelude.tests.granite_examples import PRIMITIVES  #106 (line in Coconut source)
from prelude.tests.granite_examples import SVGS  #106 (line in Coconut source)
from prelude.tests.granite_examples import TEXTS  #106 (line in Coconut source)
from prelude.tests.granite_examples import frame  #106 (line in Coconut source)
from prelude.tests.granite_examples import layer  #106 (line in Coconut source)


@_coconut_tco  #109 (line in Coconut source)
def plain(text: str) -> str:  #109 (line in Coconut source)
    """A chart without its colors or the spaces at the ends of lines."""  #110 (line in Coconut source)
    return _coconut_tail_call_of("\n".join([_coconut_obj.rstrip() for _coconut_obj in re.sub("\x1b\\[[0-9]*m", "", text).split("\n")]).rstrip)(  #111 (line in Coconut source)
        "\n")  #112 (line in Coconut source)


# What Haskell makes


if not TYPE_CHECKING: _coconut_lazy_annotate_def(plain)  #109 (line in Coconut source)


@pytest.mark.parametrize("name", sorted(SVGS))  #119 (line in Coconut source)
@_coconut_lazy_annotated  #120 (line in Coconut source)
def test_svg_of_examples(name: str) -> None:  #120 (line in Coconut source)
    found = (  #121 (line in Coconut source)
        RenderSvg.renderScene(PRIMITIVES)  #122 (line in Coconut source)
        if name == "primitives"  #123 (line in Coconut source)
        else renderChartSvg(CHARTS[name]))  #124 (line in Coconut source)
    assert hashlib.sha256(found.encode("utf-8")).hexdigest() == SVGS[name], found  #126 (line in Coconut source)



@pytest.mark.parametrize("name", sorted(TEXTS))  #129 (line in Coconut source)
@_coconut_lazy_annotated  #130 (line in Coconut source)
def test_text_of_examples(name: str) -> None:  #130 (line in Coconut source)
    found = (  #131 (line in Coconut source)
        RenderTerminal.renderScene(PRIMITIVES)  #132 (line in Coconut source)
        if name == "primitives"  #133 (line in Coconut source)
        else renderChartTerminal(CHARTS[name]))  #134 (line in Coconut source)
    assert plain(found) == TEXTS[name][1:-1]  #136 (line in Coconut source)



def test_lines_have_their_color_in_a_terminal() -> None:  #139 (line in Coconut source)
    assert "\x1b[9" in renderChartTerminal(CHARTS["line-basic"])  #140 (line in Coconut source)


# The quick charts


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_lines_have_their_color_in_a_terminal)  #139 (line in Coconut source)


SINE = [series("sin", [(x / 5, math.sin(x / 5)) for x in range(40)]),]  #146 (line in Coconut source)
POINTS = [series("one", [(1, 1), (2, 2)]), series("two", [(1, 2), (2, 1)])]  #147 (line in Coconut source)
SMALL = defPlot._replace(widthChars=30, heightChars=6, plotTitle="A title")  #148 (line in Coconut source)

QUICK: T.Mapping[str, _coconut.typing.Callable[[T.Any, Plot], str]] = {  #150 (line in Coconut source)
    "scatter": lambda m, p: m.scatter(POINTS, p),  #151 (line in Coconut source)
    "lineGraph": lambda m, p: m.lineGraph(SINE, p),  #152 (line in Coconut source)
    "bars": lambda m, p: m.bars([("Apple", 10), ("Pear", 20)], p),  #153 (line in Coconut source)
    "stackedBars": lambda m, p: (  #154 (line in Coconut source)
        m.stackedBars([("Q1", [("a", 1), ("b", 2)]), ("Q2", [("a", 2), ("b", 2)])], p)),  #155 (line in Coconut source)
    "histogram": lambda m, p: m.histogram(bins(5, 0, 10), range(1, 11), p),  #157 (line in Coconut source)
    "pie": lambda m, p: m.pie([("A", 25), ("B", 50), ("C", 25)], p),  #158 (line in Coconut source)
    "heatmap": lambda m, p: m.heatmap([[1, 2, 3], [4, 5, 6]], p),  #159 (line in Coconut source)
    "boxPlot": lambda m, p: m.boxPlot([("g", range(1, 11)), ("h", range(2, 22, 2))], p),  #160 (line in Coconut source)
    "gauss": lambda m, p: m.gauss(  #161 (line in Coconut source)
        [1, 2, 2, 3, 3, 3, 4, 4, 5], [("me", 4.5), ("you", 2)], p),  #162 (line in Coconut source)
    "area": lambda m, p: m.area(SINE, p),  #164 (line in Coconut source)
    "ribbon": lambda m, p: m.ribbon([("r", [(0, 1, 2), (1, 2, 4)]),], p),  #165 (line in Coconut source)
    "density": lambda m, p: m.density([("d", [1, 2, 2, 3]),], p),  #166 (line in Coconut source)
    "errorBars": lambda m, p: m.errorBars([("e", [(1, 2, 1, 3), (2, 3, 2, 4)]),], p),  #167 (line in Coconut source)
    "funnel": lambda m, p: m.funnel([("seen", 100), ("bought", 20)], p),  #168 (line in Coconut source)
    "polarLine": lambda m, p: m.polarLine([("p", [(i, 3) for i in range(7)]),], p),  #169 (line in Coconut source)
    "waterfall": lambda m, p: m.waterfall([("start", 0, 5), ("more", 5, 8)], p),  #170 (line in Coconut source)
    "distPlot": lambda m, p: m.distPlot([("d", [1, 2, 2, 3, 3, 3]),], p)}  #171 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #150 (line in Coconut source)


@pytest.mark.parametrize("name", QUICK)  #175 (line in Coconut source)
@pytest.mark.parametrize(  #176 (line in Coconut source)
    "plot", [  #177 (line in Coconut source)
        SMALL,  #179 (line in Coconut source)
        defPlot,  #180 (line in Coconut source)
        SMALL._replace(legendPos=LegendBottom()),  #181 (line in Coconut source)
        SMALL._replace(legendPos=LegendNone(), plotTitle=""),  #182 (line in Coconut source)
        defPlot._replace(widthChars=0, heightChars=0)])  #183 (line in Coconut source)
@_coconut_lazy_annotated  #186 (line in Coconut source)
def test_quick_charts(name: str, plot: Plot) -> None:  #186 (line in Coconut source)
    shown = QUICK[name](Terminal, plot)  #187 (line in Coconut source)
    assert shown  #188 (line in Coconut source)
    assert shown == QUICK[name](String, plot)  #189 (line in Coconut source)
    drawn = QUICK[name](Svg, plot)  #190 (line in Coconut source)
    assert ElementTree.fromstring(drawn).tag.endswith("svg")  #191 (line in Coconut source)
    assert "nan" not in drawn and "inf" not in drawn  #192 (line in Coconut source)
    if plot is SMALL:  #193 (line in Coconut source)
        assert "A title" in plain(shown)  #194 (line in Coconut source)
        assert "A title" in drawn, TYPE_CHECKING or _coconut_assert_msg('"A title" in drawn', 'drawn', drawn)  #195 (line in Coconut source)



@pytest.mark.parametrize("m", [Terminal, Svg])  #198 (line in Coconut source)
@_coconut_lazy_annotated  #199 (line in Coconut source)
def test_quick_charts_without_data(m) -> None:  #199 (line in Coconut source)
    assert all([  #200 (line in Coconut source)
            m.scatter([]),  #202 (line in Coconut source)
            m.lineGraph([]),  #203 (line in Coconut source)
            m.bars([]),  #204 (line in Coconut source)
            m.stackedBars([]),  #205 (line in Coconut source)
            m.histogram(bins(5, 0, 10), []),  #206 (line in Coconut source)
            m.pie([]),  #207 (line in Coconut source)
            m.heatmap([]),  #208 (line in Coconut source)
            m.boxPlot([]),  #209 (line in Coconut source)
            m.boxPlot([("one", [5,]),]),  #210 (line in Coconut source)
            m.gauss([], [])])  #211 (line in Coconut source)



def test_line_graph() -> None:  #216 (line in Coconut source)
    plot = SMALL._replace(heightChars=4, widthChars=20, legendPos=LegendBottom())  #217 (line in Coconut source)
    assert plain(Terminal.lineGraph([("up", [(2, 2), (0, 0), (1, 1)]),], plot)).split("\n") == (  #218 (line in Coconut source)
        LINE.strip("\n").split("\n"))  #219 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_line_graph)  #216 (line in Coconut source)


LINE = """
A title
   2.1│               ⣀⡠⠤⠒
      │         ⣀⡠⠤⠒⠊⠉
   1.0│    ⢀⡠⠔⠒⠉
  -0.1│ ⠤⠒⠉⠁
      └────────────────────
       -0.1      1.0      2.1

           ⣿ up
"""  #233 (line in Coconut source)


def test_plots() -> None:  #236 (line in Coconut source)
    assert defPlot.widthChars == 60, TYPE_CHECKING or _coconut_assert_msg('defPlot.widthChars == 60', 'defPlot.widthChars', defPlot.widthChars)  #237 (line in Coconut source)
    assert defPlot.legendPos == LegendRight()  #238 (line in Coconut source)
    assert (defPlot.xBounds, defPlot.plotTitle) == ((nothing, nothing), "")  #239 (line in Coconut source)
    assert tuple(bins(10, 100, 0)) == (10, 0, 100)  #240 (line in Coconut source)
    assert bins(-5, 0, 100).nBins == 1  #241 (line in Coconut source)
    env = AxisEnv((0, 10), 0, 5)  #242 (line in Coconut source)
    assert [defPlot.xFormatter(env, 10, v) for v in (0, 5.5, 50000, 0.001)] == [  #243 (line in Coconut source)
        "0.0",  #244 (line in Coconut source)
        "5.5",  #245 (line in Coconut source)
        "5.0e4",  #246 (line in Coconut source)
        "1.0e-3"]  #247 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_plots)  #236 (line in Coconut source)


def test_colors() -> None:  #251 (line in Coconut source)
    assert [ansiCode(c) for c in (Red, BrightBlue, Default)] == [31, 94, 39]  #252 (line in Coconut source)
    assert ansiOn(Blue) == "\x1b[34m"  #253 (line in Coconut source)
    assert paint(Red, "X") == "\x1b[31mX" + ansiOff  #254 (line in Coconut source)
    assert paint(Red, " ") == " "  #255 (line in Coconut source)
    # one that terminals may not have is the closest of those that they do
    assert ansiCode(Color(250, 5, 5)) in (31, 91)  #257 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_colors)  #251 (line in Coconut source)


def test_haskells_hash_overflows() -> None:  #260 (line in Coconut source)
    assert wrapped(2**63) == -(2**63)  #261 (line in Coconut source)
    assert wrapped(2**64 + 5) == 5  #262 (line in Coconut source)


# Figures


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_haskells_hash_overflows)  #260 (line in Coconut source)


@_coconut_tco  #268 (line in Coconut source)
def titled(name: str) -> Chart:  #268 (line in Coconut source)
    return _coconut_tail_call_of(scatterChart)(  #268 (line in Coconut source)
        [("s", [(0, 0), (1, 1), (2, 4)]),], Just(name))  #269 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(titled)  #268 (line in Coconut source)


a, b, c = map(_coconut_base_compose(titled, (single, 0, False)), ["Alpha", "Beta", "Gamma"])  #273 (line in Coconut source)


def moves(scene: Scene) -> T.List[(_coconut.typing.Tuple[float, float])]:  #276 (line in Coconut source)
    return [(m.dx, m.dy) for m in scene.sceneMarks if (isinstance)(m, MTranslate)]  #277 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(moves)  #276 (line in Coconut source)


def test_figures_join() -> None:  #280 (line in Coconut source)
    assert ((beside)(((beside)(a, b)), c)) == Beside([a, b, c])  #281 (line in Coconut source)
    assert ((above)(((above)(a, b)), c)) == Above([a, b, c])  #282 (line in Coconut source)
    assert ((above)(((beside)(a, b)), c)) == Above([Beside([a, b]), c])  #283 (line in Coconut source)
    assert hconcat([a,]) == a == vconcat([a,])  #284 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_figures_join)  #280 (line in Coconut source)


def test_figures_are_laid_out() -> None:  #287 (line in Coconut source)
    row = figureToScene((beside)(a, b))  #288 (line in Coconut source)
    assert moves(row) == [(0, 0), (620, 0)]  #289 (line in Coconut source)
    assert (row.sceneWidth, row.sceneHeight) == (1220, 320)  #290 (line in Coconut source)
    column = figureToScene((above)(a, b))  #291 (line in Coconut source)
    assert moves(column) == [(0, 0), (0, 336)]  #292 (line in Coconut source)
    assert (column.sceneWidth, column.sceneHeight) == (600, 656)  #293 (line in Coconut source)
    odd = single(titled("Odd")._replace(chartSize=SizePixels(605, 100)))  #294 (line in Coconut source)
    assert moves(figureToScene((beside)(odd, b))) == [(0, 0), (630, 0)]  #295 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_figures_are_laid_out)  #287 (line in Coconut source)


def test_figures_as_svg() -> None:  #298 (line in Coconut source)
    drawn = renderFigureSvg((beside)(a, b))  #299 (line in Coconut source)
    assert all(  #300 (line in Coconut source)
        (part in drawn  #301 (line in Coconut source)
        for part in (  #302 (line in Coconut source)
            'viewBox="0 0 1220 320"',  #303 (line in Coconut source)
            'transform="translate(620,0)"',  #304 (line in Coconut source)
            "Alpha",  #305 (line in Coconut source)
            "Beta")))  #306 (line in Coconut source)
    x = single(titled("x")._replace(chartSize=SizeResponsive(1.5)))  #309 (line in Coconut source)
    assert "preserveAspectRatio" in renderFigureSvg((beside)(x, x))  #310 (line in Coconut source)
    assert "preserveAspectRatio" not in renderFigureSvg((beside)(x, b))  #311 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_figures_as_svg)  #298 (line in Coconut source)


def row_of(name: str, text: str) -> int:  #314 (line in Coconut source)
    return next((i for i, line in enumerate(text.split("\n")) if name in line))  #315 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(row_of)  #314 (line in Coconut source)


def test_figures_in_a_terminal() -> None:  #318 (line in Coconut source)
    row = renderFigureTerminal((beside)(a, b))  #319 (line in Coconut source)
    assert row_of("Alpha", row) == row_of("Beta", row)  #320 (line in Coconut source)
    column = renderFigureTerminal((above)(a, b))  #321 (line in Coconut source)
    assert row_of("Alpha", column) < 20 < row_of("Beta", column)  #322 (line in Coconut source)
    blue = Style(styleFill=Just(BrightBlue))  #323 (line in Coconut source)

    @_coconut_tco  #325 (line in Coconut source)
    def drawn(mark: Mark) -> str:  #325 (line in Coconut source)
        return _coconut_tail_call_of(RenderTerminal.renderScene)(  #325 (line in Coconut source)
            Scene(100, 64, [mark,]))  #326 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(drawn, None, lambda: {"Mark": lambda: Mark, "str": lambda: str})  #325 (line in Coconut source)


    assert drawn(MTranslate(30, 32, [MRect(Rect(0, 0, 20, 16), blue),])) == drawn(  #329 (line in Coconut source)
        MRect(Rect(30, 32, 20, 16), blue))  #330 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_figures_in_a_terminal)  #318 (line in Coconut source)


def test_flame_graphs() -> None:  #334 (line in Coconut source)
    tree = FlameNode(  #335 (line in Coconut source)
        "root",  #336 (line in Coconut source)
        9.0e6,  #337 (line in Coconut source)
        7.0e6, [  #338 (line in Coconut source)
            FlameNode("parse<Module>", 8.0e6, 2.0e6, [FlameNode("lexer", 1.0e6, 3.0e6),]),  #340 (line in Coconut source)
            FlameNode("check", 1.0e6, 5.0e6)])  #341 (line in Coconut source)
    drawn = flameDiff(tree, defFlameOpts._replace(foTitle="My flame"))  #344 (line in Coconut source)
    assert all(  #345 (line in Coconut source)
        (part in drawn  #346 (line in Coconut source)
        for part in (  #347 (line in Coconut source)
            "My flame",  #348 (line in Coconut source)
            "#ce5050",  #349 (line in Coconut source)
            "#5064ce",  #350 (line in Coconut source)
            "<title>parse&lt;Module&gt; (+8MB / -2MB)</title>")))  #351 (line in Coconut source)
    groups = ElementTree.fromstring(drawn).findall("{http://www.w3.org/2000/svg}g")  #354 (line in Coconut source)
    # each is as wide as its bytes, from the widest
    assert [  #356 (line in Coconut source)
        sum((float(r.attrib["width"]) for r in g if r.tag.endswith("rect")))  #357 (line in Coconut source)
        for g in groups  #358 (line in Coconut source)
        ] == pytest.approx([1200, 750, 300, 450])  #359 (line in Coconut source)
    assert "lexer" not in flameDiff(tree, defFlameOpts._replace(foMaxDepth=1))  #360 (line in Coconut source)


# Statistics


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_flame_graphs)  #334 (line in Coconut source)


def test_bins_of_data() -> None:  #366 (line in Coconut source)
    mids, counts = binData(BinByCount(5), [i + 0.5 for i in range(10)])  #367 (line in Coconut source)
    assert (len(mids), list(counts)) == (5, [2,] * 5)  #368 (line in Coconut source)
    assert sum(binData(BinByWidth(1), [0, 0.5, 1.2, 1.8, 2.1])[1]) == 5  #369 (line in Coconut source)
    assert list(binData(BinByEdges([0, 1, 2, 3]), [0.5, 1.5, 2.5, 2.7])[1]) == [1, 1, 2]  #370 (line in Coconut source)
    assert [list(xs) for xs in binData(BinByCount(5), [])] == [[], []]  #371 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_bins_of_data)  #366 (line in Coconut source)


def test_summaries() -> None:  #374 (line in Coconut source)
    xs, ys = kdeData(64, range(6))  #375 (line in Coconut source)
    assert (len(xs), len(ys)) == (64, 64)  #376 (line in Coconut source)
    assert all((y >= 0 for y in ys))  #377 (line in Coconut source)
    assert smoothLm(range(5), [1, 3, 5, 7, 9]) == pytest.approx([1, 3, 5, 7, 9])  #378 (line in Coconut source)
    assert list(smoothMovingAvg(1, [1, 2, 3])) == [1, 2, 3]  #379 (line in Coconut source)
    assert list(smoothMovingAvg(3, [3,] * 5)) == [3,] * 5  #380 (line in Coconut source)
    box = boxplotSummary(range(1, 10))  #381 (line in Coconut source)
    assert (box.yMin, box.q1, box.med, box.q3, box.yMax) == (1, 3, 5, 7, 9)  #382 (line in Coconut source)
    assert list(countByCategory([*"babca",])) == [("b", 2), ("a", 2), ("c", 1)]  #383 (line in Coconut source)
    rows = [("a", 1.0), ("a", 3.0), ("b", 10.0), ("b", 20.0)]  #384 (line in Coconut source)
    assert list(summarizeByCategory(SumMean(), rows)) == [("a", 2), ("b", 15)]  #385 (line in Coconut source)
    assert list(summarizeByCategory(SumSum(), rows)) == [("a", 4), ("b", 30)]  #386 (line in Coconut source)
    assert list(summarizeByCategory(SumMedian(), [*rows, ("a", 2.0)])) == [  #387 (line in Coconut source)
        ("a", 2),  #388 (line in Coconut source)
        ("b", 15)]  #389 (line in Coconut source)


# Scales


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_summaries)  #374 (line in Coconut source)


def _domain(low: float, span: float) -> (_coconut.typing.Tuple[float, float]):  #396 (line in Coconut source)
    return (low, low + span)  #396 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_domain)  #396 (line in Coconut source)


domains: Gen[T.Any] = liftA2(  #399 (line in Coconut source)
    _domain, choose((-1000.0, 1000.0)), choose((0.5, 1000.0)))  #400 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #399 (line in Coconut source)


def test_nice_numbers() -> None:  #404 (line in Coconut source)
    assert [niceNum(x, False) for x in (1, 2, 5, 10, 100, 0.5, 0.1)] == pytest.approx(  #405 (line in Coconut source)
        [1, 2, 5, 10, 100, 0.5, 0.1])  #406 (line in Coconut source)

    def nice(domain: (_coconut.typing.Tuple[float, float])) -> bool:  #409 (line in Coconut source)
        _coconut_where_ticks_0 = niceTicks(domain, 5)  #416 (line in Coconut source)
        _coconut_where_step_0 = _coconut_where_ticks_0[1] - _coconut_where_ticks_0[0]  #417 (line in Coconut source)
        _coconut_where_mantissa_0 = _coconut_where_step_0 / 10**math.floor(math.log10(_coconut_where_step_0))  #418 (line in Coconut source)

        return (2 <= len(_coconut_where_ticks_0) <= 12  #410 (line in Coconut source)
            and _coconut_where_ticks_0[0] <= domain[0] + 1e-9  #411 (line in Coconut source)
            and _coconut_where_ticks_0[-1] >= domain[1] - 1e-9  #412 (line in Coconut source)
            and all((x < y for x, y in zip(_coconut_where_ticks_0, _coconut_where_ticks_0[1:])))  #413 (line in Coconut source)
            and any((abs(_coconut_where_mantissa_0 - m) < 1e-6 for m in (1, 2, 2.5, 5, 10))))  #414 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(nice, None, lambda: {"_coconut": lambda: _coconut, "float": lambda: float, "bool": lambda: bool})  #409 (line in Coconut source)


    assertProperty(forAll(domains, nice))  #420 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_nice_numbers)  #404 (line in Coconut source)


def test_scales() -> None:  #423 (line in Coconut source)
    def round_trip(domain: (_coconut.typing.Tuple[float, float])) -> bool:  #424 (line in Coconut source)
        _coconut_where_inner_0 = SLinear(defScaleOpts._replace(scaleExpand=Expand(0, 0)))  #430 (line in Coconut source)
        _coconut_where_s_0 = train(_coconut_where_inner_0, domain)  #431 (line in Coconut source)
        _coconut_where_back_0 = train(SReverse(_coconut_where_inner_0), domain)  #432 (line in Coconut source)
        _coconut_where_low_0, _coconut_where_high_0 = _coconut_where_s_0.tsDomain  #433 (line in Coconut source)
        _coconut_where_middle_0 = _coconut_where_low_0 + (_coconut_where_high_0 - _coconut_where_low_0) * 0.3  #434 (line in Coconut source)

        return (abs(_coconut_where_s_0.tsProject(_coconut_where_low_0)) < 1e-9  #425 (line in Coconut source)
            and abs(_coconut_where_s_0.tsProject(_coconut_where_high_0) - 1) < 1e-9  #426 (line in Coconut source)
            and abs(_coconut_where_s_0.tsUnproject(_coconut_where_s_0.tsProject(_coconut_where_middle_0)) - _coconut_where_middle_0) < 1e-6  #427 (line in Coconut source)
            and abs(_coconut_where_s_0.tsProject(_coconut_where_middle_0) + _coconut_where_back_0.tsProject(_coconut_where_middle_0) - 1) < 1e-6)  #428 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(round_trip, None, lambda: {"_coconut": lambda: _coconut, "float": lambda: float, "bool": lambda: bool})  #424 (line in Coconut source)


    assertProperty(forAll(domains, round_trip))  #436 (line in Coconut source)
    wider = train(SLinear(defScaleOpts._replace(scaleExpand=Expand(0.1, 0))), (0, 10))  #437 (line in Coconut source)
    assert wider.tsDomain == pytest.approx((-1, 11))  #438 (line in Coconut source)
    log = train(SLog(Base10(), defScaleOpts), (1, 1000))  #439 (line in Coconut source)
    assert set(log.tsBreaks) >= {10, 100}  #440 (line in Coconut source)
    assert log.tsProject(0.0001) >= -1e-6  #441 (line in Coconut source)
    assert len(train(SLog(Base10(), defScaleOpts), (0, 100)).tsBreaks) <= 12  #442 (line in Coconut source)
    root = train(SSqrt(defScaleOpts), (0, 100))  #443 (line in Coconut source)
    assert abs(root.tsProject(25) - 0.5) < 0.1  #444 (line in Coconut source)
    assert root.tsProject(50) > root.tsProject(25)  #445 (line in Coconut source)
    same = train(SIdentity(), (0, 10))  #446 (line in Coconut source)
    assert (same.tsProject(5), same.tsUnproject(7)) == (5, 7)  #447 (line in Coconut source)


# Positions


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_scales)  #423 (line in Coconut source)


STACK = layer(GeomBar(), X="x", Y="y", Group="series").layerMapping  #453 (line in Coconut source)
ROWS = frame(x=[1, 1, 2, 2], y=[10, 20, 15, 25], series=["A", "B", "A", "B"])  #454 (line in Coconut source)


def numbers(name: str, df: DataFrame) -> _coconut.typing.Sequence[float]:  #457 (line in Coconut source)
    return (((T.cast)(ColNum,  #459 (line in Coconut source)
        fromJust(lookupColumn(name, df))))  #458 (line in Coconut source)
        .nums)  #460 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(numbers)  #457 (line in Coconut source)


def test_positions() -> None:  #464 (line in Coconut source)
    assert applyPosition(PosIdentity(), STACK, ROWS) == ROWS  #465 (line in Coconut source)
    stacked = applyPosition(PosStack(), STACK, ROWS)  #466 (line in Coconut source)
    assert list(numbers("y", stacked)) == [10, 30, 15, 40]  #467 (line in Coconut source)
    assert list(numbers("__ybase", stacked)) == [0, 10, 0, 15]  #468 (line in Coconut source)
    filled = applyPosition(PosFill(), STACK, ROWS)  #469 (line in Coconut source)
    assert list(numbers("y", filled)) == pytest.approx([1 / 3, 1, 3 / 8, 1])  #470 (line in Coconut source)
    dodged = applyPosition(PosDodge(0.3), STACK, ROWS)  #471 (line in Coconut source)
    assert list(numbers("x", dodged)) == pytest.approx([0.85, 1.15, 1.85, 2.15])  #472 (line in Coconut source)
    jittered = applyPosition(PosJitter(0.2, 0.5), STACK, ROWS)  #473 (line in Coconut source)
    assert jittered == applyPosition(PosJitter(0.2, 0.5), STACK, ROWS) != ROWS  #474 (line in Coconut source)
    assert all((abs(x - y) <= 0.2 for x, y in zip(numbers("x", jittered), [1, 1, 2, 2])))  #475 (line in Coconut source)
    assert all(  #476 (line in Coconut source)
        (abs(x - y) <= 0.5 for x, y in zip(numbers("y", jittered), [10, 20, 15, 25])))  #477 (line in Coconut source)
    alone = layer(GeomBar(), X="x", Y="y").layerMapping  #479 (line in Coconut source)
    assert list(  #480 (line in Coconut source)
        numbers("y", applyPosition(PosStack(), alone, frame(x=[1, 1, 2], y=[5, 10, 7])))  #481 (line in Coconut source)
        ) == [5, 15, 7]  #482 (line in Coconut source)
    bare = frame(other=[1, 2, 3])  #483 (line in Coconut source)
    assert applyPosition(PosStack(), alone, bare) == bare  #484 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_positions)  #464 (line in Coconut source)
