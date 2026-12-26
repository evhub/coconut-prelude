#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x550f5020

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../prelude-source/tests/test_diagrams_svg.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Tests for Diagrams.Backend.SVG, and its programs.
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
if TYPE_CHECKING:
    from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, count, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, starmap, reiterable, scan, groupsof, memoize, zip_longest, override, flatten, ident, call, safe_call, flip, const, lift, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, unfold, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, MatchError, CoconutWarning, MYPY, enumerate, filter, map, max, min, reversed, zip, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType]
else:
    from __coconut__ import *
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



if TYPE_CHECKING:  #5 (line in Coconut source)
    import typing as T  #5 (line in Coconut source)
else:  #5 (line in Coconut source)
    try:  #5 (line in Coconut source)
        T = _coconut.typing  #5 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #5 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #5 (line in Coconut source)

import os  #7 (line in Coconut source)
import re as _re  #8 (line in Coconut source)
import sys  #9 (line in Coconut source)

import pytest  #11 (line in Coconut source)

from prelude import fmap  #13 (line in Coconut source)
from prelude import Just  #13 (line in Coconut source)
from prelude import Left  #13 (line in Coconut source)
from prelude import nothing  #13 (line in Coconut source)
from prelude import _coconut_op_U3c_U3e  #13 (line in Coconut source)
from prelude.Data.Active import ui  #14 (line in Coconut source)
from prelude.Data.Either import fromRight  #15 (line in Coconut source)
from prelude.Diagrams.Backend.CmdLine import readHexColor  #16 (line in Coconut source)
_coconut_star_import_0 = _coconut_star_import(_coconut.globals(), "prelude.Diagrams.Backend.SVG")  # NOQA  #17 (line in Coconut source)
from prelude.Diagrams.Backend.SVG import *  # NOQA  #17 (line in Coconut source)
_coconut_star_import_0.finish()  # NOQA  #17 (line in Coconut source)
from prelude.Diagrams.Backend.SVG.CmdLine import mainWith  #18 (line in Coconut source)
_coconut_star_import_1 = _coconut_star_import(_coconut.globals(), "prelude.Diagrams.Prelude")  # NOQA  #19 (line in Coconut source)
from prelude.Diagrams.Prelude import *  # NOQA  #19 (line in Coconut source)
_coconut_star_import_1.finish()  # NOQA  #19 (line in Coconut source)
from prelude.Diagrams.Prelude import _coconut_op_U7c_U7c_U7c  #20 (line in Coconut source)
from prelude.Diagrams.TwoD.Image import loadImageEmbBS  #21 (line in Coconut source)
from prelude.System.IO.Unsafe import unsafePerformIO  #22 (line in Coconut source)


@_coconut_tco  #25 (line in Coconut source)
def drawn(d: QDiagram, size: SizeSpec=mkWidth(100)) -> str:  #25 (line in Coconut source)
    return _coconut_tail_call_of(str)(renderDia(SVG(), SVGOptions(size, doctype=False), d))  #26 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(drawn)  #25 (line in Coconut source)


@_coconut_tco  #29 (line in Coconut source)
def inside_svg(d: QDiagram, size: SizeSpec=mkWidth(100)) -> str:  #29 (line in Coconut source)
    return _coconut_tail_call_of(found)("^<svg[^>]*>(.*)</svg>$", drawn(d, size))  #30 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(inside_svg)  #29 (line in Coconut source)


def found(pattern: str, s: str) -> str:  #33 (line in Coconut source)
    """The group in what matches a pattern."""  #34 (line in Coconut source)
    return _re.findall(pattern, s, _re.DOTALL)[0]  #35 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(found)  #33 (line in Coconut source)


