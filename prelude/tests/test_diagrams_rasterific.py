#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x25b16269

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../prelude-source/tests/test_diagrams_rasterific.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Tests for Diagrams.Backend.Rasterific, and its programs.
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
if TYPE_CHECKING:
    from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, count, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, starmap, reiterable, scan, groupsof, memoize, zip_longest, override, flatten, ident, call, safe_call, flip, const, lift, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, unfold, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, py_isinstance, py_issubclass, MatchError, CoconutWarning, MYPY, enumerate, filter, isinstance, issubclass, map, max, min, reversed, zip, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
else:
    from __coconut__ import *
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



if TYPE_CHECKING:  #5 (line in Coconut source)
    import typing as T  #5 (line in Coconut source)
else:  #5 (line in Coconut source)
    try:  #5 (line in Coconut source)
        T = _coconut.typing  #5 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #5 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #5 (line in Coconut source)

import os  #7 (line in Coconut source)
import sys  #8 (line in Coconut source)

import pytest  #10 (line in Coconut source)

from prelude import fmap  #12 (line in Coconut source)
from prelude import Left  #12 (line in Coconut source)
from prelude import Right  #12 (line in Coconut source)
from prelude import _coconut_op_U3c_U3e  #12 (line in Coconut source)
from prelude.Codec.Picture import decodeGifImages  #13 (line in Coconut source)
from prelude.Codec.Picture import decodeImage  #13 (line in Coconut source)
from prelude.Codec.Picture import readImage  #13 (line in Coconut source)
from prelude.Codec.Picture.Gif import getDelaysGifImages  #14 (line in Coconut source)
from prelude.Codec.Picture.Types import Image  #15 (line in Coconut source)
from prelude.Codec.Picture.Types import PixelRGB8  #15 (line in Coconut source)
from prelude.Codec.Picture.Types import PixelRGBA8  #15 (line in Coconut source)
from prelude.Codec.Picture.Types import convertRGBA8  #15 (line in Coconut source)
from prelude.Codec.Picture.Types import pixelAt  #15 (line in Coconut source)
from prelude.Data.Active import simulate  #22 (line in Coconut source)
from prelude.Data.Active import ui  #22 (line in Coconut source)
_coconut_star_import_0 = _coconut_star_import(_coconut.globals(), "prelude.Diagrams.Backend.Rasterific")  # NOQA  #23 (line in Coconut source)
from prelude.Diagrams.Backend.Rasterific import *  # NOQA  #23 (line in Coconut source)
_coconut_star_import_0.finish()  # NOQA  #23 (line in Coconut source)
from prelude.Diagrams.Backend.Rasterific.CmdLine import gifMain  #24 (line in Coconut source)
from prelude.Diagrams.Backend.Rasterific.CmdLine import mainWith  #24 (line in Coconut source)
from prelude.Diagrams.Backend.Rasterific.CmdLine import uniformGifMain  #24 (line in Coconut source)
_coconut_star_import_1 = _coconut_star_import(_coconut.globals(), "prelude.Diagrams.Prelude")  # NOQA  #25 (line in Coconut source)
from prelude.Diagrams.Prelude import *  # NOQA  #25 (line in Coconut source)
_coconut_star_import_1.finish()  # NOQA  #25 (line in Coconut source)
from prelude.Diagrams.Prelude import _coconut_op_U7c_U7c_U7c  #26 (line in Coconut source)
from prelude.Diagrams.TwoD.Image import ImageNative  #27 (line in Coconut source)
from prelude.System.IO.Unsafe import unsafePerformIO  #28 (line in Coconut source)
from prelude.tests.font_helpers import tinyFont  #29 (line in Coconut source)

RED, BLUE, CLEAR = (  #31 (line in Coconut source)
    PixelRGBA8(255, 0, 0, 255), PixelRGBA8(0, 0, 255, 255), PixelRGBA8(0, 0, 0, 0))  #32 (line in Coconut source)


