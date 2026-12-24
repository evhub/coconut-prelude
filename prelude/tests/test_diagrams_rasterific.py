#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x672bda84

# Compiled with Coconut version 3.4.0-post_dev37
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
from prelude.Data.Active import simulate  #16 (line in Coconut source)
from prelude.Data.Active import ui  #16 (line in Coconut source)
from prelude.Diagrams.Backend.Rasterific import *  # NOQA  #17 (line in Coconut source)
from prelude.Diagrams.Backend.Rasterific.CmdLine import gifMain  #18 (line in Coconut source)
from prelude.Diagrams.Backend.Rasterific.CmdLine import mainWith  #18 (line in Coconut source)
from prelude.Diagrams.Backend.Rasterific.CmdLine import uniformGifMain  #18 (line in Coconut source)
from prelude.Diagrams.Prelude import *  # NOQA  #19 (line in Coconut source)
from prelude.Diagrams.Prelude import _coconut_op_U7c_U7c_U7c  #20 (line in Coconut source)
from prelude.Diagrams.TwoD.Image import ImageNative  #21 (line in Coconut source)
from prelude.System.IO.Unsafe import unsafePerformIO  #22 (line in Coconut source)
from prelude.tests.font_helpers import tinyFont  #23 (line in Coconut source)

RED, BLUE, CLEAR = PixelRGBA8(255, 0, 0, 255), PixelRGBA8(0, 0, 255, 255), PixelRGBA8(0, 0, 0, 0)  #25 (line in Coconut source)


@_coconut_tco  #28 (line in Coconut source)
def drawn(d: QDiagram, size: SizeSpec=absolute) -> Image[PixelRGBA8]:  #28 (line in Coconut source)
    return _coconut_tail_call_of(renderDia)(  #28 (line in Coconut source)
        Rasterific(), RasterificOptions(size), d)  #29 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(drawn)  #28 (line in Coconut source)


def colors(d: QDiagram, *places: (_coconut.typing.Tuple[int, int])) -> T.List[PixelRGBA8]:  #33 (line in Coconut source)
    img = drawn(d)  #34 (line in Coconut source)
    return [pixelAt(img, x, y) for x, y in places]  #35 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(colors)  #33 (line in Coconut source)


@_coconut_tco  #38 (line in Coconut source)
def plain(d: QDiagram) -> QDiagram:  #38 (line in Coconut source)
    return _coconut_tail_call_of((lw))(none, d)  #38 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(plain)  #38 (line in Coconut source)


def test_shapes() -> None:  #41 (line in Coconut source)
    d = plain((_coconut_op_U7c_U7c_U7c)(((fc)(red, square(4))), ((fc)(blue, square(4)))))  #42 (line in Coconut source)
    img = drawn(d)  #43 (line in Coconut source)
    assert (img.imageWidth, img.imageHeight) == (8, 4)  #44 (line in Coconut source)
    assert colors(d, (0, 0), (3, 3), (4, 0), (7, 3)) == [RED, RED, BLUE, BLUE]  #45 (line in Coconut source)
# y goes up, and nothing's behind it
    corner = plain((_coconut_op_U3c_U3e)(((translate)(r2(1.5, 1.5), (fc)(red, square(1)))), ((fcA)(transparent, square(4)))))  #47 (line in Coconut source)
    assert colors(corner, (3, 0), (0, 0), (3, 3)) == [RED, CLEAR, CLEAR]  #48 (line in Coconut source)
    larger = drawn(d, mkWidth(80))  #49 (line in Coconut source)
    assert (larger.imageWidth, larger.imageHeight) == (80, 40)  #50 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_shapes)  #41 (line in Coconut source)


def test_lines() -> None:  #53 (line in Coconut source)
    d = (_coconut_op_U3c_U3e)(((lc)(blue, (lwO)(2, square(8)))), plain((fc)(red, square(12))))  #54 (line in Coconut source)
    assert colors(d, (0, 0), (1, 1), (2, 2), (3, 3), (5, 5)) == [RED, BLUE, BLUE, RED, RED]  #55 (line in Coconut source)
    dashed = (_coconut_op_U3c_U3e)(((lc)(blue, (dashingO)([2, 2], 0, (lwO)(2, hrule(12))))), plain((fc)(red, square(12))))  #56 (line in Coconut source)
    assert colors(dashed, *((x, 5) for x in range(0, 6))) == [BLUE, BLUE, RED, RED, BLUE, BLUE]  #57 (line in Coconut source)
