#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xba48eb6e

# Compiled with Coconut version 3.4.0-post_dev141
# This file was compiled from ../../../../prelude-source/Diagrams/TwoD/Path/IteratedSubset.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Diagrams.TwoD.Path.IteratedSubset (the diagrams-contrib package): fractals
from a line, each of whose segments is replaced by the whole line, over and
over again.

    stroke(snowflake(4))
    stroke(iterTrail(levy)$[12])
    stroke(iterGenerator(antiGosperGen)$[3])

A generator is a line whose segments also say how the copies of the line that
go there are flipped, as in Jeffrey Ventrella's Brainfilling Curves.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev141', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__)))))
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
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-3])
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



if TYPE_CHECKING:  #14 (line in Coconut source)
    import typing as T  #14 (line in Coconut source)
else:  #14 (line in Coconut source)
    try:  #14 (line in Coconut source)
        T = _coconut.typing  #14 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #14 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #14 (line in Coconut source)
import math as _math  #15 (line in Coconut source)

from prelude.base.classes import mconcat  #17 (line in Coconut source)
from prelude.base.classes import pure  #17 (line in Coconut source)
from prelude.base.do_notation import do  #18 (line in Coconut source)
from prelude.base.io import IO  #19 (line in Coconut source)
from prelude.Control.Monad import replicateM  #20 (line in Coconut source)
from prelude.Control.Monad.Random.Class import getRandom  #21 (line in Coconut source)
from prelude.Control.Monad.Random.Class import getRandomR  #21 (line in Coconut source)
from prelude.Control.Monad.Trans.Random import evalRandIO  #22 (line in Coconut source)
from prelude.Data.Colour import Colour  #23 (line in Coconut source)
from prelude.Data.Colour.SRGB import sRGB  #24 (line in Coconut source)
from prelude.Diagrams.Combinators import pad  #25 (line in Coconut source)
from prelude.Diagrams.Core.Points import origin  #26 (line in Coconut source)
from prelude.Diagrams.Core.Transform import transform  #27 (line in Coconut source)
from prelude.Diagrams.Core.Transform import Transformation  #27 (line in Coconut source)
from prelude.Diagrams.Core.Transform import Vector  #27 (line in Coconut source)
from prelude.Diagrams.Core.Types import QDiagram  #28 (line in Coconut source)
from prelude.Diagrams.CubicSpline import cubicSpline  #29 (line in Coconut source)
from prelude.Diagrams.Located import at  #30 (line in Coconut source)
from prelude.Diagrams.Size import sized  #31 (line in Coconut source)
from prelude.Diagrams.Trail import emptyLine  #32 (line in Coconut source)
from prelude.Diagrams.Trail import fixTrail  #32 (line in Coconut source)
from prelude.Diagrams.Trail import glueTrail  #32 (line in Coconut source)
from prelude.Diagrams.Trail import lineOffset  #32 (line in Coconut source)
from prelude.Diagrams.Trail import lineOffsets  #32 (line in Coconut source)
from prelude.Diagrams.Trail import reverseLine  #32 (line in Coconut source)
from prelude.Diagrams.Trail import toTrail  #32 (line in Coconut source)
from prelude.Diagrams.Trail import Trail  #32 (line in Coconut source)
from prelude.Diagrams.Trail import trailFromOffsets  #32 (line in Coconut source)
from prelude.Diagrams.TrailLike import fromOffsets  #43 (line in Coconut source)
from prelude.Diagrams.TwoD.Align import centerXY  #44 (line in Coconut source)
from prelude.Diagrams.TwoD.Arrow import arrowAt_  #45 (line in Coconut source)
from prelude.Diagrams.TwoD.Arrow import ArrowOpts  #45 (line in Coconut source)
from prelude.Diagrams.TwoD.Arrowheads import halfDart  #46 (line in Coconut source)
from prelude.Diagrams.TwoD.Attributes import lineColor  #47 (line in Coconut source)
from prelude.Diagrams.TwoD.Layout.Grid import gridCat  #48 (line in Coconut source)
from prelude.Diagrams.TwoD.Path import stroke  #49 (line in Coconut source)
from prelude.Diagrams.TwoD.Size import dims2D  #50 (line in Coconut source)
from prelude.Diagrams.TwoD.Transform import reflectY  #51 (line in Coconut source)
from prelude.Diagrams.TwoD.Transform import rotateBy  #51 (line in Coconut source)
from prelude.Diagrams.TwoD.Vector import unit_Y  #52 (line in Coconut source)
from prelude.Diagrams.TwoD.Vector import unitX  #52 (line in Coconut source)
from prelude.Diagrams.TwoD.Vector import unitY  #52 (line in Coconut source)
from prelude.Linear.Affine import P  #53 (line in Coconut source)
from prelude.Linear.Affine import Point  #53 (line in Coconut source)
from prelude.Linear.V2 import V2  #54 (line in Coconut source)


