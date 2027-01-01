#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x72143d45

# Compiled with Coconut version 3.4.0-post_dev141
# This file was compiled from ../../prelude-source/tests/test_gloss.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Tests for Graphics.Gloss (gloss, gloss-algorithms, gloss-export, and gloss-juicy)."""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev141', '39', True)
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



import json as _json  #3 (line in Coconut source)
import math  #4 (line in Coconut source)
import re as _re  #5 (line in Coconut source)
import threading as _threading  #6 (line in Coconut source)
if TYPE_CHECKING:  #7 (line in Coconut source)
    import typing as T  #7 (line in Coconut source)
else:  #7 (line in Coconut source)
    try:  #7 (line in Coconut source)
        T = _coconut.typing  #7 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #7 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #7 (line in Coconut source)

import pytest  #9 (line in Coconut source)

import prelude.Graphics.Gloss.Data.Extent as E  #11 (line in Coconut source)
import prelude.Graphics.Gloss.Data.QuadTree as Q  #12 (line in Coconut source)
from prelude.base.classes import mappend  #13 (line in Coconut source)
from prelude.base.classes import mconcat  #13 (line in Coconut source)
from prelude.base.classes import mempty  #13 (line in Coconut source)
from prelude.base.io import IO  #14 (line in Coconut source)
from prelude.base.io import unIO  #14 (line in Coconut source)
from prelude.base.types import error  #15 (line in Coconut source)
from prelude.base.types import ErrorCall  #15 (line in Coconut source)
from prelude.base.types import Just  #15 (line in Coconut source)
from prelude.base.types import Nothing  #15 (line in Coconut source)
from prelude.base.types import nothing  #15 (line in Coconut source)
from prelude.base.types import Unit  #15 (line in Coconut source)
from prelude.Codec.Picture import decodeGifImages  #16 (line in Coconut source)
from prelude.Codec.Picture import readImage  #16 (line in Coconut source)
from prelude.Codec.Picture.Png import encodePng  #17 (line in Coconut source)
from prelude.Codec.Picture.Types import generateImage  #18 (line in Coconut source)
from prelude.Codec.Picture.Types import pixelAt  #18 (line in Coconut source)
from prelude.Codec.Picture.Types import PixelRGB8  #18 (line in Coconut source)
from prelude.Codec.Picture.Types import PixelRGBA8  #18 (line in Coconut source)
from prelude.Control.Concurrent.STM.TQueue import newTQueueIO  #19 (line in Coconut source)
from prelude.Control.Concurrent.STM.TQueue import TQueue  #19 (line in Coconut source)
from prelude.Control.Concurrent.STM.TQueue import writeTQueue  #19 (line in Coconut source)
from prelude.Control.Monad.STM import atomically  #20 (line in Coconut source)
_coconut_star_import_0 = _coconut_star_import(_coconut.globals(), "prelude.Graphics.Gloss")  # NOQA (all of it is tested)  #21 (line in Coconut source)
from prelude.Graphics.Gloss import *  # NOQA (all of it is tested)  #21 (line in Coconut source)
_coconut_star_import_0.finish()  # NOQA (all of it is tested)  #21 (line in Coconut source)
from prelude.Graphics.Gloss.Algorithms.RayCast import castSegIntoCellularQuadTree  #22 (line in Coconut source)
from prelude.Graphics.Gloss.Algorithms.RayCast import traceSegIntoCellularQuadTree  #22 (line in Coconut source)
from prelude.Graphics.Gloss.Data.Controller import Controller  #25 (line in Coconut source)
from prelude.Graphics.Gloss.Data.Quad import NE  #26 (line in Coconut source)
from prelude.Graphics.Gloss.Data.Quad import NW  #26 (line in Coconut source)
from prelude.Graphics.Gloss.Data.Quad import SE  #26 (line in Coconut source)
from prelude.Graphics.Gloss.Data.Quad import SW  #26 (line in Coconut source)
_coconut_star_import_1 = _coconut_star_import(_coconut.globals(), "prelude.Graphics.Gloss.Data.Vector")  # NOQA (all of it is tested)  #27 (line in Coconut source)
from prelude.Graphics.Gloss.Data.Vector import *  # NOQA (all of it is tested)  #27 (line in Coconut source)
_coconut_star_import_1.finish()  # NOQA (all of it is tested)  #27 (line in Coconut source)
from prelude.Graphics.Gloss.Data.ViewPort import applyViewPortToPicture  #28 (line in Coconut source)
from prelude.Graphics.Gloss.Data.ViewPort import invertViewPort  #28 (line in Coconut source)
from prelude.Graphics.Gloss.Data.ViewPort import ViewPort  #28 (line in Coconut source)
from prelude.Graphics.Gloss.Data.ViewPort import viewPortInit  #28 (line in Coconut source)
from prelude.Graphics.Gloss.Data.ViewState import updateViewStateWithEvent  #31 (line in Coconut source)
from prelude.Graphics.Gloss.Data.ViewState import updateViewStateWithEventMaybe  #31 (line in Coconut source)
from prelude.Graphics.Gloss.Data.ViewState import viewStateInit  #31 (line in Coconut source)
from prelude.Graphics.Gloss.Export import exportPicturesToGif  #36 (line in Coconut source)
from prelude.Graphics.Gloss.Export import exportPicturesToPNG  #36 (line in Coconut source)
from prelude.Graphics.Gloss.Export import exportPictureToBitmap  #36 (line in Coconut source)
from prelude.Graphics.Gloss.Export import exportPictureToPNG  #36 (line in Coconut source)
from prelude.Graphics.Gloss.Export import exportPictureToTga  #36 (line in Coconut source)
from prelude.Graphics.Gloss.Export import exportPictureToTiff  #36 (line in Coconut source)
from prelude.Graphics.Gloss.Export import LoopingForever  #36 (line in Coconut source)
from prelude.Graphics.Gloss.Export import pictureToImage  #36 (line in Coconut source)
from prelude.Graphics.Gloss.Geometry.Angle import degToRad  #46 (line in Coconut source)
from prelude.Graphics.Gloss.Geometry.Angle import normalizeAngle  #46 (line in Coconut source)
from prelude.Graphics.Gloss.Geometry.Angle import radToDeg  #46 (line in Coconut source)
_coconut_star_import_2 = _coconut_star_import(_coconut.globals(), "prelude.Graphics.Gloss.Geometry.Line")  # NOQA (all of it is tested)  #47 (line in Coconut source)
from prelude.Graphics.Gloss.Geometry.Line import *  # NOQA (all of it is tested)  #47 (line in Coconut source)
_coconut_star_import_2.finish()  # NOQA (all of it is tested)  #47 (line in Coconut source)
from prelude.Graphics.Gloss.Internals.Browser import showProgramWith  #48 (line in Coconut source)
_coconut_star_import_3 = _coconut_star_import(_coconut.globals(), "prelude.Graphics.Gloss.Internals.Event")  # NOQA (all of it is tested)  #49 (line in Coconut source)
from prelude.Graphics.Gloss.Internals.Event import *  # NOQA (all of it is tested)  #49 (line in Coconut source)
_coconut_star_import_3.finish()  # NOQA (all of it is tested)  #49 (line in Coconut source)
from prelude.Graphics.Gloss.Internals.Font import strokes  #50 (line in Coconut source)
from prelude.Graphics.Gloss.Internals.Font import textWidth  #50 (line in Coconut source)
from prelude.Graphics.Gloss.Internals.Loop import Closed  #51 (line in Coconut source)
from prelude.Graphics.Gloss.Internals.Loop import Happened  #51 (line in Coconut source)
from prelude.Graphics.Gloss.Internals.Loop import Message  #51 (line in Coconut source)
from prelude.Graphics.Gloss.Internals.Loop import Program  #51 (line in Coconut source)
from prelude.Graphics.Gloss.Internals.Loop import Ready  #51 (line in Coconut source)
from prelude.Graphics.Gloss.Internals.Loop import runProgram  #51 (line in Coconut source)
from prelude.Graphics.Gloss.Internals.Loop import Window  #51 (line in Coconut source)
from prelude.Graphics.Gloss.Internals.Page import eventOf  #54 (line in Coconut source)
from prelude.Graphics.Gloss.Internals.Page import frameOf  #54 (line in Coconut source)
from prelude.Graphics.Gloss.Internals.Placed import placed  #55 (line in Coconut source)
from prelude.Graphics.Gloss.Internals.Placed import transformed  #55 (line in Coconut source)
from prelude.Graphics.Gloss.Juicy import fromImageRGB8  #56 (line in Coconut source)
from prelude.Graphics.Gloss.Juicy import loadJuicy  #56 (line in Coconut source)
from prelude.Graphics.Gloss.Juicy import loadJuicyPNG  #56 (line in Coconut source)
from prelude.Network.WebSockets import Connection  #57 (line in Coconut source)
from prelude.Network.WebSockets import defaultConnectionOptions  #57 (line in Coconut source)
from prelude.Network.WebSockets import receiveData  #57 (line in Coconut source)
from prelude.Network.WebSockets import runClientWith  #57 (line in Coconut source)
from prelude.Network.WebSockets import sendTextData  #57 (line in Coconut source)
from prelude.System.Timeout import timeout  #60 (line in Coconut source)
from prelude.tests.helpers import raised  #61 (line in Coconut source)


