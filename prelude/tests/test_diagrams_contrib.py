#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x87f61999

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../prelude-source/tests/test_diagrams_contrib.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Tests of diagrams-contrib, force-layout, and circle-packing: layouts, fractals,
METAFONT's curves, tilings, and paths that are cut and joined.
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



import math  #6 (line in Coconut source)
if TYPE_CHECKING:  #7 (line in Coconut source)
    import typing as T  #7 (line in Coconut source)
else:  #7 (line in Coconut source)
    try:  #7 (line in Coconut source)
        T = _coconut.typing  #7 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #7 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #7 (line in Coconut source)

import pytest  #9 (line in Coconut source)

from prelude.base.classes import pure  #11 (line in Coconut source)
from prelude.base.classes import seqM  #11 (line in Coconut source)
from prelude.base.do_notation import do  #12 (line in Coconut source)
from prelude.base.types import fst  #13 (line in Coconut source)
from prelude.base.types import Just  #13 (line in Coconut source)
from prelude.base.types import Left  #13 (line in Coconut source)
from prelude.base.types import Nothing  #13 (line in Coconut source)
from prelude.base.types import Right  #13 (line in Coconut source)
from prelude.base.types import Unit  #13 (line in Coconut source)
from prelude.Control.Monad import replicateM_  #14 (line in Coconut source)
from prelude.Control.Monad.Trans.Random import evalRandIO  #15 (line in Coconut source)
from prelude.base.io import unIO  #16 (line in Coconut source)
from prelude.Data.Colour import black  #17 (line in Coconut source)
from prelude.Data.Colour import over  #17 (line in Coconut source)
from prelude.Data.Colour.SRGB import sRGB24read  #18 (line in Coconut source)
from prelude.Data.Colour.SRGB import sRGB24show  #18 (line in Coconut source)
from prelude.Data.Maybe import fromJust  #19 (line in Coconut source)
from prelude.Data.Tree import Node  #20 (line in Coconut source)
from prelude.Diagrams.Angle import Angle  #21 (line in Coconut source)
from prelude.Diagrams.Anchors import addAnchor  #22 (line in Coconut source)
from prelude.Diagrams.Anchors import AnchorL  #22 (line in Coconut source)
from prelude.Diagrams.Anchors import AnchorT  #22 (line in Coconut source)
from prelude.Diagrams.Anchors import alignAnchor  #22 (line in Coconut source)
from prelude.Diagrams.Anchors import anchorMany  #22 (line in Coconut source)
from prelude.Diagrams.Anchors import anchorMany_  #22 (line in Coconut source)
from prelude.Diagrams.Anchors import deleteAnchor  #22 (line in Coconut source)
from prelude.Diagrams.Anchors import getAnchorOffset  #22 (line in Coconut source)
from prelude.Diagrams.Anchors import hasAnchor  #22 (line in Coconut source)
from prelude.Diagrams.Anchors import noAnchors  #22 (line in Coconut source)
from prelude.Diagrams.Anchors import rotateAnchors  #22 (line in Coconut source)
from prelude.Diagrams.Anchors import rotatePosAnchors  #22 (line in Coconut source)
from prelude.Diagrams.Anchors import unanchor  #22 (line in Coconut source)
from prelude.Diagrams.Anchors import withAnchors  #22 (line in Coconut source)
from prelude.Diagrams.Color.HSV import hsvBlend  #38 (line in Coconut source)
from prelude.Diagrams.Color.XKCD import cloudyBlue  #39 (line in Coconut source)
from prelude.Diagrams.Color.XKCD import robin_sEggBlue  #39 (line in Coconut source)
from prelude.Diagrams.Color.XKCD import xkcdColorMap  #39 (line in Coconut source)
from prelude.Diagrams.Layout.Wrap import wrapDiagram  #40 (line in Coconut source)
from prelude.Diagrams.Layout.Wrap import wrapInside  #40 (line in Coconut source)
from prelude.Diagrams.Layout.Wrap import wrapOutside  #40 (line in Coconut source)
from prelude.Diagrams.Prelude import alignTL  #41 (line in Coconut source)
from prelude.Diagrams.Prelude import atop  #41 (line in Coconut source)
from prelude.Diagrams.Prelude import CatOpts  #41 (line in Coconut source)
from prelude.Diagrams.Prelude import circle  #41 (line in Coconut source)
from prelude.Diagrams.Prelude import direction  #41 (line in Coconut source)
from prelude.Diagrams.Prelude import fromOffsets  #41 (line in Coconut source)
from prelude.Diagrams.Prelude import hcat_  #41 (line in Coconut source)
from prelude.Diagrams.Prelude import height  #41 (line in Coconut source)
from prelude.Diagrams.Prelude import pathTrails  #41 (line in Coconut source)
from prelude.Diagrams.Prelude import Point  #41 (line in Coconut source)
from prelude.Diagrams.Prelude import QDiagram  #41 (line in Coconut source)
from prelude.Diagrams.Prelude import regPoly  #41 (line in Coconut source)
from prelude.Diagrams.Prelude import square  #41 (line in Coconut source)
from prelude.Diagrams.Prelude import star  #41 (line in Coconut source)
from prelude.Diagrams.Prelude import StarSkip  #41 (line in Coconut source)
from prelude.Diagrams.Prelude import stroke  #41 (line in Coconut source)
from prelude.Diagrams.Prelude import toPath  #41 (line in Coconut source)
from prelude.Diagrams.Prelude import toPoints  #41 (line in Coconut source)
from prelude.Diagrams.Prelude import toTrail  #41 (line in Coconut source)
from prelude.Diagrams.Prelude import trailVertices  #41 (line in Coconut source)
from prelude.Diagrams.Prelude import translate  #41 (line in Coconut source)
from prelude.Diagrams.Prelude import translateX  #41 (line in Coconut source)
from prelude.Diagrams.Prelude import triangle  #41 (line in Coconut source)
from prelude.Diagrams.Prelude import unitX  #41 (line in Coconut source)
from prelude.Diagrams.Prelude import unitY  #41 (line in Coconut source)
from prelude.Diagrams.Prelude import unit_Y  #41 (line in Coconut source)
from prelude.Diagrams.Prelude import width  #41 (line in Coconut source)
from prelude.Diagrams.Prelude import _coconut_op_U7e_U7e  #41 (line in Coconut source)
from prelude.Diagrams.Trail import fixTrail  #71 (line in Coconut source)
from prelude.Diagrams.TwoD.Apollonian import apollonian  #72 (line in Coconut source)
from prelude.Diagrams.TwoD.Apollonian import apollonianGasket  #72 (line in Coconut source)
from prelude.Diagrams.TwoD.Apollonian import apollonianTrees  #72 (line in Coconut source)
from prelude.Diagrams.TwoD.Apollonian import center  #72 (line in Coconut source)
from prelude.Diagrams.TwoD.Apollonian import descartes  #72 (line in Coconut source)
from prelude.Diagrams.TwoD.Apollonian import initialConfig  #72 (line in Coconut source)
from prelude.Diagrams.TwoD.Apollonian import kissingSets  #72 (line in Coconut source)
from prelude.Diagrams.TwoD.Apollonian import mkCircle  #72 (line in Coconut source)
from prelude.Diagrams.TwoD.Apollonian import radius  #72 (line in Coconut source)
from prelude.Diagrams.TwoD.Factorization import factorDiagram  #83 (line in Coconut source)
from prelude.Diagrams.TwoD.Factorization import factors  #83 (line in Coconut source)
from prelude.Diagrams.TwoD.Factorization import fdGridList  #83 (line in Coconut source)
from prelude.Diagrams.TwoD.Grid import gridLine  #84 (line in Coconut source)
from prelude.Diagrams.TwoD.Grid import gridWithHalves  #84 (line in Coconut source)
from prelude.Diagrams.TwoD.Grid import placeDiagramOnGrid  #84 (line in Coconut source)
from prelude.Diagrams.TwoD.Layout.CirclePacking import circleRadius  #85 (line in Coconut source)
from prelude.Diagrams.TwoD.Layout.CirclePacking import renderCirclePacking  #85 (line in Coconut source)
from prelude.Diagrams.TwoD.Layout.Constrained import along  #86 (line in Coconut source)
from prelude.Diagrams.TwoD.Layout.Constrained import centerOf  #86 (line in Coconut source)
from prelude.Diagrams.TwoD.Layout.Constrained import Constrained  #86 (line in Coconut source)
from prelude.Diagrams.TwoD.Layout.Constrained import constrainWith  #86 (line in Coconut source)
from prelude.Diagrams.TwoD.Layout.Constrained import layout  #86 (line in Coconut source)
from prelude.Diagrams.TwoD.Layout.Constrained import newDia  #86 (line in Coconut source)
from prelude.Diagrams.TwoD.Layout.Constrained import newDias  #86 (line in Coconut source)
from prelude.Diagrams.TwoD.Layout.Constrained import newPointOn  #86 (line in Coconut source)
from prelude.Diagrams.TwoD.Layout.Constrained import newScalableDia  #86 (line in Coconut source)
from prelude.Diagrams.TwoD.Layout.Constrained import runLayout  #86 (line in Coconut source)
from prelude.Diagrams.TwoD.Layout.Constrained import sameX  #86 (line in Coconut source)
from prelude.Diagrams.TwoD.Layout.Constrained import sameY  #86 (line in Coconut source)
from prelude.Diagrams.TwoD.Layout.Constrained import scaleOf  #86 (line in Coconut source)
from prelude.Diagrams.TwoD.Layout.Constrained import xOf  #86 (line in Coconut source)
from prelude.Diagrams.TwoD.Layout.Constrained import yOf  #86 (line in Coconut source)
from prelude.Diagrams.TwoD.Layout.Constrained import _coconut_op_U3d_U3d_U3d_U3d  #86 (line in Coconut source)
from prelude.Diagrams.TwoD.Layout.Constrained import _coconut_op_U3d_U2e_U3d  #86 (line in Coconut source)
from prelude.Diagrams.TwoD.Layout.Grid import gridCat  #105 (line in Coconut source)
from prelude.Diagrams.TwoD.Layout.Grid import gridCat_  #105 (line in Coconut source)
from prelude.Diagrams.TwoD.Layout.Grid import gridSnake_  #105 (line in Coconut source)
from prelude.Diagrams.TwoD.Layout.Grid import gridWith  #105 (line in Coconut source)
from prelude.Diagrams.TwoD.Layout.Tree import BNode  #106 (line in Coconut source)
from prelude.Diagrams.TwoD.Layout.Tree import Empty  #106 (line in Coconut source)
from prelude.Diagrams.TwoD.Layout.Tree import forceLayoutTree  #106 (line in Coconut source)
from prelude.Diagrams.TwoD.Layout.Tree import leaf  #106 (line in Coconut source)
from prelude.Diagrams.TwoD.Layout.Tree import radialLayout  #106 (line in Coconut source)
from prelude.Diagrams.TwoD.Layout.Tree import renderTree  #106 (line in Coconut source)
from prelude.Diagrams.TwoD.Layout.Tree import SLOpts  #106 (line in Coconut source)
from prelude.Diagrams.TwoD.Layout.Tree import symmLayout  #106 (line in Coconut source)
from prelude.Diagrams.TwoD.Layout.Tree import symmLayout_  #106 (line in Coconut source)
from prelude.Diagrams.TwoD.Layout.Tree import symmLayoutBin  #106 (line in Coconut source)
from prelude.Diagrams.TwoD.Layout.Tree import uniqueXLayout  #106 (line in Coconut source)
from prelude.Diagrams.TwoD.Path import EvenOdd  #119 (line in Coconut source)
from prelude.Diagrams.TwoD.Path import isInsideWinding  #119 (line in Coconut source)
from prelude.Diagrams.TwoD.Path import Winding  #119 (line in Coconut source)
from prelude.Diagrams.TwoD.Path.Boolean import difference  #120 (line in Coconut source)
from prelude.Diagrams.TwoD.Path.Boolean import exclusion  #120 (line in Coconut source)
from prelude.Diagrams.TwoD.Path.Boolean import intersection  #120 (line in Coconut source)
from prelude.Diagrams.TwoD.Path.Boolean import union  #120 (line in Coconut source)
from prelude.Diagrams.TwoD.Path.Boolean import union_  #120 (line in Coconut source)
from prelude.Diagrams.TwoD.Path.Calligraphic import calligraphic  #127 (line in Coconut source)
from prelude.Diagrams.TwoD.Path.Follow import follow  #128 (line in Coconut source)
from prelude.Diagrams.TwoD.Path.Follow import unfollow  #128 (line in Coconut source)
from prelude.Diagrams.TwoD.Path.IntersectionExtras import cutBy  #129 (line in Coconut source)
from prelude.Diagrams.TwoD.Path.IntersectionExtras import explodeBoth  #129 (line in Coconut source)
from prelude.Diagrams.TwoD.Path.IntersectionExtras import explodeIntersections  #129 (line in Coconut source)
from prelude.Diagrams.TwoD.Path.IntersectionExtras import explodeSegments  #129 (line in Coconut source)
from prelude.Diagrams.TwoD.Path.IntersectionExtras import intersectParams  #129 (line in Coconut source)
from prelude.Diagrams.TwoD.Path.IntersectionExtras import onSections  #129 (line in Coconut source)
from prelude.Diagrams.TwoD.Path.IteratedSubset import averageLine  #137 (line in Coconut source)
from prelude.Diagrams.TwoD.Path.IteratedSubset import bevelLine  #137 (line in Coconut source)
from prelude.Diagrams.TwoD.Path.IteratedSubset import dragonGen  #137 (line in Coconut source)
from prelude.Diagrams.TwoD.Path.IteratedSubset import drawITCScaled  #137 (line in Coconut source)
from prelude.Diagrams.TwoD.Path.IteratedSubset import iterGenerator  #137 (line in Coconut source)
from prelude.Diagrams.TwoD.Path.IteratedSubset import iterTrail  #137 (line in Coconut source)
from prelude.Diagrams.TwoD.Path.IteratedSubset import koch  #137 (line in Coconut source)
from prelude.Diagrams.TwoD.Path.IteratedSubset import levy  #137 (line in Coconut source)
from prelude.Diagrams.TwoD.Path.IteratedSubset import randITC  #137 (line in Coconut source)
from prelude.Diagrams.TwoD.Path.IteratedSubset import refineSegment  #137 (line in Coconut source)
from prelude.Diagrams.TwoD.Path.IteratedSubset import showGenerator  #137 (line in Coconut source)
from prelude.Diagrams.TwoD.Path.IteratedSubset import snowflake  #137 (line in Coconut source)
from prelude.Diagrams.TwoD.Path.LSystem import dragon  #151 (line in Coconut source)
from prelude.Diagrams.TwoD.Path.LSystem import getTurtlePath  #151 (line in Coconut source)
from prelude.Diagrams.TwoD.Path.LSystem import hexGosper  #151 (line in Coconut source)
from prelude.Diagrams.TwoD.Path.LSystem import lSystemPath  #151 (line in Coconut source)
from prelude.Diagrams.TwoD.Path.LSystem import rule  #151 (line in Coconut source)
from prelude.Diagrams.TwoD.Path.LSystem import symbols  #151 (line in Coconut source)
from prelude.Diagrams.TwoD.Path.LSystem import tree1  #151 (line in Coconut source)
from prelude.Diagrams.TwoD.Path.Metafont import arriving  #160 (line in Coconut source)
from prelude.Diagrams.TwoD.Path.Metafont import controls  #160 (line in Coconut source)
from prelude.Diagrams.TwoD.Path.Metafont import cyclePath  #160 (line in Coconut source)
from prelude.Diagrams.TwoD.Path.Metafont import flex  #160 (line in Coconut source)
from prelude.Diagrams.TwoD.Path.Metafont import fromString  #160 (line in Coconut source)
from prelude.Diagrams.TwoD.Path.Metafont import fromStrings  #160 (line in Coconut source)
from prelude.Diagrams.TwoD.Path.Metafont import leaving  #160 (line in Coconut source)
from prelude.Diagrams.TwoD.Path.Metafont import metafont  #160 (line in Coconut source)
from prelude.Diagrams.TwoD.Path.Metafont import tension  #160 (line in Coconut source)
from prelude.Diagrams.TwoD.Path.Metafont import _coconut_op_U2d_U2e  #160 (line in Coconut source)
from prelude.Diagrams.TwoD.Path.Metafont import _coconut_op_U2e_U2d  #160 (line in Coconut source)
from prelude.Diagrams.TwoD.Path.Metafont import _coconut_op_U2e_U2d_U2d_U2e  #160 (line in Coconut source)
from prelude.Diagrams.TwoD.Path.Turtle import backward  #174 (line in Coconut source)
from prelude.Diagrams.TwoD.Path.Turtle import closeCurrent  #174 (line in Coconut source)
from prelude.Diagrams.TwoD.Path.Turtle import drawTurtle  #174 (line in Coconut source)
from prelude.Diagrams.TwoD.Path.Turtle import forward  #174 (line in Coconut source)
from prelude.Diagrams.TwoD.Path.Turtle import left  #174 (line in Coconut source)
from prelude.Diagrams.TwoD.Path.Turtle import penDown  #174 (line in Coconut source)
from prelude.Diagrams.TwoD.Path.Turtle import penHop  #174 (line in Coconut source)
from prelude.Diagrams.TwoD.Path.Turtle import penUp  #174 (line in Coconut source)
from prelude.Diagrams.TwoD.Path.Turtle import pos  #174 (line in Coconut source)
from prelude.Diagrams.TwoD.Path.Turtle import right  #174 (line in Coconut source)
from prelude.Diagrams.TwoD.Path.Turtle import setHeading  #174 (line in Coconut source)
from prelude.Diagrams.TwoD.Path.Turtle import setPos  #174 (line in Coconut source)
from prelude.Diagrams.TwoD.Path.Turtle import sketchTurtle  #174 (line in Coconut source)
from prelude.Diagrams.TwoD.Path.Turtle import towards  #174 (line in Coconut source)
from prelude.Diagrams.TwoD.Path.Turtle import Turtle  #174 (line in Coconut source)
from prelude.Diagrams.TwoD.Sunburst import sunburst  #191 (line in Coconut source)
from prelude.Diagrams.TwoD.Tilings import drawTiling  #192 (line in Coconut source)
from prelude.Diagrams.TwoD.Tilings import generateTiling  #192 (line in Coconut source)
from prelude.Diagrams.TwoD.Tilings import polyCos  #192 (line in Coconut source)
from prelude.Diagrams.TwoD.Tilings import polySin  #192 (line in Coconut source)
from prelude.Diagrams.TwoD.Tilings import polySides  #192 (line in Coconut source)
from prelude.Diagrams.TwoD.Tilings import Q236  #192 (line in Coconut source)
from prelude.Diagrams.TwoD.Tilings import rt2  #192 (line in Coconut source)
from prelude.Diagrams.TwoD.Tilings import rt3  #192 (line in Coconut source)
from prelude.Diagrams.TwoD.Tilings import rt6  #192 (line in Coconut source)
from prelude.Diagrams.TwoD.Tilings import t3  #192 (line in Coconut source)
from prelude.Diagrams.TwoD.Tilings import t31212  #192 (line in Coconut source)
from prelude.Diagrams.TwoD.Tilings import t33336L  #192 (line in Coconut source)
from prelude.Diagrams.TwoD.Tilings import t33336R  #192 (line in Coconut source)
from prelude.Diagrams.TwoD.Tilings import t33344  #192 (line in Coconut source)
from prelude.Diagrams.TwoD.Tilings import t33434  #192 (line in Coconut source)
from prelude.Diagrams.TwoD.Tilings import t3464  #192 (line in Coconut source)
from prelude.Diagrams.TwoD.Tilings import t3636  #192 (line in Coconut source)
from prelude.Diagrams.TwoD.Tilings import t4  #192 (line in Coconut source)
from prelude.Diagrams.TwoD.Tilings import t4612  #192 (line in Coconut source)
from prelude.Diagrams.TwoD.Tilings import t488  #192 (line in Coconut source)
from prelude.Diagrams.TwoD.Tilings import t6  #192 (line in Coconut source)
from prelude.Diagrams.TwoD.Tilings import toFloating  #192 (line in Coconut source)
from prelude.Diagrams.TwoD.Tilings import Triangle  #192 (line in Coconut source)
from prelude.Linear.Affine import P  #217 (line in Coconut source)
from prelude.Linear.V2 import V2  #218 (line in Coconut source)
from prelude.Optimisation.CirclePacking import packCircles  #219 (line in Coconut source)
from prelude.Physics.ForceLayout import coulombForce  #220 (line in Coconut source)
from prelude.Physics.ForceLayout import Ensemble  #220 (line in Coconut source)
from prelude.Physics.ForceLayout import FLOpts  #220 (line in Coconut source)
from prelude.Physics.ForceLayout import forceLayout  #220 (line in Coconut source)
from prelude.Physics.ForceLayout import hookeForce  #220 (line in Coconut source)
from prelude.Physics.ForceLayout import initParticle  #220 (line in Coconut source)
from prelude.Physics.ForceLayout import kineticEnergy  #220 (line in Coconut source)
from prelude.Physics.ForceLayout import simulate  #220 (line in Coconut source)
from prelude import _coconut_op_U3c_U3e  #230 (line in Coconut source)