def _joined(lines: _coconut.typing.Iterable[Trail]) -> Trail:  #57 (line in Coconut source)
    return reduce(  #57 (line in Coconut source)
        lambda x, y: x.__mappend__(y), lines, emptyLine)  #58 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_joined)  #57 (line in Coconut source)


@_coconut_tco  #62 (line in Coconut source)
def iterTrail(seed: T.Any) -> _coconut.typing.Iterable[Trail]:  #62 (line in Coconut source)
    """
    iterTrail :: Trail' Line V2 n -> [Trail' Line V2 n]
    -- all of the steps, starting with a line from (0, 0) to (1, 0)
    """  #66 (line in Coconut source)
    return _coconut_tail_call_of(iterGenerator)([GS(v, False, False) for v in lineOffsets(toTrail(seed))])  #67 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(iterTrail)  #62 (line in Coconut source)


@_coconut_tco  #70 (line in Coconut source)
def refineSegment(t: T.Any, v: Vector) -> _coconut.typing.Optional[Trail]:  #70 (line in Coconut source)
    """
    refineSegment :: Trail' Line V2 n -> V2 n -> Maybe (Trail' Line V2 n)
    -- scales and turns a line to go from the origin to v, which there's no way
    --  to do if one of them ends where it starts
    """  #75 (line in Coconut source)
    line = toTrail(t)  #76 (line in Coconut source)
    offset = lineOffset(line)  #77 (line in Coconut source)
    there, to = complex(offset.x, offset.y), complex(v.x, v.y)  #78 (line in Coconut source)
    if not there or not to:  #79 (line in Coconut source)
        return None  #80 (line in Coconut source)
    turned = to / there  #81 (line in Coconut source)
    return _coconut_tail_call_of(transform)(  #82 (line in Coconut source)
        Transformation(turned.real, -turned.imag, turned.imag, turned.real, 0, 0), line)  #83 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(refineSegment)  #70 (line in Coconut source)


class GeneratorSegment(_coconut.NamedTuple("GeneratorSegment", [("offset", 'Vector'), ("flipX", 'bool'), ("flipY", 'bool')])):  #87 (line in Coconut source)
    """
    data GeneratorSegment n = GS (V2 n) Bool Bool
    -- where the copy of the line that goes here is reversed, or mirrored
    """  #91 (line in Coconut source)


    #: GS :: V2 n -> Bool -> Bool -> GeneratorSegment n
    __slots__ = ()  #87 (line in Coconut source)
    _coconut_is_data = True  #87 (line in Coconut source)
    __match_args__ = ('offset', 'flipX', 'flipY')  #87 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #87 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #87 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #87 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #87 (line in Coconut source)
    def __eq__(self, other):  #87 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #87 (line in Coconut source)
    def __hash__(self):  #87 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #87 (line in Coconut source)
    if not TYPE_CHECKING:  #87 (line in Coconut source)
        offset: Vector  #87 (line in Coconut source)
        flipX: bool  #87 (line in Coconut source)
        flipY: bool  #87 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #87 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #87 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #87 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #87 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #87 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (offset, flipX, flipY,) = _coconut.data_field_getters(3)  #87 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #87 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('offset', 'flipX', 'flipY'))  #87 (line in Coconut source)

GS = GeneratorSegment  #95 (line in Coconut source)