# a line on its own has no inside
    assert colors((_coconut_op_U3c_U3e)(((lw)(none, (fc)(red, hrule(4)))), plain(square(4))), (1, 1)) == [CLEAR,]  #59 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_lines)  #53 (line in Coconut source)


def test_opacity() -> None:  #62 (line in Coconut source)
    faint = plain(  #63 (line in Coconut source)
        (opacity)(0.5,  #66 (line in Coconut source)
        (fc)(red,  #65 (line in Coconut source)
        square(4))))  #64 (line in Coconut source)
    assert colors(faint, (1, 1)) == [RED._replace(a=128),]  #68 (line in Coconut source)
    assert colors(plain((fcA)((withOpacity)(red, 0.5), square(4))), (1, 1)) == [RED._replace(a=128),]  #69 (line in Coconut source)
    both = plain((_coconut_op_U3c_U3e)(((fc)(red, square(4))), ((fc)(blue, square(4)))))  #70 (line in Coconut source)
    assert colors((groupOpacity)(0.5, both), (1, 1)) == [RED._replace(a=128),]  #71 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_opacity)  #62 (line in Coconut source)


def test_clipping() -> None:  #74 (line in Coconut source)
    clip = plain(  #75 (line in Coconut source)
        (clipBy)(square(2),  #78 (line in Coconut source)
        (fc)(red,  #77 (line in Coconut source)
        square(4))))  #76 (line in Coconut source)
    assert colors(clip, (0, 0), (1, 1), (2, 2), (3, 3)) == [CLEAR, RED, RED, CLEAR]  #80 (line in Coconut source)
    twice = (clipBy)((translateX)(1, square(2)), clip)  #81 (line in Coconut source)
    assert colors(twice, (1, 1), (2, 1), (3, 1)) == [CLEAR, RED, CLEAR]  #82 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_clipping)  #74 (line in Coconut source)


def test_gradients() -> None:  #85 (line in Coconut source)
    stops = mkStops([(red, 0, 1), (blue, 1, 1)])  #86 (line in Coconut source)
    across = plain((fillTexture)(mkLinearGradient(stops, p2(-5, 0), p2(5, 0), GradPad()), square(10)))  #87 (line in Coconut source)
    reds = [px.r for px in colors(across, *((x, 5) for x in range(10)))]  #88 (line in Coconut source)
    assert reds == sorted(reds, reverse=True) and reds[0] > 230 and reds[-1] < 25  #89 (line in Coconut source)
# it turns with the shape
    turned = (rotateBy)(1 / 4, across)  #91 (line in Coconut source)
    assert [px.r for px in colors(turned, *((5, 9 - y) for y in range(10)))] == pytest.approx(reds, abs=1)  #92 (line in Coconut source)
    radial = plain((fillTexture)(mkRadialGradient(stops, origin, 2, origin, 5, GradPad()), circle(5)))  #93 (line in Coconut source)
    middle, side = colors(radial, (5, 5), (9, 5))  #94 (line in Coconut source)
    assert middle == RED and side.b > 180  #95 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_gradients)  #85 (line in Coconut source)


def test_images() -> None:  #98 (line in Coconut source)
    picture = raster(lambda x, y: red if x == y else blue, 4, 3)  #99 (line in Coconut source)
    d = image(picture)  #100 (line in Coconut source)
    assert colors(d, (0, 0), (1, 0), (2, 2), (3, 2)) == [RED, BLUE, RED, BLUE]  #101 (line in Coconut source)
    assert colors((opacity)(0.5, d), (0, 0)) == [RED._replace(a=128),]  #102 (line in Coconut source)
    pixels = drawn(plain((fc)(red, square(4))))  #103 (line in Coconut source)
    assert colors(image(DImage(ImageNative(pixels), 4, 4)), (1, 1)) == [RED,]  #104 (line in Coconut source)
    assert colors((atop)(plain((fc)(blue, square(8))), image(picture)), (2, 2)) == [BLUE,]  #105 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_images)  #98 (line in Coconut source)