@_coconut_tco  #233 (line in Coconut source)
def p(x: float, y: float) -> Point:  #233 (line in Coconut source)
    return _coconut_tail_call_of(P)(V2(x, y))  #233 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(p)  #233 (line in Coconut source)


def near(v: T.Any, *to: float, eps: float=1e-6) -> bool:  #236 (line in Coconut source)
    return all((abs(a - b) < eps for a, b in zip(getattr(v, "unP", v), to)))  #237 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(near)  #236 (line in Coconut source)


def places(t: T.Any) -> T.List[(_coconut.typing.Tuple[T.Any, float, float])]:  #240 (line in Coconut source)
    """Each node's label and place, rounded."""  #241 (line in Coconut source)
    return [  #242 (line in Coconut source)
        (x, round(q.unP.x, 6) + 0.0, round(q.unP.y, 6) + 0.0)  #243 (line in Coconut source)
        for x, q in _labels(t)]  #244 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(places)  #240 (line in Coconut source)


def _labels(t: T.Any) -> T.List[T.Any]:  #248 (line in Coconut source)
    return [t.rootLabel, *(x for s in t.subForest for x in _labels(s))]  #249 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_labels)  #248 (line in Coconut source)


def size(d: QDiagram) -> (_coconut.typing.Tuple[float, float]):  #252 (line in Coconut source)
    return (round(width(d), 4), round(height(d), 4))  #252 (line in Coconut source)