@_coconut_tco  #36 (line in Coconut source)
def drawn(d: QDiagram, size: SizeSpec=absolute) -> Image[PixelRGBA8]:  #36 (line in Coconut source)
    return _coconut_tail_call_of(renderDia)(  #36 (line in Coconut source)
        Rasterific(), RasterificOptions(size), d)  #37 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(drawn)  #36 (line in Coconut source)


def colors(d: QDiagram, *places: (_coconut.typing.Tuple[int, int])) -> T.List[PixelRGBA8]:  #41 (line in Coconut source)
    img = drawn(d)  #42 (line in Coconut source)
    return [pixelAt(img, x, y) for x, y in places]  #43 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(colors)  #41 (line in Coconut source)


@_coconut_tco  #46 (line in Coconut source)
def plain(d: QDiagram) -> QDiagram:  #46 (line in Coconut source)
    return _coconut_tail_call_of((lw))(none, d)  #46 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(plain)  #46 (line in Coconut source)


def test_shapes() -> None:  #49 (line in Coconut source)
    d = plain((_coconut_op_U7c_U7c_U7c)(((fc)(red, square(4))), ((fc)(blue, square(4)))))  #50 (line in Coconut source)
    img = drawn(d)  #51 (line in Coconut source)
    assert (img.imageWidth, img.imageHeight) == (8, 4)  #52 (line in Coconut source)
    assert colors(d, (0, 0), (3, 3), (4, 0), (7, 3)) == [RED, RED, BLUE, BLUE]  #53 (line in Coconut source)
    # y goes up, and nothing's behind it
    corner = plain(  #55 (line in Coconut source)
        (_coconut_op_U3c_U3e)(((translate)(r2(1.5, 1.5), (fc)(red, square(1)))),  #56 (line in Coconut source)
        ((fcA)(transparent, square(4)))))  #57 (line in Coconut source)
    assert colors(corner, (3, 0), (0, 0), (3, 3)) == [RED, CLEAR, CLEAR]  #59 (line in Coconut source)
    larger = drawn(d, mkWidth(80))  #60 (line in Coconut source)
    assert (larger.imageWidth, larger.imageHeight) == (80, 40)  #61 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_shapes)  #49 (line in Coconut source)


def test_lines() -> None:  #64 (line in Coconut source)
    d = (_coconut_op_U3c_U3e)(((lc)(blue, (lwO)(2, square(8)))), plain((fc)(red, square(12))))  #65 (line in Coconut source)
    assert colors(d, (0, 0), (1, 1), (2, 2), (3, 3), (5, 5)) == [  #66 (line in Coconut source)
        RED, BLUE, BLUE, RED, RED]  #67 (line in Coconut source)
    dashed = (_coconut_op_U3c_U3e)(((lc)(blue, (dashingO)([2, 2], 0, (lwO)(2, hrule(12))))), plain(  #69 (line in Coconut source)
        (fc)(red, square(12))))  #70 (line in Coconut source)
    assert colors(dashed, *((x, 5) for x in range(0, 6))) == [  #72 (line in Coconut source)
        BLUE, BLUE, RED, RED, BLUE, BLUE]  #73 (line in Coconut source)
    # a line on its own has no inside
    assert colors((_coconut_op_U3c_U3e)(((lw)(none, (fc)(red, hrule(4)))), plain(square(4))), (1, 1)) == [  #76 (line in Coconut source)
        CLEAR,]  #77 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_lines)  #64 (line in Coconut source)


def test_opacity() -> None:  #81 (line in Coconut source)
    faint = plain(  #82 (line in Coconut source)
        (opacity)(0.5,  #85 (line in Coconut source)
        (fc)(red,  #84 (line in Coconut source)
        square(4))))  #83 (line in Coconut source)
    assert colors(faint, (1, 1)) == [RED._replace(a=128),]  #87 (line in Coconut source)
    assert colors(plain((fcA)((withOpacity)(red, 0.5), square(4))), (1, 1)) == [  #88 (line in Coconut source)
        RED._replace(a=128),]  #89 (line in Coconut source)
    both = plain((_coconut_op_U3c_U3e)(((fc)(red, square(4))), ((fc)(blue, square(4)))))  #91 (line in Coconut source)
    assert colors((groupOpacity)(0.5, both), (1, 1)) == [RED._replace(a=128),]  #92 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_opacity)  #81 (line in Coconut source)