@pytest.fixture  #108 (line in Coconut source)
@_coconut_tco  #109 (line in Coconut source)
def tiny_font(tmp_path: T.Any) -> str:  #109 (line in Coconut source)
    """The path of a font whose A is a triangle."""  #110 (line in Coconut source)
    path = tmp_path / "tiny.ttf"  #111 (line in Coconut source)
    path.write_bytes(tinyFont())  #112 (line in Coconut source)
    return _coconut_tail_call_of(str)(path)  #113 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tiny_font)  #108 (line in Coconut source)


def test_text(tiny_font: str) -> None:  #116 (line in Coconut source)
    letter = (  #117 (line in Coconut source)
        (fc)(red,  #121 (line in Coconut source)
        (fontSizeO)(20,  #120 (line in Coconut source)
        (font)(tiny_font,  #119 (line in Coconut source)
        alignedText(0, 0, "A")))))  #118 (line in Coconut source)
    d = plain((_coconut_op_U3c_U3e)(((translate)(r2(-10, -12), letter)), rect(20, 24)))  #123 (line in Coconut source)
# its baseline is 4 from the bottom, and it's 12 wide, and 14 tall
    assert colors(d, (6, 18), (1, 19), (6, 21), (6, 5), (15, 18)) == [RED, RED, CLEAR, CLEAR, CLEAR]  #125 (line in Coconut source)
    right = plain(  #126 (line in Coconut source)
        (_coconut_op_U3c_U3e)(((translate)(r2(10, -12), (fc)(red, (fontSizeO)(20, (font)(tiny_font, alignedText(1, 0, "A")))))),  #127 (line in Coconut source)
        rect(20, 24)))  #128 (line in Coconut source)
    assert colors(right, (13, 18), (6, 18)) == [RED, CLEAR]  #130 (line in Coconut source)
    top = plain(  #131 (line in Coconut source)
        (_coconut_op_U3c_U3e)(((translate)(r2(-10, 12), (fc)(red, (fontSizeO)(20, (font)(tiny_font, topLeftText("A")))))), rect(20, 24)))  #132 (line in Coconut source)
    assert colors(top, (6, 16), (6, 19), (6, 1)) == [RED, CLEAR, CLEAR]  #134 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_text)  #116 (line in Coconut source)