# layouts:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(size)  #252 (line in Coconut source)


_tree = Node("a", [Node("b", [Node("c", []), Node("d", [])]), Node("e", [])])  #258 (line in Coconut source)


def test_trees() -> None:  #261 (line in Coconut source)
    assert places(symmLayout(_tree)) == [  #262 (line in Coconut source)
        ("a", 0, 0),  #263 (line in Coconut source)
        ("b", -0.5, -1),  #264 (line in Coconut source)
        ("c", -1, -2),  #265 (line in Coconut source)
        ("d", 0, -2),  #266 (line in Coconut source)
        ("e", 0.5, -1)]  #267 (line in Coconut source)
    assert places(symmLayout_(SLOpts(slHSep=2, slVSep=3), _tree))[1] == ("b", -1, -3)  #269 (line in Coconut source)
    binary = BNode(1, BNode(2, Empty(), leaf(3)), leaf(4))  #270 (line in Coconut source)
    lone = places(fromJust(symmLayoutBin(binary)))  #271 (line in Coconut source)
    assert [y for _, _, y in lone] == [0, -1, -2, -1] and lone[2][1] > lone[1][1]  #272 (line in Coconut source)
    assert symmLayoutBin(Empty()) == Nothing() == uniqueXLayout(1, 1, Empty())  #273 (line in Coconut source)
    assert places(fromJust(uniqueXLayout(2, 1, binary))) == [  #274 (line in Coconut source)
        (1, 4, 0),  #275 (line in Coconut source)
        (2, 0, -1),  #276 (line in Coconut source)
        (3, 2, -2),  #277 (line in Coconut source)
        (4, 6, -1)]  #278 (line in Coconut source)
    around = places(radialLayout(_tree))  #280 (line in Coconut source)
    assert around[0] == ("a", 0, 0)  #281 (line in Coconut source)
    assert [round(math.hypot(x, y), 4) for _, x, y in around] == [0, 0.5, 1, 1, 0.5]  #282 (line in Coconut source)
    moved = places(forceLayoutTree(symmLayout(_tree)))  #283 (line in Coconut source)
    assert [(x, y) for x, _, y in moved] == [  #284 (line in Coconut source)
        ("a", 0),  #285 (line in Coconut source)
        ("b", -1),  #286 (line in Coconut source)
        ("c", -2),  #287 (line in Coconut source)
        ("d", -2),  #288 (line in Coconut source)
        ("e", -1)]  #289 (line in Coconut source)
    assert moved[2][1] < moved[1][1] < moved[3][1]  #291 (line in Coconut source)
    d = renderTree(lambda _: circle(0.3), (_coconut_op_U7e_U7e), symmLayout(_tree))  #292 (line in Coconut source)
    assert size(d) == (2.1, 2.6)  #293 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_trees)  #261 (line in Coconut source)