def test_clipping() -> None:  #95 (line in Coconut source)
    clip = plain(  #96 (line in Coconut source)
        (clipBy)(square(2),  #99 (line in Coconut source)
        (fc)(red,  #98 (line in Coconut source)
        square(4))))  #97 (line in Coconut source)
    assert colors(clip, (0, 0), (1, 1), (2, 2), (3, 3)) == [CLEAR, RED, RED, CLEAR]  #101 (line in Coconut source)
    twice = (clipBy)((translateX)(1, square(2)), clip)  #102 (line in Coconut source)
    assert colors(twice, (1, 1), (2, 1), (3, 1)) == [CLEAR, RED, CLEAR]  #103 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_clipping)  #95 (line in Coconut source)


def test_gradients() -> None:  #106 (line in Coconut source)
    stops = mkStops([(red, 0, 1), (blue, 1, 1)])  #107 (line in Coconut source)
    across = plain(  #108 (line in Coconut source)
        (fillTexture)(mkLinearGradient(stops, p2(-5, 0), p2(5, 0), GradPad()),  #110 (line in Coconut source)
        square(10)))  #109 (line in Coconut source)
    reds = [px.r for px in colors(across, *((x, 5) for x in range(10)))]  #112 (line in Coconut source)
    assert reds == sorted(reds, reverse=True) and reds[0] > 230 and reds[-1] < 25  #113 (line in Coconut source)
    # it turns with the shape
    turned = (rotateBy)(1 / 4, across)  #115 (line in Coconut source)
    assert (  #116 (line in Coconut source)
        [px.r for px in colors(turned, *((5, 9 - y) for y in range(10)))]  #117 (line in Coconut source)
        == pytest.approx(reds, abs=1))  #118 (line in Coconut source)
    radial = plain(  #120 (line in Coconut source)
        (fillTexture)(mkRadialGradient(stops, origin, 2, origin, 5, GradPad()),  #122 (line in Coconut source)
        circle(5)))  #121 (line in Coconut source)
    middle, side = colors(radial, (5, 5), (9, 5))  #124 (line in Coconut source)
    assert middle == RED and side.b > 180  #125 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_gradients)  #106 (line in Coconut source)


def test_images() -> None:  #128 (line in Coconut source)
    picture = raster(lambda x, y: red if x == y else blue, 4, 3)  #129 (line in Coconut source)
    d = image(picture)  #130 (line in Coconut source)
    assert colors(d, (0, 0), (1, 0), (2, 2), (3, 2)) == [RED, BLUE, RED, BLUE]  #131 (line in Coconut source)
    assert colors((opacity)(0.5, d), (0, 0)) == [RED._replace(a=128),]  #132 (line in Coconut source)
    pixels = drawn(plain((fc)(red, square(4))))  #133 (line in Coconut source)
    assert colors(image(DImage(ImageNative(pixels), 4, 4)), (1, 1)) == [RED,]  #134 (line in Coconut source)
    assert colors((atop)(plain((fc)(blue, square(8))), image(picture)), (2, 2)) == [BLUE,]  #135 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_images)  #128 (line in Coconut source)


@pytest.fixture  #138 (line in Coconut source)
@_coconut_tco  #139 (line in Coconut source)
@_coconut_lazy_annotated  #139 (line in Coconut source)
def tiny_font(tmp_path: T.Any) -> str:  #139 (line in Coconut source)
    """The path of a font whose A is a triangle."""  #140 (line in Coconut source)
    path = tmp_path / "tiny.ttf"  #141 (line in Coconut source)
    path.write_bytes(tinyFont())  #142 (line in Coconut source)
    return _coconut_tail_call_of(str)(path)  #143 (line in Coconut source)