def close(x: T.Any, y: T.Any) -> bool:  #64 (line in Coconut source)
    return x == pytest.approx(y, abs=1e-9)  #65 (line in Coconut source)


# Colors, vectors, and lines:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(close)  #64 (line in Coconut source)


def test_colors() -> None:  #71 (line in Coconut source)
    assert makeColor(2, -1, 0.5, 1) == Color(1.0, 0.0, 0.5, 1.0)  #72 (line in Coconut source)
    assert rgbaOfColor(makeColorI(255, 0, 51, 255)) == (1, 0, 0.2, 1)  #73 (line in Coconut source)
    assert [yellow, cyan, magenta] == [  #74 (line in Coconut source)
        makeColor(1, 1, 0), makeColor(0, 1, 1), makeColor(1, 0, 1)]  #75 (line in Coconut source)
    assert [orange, rose, azure] == [  #77 (line in Coconut source)
        makeColor(1, 0.5, 0), makeColor(1, 0, 0.5), makeColor(0, 0.5, 1)]  #78 (line in Coconut source)
    assert mixColors(1, 1, red, blue) == makeColor(math.sqrt(0.5), 0, math.sqrt(0.5))  #80 (line in Coconut source)
    assert light(black) == makeColor(0.2, 0.2, 0.2) and dark(black) == black  #81 (line in Coconut source)
    assert withAlpha(0.5, red).alpha == 0.5 and withGreen(1, red) == yellow  #82 (line in Coconut source)
    assert close(bright(dim(greyN(0.5))).red, 0.5)  #83 (line in Coconut source)
    assert red + green == yellow and white - red == cyan  #84 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_colors)  #71 (line in Coconut source)


def test_vectors() -> None:  #87 (line in Coconut source)
    assert (  #88 (line in Coconut source)
        magV((3, 4)) == 5 and dotV((1, 2), (3, 4)) == 11 and detV((1, 2), (3, 4)) == -2)  #89 (line in Coconut source)
    assert close(argV((0, -1)), 1.5 * math.pi)  #91 (line in Coconut source)
    assert close(rotateV(math.pi / 2, (1, 0)), (0, 1))  #92 (line in Coconut source)
    assert (  #93 (line in Coconut source)
        close(angleVV((1, 0), (0, 2)), math.pi / 2)  #94 (line in Coconut source)
        and angleVV((0.1, 0.7), (0.1, 0.7)) < 1e-7)  #95 (line in Coconut source)
    assert close(normalizeV((3, 4)), (0.6, 0.8)) and mulSV(2, (1, 2)) == (2, 4)  #97 (line in Coconut source)
    assert addV((1, 2), (3, 4)) == (4, 6) and subV((1, 2), (3, 5)) == (-2, -3)  #98 (line in Coconut source)
    assert negateV((1, -2)) == (-1, 2) and unitVectorAtAngle(0) == (1, 0)  #99 (line in Coconut source)
    assert close(degToRad(180), math.pi) and close(radToDeg(math.pi), 180)  #100 (line in Coconut source)
    assert close(normalizeAngle(-math.pi / 2), 1.5 * math.pi)  #101 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_vectors)  #87 (line in Coconut source)


def test_lines() -> None:  #104 (line in Coconut source)
    assert closestPointOnLine((0, 0), (10, 0), (3, 4)) == (3, 0)  #105 (line in Coconut source)
    assert closestPointOnLineParam((0, 0), (10, 0), (5, 7)) == 0.5  #106 (line in Coconut source)
    assert intersectLineLine((0, 0), (1, 1), (0, 4), (4, 0)) == Just((2, 2))  #107 (line in Coconut source)
    assert intersectLineLine((0, 0), (1, 1), (0, 1), (1, 2)) == Nothing()  #108 (line in Coconut source)
    assert intersectSegLine((0, 0), (1, 1), (0, 4), (4, 0)) == Nothing()  #109 (line in Coconut source)
    assert intersectSegSeg((0, 0), (4, 4), (0, 4), (4, 0)) == Just((2, 2))  #110 (line in Coconut source)
    assert intersectSegSeg((0, 0), (4, 4), (0, 4), (1, 3)) == Nothing()  #111 (line in Coconut source)
    assert intersectSegHorzLine((0, 0), (4, 8), 2) == Just((1, 2))  #112 (line in Coconut source)
    assert intersectSegHorzLine((0, 0), (4, 8), 9) == Nothing()  #113 (line in Coconut source)
    assert intersectSegVertLine((0, 0), (4, 8), 2) == Just((2, 4))  #114 (line in Coconut source)
    assert intersectSegHorzSeg((0, 0), (4, 8), 2, 0, 5) == Just((1, 2))  #115 (line in Coconut source)
    assert intersectSegHorzSeg((0, 0), (4, 8), 2, 2, 5) == Nothing()  #116 (line in Coconut source)
    assert intersectSegVertSeg((0, 0), (4, 8), 2, 0, 5) == Just((2, 4))  #117 (line in Coconut source)
    assert segClearsBox((0, 0), (0, 9), (1, 1), (2, 2))  #118 (line in Coconut source)