def test_grids() -> None:  #296 (line in Coconut source)
    assert size(gridCat([circle(1),] * 5)) == (4, 6)  #297 (line in Coconut source)
    assert size(gridCat_(5, [circle(1),] * 5)) == (10, 2)  #298 (line in Coconut source)
    assert size(gridSnake_(2, [square(1), square(3)])) == (6, 3)  #299 (line in Coconut source)
    assert size(gridWith(lambda x, y: square(1), (3, 2))) == (3, 2)  #300 (line in Coconut source)
    grid = gridWithHalves(4, 2)  #301 (line in Coconut source)
    assert size(gridLine((1, 1), (3, 3), grid)) == size(grid)  #302 (line in Coconut source)
    assert width(placeDiagramOnGrid(circle(0.001), [(1, 1),], grid)) >= width(grid)  #303 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_grids)  #296 (line in Coconut source)


def test_packing() -> None:  #306 (line in Coconut source)
    packed = packCircles(float, [1, 2, 3, 1.5, 0.5, 2.5])  #307 (line in Coconut source)
    assert sorted(map(fst, packed)) == [0.5, 1, 1.5, 2, 2.5, 3]  #308 (line in Coconut source)
    gaps = [  #309 (line in Coconut source)
        math.dist(a, b) - r - s  #310 (line in Coconut source)
        for i, (r, a) in enumerate(packed)  #311 (line in Coconut source)
        for s, b in packed[:i]]  #312 (line in Coconut source)
    assert min(gaps) > -1e-9 and sum((abs(x) < 1e-9 for x in gaps)) >= 5  #314 (line in Coconut source)
    assert packCircles(float, []) == []  #315 (line in Coconut source)
    d = renderCirclePacking(circleRadius, [circle(r) for r in (1, 2, 3)])  #316 (line in Coconut source)
    assert width(d) < 12  #317 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_packing)  #306 (line in Coconut source)


def test_force_layout() -> None:  #320 (line in Coconut source)
    e = Ensemble(  #321 (line in Coconut source)
        [([(1, 2),], _coconut_partial(hookeForce, 0.05, 4)), ([(1, 2),], _coconut_partial(coulombForce, 0.001))],  #322 (line in Coconut source)
        {1: initParticle(p(0, 0)), 2: initParticle(p(1, 0))})  #323 (line in Coconut source)
    done = forceLayout(FLOpts(energyLimit=Just(0.0001)), e)  #325 (line in Coconut source)
    a, b = done.particles[1].pos.unP, done.particles[2].pos.unP  #326 (line in Coconut source)
    assert abs(b.x - a.x - 4) < 0.3 and a.y == b.y == 0  #327 (line in Coconut source)
    steps = list(simulate(FLOpts(), e))  #328 (line in Coconut source)
    assert kineticEnergy(steps[-1]) < 0.1 and len(steps) > 3  #329 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_force_layout)  #320 (line in Coconut source)


def test_wrap() -> None:  #332 (line in Coconut source)
    placed, rest = wrapInside(  #333 (line in Coconut source)
        lambda q: 0 <= q.unP.x <= 3 and -3 <= q.unP.y <= 0,  #334 (line in Coconut source)
        [unitX, unit_Y],  #335 (line in Coconut source)
        p(0, 0),  #336 (line in Coconut source)
        [(alignTL)(square(1)),] * 12)  #337 (line in Coconut source)
    assert (len(placed), len(rest)) == (9, 3)  #339 (line in Coconut source)
    d = wrapDiagram((placed, rest))  #340 (line in Coconut source)
    assert width(d) <= 3.001 and height(d) <= 3.001  #341 (line in Coconut source)
    others, none_left = wrapOutside(  #342 (line in Coconut source)
        lambda q: abs(q.unP.x) < 1, [unitX,], p(-2, 0), [square(0.5),] * 3)  #343 (line in Coconut source)
    assert len(others) == 3 and not none_left  #345 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_wrap)  #332 (line in Coconut source)


