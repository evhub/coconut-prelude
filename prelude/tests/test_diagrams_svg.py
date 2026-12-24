#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x6e48f8e9

# Compiled with Coconut version 3.4.0-post_dev37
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
    _coconut_header_info = ('3.4.0-post_dev37', '39', True)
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



if TYPE_CHECKING:  #5 (line in Coconut source)
    import typing as T  #5 (line in Coconut source)
else:  #5 (line in Coconut source)
    try:  #5 (line in Coconut source)
        T = _coconut.typing  #5 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #5 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #5 (line in Coconut source)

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
from prelude.Diagrams.Backend.SVG import *  # NOQA  #17 (line in Coconut source)
from prelude.Diagrams.Backend.SVG.CmdLine import mainWith  #18 (line in Coconut source)
from prelude.Diagrams.Prelude import *  # NOQA  #19 (line in Coconut source)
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
    assert svg.startswith('<svg width="100" height="100"') and 'viewBox="0 0 100 100"' in svg  #40 (line in Coconut source)
    assert inside_svg((lwO)(1, square(2))) == (  #41 (line in Coconut source)
        '<path d="M 100,100 v -100 h -100 v 100 Z" fill="none" stroke-width="1"/>')  #42 (line in Coconut source)
    assert 'width="50" height="25"' in drawn(rect(4, 2), mkWidth(50)) and "<path" not in drawn(strutX(1))  #44 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_document)  #38 (line in Coconut source)


def test_styles() -> None:  #47 (line in Coconut source)
    assert 'fill="rgb(255,0,0)"' in drawn((fc)(red, circle(1))) and 'stroke="rgb(0,0,255)"' in drawn(  #48 (line in Coconut source)
        (lc)(blue, circle(1)))  #49 (line in Coconut source)
# what's inside has its own colour
    assert 'fill="rgb(255,0,0)"' in drawn((fc)(blue, (fc)(red, circle(1)))) and "0,0,255" not in drawn(  #52 (line in Coconut source)
        (fc)(blue, (fc)(red, circle(1))))  #53 (line in Coconut source)
    assert 'stroke="none"' in drawn((lw)(none, circle(1)))  #55 (line in Coconut source)
    assert 'opacity="0.5"' in drawn((opacity)(0.5, circle(1))) and 'fill-opacity="0.5"' in drawn(  #56 (line in Coconut source)
        (fcA)((withOpacity)(red, 0.5), circle(1)))  #57 (line in Coconut source)
    assert 'stroke-dasharray="2,1"' in drawn((dashingO)([2, 1], 0, circle(1)))  #59 (line in Coconut source)
    assert (  #60 (line in Coconut source)
        'stroke-linecap="round"' in drawn((lineCap)(LineCapRound(), circle(1)))  #61 (line in Coconut source)
        and 'stroke-linejoin="bevel"' in drawn((lineJoin)(LineJoinBevel(), square(1))))  #62 (line in Coconut source)
    assert 'fill-rule="evenodd"' in drawn((fillRule)(EvenOdd(), (fc)(red, square(1))))  #64 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_styles)  #47 (line in Coconut source)


def test_line_widths() -> None:  #67 (line in Coconut source)
# local widths grow with the picture, and the others don't
    local_ = [found('stroke-width="([^"]*)"', drawn((lwL)(0.1, circle(1)), mkWidth(w))) for w in (100, 200)]  #69 (line in Coconut source)
    output_ = [found('stroke-width="([^"]*)"', drawn((lwO)(3, circle(1)), mkWidth(w))) for w in (100, 200)]  #70 (line in Coconut source)
    assert local_ == ["5", "10"] and output_ == ["3", "3"]  #71 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_line_widths)  #67 (line in Coconut source)