def test_files(tmp_path: T.Any) -> None:  #137 (line in Coconut source)
    d = plain((fc)(red, square(4)))  #138 (line in Coconut source)
    for_each = [str(tmp_path / f"d.{kind}") for kind in ("png", "bmp", "tif", "jpg", "what")]  #139 (line in Coconut source)
    consume((unsafePerformIO(renderRasterific(path, mkWidth(6), d)) for path in for_each))  #140 (line in Coconut source)
    def _coconut_lambda_builder_0(_coconut_lambda_locals_0, _coconut_lambda_refs_0):  #141 (line in Coconut source)
        if TYPE_CHECKING:  #141 (line in Coconut source)
            path = _coconut.typing.cast(_coconut.typing.Any, None)  #141 (line in Coconut source)
        else:  #141 (line in Coconut source)
            try: path = _coconut_lambda_locals_0['path'] if 'path' in _coconut_lambda_locals_0 else _coconut_lambda_refs_0()[0]()  #141 (line in Coconut source)
            except _coconut.NameError: pass  #141 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #141 (line in Coconut source)
        def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #141 (line in Coconut source)
            _coconut_match_check_0 = False  #141 (line in Coconut source)
            if TYPE_CHECKING:  #141 (line in Coconut source)
                _coconut_match_set_name_img = _coconut_sentinel  #141 (line in Coconut source)
                img = _coconut_sentinel  #141 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #141 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #141 (line in Coconut source)
            if _coconut_match_args_len == 1:  #141 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #141 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, Right):  #141 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_fields(_coconut_match_temp_0, Right, 'Right', 1)  # type: _coconut_matched_fields  #141 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #141 (line in Coconut source)
                        _coconut_match_set_name_img = _coconut_match_temp_1[0]  #141 (line in Coconut source)
                        if not _coconut_match_kwargs:  #141 (line in Coconut source)
                            _coconut_match_check_0 = True  #141 (line in Coconut source)
            if _coconut_match_check_0:  #141 (line in Coconut source)
                img = _coconut_match_set_name_img  #141 (line in Coconut source)
            if _coconut_match_check_0 is False:  #141 (line in Coconut source)
                raise _coconut_FunctionMatchError('pixelAt(\\fmap(convertRGBA8, unsafePerformIO(readImage(path))) |> (def (Right(img)) => img), 1, 1)', _coconut_match_args, _coconut_match_kwargs)  #141 (line in Coconut source)
            return img  #142 (line in Coconut source)

        return _coconut_lambda_0  #141 (line in Coconut source)
    pixels = [  #141 (line in Coconut source)
        pixelAt(((_coconut_lambda_builder_0(_coconut.locals(), TYPE_CHECKING or (lambda: (lambda: path, )))))(fmap(convertRGBA8, unsafePerformIO(readImage(path)))), 1, 1)  #142 (line in Coconut source)
        for path in for_each]  #143 (line in Coconut source)
    assert pixels[:3] == [RED,] * 3 and pixels[4] == RED  #145 (line in Coconut source)
    assert pixels[3].r > 250 and pixels[3].g < 5  #146 (line in Coconut source)
# (which a JPEG can't show)
    unsafePerformIO(renderRasterific(for_each[3], mkWidth(8), (lw)(none, circle(1))))  #148 (line in Coconut source)
    assert (  #149 (line in Coconut source)
        decodeImage(open(for_each[3], "rb").read()).__fmap__(lambda img: pixelAt(convertRGBA8(img), 4, 4).g > 250)  #150 (line in Coconut source)
        == Right(True))  #151 (line in Coconut source)
    with pytest.raises(OSError):  #153 (line in Coconut source)
        unsafePerformIO(renderRasterific(str(tmp_path / "d.pdf"), mkWidth(6), d))  #154 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_files)  #137 (line in Coconut source)


@_coconut_tco  #157 (line in Coconut source)
def turning() -> Active[QDiagram]:  #157 (line in Coconut source)
    return _coconut_tail_call_of(fmap)(lambda t: (_coconut_op_U3c_U3e)(plain((rotateBy)(t, (fc)(red, square(2)))), plain(square(4))), ui)  #157 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(turning)  #157 (line in Coconut source)