@do  #348 (line in Coconut source)
@_coconut_lazy_annotated  #349 (line in Coconut source)
async def _picture() -> Constrained[T.Any]:  #349 (line in Coconut source)
    c, s = await newDias([circle(1), square(1)])  #350 (line in Coconut source)
    big = await newScalableDia(square(2))  #351 (line in Coconut source)
    await constrainWith(_coconut_partial(hcat_, CatOpts(sep=0.5)), [c, s])  #352 (line in Coconut source)
    t = await newDia(circle(0.5))  #353 (line in Coconut source)
    await sameX(s, t)  #354 (line in Coconut source)
    await ((_coconut_op_U3d_U3d_U3d_U3d)(yOf(t), yOf(s) + 2))  #355 (line in Coconut source)
    await ((_coconut_op_U3d_U3d_U3d_U3d)(scaleOf(big), 3))  #356 (line in Coconut source)
    corner = await newPointOn(big, lambda _: p(1, 1))  #357 (line in Coconut source)
    await ((_coconut_op_U3d_U2e_U3d)(corner, centerOf(c)))  #358 (line in Coconut source)
    return pure((c, s, big))  #359 (line in Coconut source)



def test_constrained() -> None:  #362 (line in Coconut source)
    _, d = runLayout(_picture())  #363 (line in Coconut source)
    # the circle is at the big square's corner, with the small one beside it, and a circle above that
    assert size(d) == (6 + 1 + 0.5 + 1, 8.5)  #365 (line in Coconut source)
    assert size(layout(newDia(circle(1)))) == (2, 2)  #366 (line in Coconut source)

    @do  #368 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"Constrained": lambda: not TYPE_CHECKING and Constrained, "Unit": lambda: not TYPE_CHECKING and Unit})  #369 (line in Coconut source)
    async def wrong() -> Constrained[Unit]:  #369 (line in Coconut source)
        a = await newDia(circle(1))  #370 (line in Coconut source)
        await ((_coconut_op_U3d_U3d_U3d_U3d)(xOf(a), 1))  #371 (line in Coconut source)
        return (_coconut_op_U3d_U3d_U3d_U3d)(xOf(a), 2)  #372 (line in Coconut source)


    with pytest.raises(Exception, match="overconstrained"):  #374 (line in Coconut source)
        layout(wrong())  #375 (line in Coconut source)

    @do  #377 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"Constrained": lambda: not TYPE_CHECKING and Constrained, "Unit": lambda: not TYPE_CHECKING and Unit})  #378 (line in Coconut source)
    async def in_line() -> Constrained[Unit]:  #378 (line in Coconut source)
        ds = await newDias([square(1),] * 3)  #379 (line in Coconut source)
        await along(direction(V2(1, 1)), list(map(centerOf, ds)))  #380 (line in Coconut source)
        await ((_coconut_op_U3d_U3d_U3d_U3d)(xOf(ds[1]), xOf(ds[0]) + 2))  #381 (line in Coconut source)
        await sameY(ds[0], ds[2])  #382 (line in Coconut source)
        return (_coconut_op_U3d_U3d_U3d_U3d)(xOf(ds[0]), 0)  #383 (line in Coconut source)


    assert size(layout(in_line())) == (3, 3)  #385 (line in Coconut source)


# pictures:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_constrained)  #362 (line in Coconut source)


def test_factorization() -> None:  #391 (line in Coconut source)
    assert factors(60) == [2, 2, 3, 5]  #392 (line in Coconut source)
    assert size(factorDiagram(1)) == (2, 2)  #393 (line in Coconut source)
    assert width(factorDiagram(12)) > 2  #394 (line in Coconut source)
    assert width(fdGridList(2)) > 0  #395 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_factorization)  #391 (line in Coconut source)


def test_sunburst_and_colors() -> None:  #398 (line in Coconut source)
    tree = Node((), [Node((), [Node((), []),] * 3),] * 4)  #399 (line in Coconut source)
    assert abs(width(sunburst(tree)) - height(sunburst(tree))) < 1e-6  #400 (line in Coconut source)
    assert len(xkcdColorMap) == 949  #401 (line in Coconut source)
    assert [sRGB24show((over)(c, black)) for c in (cloudyBlue, robin_sEggBlue)] == [  #402 (line in Coconut source)
        "#acc2d9", "#98eff9"]  #403 (line in Coconut source)
    red, lime = sRGB24read("#ff0000"), sRGB24read("#00ff00")  #405 (line in Coconut source)
    assert sRGB24show(hsvBlend(0, red, lime)) == "#ff0000"  #406 (line in Coconut source)
    assert sRGB24show(hsvBlend(0.5, red, lime)) == "#ffff00"  #407 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_sunburst_and_colors)  #398 (line in Coconut source)


def test_apollonian() -> None:  #410 (line in Coconut source)
    start = initialConfig(2, 2, 2)  #411 (line in Coconut source)
    a, b = start[0], start[1]  #412 (line in Coconut source)
    assert (  #413 (line in Coconut source)
        abs(abs(complex(*(center(a).unP - center(b).unP))) - radius(a) - radius(b))  #414 (line in Coconut source)
        < 1e-9)  #415 (line in Coconut source)
    assert sorted(descartes([2, 2, 2])) == pytest.approx([-0.9282032, 12.9282032])  #417 (line in Coconut source)
    small, all_ = apollonian(0.1, start), apollonian(0.02, start)  #418 (line in Coconut source)
    assert 4 < len(small) < len(all_)  #419 (line in Coconut source)
    assert min(map(radius, all_[4:])) >= 0.02  #420 (line in Coconut source)
    assert len(kissingSets(start)) == 4  #421 (line in Coconut source)
    assert [len(_labels(t)) for t in apollonianTrees(start, 2)] == [1 + 3 + 9,] * 4  #422 (line in Coconut source)
    assert (  #423 (line in Coconut source)
        abs(  #424 (line in Coconut source)
            width(apollonianGasket(0.1, 2, 2, 2))  #425 (line in Coconut source)
            - 2 * radius(mkCircle(-1 / 0.9282032, p(0, 0))))  #426 (line in Coconut source)
        < 1e-5)  #428 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_apollonian)  #410 (line in Coconut source)


_tilings = [  #432 (line in Coconut source)
    t3,  #433 (line in Coconut source)
    t4,  #434 (line in Coconut source)
    t6,  #435 (line in Coconut source)
    t4612,  #436 (line in Coconut source)
    t488,  #437 (line in Coconut source)
    t31212,  #438 (line in Coconut source)
    t3636,  #439 (line in Coconut source)
    t3464,  #440 (line in Coconut source)
    t33434,  #441 (line in Coconut source)
    t33344,  #442 (line in Coconut source)
    t33336L,  #443 (line in Coconut source)
    t33336R]  #444 (line in Coconut source)