def test_document() -> None:  #38 (line in Coconut source)
    svg = drawn(square(2))  #39 (line in Coconut source)
    assert (  #40 (line in Coconut source)
        svg.startswith('<svg width="100" height="100"')  #41 (line in Coconut source)
        and 'viewBox="0 0 100 100"' in svg)  #42 (line in Coconut source)
    assert inside_svg((lwO)(1, square(2))) == (  #44 (line in Coconut source)
        '<path d="M 100,100 v -100 h -100 v 100 Z" fill="none" stroke-width="1"/>')  #45 (line in Coconut source)
    assert (  #47 (line in Coconut source)
        'width="50" height="25"' in drawn(rect(4, 2), mkWidth(50))  #48 (line in Coconut source)
        and "<path" not in drawn(strutX(1)))  #49 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_document)  #38 (line in Coconut source)


def test_styles() -> None:  #53 (line in Coconut source)
    assert 'fill="rgb(255,0,0)"' in drawn((fc)(red, circle(1))) and 'stroke="rgb(0,0,255)"' in drawn(  #54 (line in Coconut source)
        (lc)(blue, circle(1)))  #55 (line in Coconut source)
    # what's inside has its own colour
    assert 'fill="rgb(255,0,0)"' in drawn((fc)(blue, (fc)(red, circle(1)))) and "0,0,255" not in drawn(  #58 (line in Coconut source)
        (fc)(blue, (fc)(red, circle(1))))  #59 (line in Coconut source)
    assert 'stroke="none"' in drawn((lw)(none, circle(1)))  #61 (line in Coconut source)
    assert 'opacity="0.5"' in drawn((opacity)(0.5, circle(1))) and 'fill-opacity="0.5"' in drawn(  #62 (line in Coconut source)
        (fcA)((withOpacity)(red, 0.5), circle(1)))  #63 (line in Coconut source)
    assert 'stroke-dasharray="2,1"' in drawn((dashingO)([2, 1], 0, circle(1)))  #65 (line in Coconut source)
    assert (  #66 (line in Coconut source)
        'stroke-linecap="round"' in drawn((lineCap)(LineCapRound(), circle(1)))  #67 (line in Coconut source)
        and 'stroke-linejoin="bevel"' in drawn((lineJoin)(LineJoinBevel(), square(1))))  #68 (line in Coconut source)
    assert 'fill-rule="evenodd"' in drawn((fillRule)(EvenOdd(), (fc)(red, square(1))))  #70 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_styles)  #53 (line in Coconut source)


def test_line_widths() -> None:  #73 (line in Coconut source)
    # local widths grow with the picture, and the others don't
    local_ = [  #75 (line in Coconut source)
        found('stroke-width="([^"]*)"', drawn((lwL)(0.1, circle(1)), mkWidth(w)))  #76 (line in Coconut source)
        for w in (100, 200)]  #77 (line in Coconut source)
    output_ = [  #79 (line in Coconut source)
        found('stroke-width="([^"]*)"', drawn((lwO)(3, circle(1)), mkWidth(w)))  #80 (line in Coconut source)
        for w in (100, 200)]  #81 (line in Coconut source)
    assert local_ == ["5", "10"] and output_ == ["3", "3"]  #83 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_line_widths)  #73 (line in Coconut source)


def test_gradients() -> None:  #86 (line in Coconut source)
    stops = mkStops([(red, 0, 1), (yellow, 1, 0.5)])  #87 (line in Coconut source)
    linear = drawn(  #88 (line in Coconut source)
        (fillTexture)(mkLinearGradient(stops, p2(-0.5, 0), p2(0.5, 0), GradPad()),  #90 (line in Coconut source)
        square(1)))  #89 (line in Coconut source)
    assert (  #92 (line in Coconut source)
        "<linearGradient" in linear  #93 (line in Coconut source)
        and linear.count("<stop") == 2  #94 (line in Coconut source)
        and 'stop-opacity="0.5"' in linear)  #95 (line in Coconut source)
    name = found('<linearGradient[^>]* id="([^"]*)"', linear)  #97 (line in Coconut source)
    assert f'fill="url(#{name})"' in linear, TYPE_CHECKING or _coconut_assert_msg('f\'fill="url(#{name})"\' in linear', 'linear', linear)  #98 (line in Coconut source)
    radial = drawn(  #99 (line in Coconut source)
        (fillTexture)(mkRadialGradient(stops, origin, 0, origin, 1, GradReflect()),  #101 (line in Coconut source)
        circle(1)))  #100 (line in Coconut source)
    assert "<radialGradient" in radial and 'spreadMethod="reflect"' in radial  #103 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_gradients)  #86 (line in Coconut source)