#: type Generator n = [GeneratorSegment n]
if TYPE_CHECKING:  #98 (line in Coconut source)
    Generator = _coconut.TypeAliasType("Generator", '_coconut.typing.Sequence[GeneratorSegment]')  # type: _coconut.typing.TypeAlias  #98 (line in Coconut source)
else:  #98 (line in Coconut source)
    Generator = _coconut_type_alias('Generator', '_coconut.typing.Sequence[GeneratorSegment]', _coconut.globals())  #98 (line in Coconut source)



@_coconut_tco  #101 (line in Coconut source)
def mkGS(x: float, y: float, flip1: int, flip2: int) -> GeneratorSegment:  #101 (line in Coconut source)
    """
    mkGS :: (n, n, Int, Int) -> GeneratorSegment n
    -- in Ventrella's notation, where -1 is a flip and 1 isn't
    """  #105 (line in Coconut source)
    return _coconut_tail_call_of(GS)(V2(x, y), flip1 < 0, flip2 < 0)  #106 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mkGS)  #101 (line in Coconut source)


@_coconut_tco  #109 (line in Coconut source)
def mkGS3(x: float, y: float, flip1: int, flip2: int) -> GeneratorSegment:  #109 (line in Coconut source)
    """
    mkGS3 :: Floating n => (n, n, Int, Int) -> GeneratorSegment n
    -- on a grid of triangles, where y goes up and to the right
    """  #113 (line in Coconut source)
    return _coconut_tail_call_of(GS)(V2(x + y / 2, y * _math.sqrt(3) / 2), flip1 < 0, flip2 < 0)  #114 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mkGS3)  #109 (line in Coconut source)


@_coconut_tco  #117 (line in Coconut source)
def refineGeneratorSegment(t: T.Any, segment: GeneratorSegment) -> _coconut.typing.Optional[Trail]:  #117 (line in Coconut source)
    """
    refineGeneratorSegment :: Trail' Line V2 n -> GeneratorSegment n -> Maybe (Trail' Line V2 n)
    """  #120 (line in Coconut source)
    _coconut_match_to_0 = segment  #121 (line in Coconut source)
    _coconut_match_check_0 = False  #121 (line in Coconut source)
    if TYPE_CHECKING:  #121 (line in Coconut source)
        _coconut_match_set_name_v = _coconut.unmatched  #121 (line in Coconut source)
        _coconut_match_set_name_flipX = _coconut.unmatched  #121 (line in Coconut source)
        _coconut_match_set_name_flipY = _coconut.unmatched  #121 (line in Coconut source)
        v = _coconut.unmatched  #121 (line in Coconut source)
        flipX = _coconut.unmatched  #121 (line in Coconut source)
        flipY = _coconut.unmatched  #121 (line in Coconut source)
    if _coconut.isinstance(_coconut_match_to_0, GeneratorSegment):  #121 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_to_0 if _coconut_type(_coconut_match_to_0) is GeneratorSegment and _coconut.len(_coconut_match_to_0) == 3 else _coconut_match_data_fields(_coconut_match_to_0, GeneratorSegment, 'GeneratorSegment', 3)  #121 (line in Coconut source)
        if _coconut_match_temp_0 is not None:  #121 (line in Coconut source)
            _coconut_match_set_name_v = _coconut_match_temp_0[0]  #121 (line in Coconut source)
            _coconut_match_set_name_flipX = _coconut_match_temp_0[1]  #121 (line in Coconut source)
            _coconut_match_set_name_flipY = _coconut_match_temp_0[2]  #121 (line in Coconut source)
            _coconut_match_check_0 = True  #121 (line in Coconut source)
    if _coconut_match_check_0:  #121 (line in Coconut source)
        v = _coconut_match_set_name_v  #121 (line in Coconut source)
        flipX = _coconut_match_set_name_flipX  #121 (line in Coconut source)
        flipY = _coconut_match_set_name_flipY  #121 (line in Coconut source)
    if _coconut_match_check_0 is False:  #121 (line in Coconut source)
        raise _coconut_MatchError('GeneratorSegment(v, flipX, flipY) = segment', _coconut_match_to_0)  #121 (line in Coconut source)
    elif TYPE_CHECKING:  #121 (line in Coconut source)
        assert _coconut.isinstance(segment, GeneratorSegment)  #121 (line in Coconut source)

    directed = reverseLine(toTrail(t)) if flipX else toTrail(t)  #122 (line in Coconut source)
    return _coconut_tail_call_of(refineSegment)(directed if flipX == flipY else reflectY(directed), v)  #123 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(refineGeneratorSegment)  #117 (line in Coconut source)