@pytest.mark.parametrize("n", range(len(_tilings)))  #448 (line in Coconut source)
@_coconut_lazy_annotated  #449 (line in Coconut source)
def test_tilings(n: int) -> None:  #449 (line in Coconut source)
    """The angles around each corner are a whole turn, and polygons don't overlap."""  #450 (line in Coconut source)
    t = _tilings[n]  #451 (line in Coconut source)
    assert sum((180 - 360 / polySides(x) for x in t.curConfig)) == 360  #452 (line in Coconut source)
    origin, along_x = (  #453 (line in Coconut source)
        V2(Q236(0, 0, 0, 0), Q236(0, 0, 0, 0)), V2(Q236(1, 0, 0, 0), Q236(0, 0, 0, 0)))  #454 (line in Coconut source)
    polygons = generateTiling(  #456 (line in Coconut source)
        t,  #457 (line in Coconut source)
        origin,  #458 (line in Coconut source)
        along_x,  #459 (line in Coconut source)
        lambda v: toFloating(v.x)**2 + toFloating(v.y)**2 < 9,  #460 (line in Coconut source)
        const([]),  #461 (line in Coconut source)
        lambda x: [x,])  #462 (line in Coconut source)
    middles = [  #464 (line in Coconut source)
        complex(  #465 (line in Coconut source)
            sum((toFloating(v.x) for v in x.polygonVertices)),  #466 (line in Coconut source)
            sum((toFloating(v.y) for v in x.polygonVertices)))  #467 (line in Coconut source)
        / len(x.polygonVertices)  #469 (line in Coconut source)
        for x in polygons]  #470 (line in Coconut source)
    inner = [0.5 / math.tan(math.pi / len(x.polygonVertices)) for x in polygons]  #472 (line in Coconut source)
    assert len(polygons) > 6  #473 (line in Coconut source)
    assert all(  #474 (line in Coconut source)
        (abs(middles[i] - middles[k]) > inner[i] + inner[k] - 1e-9  #475 (line in Coconut source)
        for i in range(len(polygons))  #476 (line in Coconut source)
        for k in range(i)))  #477 (line in Coconut source)



def test_exact_numbers() -> None:  #481 (line in Coconut source)
    assert rt2 * rt3 == rt6 and rt2 * rt2 == Q236(2, 0, 0, 0)  #482 (line in Coconut source)
    x = Q236(1, 2, -1, 3)  #483 (line in Coconut source)
    assert (  #484 (line in Coconut source)
        x / x == Q236(1, 0, 0, 0) and abs(toFloating(1 / x) * toFloating(x) - 1) < 1e-12)  #485 (line in Coconut source)
    assert all(  #487 (line in Coconut source)
        (toFloating(polyCos(t) * polyCos(t) + polySin(t) * polySin(t)) == 1  #488 (line in Coconut source)
        for x in _tilings  #489 (line in Coconut source)
        for t in x.curConfig))  #490 (line in Coconut source)
    assert polySides(Triangle()) == 3  #492 (line in Coconut source)
    assert size(drawTiling(t4, 4, 3)) == (4, 3)  #493 (line in Coconut source)


# turtles and fractals:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_exact_numbers)  #481 (line in Coconut source)


def _run(m: T.Any) -> T.List[T.List[Point]]:  #499 (line in Coconut source)
    return [[q for q in toPoints(t)] for t in pathTrails(sketchTurtle(m))]  #500 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_run)  #499 (line in Coconut source)


@do  #504 (line in Coconut source)
@_coconut_lazy_annotated  #505 (line in Coconut source)
async def _square(n: float) -> Turtle[Unit]:  #505 (line in Coconut source)
    await replicateM_(3, (seqM)(forward(n), left(90)))  #506 (line in Coconut source)
    return closeCurrent  #507 (line in Coconut source)



@do  #510 (line in Coconut source)
@_coconut_lazy_annotated  #511 (line in Coconut source)
async def _wander() -> Turtle[T.Any]:  #511 (line in Coconut source)
    await forward(2)  #512 (line in Coconut source)
    await right(90)  #513 (line in Coconut source)
    await backward(1)  #514 (line in Coconut source)
    there = await pos  #515 (line in Coconut source)
    await penUp  #516 (line in Coconut source)
    await setPos(p(5, 5))  #517 (line in Coconut source)
    await penDown  #518 (line in Coconut source)
    await setHeading(180)  #519 (line in Coconut source)
    await forward(1)  #520 (line in Coconut source)
    await towards(p(4, 9))  #521 (line in Coconut source)
    return pure(there)  #522 (line in Coconut source)



def test_turtle() -> None:  #525 (line in Coconut source)
    (second, first) = pathTrails(sketchTurtle(_wander()))  #526 (line in Coconut source)
    assert near(trailVertices(first)[-1], 2, 1)  #527 (line in Coconut source)
    assert near(trailVertices(second)[0], 5, 5) and near(trailVertices(second)[-1], 4, 5)  #528 (line in Coconut source)
    square_path = sketchTurtle(_square(3))  #529 (line in Coconut source)
    assert isInsideWinding(square_path, p(1, 1)) and not isInsideWinding(  #530 (line in Coconut source)
        square_path, p(4, 1))  #531 (line in Coconut source)
    assert size(drawTurtle(_square(3))) == (3, 3)  #533 (line in Coconut source)
    hops = sketchTurtle((seqM)((seqM)(forward(1), penHop), forward(1)))  #534 (line in Coconut source)
    assert len(pathTrails(hops)) == 2  #535 (line in Coconut source)
    assert pathTrails(sketchTurtle((seqM)(penUp, forward(3)))) == []  #536 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_turtle)  #525 (line in Coconut source)


def test_l_systems() -> None:  #539 (line in Coconut source)
    assert size(stroke(getTurtlePath(dragon(1)))) != (0, 0)  #540 (line in Coconut source)
    curve = getTurtlePath(hexGosper(2))  #541 (line in Coconut source)
    assert len(fixTrail(pathTrails(curve)[0])) == 7**2  #542 (line in Coconut source)
    assert len(pathTrails(getTurtlePath(tree1(2)))) > 1  #543 (line in Coconut source)

    line = lSystemPath(2, Angle(math.pi / 2), symbols("F"), dict([rule("F", "F+F"),]))  #545 (line in Coconut source)
    assert len(pathTrails(line)) >= 1  #546 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_l_systems)  #539 (line in Coconut source)


def test_iterated() -> None:  #549 (line in Coconut source)
    assert [len(toTrail(t).segments) for t in _coconut_iter_getitem(iterTrail(koch), _coconut.slice(None, 3))] == [1, 4, 16]  #550 (line in Coconut source)
    step = _coconut_iter_getitem(iterTrail(levy), 3)  #551 (line in Coconut source)
    assert near(reduce((_coconut.operator.add), (s.offset for s in step.segments)), 1, 1)  #552 (line in Coconut source)
    assert (  #553 (line in Coconut source)
        refineSegment((((pathTrails)((toPath)(square(1))))[0]).unLoc, unitX) is None)  #554 (line in Coconut source)
    flake = snowflake(3)  #556 (line in Coconut source)
    assert size(stroke(flake))[0] == 3  #557 (line in Coconut source)
    assert len(_coconut_iter_getitem(iterGenerator(dragonGen), 5).segments) == 32  #558 (line in Coconut source)
    assert width(showGenerator(dragonGen)) >= 1  #559 (line in Coconut source)
    line = fromOffsets([unitX, unitY, unitX])  #560 (line in Coconut source)
    assert [near(s.offset, 0.5, 0.5) for s in averageLine(line).segments] == [True, True]  #561 (line in Coconut source)
    assert len(bevelLine(line).segments) == 4  #562 (line in Coconut source)
    d = drawITCScaled(unIO(evalRandIO(randITC())))  #563 (line in Coconut source)
    assert max(size(d)) > 4  #564 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_iterated)  #549 (line in Coconut source)