def test_text(tiny_font: str) -> None:  #146 (line in Coconut source)
    letter = (  #147 (line in Coconut source)
        (fc)(red,  #151 (line in Coconut source)
        (fontSizeO)(20,  #150 (line in Coconut source)
        (font)(tiny_font,  #149 (line in Coconut source)
        alignedText(0, 0, "A")))))  #148 (line in Coconut source)
    d = plain((_coconut_op_U3c_U3e)(((translate)(r2(-10, -12), letter)), rect(20, 24)))  #153 (line in Coconut source)
    # its baseline is 4 from the bottom, and it's 12 wide, and 14 tall
    assert colors(d, (6, 18), (1, 19), (6, 21), (6, 5), (15, 18)) == [  #155 (line in Coconut source)
        RED, RED, CLEAR, CLEAR, CLEAR]  #156 (line in Coconut source)
    right = plain(  #158 (line in Coconut source)
        (_coconut_op_U3c_U3e)(  #159 (line in Coconut source)
            ((translate)(r2(10, -12),  #164 (line in Coconut source)
            (fc)(red,  #163 (line in Coconut source)
            (fontSizeO)(20,  #162 (line in Coconut source)
            (font)(tiny_font,  #161 (line in Coconut source)
            alignedText(1, 0, "A")))))),  #160 (line in Coconut source)
        rect(20, 24)))  #166 (line in Coconut source)
    assert colors(right, (13, 18), (6, 18)) == [RED, CLEAR]  #168 (line in Coconut source)
    top = plain(  #169 (line in Coconut source)
        (_coconut_op_U3c_U3e)(  #170 (line in Coconut source)
            ((translate)(r2(-10, 12),  #175 (line in Coconut source)
            (fc)(red,  #174 (line in Coconut source)
            (fontSizeO)(20,  #173 (line in Coconut source)
            (font)(tiny_font,  #172 (line in Coconut source)
            topLeftText("A")))))),  #171 (line in Coconut source)
        rect(20, 24)))  #177 (line in Coconut source)
    assert colors(top, (6, 16), (6, 19), (6, 1)) == [RED, CLEAR, CLEAR]  #179 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_text)  #146 (line in Coconut source)


def test_files(tmp_path: T.Any) -> None:  #182 (line in Coconut source)
    d = plain((fc)(red, square(4)))  #183 (line in Coconut source)
    for_each = [  #184 (line in Coconut source)
        str(tmp_path / f"d.{kind}") for kind in ("png", "bmp", "tif", "jpg", "what")]  #185 (line in Coconut source)
    consume((unsafePerformIO(renderRasterific(path, mkWidth(6), d)) for path in for_each))  #187 (line in Coconut source)
    def _coconut_lambda_builder_0(_coconut_lambda_locals_0, _coconut_lambda_refs_0):  #188 (line in Coconut source)
        if TYPE_CHECKING:  #188 (line in Coconut source)
            path = _coconut.typing.cast(_coconut.typing.Any, None)  #188 (line in Coconut source)
        else:  #188 (line in Coconut source)
            try: path = _coconut_lambda_locals_0['path'] if 'path' in _coconut_lambda_locals_0 else _coconut_lambda_refs_0()[0]()  #188 (line in Coconut source)
            except _coconut.NameError: pass  #188 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #188 (line in Coconut source)
        def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #188 (line in Coconut source)
            if TYPE_CHECKING:  #188 (line in Coconut source)
                _coconut_match_set_name_img = _coconut.unmatched  #188 (line in Coconut source)
                img = _coconut.unmatched  #191 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #188 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #188 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #188 (line in Coconut source)
                raise _coconut_FunctionMatchError('def (Right(img))', _coconut_match_args, _coconut_match_kwargs)  #188 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_match_args[0]  #188 (line in Coconut source)
            if not (  #188 (line in Coconut source)
                        _coconut.isinstance(_coconut_match_temp_0, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right))):  #191 (line in Coconut source)
                raise _coconut_FunctionMatchError('def (Right(img))', _coconut_match_args, _coconut_match_kwargs)  #188 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_match_fields(_coconut_match_temp_0, Right, 'Right', 1)  # type: _coconut_matched_fields  #188 (line in Coconut source)
            if _coconut_match_temp_1 is None:  #188 (line in Coconut source)
                raise _coconut_FunctionMatchError('def (Right(img))', _coconut_match_args, _coconut_match_kwargs, (_coconut_match_temp_0, Right, 'Right', 1, ()))  #188 (line in Coconut source)
            _coconut_match_set_name_img = _coconut_match_temp_1[0]  #188 (line in Coconut source)
            if _coconut_match_kwargs:  #188 (line in Coconut source)
                raise _coconut_FunctionMatchError('def (Right(img))', _coconut_match_args, _coconut_match_kwargs)  #188 (line in Coconut source)
            img = _coconut_match_set_name_img  #188 (line in Coconut source)
            return img  #191 (line in Coconut source)

        return _coconut_lambda_0  #188 (line in Coconut source)
    pixels = [  #188 (line in Coconut source)
        pixelAt(((_coconut_lambda_builder_0(_coconut.locals(), TYPE_CHECKING or (lambda: (lambda: path, )))))(  #189 (line in Coconut source)
            fmap(convertRGBA8, unsafePerformIO(readImage(path)))),  #190 (line in Coconut source)
            1,  #193 (line in Coconut source)
            1)  #194 (line in Coconut source)
        for path in for_each]  #196 (line in Coconut source)
    assert pixels[:3] == [RED,] * 3 and pixels[4] == RED  #198 (line in Coconut source)
    assert pixels[3].r > 250 and pixels[3].g < 5  #199 (line in Coconut source)
    # (which a JPEG can't show)
    unsafePerformIO(renderRasterific(for_each[3], mkWidth(8), (lw)(none, circle(1))))  #201 (line in Coconut source)
    assert (  #202 (line in Coconut source)
        decodeImage(open(for_each[3], "rb").read()).__fmap__(  #203 (line in Coconut source)
            lambda img: pixelAt(convertRGBA8(img), 4, 4).g > 250)  #204 (line in Coconut source)
        == Right(True))  #206 (line in Coconut source)
    with pytest.raises(OSError):  #208 (line in Coconut source)
        unsafePerformIO(renderRasterific(str(tmp_path / "d.pdf"), mkWidth(6), d))  #209 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_files)  #182 (line in Coconut source)


