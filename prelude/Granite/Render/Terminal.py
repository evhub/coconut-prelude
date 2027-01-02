#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xfcafabed

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../prelude-source/Granite/Render/Terminal.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Granite.Render.Terminal: scenes as text, with colors. Lines and circles are dots in
characters of braille, two across and four down in each, and everything else is
characters over them.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev144', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__))))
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
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-2])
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



from itertools import groupby  #7 (line in Coconut source)
import math  #8 (line in Coconut source)
if TYPE_CHECKING:  #9 (line in Coconut source)
    import typing as T  #9 (line in Coconut source)
else:  #9 (line in Coconut source)
    try:  #9 (line in Coconut source)
        T = _coconut.typing  #9 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #9 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #9 (line in Coconut source)

from prelude.base.types import Just  #11 (line in Coconut source)
from prelude.base.types import Maybe  #11 (line in Coconut source)
from prelude.base.types import Nothing  #11 (line in Coconut source)
from prelude.base.types import nothing  #11 (line in Coconut source)
from prelude.Granite.Color import Color  #12 (line in Coconut source)
from prelude.Granite.Color import ansiOff  #12 (line in Coconut source)
from prelude.Granite.Color import ansiOn  #12 (line in Coconut source)
from prelude.Granite.Color import paint  #12 (line in Coconut source)
from prelude.Granite.Internal.Util import clamp  #13 (line in Coconut source)
from prelude.Granite.Render.Scene import AnchorEnd  #14 (line in Coconut source)
from prelude.Granite.Render.Scene import AnchorMiddle  #14 (line in Coconut source)
from prelude.Granite.Render.Scene import AnchorStart  #14 (line in Coconut source)
from prelude.Granite.Render.Scene import Mark  #14 (line in Coconut source)
from prelude.Granite.Render.Scene import MArc  #14 (line in Coconut source)
from prelude.Granite.Render.Scene import MAxisLine  #14 (line in Coconut source)
from prelude.Granite.Render.Scene import MCircle  #14 (line in Coconut source)
from prelude.Granite.Render.Scene import MGroup  #14 (line in Coconut source)
from prelude.Granite.Render.Scene import MPath  #14 (line in Coconut source)
from prelude.Granite.Render.Scene import MPolygon  #14 (line in Coconut source)
from prelude.Granite.Render.Scene import MPolyline  #14 (line in Coconut source)
from prelude.Granite.Render.Scene import MRect  #14 (line in Coconut source)
from prelude.Granite.Render.Scene import MText  #14 (line in Coconut source)
from prelude.Granite.Render.Scene import MTranslate  #14 (line in Coconut source)
from prelude.Granite.Render.Scene import Point  #14 (line in Coconut source)
from prelude.Granite.Render.Scene import Rect  #14 (line in Coconut source)
from prelude.Granite.Render.Scene import Scene  #14 (line in Coconut source)
from prelude.Granite.Render.Scene import Style  #14 (line in Coconut source)
from prelude.Granite.Render.Scene import TextAnchor  #14 (line in Coconut source)
from prelude.Granite.Render.Scene import pxPerChar  #14 (line in Coconut source)
from prelude.Granite.Render.Scene import pxPerLine  #14 (line in Coconut source)

#: a character and its color
if TYPE_CHECKING:  #39 (line in Coconut source)
    Cell = _coconut.TypeAliasType("Cell", '(_coconut.typing.Tuple[str, Maybe[Color]])')  # type: _coconut.typing.TypeAlias  #39 (line in Coconut source)
else:  #39 (line in Coconut source)
    Cell = _coconut_type_alias('Cell', '(_coconut.typing.Tuple[str, Maybe[Color]])', _coconut.globals())  #39 (line in Coconut source)


#: where a dot is, and its color
if TYPE_CHECKING:  #42 (line in Coconut source)
    Dot = _coconut.TypeAliasType("Dot", '(_coconut.typing.Tuple[int, int, Maybe[Color]])')  # type: _coconut.typing.TypeAlias  #42 (line in Coconut source)
else:  #42 (line in Coconut source)
    Dot = _coconut_type_alias('Dot', '(_coconut.typing.Tuple[int, int, Maybe[Color]])', _coconut.globals())  #42 (line in Coconut source)


_BLANK: Cell = (" ", nothing)  #44 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #44 (line in Coconut source)

# Canvases of dots


class Canvas(_coconut.NamedTuple("Canvas", [("cW", 'int'), ("cH", 'int'), ("dots", '_coconut.typing.Sequence[Dot]')])):  #49 (line in Coconut source)
    """
    data Canvas = Canvas { cW, cH :: Int, … }
    -- so many characters wide and high, with the dots that were put on it, in order
    """  #53 (line in Coconut source)


    __slots__ = ()  #49 (line in Coconut source)
    _coconut_is_data = True  #49 (line in Coconut source)
    __match_args__ = ('cW', 'cH', 'dots')  #49 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #49 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #49 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #49 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #49 (line in Coconut source)
    def __eq__(self, other):  #49 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #49 (line in Coconut source)
    def __hash__(self):  #49 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #49 (line in Coconut source)
    if not TYPE_CHECKING:  #49 (line in Coconut source)
        cW: int  #49 (line in Coconut source)
        cH: int  #49 (line in Coconut source)
        dots: _coconut.typing.Sequence[Dot]  #49 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #49 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #49 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #49 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #49 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #49 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (cW, cH, dots,) = _coconut.data_field_getters(3)  #49 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #49 (line in Coconut source)
    def __new__(cls, cW: int, cH: int, dots: _coconut.typing.Sequence[Dot]=()):  #49 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (cW, cH, dots))  #49 (line in Coconut source)
    if not TYPE_CHECKING:  #49 (line in Coconut source)
        _coconut_data_defaults = {2: __new__.__defaults__[0]}  #49 (line in Coconut source)
        _field_defaults = {"dots": __new__.__defaults__[0]}  #49 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('cW', 'cH', 'dots'))  #49 (line in Coconut source)

def newCanvas(w: int, h: int) -> Canvas:  #56 (line in Coconut source)
    """
    newCanvas :: Int -> Int -> Canvas
    """  #59 (line in Coconut source)
    return Canvas(w, h)  #60 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(newCanvas)  #56 (line in Coconut source)


@_coconut_tco  #63 (line in Coconut source)
def withDots(canvas: Canvas, dots: _coconut.typing.Iterable[Dot]) -> Canvas:  #63 (line in Coconut source)
    """A canvas with more dots on it, but not those beyond its edges."""  #64 (line in Coconut source)
    _coconut_where_w_0 = canvas.cW * 2  #71 (line in Coconut source)
    _coconut_where_h_0 = canvas.cH * 4  #72 (line in Coconut source)


    return _coconut_tail_call_of(canvas._replace)(  #65 (line in Coconut source)
        dots=(  #66 (line in Coconut source)
            *canvas.dots,  #67 (line in Coconut source)
            *((x, y, c) for x, y, c in dots if 0 <= x < _coconut_where_w_0 and 0 <= y < _coconut_where_h_0)))  #68 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(withDots)  #63 (line in Coconut source)


@_coconut_tco  #75 (line in Coconut source)
def setDotC(canvas: Canvas, x: int, y: int, color: Maybe[Color]) -> Canvas:  #75 (line in Coconut source)
    """
    setDotC :: Canvas -> Int -> Int -> Maybe Color -> Canvas
    """  #78 (line in Coconut source)
    return _coconut_tail_call_of(withDots)(canvas, [(x, y, color),])  #79 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setDotC)  #75 (line in Coconut source)


@_coconut_tco  #82 (line in Coconut source)
def fillDotsC(  #82 (line in Coconut source)
    start: (_coconut.typing.Tuple[int, int]),  #83 (line in Coconut source)
    end: (_coconut.typing.Tuple[int, int]),  #84 (line in Coconut source)
    inside: _coconut.typing.Callable[[int, int], bool],  #85 (line in Coconut source)
    color: Maybe[Color],  #86 (line in Coconut source)
    canvas: Canvas  #87 (line in Coconut source)
    ) -> Canvas:  #88 (line in Coconut source)
    """
    fillDotsC :: (Int, Int) -> (Int, Int) -> (Int -> Int -> Bool) -> Maybe Color -> Canvas -> Canvas
    -- those between two corners that a function chooses
    """  #92 (line in Coconut source)
    return _coconut_tail_call_of(withDots)(  #93 (line in Coconut source)
        canvas, [  #94 (line in Coconut source)
            (x, y, color)  #96 (line in Coconut source)
            for y in range(max(0, start[1]), min(canvas.cH * 4 - 1, end[1]) + 1)  #97 (line in Coconut source)
            for x in range(max(0, start[0]), min(canvas.cW * 2 - 1, end[0]) + 1)  #98 (line in Coconut source)
            if inside(x, y)])  #99 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fillDotsC)  #82 (line in Coconut source)


@_coconut_tco  #104 (line in Coconut source)
def lineDotsC(  #104 (line in Coconut source)
    start: (_coconut.typing.Tuple[int, int]),  #105 (line in Coconut source)
    end: (_coconut.typing.Tuple[int, int]),  #106 (line in Coconut source)
    color: Maybe[Color],  #107 (line in Coconut source)
    canvas: Canvas  #108 (line in Coconut source)
    ) -> Canvas:  #109 (line in Coconut source)
    """
    lineDotsC :: (Int, Int) -> (Int, Int) -> Maybe Color -> Canvas -> Canvas
    """  #112 (line in Coconut source)
    return _coconut_tail_call_of(withDots)(canvas, [(x, y, color) for x, y in line(start, end)])  #113 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lineDotsC)  #104 (line in Coconut source)