def test_animations(tmp_path: T.Any) -> None:  #160 (line in Coconut source)
    path = str(tmp_path / "turning.gif")  #161 (line in Coconut source)
    unsafePerformIO(animatedGif(path, mkWidth(20), LoopingForever(), 4, simulate(5, turning())))  #162 (line in Coconut source)
    contents = open(path, "rb").read()  #163 (line in Coconut source)
    _coconut_case_match_to_0 = decodeGifImages(contents)  #164 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #165 (line in Coconut source)
    if TYPE_CHECKING:  #165 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #165 (line in Coconut source)
        _coconut_match_set_name_frames = _coconut_sentinel  #165 (line in Coconut source)
        frames = _coconut_sentinel  #165 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Right):  #165 (line in Coconut source)
        _coconut_match_temp_2 = _coconut_match_fields(_coconut_case_match_to_0, Right, 'Right', 1)  # type: _coconut_matched_fields  #165 (line in Coconut source)
        if _coconut_match_temp_2 is not None:  #165 (line in Coconut source)
            _coconut_match_set_name_frames = _coconut_match_temp_2[0]  #165 (line in Coconut source)
            _coconut_case_match_check_0 = True  #165 (line in Coconut source)
    if _coconut_case_match_check_0:  #165 (line in Coconut source)
        frames = _coconut_match_set_name_frames  #165 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #165 (line in Coconut source)
        assert len(frames) == 6  #166 (line in Coconut source)
        assert {(frame.imageWidth, frame.imageHeight) for frame in frames} == {(20, 20)}  #167 (line in Coconut source)
        assert pixelAt(T.cast(Image[PixelRGB8], frames[0]), 10, 10) == PixelRGB8(255, 0, 0)  #168 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #169 (line in Coconut source)
        if TYPE_CHECKING:  #169 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #169 (line in Coconut source)
            _coconut_match_set_name_e = _coconut_sentinel  #169 (line in Coconut source)
            e = _coconut_sentinel  #169 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Left):  #169 (line in Coconut source)
            _coconut_match_temp_3 = _coconut_match_fields(_coconut_case_match_to_0, Left, 'Left', 1)  # type: _coconut_matched_fields  #169 (line in Coconut source)
            if _coconut_match_temp_3 is not None:  #169 (line in Coconut source)
                _coconut_match_set_name_e = _coconut_match_temp_3[0]  #169 (line in Coconut source)
                _coconut_case_match_check_0 = True  #169 (line in Coconut source)
        if _coconut_case_match_check_0:  #169 (line in Coconut source)
            e = _coconut_match_set_name_e  #169 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #169 (line in Coconut source)
            raise AssertionError(e)  #170 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #164 (line in Coconut source)
        if TYPE_CHECKING:  #164 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #164 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Right, 1)[0] or Right) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Left, 1)[0] or Left):  #164 (line in Coconut source)
                _coconut.match_already_handled()  #164 (line in Coconut source)
            else:  #164 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_0)  #164 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #164 (line in Coconut source)

    assert getDelaysGifImages(contents) == Right([4,] * 6)  #171 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_animations)  #160 (line in Coconut source)


@pytest.fixture  #174 (line in Coconut source)
def program(monkeypatch: T.Any, capsys: T.Any, tmp_path: T.Any) -> _coconut.typing.Callable[[T.Any, str], str]:  #175 (line in Coconut source)
    """Runs a program with arguments, in a directory of its own."""  #176 (line in Coconut source)

    def run(action: T.Any, args: str) -> str:  #178 (line in Coconut source)
        monkeypatch.chdir(tmp_path)  #179 (line in Coconut source)
        monkeypatch.setattr(sys, "argv", ["draw", *args.split()])  #180 (line in Coconut source)
        unsafePerformIO(action)  #181 (line in Coconut source)
        return capsys.readouterr().out  #182 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(run, None, lambda: {"T": lambda: T, "str": lambda: str})  #178 (line in Coconut source)


    return run  #184 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(program)  #174 (line in Coconut source)


def test_programs(program: T.Any) -> None:  #187 (line in Coconut source)
    assert "-o" in program(mainWith(circle(1)), "")  #188 (line in Coconut source)
    program(mainWith(circle(1)), "-o c.png -w 30 -h 40")  #189 (line in Coconut source)
    assert unsafePerformIO(readImage("c.png")).__fmap__(lambda img: (img.imageWidth, img.imageHeight)) == Right((30, 40))  #190 (line in Coconut source)
    program(mainWith({"one": circle(1), "two": square(1)}), "-S two -o two.bmp")  #191 (line in Coconut source)
    assert os.path.exists("two.bmp")  #192 (line in Coconut source)
    program(mainWith(turning()), "-o t.png -w 10 -f 2")  #193 (line in Coconut source)
    assert sorted((name for name in os.listdir() if name[:2] in ("t1", "t2", "t3"))) == ["t1.png", "t2.png", "t3.png"]  #194 (line in Coconut source)
    program(uniformGifMain(5, simulate(2, turning())), "-o u.gif -w 10 --loop-repeat 3")  #195 (line in Coconut source)
    assert getDelaysGifImages(open("u.gif", "rb").read()) == Right([5,] * 3)  #196 (line in Coconut source)
    assert "-o" in program(gifMain([(circle(1), 5),]), "--dither")  #197 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_programs)  #187 (line in Coconut source)