# Quadtrees:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_lines)  #104 (line in Coconut source)


def test_extents() -> None:  #124 (line in Coconut source)
    square = E.squareExtent(4)  #125 (line in Coconut source)
    assert E.takeExtent(E.cutQuadOfExtent(NE(), square)) == (4, 2, 4, 2)  #126 (line in Coconut source)
    assert E.quadOfCoord(square, (1, 3)) == Just(NW())  #127 (line in Coconut source)
    assert E.pathToCoord(square, (3, 0)) == Just([SE(), SE()])  #128 (line in Coconut source)
    assert E.pathToCoord(square, (4, 0)) == Nothing()  #129 (line in Coconut source)
    assert E.centerCoordOfExtent(square) == (2, 2) and E.sizeOfExtent(square) == (4, 4)  #130 (line in Coconut source)
    assert E.intersectSegExtent((-2, 2), (6, 2), square) == Just((0, 2))  #131 (line in Coconut source)
    assert E.intersectSegExtent((6, 2), (-2, 2), square) == Just((4, 2))  #132 (line in Coconut source)
    assert E.intersectSegExtent((2, -2), (2, 6), square) == Just((2, 0))  #133 (line in Coconut source)
    assert E.intersectSegExtent((1, 1), (6, 2), square) == Nothing()  #134 (line in Coconut source)
    assert E.touchesSegExtent((1, 1), (6, 2), square)  #135 (line in Coconut source)
    assert (isinstance)(raised(lambda: E.makeExtent(0, 1, 1, 0)), ErrorCall)  #136 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_extents)  #124 (line in Coconut source)


def test_quadtrees() -> None:  #139 (line in Coconut source)
    square = E.squareExtent(8)  #140 (line in Coconut source)
    places = [(0, 0), (3, 5), (7, 7), (4, 2)]  #141 (line in Coconut source)

    def put(tree: T.Any, place: T.Any) -> T.Any:  #143 (line in Coconut source)
        return (((T.cast)(T.Any,  #145 (line in Coconut source)
            Q.insertByCoord(square, place, str(place), tree)))  #144 (line in Coconut source)
            .x)  #146 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(put, None, lambda: {"T": lambda: T})  #143 (line in Coconut source)


    tree = reduce(put, places, Q.emptyTree)  #149 (line in Coconut source)
    assert [Q.lookupByCoord(square, p, tree) for p in places] == [  #150 (line in Coconut source)
        Just(str(p)) for p in places]  #151 (line in Coconut source)
    assert Q.lookupByCoord(square, (1, 1), tree) == Nothing()  #153 (line in Coconut source)
    assert dict(Q.flattenQuadTree(square, tree)) == {p: str(p) for p in places}  #154 (line in Coconut source)
    assert Q.insertByCoord(square, (8, 0), "", tree) == Nothing()  #155 (line in Coconut source)
    assert Q.lookupByPath([SW(), SW(), SW()], tree) == Just("(0, 0)")  #156 (line in Coconut source)
    met = traceSegIntoCellularQuadTree((-1, -1), (9, 9), square, tree)  #157 (line in Coconut source)
    assert sorted((x for _, _, x in met)) == ["(0, 0)", "(7, 7)"]  #158 (line in Coconut source)
    _coconut_case_match_to_0 = castSegIntoCellularQuadTree((9, 9), (-1, -1), square, tree)  #159 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #160 (line in Coconut source)
    if TYPE_CHECKING:  #160 (line in Coconut source)
        _coconut_match_set_name_place = _coconut.unmatched  #160 (line in Coconut source)
        _coconut_match_set_name_extent = _coconut.unmatched  #160 (line in Coconut source)
        _coconut_match_set_name_x = _coconut.unmatched  #160 (line in Coconut source)
        place = _coconut.unmatched  #160 (line in Coconut source)
        extent = _coconut.unmatched  #160 (line in Coconut source)
        x = _coconut.unmatched  #160 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #160 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #160 (line in Coconut source)
        if _coconut_match_temp_0 is not None:  #160 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_match_temp_0[0]  #160 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list) or _coconut.isinstance(_coconut_match_temp_1, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_1, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_1) == 3):  #160 (line in Coconut source)
                _coconut_match_set_name_place = _coconut_match_temp_1[0]  #160 (line in Coconut source)
                _coconut_match_set_name_extent = _coconut_match_temp_1[1]  #160 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_1[2]  #160 (line in Coconut source)
                _coconut_case_match_check_0 = True  #160 (line in Coconut source)
    if _coconut_case_match_check_0:  #160 (line in Coconut source)
        place = _coconut_match_set_name_place  #160 (line in Coconut source)
        extent = _coconut_match_set_name_extent  #160 (line in Coconut source)
        x = _coconut_match_set_name_x  #160 (line in Coconut source)
    if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_1, _coconut.str_like_types)):  #160 (line in Coconut source)
        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case Just((place, extent, x))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #160 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #160 (line in Coconut source)
        assert (place, x) == ((8, 8), "(7, 7)") and E.isUnitExtent(extent)  #161 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #162 (line in Coconut source)
        pytest.fail("it should meet something")  #163 (line in Coconut source)


# Pictures:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_quadtrees)  #139 (line in Coconut source)


def test_pictures() -> None:  #169 (line in Coconut source)
    assert mappend(blank, circle(1)) == Pictures([Blank(), Circle(1)])  #170 (line in Coconut source)
    assert mappend(mempty, circle(1)) == circle(1)  #171 (line in Coconut source)
    assert (list)((map)(((lambda _coconut_obj: _coconut_obj.picture) if TYPE_CHECKING else _coconut.operator.attrgetter("picture")), list(placed(T.cast(T.Any, mconcat([circle(1), line([])])))))) == [  #172 (line in Coconut source)
        Circle(1), Line([])]  #173 (line in Coconut source)
    assert circleSolid(10) == ThickCircle(5, 10) and arcSolid(0, 90, 10) == ThickArc(  #175 (line in Coconut source)
        0, 90, 5, 10)  #176 (line in Coconut source)
    assert rectangleWire(2, 4) == Line([(-1, -2), (-1, 2), (1, 2), (1, -2), (-1, -2)])  #178 (line in Coconut source)
    assert rectangleUpperSolid(2, 4) == Polygon([(-1, 0), (-1, 4), (1, 4), (1, 0)])  #179 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_pictures)  #169 (line in Coconut source)


def test_placed() -> None:  #182 (line in Coconut source)
    parts = (list)((placed)(pictures([  #183 (line in Coconut source)
        (color)(blue, (color)(red, (translate)(10, 0, circle(1)))),  #184 (line in Coconut source)
        (translate)(5, 5, (rotate)(90, circle(2))),  #185 (line in Coconut source)
        (scale)(2, -3, (translate)(1, 1, circle(3)))])))  #186 (line in Coconut source)
    assert [x.color for x in parts] == [red, black, black]  #188 (line in Coconut source)
    places = [transformed(x.matrix, (1, 0)) for x in parts]  #189 (line in Coconut source)
    # (rotations are clockwise)
    assert (  #191 (line in Coconut source)
        close(places[0], (11, 0))  #192 (line in Coconut source)
        and close(places[1], (5, 4))  #193 (line in Coconut source)
        and close(places[2], (4, -3)))  #194 (line in Coconut source)
    # however deep they are
    deep = reduce(lambda x, _: pictures([translate(1, 0, x),]), range(20000), circle(1))  #197 (line in Coconut source)
    assert [x.matrix[4] for x in placed(deep)] == [20000,]  #198 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_placed)  #182 (line in Coconut source)


