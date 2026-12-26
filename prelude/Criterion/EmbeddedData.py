#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xa4f44bc8

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../prelude-source/Criterion/EmbeddedData.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

r"""
Criterion.EmbeddedData: the templates of reports. The page's charts are drawn
by a script of its own, so it needs nothing from anywhere else.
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




_page = """<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>criterion report</title>
  <style>
{{{criterion-css}}}
  </style>
</head>
<body>
  <main>
    <h1>criterion performance measurements</h1>
    <section id="overview">
      <div class="heading">
        <h2>Overview</h2>
        <label>Sort by <select id="sort">
          <option value="report">order in the report</option>
          <option value="name">name</option>
          <option value="fast">time, shortest first</option>
          <option value="slow">time, longest first</option>
        </select></label>
      </div>
      <p class="note">Mean time of one iteration, and its confidence interval</p>
      <div class="chart" id="overview-chart"></div>
    </section>
    <div id="reports"></div>
    <section>
      <h2>Understanding this report</h2>
      <p>Each benchmark is run for more and more iterations at a time. The chart on the left is a
        <a href="https://en.wikipedia.org/wiki/Kernel_density_estimation">kernel density estimate</a> of the time that
        one iteration takes: where it's higher, times are more common, and the ticks below it are the times that were
        measured. On the right is each measurement, and the line that the regression fits to them. The closer the points
        are to it, the more there is to say about the time.</p>
      <p><b>OLS regression</b> is the slope of that line, and <b>R&sup2;</b> is how well it fits: it should be at least
        0.99, and less means that something else was going on. The bounds are those of the confidence interval, which
        comes from <a href="https://en.wikipedia.org/wiki/Bootstrapping_(statistics)">bootstrapping</a>. Outliers are
        measurements far from most of the others, and the more of the standard deviation is because of them, the less
        the mean can be trusted.</p>
    </section>
  </main>
  <div id="tooltip" role="status" hidden></div>
  <script type="application/json" id="report-data">{{{json}}}</script>
  <script>
{{{js-criterion}}}
  </script>
</body>
</html>
"""  #55 (line in Coconut source)


criterion_css = """
:root {
  color-scheme: light dark;
  --page: #f7f7f7; --surface: #ffffff; --text: #191919; --muted: #666666; --grid: #e4e4e4; --series: #257de0;
}
@media (prefers-color-scheme: dark) {
  :root { --page: #101010; --surface: #191919; --text: #efefef; --muted: #9c9c9c; --grid: #333333; --series: #338ced; }
}
* { box-sizing: border-box; }
body { margin: 0; background: var(--page); color: var(--text); font: 15px/1.5 system-ui, sans-serif; }
main { max-width: 1080px; margin: 0 auto; padding: 24px 16px 64px; }
h1 { font-size: 24px; margin: 8px 0 24px; }
h2 { font-size: 18px; margin: 0; overflow-wrap: anywhere; }
h3 { font-size: 13px; font-weight: 600; margin: 0 0 4px; }
section { background: var(--surface); border-radius: 10px; padding: 20px; margin-bottom: 16px; }
.heading { display: flex; flex-wrap: wrap; gap: 8px 24px; justify-content: space-between; align-items: baseline; }
.heading label { color: var(--muted); font-size: 13px; }
select { font: inherit; }
.note { color: var(--muted); font-size: 13px; margin: 0 0 12px; }
.charts { display: grid; grid-template-columns: repeat(auto-fit, minmax(min(100%, 380px), 1fr)); gap: 24px; margin: 16px 0; }
svg { display: block; width: 100%; height: auto; overflow: visible; }
svg text { fill: var(--muted); font-size: 12px; font-variant-numeric: tabular-nums; }
svg .name, svg .value { fill: var(--text); font-size: 13px; }
.grid { stroke: var(--grid); stroke-width: 1; }
.interval { stroke: var(--text); stroke-width: 1.5; fill: none; }
.mean { stroke: var(--muted); stroke-width: 1.5; stroke-dasharray: 6 4; }
.line { stroke: var(--series); stroke-width: 2; fill: none; stroke-linejoin: round; stroke-linecap: round; }
.area { fill: var(--series); opacity: 0.1; }
.tick { stroke: var(--series); stroke-width: 1; opacity: 0.6; }
.dot { fill: var(--series); stroke: var(--surface); stroke-width: 2; }
.bar { fill: var(--series); }
.hit { fill: transparent; }
g[tabindex] { cursor: pointer; }
g[tabindex]:hover .bar, g[tabindex]:focus-visible .bar { opacity: 0.8; }
g[tabindex]:focus-visible .hit { stroke: var(--muted); }
table { border-collapse: collapse; font-variant-numeric: tabular-nums; max-width: 100%; }
th, td { text-align: right; padding: 4px 0 4px 24px; border-bottom: 1px solid var(--grid); font-weight: 400; }
th:first-child { text-align: left; padding-left: 0; }
thead th { color: var(--muted); font-size: 13px; }
a { color: inherit; }
#tooltip {
  position: fixed; pointer-events: none; background: var(--surface); color: var(--muted); font-size: 13px;
  border: 1px solid var(--grid); border-radius: 6px; padding: 6px 10px; box-shadow: 0 2px 8px #0003; max-width: 320px;
}
#tooltip b { color: var(--text); font-weight: 600; }
"""  #103 (line in Coconut source)


criterion_js = r"""
"use strict";
const reports = JSON.parse(document.getElementById("report-data").textContent);
const tooltip = document.getElementById("tooltip");
const units = [[1, "s"], [1e-3, "ms"], [1e-6, "\u03bcs"], [1e-9, "ns"], [1e-12, "ps"]];