def test_gradients() -> None:  #74 (line in Coconut source)
    stops = mkStops([(red, 0, 1), (yellow, 1, 0.5)])  #75 (line in Coconut source)
    linear = drawn((fillTexture)(mkLinearGradient(stops, p2(-0.5, 0), p2(0.5, 0), GradPad()), square(1)))  #76 (line in Coconut source)
    assert "<linearGradient" in linear and linear.count("<stop") == 2 and 'stop-opacity="0.5"' in linear  #77 (line in Coconut source)
    name = found('<linearGradient[^>]* id="([^"]*)"', linear)  #78 (line in Coconut source)
    assert f'fill="url(#{name})"' in linear, _coconut_assert_msg('f\'fill="url(#{name})"\' in linear', 'linear', linear)  #79 (line in Coconut source)
    radial = drawn((fillTexture)(mkRadialGradient(stops, origin, 0, origin, 1, GradReflect()), circle(1)))  #80 (line in Coconut source)
    assert "<radialGradient" in radial and 'spreadMethod="reflect"' in radial  #81 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_gradients)  #74 (line in Coconut source)


def test_clipping_and_text() -> None:  #84 (line in Coconut source)
    clip = drawn((clipBy)(circle(1), square(2)))  #85 (line in Coconut source)
    assert "<clipPath" in clip and "clip-path=" in clip  #86 (line in Coconut source)
    words = drawn((_coconut_op_U3c_U3e)(square(2), ((fontSizeO)(12, (font)("Serif", (italic)((bold)(text("a < b"))))))))  #87 (line in Coconut source)
    assert "a &lt; b</text>" in words and 'font-weight="bold"' in words and 'font-style="italic"' in words  #88 (line in Coconut source)
    assert 'font-family="Serif"' in words and 'font-size="12' in words  #89 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_clipping_and_text)  #84 (line in Coconut source)


def test_annotations() -> None:  #92 (line in Coconut source)
    d = drawn(  #93 (line in Coconut source)
        (href)("https://example.com/",  #98 (line in Coconut source)
        (svgTitle)("A circle",  #97 (line in Coconut source)
        (svgClass)("round",  #96 (line in Coconut source)
        (svgId)("it",  #95 (line in Coconut source)
        circle(1))))))  #94 (line in Coconut source)
    assert (  #100 (line in Coconut source)
        'id="it"' in d  #101 (line in Coconut source)
        and 'class="round"' in d  #102 (line in Coconut source)
        and "A circle</title>" in d  #103 (line in Coconut source)
        and 'xlink:href="https://example.com/"' in d)  #104 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_annotations)  #92 (line in Coconut source)


def test_images() -> None:  #108 (line in Coconut source)
    picture = raster(lambda x, y: red if x == y else blue, 4, 3)  #109 (line in Coconut source)
    assert (picture.width, picture.height) == (4, 3) and (width(image(picture)), height(image(picture))) == (4, 3)  #110 (line in Coconut source)
    svg = drawn(image(picture))  #111 (line in Coconut source)
    assert "<image" in svg and "data:image/png;base64," in svg  #112 (line in Coconut source)
    contents = T.cast(T.Any, picture.image).contents  #113 (line in Coconut source)
    loaded = fromRight(picture, loadImageEmbBS(contents))  #114 (line in Coconut source)
    assert (loaded.width, loaded.height) == (4, 3)  #115 (line in Coconut source)
    assert (isinstance)(loadImageEmbBS(b"nonsense"), Left)  #116 (line in Coconut source)
    assert 'xlink:href="cat.jpg"' in drawn(image(uncheckedImageRef("cat.jpg", 10, 10)))  #117 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_images)  #108 (line in Coconut source)


def test_files(tmp_path: T.Any) -> None:  #120 (line in Coconut source)
    path = tmp_path / "d.svg"  #121 (line in Coconut source)
    unsafePerformIO(renderSVG(str(path), mkWidth(50), circle(1)))  #122 (line in Coconut source)
    contents = path.read_text()  #123 (line in Coconut source)
    assert contents.startswith("<?xml") and contents.endswith("</svg>")  #124 (line in Coconut source)
    unsafePerformIO(renderPretty(str(path), mkWidth(50), (_coconut_op_U7c_U7c_U7c)(circle(1), circle(2))))  #125 (line in Coconut source)
    assert len(path.read_text().splitlines()) > len(contents.splitlines())  #126 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_files)  #120 (line in Coconut source)