def test_font() -> None:  #201 (line in Coconut source)
    assert strokes("") == [] == strokes(" ") and len(strokes("i")) == 2  #202 (line in Coconut source)
    below = [y for path in strokes("\nL") for _, y in path]  #203 (line in Coconut source)
    assert close((min(below), max(below)), (-152.381, -52.381))  #204 (line in Coconut source)
    assert textWidth("ab") == textWidth("a") + textWidth("b") and strokes("é") == []  #205 (line in Coconut source)
    assert all((strokes(chr(c)) for c in range(33, 127)))  #206 (line in Coconut source)


# Views:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_font)  #201 (line in Coconut source)


@_coconut_tco  #212 (line in Coconut source)
def key(k: Key, mods: Modifiers=Modifiers(), at: T.Any=(0, 0)) -> Event:  #212 (line in Coconut source)
    return _coconut_tail_call_of(EventKey)(k, Down(), mods, at)  #213 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(key)  #212 (line in Coconut source)


def viewed(events: _coconut.typing.Sequence[Event]) -> ViewPort:  #216 (line in Coconut source)
    return reduce(flip(updateViewStateWithEvent), events, viewStateInit).viewStateViewPort  #217 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(viewed)  #216 (line in Coconut source)


def test_views() -> None:  #220 (line in Coconut source)
    drag = [  #221 (line in Coconut source)
        key(Mouse(LeftButton()), at=(0, 0)),  #222 (line in Coconut source)
        EventMotion((10, 5)),  #223 (line in Coconut source)
        EventMotion((30, 5)),  #224 (line in Coconut source)
        EventKey(Mouse(LeftButton()), Up(), Modifiers(), (30, 5)),  #225 (line in Coconut source)
        EventMotion((90, 90))]  #226 (line in Coconut source)
    assert viewed(drag) == ViewPort((30, 5))  #228 (line in Coconut source)
    # dragging goes by the window's pixels, however large the picture is
    zoomed = viewed([key(Mouse(WheelUp())), *drag])  #230 (line in Coconut source)
    assert close(zoomed.viewPortTranslate, (30 * 0.85, 5 * 0.85))  #231 (line in Coconut source)
    turned = viewed([key(Special(KeyHome())), *drag])  #232 (line in Coconut source)
    assert turned.viewPortRotate == 5, TYPE_CHECKING or _coconut_assert_msg('turned.viewPortRotate == 5', 'turned.viewPortRotate', turned.viewPortRotate)  #233 (line in Coconut source)
    assert close(invertViewPort(turned, (30, 5)), (0, 0))  #234 (line in Coconut source)
    assert (  #235 (line in Coconut source)
        viewed([key(Mouse(LeftButton()), Modifiers(alt=Down())), EventMotion((10, 0))])  #236 (line in Coconut source)
        == ViewPort(viewPortRotate=-6))  #237 (line in Coconut source)
    assert viewed([key(Mouse(RightButton())), EventMotion((0, -10))]) == ViewPort(  #239 (line in Coconut source)
        viewPortScale=1.1)  #240 (line in Coconut source)
    assert viewed([*drag, key(Char("r"))]) == viewPortInit  #242 (line in Coconut source)
    assert updateViewStateWithEventMaybe(key(Char("q")), viewStateInit) == Nothing()  #243 (line in Coconut source)
    assert updateViewStateWithEventMaybe(EventMotion((1, 1)), viewStateInit) == Nothing()  #244 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_views)  #220 (line in Coconut source)


def test_view_ports() -> None:  #247 (line in Coconut source)
    port = ViewPort((3, 4), 30, 2)  #248 (line in Coconut source)
    part = (  #249 (line in Coconut source)
        ((list)(  #252 (line in Coconut source)
        (placed)(  #251 (line in Coconut source)
        applyViewPortToPicture(port, circle(1)))))[  #250 (line in Coconut source)
        0])  #253 (line in Coconut source)
    assert close(invertViewPort(port, transformed(part.matrix, (7, 8))), (7, 8))  #255 (line in Coconut source)


# Images:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_view_ports)  #247 (line in Coconut source)