@_coconut_tco  #126 (line in Coconut source)
def iterGenerator(g: Generator) -> _coconut.typing.Iterable[Trail]:  #126 (line in Coconut source)
    """
    iterGenerator :: Generator n -> [Trail' Line V2 n]
    """  #129 (line in Coconut source)
    return _coconut_tail_call_of(iterate)(  #130 (line in Coconut source)
        lambda line: _joined(  #131 (line in Coconut source)
            (copy  #132 (line in Coconut source)
            for copy in map(_coconut_partial(refineGeneratorSegment, line), g)  #133 (line in Coconut source)
            if copy is not None)),  #134 (line in Coconut source)
        trailFromOffsets([unitX,]))  #136 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(iterGenerator)  #126 (line in Coconut source)


@_coconut_tco  #140 (line in Coconut source)
def showGenerator(g: Generator) -> QDiagram:  #140 (line in Coconut source)
    """
    showGenerator :: Generator n -> QDiagram b V2 n Any
    -- an arrow for each segment, with half of a head, which shows the flips
    """  #144 (line in Coconut source)
    _coconut_where_pieces_0 = fixTrail(at(trailFromOffsets((x.offset for x in g)), origin))  #146 (line in Coconut source)


    return _coconut_tail_call_of(mconcat)([_shown(x.flipX, piece.p0, piece.p1) for x, piece in zip(g, _coconut_where_pieces_0)])  #145 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(showGenerator)  #140 (line in Coconut source)


@_coconut_tco  #149 (line in Coconut source)
def _shown(flipped: bool, p: Point, q: Point) -> QDiagram:  #149 (line in Coconut source)
    while True:  #149 (line in Coconut source)
        if flipped:  #150 (line in Coconut source)
            try:  #150 (line in Coconut source)
                _coconut_tre_check_0 = _shown is _coconut_recursive_func_0  #150 (line in Coconut source)
            except _coconut.NameError:  #150 (line in Coconut source)
                _coconut_tre_check_0 = False  #150 (line in Coconut source)
            if not TYPE_CHECKING and _coconut_tre_check_0:  #150 (line in Coconut source)
                (flipped, p, q,) = (False, q, p,)  #150 (line in Coconut source)
                continue  #150 (line in Coconut source)
            else:  #150 (line in Coconut source)
                return _coconut_tail_call_of(_shown)(False, q, p)  #150 (line in Coconut source)
        return _coconut_tail_call_of(arrowAt_)(  #150 (line in Coconut source)
            ArrowOpts(arrowHead=halfDart), p, q.unP - p.unP)  #151 (line in Coconut source)
        return None  #149 (line in Coconut source)


_coconut_recursive_func_0 = _shown  #149 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_shown)  #149 (line in Coconut source)


@_coconut_tco  #155 (line in Coconut source)
def averageLine(line: T.Any) -> Trail:  #155 (line in Coconut source)
    """
    averageLine :: Trail' Line v n -> Trail' Line v n
    -- where each two offsets beside each other become their average, which makes it smoother
    """  #159 (line in Coconut source)
    return _coconut_tail_call_of(trailFromOffsets)(  #160 (line in Coconut source)
        ((u + v) / 2 for u, v in windowsof(2, lineOffsets(toTrail(line)))))  #161 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(averageLine)  #155 (line in Coconut source)