def test_clipping_and_text() -> None:  #106 (line in Coconut source)
    clip = drawn((clipBy)(circle(1), square(2)))  #107 (line in Coconut source)
    assert "<clipPath" in clip and "clip-path=" in clip  #108 (line in Coconut source)
    words = drawn((_coconut_op_U3c_U3e)(  #109 (line in Coconut source)
        square(2),  #110 (line in Coconut source)
        ((fontSizeO)(12, (font)("Serif", (italic)((bold)(text("a < b"))))))))  #111 (line in Coconut source)
    assert (  #113 (line in Coconut source)
        "a &lt; b</text>" in words  #114 (line in Coconut source)
        and 'font-weight="bold"' in words  #115 (line in Coconut source)
        and 'font-style="italic"' in words)  #116 (line in Coconut source)
    assert 'font-family="Serif"' in words and 'font-size="12' in words  #118 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_clipping_and_text)  #106 (line in Coconut source)


def test_annotations() -> None:  #121 (line in Coconut source)
    d = drawn(  #122 (line in Coconut source)
        (href)("https://example.com/",  #127 (line in Coconut source)
        (svgTitle)("A circle",  #126 (line in Coconut source)
        (svgClass)("round",  #125 (line in Coconut source)
        (svgId)("it",  #124 (line in Coconut source)
        circle(1))))))  #123 (line in Coconut source)
    assert (  #129 (line in Coconut source)
        'id="it"' in d  #130 (line in Coconut source)
        and 'class="round"' in d  #131 (line in Coconut source)
        and "A circle</title>" in d  #132 (line in Coconut source)
        and 'xlink:href="https://example.com/"' in d)  #133 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_annotations)  #121 (line in Coconut source)


def test_images() -> None:  #137 (line in Coconut source)
    picture = raster(lambda x, y: red if x == y else blue, 4, 3)  #138 (line in Coconut source)
    assert (  #139 (line in Coconut source)
        (picture.width, picture.height) == (4, 3)  #140 (line in Coconut source)
        and (width(image(picture)), height(image(picture))) == (4, 3))  #141 (line in Coconut source)
    svg = drawn(image(picture))  #143 (line in Coconut source)
    assert "<image" in svg and "data:image/png;base64," in svg  #144 (line in Coconut source)
    contents = T.cast(T.Any, picture.image).contents  #145 (line in Coconut source)
    loaded = fromRight(picture, loadImageEmbBS(contents))  #146 (line in Coconut source)
    assert (loaded.width, loaded.height) == (4, 3)  #147 (line in Coconut source)
    assert (isinstance)(loadImageEmbBS(b"nonsense"), Left)  #148 (line in Coconut source)
    assert 'xlink:href="cat.jpg"' in drawn(image(uncheckedImageRef("cat.jpg", 10, 10)))  #149 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_images)  #137 (line in Coconut source)


def test_files(tmp_path: T.Any) -> None:  #152 (line in Coconut source)
    path = tmp_path / "d.svg"  #153 (line in Coconut source)
    unsafePerformIO(renderSVG(str(path), mkWidth(50), circle(1)))  #154 (line in Coconut source)
    contents = path.read_text()  #155 (line in Coconut source)
    assert contents.startswith("<?xml") and contents.endswith("</svg>")  #156 (line in Coconut source)
    unsafePerformIO(renderPretty(str(path), mkWidth(50), (_coconut_op_U7c_U7c_U7c)(circle(1), circle(2))))  #157 (line in Coconut source)
    assert len(path.read_text().splitlines()) > len(contents.splitlines())  #158 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_files)  #152 (line in Coconut source)