squares = fromImageRGB8(  #261 (line in Coconut source)
    generateImage(lambda x, y: PixelRGB8(255 * (x // 2), 255 * (y // 2), 0), 4, 4))  #262 (line in Coconut source)

WHITE, BLACK = PixelRGBA8(255, 255, 255, 255), PixelRGBA8(0, 0, 0, 255)  #265 (line in Coconut source)
RED, GREEN = PixelRGBA8(255, 0, 0, 255), PixelRGBA8(0, 255, 0, 255)  #266 (line in Coconut source)


def seen(picture: Picture, *places: T.Any) -> T.Any:  #269 (line in Coconut source)
    """The colors at some places of a picture (between pixels, so the one right and above)."""  #270 (line in Coconut source)
    _coconut_where_img_0 = pictureToImage((40, 40), white, picture)  #272 (line in Coconut source)


    return [pixelAt(_coconut_where_img_0, 20 + x, 19 - y) for x, y in places]  #271 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(seen)  #269 (line in Coconut source)


def test_images_of_shapes() -> None:  #275 (line in Coconut source)
    assert seen(rectangleSolid(20, 10), (0, 0), (9, 4), (10, 0), (0, 5)) == [  #276 (line in Coconut source)
        BLACK,  #277 (line in Coconut source)
        BLACK,  #278 (line in Coconut source)
        WHITE,  #279 (line in Coconut source)
        WHITE]  #280 (line in Coconut source)
    assert seen(color(red, circleSolid(10)), (0, 0), (8, 0), (9, 9)) == [RED, RED, WHITE]  #282 (line in Coconut source)
    assert seen(thickCircle(10, 4), (0, 0), (10, 0), (0, -10)) == [WHITE, BLACK, BLACK]  #283 (line in Coconut source)
    # a quarter from the right to the top, and the rest of the circle
    assert seen(arcSolid(0, 90, 10), (5, 5), (-5, 5), (5, -5)) == [BLACK, WHITE, WHITE]  #285 (line in Coconut source)
    assert seen(arcSolid(90, 0, 10), (5, 5), (-5, 5), (5, -5)) == [WHITE, BLACK, BLACK]  #286 (line in Coconut source)
    assert seen(line([(-10, 0.5), (10, 0.5)]), (0, 0), (0, 1), (11, 0)) == [  #287 (line in Coconut source)
        BLACK,  #288 (line in Coconut source)
        WHITE,  #289 (line in Coconut source)
        WHITE]  #290 (line in Coconut source)
    assert seen(scale(9, 9, line([(-1, 0.5), (1, 0.5)])), (0, 2), (0, 5)) == [  #292 (line in Coconut source)
        WHITE,  #293 (line in Coconut source)
        WHITE]  #294 (line in Coconut source)
    # what's drawn later is on top, and can be seen through
    assert seen(pictures([rectangleSolid(9, 9), color(withAlpha(0.5, red), circleSolid(4))]), (0, 0)) == [  #297 (line in Coconut source)
        PixelRGBA8(128, 0, 0, 255),]  #298 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_images_of_shapes)  #275 (line in Coconut source)


def test_images_of_bitmaps() -> None:  #302 (line in Coconut source)
    corners = [(-1, 1), (1, 1), (-1, -1), (1, -1)]  #303 (line in Coconut source)
    yellow = PixelRGBA8(255, 255, 0, 255)  #304 (line in Coconut source)
    assert seen(squares, *corners) == [BLACK, RED, GREEN, yellow]  #305 (line in Coconut source)
    assert seen(scale(5, 5, squares), (-8, 8), (8, 8)) == [BLACK, RED]  #306 (line in Coconut source)
    assert seen(rotate(90, squares), (1, 1), (-1, 1)) == [BLACK, GREEN]  #307 (line in Coconut source)
    bitmap = T.cast(T.Any, squares).bitmap  #308 (line in Coconut source)
    right = bitmapSection(Rectangle((2, 0), (2, 4)), bitmap)  #309 (line in Coconut source)
    assert seen(right, (0, 1), (0, -1), (1, 0)) == [RED, yellow, WHITE]  #310 (line in Coconut source)
    # the same data, from the bottom
    upside_down = bitmapOfByteString(  #312 (line in Coconut source)
        4, 4, BitmapFormat(BottomToTop(), PxRGBA()), bitmap.bitmapBytes)  #313 (line in Coconut source)
    assert seen(upside_down, *corners) == [GREEN, yellow, BLACK, RED]  #315 (line in Coconut source)
    flipped = T.cast(T.Any, upside_down).bitmap  #316 (line in Coconut source)
    assert seen(bitmapSection(Rectangle((0, 0), (4, 2)), flipped), (-1, 0), (1, 0)) == [  #317 (line in Coconut source)
        BLACK,  #318 (line in Coconut source)
        RED]  #319 (line in Coconut source)
    abgr = bitmapOfByteString(  #321 (line in Coconut source)
        1, 1, BitmapFormat(TopToBottom(), PxABGR()), bytes([255, 3, 2, 1]))  #322 (line in Coconut source)
    assert seen(scale(4, 4, abgr), (0, 0)) == [PixelRGBA8(1, 2, 3, 255),]  #324 (line in Coconut source)
    assert (isinstance)(raised(  #325 (line in Coconut source)
        lambda: bitmapOfByteString(1, 1, BitmapFormat(TopToBottom(), PxRGBA()), b"")),  #326 (line in Coconut source)
        ErrorCall)  #327 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_images_of_bitmaps)  #302 (line in Coconut source)


def test_files(tmp_path: T.Any) -> None:  #330 (line in Coconut source)
    def image_in(path: str) -> T.Any:  #331 (line in Coconut source)
        return (unIO(readImage(path))).x  #331 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(image_in, None, lambda: {"str": lambda: str, "T": lambda: T})  #331 (line in Coconut source)


    kinds = [  #333 (line in Coconut source)
        ("a.png", exportPictureToPNG),  #334 (line in Coconut source)
        ("a.bmp", exportPictureToBitmap),  #335 (line in Coconut source)
        ("a.tga", exportPictureToTga),  #336 (line in Coconut source)
        ("a.tiff", exportPictureToTiff)]  #337 (line in Coconut source)
    paths = [str(tmp_path / name) for name, _ in kinds]  #339 (line in Coconut source)
    consume(  #340 (line in Coconut source)
        (unIO(export((6, 4), red, path, blank)) for path, (_, export) in zip(paths, kinds)))  #341 (line in Coconut source)
    images = [image_in(path) for path in paths]  #343 (line in Coconut source)
    assert {(x.imageWidth, x.imageHeight, pixelAt(x, 0, 0)[:3]) for x in images} == {  #344 (line in Coconut source)
        (6, 4, (255, 0, 0))}  #345 (line in Coconut source)
    _coconut_case_match_to_1 = (  #347 (line in Coconut source)
        unIO(loadJuicy(paths[1])),  #348 (line in Coconut source)
        unIO(loadJuicyPNG(paths[0])),  #349 (line in Coconut source)
        unIO(loadBMP(paths[1])))  #350 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #352 (line in Coconut source)
    if TYPE_CHECKING:  #352 (line in Coconut source)
        _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #352 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_1,)))  #352 (line in Coconut source)
        _coconut_match_set_name_a = _coconut.unmatched  #352 (line in Coconut source)
        _coconut_match_set_name_b = _coconut.unmatched  #352 (line in Coconut source)
        _coconut_match_set_name_c = _coconut.unmatched  #352 (line in Coconut source)
        a = _coconut.unmatched  #352 (line in Coconut source)
        b = _coconut.unmatched  #352 (line in Coconut source)
        c = _coconut.unmatched  #352 (line in Coconut source)
    if ((_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_1, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_1) == 3):  #352 (line in Coconut source)
        _coconut_match_temp_2 = _coconut_case_match_to_1[0]  #352 (line in Coconut source)
        _coconut_match_temp_3 = _coconut_case_match_to_1[1]  #352 (line in Coconut source)
        _coconut_match_set_name_c = _coconut_case_match_to_1[2]  #352 (line in Coconut source)
        if (_coconut.isinstance(_coconut_match_temp_2, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just))) and (_coconut.isinstance(_coconut_match_temp_3, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just))):  #352 (line in Coconut source)
            _coconut_match_temp_4 = _coconut_match_fields(_coconut_match_temp_2, Just, 'Just', 1)  # type: _coconut_matched_fields  #352 (line in Coconut source)
            _coconut_match_temp_5 = _coconut_match_fields(_coconut_match_temp_3, Just, 'Just', 1)  # type: _coconut_matched_fields  #352 (line in Coconut source)
            if (_coconut_match_temp_4 is not None) and (_coconut_match_temp_5 is not None):  #352 (line in Coconut source)
                _coconut_match_set_name_a = _coconut_match_temp_4[0]  #352 (line in Coconut source)
                _coconut_match_set_name_b = _coconut_match_temp_5[0]  #352 (line in Coconut source)
                _coconut_case_match_check_1 = True  #352 (line in Coconut source)
    if _coconut_case_match_check_1:  #352 (line in Coconut source)
        a = _coconut_match_set_name_a  #352 (line in Coconut source)
        b = _coconut_match_set_name_b  #352 (line in Coconut source)
        c = _coconut_match_set_name_c  #352 (line in Coconut source)
    if _coconut_case_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_1, _coconut.str_like_types)):  #352 (line in Coconut source)
        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (Just(a), Just(b), c)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #352 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #352 (line in Coconut source)
        assert [seen(x, (0, 0), (3, 0)) for x in (a, b, c)] == [[RED, WHITE],] * 3  #353 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #354 (line in Coconut source)
        if TYPE_CHECKING:  #354 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #354 (line in Coconut source)
        other = _coconut_case_match_to_1  #354 (line in Coconut source)
        pytest.fail(repr(other))  #355 (line in Coconut source)
    assert unIO(loadJuicy(str(tmp_path / "a.png"))) != nothing  #356 (line in Coconut source)
    frames = str(tmp_path / "frame%d.png")  #357 (line in Coconut source)
    unIO(exportPicturesToPNG((8, 8), white, frames, circleSolid, [0, 2]))  #358 (line in Coconut source)
    assert [pixelAt(image_in(frames % n), 4, 4)[:3] for n in (1, 2)] == [  #359 (line in Coconut source)
        (255,) * 3,  #360 (line in Coconut source)
        (0,) * 3]  #361 (line in Coconut source)
    gif = tmp_path / "growing.gif"  #363 (line in Coconut source)
    unIO(exportPicturesToGif(  #364 (line in Coconut source)
        5, LoopingForever(), (20, 20), white, str(gif), circleSolid, [1, 4, 8]))  #365 (line in Coconut source)
    grown = (decodeGifImages(gif.read_bytes())).x  #367 (line in Coconut source)
    assert [pixelAt(x, 15, 9)[0] for x in T.cast(T.Any, grown)] == [255, 255, 0]  #368 (line in Coconut source)