@_coconut_tco  #165 (line in Coconut source)
def bevelLine(line: T.Any) -> Trail:  #165 (line in Coconut source)
    """
    bevelLine :: Trail' Line v n -> Trail' Line v n
    -- cuts the corners off
    """  #169 (line in Coconut source)
    return _coconut_tail_call_of(trailFromOffsets)(  #170 (line in Coconut source)
        (w  #171 (line in Coconut source)
        for u, v in windowsof(2, lineOffsets(toTrail(line)))  #172 (line in Coconut source)
        for w in (u / 3, (u + v) / 3)))  #173 (line in Coconut source)


# seeds:


#: koch, levy, zag, sqUp, sqUpDown :: TrailLike t => t
if not TYPE_CHECKING: _coconut_lazy_annotate_def(bevelLine)  #165 (line in Coconut source)


koch = fromOffsets([unitX, rotateBy(1 / 6, unitX), rotateBy(-1 / 6, unitX), unitX])  #181 (line in Coconut source)
levy = fromOffsets([unitY, unitX])  #182 (line in Coconut source)
zag = fromOffsets([unitX, V2(-0.5, 1), unitX])  #183 (line in Coconut source)
sqUp = fromOffsets([unitX, unitY, unitX, unit_Y, unitX])  #184 (line in Coconut source)
sqUpDown = fromOffsets([unitX, unitY, unitX, unit_Y * 2, unitX, unitY, unitX])  #185 (line in Coconut source)


@_coconut_tco  #188 (line in Coconut source)
def snowflake(n: int) -> Trail:  #188 (line in Coconut source)
    """
    snowflake :: Int -> Trail V2 n
    -- the n-th step of Koch's
    """  #192 (line in Coconut source)
    edge = _coconut_iter_getitem(iterTrail(koch), n)  #193 (line in Coconut source)
    return _coconut_tail_call_of(glueTrail)(  #194 (line in Coconut source)
        _joined([edge, rotateBy(-1 / 3, edge), rotateBy(-2 / 3, edge)]))  #195 (line in Coconut source)


# generators:


#: dragonGen, polyaGen, terDragonGen, invTerDragonGen :: Generator Double
if not TYPE_CHECKING: _coconut_lazy_annotate_def(snowflake)  #188 (line in Coconut source)


dragonGen: Generator = [mkGS(1, 0, 1, 1), mkGS(0, 1, -1, -1)]  #203 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #203 (line in Coconut source)
polyaGen: Generator = [mkGS(1, 0, 1, -1), mkGS(0, 1, -1, 1)]  #204 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #204 (line in Coconut source)
terDragonGen: Generator = [mkGS3(0, 1, 1, 1), mkGS3(1, -1, 1, 1), mkGS3(0, 1, 1, 1)]  #205 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #205 (line in Coconut source)
invTerDragonGen: Generator = [  #206 (line in Coconut source)
    mkGS3(0, 1, -1, 1), mkGS3(1, -1, -1, 1), mkGS3(0, 1, -1, 1)]  #207 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #206 (line in Coconut source)

#: ventrella56b, yinDragonGen, ventrella67, innerFlipQuartetGen :: Generator Double
ventrella56b: Generator = [mkGS3(0, 1, -1, 1), mkGS3(1, -1, 1, 1), mkGS3(0, 1, -1, 1)]  #211 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #211 (line in Coconut source)
yinDragonGen: Generator = [mkGS3(0, 1, 1, 1), mkGS3(0, 1, -1, -1), mkGS3(1, -1, 1, 1)]  #212 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #212 (line in Coconut source)
ventrella67: Generator = [mkGS(1, 1, -1, -1), mkGS(1, 0, 1, 1), mkGS(0, -1, 1, 1)]  #213 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #213 (line in Coconut source)
innerFlipQuartetGen: Generator = [  #214 (line in Coconut source)
    mkGS(0, 1, 1, -1),  #215 (line in Coconut source)
    mkGS(0, 1, -1, 1),  #216 (line in Coconut source)
    mkGS(1, 0, -1, 1),  #217 (line in Coconut source)
    mkGS(0, -1, 1, -1),  #218 (line in Coconut source)
    mkGS(1, 0, -1, 1)]  #219 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #214 (line in Coconut source)