const unitOf = t => units.find(([size]) => Math.abs(t) >= size) || units[units.length - 1];
const digits = x => x >= 1000 ? x.toFixed(0) : x >= 100 ? x.toFixed(1) : x >= 10 ? x.toFixed(2) : x.toFixed(3);
function secs(t) {
  if (t === 0) return "0 s";
  const [size, unit] = unitOf(t);
  return (t < 0 ? "-" : "") + digits(Math.abs(t) / size) + " " + unit;
}

// Everything that a report says is only ever put on the page as text.
function add(parent, name, attributes = {}, text) {
  const isDrawing = name === "svg" || parent.namespaceURI === "http://www.w3.org/2000/svg";
  const it = isDrawing ? document.createElementNS("http://www.w3.org/2000/svg", name) : document.createElement(name);
  for (const [key, value] of Object.entries(attributes)) it.setAttribute(key, value);
  if (text !== undefined) it.textContent = text;
  parent.append(it);
  return it;
}

function tell(x, y, value, label) {
  tooltip.replaceChildren();
  add(tooltip, "b", {}, value);
  add(tooltip, "div", {}, label);
  tooltip.hidden = false;
  const {width, height} = tooltip.getBoundingClientRect();
  tooltip.style.left = Math.max(4, Math.min(x + 14, innerWidth - width - 4)) + "px";
  tooltip.style.top = (y + 14 + height > innerHeight ? y - height - 10 : y + 14) + "px";
}
const hush = () => { tooltip.hidden = true; };

// About n round numbers from low to high.
function ticks(low, high, n) {
  const rough = (high - low) / n || 1;
  const power = 10 ** Math.floor(Math.log10(rough));
  const step = [1, 2, 5, 10].map(x => x * power).find(x => x >= rough * 0.999);
  const found = [];
  for (let i = Math.ceil(low / step - 1e-9); i * step <= high + step * 1e-9; i++) found.push(i * step);
  return found;
}
const plain = x => String(Number(x.toPrecision(6)));
const compact = x => x < 10000 ? plain(x)
  : new Intl.NumberFormat("en", {notation: "compact", maximumFractionDigits: 1}).format(x);