# Programs, in a window that isn't there:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_files)  #330 (line in Coconut source)


def shown(program: Program[T.Any], told: _coconut.typing.Sequence[_coconut.typing.Sequence[Message]]) -> _coconut.typing.Sequence[T.Any]:  #374 (line in Coconut source)
    """What a program draws, if the window says some things after each picture, and then closes. A picture takes half a second."""  #375 (line in Coconut source)
    queue: TQueue[Message] = unIO(newTQueueIO)  #376 (line in Coconut source)
    drawn: T.List[T.Any] = []  #377 (line in Coconut source)

    @_coconut_tco  #379 (line in Coconut source)
    def tell(messages: _coconut.typing.Sequence[Message]) -> None:  #379 (line in Coconut source)
        return _coconut_tail_call_of((const(None)))(consume((unIO(atomically(writeTQueue(queue, m))) for m in messages)))  #380 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(tell, None, lambda: {"_coconut": lambda: _coconut, "Message": lambda: Message})  #379 (line in Coconut source)


    def draw(parts: T.Any) -> Unit:  #382 (line in Coconut source)
        drawn.append([(x.picture, x.matrix) for x in parts])  # NOQA (what the test records)  #383 (line in Coconut source)
        tell([*told[len(drawn) - 1], Ready()] if len(drawn) <= len(told) else [Closed(),])  #384 (line in Coconut source)
        return ()  #385 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(draw, None, lambda: {"T": lambda: T, "Unit": lambda: Unit})  #382 (line in Coconut source)


    tell([Ready(),])  #387 (line in Coconut source)
    window = Window(queue, lambda parts: IO(lambda: draw(parts)), IO(lambda: len(drawn) / 2))  #388 (line in Coconut source)
    assert unIO(timeout(20000000, runProgram(window, program))) == Just(())  #389 (line in Coconut source)
    return drawn  #390 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(shown)  #374 (line in Coconut source)


def numbers(drawn: _coconut.typing.Sequence[T.Any]) -> _coconut.typing.Sequence[T.Any]:  #393 (line in Coconut source)
    return [x[0][0].text for x in drawn]  #393 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(numbers)  #393 (line in Coconut source)


def test_animations() -> None:  #396 (line in Coconut source)
    clock = Program((), lambda time, _: IO.__pure__(text(str(time))), isMoving=True)  #397 (line in Coconut source)
    assert numbers(shown(clock, [[], [], []])) == ["0.0", "0.5", "1.0", "1.5"]  #398 (line in Coconut source)
    escape = Happened(key(Special(KeyEsc())))  #399 (line in Coconut source)
    assert numbers(shown(clock, [[], [escape,], []])) == ["0.0", "0.5"]  #400 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_animations)  #396 (line in Coconut source)


def test_simulations() -> None:  #403 (line in Coconut source)
    @_coconut_tco  #404 (line in Coconut source)
    def step(port: ViewPort, time: float, n: float) -> IO[float]:  #404 (line in Coconut source)
        return _coconut_tail_call_of(IO.__pure__)(n + port.viewPortScale * time)  #405 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(step, None, lambda: {"ViewPort": lambda: ViewPort, "float": lambda: float, "IO": lambda: IO})  #404 (line in Coconut source)


    counting = Program(  #407 (line in Coconut source)
        0.0,  #408 (line in Coconut source)
        lambda _, n: IO.__pure__(text(f"{n:.2f}")),  #409 (line in Coconut source)
        advance=Just((4, step)),  #410 (line in Coconut source)
        isMoving=True)  #411 (line in Coconut source)
    bigger = Happened(key(Mouse(WheelUp())))  #413 (line in Coconut source)
    assert numbers(shown(counting, [[], [], [bigger,], []])) == [  #414 (line in Coconut source)
        "0.00",  #415 (line in Coconut source)
        "0.50",  #416 (line in Coconut source)
        "1.00",  #417 (line in Coconut source)
        "1.59",  #418 (line in Coconut source)
        "2.18"]  #419 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_simulations)  #403 (line in Coconut source)


def test_games() -> None:  #423 (line in Coconut source)
    @_coconut_tco  #424 (line in Coconut source)
    def handle(event: Event, n: int) -> IO[int]:  #424 (line in Coconut source)
        _coconut_case_match_to_2 = event  #425 (line in Coconut source)
        _coconut_case_match_check_2 = False  # type: _coconut.bool  #426 (line in Coconut source)
        if TYPE_CHECKING:  #426 (line in Coconut source)
            _coconut_match_set_name_c = _coconut.unmatched  #426 (line in Coconut source)
            c = _coconut.unmatched  #426 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, EventKey if TYPE_CHECKING or _coconut_type(EventKey) is _coconut_type else _coconut_checkable(EventKey)):  #426 (line in Coconut source)
            _coconut_match_temp_6 = _coconut_match_fields(_coconut_case_match_to_2, EventKey, 'EventKey', 4)  # type: _coconut_matched_fields  #426 (line in Coconut source)
            if _coconut_match_temp_6 is not None:  #426 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_temp_6[0]  #426 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_temp_6[1]  #426 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_7, Char if TYPE_CHECKING or _coconut_type(Char) is _coconut_type else _coconut_checkable(Char))) and (_coconut.isinstance(_coconut_match_temp_8, Down if TYPE_CHECKING or _coconut_type(Down) is _coconut_type else _coconut_checkable(Down))):  #426 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_fields(_coconut_match_temp_7, Char, 'Char', 1)  # type: _coconut_matched_fields  #426 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_fields(_coconut_match_temp_8, Down, 'Down', 0)  # type: _coconut_matched_fields  #426 (line in Coconut source)
                    if (_coconut_match_temp_9 is not None) and (_coconut_match_temp_10 is not None):  #426 (line in Coconut source)
                        _coconut_match_set_name_c = _coconut_match_temp_9[0]  #426 (line in Coconut source)
                        _coconut_case_match_check_2 = True  #426 (line in Coconut source)
        if _coconut_case_match_check_2:  #426 (line in Coconut source)
            c = _coconut_match_set_name_c  #426 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #426 (line in Coconut source)
            return _coconut_tail_call_of(IO.__pure__)(n + int(c))  #427 (line in Coconut source)
        if _coconut_case_match_check_2 is False:  #428 (line in Coconut source)
            return _coconut_tail_call_of(IO.__pure__)(n)  #429 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(handle, None, lambda: {"Event": lambda: Event, "int": lambda: int, "IO": lambda: IO})  #424 (line in Coconut source)


    game = Program(0, lambda _, n: IO.__pure__(text(str(n))), handle=Just(handle))  #431 (line in Coconut source)
    events = [  #432 (line in Coconut source)
        Happened(key(Char("2"))),  #433 (line in Coconut source)
        Happened(key(Char("3"))),  #434 (line in Coconut source)
        Happened(key(Mouse(WheelUp())))]  #435 (line in Coconut source)
    drawn = shown(game, [events, [Happened(key(Char("1"))),]])  #437 (line in Coconut source)
    assert numbers(drawn) == ["0", "5", "6"] and {x[0][1] for x in drawn} == {  #438 (line in Coconut source)
        (1, 0, 0, 1, 0, 0)}  #439 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_games)  #423 (line in Coconut source)