@_coconut_tco  #116 (line in Coconut source)
def line(start: (_coconut.typing.Tuple[int, int]), end: (_coconut.typing.Tuple[int, int])) -> _coconut.typing.Iterable[(_coconut.typing.Tuple[int, int])]:  #116 (line in Coconut source)
    """The places on a line, by Bresenham's algorithm."""  #117 (line in Coconut source)
    _coconut_where_x0_0, _coconut_where_y0_0 = start  #119 (line in Coconut source)
    _coconut_where_x1_0, _coconut_where_y1_0 = end  #120 (line in Coconut source)
    _coconut_where_dx_0 = abs(_coconut_where_x1_0 - _coconut_where_x0_0)  #121 (line in Coconut source)
    _coconut_where_dy_0 = -abs(_coconut_where_y1_0 - _coconut_where_y0_0)  #122 (line in Coconut source)
    _coconut_where_sx_0 = 1 if _coconut_where_x0_0 < _coconut_where_x1_0 else -1  #123 (line in Coconut source)
    _coconut_where_sy_0 = 1 if _coconut_where_y0_0 < _coconut_where_y1_0 else -1  #124 (line in Coconut source)

    if TYPE_CHECKING:  #126 (line in Coconut source)
        def _coconut_where__step_0(state: _coconut.typing.Optional[(_coconut.typing.Tuple[int, int, int])]) -> _coconut.typing.Optional[(_coconut.typing.Tuple[(_coconut.typing.Tuple[int, int]), _coconut.typing.Optional[(_coconut.typing.Tuple[int, int, int])]])]:  #126 (line in Coconut source)

            if state is None:  #128 (line in Coconut source)
                return None  #128 (line in Coconut source)
            _coconut.must_not_be_text(_coconut.matched_text((state,)))  #129 (line in Coconut source)
            _coconut_case_item_0 = state  #129 (line in Coconut source)
            if _coconut.bool():  #129 (line in Coconut source)
                assert _coconut.isinstance(_coconut_case_item_0, _coconut.abc.Sequence)  #129 (line in Coconut source)
                assert _coconut.len(_coconut_case_item_0) == 3  #129 (line in Coconut source)
                _coconut_case_item_1 = _coconut_case_item_0[0]  # pyright: ignore[reportGeneralTypeIssues]  #129 (line in Coconut source)
                _coconut_case_item_2 = _coconut_case_item_0[1]  # pyright: ignore[reportGeneralTypeIssues]  #129 (line in Coconut source)
                return ((_coconut_where_x1_0, _coconut_where_y1_0), None)  #129 (line in Coconut source)
            _coconut.must_not_be_text(_coconut.matched_text((state,)))  #130 (line in Coconut source)
            if _coconut.isinstance(state, _coconut.abc.Sequence) and _coconut.len(state) == 3:  #130 (line in Coconut source)
                x = state[0]  # pyright: ignore[reportGeneralTypeIssues]  #130 (line in Coconut source)
                y = state[1]  # pyright: ignore[reportGeneralTypeIssues]  #130 (line in Coconut source)
                err = state[2]  # pyright: ignore[reportGeneralTypeIssues]  #130 (line in Coconut source)
                _coconut_where_right_0 = 2 * err >= _coconut_where_dy_0  #138 (line in Coconut source)
                _coconut_where_down_0 = 2 * err <= _coconut_where_dx_0  #139 (line in Coconut source)


                return ((x, y), (  #131 (line in Coconut source)
                        x + _coconut_where_sx_0 * _coconut_where_right_0, y + _coconut_where_sy_0 * _coconut_where_down_0, err + _coconut_where_dy_0 * _coconut_where_right_0 + _coconut_where_dx_0 * _coconut_where_down_0))  #133 (line in Coconut source)

            raise _coconut.NotImplementedError  #126 (line in Coconut source)
    else:  #126 (line in Coconut source)
        @_coconut_match_params('1 state', {"state": '_coconut.typing.Optional[(_coconut.typing.Tuple[int, int, int])]', "return": '_coconut.typing.Optional[(_coconut.typing.Tuple[(_coconut.typing.Tuple[int, int]), _coconut.typing.Optional[(_coconut.typing.Tuple[int, int, int])]])]'}, closure={"_coconut": lambda: _coconut, "int": lambda: int})  #126 (line in Coconut source)
        def _coconut_where__step_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #126 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  #126 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #126 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #126 (line in Coconut source)
            if not _coconut_match_check_0:  #128 (line in Coconut source)
                if _coconut_match_args_len == 1:  #128 (line in Coconut source)
                    if _coconut_match_args[0] is None:  #128 (line in Coconut source)
                        if not _coconut_match_kwargs:  #128 (line in Coconut source)
                            _coconut_match_check_0 = True  #128 (line in Coconut source)
                if _coconut_match_check_0:  #128 (line in Coconut source)

                    return None  #128 (line in Coconut source)

            if not _coconut_match_check_0:  #129 (line in Coconut source)
                if not TYPE_CHECKING:  #129 (line in Coconut source)
                    _coconut_case_fact_0 = (_coconut.len(_coconut_match_args[0]) if (_coconut.isinstance(_coconut_match_args[0], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[0], _coconut.list) or _coconut.isinstance(_coconut_match_args[0], _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_args[0], "ndim", 1) != 0)) else -1) if _coconut_match_args_len == 1 else -1  #129 (line in Coconut source)
                if TYPE_CHECKING or _coconut_case_fact_0 == 3:  #129 (line in Coconut source)
                    if _coconut_match_args_len == 1:  #129 (line in Coconut source)
                        _coconut_match_temp_0 = _coconut_match_args[0]  #129 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_0) == 3) and (_coconut_match_temp_0[0] == _coconut_where_x1_0) and (_coconut_match_temp_0[1] == _coconut_where_y1_0):  #129 (line in Coconut source)
                            if not _coconut_match_kwargs:  #129 (line in Coconut source)
                                _coconut_match_check_0 = True  #129 (line in Coconut source)
                    if _coconut_match_check_0:  #129 (line in Coconut source)
                        if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #129 (line in Coconut source)
                            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case((==x1, ==y1, _))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #129 (line in Coconut source)

                        return ((_coconut_where_x1_0, _coconut_where_y1_0), None)  #129 (line in Coconut source)

            if not _coconut_match_check_0:  #130 (line in Coconut source)
                if TYPE_CHECKING or _coconut_case_fact_0 == 3:  #131 (line in Coconut source)
                    if _coconut_match_args_len == 1:  #130 (line in Coconut source)
                        _coconut_match_temp_1 = _coconut_match_args[0]  #130 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list) or _coconut.isinstance(_coconut_match_temp_1, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_1, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_1) == 3):  #130 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_1[0]  #130 (line in Coconut source)
                            _coconut_match_set_name_y = _coconut_match_temp_1[1]  #130 (line in Coconut source)
                            _coconut_match_set_name_err = _coconut_match_temp_1[2]  #130 (line in Coconut source)
                            if not _coconut_match_kwargs:  #130 (line in Coconut source)
                                _coconut_match_check_0 = True  #130 (line in Coconut source)
                    if _coconut_match_check_0:  #130 (line in Coconut source)
                        x = _coconut_match_set_name_x  #130 (line in Coconut source)
                        y = _coconut_match_set_name_y  #130 (line in Coconut source)
                        err = _coconut_match_set_name_err  #130 (line in Coconut source)
                        if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_1, _coconut.str_like_types)):  #130 (line in Coconut source)
                            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case((x, y, err))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #130 (line in Coconut source)

                        _coconut_where_right_0 = 2 * err >= _coconut_where_dy_0  #138 (line in Coconut source)
                        _coconut_where_down_0 = 2 * err <= _coconut_where_dx_0  #139 (line in Coconut source)


                        return ((x, y), (  #131 (line in Coconut source)
                                x + _coconut_where_sx_0 * _coconut_where_right_0, y + _coconut_where_sy_0 * _coconut_where_down_0, err + _coconut_where_dy_0 * _coconut_where_right_0 + _coconut_where_dx_0 * _coconut_where_down_0))  #133 (line in Coconut source)


            if _coconut_match_check_0 is False:  #126 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def _step', _coconut_match_args, _coconut_match_kwargs)  #126 (line in Coconut source)




    return _coconut_tail_call_of(unfold)(_coconut_where__step_0, (_coconut_where_x0_0, _coconut_where_y0_0, _coconut_where_dx_0 + _coconut_where_dy_0))  #118 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(line)  #116 (line in Coconut source)


def toBit(ry: int, rx: int) -> int:  #142 (line in Coconut source)
    """
    toBit :: Int -> Int -> Int
    -- which of braille's dots is in a row and a column
    """  #146 (line in Coconut source)
    return _BITS[rx][ry]  #147 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toBit)  #142 (line in Coconut source)


_BITS = ((1, 2, 4, 64), (8, 16, 32, 128))  #150 (line in Coconut source)