function timeAxis(low, high, n) {
  const [size, unit] = unitOf(high);
  return {unit, marks: ticks(low / size, high / size, n).map(x => [x * size, plain(x)])};
}

function drawOverview() {
  const root = document.getElementById("overview-chart");
  const mean = r => r.reportAnalysis.anMean.estPoint;
  const order = {
    report: () => 0, name: (a, b) => a.reportName.localeCompare(b.reportName),
    fast: (a, b) => mean(a) - mean(b), slow: (a, b) => mean(b) - mean(a),
  }[document.getElementById("sort").value];
  const sorted = [...reports].sort(order);
  root.replaceChildren();
  const width = Math.max(320, root.clientWidth), row = 32;
  const height = sorted.length * row + 28;
  const svg = add(root, "svg", {viewBox: `0 0 ${width} ${height}`, role: "group", "aria-label": "Mean times"});
  const names = sorted.map(r => add(svg, "text", {class: "name"}, r.reportName));
  const left = Math.min(width * 0.4, Math.max(...names.map(n => n.getComputedTextLength())) + 12);
  names.forEach((name, i) => {
    name.setAttribute("x", left - 12);
    name.setAttribute("y", i * row + row / 2 + 4);
    name.setAttribute("text-anchor", "end");
    while (name.getComputedTextLength() > left - 12 && name.textContent.length > 2)
      name.textContent = "\u2026" + name.textContent.slice(name.textContent[0] === "\u2026" ? 2 : 1);
  });
  const ends = r => {
    const {estPoint, estError: {confIntLDX, confIntUDX}} = r.reportAnalysis.anMean;
    return [estPoint - confIntLDX, estPoint + confIntUDX];
  };
  const high = Math.max(...sorted.map(r => ends(r)[1])) || 1;
  const x = t => left + t / high * (width - left - 84);
  const axis = timeAxis(0, high, Math.max(2, Math.floor((width - left) / 120)));
  for (const [t, label] of axis.marks) {
    add(svg, "line", {class: "grid", x1: x(t), x2: x(t), y1: 0, y2: height - 24});
    add(svg, "text", {x: x(t), y: height - 8, "text-anchor": "middle"}, label + (t ? "" : " " + axis.unit));
  }
  sorted.forEach((r, i) => {
    const [low, up] = ends(r), y = i * row + row / 2, end = Math.max(x(mean(r)), left + 1);
    const label = `${r.reportName}, from ${secs(low)} to ${secs(up)}`;
    const g = add(svg, "g", {tabindex: 0, role: "link", "aria-label": `${label}, mean ${secs(mean(r))}`});
    add(g, "rect", {class: "hit", x: 0, y: y - row / 2, width, height: row});
    const round = Math.min(4, end - left);
    add(g, "path", {class: "bar", d: `M${left},${y - 9} H${end - round} q${round},0 ${round},${round} V${y + 9 - round}`
      + ` q0,${round} ${-round},${round} H${left} Z`});
    add(g, "path", {class: "interval", d: `M${x(low)},${y} H${x(up)} M${x(low)},${y - 4} v8 M${x(up)},${y - 4} v8`});
    add(g, "text", {class: "value", x: Math.max(end, x(up)) + 8, y: y + 4}, secs(mean(r)));
    const go = () => document.getElementById("report-" + r.reportNumber).scrollIntoView({behavior: "smooth"});
    g.addEventListener("pointermove", e => tell(e.clientX, e.clientY, secs(mean(r)), label));
    g.addEventListener("pointerleave", hush);
    g.addEventListener("focus", () => {
      const box = g.getBoundingClientRect();
      if (g.matches(":focus-visible")) tell(box.left + box.width / 2, box.bottom - 14, secs(mean(r)), label);
    });
    g.addEventListener("blur", hush);
    g.addEventListener("click", go);
    g.addEventListener("keydown", e => { if (e.key === "Enter") go(); });
  });
}