def test_controllers() -> None:  #443 (line in Coconut source)
    views: T.List[ViewPort] = []  #444 (line in Coconut source)

    @_coconut_tco  #446 (line in Coconut source)
    def control(controller: Controller) -> IO[T.Any]:  #446 (line in Coconut source)
        return _coconut_tail_call_of(controller.controllerModifyViewPort(lambda port: IO(lambda: views.append(port)).__bind__(lambda _: IO.__pure__(port._replace(viewPortTranslate=(5, 0))))).__bind__)(lambda _: controller.controllerSetRedraw)  # NOQA (what the test records)  #447 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(control, None, lambda: {"Controller": lambda: Controller, "IO": lambda: IO, "T": lambda: T})  #446 (line in Coconut source)


    drawn = shown(  #453 (line in Coconut source)
        Program((), lambda _, _unit: IO.__pure__(circle(1)), control=control),  #454 (line in Coconut source)
        [[Happened(key(Special(KeyLeft()))),], [Happened(EventMotion((1, 1))), Closed()]])  #455 (line in Coconut source)
    assert views == [viewPortInit,] and [x[0][1][4] for x in drawn] == [5, -15]  #457 (line in Coconut source)


# Programs in a page, as a browser would talk to it:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_controllers)  #443 (line in Coconut source)


def test_frames() -> None:  #463 (line in Coconut source)
    bitmap = T.cast(T.Any, squares).bitmap  #464 (line in Coconut source)
    frame = frameOf(list(placed(pictures([  #465 (line in Coconut source)
        color(withAlpha(0.5, red), polygon([(0, 0), (1, 0), (0, 1)])),  #466 (line in Coconut source)
        arc(90, 0, -5),  #467 (line in Coconut source)
        thickCircle(1, 4),  #468 (line in Coconut source)
        bitmapSection(Rectangle((1, 0), (2, 1)), bitmap)]))))  #469 (line in Coconut source)
    here = (1.0, 0.0, 0.0, 1.0, 0.0, 0.0)  #471 (line in Coconut source)
    assert frame.shapes[0] == [  #472 (line in Coconut source)
        "rgba(255, 0, 0, 0.5)",  #473 (line in Coconut source)
        here,  #474 (line in Coconut source)
        "fill",  #475 (line in Coconut source)
        [[(0, 0), (1, 0), (0, 1)],]]  #476 (line in Coconut source)
    assert close(frame.shapes[1][3:], [5, math.pi / 2, 2 * math.pi])  #478 (line in Coconut source)
    assert frame.shapes[2][2:5] == ["ring", 0, 3]  #479 (line in Coconut source)
    assert frame.shapes[3][2:] == ["image", id(bitmap), 1, 0, 2, 1]  #480 (line in Coconut source)
    assert list(frame.images) == [id(bitmap),]  #481 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_frames)  #463 (line in Coconut source)


def test_page_events() -> None:  #484 (line in Coconut source)
    def event(what: str, name: T.Any) -> T.Any:  #485 (line in Coconut source)
        return (((T.cast)(T.Any,  #487 (line in Coconut source)
            eventOf(["key", what, name, True, False, True, False, 1, 2])))  #486 (line in Coconut source)
            .x)  #488 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(event, None, lambda: {"str": lambda: str, "T": lambda: T})  #485 (line in Coconut source)


    assert event("key", "a") == EventKey(  #491 (line in Coconut source)
        Char("a"), Down(), Modifiers(ctrl=Down()), (1, 2))  #492 (line in Coconut source)
    names = [" ", "ArrowUp", "F12", "Numpad7", "ShiftRight", "MediaPlay"]  #494 (line in Coconut source)
    assert [event("key", x).key for x in names] == [  #495 (line in Coconut source)
        Special(x) for x in (  #496 (line in Coconut source)
            KeySpace(), KeyUp(), KeyF12(), KeyPad7(), KeyShiftR(), KeyUnknown())]  #497 (line in Coconut source)
    assert [event("mouse", 2).key, event("mouse", 4).key, event("wheel", -1).key] == [  #500 (line in Coconut source)
        Mouse(RightButton()), Mouse(AdditionalButton(4)), Mouse(WheelUp())]  #501 (line in Coconut source)
    assert (  #503 (line in Coconut source)
        eventOf(["resize", 3, 4]) == Just(EventResize((3, 4)))  #504 (line in Coconut source)
        and eventOf(["ready",]) == nothing)  #505 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_page_events)  #484 (line in Coconut source)


@_coconut_tco  #509 (line in Coconut source)
def talk(url: str, answers: _coconut.typing.Sequence[T.Any], sent: T.List[str]) -> IO[T.Any]:  #509 (line in Coconut source)
    """Be a page that says each of some things once it has been sent a picture, and then goes away unless it's told to end."""  #510 (line in Coconut source)
    host, port = _re.findall(r"http://(.*):(\d+)/", url)[0]  #511 (line in Coconut source)

    @_coconut_tco  #513 (line in Coconut source)
    def go_on(connection: Connection, name: str, left: _coconut.typing.Sequence[T.Any]) -> IO[T.Any]:  #513 (line in Coconut source)
        msg = _json.loads(unIO(receiveData(str, connection)))  #514 (line in Coconut source)
        code = str(msg.get("contents"))  #515 (line in Coconut source)
        sent.append(code)  # NOQA (what the test records)  #516 (line in Coconut source)
        found = _re.search(r"Haskell\.newEvent\(['\"]([^'\"]*)", code)  #517 (line in Coconut source)
        known = found.group(1) if found else name  #518 (line in Coconut source)

        @_coconut_tco  #520 (line in Coconut source)
        def say(what: T.Any) -> T.Any:  #520 (line in Coconut source)
            return _coconut_tail_call_of(unIO)(sendTextData(connection, _json.dumps(what)))  #521 (line in Coconut source)

        if not TYPE_CHECKING: _coconut_lazy_annotate_def(say, None, lambda: {"T": lambda: T})  #520 (line in Coconut source)


        @_coconut_tco  #523 (line in Coconut source)
        def tell(*said: T.Any) -> T.Any:  #523 (line in Coconut source)
            return _coconut_tail_call_of(say)({"tag": "Event", "name": known, "arguments": [list(said),]})  #524 (line in Coconut source)

        if not TYPE_CHECKING: _coconut_lazy_annotate_def(tell, None, lambda: {"T": lambda: T})  #523 (line in Coconut source)


        if msg["tag"] == "CallEval":  #526 (line in Coconut source)
            say({"tag": "Result", "contents": None})  #527 (line in Coconut source)
            return _coconut_tail_call_of(IO.__pure__)(())  #528 (line in Coconut source)
        if code.startswith("(function (title"):  #529 (line in Coconut source)
            tell("ready")  #530 (line in Coconut source)
        elif code.startswith("gloss.show") and not left:  #531 (line in Coconut source)
            return _coconut_tail_call_of(IO.__pure__)(())  #532 (line in Coconut source)
        elif code.startswith("gloss.show"):  #533 (line in Coconut source)
            tell(*left[0])  #534 (line in Coconut source)
            tell("ready")  #535 (line in Coconut source)
            return _coconut_tail_call_of(go_on)(connection, known, left[1:])  #536 (line in Coconut source)
        return _coconut_tail_call_of(go_on)(connection, known, left)  #537 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(go_on, None, lambda: {"Connection": lambda: Connection, "str": lambda: str, "_coconut": lambda: _coconut, "T": lambda: T, "IO": lambda: IO})  #513 (line in Coconut source)


    return _coconut_tail_call_of(runClientWith)(  #539 (line in Coconut source)
        host, int(port), "/websocket/", defaultConnectionOptions, [],  #540 (line in Coconut source)
        lambda connection: go_on(connection, "", answers))  #541 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(talk)  #509 (line in Coconut source)