#: antiGosperGen, mandelbrotSnowflakeGen :: Generator Double
antiGosperGen: Generator = [  #223 (line in Coconut source)
    mkGS3(1, 0, 1, 1),  #224 (line in Coconut source)
    mkGS3(0, 1, 1, 1),  #225 (line in Coconut source)
    mkGS3(-1, 0, -1, -1),  #226 (line in Coconut source)
    mkGS3(-1, 1, -1, -1),  #227 (line in Coconut source)
    mkGS3(1, 0, 1, 1),  #228 (line in Coconut source)
    mkGS3(1, 0, -1, -1),  #229 (line in Coconut source)
    mkGS3(1, -1, -1, -1)]  #230 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #223 (line in Coconut source)
mandelbrotSnowflakeGen: Generator = [  #232 (line in Coconut source)
    mkGS3(-1, 2, 1, -1),  #233 (line in Coconut source)
    mkGS3(-1, 2, 1, 1),  #234 (line in Coconut source)
    mkGS3(1, 1, 1, 1),  #235 (line in Coconut source)
    mkGS3(2, -1, 1, 1),  #236 (line in Coconut source)
    mkGS3(-1, 0, 1, 1),  #237 (line in Coconut source)
    mkGS3(-1, 0, 1, -1),  #238 (line in Coconut source)
    mkGS3(0, -1, 1, -1),  #239 (line in Coconut source)
    mkGS3(1, -1, 1, -1),  #240 (line in Coconut source)
    mkGS3(1, 1, 1, 1),  #241 (line in Coconut source)
    mkGS3(0, -1, 1, 1),  #242 (line in Coconut source)
    mkGS3(0, -1, 1, -1),  #243 (line in Coconut source)
    mkGS3(1, 1, 1, -1),  #244 (line in Coconut source)
    mkGS3(1, 1, 1, 1)]  #245 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #232 (line in Coconut source)


# fractals from random lines:


class IterTrailConfig(_coconut.NamedTuple("IterTrailConfig", [("seed", 'Trail'), ("color", 'Colour'), ("iters", 'int')])):  #252 (line in Coconut source)
    """
    data IterTrailConfig n = ITC {seed :: Trail' Line V2 n, color :: Colour Double, iters :: Int}
    """  #255 (line in Coconut source)


    #: ITC :: Trail' Line V2 n -> Colour Double -> Int -> IterTrailConfig n
    __slots__ = ()  #252 (line in Coconut source)
    _coconut_is_data = True  #252 (line in Coconut source)
    __match_args__ = ('seed', 'color', 'iters')  #252 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #252 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #252 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #252 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #252 (line in Coconut source)
    def __eq__(self, other):  #252 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #252 (line in Coconut source)
    def __hash__(self):  #252 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #252 (line in Coconut source)
    if not TYPE_CHECKING:  #252 (line in Coconut source)
        seed: Trail  #252 (line in Coconut source)
        color: Colour  #252 (line in Coconut source)
        iters: int  #252 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #252 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #252 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #252 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #252 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #252 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (seed, color, iters,) = _coconut.data_field_getters(3)  #252 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #252 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('seed', 'color', 'iters'))  #252 (line in Coconut source)

ITC = IterTrailConfig  #259 (line in Coconut source)


@do  #262 (line in Coconut source)
@_coconut_lazy_annotated  #263 (line in Coconut source)
async def randITC() -> T.Any:  #263 (line in Coconut source)
    """
    randITC :: MonadRandom m => m (IterTrailConfig n)
    """  #266 (line in Coconut source)
    n: int = await getRandomR((2, 5))  #267 (line in Coconut source)
    spline: bool = await getRandom(bool)  #268 (line in Coconut source)
    numbers: _coconut.typing.Sequence[float] = await replicateM(2 * n, getRandomR((-1.0, 1.0)))  #269 (line in Coconut source)
    color: _coconut.typing.Sequence[float] = await replicateM(3, getRandomR((0.0, 1.0)))  #270 (line in Coconut source)
    steps: int = await getRandomR((3, _math.floor(_math.log(10000, n))))  #271 (line in Coconut source)
    offsets = [V2(x, y) for x, y in groupsof(2, numbers)]  #272 (line in Coconut source)
    line = trailFromOffsets(offsets)  #273 (line in Coconut source)
    points = scan((_coconut.operator.add), offsets, V2(0, 0))  #274 (line in Coconut source)
    return pure(  #275 (line in Coconut source)
        ITC(  #276 (line in Coconut source)
            toTrail(cubicSpline(False, (list)(map(P, points)))) if spline else line,  #277 (line in Coconut source)
            sRGB(*color),  #278 (line in Coconut source)
            steps))  #279 (line in Coconut source)