// A chart with axes, whose points are looked up by where the pointer is.
function plot(root, title, label, {xs, ys, xAxis, yAxis, left, draw, points, describe}) {
  const box = add(root, "div");
  add(box, "h3", {}, title);
  add(box, "p", {class: "note"}, label);
  const width = 480, height = 250, right = 12, top = 8, bottom = 40;
  const svg = add(box, "svg", {viewBox: `0 0 ${width} ${height}`, role: "img", "aria-label": `${title}. ${label}`});
  const x = v => left + (v - xs[0]) / (xs[1] - xs[0] || 1) * (width - left - right);
  const y = v => height - bottom - (v - ys[0]) / (ys[1] - ys[0] || 1) * (height - top - bottom);
  for (const [v, text] of yAxis.marks) {
    add(svg, "line", {class: "grid", x1: left, x2: width - right, y1: y(v), y2: y(v)});
    if (text) add(svg, "text", {x: left - 8, y: y(v) + 4, "text-anchor": "end"}, text);
  }
  for (const [v, text] of xAxis.marks)
    add(svg, "text", {x: x(v), y: height - bottom + 18, "text-anchor": "middle"}, text);
  add(svg, "text", {x: (left + width - right) / 2, y: height - 4, "text-anchor": "middle"}, xAxis.title);
  draw(svg, x, y, height - bottom);
  const ring = add(svg, "circle", {class: "dot", r: 5, visibility: "hidden"});
  svg.addEventListener("pointermove", e => {
    const at = new DOMPoint(e.clientX, e.clientY).matrixTransform(svg.getScreenCTM().inverse());
    const near = points.reduce((a, b) => Math.abs(x(b[0]) - at.x) < Math.abs(x(a[0]) - at.x) ? b : a);
    ring.setAttribute("cx", x(near[0]));
    ring.setAttribute("cy", y(near[1]));
    ring.setAttribute("visibility", "visible");
    tell(e.clientX, e.clientY, ...describe(near));
  });
  svg.addEventListener("pointerleave", () => { ring.setAttribute("visibility", "hidden"); hush(); });
}