def in_page(  #545 (line in Coconut source)
    monkeypatch: pytest.MonkeyPatch,  #546 (line in Coconut source)
    program: Program[T.Any],  #547 (line in Coconut source)
    answers: _coconut.typing.Sequence[T.Any]) -> _coconut.typing.Sequence[T.Any]:  #548 (line in Coconut source)
    """What a page is sent while it shows a program."""  #550 (line in Coconut source)
    consume((monkeypatch.delenv(name, raising=False) for name in ("PORT", "ADDR")))  #551 (line in Coconut source)
    sent: T.List[str] = []  #552 (line in Coconut source)

    @_coconut_tco  #554 (line in Coconut source)
    def open_page(url: str) -> IO[T.Any]:  #554 (line in Coconut source)
        return _coconut_tail_call_of(IO)(  #555 (line in Coconut source)
            _threading.Thread(  #556 (line in Coconut source)
                target=lambda: unIO(talk(url, answers, sent)), daemon=True  #557 (line in Coconut source)
            ).start)  #558 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(open_page, None, lambda: {"str": lambda: str, "IO": lambda: IO, "T": lambda: T})  #554 (line in Coconut source)


    showing = showProgramWith(  #561 (line in Coconut source)
        open_page, InWindow("100% \"gloss\"", (30, 20)), white, program)  #562 (line in Coconut source)
    assert unIO(timeout(60000000, showing)) == Just(())  #564 (line in Coconut source)
    return sent  #565 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(in_page)  #545 (line in Coconut source)


escaped = ["key", "key", "Escape", True, False, False, False, 0, 0]  #568 (line in Coconut source)


def test_pages(monkeypatch: pytest.MonkeyPatch) -> None:  #571 (line in Coconut source)
    sent = in_page(  #572 (line in Coconut source)
        monkeypatch,  #573 (line in Coconut source)
        Program((), lambda _, _unit: IO.__pure__(pictures([squares, text("hi")]))), [  #574 (line in Coconut source)
            ["resize", 30, 20],  #576 (line in Coconut source)
            ["key", "wheel", 1, True, False, False, False, 0, 0],  #577 (line in Coconut source)
            escaped])  #578 (line in Coconut source)
    opening = next((x for x in sent if x.startswith("(function (title")))  #581 (line in Coconut source)
    assert '("100% \\"gloss\\"", [30,20], [0,0], false, "rgba(255, 255, 255, 1)"' in opening, TYPE_CHECKING or _coconut_assert_msg('\'("100% \\\\"gloss\\\\"", [30,20], [0,0], false, "rgba(255, 255, 255, 1)"\' in opening', 'opening', opening)  #582 (line in Coconut source)
    assert "translate(-50%, -50%)" in opening, TYPE_CHECKING or _coconut_assert_msg('"translate(-50%, -50%)" in opening', 'opening', opening)  #585 (line in Coconut source)
    pictures_ = [x for x in sent if x.startswith("gloss.show")]  #586 (line in Coconut source)
    # a bitmap is sent only once
    assert [x.count("data:image/png;base64,") for x in pictures_] == [1, 0, 0]  #588 (line in Coconut source)
    assert "0.85" in pictures_[2] and "0.85" not in pictures_[1]  #589 (line in Coconut source)
    assert sent[-1].startswith("gloss.end")  #590 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_pages)  #571 (line in Coconut source)


def test_closed_pages(monkeypatch: pytest.MonkeyPatch) -> None:  #593 (line in Coconut source)
    # the page goes away, and doesn't come back
    sent = in_page(  #595 (line in Coconut source)
        monkeypatch,  #596 (line in Coconut source)
        Program((), lambda time, _: IO.__pure__(circle(time)), isMoving=True),  #597 (line in Coconut source)
        [["motion", 0, 0],])  #598 (line in Coconut source)
    assert len([x for x in sent if x.startswith("gloss.show")]) == 2  #600 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_closed_pages)  #593 (line in Coconut source)


def test_failing_pages(monkeypatch: pytest.MonkeyPatch) -> None:  #603 (line in Coconut source)
    @_coconut_tco  #604 (line in Coconut source)
    def draw(time: float, n: int) -> IO[Picture]:  #604 (line in Coconut source)
        return _coconut_tail_call_of(IO.__pure__)(blank if n == 0 else error("it's gone wrong"))  #605 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(draw, None, lambda: {"float": lambda: float, "int": lambda: int, "IO": lambda: IO, "Picture": lambda: Picture})  #604 (line in Coconut source)


    program = Program(0, draw, handle=Just(lambda _, n: IO.__pure__(n + 1)))  #607 (line in Coconut source)
    found = raised(lambda: in_page(monkeypatch, program, [["motion", 0, 0],]))  #608 (line in Coconut source)
    assert (isinstance)(found, ErrorCall) and "it's gone wrong" in str(found)  #609 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_failing_pages)  #603 (line in Coconut source)


def test_data_url() -> None:  #612 (line in Coconut source)
    from prelude.Graphics.Gloss.Data.Bitmap import imageOfBitmapData  #613 (line in Coconut source)
    from prelude.Graphics.Gloss.Internals.Page import dataURL  #614 (line in Coconut source)
    import base64 as _base64  #615 (line in Coconut source)

    bitmap = T.cast(T.Any, squares).bitmap  #617 (line in Coconut source)
    assert dataURL(bitmap) == "data:image/png;base64," + _base64.b64encode(  #618 (line in Coconut source)
        encodePng(imageOfBitmapData(bitmap))  #619 (line in Coconut source)
        ).decode()  #620 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_data_url)  #612 (line in Coconut source)