@_coconut_tco  #212 (line in Coconut source)
def turning() -> Active[QDiagram]:  #212 (line in Coconut source)
    return _coconut_tail_call_of(fmap)(  #212 (line in Coconut source)
        lambda t: (_coconut_op_U3c_U3e)(plain((rotateBy)(t, (fc)(red, square(2)))), plain(square(4))), ui)  #213 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(turning)  #212 (line in Coconut source)


def test_animations(tmp_path: T.Any) -> None:  #217 (line in Coconut source)
    path = str(tmp_path / "turning.gif")  #218 (line in Coconut source)
    unsafePerformIO(  #219 (line in Coconut source)
        animatedGif(path, mkWidth(20), LoopingForever(), 4, simulate(5, turning())))  #220 (line in Coconut source)
    contents = open(path, "rb").read()  #222 (line in Coconut source)
    _coconut_case_match_to_0 = decodeGifImages(contents)  #223 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #224 (line in Coconut source)
    if TYPE_CHECKING:  #224 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #224 (line in Coconut source)
        _coconut_match_set_name_frames = _coconut.unmatched  #224 (line in Coconut source)
        frames = _coconut.unmatched  #224 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #224 (line in Coconut source)
        _coconut_match_temp_2 = _coconut_match_fields(_coconut_case_match_to_0, Right, 'Right', 1)  # type: _coconut_matched_fields  #224 (line in Coconut source)
        if _coconut_match_temp_2 is not None:  #224 (line in Coconut source)
            _coconut_match_set_name_frames = _coconut_match_temp_2[0]  #224 (line in Coconut source)
            _coconut_case_match_check_0 = True  #224 (line in Coconut source)
    if _coconut_case_match_check_0:  #224 (line in Coconut source)
        frames = _coconut_match_set_name_frames  #224 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #224 (line in Coconut source)
        assert len(frames) == 6  #225 (line in Coconut source)
        assert {(frame.imageWidth, frame.imageHeight) for frame in frames} == {  #226 (line in Coconut source)
            (20, 20)}  #227 (line in Coconut source)
        assert pixelAt(T.cast(Image[PixelRGB8], frames[0]), 10, 10) == PixelRGB8(  #229 (line in Coconut source)
            255, 0, 0)  #230 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #232 (line in Coconut source)
        if TYPE_CHECKING:  #232 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #232 (line in Coconut source)
            _coconut_match_set_name_e = _coconut.unmatched  #232 (line in Coconut source)
            e = _coconut.unmatched  #232 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #232 (line in Coconut source)
            _coconut_match_temp_3 = _coconut_match_fields(_coconut_case_match_to_0, Left, 'Left', 1)  # type: _coconut_matched_fields  #232 (line in Coconut source)
            if _coconut_match_temp_3 is not None:  #232 (line in Coconut source)
                _coconut_match_set_name_e = _coconut_match_temp_3[0]  #232 (line in Coconut source)
                _coconut_case_match_check_0 = True  #232 (line in Coconut source)
        if _coconut_case_match_check_0:  #232 (line in Coconut source)
            e = _coconut_match_set_name_e  #232 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #232 (line in Coconut source)
            raise AssertionError(e)  #233 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #223 (line in Coconut source)
        if TYPE_CHECKING:  #223 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #223 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Right, 1)[0] or Right) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Left, 1)[0] or Left):  #223 (line in Coconut source)
                _coconut.match_already_handled()  #223 (line in Coconut source)
            else:  #223 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_0)  #223 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #223 (line in Coconut source)

    assert getDelaysGifImages(contents) == Right([4,] * 6)  #234 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_animations)  #217 (line in Coconut source)