@_coconut_tco  #153 (line in Coconut source)
def dotCells(dots: _coconut.typing.Iterable[Dot]) -> T.Mapping[(_coconut.typing.Tuple[int, int]), Cell]:  #153 (line in Coconut source)
    """The characters that dots make together, each in the color of its last one."""  #154 (line in Coconut source)
    return _coconut_tail_call_of(frozendict)({  #155 (line in Coconut source)
            place: (chr(0x2800 + bits), color)  #157 (line in Coconut source)
            for place, (bits, color) in collectby(  #158 (line in Coconut source)
                lambda dot: (dot[0] // 2, dot[1] // 4),  #159 (line in Coconut source)
                dots,  #160 (line in Coconut source)
                lambda dot: (toBit(dot[1] % 4, dot[0] % 2), dot[2]),  #161 (line in Coconut source)
                reduce_func=lambda old, new: (  #162 (line in Coconut source)
                    old[0] | new[0],  #163 (line in Coconut source)
                    new[1] if (isinstance)(new[1], Just) else old[1])  #164 (line in Coconut source)
            ).items()})  #166 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(dotCells)  #153 (line in Coconut source)


def renderCanvas(canvas: Canvas) -> str:  #171 (line in Coconut source)
    """
    renderCanvas :: Canvas -> Text
    """  #174 (line in Coconut source)
    return "".join([row + "\n" for row in canvasRows(canvas)])  #175 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(renderCanvas)  #171 (line in Coconut source)


def canvasRows(canvas: Canvas) -> T.List[str]:  #178 (line in Coconut source)
    """Each line of a canvas."""  #179 (line in Coconut source)
    _coconut_where_cells_0 = dotCells(canvas.dots)  #184 (line in Coconut source)


    return [  #180 (line in Coconut source)
        renderCells([_coconut_where_cells_0.get((x, y), _BLANK) for x in range(canvas.cW)])  #181 (line in Coconut source)
        for y in range(canvas.cH)]  #182 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(canvasRows)  #178 (line in Coconut source)


def renderCells(cells: _coconut.typing.Iterable[Cell]) -> str:  #187 (line in Coconut source)
    """Characters, each with its own color."""  #188 (line in Coconut source)
    return "".join([paint(color.x, ch) if (isinstance)(color, Just) else ch for ch, color in cells])  #189 (line in Coconut source)


# Scenes


if not TYPE_CHECKING: _coconut_lazy_annotate_def(renderCells)  #187 (line in Coconut source)


class _Char(_coconut.NamedTuple("_Char", [("char", 'str'), ("color", 'Maybe[Color]'), ("axis", 'bool')])):  #195 (line in Coconut source)
    __slots__ = ()  #195 (line in Coconut source)
    _coconut_is_data = True  #195 (line in Coconut source)
    __match_args__ = ('char', 'color', 'axis')  #195 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #195 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #195 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #195 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #195 (line in Coconut source)
    def __eq__(self, other):  #195 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #195 (line in Coconut source)
    def __hash__(self):  #195 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #195 (line in Coconut source)
    if not TYPE_CHECKING:  #195 (line in Coconut source)
        char: str  #195 (line in Coconut source)
        color: Maybe[Color]  #195 (line in Coconut source)
        axis: bool  #195 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #195 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #195 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #195 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #195 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #195 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (char, color, axis,) = _coconut.data_field_getters(3)  #195 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #195 (line in Coconut source)
    def __new__(cls, char: str, color: Maybe[Color], axis: bool=False):  #195 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (char, color, axis))  #195 (line in Coconut source)
    if not TYPE_CHECKING:  #195 (line in Coconut source)
        _coconut_data_defaults = {2: __new__.__defaults__[0]}  #195 (line in Coconut source)
        _field_defaults = {"axis": __new__.__defaults__[0]}  #195 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('char', 'color', 'axis'))  #195 (line in Coconut source)


class _Drawn(_coconut.NamedTuple("_Drawn", [("chars", '_coconut.typing.Sequence[(_coconut.typing.Tuple[(_coconut.typing.Tuple[int, int]), _Char])]'), ("dots", '_coconut.typing.Sequence[Dot]')])):  #198 (line in Coconut source)
    """What a mark is in a terminal: characters, and dots behind them."""  #199 (line in Coconut source)


    __slots__ = ()  #198 (line in Coconut source)
    _coconut_is_data = True  #198 (line in Coconut source)
    __match_args__ = ('chars', 'dots')  #198 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #198 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #198 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #198 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #198 (line in Coconut source)
    def __eq__(self, other):  #198 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #198 (line in Coconut source)
    def __hash__(self):  #198 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #198 (line in Coconut source)
    if not TYPE_CHECKING:  #198 (line in Coconut source)
        chars: _coconut.typing.Sequence[(_coconut.typing.Tuple[(_coconut.typing.Tuple[int, int]), _Char])]  #198 (line in Coconut source)
        dots: _coconut.typing.Sequence[Dot]  #198 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #198 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #198 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #198 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #198 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #198 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (chars, dots,) = _coconut.data_field_getters(2)  #198 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #198 (line in Coconut source)
    def __new__(cls, chars: _coconut.typing.Sequence[(_coconut.typing.Tuple[(_coconut.typing.Tuple[int, int]), _Char])]=(), dots: _coconut.typing.Sequence[Dot]=()):  #198 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (chars, dots))  #198 (line in Coconut source)
    if not TYPE_CHECKING:  #198 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1]}  #198 (line in Coconut source)
        _field_defaults = {"chars": __new__.__defaults__[0], "dots": __new__.__defaults__[1]}  #198 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('chars', 'dots'))  #198 (line in Coconut source)

def renderScene(scene: Scene) -> str:  #202 (line in Coconut source)
    """
    renderScene :: Scene -> Text
    """  #205 (line in Coconut source)
    _coconut_where_w_1 = max(1, math.ceil(scene.sceneWidth / pxPerChar))  #210 (line in Coconut source)
    _coconut_where_h_1 = max(1, math.ceil(scene.sceneHeight / pxPerLine))  #211 (line in Coconut source)
    _coconut_where_drawn_0 = [_draw(_coconut_where_w_1, _coconut_where_h_1, 0, 0, mark) for mark in scene.sceneMarks]  #212 (line in Coconut source)
    _coconut_where_chars_0 = collectby(_coconut.operator.itemgetter((0)),  #213 (line in Coconut source)
        [c for d in _coconut_where_drawn_0 for c in d.chars], _coconut.operator.itemgetter((1)), reduce_func=_over)  #214 (line in Coconut source)
    _coconut_where_dots_0 = dotCells(  #216 (line in Coconut source)
        ((x, y, c)  #217 (line in Coconut source)
        for d in  #218 (line in Coconut source)
        _coconut_where_drawn_0 for x, y, c in d.dots  #219 (line in Coconut source)
        if 0 <= x < _coconut_where_w_1 * 2 and 0 <= y < _coconut_where_h_1 * 4))  #220 (line in Coconut source)


    return "".join(  #206 (line in Coconut source)
        [_runs([_cell(_coconut_where_chars_0.get((x, y)), _coconut_where_dots_0.get((x, y))) for x in range(_coconut_where_w_1)]) + "\n"  #207 (line in Coconut source)
        for y in range(_coconut_where_h_1)])  #208 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(renderScene)  #202 (line in Coconut source)


if TYPE_CHECKING:  #224 (line in Coconut source)
    def _cell(char: _coconut.typing.Optional[_Char], dots: _coconut.typing.Optional[Cell]) -> Cell:  #224 (line in Coconut source)
        """A character, or else the dots at its place."""  #224 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #224 (line in Coconut source)
            if char is None or _coconut.isinstance(char, _Char):  #224 (line in Coconut source)
                pass  #224 (line in Coconut source)
            else:  #224 (line in Coconut source)
                _coconut.match_must_be_total(char)  #224 (line in Coconut source)
        _coconut_case_fields_0 = _coconut_match_fields(None, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #229 (line in Coconut source)
        if char is None and dots is None:  #227 (line in Coconut source)
            return _BLANK  #227 (line in Coconut source)
        if char is None:  #228 (line in Coconut source)
            _coconut_case_dots_0 = _coconut_sentinel  #228 (line in Coconut source)
            return T.cast(T.Any, _coconut_case_dots_0)  #228 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #229 (line in Coconut source)
        if _coconut.isinstance(char, _Char) and char.char == " " and _coconut.is_instance(char.color, _coconut_case_instance_0) and _coconut.bool():  #229 (line in Coconut source)
            if dots is not None:  #229 (line in Coconut source)
                return dots  #229 (line in Coconut source)
        if _coconut.isinstance(char, _Char):  #230 (line in Coconut source)
            ch = char.char  #230 (line in Coconut source)
            color = char.color  #230 (line in Coconut source)
            return (ch, color)  #230 (line in Coconut source)


        raise _coconut.NotImplementedError  #224 (line in Coconut source)
else:  #224 (line in Coconut source)
    @_coconut_match_params('1 char, dots', {"char": '_coconut.typing.Optional[_Char]', "dots": '_coconut.typing.Optional[Cell]', "return": 'Cell'})  #224 (line in Coconut source)
    def _cell(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #224 (line in Coconut source)
        """A character, or else the dots at its place."""  #224 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #224 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #224 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #224 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #224 (line in Coconut source)
        if not _coconut_match_check_1:  #227 (line in Coconut source)
            if _coconut_match_args_len == 2:  #227 (line in Coconut source)
                if (_coconut_match_args[0] is None) and (_coconut_match_args[1] is None):  #227 (line in Coconut source)
                    if not _coconut_match_kwargs:  #227 (line in Coconut source)
                        _coconut_match_check_1 = True  #227 (line in Coconut source)
            if _coconut_match_check_1:  #227 (line in Coconut source)

                return _BLANK  #227 (line in Coconut source)

        if not _coconut_match_check_1:  #228 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #228 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("dots" in _coconut_match_kwargs)):  #228 (line in Coconut source)
                if _coconut_match_args[0] is None:  #228 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("dots")  #228 (line in Coconut source)
                    _coconut_match_set_name_dots = _coconut_match_temp_2  #228 (line in Coconut source)
                    if not _coconut_match_kwargs:  #228 (line in Coconut source)
                        _coconut_match_check_1 = True  #228 (line in Coconut source)
            if _coconut_match_check_1:  #228 (line in Coconut source)
                dots = _coconut_match_set_name_dots  #228 (line in Coconut source)

                return T.cast(T.Any, dots)  #228 (line in Coconut source)

        if not _coconut_match_check_1:  #229 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #229 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("dots" in _coconut_match_kwargs)):  #229 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0]  #229 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("dots")  #229 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_3, _Char):  #229 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_temp_3 if _coconut_type(_coconut_match_temp_3) is _Char and _coconut.len(_coconut_match_temp_3) == 3 else _coconut_match_data_fields(_coconut_match_temp_3, _Char, '_Char', 3)  #229 (line in Coconut source)
                    _coconut_match_set_name_dots = _coconut_match_temp_4  #229 (line in Coconut source)
                    if (_coconut_match_temp_5 is not None) and (_coconut_match_temp_5[0] == " "):  #229 (line in Coconut source)
                        _coconut_match_temp_6 = _coconut_match_temp_5[1]  #229 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_6, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #229 (line in Coconut source)
                            _coconut_match_temp_7 = _coconut_match_fields(_coconut_match_temp_6, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #229 (line in Coconut source)
                            if _coconut_match_temp_7 is not None:  #229 (line in Coconut source)
                                if not _coconut_match_kwargs:  #229 (line in Coconut source)
                                    _coconut_match_check_1 = True  #229 (line in Coconut source)
                            elif not TYPE_CHECKING and _coconut_match_temp_7 is None:  #229 (line in Coconut source)
                                _coconut_match_check_1 = None  #229 (line in Coconut source)
                                _coconut_match_left_out_0 = (_coconut_match_temp_6, Nothing, 'Nothing', 0, ())  #229 (line in Coconut source)
            if _coconut_match_check_1:  #229 (line in Coconut source)
                dots = _coconut_match_set_name_dots  #229 (line in Coconut source)
                if dots is not None:  #229 (line in Coconut source)

                    return dots  #229 (line in Coconut source)
                else:  #229 (line in Coconut source)
                    _coconut_match_check_1 = False  #229 (line in Coconut source)

        if not _coconut_match_check_1:  #230 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #230 (line in Coconut source)
            if _coconut_match_args_len == 2:  #230 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0]  #230 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_8, _Char):  #230 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_temp_8 if _coconut_type(_coconut_match_temp_8) is _Char and _coconut.len(_coconut_match_temp_8) == 3 else _coconut_match_data_fields(_coconut_match_temp_8, _Char, '_Char', 3)  #230 (line in Coconut source)
                    if _coconut_match_temp_9 is not None:  #230 (line in Coconut source)
                        _coconut_match_set_name_ch = _coconut_match_temp_9[0]  #230 (line in Coconut source)
                        _coconut_match_set_name_color = _coconut_match_temp_9[1]  #230 (line in Coconut source)
                        if not _coconut_match_kwargs:  #230 (line in Coconut source)
                            _coconut_match_check_1 = True  #230 (line in Coconut source)
            if _coconut_match_check_1:  #230 (line in Coconut source)
                ch = _coconut_match_set_name_ch  #230 (line in Coconut source)
                color = _coconut_match_set_name_color  #230 (line in Coconut source)

                return (ch, color)  #230 (line in Coconut source)



        if not _coconut_match_check_1:  #224 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _cell', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_1 is None and _coconut_match_left_out_0)  #224 (line in Coconut source)




if TYPE_CHECKING:  #233 (line in Coconut source)
    def _over(old: _Char, new: _Char) -> _Char:  #233 (line in Coconut source)
        """What's there after something is written on something else, where axes join."""  #233 (line in Coconut source)

        if _coconut.isinstance(old, _Char) and _coconut.isinstance(new, _Char) and _coconut.isinstance(new.axis, _coconut.bool) and new.axis is True and _coconut.bool():  #236 (line in Coconut source)
            _coconut_case_color_0 = new.color  #236 (line in Coconut source)
            return _Char(  #236 (line in Coconut source)
                _CROSS, _coconut_case_color_0, True)  #237 (line in Coconut source)
        if _coconut.isinstance(old, _Char) and _coconut.isinstance(new, _Char) and _coconut.isinstance(new.axis, _coconut.bool) and new.axis is True and _coconut.bool():  #239 (line in Coconut source)
            _coconut_case_color_1 = new.color  #239 (line in Coconut source)
            return _Char(  #239 (line in Coconut source)
                _CROSS, _coconut_case_color_1, True)  #240 (line in Coconut source)
        if _coconut.isinstance(old, _Char) and _coconut.isinstance(new, _Char) and _coconut.isinstance(new.axis, _coconut.bool) and new.axis is True and _coconut.bool():  #242 (line in Coconut source)
            _coconut_case_color_2 = new.color  #242 (line in Coconut source)
            return _Char(_CROSS, _coconut_case_color_2, True)  #242 (line in Coconut source)
        return new  #243 (line in Coconut source)


else:  #233 (line in Coconut source)
    @_coconut_match_params('1 old, new', {"old": '_Char', "new": '_Char', "return": '_Char'})  #233 (line in Coconut source)
    def _over(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #233 (line in Coconut source)
        """What's there after something is written on something else, where axes join."""  #233 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #233 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #233 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #233 (line in Coconut source)
        if not _coconut_match_check_2:  #236 (line in Coconut source)
            if not TYPE_CHECKING:  #236 (line in Coconut source)
                _coconut_case_fact_1 = (_coconut.isinstance(_coconut_match_args[0], _Char)) if _coconut_match_args_len == 2 else False  #236 (line in Coconut source)
                _coconut_case_fact_2 = (_coconut.isinstance(_coconut_match_args[1], _Char)) if _coconut_case_fact_1 else False  #236 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_2:  #236 (line in Coconut source)
                if _coconut_match_args_len == 2:  #236 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_args[0]  #236 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_args[1]  #236 (line in Coconut source)
                    if ((not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_10, _Char))) and ((not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_11, _Char))):  #236 (line in Coconut source)
                        _coconut_match_temp_12 = _coconut_match_temp_10 if _coconut_type(_coconut_match_temp_10) is _Char and _coconut.len(_coconut_match_temp_10) == 3 else _coconut_match_data_fields(_coconut_match_temp_10, _Char, '_Char', 3)  #236 (line in Coconut source)
                        _coconut_match_temp_13 = _coconut_match_temp_11 if _coconut_type(_coconut_match_temp_11) is _Char and _coconut.len(_coconut_match_temp_11) == 3 else _coconut_match_data_fields(_coconut_match_temp_11, _Char, '_Char', 3)  #236 (line in Coconut source)
                        if (_coconut_match_temp_12 is not None) and (_coconut_match_temp_12[0] == _ROW) and (_coconut_match_temp_13 is not None) and (_coconut_match_temp_13[0] == _COLUMN) and (_coconut_match_temp_13[2] == True):  #236 (line in Coconut source)
                            _coconut_match_set_name_color = _coconut_match_temp_13[1]  #236 (line in Coconut source)
                            if not _coconut_match_kwargs:  #236 (line in Coconut source)
                                _coconut_match_check_2 = True  #236 (line in Coconut source)
                if _coconut_match_check_2:  #236 (line in Coconut source)
                    color = _coconut_match_set_name_color  #236 (line in Coconut source)

                    return _Char(  #236 (line in Coconut source)
                        _CROSS, color, True)  #237 (line in Coconut source)

        if not _coconut_match_check_2:  #239 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_2:  #239 (line in Coconut source)
                if _coconut_match_args_len == 2:  #239 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_args[0]  #239 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_args[1]  #239 (line in Coconut source)
                    if ((not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_14, _Char))) and ((not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_15, _Char))):  #239 (line in Coconut source)
                        _coconut_match_temp_16 = _coconut_match_temp_14 if _coconut_type(_coconut_match_temp_14) is _Char and _coconut.len(_coconut_match_temp_14) == 3 else _coconut_match_data_fields(_coconut_match_temp_14, _Char, '_Char', 3)  #239 (line in Coconut source)
                        _coconut_match_temp_17 = _coconut_match_temp_15 if _coconut_type(_coconut_match_temp_15) is _Char and _coconut.len(_coconut_match_temp_15) == 3 else _coconut_match_data_fields(_coconut_match_temp_15, _Char, '_Char', 3)  #239 (line in Coconut source)
                        if (_coconut_match_temp_16 is not None) and (_coconut_match_temp_16[0] == _COLUMN) and (_coconut_match_temp_17 is not None) and (_coconut_match_temp_17[0] == _ROW) and (_coconut_match_temp_17[2] == True):  #239 (line in Coconut source)
                            _coconut_match_set_name_color = _coconut_match_temp_17[1]  #239 (line in Coconut source)
                            if not _coconut_match_kwargs:  #239 (line in Coconut source)
                                _coconut_match_check_2 = True  #239 (line in Coconut source)
                if _coconut_match_check_2:  #239 (line in Coconut source)
                    color = _coconut_match_set_name_color  #239 (line in Coconut source)

                    return _Char(  #239 (line in Coconut source)
                        _CROSS, color, True)  #240 (line in Coconut source)

        if not _coconut_match_check_2:  #242 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_2:  #242 (line in Coconut source)
                if _coconut_match_args_len == 2:  #242 (line in Coconut source)
                    _coconut_match_temp_18 = _coconut_match_args[0]  #242 (line in Coconut source)
                    _coconut_match_temp_19 = _coconut_match_args[1]  #242 (line in Coconut source)
                    if ((not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_18, _Char))) and ((not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_19, _Char))):  #242 (line in Coconut source)
                        _coconut_match_temp_20 = _coconut_match_temp_18 if _coconut_type(_coconut_match_temp_18) is _Char and _coconut.len(_coconut_match_temp_18) == 3 else _coconut_match_data_fields(_coconut_match_temp_18, _Char, '_Char', 3)  #242 (line in Coconut source)
                        _coconut_match_temp_21 = _coconut_match_temp_19 if _coconut_type(_coconut_match_temp_19) is _Char and _coconut.len(_coconut_match_temp_19) == 3 else _coconut_match_data_fields(_coconut_match_temp_19, _Char, '_Char', 3)  #242 (line in Coconut source)
                        if (_coconut_match_temp_20 is not None) and (_coconut_match_temp_20[0] == _CROSS) and (_coconut_match_temp_21 is not None) and (_coconut_match_temp_21[2] == True):  #242 (line in Coconut source)
                            _coconut_match_set_name_color = _coconut_match_temp_21[1]  #242 (line in Coconut source)
                            if not _coconut_match_kwargs:  #242 (line in Coconut source)
                                _coconut_match_check_2 = True  #242 (line in Coconut source)
                if _coconut_match_check_2:  #242 (line in Coconut source)
                    color = _coconut_match_set_name_color  #242 (line in Coconut source)

                    return _Char(_CROSS, color, True)  #242 (line in Coconut source)

        if not _coconut_match_check_2:  #243 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("new" in _coconut_match_kwargs)):  #243 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("new")  #243 (line in Coconut source)
                _coconut_match_set_name_new = _coconut_match_temp_22  #243 (line in Coconut source)
                if not _coconut_match_kwargs:  #243 (line in Coconut source)
                    _coconut_match_check_2 = True  #243 (line in Coconut source)
            if _coconut_match_check_2:  #243 (line in Coconut source)
                new = _coconut_match_set_name_new  #243 (line in Coconut source)

                return new  #243 (line in Coconut source)



        if _coconut_match_check_2 is False:  #233 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _over', _coconut_match_args, _coconut_match_kwargs)  #233 (line in Coconut source)