def test_colours_from_text() -> None:  #161 (line in Coconut source)
    assert (  #162 (line in Coconut source)
        [fmap(colorToSRGBA, readHexColor(s)) for s in ("#f00", "0xff0000ff", "ff0000")]  #163 (line in Coconut source)
        == [Just((1, 0, 0, 1)),] * 3)  #164 (line in Coconut source)
    assert (  #166 (line in Coconut source)
        fmap(((lambda _coconut_obj: _coconut_obj.alpha) if TYPE_CHECKING else _coconut.operator.attrgetter("alpha")), readHexColor("#0000")) == Just(0)  #167 (line in Coconut source)
        and readHexColor("#12") == nothing == readHexColor("#12345"))  #168 (line in Coconut source)
    assert readHexColor("red") == nothing  #170 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_colours_from_text)  #161 (line in Coconut source)


@_coconut_tco  #173 (line in Coconut source)
def squares(  #173 (line in Coconut source)
    n: int,  #174 (line in Coconut source)
    colour: Colour=red,  #175 (line in Coconut source)
    label: str=""  #176 (line in Coconut source)
    ) -> QDiagram:  #177 (line in Coconut source)
    return _coconut_tail_call_of((fc))(colour, hcat([square(1),] * n))  #177 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(squares)  #173 (line in Coconut source)


@_coconut_tco  #180 (line in Coconut source)
def turning(side: float) -> Animation:  #180 (line in Coconut source)
    return _coconut_tail_call_of(fmap)(lambda t: (rotateBy)(t, square(side)), ui)  #180 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(turning)  #180 (line in Coconut source)


@pytest.fixture  #183 (line in Coconut source)
def program(monkeypatch: T.Any, capsys: T.Any, tmp_path: T.Any) -> _coconut.typing.Callable[[T.Any, str], str]:  #184 (line in Coconut source)
    """Runs a program with arguments, in a directory of its own."""  #185 (line in Coconut source)

    def run(d: T.Any, args: str) -> str:  #187 (line in Coconut source)
        monkeypatch.chdir(tmp_path)  #188 (line in Coconut source)
        monkeypatch.setattr(sys, "argv", ["draw", *args.split()])  #189 (line in Coconut source)
        unsafePerformIO(mainWith(d))  #190 (line in Coconut source)
        return capsys.readouterr().out  #191 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(run, None, lambda: {"T": lambda: T, "str": lambda: str})  #187 (line in Coconut source)


    return run  #193 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(program)  #183 (line in Coconut source)


def test_programs(program: T.Any) -> None:  #196 (line in Coconut source)
    assert program(circle(1), "") == "No output file given.\n" and "png" in program(  #197 (line in Coconut source)
        circle(1), "-o c.png")  #198 (line in Coconut source)
    program(circle(1), "-o c.svg -w 30 -h 40")  #200 (line in Coconut source)
    assert '<svg width="30" height="40"' in open("c.svg").read()  #201 (line in Coconut source)
    program(squares, "-o s.svg 2 blue")  #202 (line in Coconut source)
    assert open("s.svg").read().count("rgb(0,0,255)") == 2  #203 (line in Coconut source)
    program(turning, "-o t.svg -f 10 2.5")  #204 (line in Coconut source)
    assert sorted((name for name in os.listdir() if name[0] == "t")) == [  #205 (line in Coconut source)
        f"t{i:02}.svg" for i in range(1, 12)]  #206 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_programs)  #196 (line in Coconut source)


def test_several_diagrams(program: T.Any) -> None:  #210 (line in Coconut source)
    ds = {"one": circle(1), "two": square(1)}  #211 (line in Coconut source)
    assert program(ds, "--list") == "Available diagrams:\n  one two\n"  #212 (line in Coconut source)
    assert (  #213 (line in Coconut source)
        program(ds, "").startswith("No diagram selected.")  #214 (line in Coconut source)
        and program(ds, "-S three") == "Unknown diagram: three\n")  #215 (line in Coconut source)
    program(list(ds.items()), "-S two -o two.svg")  #217 (line in Coconut source)
    assert "Z" in open("two.svg").read()  #218 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_several_diagrams)  #210 (line in Coconut source)