def test_follow() -> None:  #567 (line in Coconut source)
    corner = follow(fromOffsets([V2(1, 0), V2(0, 1)]))  #568 (line in Coconut source)
    ends = unfollow((_coconut_op_U3c_U3e)(corner, corner))  #569 (line in Coconut source)
    assert near(reduce((_coconut.operator.add), (s.offset for s in ends.segments)), 0, 2) or near(  #570 (line in Coconut source)
        reduce((_coconut.operator.add), (s.offset for s in ends.segments)), 0, 0)  #571 (line in Coconut source)
    nib = calligraphic(V2(0.1, 0.1), fromOffsets([unitX,]))  #573 (line in Coconut source)
    assert size(stroke(nib)) == (1.1, 0.1)  #574 (line in Coconut source)


# METAFONT:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_follow)  #567 (line in Coconut source)


@_coconut_tco  #580 (line in Coconut source)
def _ends(d: QDiagram) -> T.Any:  #580 (line in Coconut source)
    return _coconut_tail_call_of(fixTrail)(pathTrails(toPath(d))[0])  #580 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_ends)  #580 (line in Coconut source)


@_coconut_tco  #583 (line in Coconut source)
def read(s: str) -> T.Any:  #583 (line in Coconut source)
    return _coconut_tail_call_of(fromString)(s)  #583 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(read)  #583 (line in Coconut source)


def test_metafont() -> None:  #586 (line in Coconut source)
    (one,) = _ends(metafont((_coconut_op_U2e_U2d_U2d_U2e)(p(0, 0), p(3, 0))))  #587 (line in Coconut source)
    assert near(one.c1, 1, 0) and near(one.c2, 2, 0)  #588 (line in Coconut source)
    # a quarter of a circle, as METAFONT draws it
    (curve,) = _ends(  #590 (line in Coconut source)
        metafont((_coconut_op_U2d_U2e)((_coconut_op_U2e_U2d)(p(1, 0), ((_coconut_op_U3c_U3e)(leaving(unitY), arriving(V2(-1, 0))))), p(0, 1))))  #591 (line in Coconut source)
    assert near(curve.c1, 1, 0.55228, eps=1e-4) and near(curve.c2, 0.55228, 1, eps=1e-4)  #593 (line in Coconut source)
    # The METAFONTbook's example: a circle through 4 points is almost round
    around = metafont((_coconut_op_U2e_U2d_U2d_U2e)((_coconut_op_U2e_U2d_U2d_U2e)((_coconut_op_U2e_U2d_U2d_U2e)((_coconut_op_U2e_U2d_U2d_U2e)(p(1, 0), p(0, 1)), p(-1, 0)), p(0, -1)), cyclePath))  #595 (line in Coconut source)
    assert near(_ends(around)[0].c1, 1, 0.55228, eps=1e-4)  #596 (line in Coconut source)
    assert size(around) == (2, 2)  #597 (line in Coconut source)
    (given,) = _ends(metafont((_coconut_op_U2d_U2e)((_coconut_op_U2e_U2d)(p(0, 0), controls(p(1, 2), p(3, 4))), p(5, 5))))  #598 (line in Coconut source)
    assert (given.c1, given.c2) == (p(1, 2), p(3, 4))  #599 (line in Coconut source)
    (tight,) = _ends(  #600 (line in Coconut source)
        metafont((_coconut_op_U2d_U2e)((_coconut_op_U2e_U2d)(  #601 (line in Coconut source)
            p(1, 0), ((_coconut_op_U3c_U3e)((_coconut_op_U3c_U3e)(leaving(unitY), tension(2)), arriving(V2(-1, 0))))), p(0, 1))))  #602 (line in Coconut source)
    assert near(tight.c1, 1, 0.27614, eps=1e-4)  #605 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_metafont)  #586 (line in Coconut source)


def test_metafont_directions() -> None:  #608 (line in Coconut source)
    """Where directions aren't given, curves go through points without corners."""  #609 (line in Coconut source)
    d = metafont((_coconut_op_U2e_U2d_U2d_U2e)((_coconut_op_U2d_U2e)((_coconut_op_U2e_U2d)((_coconut_op_U2e_U2d_U2d_U2e)(p(0, 0), p(1, 2)), tension(1.5)), p(3, 0)), p(4, 4)))  #610 (line in Coconut source)
    segments = _ends(d)  #611 (line in Coconut source)
    joins = [  #612 (line in Coconut source)
        (s.p1.unP - s.c2.unP, t.c1.unP - t.p0.unP) for s, t in windowsof(2, segments)]  #613 (line in Coconut source)
    assert all(  #615 (line in Coconut source)
        (abs(u.x * v.y - u.y * v.x) < 1e-9 and u.x * v.x + u.y * v.y > 0 for u, v in joins))  #616 (line in Coconut source)
    flat = _ends(flex([p(0, 0), p(1, 1), p(4, 0)]))  #618 (line in Coconut source)
    assert abs(flat[0].c2.unP.y - 1) < 1e-9  #619 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_metafont_directions)  #608 (line in Coconut source)


def test_metafont_strings() -> None:  #622 (line in Coconut source)
    there = read("(1,0){0,1} .. {-1,0}(0,1)")  #623 (line in Coconut source)
    assert near(_ends(there.x)[0].c1, 1, 0.55228, eps=1e-4)  #624 (line in Coconut source)
    same = metafont((_coconut_op_U2e_U2d_U2d_U2e)((_coconut_op_U2e_U2d_U2d_U2e)((_coconut_op_U2d_U2e)((_coconut_op_U2e_U2d)(p(0, 0), tension(1.5)), p(1, 2)), p(3, 0)), cyclePath))  #625 (line in Coconut source)
    found = read("(0,0)..tension 1.5..(1,2)..(3,0)..cycle").x  #626 (line in Coconut source)
    assert _ends(found) == _ends(same)  #627 (line in Coconut source)
    straight = _ends(read("(0,0)--(3,0)--(3,3)--cycle").x)  #628 (line in Coconut source)
    assert len(straight) == 3 and near(straight[1].c1, 3, 1)  #629 (line in Coconut source)
    assert near(  #630 (line in Coconut source)
        _ends(read("(0,0)..controls (1,1) and (2,1)..(3,0)").x)[0].c2, 2, 1)  #631 (line in Coconut source)
    assert size(read("(0,0){curl 2}..(1,1)...(2,0)---(3,-1)").x)[0] >= 3  #633 (line in Coconut source)
    assert (isinstance)(read("(0,0).."), Left)  #634 (line in Coconut source)
    assert (len)(fromStrings(["(0,0)..(1,1)", "x", "y"]).x) == 2  #635 (line in Coconut source)
    assert (isinstance)(fromStrings(["(0,0)..(1,1)",]), Right)  #636 (line in Coconut source)


# cutting and joining:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_metafont_strings)  #622 (line in Coconut source)