_ROW = "─"  #246 (line in Coconut source)
_COLUMN = "│"  #247 (line in Coconut source)
_CROSS = "┼"  #248 (line in Coconut source)


def _runs(cells: _coconut.typing.Sequence[Cell]) -> str:  #251 (line in Coconut source)
    """A line, with codes only where its color changes (which blanks don't need)."""  #252 (line in Coconut source)
    return "".join(  #253 (line in Coconut source)
        [text if not isinstance(color, Just) or text.isspace() else ansiOn(  #254 (line in Coconut source)
            color.x  #255 (line in Coconut source)
        ) + text + ansiOff  #256 (line in Coconut source)
        for color, run in groupby(  #257 (line in Coconut source)
            zip(  #258 (line in Coconut source)
                cells,  #259 (line in Coconut source)
                scan(  #260 (line in Coconut source)
                    lambda old, new: old if new == nothing else new, [c for _, c in cells])),  #261 (line in Coconut source)
            key=_coconut.operator.itemgetter((1)))  #264 (line in Coconut source)
        for text in ["".join([cell[0] for cell, _coconut_comp__ in run]),]])  #266 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_runs)  #251 (line in Coconut source)


if TYPE_CHECKING:  #270 (line in Coconut source)
    @_coconut_tco  #270 (line in Coconut source)
    def _draw(w: int, h: int, dx: float, dy: float, mark: Mark) -> _Drawn:  #270 (line in Coconut source)
        """A mark, in a terminal of a size, moved by so many pixels."""  #270 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #270 (line in Coconut source)
            if _coconut.isinstance(mark, _coconut.unhandled_data_type(MCircle, 3)[0] or MCircle) or _coconut.isinstance(mark, _coconut.unhandled_data_type(MPolyline, 2)[0] or MPolyline) or _coconut.isinstance(mark, _coconut.unhandled_data_type(MPolygon, 2)[0] or MPolygon) or _coconut.isinstance(mark, _coconut.unhandled_data_type(MPath, 2)[0] or MPath) or _coconut.isinstance(mark, _coconut.unhandled_data_type(MGroup, 1)[0] or MGroup) or _coconut.isinstance(mark, _coconut.unhandled_data_type(MTranslate, 3)[0] or MTranslate) or _coconut.isinstance(mark, _coconut.unhandled_data_type(MRect, 2)[0] or MRect) and (_coconut.isinstance(mark, _coconut.unhandled_data_type(MText, 3)[0] or MText) or _coconut.isinstance(mark, _coconut.unhandled_data_type(MAxisLine, 3)[0] or MAxisLine) or _coconut.isinstance(mark, _coconut.unhandled_data_type(MArc, 5)[0] or MArc)) or _coconut.isinstance(mark, _coconut.unhandled_data_type(MText, 3)[0] or MText) and (_coconut.isinstance(mark, _coconut.unhandled_data_type(MAxisLine, 3)[0] or MAxisLine) or _coconut.isinstance(mark, _coconut.unhandled_data_type(MArc, 5)[0] or MArc)) or _coconut.isinstance(mark, _coconut.unhandled_data_type(MAxisLine, 3)[0] or MAxisLine) and _coconut.isinstance(mark, _coconut.unhandled_data_type(MArc, 5)[0] or MArc):  #270 (line in Coconut source)
                pass  #270 (line in Coconut source)
            elif _coconut.isinstance(mark, _coconut.unhandled_data_type(MRect, 2)[0] or MRect):  #270 (line in Coconut source)
                _coconut.match_unhandled(mark)  #270 (line in Coconut source)
                _coconut_exhaustiveness_field_0 = _coconut.data_fields_tuple(_coconut.fields_of(MRect)(mark))[0]  #270 (line in Coconut source)
                if _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.unhandled_data_type(Rect, 4)[0] or Rect):  #270 (line in Coconut source)
                    pass  #270 (line in Coconut source)
                else:  #270 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_exhaustiveness_field_0)  #270 (line in Coconut source)
            elif _coconut.isinstance(mark, _coconut.unhandled_data_type(MText, 3)[0] or MText):  #270 (line in Coconut source)
                _coconut.match_unhandled(mark)  #270 (line in Coconut source)
                _coconut_exhaustiveness_field_1 = _coconut.data_fields_tuple(_coconut.fields_of(MText)(mark))[0]  #270 (line in Coconut source)
                if _coconut.isinstance(_coconut_exhaustiveness_field_1, _coconut.unhandled_data_type(Point, 2)[0] or Point):  #270 (line in Coconut source)
                    pass  #270 (line in Coconut source)
                else:  #270 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_exhaustiveness_field_1)  #270 (line in Coconut source)
            elif _coconut.isinstance(mark, _coconut.unhandled_data_type(MAxisLine, 3)[0] or MAxisLine):  #270 (line in Coconut source)
                _coconut.match_unhandled(mark)  #270 (line in Coconut source)
                _coconut_exhaustiveness_field_2 = _coconut.data_fields_tuple(_coconut.fields_of(MAxisLine)(mark))[0]  #270 (line in Coconut source)
                _coconut_exhaustiveness_field_3 = _coconut.data_fields_tuple(_coconut.fields_of(MAxisLine)(mark))[1]  #270 (line in Coconut source)
                if _coconut.isinstance(_coconut_exhaustiveness_field_2, _coconut.unhandled_data_type(Point, 2)[0] or Point):  #270 (line in Coconut source)
                    if _coconut.isinstance(_coconut_exhaustiveness_field_3, _coconut.unhandled_data_type(Point, 2)[0] or Point):  #270 (line in Coconut source)
                        pass  #270 (line in Coconut source)
                    else:  #270 (line in Coconut source)
                        _coconut.match_must_be_total(_coconut_exhaustiveness_field_3)  #270 (line in Coconut source)
                else:  #270 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_exhaustiveness_field_2)  #270 (line in Coconut source)
            elif _coconut.isinstance(mark, _coconut.unhandled_data_type(MArc, 5)[0] or MArc):  #270 (line in Coconut source)
                _coconut.match_unhandled(mark)  #270 (line in Coconut source)
                _coconut_exhaustiveness_field_4 = _coconut.data_fields_tuple(_coconut.fields_of(MArc)(mark))[0]  #270 (line in Coconut source)
                if _coconut.isinstance(_coconut_exhaustiveness_field_4, _coconut.unhandled_data_type(Point, 2)[0] or Point):  #270 (line in Coconut source)
                    pass  #270 (line in Coconut source)
                else:  #270 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_exhaustiveness_field_4)  #270 (line in Coconut source)
            else:  #270 (line in Coconut source)
                _coconut.match_must_be_total(mark)  #270 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, MRect, 'MRect', 2)  # type: _coconut_matched_fields  #273 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, Rect, 'Rect', 4)  # type: _coconut_matched_fields  #273 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, MText, 'MText', 3)  # type: _coconut_matched_fields  #281 (line in Coconut source)
        _coconut_case_fields_4 = _coconut_match_fields(None, Point, 'Point', 2)  # type: _coconut_matched_fields  #281 (line in Coconut source)
        _coconut_case_fields_5 = _coconut_match_fields(None, MCircle, 'MCircle', 3)  # type: _coconut_matched_fields  #291 (line in Coconut source)
        _coconut_case_fields_6 = _coconut_match_fields(None, MPolyline, 'MPolyline', 2)  # type: _coconut_matched_fields  #303 (line in Coconut source)
        _coconut_case_fields_7 = _coconut_match_fields(None, MPolygon, 'MPolygon', 2)  # type: _coconut_matched_fields  #312 (line in Coconut source)
        _coconut_case_fields_8 = _coconut_match_fields(None, MAxisLine, 'MAxisLine', 3)  # type: _coconut_matched_fields  #314 (line in Coconut source)
        _coconut_case_fields_9 = _coconut_match_fields(None, Point, 'Point', 2)  # type: _coconut_matched_fields  #314 (line in Coconut source)
        _coconut_case_fields_10 = _coconut_match_fields(None, MArc, 'MArc', 5)  # type: _coconut_matched_fields  #321 (line in Coconut source)
        _coconut_case_fields_11 = _coconut_match_fields(None, Point, 'Point', 2)  # type: _coconut_matched_fields  #321 (line in Coconut source)
        _coconut_case_fields_12 = _coconut_match_fields(None, MPath, 'MPath', 2)  # type: _coconut_matched_fields  #336 (line in Coconut source)
        _coconut_case_fields_13 = _coconut_match_fields(None, MGroup, 'MGroup', 1)  # type: _coconut_matched_fields  #337 (line in Coconut source)
        _coconut_case_fields_14 = _coconut_match_fields(None, MTranslate, 'MTranslate', 3)  # type: _coconut_matched_fields  #338 (line in Coconut source)
        if _coconut.isinstance(mark, MRect) and _coconut.bool():  #273 (line in Coconut source)
            _coconut_case_item_3 = _coconut.data_fields_tuple(_coconut.fields_of(MRect)(mark))[0]  #273 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_3, Rect)  #273 (line in Coconut source)
            _coconut_case_x_0 = _coconut.data_fields_tuple(_coconut.fields_of(Rect)(_coconut_case_item_3))[0]  #273 (line in Coconut source)
            _coconut_case_y_0 = _coconut.data_fields_tuple(_coconut.fields_of(Rect)(_coconut_case_item_3))[1]  #273 (line in Coconut source)
            rw = _coconut.data_fields_tuple(_coconut.fields_of(Rect)(_coconut_case_item_3))[2]  #273 (line in Coconut source)
            rh = _coconut.data_fields_tuple(_coconut.fields_of(Rect)(_coconut_case_item_3))[3]  #273 (line in Coconut source)
            _coconut_case_sty_0 = _coconut.data_fields_tuple(_coconut.fields_of(MRect)(mark))[1]  #273 (line in Coconut source)
            return _Drawn(  #274 (line in Coconut source)
                chars=[  #275 (line in Coconut source)
                    ((cx, cy), _Char("█", _coconut_case_sty_0.styleFill))  #276 (line in Coconut source)
                    for cy in _between(h, pxPerLine, _coconut_case_y_0 + dy, _coconut_case_y_0 + dy + rh - 1)  #277 (line in Coconut source)
                    for cx in _between(w, pxPerChar, _coconut_case_x_0 + dx, _coconut_case_x_0 + dx + rw - 1)])  #278 (line in Coconut source)
        if _coconut.isinstance(mark, MText) and _coconut.bool():  #281 (line in Coconut source)
            _coconut_case_item_4 = _coconut.data_fields_tuple(_coconut.fields_of(MText)(mark))[0]  #281 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_4, Point)  #281 (line in Coconut source)
            _coconut_case_x_1 = _coconut.data_fields_tuple(_coconut.fields_of(Point)(_coconut_case_item_4))[0]  #281 (line in Coconut source)
            _coconut_case_y_1 = _coconut.data_fields_tuple(_coconut.fields_of(Point)(_coconut_case_item_4))[1]  #281 (line in Coconut source)
            text = _coconut.data_fields_tuple(_coconut.fields_of(MText)(mark))[1]  #281 (line in Coconut source)
            _coconut_case_sty_1 = _coconut.data_fields_tuple(_coconut.fields_of(MText)(mark))[2]  #281 (line in Coconut source)
            _coconut_where_row_0 = _at(h, pxPerLine, _coconut_case_y_1 + dy)  #289 (line in Coconut source)
            _coconut_where_start_0 = math.floor((_coconut_case_x_1 + dx) / pxPerChar) - _before(_coconut_case_sty_1.textAnchor, len(text))  #290 (line in Coconut source)
            return _Drawn(  #282 (line in Coconut source)
                chars=[  #283 (line in Coconut source)
                    ((cx, _coconut_where_row_0), _Char(ch, Just(_coconut_case_sty_1.textFill)))  #284 (line in Coconut source)
                    for cx, ch in enumerate(text, _coconut_where_start_0)  #285 (line in Coconut source)
                    if 0 <= cx < w])  #286 (line in Coconut source)

        if _coconut.isinstance(mark, MCircle):  #291 (line in Coconut source)
            at = _coconut_sentinel  #291 (line in Coconut source)
            _coconut_case_r_0 = _coconut.data_fields_tuple(_coconut.fields_of(MCircle)(mark))[1]  #291 (line in Coconut source)
            _coconut_case_sty_2 = _coconut.data_fields_tuple(_coconut.fields_of(MCircle)(mark))[2]  #291 (line in Coconut source)
            _coconut_where_cx_0, _coconut_where_cy_0 = _dot(dx, dy, at)  #300 (line in Coconut source)
            _coconut_where_rx_0 = max(1, round(_coconut_case_r_0 * 2 / pxPerChar))  #301 (line in Coconut source)
            _coconut_where_ry_0 = max(1, round(_coconut_case_r_0 * 4 / pxPerLine))  #302 (line in Coconut source)
            return _Drawn(  #292 (line in Coconut source)
                dots=[  #293 (line in Coconut source)
                    (_coconut_where_cx_0 + i, _coconut_where_cy_0 + j, _coconut_case_sty_2.styleFill)  #294 (line in Coconut source)
                    for j in range(-_coconut_where_ry_0, _coconut_where_ry_0 + 1)  #295 (line in Coconut source)
                    for i in range(-_coconut_where_rx_0, _coconut_where_rx_0 + 1)  #296 (line in Coconut source)
                    if (i / _coconut_where_rx_0)**2 + (j / _coconut_where_ry_0)**2 <= 1])  #297 (line in Coconut source)

        if _coconut.isinstance(mark, MPolyline):  #303 (line in Coconut source)
            _coconut_case_points_0 = _coconut_sentinel  #303 (line in Coconut source)
            _coconut_case_sty_3 = _coconut.data_fields_tuple(_coconut.fields_of(MPolyline)(mark))[1]  #303 (line in Coconut source)
            _coconut_where_places_0 = [_dot(dx, dy, p) for p in _coconut_case_points_0]  #311 (line in Coconut source)
            return _Drawn(  #304 (line in Coconut source)
                dots=[  #305 (line in Coconut source)
                    (x, y, _ink(_coconut_case_sty_3))  #306 (line in Coconut source)
                    for start, end in zip(_coconut_where_places_0, _coconut_where_places_0[1:])  #307 (line in Coconut source)
                    for x, y in line(start, end)])  #308 (line in Coconut source)

        if _coconut.isinstance(mark, MPolygon):  #312 (line in Coconut source)
            _coconut_case_points_1 = _coconut_sentinel  #312 (line in Coconut source)
            _coconut_case_sty_4 = _coconut.data_fields_tuple(_coconut.fields_of(MPolygon)(mark))[1]  #312 (line in Coconut source)
            return _draw(w, h, dx, dy, MPolyline((*_coconut_case_points_1, *_coconut_case_points_1[:1]), _coconut_case_sty_4))  #313 (line in Coconut source)
        if _coconut.isinstance(mark, MAxisLine) and _coconut.bool():  #314 (line in Coconut source)
            _coconut_case_item_5 = _coconut.data_fields_tuple(_coconut.fields_of(MAxisLine)(mark))[0]  #314 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_5, Point)  #314 (line in Coconut source)
            _coconut_case_item_6 = _coconut.data_fields_tuple(_coconut.fields_of(MAxisLine)(mark))[1]  #314 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_6, Point)  #314 (line in Coconut source)
            x1 = _coconut.data_fields_tuple(_coconut.fields_of(Point)(_coconut_case_item_5))[0]  #314 (line in Coconut source)
            y1 = _coconut.data_fields_tuple(_coconut.fields_of(Point)(_coconut_case_item_5))[1]  #314 (line in Coconut source)
            x2 = _coconut.data_fields_tuple(_coconut.fields_of(Point)(_coconut_case_item_6))[0]  #314 (line in Coconut source)
            y2 = _coconut.data_fields_tuple(_coconut.fields_of(Point)(_coconut_case_item_6))[1]  #314 (line in Coconut source)
            _coconut_case_sty_5 = _coconut.data_fields_tuple(_coconut.fields_of(MAxisLine)(mark))[2]  #314 (line in Coconut source)
            return _Drawn(  #315 (line in Coconut source)
                chars=[  #316 (line in Coconut source)
                    (place, _Char(ch, _coconut_case_sty_5.styleStroke, True))  #317 (line in Coconut source)
                    for place, ch in _axis(w, h, x1 + dx, y1 + dy, x2 + dx, y2 + dy)])  #318 (line in Coconut source)
        if _coconut.isinstance(mark, MArc) and _coconut.bool():  #321 (line in Coconut source)
            _coconut_case_r_1 = _coconut_sentinel  #321 (line in Coconut source)
            _coconut_case_item_7 = _coconut.data_fields_tuple(_coconut.fields_of(MArc)(mark))[0]  #321 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_7, Point)  #321 (line in Coconut source)
            _coconut_case_x_2 = _coconut.data_fields_tuple(_coconut.fields_of(Point)(_coconut_case_item_7))[0]  #321 (line in Coconut source)
            _coconut_case_y_2 = _coconut.data_fields_tuple(_coconut.fields_of(Point)(_coconut_case_item_7))[1]  #321 (line in Coconut source)
            _coconut_case_start_0 = _coconut.data_fields_tuple(_coconut.fields_of(MArc)(mark))[2]  #321 (line in Coconut source)
            _coconut_case_end_0 = _coconut.data_fields_tuple(_coconut.fields_of(MArc)(mark))[3]  #321 (line in Coconut source)
            _coconut_case_sty_6 = _coconut.data_fields_tuple(_coconut.fields_of(MArc)(mark))[4]  #321 (line in Coconut source)
            return _draw(  #322 (line in Coconut source)
                w,  #323 (line in Coconut source)
                h,  #324 (line in Coconut source)
                dx,  #325 (line in Coconut source)
                dy,  #326 (line in Coconut source)
                MPolyline([  #327 (line in Coconut source)
                        Point(_coconut_case_x_2 + _coconut_case_r_1 * math.cos(a), _coconut_case_y_2 + _coconut_case_r_1 * math.sin(a))  #329 (line in Coconut source)
                        for i in range(33)  #330 (line in Coconut source)
                        for a in [_coconut_case_start_0 + (_coconut_case_end_0 - _coconut_case_start_0) * i / 32,]], _coconut_case_sty_6))  #331 (line in Coconut source)
        if _coconut.isinstance(mark, MPath):  #336 (line in Coconut source)
            return _Drawn()  #336 (line in Coconut source)
        if _coconut.isinstance(mark, MGroup):  #337 (line in Coconut source)
            _coconut_case_marks_0 = _coconut_sentinel  #337 (line in Coconut source)
            return _draw(w, h, dx, dy, MTranslate(0, 0, _coconut_case_marks_0))  #337 (line in Coconut source)
        if _coconut.isinstance(mark, MTranslate):  #338 (line in Coconut source)
            more_x = more_y = _coconut_sentinel  #338 (line in Coconut source)
            _coconut_case_marks_1 = _coconut.data_fields_tuple(_coconut.fields_of(MTranslate)(mark))[2]  #338 (line in Coconut source)
            _coconut_where_drawn_1 = [_draw(w, h, dx + more_x, dy + more_y, mark) for mark in _coconut_case_marks_1]  #343 (line in Coconut source)


            return _Drawn(  #339 (line in Coconut source)
                [c for d in _coconut_where_drawn_1 for c in d.chars],  #340 (line in Coconut source)
                [dot for d in _coconut_where_drawn_1 for dot in d.dots])  #341 (line in Coconut source)

        raise _coconut.NotImplementedError  #270 (line in Coconut source)