@_coconut_tco  #284 (line in Coconut source)
def drawITC(c: IterTrailConfig) -> QDiagram:  #284 (line in Coconut source)
    """
    drawITC :: IterTrailConfig n -> QDiagram b V2 n Any
    """  #287 (line in Coconut source)
    return _coconut_tail_call_of((lineColor))(c.color, stroke(_coconut_iter_getitem(iterTrail(c.seed), c.iters)))  #288 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(drawITC)  #284 (line in Coconut source)


@_coconut_tco  #291 (line in Coconut source)
def drawITCScaled(c: IterTrailConfig) -> QDiagram:  #291 (line in Coconut source)
    """
    drawITCScaled :: IterTrailConfig n -> QDiagram b V2 n Any
    """  #294 (line in Coconut source)
    return _coconut_tail_call_of((pad))(1.1,  #295 (line in Coconut source)
        (centerXY)(  #298 (line in Coconut source)
        (sized)(dims2D(4, 4),  #297 (line in Coconut source)
        drawITC(c))))  #296 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(drawITCScaled)  #291 (line in Coconut source)


@_coconut_tco  #303 (line in Coconut source)
def randIterGrid() -> IO[QDiagram]:  #303 (line in Coconut source)
    """
    randIterGrid :: IO (QDiagram b V2 n Any)
    -- 25 random fractals
    """  #307 (line in Coconut source)
    return _coconut_tail_call_of(evalRandIO(replicateM(25, randITC())).__fmap__)(  #308 (line in Coconut source)
        lambda cs: gridCat([drawITCScaled(c) for c in cs]))  #309 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(randIterGrid)  #303 (line in Coconut source)


__all__ = [  #313 (line in Coconut source)
    "antiGosperGen",  #314 (line in Coconut source)
    "averageLine",  #315 (line in Coconut source)
    "bevelLine",  #316 (line in Coconut source)
    "dragonGen",  #317 (line in Coconut source)
    "drawITC",  #318 (line in Coconut source)
    "drawITCScaled",  #319 (line in Coconut source)
    "Generator",  #320 (line in Coconut source)
    "GeneratorSegment",  #321 (line in Coconut source)
    "GS",  #322 (line in Coconut source)
    "innerFlipQuartetGen",  #323 (line in Coconut source)
    "invTerDragonGen",  #324 (line in Coconut source)
    "ITC",  #325 (line in Coconut source)
    "iterGenerator",  #326 (line in Coconut source)
    "iterTrail",  #327 (line in Coconut source)
    "IterTrailConfig",  #328 (line in Coconut source)
    "koch",  #329 (line in Coconut source)
    "levy",  #330 (line in Coconut source)
    "mandelbrotSnowflakeGen",  #331 (line in Coconut source)
    "mkGS",  #332 (line in Coconut source)
    "mkGS3",  #333 (line in Coconut source)
    "polyaGen",  #334 (line in Coconut source)
    "randITC",  #335 (line in Coconut source)
    "randIterGrid",  #336 (line in Coconut source)
    "refineGeneratorSegment",  #337 (line in Coconut source)
    "refineSegment",  #338 (line in Coconut source)
    "showGenerator",  #339 (line in Coconut source)
    "snowflake",  #340 (line in Coconut source)
    "sqUp",  #341 (line in Coconut source)
    "sqUpDown",  #342 (line in Coconut source)
    "terDragonGen",  #343 (line in Coconut source)
    "ventrella56b",  #344 (line in Coconut source)
    "ventrella67",  #345 (line in Coconut source)
    "yinDragonGen",  #346 (line in Coconut source)
    "zag"]  #347 (line in Coconut source)