@pytest.fixture  #237 (line in Coconut source)
@_coconut_lazy_annotated  #238 (line in Coconut source)
def program(monkeypatch: T.Any, capsys: T.Any, tmp_path: T.Any) -> _coconut.typing.Callable[[T.Any, str], str]:  #238 (line in Coconut source)
    """Runs a program with arguments, in a directory of its own."""  #239 (line in Coconut source)

    def run(action: T.Any, args: str) -> str:  #241 (line in Coconut source)
        monkeypatch.chdir(tmp_path)  #242 (line in Coconut source)
        monkeypatch.setattr(sys, "argv", ["draw", *args.split()])  #243 (line in Coconut source)
        unsafePerformIO(action)  #244 (line in Coconut source)
        return capsys.readouterr().out  #245 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(run, None, lambda: {"T": lambda: T, "str": lambda: str})  #241 (line in Coconut source)


    return run  #247 (line in Coconut source)



def test_programs(program: T.Any) -> None:  #250 (line in Coconut source)
    assert "-o" in program(mainWith(circle(1)), "")  #251 (line in Coconut source)
    program(mainWith(circle(1)), "-o c.png -w 30 -h 40")  #252 (line in Coconut source)
    assert (  #253 (line in Coconut source)
        unsafePerformIO(readImage("c.png")).__fmap__(  #254 (line in Coconut source)
            lambda img: (img.imageWidth, img.imageHeight))  #255 (line in Coconut source)
        == Right((30, 40)))  #257 (line in Coconut source)
    program(mainWith({"one": circle(1), "two": square(1)}), "-S two -o two.bmp")  #259 (line in Coconut source)
    assert os.path.exists("two.bmp")  #260 (line in Coconut source)
    program(mainWith(turning()), "-o t.png -w 10 -f 2")  #261 (line in Coconut source)
    assert sorted((name for name in os.listdir() if name[:2] in ("t1", "t2", "t3"))) == [  #262 (line in Coconut source)
        "t1.png", "t2.png", "t3.png"]  #263 (line in Coconut source)
    program(uniformGifMain(5, simulate(2, turning())), "-o u.gif -w 10 --loop-repeat 3")  #265 (line in Coconut source)
    assert getDelaysGifImages(open("u.gif", "rb").read()) == Right([5,] * 3)  #266 (line in Coconut source)
    assert "-o" in program(gifMain([(circle(1), 5),]), "--dither")  #267 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_programs)  #250 (line in Coconut source)