else:  #270 (line in Coconut source)
    @_coconut_tco  #270 (line in Coconut source)
    @_coconut_match_params('5 w, h, dx, dy, mark', {"w": 'int', "h": 'int', "dx": 'float', "dy": 'float', "mark": 'Mark', "return": '_Drawn'})  #270 (line in Coconut source)
    def _draw(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #270 (line in Coconut source)
        """A mark, in a terminal of a size, moved by so many pixels."""  #270 (line in Coconut source)
        while True:  #270 (line in Coconut source)

            _coconut_match_check_3 = False  # type: _coconut.bool  #270 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #270 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #270 (line in Coconut source)
            if not TYPE_CHECKING:  #270 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_sentinel  #270 (line in Coconut source)
            if not _coconut_match_check_3:  #273 (line in Coconut source)
                if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (_coconut_match_args_len == 5) and ("w" not in _coconut_match_kwargs) and ("h" not in _coconut_match_kwargs) and ("dx" not in _coconut_match_kwargs) and ("dy" not in _coconut_match_kwargs):  #273 (line in Coconut source)
                    _coconut_match_set_name_w = _coconut_match_args[0]  #273 (line in Coconut source)
                    _coconut_match_set_name_h = _coconut_match_args[1]  #273 (line in Coconut source)
                    _coconut_match_set_name_dx = _coconut_match_args[2]  #273 (line in Coconut source)
                    _coconut_match_set_name_dy = _coconut_match_args[3]  #273 (line in Coconut source)
                    _coconut_match_temp_24 = _coconut_match_args[4]  #273 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_24, MRect if TYPE_CHECKING or _coconut_type(MRect) is _coconut_type else _coconut_checkable(MRect)):  #273 (line in Coconut source)
                        _coconut_match_temp_25 = _coconut_match_fields(_coconut_match_temp_24, MRect, 'MRect', 2)  # type: _coconut_matched_fields  #273 (line in Coconut source)
                        if _coconut_match_temp_25 is not None:  #273 (line in Coconut source)
                            _coconut_match_temp_26 = _coconut_match_temp_25[0]  #273 (line in Coconut source)
                            _coconut_match_set_name_sty = _coconut_match_temp_25[1]  #273 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_26, Rect if TYPE_CHECKING or _coconut_type(Rect) is _coconut_type else _coconut_checkable(Rect)):  #273 (line in Coconut source)
                                _coconut_match_temp_27 = _coconut_match_fields(_coconut_match_temp_26, Rect, 'Rect', 4)  # type: _coconut_matched_fields  #273 (line in Coconut source)
                                if _coconut_match_temp_27 is not None:  #273 (line in Coconut source)
                                    _coconut_match_set_name_x = _coconut_match_temp_27[0]  #273 (line in Coconut source)
                                    _coconut_match_set_name_y = _coconut_match_temp_27[1]  #273 (line in Coconut source)
                                    _coconut_match_set_name_rw = _coconut_match_temp_27[2]  #273 (line in Coconut source)
                                    _coconut_match_set_name_rh = _coconut_match_temp_27[3]  #273 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #273 (line in Coconut source)
                                        _coconut_match_check_3 = True  #273 (line in Coconut source)
                                elif not TYPE_CHECKING and _coconut_match_temp_27 is None:  #273 (line in Coconut source)
                                    _coconut_match_check_3 = None  #273 (line in Coconut source)
                                    _coconut_match_left_out_1 = (_coconut_match_temp_26, Rect, 'Rect', 4, ())  #273 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_25 is None:  #273 (line in Coconut source)
                            _coconut_match_check_3 = None  #273 (line in Coconut source)
                            _coconut_match_left_out_1 = (_coconut_match_temp_24, MRect, 'MRect', 2, ())  #273 (line in Coconut source)
                if _coconut_match_check_3:  #273 (line in Coconut source)
                    w = _coconut_match_set_name_w  #273 (line in Coconut source)
                    h = _coconut_match_set_name_h  #273 (line in Coconut source)
                    dx = _coconut_match_set_name_dx  #273 (line in Coconut source)
                    dy = _coconut_match_set_name_dy  #273 (line in Coconut source)
                    x = _coconut_match_set_name_x  #273 (line in Coconut source)
                    y = _coconut_match_set_name_y  #273 (line in Coconut source)
                    rw = _coconut_match_set_name_rw  #273 (line in Coconut source)
                    rh = _coconut_match_set_name_rh  #273 (line in Coconut source)
                    sty = _coconut_match_set_name_sty  #273 (line in Coconut source)

                    return _Drawn(  #274 (line in Coconut source)
                        chars=[  #275 (line in Coconut source)
                            ((cx, cy), _Char("█", sty.styleFill))  #276 (line in Coconut source)
                            for cy in _between(h, pxPerLine, y + dy, y + dy + rh - 1)  #277 (line in Coconut source)
                            for cx in _between(w, pxPerChar, x + dx, x + dx + rw - 1)])  #278 (line in Coconut source)

            if not _coconut_match_check_3:  #281 (line in Coconut source)
                if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (_coconut_match_args_len == 5) and ("w" not in _coconut_match_kwargs) and ("h" not in _coconut_match_kwargs) and ("dx" not in _coconut_match_kwargs) and ("dy" not in _coconut_match_kwargs):  #281 (line in Coconut source)
                    _coconut_match_set_name_w = _coconut_match_args[0]  #281 (line in Coconut source)
                    _coconut_match_set_name_h = _coconut_match_args[1]  #281 (line in Coconut source)
                    _coconut_match_set_name_dx = _coconut_match_args[2]  #281 (line in Coconut source)
                    _coconut_match_set_name_dy = _coconut_match_args[3]  #281 (line in Coconut source)
                    _coconut_match_temp_28 = _coconut_match_args[4]  #281 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_28, MText if TYPE_CHECKING or _coconut_type(MText) is _coconut_type else _coconut_checkable(MText)):  #281 (line in Coconut source)
                        _coconut_match_temp_29 = _coconut_match_fields(_coconut_match_temp_28, MText, 'MText', 3)  # type: _coconut_matched_fields  #281 (line in Coconut source)
                        if _coconut_match_temp_29 is not None:  #281 (line in Coconut source)
                            _coconut_match_temp_30 = _coconut_match_temp_29[0]  #281 (line in Coconut source)
                            _coconut_match_set_name_text = _coconut_match_temp_29[1]  #281 (line in Coconut source)
                            _coconut_match_set_name_sty = _coconut_match_temp_29[2]  #281 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_30, Point if TYPE_CHECKING or _coconut_type(Point) is _coconut_type else _coconut_checkable(Point)):  #281 (line in Coconut source)
                                _coconut_match_temp_23 = _coconut_match_fields(_coconut_match_temp_30, Point, 'Point', 2)  # type: _coconut_matched_fields  #281 (line in Coconut source)
                                if _coconut_match_temp_23 is not None:  #281 (line in Coconut source)
                                    _coconut_match_set_name_x = _coconut_match_temp_23[0]  #281 (line in Coconut source)
                                    _coconut_match_set_name_y = _coconut_match_temp_23[1]  #281 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #281 (line in Coconut source)
                                        _coconut_match_check_3 = True  #281 (line in Coconut source)
                                elif not TYPE_CHECKING and _coconut_match_temp_23 is None:  #281 (line in Coconut source)
                                    _coconut_match_check_3 = None  #281 (line in Coconut source)
                                    _coconut_match_left_out_1 = (_coconut_match_temp_30, Point, 'Point', 2, ())  #281 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_29 is None:  #281 (line in Coconut source)
                            _coconut_match_check_3 = None  #281 (line in Coconut source)
                            _coconut_match_left_out_1 = (_coconut_match_temp_28, MText, 'MText', 3, ())  #281 (line in Coconut source)
                if _coconut_match_check_3:  #281 (line in Coconut source)
                    w = _coconut_match_set_name_w  #281 (line in Coconut source)
                    h = _coconut_match_set_name_h  #281 (line in Coconut source)
                    dx = _coconut_match_set_name_dx  #281 (line in Coconut source)
                    dy = _coconut_match_set_name_dy  #281 (line in Coconut source)
                    x = _coconut_match_set_name_x  #281 (line in Coconut source)
                    y = _coconut_match_set_name_y  #281 (line in Coconut source)
                    text = _coconut_match_set_name_text  #281 (line in Coconut source)
                    sty = _coconut_match_set_name_sty  #281 (line in Coconut source)

                    _coconut_where_row_0 = _at(h, pxPerLine, y + dy)  #289 (line in Coconut source)
                    _coconut_where_start_0 = math.floor((x + dx) / pxPerChar) - _before(sty.textAnchor, len(text))  #290 (line in Coconut source)
                    return _Drawn(  #282 (line in Coconut source)
                        chars=[  #283 (line in Coconut source)
                            ((cx, _coconut_where_row_0), _Char(ch, Just(sty.textFill)))  #284 (line in Coconut source)
                            for cx, ch in enumerate(text, _coconut_where_start_0)  #285 (line in Coconut source)
                            if 0 <= cx < w])  #286 (line in Coconut source)


            if not _coconut_match_check_3:  #291 (line in Coconut source)
                if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (_coconut_match_args_len == 5) and ("dx" not in _coconut_match_kwargs) and ("dy" not in _coconut_match_kwargs):  #291 (line in Coconut source)
                    _coconut_match_set_name_dx = _coconut_match_args[2]  #291 (line in Coconut source)
                    _coconut_match_set_name_dy = _coconut_match_args[3]  #291 (line in Coconut source)
                    _coconut_match_temp_31 = _coconut_match_args[4]  #291 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_31, MCircle if TYPE_CHECKING or _coconut_type(MCircle) is _coconut_type else _coconut_checkable(MCircle)):  #291 (line in Coconut source)
                        _coconut_match_temp_32 = _coconut_match_fields(_coconut_match_temp_31, MCircle, 'MCircle', 3)  # type: _coconut_matched_fields  #291 (line in Coconut source)
                        if _coconut_match_temp_32 is not None:  #291 (line in Coconut source)
                            _coconut_match_set_name_at = _coconut_match_temp_32[0]  #291 (line in Coconut source)
                            _coconut_match_set_name_r = _coconut_match_temp_32[1]  #291 (line in Coconut source)
                            _coconut_match_set_name_sty = _coconut_match_temp_32[2]  #291 (line in Coconut source)
                            if not _coconut_match_kwargs:  #291 (line in Coconut source)
                                _coconut_match_check_3 = True  #291 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_32 is None:  #291 (line in Coconut source)
                            _coconut_match_check_3 = None  #291 (line in Coconut source)
                            _coconut_match_left_out_1 = (_coconut_match_temp_31, MCircle, 'MCircle', 3, ())  #291 (line in Coconut source)
                if _coconut_match_check_3:  #291 (line in Coconut source)
                    dx = _coconut_match_set_name_dx  #291 (line in Coconut source)
                    dy = _coconut_match_set_name_dy  #291 (line in Coconut source)
                    at = _coconut_match_set_name_at  #291 (line in Coconut source)
                    r = _coconut_match_set_name_r  #291 (line in Coconut source)
                    sty = _coconut_match_set_name_sty  #291 (line in Coconut source)

                    _coconut_where_cx_0, _coconut_where_cy_0 = _dot(dx, dy, at)  #300 (line in Coconut source)
                    _coconut_where_rx_0 = max(1, round(r * 2 / pxPerChar))  #301 (line in Coconut source)
                    _coconut_where_ry_0 = max(1, round(r * 4 / pxPerLine))  #302 (line in Coconut source)
                    return _Drawn(  #292 (line in Coconut source)
                        dots=[  #293 (line in Coconut source)
                            (_coconut_where_cx_0 + i, _coconut_where_cy_0 + j, sty.styleFill)  #294 (line in Coconut source)
                            for j in range(-_coconut_where_ry_0, _coconut_where_ry_0 + 1)  #295 (line in Coconut source)
                            for i in range(-_coconut_where_rx_0, _coconut_where_rx_0 + 1)  #296 (line in Coconut source)
                            if (i / _coconut_where_rx_0)**2 + (j / _coconut_where_ry_0)**2 <= 1])  #297 (line in Coconut source)


            if not _coconut_match_check_3:  #303 (line in Coconut source)
                if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (_coconut_match_args_len == 5) and ("dx" not in _coconut_match_kwargs) and ("dy" not in _coconut_match_kwargs):  #303 (line in Coconut source)
                    _coconut_match_set_name_dx = _coconut_match_args[2]  #303 (line in Coconut source)
                    _coconut_match_set_name_dy = _coconut_match_args[3]  #303 (line in Coconut source)
                    _coconut_match_temp_33 = _coconut_match_args[4]  #303 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_33, MPolyline if TYPE_CHECKING or _coconut_type(MPolyline) is _coconut_type else _coconut_checkable(MPolyline)):  #303 (line in Coconut source)
                        _coconut_match_temp_34 = _coconut_match_fields(_coconut_match_temp_33, MPolyline, 'MPolyline', 2)  # type: _coconut_matched_fields  #303 (line in Coconut source)
                        if _coconut_match_temp_34 is not None:  #303 (line in Coconut source)
                            _coconut_match_set_name_points = _coconut_match_temp_34[0]  #303 (line in Coconut source)
                            _coconut_match_set_name_sty = _coconut_match_temp_34[1]  #303 (line in Coconut source)
                            if not _coconut_match_kwargs:  #303 (line in Coconut source)
                                _coconut_match_check_3 = True  #303 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_34 is None:  #303 (line in Coconut source)
                            _coconut_match_check_3 = None  #303 (line in Coconut source)
                            _coconut_match_left_out_1 = (_coconut_match_temp_33, MPolyline, 'MPolyline', 2, ())  #303 (line in Coconut source)
                if _coconut_match_check_3:  #303 (line in Coconut source)
                    dx = _coconut_match_set_name_dx  #303 (line in Coconut source)
                    dy = _coconut_match_set_name_dy  #303 (line in Coconut source)
                    points = _coconut_match_set_name_points  #303 (line in Coconut source)
                    sty = _coconut_match_set_name_sty  #303 (line in Coconut source)

                    _coconut_where_places_0 = [_dot(dx, dy, p) for p in points]  #311 (line in Coconut source)
                    return _Drawn(  #304 (line in Coconut source)
                        dots=[  #305 (line in Coconut source)
                            (x, y, _ink(sty))  #306 (line in Coconut source)
                            for start, end in zip(_coconut_where_places_0, _coconut_where_places_0[1:])  #307 (line in Coconut source)
                            for x, y in line(start, end)])  #308 (line in Coconut source)


            if not _coconut_match_check_3:  #312 (line in Coconut source)
                if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (_coconut_match_args_len == 5) and ("w" not in _coconut_match_kwargs) and ("h" not in _coconut_match_kwargs) and ("dx" not in _coconut_match_kwargs) and ("dy" not in _coconut_match_kwargs):  #312 (line in Coconut source)
                    _coconut_match_set_name_w = _coconut_match_args[0]  #312 (line in Coconut source)
                    _coconut_match_set_name_h = _coconut_match_args[1]  #312 (line in Coconut source)
                    _coconut_match_set_name_dx = _coconut_match_args[2]  #312 (line in Coconut source)
                    _coconut_match_set_name_dy = _coconut_match_args[3]  #312 (line in Coconut source)
                    _coconut_match_temp_35 = _coconut_match_args[4]  #312 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_35, MPolygon if TYPE_CHECKING or _coconut_type(MPolygon) is _coconut_type else _coconut_checkable(MPolygon)):  #312 (line in Coconut source)
                        _coconut_match_temp_36 = _coconut_match_fields(_coconut_match_temp_35, MPolygon, 'MPolygon', 2)  # type: _coconut_matched_fields  #312 (line in Coconut source)
                        if _coconut_match_temp_36 is not None:  #312 (line in Coconut source)
                            _coconut_match_set_name_points = _coconut_match_temp_36[0]  #312 (line in Coconut source)
                            _coconut_match_set_name_sty = _coconut_match_temp_36[1]  #312 (line in Coconut source)
                            if not _coconut_match_kwargs:  #312 (line in Coconut source)
                                _coconut_match_check_3 = True  #312 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_36 is None:  #312 (line in Coconut source)
                            _coconut_match_check_3 = None  #312 (line in Coconut source)
                            _coconut_match_left_out_1 = (_coconut_match_temp_35, MPolygon, 'MPolygon', 2, ())  #312 (line in Coconut source)
                if _coconut_match_check_3:  #312 (line in Coconut source)
                    w = _coconut_match_set_name_w  #312 (line in Coconut source)
                    h = _coconut_match_set_name_h  #312 (line in Coconut source)
                    dx = _coconut_match_set_name_dx  #312 (line in Coconut source)
                    dy = _coconut_match_set_name_dy  #312 (line in Coconut source)
                    points = _coconut_match_set_name_points  #312 (line in Coconut source)
                    sty = _coconut_match_set_name_sty  #312 (line in Coconut source)

                    try:  #313 (line in Coconut source)
                        _coconut_tre_check_0 = _draw is _coconut_recursive_func_0  #313 (line in Coconut source)
                    except _coconut.NameError:  #313 (line in Coconut source)
                        _coconut_tre_check_0 = False  #313 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #313 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = (w, h, dx, dy, MPolyline((*points, *points[:1]), sty),), {}  #313 (line in Coconut source)
                        continue  #313 (line in Coconut source)
                    else:  #313 (line in Coconut source)
                        return _coconut_tail_call_of(_draw)(w, h, dx, dy, MPolyline((*points, *points[:1]), sty))  #313 (line in Coconut source)


            if not _coconut_match_check_3:  #314 (line in Coconut source)
                if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (_coconut_match_args_len == 5) and ("w" not in _coconut_match_kwargs) and ("h" not in _coconut_match_kwargs) and ("dx" not in _coconut_match_kwargs) and ("dy" not in _coconut_match_kwargs):  #314 (line in Coconut source)
                    _coconut_match_set_name_w = _coconut_match_args[0]  #314 (line in Coconut source)
                    _coconut_match_set_name_h = _coconut_match_args[1]  #314 (line in Coconut source)
                    _coconut_match_set_name_dx = _coconut_match_args[2]  #314 (line in Coconut source)
                    _coconut_match_set_name_dy = _coconut_match_args[3]  #314 (line in Coconut source)
                    _coconut_match_temp_37 = _coconut_match_args[4]  #314 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_37, MAxisLine if TYPE_CHECKING or _coconut_type(MAxisLine) is _coconut_type else _coconut_checkable(MAxisLine)):  #314 (line in Coconut source)
                        _coconut_match_temp_38 = _coconut_match_fields(_coconut_match_temp_37, MAxisLine, 'MAxisLine', 3)  # type: _coconut_matched_fields  #314 (line in Coconut source)
                        if _coconut_match_temp_38 is not None:  #314 (line in Coconut source)
                            _coconut_match_temp_39 = _coconut_match_temp_38[0]  #314 (line in Coconut source)
                            _coconut_match_temp_40 = _coconut_match_temp_38[1]  #314 (line in Coconut source)
                            _coconut_match_set_name_sty = _coconut_match_temp_38[2]  #314 (line in Coconut source)
                            if ((not TYPE_CHECKING and _coconut_match_temp_23 is _coconut_match_temp_39 or _coconut.isinstance(_coconut_match_temp_39, Point if TYPE_CHECKING or _coconut_type(Point) is _coconut_type else _coconut_checkable(Point)))) and (_coconut.isinstance(_coconut_match_temp_40, Point if TYPE_CHECKING or _coconut_type(Point) is _coconut_type else _coconut_checkable(Point))):  #314 (line in Coconut source)
                                _coconut_match_temp_41 = _coconut_match_fields(_coconut_match_temp_39, Point, 'Point', 2) if TYPE_CHECKING or _coconut_match_temp_23 is not _coconut_match_temp_39 else _coconut_match_temp_39  # type: _coconut_matched_fields  #314 (line in Coconut source)
                                _coconut_match_temp_42 = _coconut_match_fields(_coconut_match_temp_40, Point, 'Point', 2)  # type: _coconut_matched_fields  #314 (line in Coconut source)
                                if (_coconut_match_temp_41 is not None) and (_coconut_match_temp_42 is not None):  #314 (line in Coconut source)
                                    _coconut_match_set_name_x1 = _coconut_match_temp_41[0]  #314 (line in Coconut source)
                                    _coconut_match_set_name_y1 = _coconut_match_temp_41[1]  #314 (line in Coconut source)
                                    _coconut_match_set_name_x2 = _coconut_match_temp_42[0]  #314 (line in Coconut source)
                                    _coconut_match_set_name_y2 = _coconut_match_temp_42[1]  #314 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #314 (line in Coconut source)
                                        _coconut_match_check_3 = True  #314 (line in Coconut source)
                                elif not TYPE_CHECKING and _coconut_match_temp_41 is None:  #314 (line in Coconut source)
                                    _coconut_match_check_3 = None  #314 (line in Coconut source)
                                    _coconut_match_left_out_1 = (_coconut_match_temp_39, Point, 'Point', 2, ())  #314 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_38 is None:  #314 (line in Coconut source)
                            _coconut_match_check_3 = None  #314 (line in Coconut source)
                            _coconut_match_left_out_1 = (_coconut_match_temp_37, MAxisLine, 'MAxisLine', 3, ())  #314 (line in Coconut source)
                if _coconut_match_check_3:  #314 (line in Coconut source)
                    w = _coconut_match_set_name_w  #314 (line in Coconut source)
                    h = _coconut_match_set_name_h  #314 (line in Coconut source)
                    dx = _coconut_match_set_name_dx  #314 (line in Coconut source)
                    dy = _coconut_match_set_name_dy  #314 (line in Coconut source)
                    x1 = _coconut_match_set_name_x1  #314 (line in Coconut source)
                    y1 = _coconut_match_set_name_y1  #314 (line in Coconut source)
                    x2 = _coconut_match_set_name_x2  #314 (line in Coconut source)
                    y2 = _coconut_match_set_name_y2  #314 (line in Coconut source)
                    sty = _coconut_match_set_name_sty  #314 (line in Coconut source)

                    return _Drawn(  #315 (line in Coconut source)
                        chars=[  #316 (line in Coconut source)
                            (place, _Char(ch, sty.styleStroke, True))  #317 (line in Coconut source)
                            for place, ch in _axis(w, h, x1 + dx, y1 + dy, x2 + dx, y2 + dy)])  #318 (line in Coconut source)

            if not _coconut_match_check_3:  #321 (line in Coconut source)
                if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (_coconut_match_args_len == 5) and ("w" not in _coconut_match_kwargs) and ("h" not in _coconut_match_kwargs) and ("dx" not in _coconut_match_kwargs) and ("dy" not in _coconut_match_kwargs):  #321 (line in Coconut source)
                    _coconut_match_set_name_w = _coconut_match_args[0]  #321 (line in Coconut source)
                    _coconut_match_set_name_h = _coconut_match_args[1]  #321 (line in Coconut source)
                    _coconut_match_set_name_dx = _coconut_match_args[2]  #321 (line in Coconut source)
                    _coconut_match_set_name_dy = _coconut_match_args[3]  #321 (line in Coconut source)
                    _coconut_match_temp_43 = _coconut_match_args[4]  #321 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_43, MArc if TYPE_CHECKING or _coconut_type(MArc) is _coconut_type else _coconut_checkable(MArc)):  #321 (line in Coconut source)
                        _coconut_match_temp_44 = _coconut_match_fields(_coconut_match_temp_43, MArc, 'MArc', 5)  # type: _coconut_matched_fields  #321 (line in Coconut source)
                        if _coconut_match_temp_44 is not None:  #321 (line in Coconut source)
                            _coconut_match_temp_45 = _coconut_match_temp_44[0]  #321 (line in Coconut source)
                            _coconut_match_set_name_r = _coconut_match_temp_44[1]  #321 (line in Coconut source)
                            _coconut_match_set_name_start = _coconut_match_temp_44[2]  #321 (line in Coconut source)
                            _coconut_match_set_name_end = _coconut_match_temp_44[3]  #321 (line in Coconut source)
                            _coconut_match_set_name_sty = _coconut_match_temp_44[4]  #321 (line in Coconut source)
                            if (not TYPE_CHECKING and _coconut_match_temp_23 is _coconut_match_temp_45 or _coconut.isinstance(_coconut_match_temp_45, Point if TYPE_CHECKING or _coconut_type(Point) is _coconut_type else _coconut_checkable(Point))):  #321 (line in Coconut source)
                                _coconut_match_temp_46 = _coconut_match_fields(_coconut_match_temp_45, Point, 'Point', 2) if TYPE_CHECKING or _coconut_match_temp_23 is not _coconut_match_temp_45 else _coconut_match_temp_45  # type: _coconut_matched_fields  #321 (line in Coconut source)
                                if _coconut_match_temp_46 is not None:  #321 (line in Coconut source)
                                    _coconut_match_set_name_x = _coconut_match_temp_46[0]  #321 (line in Coconut source)
                                    _coconut_match_set_name_y = _coconut_match_temp_46[1]  #321 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #321 (line in Coconut source)
                                        _coconut_match_check_3 = True  #321 (line in Coconut source)
                                elif not TYPE_CHECKING and _coconut_match_temp_46 is None:  #321 (line in Coconut source)
                                    _coconut_match_check_3 = None  #321 (line in Coconut source)
                                    _coconut_match_left_out_1 = (_coconut_match_temp_45, Point, 'Point', 2, ())  #321 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_44 is None:  #321 (line in Coconut source)
                            _coconut_match_check_3 = None  #321 (line in Coconut source)
                            _coconut_match_left_out_1 = (_coconut_match_temp_43, MArc, 'MArc', 5, ())  #321 (line in Coconut source)
                if _coconut_match_check_3:  #321 (line in Coconut source)
                    w = _coconut_match_set_name_w  #321 (line in Coconut source)
                    h = _coconut_match_set_name_h  #321 (line in Coconut source)
                    dx = _coconut_match_set_name_dx  #321 (line in Coconut source)
                    dy = _coconut_match_set_name_dy  #321 (line in Coconut source)
                    x = _coconut_match_set_name_x  #321 (line in Coconut source)
                    y = _coconut_match_set_name_y  #321 (line in Coconut source)
                    r = _coconut_match_set_name_r  #321 (line in Coconut source)
                    start = _coconut_match_set_name_start  #321 (line in Coconut source)
                    end = _coconut_match_set_name_end  #321 (line in Coconut source)
                    sty = _coconut_match_set_name_sty  #321 (line in Coconut source)

                    try:  #322 (line in Coconut source)
                        _coconut_tre_check_0 = _draw is _coconut_recursive_func_0  #322 (line in Coconut source)
                    except _coconut.NameError:  #322 (line in Coconut source)
                        _coconut_tre_check_0 = False  #322 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #322 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = (w, h, dx, dy,  #322 (line in Coconut source)
                            MPolyline([  #327 (line in Coconut source)
                                    Point(x + r * math.cos(a), y + r * math.sin(a))  #329 (line in Coconut source)
                                    for i in range(33)  #330 (line in Coconut source)
                                    for a in [start + (end - start) * i / 32,]], sty),), {}  #331 (line in Coconut source)
                        continue  #322 (line in Coconut source)
                    else:  #322 (line in Coconut source)
                        return _coconut_tail_call_of(_draw)(  #322 (line in Coconut source)
                            w,  #323 (line in Coconut source)
                            h,  #324 (line in Coconut source)
                            dx,  #325 (line in Coconut source)
                            dy,  #326 (line in Coconut source)
                            MPolyline([  #327 (line in Coconut source)
                                    Point(x + r * math.cos(a), y + r * math.sin(a))  #329 (line in Coconut source)
                                    for i in range(33)  #330 (line in Coconut source)
                                    for a in [start + (end - start) * i / 32,]],  #331 (line in Coconut source)
                                sty))  #333 (line in Coconut source)


            if not _coconut_match_check_3:  #336 (line in Coconut source)
                if _coconut_match_args_len == 5:  #336 (line in Coconut source)
                    _coconut_match_temp_47 = _coconut_match_args[4]  #336 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_47, MPath if TYPE_CHECKING or _coconut_type(MPath) is _coconut_type else _coconut_checkable(MPath)):  #336 (line in Coconut source)
                        _coconut_match_temp_48 = _coconut_match_fields(_coconut_match_temp_47, MPath, 'MPath', 2)  # type: _coconut_matched_fields  #336 (line in Coconut source)
                        if _coconut_match_temp_48 is not None:  #336 (line in Coconut source)
                            if not _coconut_match_kwargs:  #336 (line in Coconut source)
                                _coconut_match_check_3 = True  #336 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_48 is None:  #336 (line in Coconut source)
                            _coconut_match_check_3 = None  #336 (line in Coconut source)
                            _coconut_match_left_out_1 = (_coconut_match_temp_47, MPath, 'MPath', 2, ())  #336 (line in Coconut source)
                if _coconut_match_check_3:  #336 (line in Coconut source)

                    return _Drawn()  #336 (line in Coconut source)

            if not _coconut_match_check_3:  #337 (line in Coconut source)
                if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (_coconut_match_args_len == 5) and ("w" not in _coconut_match_kwargs) and ("h" not in _coconut_match_kwargs) and ("dx" not in _coconut_match_kwargs) and ("dy" not in _coconut_match_kwargs):  #337 (line in Coconut source)
                    _coconut_match_set_name_w = _coconut_match_args[0]  #337 (line in Coconut source)
                    _coconut_match_set_name_h = _coconut_match_args[1]  #337 (line in Coconut source)
                    _coconut_match_set_name_dx = _coconut_match_args[2]  #337 (line in Coconut source)
                    _coconut_match_set_name_dy = _coconut_match_args[3]  #337 (line in Coconut source)
                    _coconut_match_temp_49 = _coconut_match_args[4]  #337 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_49, MGroup if TYPE_CHECKING or _coconut_type(MGroup) is _coconut_type else _coconut_checkable(MGroup)):  #337 (line in Coconut source)
                        _coconut_match_temp_50 = _coconut_match_fields(_coconut_match_temp_49, MGroup, 'MGroup', 1)  # type: _coconut_matched_fields  #337 (line in Coconut source)
                        if _coconut_match_temp_50 is not None:  #337 (line in Coconut source)
                            _coconut_match_set_name_marks = _coconut_match_temp_50[0]  #337 (line in Coconut source)
                            if not _coconut_match_kwargs:  #337 (line in Coconut source)
                                _coconut_match_check_3 = True  #337 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_50 is None:  #337 (line in Coconut source)
                            _coconut_match_check_3 = None  #337 (line in Coconut source)
                            _coconut_match_left_out_1 = (_coconut_match_temp_49, MGroup, 'MGroup', 1, ())  #337 (line in Coconut source)
                if _coconut_match_check_3:  #337 (line in Coconut source)
                    w = _coconut_match_set_name_w  #337 (line in Coconut source)
                    h = _coconut_match_set_name_h  #337 (line in Coconut source)
                    dx = _coconut_match_set_name_dx  #337 (line in Coconut source)
                    dy = _coconut_match_set_name_dy  #337 (line in Coconut source)
                    marks = _coconut_match_set_name_marks  #337 (line in Coconut source)

                    try:  #337 (line in Coconut source)
                        _coconut_tre_check_0 = _draw is _coconut_recursive_func_0  #337 (line in Coconut source)
                    except _coconut.NameError:  #337 (line in Coconut source)
                        _coconut_tre_check_0 = False  #337 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #337 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = (w, h, dx, dy, MTranslate(0, 0, marks),), {}  #337 (line in Coconut source)
                        continue  #337 (line in Coconut source)
                    else:  #337 (line in Coconut source)
                        return _coconut_tail_call_of(_draw)(w, h, dx, dy, MTranslate(0, 0, marks))  #337 (line in Coconut source)


            if not _coconut_match_check_3:  #338 (line in Coconut source)
                if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (_coconut_match_args_len == 5) and ("w" not in _coconut_match_kwargs) and ("h" not in _coconut_match_kwargs) and ("dx" not in _coconut_match_kwargs) and ("dy" not in _coconut_match_kwargs):  #338 (line in Coconut source)
                    _coconut_match_set_name_w = _coconut_match_args[0]  #338 (line in Coconut source)
                    _coconut_match_set_name_h = _coconut_match_args[1]  #338 (line in Coconut source)
                    _coconut_match_set_name_dx = _coconut_match_args[2]  #338 (line in Coconut source)
                    _coconut_match_set_name_dy = _coconut_match_args[3]  #338 (line in Coconut source)
                    _coconut_match_temp_51 = _coconut_match_args[4]  #338 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_51, MTranslate if TYPE_CHECKING or _coconut_type(MTranslate) is _coconut_type else _coconut_checkable(MTranslate)):  #338 (line in Coconut source)
                        _coconut_match_temp_52 = _coconut_match_fields(_coconut_match_temp_51, MTranslate, 'MTranslate', 3)  # type: _coconut_matched_fields  #338 (line in Coconut source)
                        if _coconut_match_temp_52 is not None:  #338 (line in Coconut source)
                            _coconut_match_set_name_more_x = _coconut_match_temp_52[0]  #338 (line in Coconut source)
                            _coconut_match_set_name_more_y = _coconut_match_temp_52[1]  #338 (line in Coconut source)
                            _coconut_match_set_name_marks = _coconut_match_temp_52[2]  #338 (line in Coconut source)
                            if not _coconut_match_kwargs:  #338 (line in Coconut source)
                                _coconut_match_check_3 = True  #338 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_52 is None:  #338 (line in Coconut source)
                            _coconut_match_check_3 = None  #338 (line in Coconut source)
                            _coconut_match_left_out_1 = (_coconut_match_temp_51, MTranslate, 'MTranslate', 3, ())  #338 (line in Coconut source)
                if _coconut_match_check_3:  #338 (line in Coconut source)
                    w = _coconut_match_set_name_w  #338 (line in Coconut source)
                    h = _coconut_match_set_name_h  #338 (line in Coconut source)
                    dx = _coconut_match_set_name_dx  #338 (line in Coconut source)
                    dy = _coconut_match_set_name_dy  #338 (line in Coconut source)
                    more_x = _coconut_match_set_name_more_x  #338 (line in Coconut source)
                    more_y = _coconut_match_set_name_more_y  #338 (line in Coconut source)
                    marks = _coconut_match_set_name_marks  #338 (line in Coconut source)

                    _coconut_where_drawn_1 = [_draw(w, h, dx + more_x, dy + more_y, mark) for mark in marks]  #343 (line in Coconut source)


                    return _Drawn(  #339 (line in Coconut source)
                        [c for d in _coconut_where_drawn_1 for c in d.chars],  #340 (line in Coconut source)
                        [dot for d in _coconut_where_drawn_1 for dot in d.dots])  #341 (line in Coconut source)


            if not _coconut_match_check_3:  #270 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def _draw', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_3 is None and _coconut_match_left_out_1)  #270 (line in Coconut source)
            return None  #270 (line in Coconut source)

    _coconut_recursive_func_0 = _draw  #270 (line in Coconut source)