function drawReport(root, report) {
  const {reportName, reportKeys, reportMeasured, reportAnalysis: analysis, reportOutliers, reportKDEs} = report;
  const section = add(root, "section", {id: "report-" + report.reportNumber});
  add(section, "h2", {}, reportName);
  const charts = add(section, "div", {class: "charts"});
  const [time, iters] = ["time", "iters"].map(key => reportKeys.indexOf(key));
  const runs = reportMeasured.map(m => [m[iters], m[time]]);
  const mean = analysis.anMean.estPoint;

  for (const {kdeValues, kdePDF} of reportKDEs) {
    const points = kdeValues.map((t, i) => [t, kdePDF[i]]);
    const xs = [kdeValues[0], kdeValues[kdeValues.length - 1]], ys = [0, Math.max(...kdePDF) * 1.05];
    const axis = timeAxis(...xs, 5);
    const measured = runs.map(([n, t]) => t / n).filter(t => t >= xs[0] && t <= xs[1]);
    plot(charts, "Time of one iteration", `Density, with the mean of ${secs(mean)} dashed`, {
      xs, ys, points, left: 12, xAxis: {title: `time (${axis.unit})`, marks: axis.marks}, yAxis: {marks: [[0, ""]]},
      describe: ([t]) => [secs(t), "time of one iteration"],
      draw(svg, x, y, floor) {
        const line = points.map(([t, d], i) => `${i ? "L" : "M"}${x(t).toFixed(1)},${y(d).toFixed(1)}`).join("");
        add(svg, "path", {class: "area", d: `${line}L${x(xs[1])},${floor}L${x(xs[0])},${floor}Z`});
        add(svg, "path", {class: "tick", d: measured.map(t => `M${x(t).toFixed(1)},${floor}v-7`).join("")});
        add(svg, "path", {class: "line", d: line});
        add(svg, "line", {class: "mean", x1: x(mean), x2: x(mean), y1: 8, y2: floor});
      },
    });
  }

  const fit = analysis.anRegress[0].regCoeffs, most = Math.max(...runs.map(([n]) => n));
  const fitted = n => fit.iters.estPoint * n + fit.y.estPoint;
  const ys = [0, Math.max(...runs.map(([, t]) => t), fitted(most)) * 1.02], axis = timeAxis(...ys, 5);
  plot(charts, "Time of each measurement", `By how many iterations it was, with the regression's line (time in ${axis.unit})`, {
    xs: [0, most * 1.02], ys, points: runs, left: 52, yAxis: axis,
    xAxis: {title: "iterations", marks: ticks(0, most, 5).map(n => [n, compact(n)])},
    describe: ([n, t]) => [secs(t), `${n.toLocaleString("en")} iterations, ${secs(t / n)} each`],
    draw(svg, x, y) {
      const start = Math.max(0, -fit.y.estPoint / fit.iters.estPoint);
      add(svg, "path", {class: "line", d: `M${x(start)},${y(fitted(start))}L${x(most)},${y(fitted(most))}`});
      for (const [n, t] of runs) add(svg, "circle", {class: "dot", r: 4, cx: x(n), cy: y(t)});
    },
  });

  const table = add(section, "table");
  const head = add(add(table, "thead"), "tr");
  for (const name of ["", "lower bound", "estimate", "upper bound"]) add(head, "th", {scope: "col"}, name);
  const body = add(table, "tbody");
  function row(name, {estPoint, estError: {confIntLDX, confIntUDX}}, show) {
    const tr = add(body, "tr");
    add(tr, "th", {scope: "row"}, name);
    const known = estPoint !== null;
    for (const x of known ? [estPoint - confIntLDX, estPoint, estPoint + confIntUDX] : [NaN, NaN, NaN]) add(tr, "td", {}, show(x));
  }
  // (what there's no number for is null)
  const orNone = show => x => Number.isFinite(x) ? show(x) : "none";
  const fraction = orNone(x => x.toFixed(3)), other = orNone(x => String(Number(x.toPrecision(4))));
  analysis.anRegress.forEach(({regResponder, regCoeffs, regRSquare}, i) => {
    if (i === 0) row("OLS regression", regCoeffs.iters, secs);
    else for (const [name, x] of Object.entries(regCoeffs)) row(`${regResponder}: ${name}`, x, other);
    row(i ? `${regResponder}: R\u00b2` : "R\u00b2", regRSquare, fraction);
  });
  row("Mean execution time", analysis.anMean, secs);
  row("Standard deviation", analysis.anStdDev, secs);

  const {ovDesc, ovFraction} = analysis.anOutlierVar;
  const outliers = reportOutliers.lowSevere + reportOutliers.lowMild + reportOutliers.highMild + reportOutliers.highSevere;
  add(section, "p", {}, `Outliers: ${outliers} of ${reportOutliers.samplesSeen} samples, with ${ovDesc} effect`
    + ` (${(ovFraction * 100).toFixed(0)}%) on the estimated standard deviation.`);
}

const everything = document.getElementById("reports");
if (reports.length) {
  for (const report of reports) drawReport(everything, report);
  drawOverview();
  document.getElementById("sort").addEventListener("change", drawOverview);
  addEventListener("resize", drawOverview);
} else add(everything, "section", {}, "There were no benchmarks to run.");
"""  #318 (line in Coconut source)

#: the templates that a configuration can name
templates = {"default": _page, "json": "{{{json}}}\n"}  #321 (line in Coconut source)


__all__ = [  #324 (line in Coconut source)
    "criterion_css",  #325 (line in Coconut source)
    "criterion_js",  #326 (line in Coconut source)
    "templates"]  #327 (line in Coconut source)