def test_intersections() -> None:  #642 (line in Coconut source)
    line = (_coconut_op_U7e_U7e)(p(-2, 0), p(2, 0))  #643 (line in Coconut source)
    (ps,), (qs,) = intersectParams(circle(1), line)  #644 (line in Coconut source)
    # (the line goes through the ends of the circle's segments)
    assert sorted({round(q * 4, 6) for q in qs}) == [1, 3]  #646 (line in Coconut source)
    assert {round(x * 4, 6) % 4 for x in ps} == {0, 2}  #647 (line in Coconut source)
    halves = cutBy(circle(1), (_coconut_op_U7e_U7e)(p(0, -2), p(0, 2)))  #648 (line in Coconut source)
    assert [len(x) for x in halves] == [2,]  #649 (line in Coconut source)
    pentagram = toPath(star(StarSkip(2), toPoints(regPoly(5, 1))))  #650 (line in Coconut source)
    assert [len(x) for x in explodeSegments(pentagram)] == [5,]  #651 (line in Coconut source)
    assert [len(x) for x in explodeIntersections(pentagram)] == [10,]  #652 (line in Coconut source)
    assert [[len(x) for x in xs] for xs in explodeBoth(pentagram)] == [[3,] * 5,]  #653 (line in Coconut source)
    d = onSections(explodeBoth(pentagram), [[[ident, ident, ident],] * 5,])  #654 (line in Coconut source)
    assert size(d) == size(stroke(pentagram))  #655 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_intersections)  #642 (line in Coconut source)


def area(path: T.Any) -> float:  #658 (line in Coconut source)
    return abs(  #658 (line in Coconut source)
        sum(  #659 (line in Coconut source)
            ((a.unP.x * b.unP.y - a.unP.y * b.unP.x) / 2  #660 (line in Coconut source)
            for t in pathTrails(toPath(path))  #661 (line in Coconut source)
            for s in fixTrail(t)  #662 (line in Coconut source)
            for a, b in windowsof(2, [s.__atParam__(i / 50) for i in range(51)]))))  #663 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(area)  #658 (line in Coconut source)


def test_boolean() -> None:  #668 (line in Coconut source)
    a, b = square(2), (translate)(V2(1, 1), square(2))  #669 (line in Coconut source)
    both = (_coconut_op_U3c_U3e)(a, b)  #670 (line in Coconut source)
    assert area(union(Winding(), both)) == pytest.approx(7)  #671 (line in Coconut source)
    assert area(intersection(Winding(), a, b)) == pytest.approx(1)  #672 (line in Coconut source)
    assert area(difference(Winding(), a, b)) == pytest.approx(3)  #673 (line in Coconut source)
    assert area(exclusion(Winding(), a, b)) == pytest.approx(6)  #674 (line in Coconut source)
    assert area(union(EvenOdd(), both)) == pytest.approx(6)  #675 (line in Coconut source)
    circles = circle(1), (translateX)(1, circle(1))  #676 (line in Coconut source)
    lens = 2 * math.pi / 3 - math.sqrt(3) / 2  #677 (line in Coconut source)
    assert area(intersection(Winding(), *circles)) == pytest.approx(lens, rel=1e-3)  #678 (line in Coconut source)
    assert area(union(Winding(), atop(*circles))) == pytest.approx(  #679 (line in Coconut source)
        2 * math.pi - lens, rel=1e-3)  #680 (line in Coconut source)
    # sides that are on each other, holes, and things that don't touch
    assert (  #683 (line in Coconut source)
        area(union(Winding(), (_coconut_op_U3c_U3e)(square(2), translateX(2, square(2)))))  #684 (line in Coconut source)
        == pytest.approx(8))  #685 (line in Coconut source)
    assert len(pathTrails(union(Winding(), (_coconut_op_U3c_U3e)(square(2), translateX(2, square(2)))))) == 1  #687 (line in Coconut source)
    hole = difference(Winding(), circle(2), circle(1))  #688 (line in Coconut source)
    assert len(pathTrails(hole)) == 2 and area(hole) == pytest.approx(  #689 (line in Coconut source)
        3 * math.pi, rel=1e-3)  #690 (line in Coconut source)
    assert (  #692 (line in Coconut source)
        len(pathTrails(union_(1e-7, Winding(), (_coconut_op_U3c_U3e)(square(1), translateX(5, square(1))))))  #693 (line in Coconut source)
        == 2)  #694 (line in Coconut source)
    assert pathTrails(intersection(Winding(), square(1), translateX(5, square(1)))) == []  #696 (line in Coconut source)
    assert pathTrails(difference(Winding(), square(1), square(1))) == []  #697 (line in Coconut source)
    assert area(union(Winding(), (_coconut_op_U3c_U3e)(square(1), square(1)))) == pytest.approx(1)  #698 (line in Coconut source)
    pentagram = star(StarSkip(2), toPoints(regPoly(5, 1)))  #699 (line in Coconut source)
    assert len(fixTrail(pathTrails(union(Winding(), pentagram))[0])) == 10  #700 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_boolean)  #668 (line in Coconut source)


def test_boolean_many() -> None:  #703 (line in Coconut source)
    """The areas of random shapes add up."""  #704 (line in Coconut source)
    shapes = [(  #705 (line in Coconut source)
            (translate)(  #710 (line in Coconut source)
                V2(math.sin(n), math.cos(3 * n)),  #708 (line in Coconut source)
            regPoly(3 + n % 5, 1 + n % 3)), (translate)(  #707 (line in Coconut source)
            V2(math.cos(n), math.sin(2  #710 (line in Coconut source)
                * n)),  #708 (line in Coconut source)
            circle(0.5 + n % 4 / 2)))  #710 (line in Coconut source)
        for n in range(1, 25)]  #712 (line in Coconut source)
    off = [(  #714 (line in Coconut source)
            area(a) + area(b)  #716 (line in Coconut source)
            - area(intersection(Winding(), a, b))  #717 (line in Coconut source)
            - area(union(Winding(), atop(a, b))))  #718 (line in Coconut source)
        for a, b in shapes]  #720 (line in Coconut source)
    parts = [  #722 (line in Coconut source)
        area(a) - area(intersection(Winding(), a, b)) - area(difference(Winding(), a, b))  #723 (line in Coconut source)
        for a, b in shapes]  #724 (line in Coconut source)
    assert max(_coconut.map(abs, [*off, *parts])) < 5e-3  #726 (line in Coconut source)


# anchors and optics:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_boolean_many)  #703 (line in Coconut source)


def test_anchors() -> None:  #732 (line in Coconut source)
    house = withAnchors([("door", V2(0, -1)), ("roof", V2(0, 1))], square(2))  #733 (line in Coconut source)
    tree = withAnchors([("roots", V2(0, -2)),], triangle(1))  #734 (line in Coconut source)
    assert getAnchorOffset("door", house) == V2(0, -1)  #735 (line in Coconut source)
    assert hasAnchor("roof", house) and not hasAnchor(  #736 (line in Coconut source)
        "roof", deleteAnchor("roof", house))  #737 (line in Coconut source)
    assert hasAnchor("new", addAnchor("new", V2(1, 1), noAnchors(circle(1))))  #739 (line in Coconut source)
    d = anchorMany_(house, [("roof", "roots", tree),])  #740 (line in Coconut source)
    assert height(d) > 3  #741 (line in Coconut source)
    assert hasAnchor("door", anchorMany(house, [("roof", "roots", tree),]))  #742 (line in Coconut source)
    assert size(unanchor(alignAnchor("door", house))) == (2, 2)  #743 (line in Coconut source)
    turned = rotateAnchors(["door", "roof"], 1, house)  #744 (line in Coconut source)
    assert near(getAnchorOffset("door", turned), 0, 1)  #745 (line in Coconut source)
    sides = withAnchors([(AnchorL(), V2(-1, 0)), (AnchorT(), V2(0, 1))], circle(1))  #746 (line in Coconut source)
    assert getAnchorOffset(AnchorL(), rotatePosAnchors(1, sides)) == V2(0, 1)  #747 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_anchors)  #732 (line in Coconut source)