def _ink(sty: Style) -> Maybe[Color]:  #346 (line in Coconut source)
    """A line's color."""  #347 (line in Coconut source)
    return sty.styleStroke if (isinstance)(sty.styleStroke, Just) else sty.styleFill  #348 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_ink)  #346 (line in Coconut source)


def _dot(dx: float, dy: float, p: Point) -> (_coconut.typing.Tuple[int, int]):  #351 (line in Coconut source)
    return (round((p.x + dx) * 2 / pxPerChar), round((p.y + dy) * 4 / pxPerLine))  #352 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_dot)  #351 (line in Coconut source)


@_coconut_tco  #355 (line in Coconut source)
def _at(size: int, px: float, v: float) -> int:  #355 (line in Coconut source)
    """The character that a pixel is in, or the last one on that side."""  #356 (line in Coconut source)
    return _coconut_tail_call_of(clamp)(0, size - 1, math.floor(v / px))  #357 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_at)  #355 (line in Coconut source)


def _between(size: int, px: float, start: float, end: float) -> range:  #360 (line in Coconut source)
    return range(_at(size, px, start), _at(size, px, end) + 1)  #361 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_between)  #360 (line in Coconut source)


if TYPE_CHECKING:  #364 (line in Coconut source)
    def _before(anchor: TextAnchor, width: int) -> int:  #364 (line in Coconut source)
        """How much of a text is before its place."""  #364 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_2() -> None:  #364 (line in Coconut source)
            if _coconut.isinstance(anchor, _coconut.unhandled_data_type(AnchorStart, 0)[0] or AnchorStart) or _coconut.isinstance(anchor, _coconut.unhandled_data_type(AnchorMiddle, 0)[0] or AnchorMiddle) or _coconut.isinstance(anchor, _coconut.unhandled_data_type(AnchorEnd, 0)[0] or AnchorEnd):  #364 (line in Coconut source)
                pass  #364 (line in Coconut source)
            else:  #364 (line in Coconut source)
                _coconut.match_must_be_total(anchor)  #364 (line in Coconut source)
        _coconut_case_fields_15 = _coconut_match_fields(None, AnchorStart, 'AnchorStart', 0)  # type: _coconut_matched_fields  #367 (line in Coconut source)
        _coconut_case_fields_16 = _coconut_match_fields(None, AnchorMiddle, 'AnchorMiddle', 0)  # type: _coconut_matched_fields  #368 (line in Coconut source)
        _coconut_case_fields_17 = _coconut_match_fields(None, AnchorEnd, 'AnchorEnd', 0)  # type: _coconut_matched_fields  #369 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(AnchorStart, _coconut.typing.cast(AnchorStart, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #367 (line in Coconut source)
        if _coconut.is_instance(anchor, _coconut_case_instance_1):  #367 (line in Coconut source)
            return 0  #367 (line in Coconut source)
        _coconut_case_instance_2 = _coconut.instance_of(AnchorMiddle, _coconut.typing.cast(AnchorMiddle, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #368 (line in Coconut source)
        if _coconut.is_instance(anchor, _coconut_case_instance_2):  #368 (line in Coconut source)
            return width // 2  #368 (line in Coconut source)
        _coconut_case_instance_3 = _coconut.instance_of(AnchorEnd, _coconut.typing.cast(AnchorEnd, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #369 (line in Coconut source)
        if _coconut.is_instance(anchor, _coconut_case_instance_3):  #369 (line in Coconut source)
            return width  #369 (line in Coconut source)


        raise _coconut.NotImplementedError  #364 (line in Coconut source)
else:  #364 (line in Coconut source)
    @_coconut_match_params('1 anchor, width', {"anchor": 'TextAnchor', "width": 'int', "return": 'int'})  #364 (line in Coconut source)
    def _before(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #364 (line in Coconut source)
        """How much of a text is before its place."""  #364 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #364 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #364 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #364 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #364 (line in Coconut source)
        if not _coconut_match_check_4:  #367 (line in Coconut source)
            if _coconut_match_args_len == 2:  #367 (line in Coconut source)
                _coconut_match_temp_53 = _coconut_match_args[0]  #367 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_53, AnchorStart if TYPE_CHECKING or _coconut_type(AnchorStart) is _coconut_type else _coconut_checkable(AnchorStart)):  #367 (line in Coconut source)
                    _coconut_match_temp_54 = _coconut_match_fields(_coconut_match_temp_53, AnchorStart, 'AnchorStart', 0)  # type: _coconut_matched_fields  #367 (line in Coconut source)
                    if _coconut_match_temp_54 is not None:  #367 (line in Coconut source)
                        if not _coconut_match_kwargs:  #367 (line in Coconut source)
                            _coconut_match_check_4 = True  #367 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_54 is None:  #367 (line in Coconut source)
                        _coconut_match_check_4 = None  #367 (line in Coconut source)
                        _coconut_match_left_out_2 = (_coconut_match_temp_53, AnchorStart, 'AnchorStart', 0, ())  #367 (line in Coconut source)
            if _coconut_match_check_4:  #367 (line in Coconut source)

                return 0  #367 (line in Coconut source)

        if not _coconut_match_check_4:  #368 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #368 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("width" in _coconut_match_kwargs)):  #368 (line in Coconut source)
                _coconut_match_temp_55 = _coconut_match_args[0]  #368 (line in Coconut source)
                _coconut_match_temp_56 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("width")  #368 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_55, AnchorMiddle if TYPE_CHECKING or _coconut_type(AnchorMiddle) is _coconut_type else _coconut_checkable(AnchorMiddle)):  #368 (line in Coconut source)
                    _coconut_match_temp_57 = _coconut_match_fields(_coconut_match_temp_55, AnchorMiddle, 'AnchorMiddle', 0)  # type: _coconut_matched_fields  #368 (line in Coconut source)
                    _coconut_match_set_name_width = _coconut_match_temp_56  #368 (line in Coconut source)
                    if _coconut_match_temp_57 is not None:  #368 (line in Coconut source)
                        if not _coconut_match_kwargs:  #368 (line in Coconut source)
                            _coconut_match_check_4 = True  #368 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_57 is None:  #368 (line in Coconut source)
                        _coconut_match_check_4 = None  #368 (line in Coconut source)
                        _coconut_match_left_out_2 = (_coconut_match_temp_55, AnchorMiddle, 'AnchorMiddle', 0, ())  #368 (line in Coconut source)
            if _coconut_match_check_4:  #368 (line in Coconut source)
                width = _coconut_match_set_name_width  #368 (line in Coconut source)

                return width // 2  #368 (line in Coconut source)

        if not _coconut_match_check_4:  #369 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #369 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("width" in _coconut_match_kwargs)):  #369 (line in Coconut source)
                _coconut_match_temp_58 = _coconut_match_args[0]  #369 (line in Coconut source)
                _coconut_match_temp_59 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("width")  #369 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_58, AnchorEnd if TYPE_CHECKING or _coconut_type(AnchorEnd) is _coconut_type else _coconut_checkable(AnchorEnd)):  #369 (line in Coconut source)
                    _coconut_match_temp_60 = _coconut_match_fields(_coconut_match_temp_58, AnchorEnd, 'AnchorEnd', 0)  # type: _coconut_matched_fields  #369 (line in Coconut source)
                    _coconut_match_set_name_width = _coconut_match_temp_59  #369 (line in Coconut source)
                    if _coconut_match_temp_60 is not None:  #369 (line in Coconut source)
                        if not _coconut_match_kwargs:  #369 (line in Coconut source)
                            _coconut_match_check_4 = True  #369 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_60 is None:  #369 (line in Coconut source)
                        _coconut_match_check_4 = None  #369 (line in Coconut source)
                        _coconut_match_left_out_2 = (_coconut_match_temp_58, AnchorEnd, 'AnchorEnd', 0, ())  #369 (line in Coconut source)
            if _coconut_match_check_4:  #369 (line in Coconut source)
                width = _coconut_match_set_name_width  #369 (line in Coconut source)

                return width  #369 (line in Coconut source)



        if not _coconut_match_check_4:  #364 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _before', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_4 is None and _coconut_match_left_out_2)  #364 (line in Coconut source)




def _axis(  #372 (line in Coconut source)
    w: int,  #373 (line in Coconut source)
    h: int,  #374 (line in Coconut source)
    x1: float,  #375 (line in Coconut source)
    y1: float,  #376 (line in Coconut source)
    x2: float,  #377 (line in Coconut source)
    y2: float) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[(_coconut.typing.Tuple[int, int]), str])]:  #378 (line in Coconut source)
    """A line that goes straight across or down (and no others)."""  #380 (line in Coconut source)
    return ([  #381 (line in Coconut source)
            ((x, _at(h, pxPerLine, y1)), _ROW)  #383 (line in Coconut source)
            for x in _between(w, pxPerChar, min(x1, x2), max(x1, x2))]  #384 (line in Coconut source)
        if abs(y2 - y1) < 1e-6  #386 (line in Coconut source)
        else [  #387 (line in Coconut source)
            ((_at(w, pxPerChar, x1), y), _COLUMN)  #388 (line in Coconut source)
            for y in _between(h, pxPerLine, min(y1, y2), max(y1, y2))]  #389 (line in Coconut source)
        if abs(x2 - x1) < 1e-6  #391 (line in Coconut source)
        else [])  #392 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_axis)  #372 (line in Coconut source)


__all__ = [  #396 (line in Coconut source)
    "Canvas",  #397 (line in Coconut source)
    "canvasRows",  #398 (line in Coconut source)
    "Cell",  #399 (line in Coconut source)
    "Dot",  #400 (line in Coconut source)
    "dotCells",  #401 (line in Coconut source)
    "fillDotsC",  #402 (line in Coconut source)
    "line",  #403 (line in Coconut source)
    "lineDotsC",  #404 (line in Coconut source)
    "newCanvas",  #405 (line in Coconut source)
    "renderCanvas",  #406 (line in Coconut source)
    "renderCells",  #407 (line in Coconut source)
    "renderScene",  #408 (line in Coconut source)
    "setDotC",  #409 (line in Coconut source)
    "toBit",  #410 (line in Coconut source)
    "withDots"]  #411 (line in Coconut source)