def test_colours_from_text() -> None:  #129 (line in Coconut source)
    assert [fmap(colorToSRGBA, readHexColor(s)) for s in ("#f00", "0xff0000ff", "ff0000")] == [Just((1, 0, 0, 1)),] * 3  #130 (line in Coconut source)
    assert fmap(((lambda _coconut_obj: _coconut_obj.alpha) if TYPE_CHECKING else _coconut.operator.attrgetter("alpha")), readHexColor("#0000")) == Just(0) and readHexColor("#12") == nothing == readHexColor("#12345")  #131 (line in Coconut source)
    assert readHexColor("red") == nothing  #132 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_colours_from_text)  #129 (line in Coconut source)


@_coconut_tco  #135 (line in Coconut source)
def squares(n: int, colour: Colour=red, label: str="") -> QDiagram:  #135 (line in Coconut source)
    return _coconut_tail_call_of((fc))(colour, hcat([square(1),] * n))  #135 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(squares)  #135 (line in Coconut source)


@_coconut_tco  #138 (line in Coconut source)
def turning(side: float) -> Animation:  #138 (line in Coconut source)
    return _coconut_tail_call_of(fmap)(lambda t: (rotateBy)(t, square(side)), ui)  #138 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(turning)  #138 (line in Coconut source)


@pytest.fixture  #141 (line in Coconut source)
def program(monkeypatch: T.Any, capsys: T.Any, tmp_path: T.Any) -> _coconut.typing.Callable[[T.Any, str], str]:  #142 (line in Coconut source)
    """Runs a program with arguments, in a directory of its own."""  #143 (line in Coconut source)

    def run(d: T.Any, args: str) -> str:  #145 (line in Coconut source)
        monkeypatch.chdir(tmp_path)  #146 (line in Coconut source)
        monkeypatch.setattr(sys, "argv", ["draw", *args.split()])  #147 (line in Coconut source)
        unsafePerformIO(mainWith(d))  #148 (line in Coconut source)
        return capsys.readouterr().out  #149 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(run, None, lambda: {"T": lambda: T, "str": lambda: str})  #145 (line in Coconut source)


    return run  #151 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(program)  #141 (line in Coconut source)


def test_programs(program: T.Any) -> None:  #154 (line in Coconut source)
    assert program(circle(1), "") == "No output file given.\n" and "png" in program(circle(1), "-o c.png")  #155 (line in Coconut source)
    program(circle(1), "-o c.svg -w 30 -h 40")  #156 (line in Coconut source)
    assert '<svg width="30" height="40"' in open("c.svg").read()  #157 (line in Coconut source)
    program(squares, "-o s.svg 2 blue")  #158 (line in Coconut source)
    assert open("s.svg").read().count("rgb(0,0,255)") == 2  #159 (line in Coconut source)
    program(turning, "-o t.svg -f 10 2.5")  #160 (line in Coconut source)
    assert sorted((name for name in os.listdir() if name[0] == "t")) == [f"t{i:02}.svg" for i in range(1, 12)]  #161 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_programs)  #154 (line in Coconut source)


def test_several_diagrams(program: T.Any) -> None:  #164 (line in Coconut source)
    ds = {"one": circle(1), "two": square(1)}  #165 (line in Coconut source)
    assert program(ds, "--list") == "Available diagrams:\n  one two\n"  #166 (line in Coconut source)
    assert program(ds, "").startswith("No diagram selected.") and program(ds, "-S three") == "Unknown diagram: three\n"  #167 (line in Coconut source)
    program(list(ds.items()), "-S two -o two.svg")  #168 (line in Coconut source)
    assert "Z" in open("two.svg").read()  #169 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_several_diagrams)  #164 (line in Coconut source)
