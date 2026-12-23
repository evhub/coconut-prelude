#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xd42ebff2

# Compiled with Coconut version 3.4.0-post_dev35
# This file was compiled from ../../../../prelude-source/Graphics/Rendering/Chart/Renderable.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Graphics.Rendering.Chart.Renderable (the Chart package): things that can be
drawn in any rectangle that's big enough.

Drawing one gives a PickFn, which finds what's at a point of the picture, such
as for what's under the mouse.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
import os as _coconut_os
_coconut_header_info = ('3.4.0-post_dev35', '39', True)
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
if _coconut_pop_path:
    _coconut_sys.path.pop(0)
    _coconut_loaded_header = _coconut_sys.modules.get('__coconut__')
    if _coconut_loaded_header is not None:
        _coconut_headers = _coconut_sys.__dict__.setdefault("_coconut_headers", {})
        _coconut_headers.setdefault(getattr(_coconut_loaded_header, "_coconut_header_info", None), _coconut_loaded_header)
        _coconut_headers.setdefault(_coconut_os.path.dirname(getattr(_coconut_loaded_header, "__file__", None) or ""), _coconut_loaded_header)
if _coconut_other_header is not None:
    _coconut_sys.modules['__coconut__'] = _coconut_other_header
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



import math  #9 (line in Coconut source)
if TYPE_CHECKING:  #10 (line in Coconut source)
    import typing as T  #10 (line in Coconut source)
else:  #10 (line in Coconut source)
    try:  #10 (line in Coconut source)
        T = _coconut.typing  #10 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #10 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #10 (line in Coconut source)

from prelude.base.classes import pure  #12 (line in Coconut source)
from prelude.base.do_notation import do  #13 (line in Coconut source)
from prelude.base.instances import defines  #14 (line in Coconut source)
from prelude.base.instances import method  #14 (line in Coconut source)
from prelude.base.types import Just  #15 (line in Coconut source)
from prelude.base.types import Maybe  #15 (line in Coconut source)
from prelude.base.types import Unit  #15 (line in Coconut source)
from prelude.base.types import nothing  #15 (line in Coconut source)
from prelude.Control.Lens.Type import Lens  #16 (line in Coconut source)
from prelude.Control.Lens.Lens import field  #17 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Backend.Impl import BackendProgram  #18 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Backend.Impl import drawText  #18 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Backend.Impl import fillPath  #18 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Backend.Impl import strokePath  #18 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Backend.Impl import textSize  #18 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Backend.Impl import withFillStyle  #18 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Backend.Impl import withFontStyle  #18 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Backend.Impl import withLineStyle  #18 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Backend.Types import FillStyle  #28 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Backend.Types import FontStyle  #28 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Backend.Types import HTA_Centre  #28 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Backend.Types import HTA_Left  #28 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Backend.Types import HTA_Right  #28 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Backend.Types import HTextAnchor  #28 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Backend.Types import LineStyle  #28 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Backend.Types import TextSize  #28 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Backend.Types import VTA_BaseLine  #28 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Backend.Types import VTA_Bottom  #28 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Backend.Types import VTA_Centre  #28 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Backend.Types import VTA_Top  #28 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Backend.Types import VTextAnchor  #28 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Drawing import alignFillPath  #43 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Drawing import withRotation  #43 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Drawing import withTranslation  #43 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Geometry import Path  #44 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Geometry import Point  #44 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Geometry import Rect  #44 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Geometry import RectSize  #44 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Geometry import arcNeg  #44 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Geometry import close  #44 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Geometry import polyline  #44 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Geometry import rectPath  #44 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #47 (line in Coconut source)
if TYPE_CHECKING:  #47 (line in Coconut source)
    PickFn = _coconut.TypeAliasType("PickFn", '_coconut.typing.Callable[[Point], Maybe[_coconut_typevar_A_0]]', type_params=(_coconut_typevar_A_0,))  # type: _coconut.typing.TypeAlias  #47 (line in Coconut source)
else:  #47 (line in Coconut source)
    PickFn = _coconut_type_alias('PickFn', '_coconut.typing.Callable[[Point], Maybe[_coconut_typevar_A_0]]', _coconut.globals(), None, None, (_coconut_typevar_A_0,))  #47 (line in Coconut source)



#: nullPickFn :: PickFn a
nullPickFn: PickFn[T.Any] = const(nothing)  #51 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #51 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #54 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #58 (line in Coconut source)
if TYPE_CHECKING:  #54 (line in Coconut source)
    class _coconut_data_fields_Renderable(_coconut.typing.Tuple['BackendProgram[RectSize]', '_coconut.typing.Callable[[RectSize], BackendProgram[PickFn[_coconut_typevar_A_1]]]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_1]):  #54 (line in Coconut source)
        __match_args__ = ('minsize', 'render')  #54 (line in Coconut source)
        def __new__(cls, minsize: 'BackendProgram[RectSize]', render: '_coconut.typing.Callable[[RectSize], BackendProgram[PickFn[_coconut_typevar_A_1]]]'):  #54 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #54 (line in Coconut source)
        @_coconut.property  #54 (line in Coconut source)
        def minsize(self) -> 'BackendProgram[RectSize]':  #54 (line in Coconut source)
            raise _coconut.NotImplementedError()  #54 (line in Coconut source)
        @_coconut.property  #54 (line in Coconut source)
        def render(self) -> '_coconut.typing.Callable[[RectSize], BackendProgram[PickFn[_coconut_typevar_A_1]]]':  #54 (line in Coconut source)
            raise _coconut.NotImplementedError()  #54 (line in Coconut source)
else:  #54 (line in Coconut source)
    class _coconut_data_fields_Renderable(_coconut.typing.NamedTuple("Renderable", [("minsize", 'BackendProgram[RectSize]'), ("render", '_coconut.typing.Callable[[RectSize], BackendProgram[PickFn[_coconut_typevar_A_1]]]')]), _coconut.typing.Generic[_coconut_typevar_A_1]):  #54 (line in Coconut source)
        __slots__ = ()  #54 (line in Coconut source)
class Renderable(_coconut_data_fields_Renderable[_coconut_typevar_A_1], _coconut.typing.Generic[_coconut_typevar_A_1]):  #54 (line in Coconut source)
    """
    data Renderable a = Renderable {minsize :: BackendProgram RectSize, render :: RectSize -> BackendProgram (PickFn a)}
    """  #57 (line in Coconut source)
    __slots__ = ()  #54 (line in Coconut source)
    _coconut_is_data = True  #54 (line in Coconut source)
    __match_args__ = ('minsize', 'render')  #54 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #54 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #54 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #54 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #54 (line in Coconut source)
    def __eq__(self, other):  #54 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #54 (line in Coconut source)
    def __hash__(self):  #54 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #54 (line in Coconut source)
    if not TYPE_CHECKING:  #54 (line in Coconut source)
        minsize: BackendProgram[RectSize]  #54 (line in Coconut source)
        render: _coconut.typing.Callable[[RectSize], BackendProgram[PickFn[_coconut_typevar_A_1]]]  #54 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #54 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #54 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #54 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #54 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #54 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (minsize, render,) = _coconut.data_field_getters(2)  #54 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #54 (line in Coconut source)

    @_coconut_tco  #58 (line in Coconut source)
    def __fmap__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_1], _coconut_typevar_B_0]) -> Renderable[_coconut_typevar_B_0]:  #58 (line in Coconut source)
        return _coconut_tail_call_of(mapPickFn)(func, self)  #58 (line in Coconut source)


    def __toRenderable__(self) -> Renderable[T.Any]:  #60 (line in Coconut source)
        return self  #60 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('minsize', 'render'))  #60 (line in Coconut source)

@_coconut_tco  #63 (line in Coconut source)
def toRenderable(x: T.Any) -> Renderable[T.Any]:  #63 (line in Coconut source)
    """
    toRenderable :: ToRenderable a => a -> Renderable ()
    -- anything that defines __toRenderable__
    """  #67 (line in Coconut source)
    if not (defines)(x, "__toRenderable__"):  #68 (line in Coconut source)
        raise TypeError(f"can't be drawn as a chart: {x!r}")  #69 (line in Coconut source)
    return _coconut_tail_call_of(method(x, "__toRenderable__"))()  #70 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toRenderable)  #63 (line in Coconut source)


def spacer(size: RectSize) -> Renderable[T.Any]:  #73 (line in Coconut source)
    """
    spacer :: RectSize -> Renderable a
    -- nothing, that takes up room
    """  #77 (line in Coconut source)
    return Renderable(pure(size), lambda _: pure(nullPickFn))  #78 (line in Coconut source)


#: emptyRenderable :: Renderable a
if not TYPE_CHECKING: _coconut_lazy_annotate_def(spacer)  #73 (line in Coconut source)


emptyRenderable: Renderable[T.Any] = spacer((0, 0))  #82 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #82 (line in Coconut source)


def spacer1(r: Renderable) -> Renderable[T.Any]:  #85 (line in Coconut source)
    """
    spacer1 :: Renderable a -> Renderable b
    -- nothing, that takes up as much room as something else
    """  #89 (line in Coconut source)
    return Renderable(r.minsize, lambda _: pure(nullPickFn))  #90 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(spacer1)  #85 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #93 (line in Coconut source)

def setPickFn(pick: PickFn[_coconut_typevar_A_2], r: Renderable) -> Renderable[_coconut_typevar_A_2]:  #93 (line in Coconut source)
    """
    setPickFn :: PickFn b -> Renderable a -> Renderable b
    """  #96 (line in Coconut source)
    return Renderable(r.minsize, lambda size: r.render(size).__fmap__(lambda _: pick))  #97 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setPickFn)  #93 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #100 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #100 (line in Coconut source)

def mapMaybePickFn(func: _coconut.typing.Callable[[_coconut_typevar_A_3], Maybe[_coconut_typevar_B_1]], r: Renderable[_coconut_typevar_A_3]) -> Renderable[_coconut_typevar_B_1]:  #100 (line in Coconut source)
    """
    mapMaybePickFn :: (a -> Maybe b) -> Renderable a -> Renderable b
    """  #103 (line in Coconut source)
    return Renderable(r.minsize, lambda size: r.render(size).__fmap__(lambda pick: lambda p: pick(p).__bind__(func)))  #104 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapMaybePickFn)  #100 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #107 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #107 (line in Coconut source)

@_coconut_tco  #107 (line in Coconut source)
def mapPickFn(func: _coconut.typing.Callable[[_coconut_typevar_A_4], _coconut_typevar_B_2], r: Renderable[_coconut_typevar_A_4]) -> Renderable[_coconut_typevar_B_2]:  #107 (line in Coconut source)
    """
    mapPickFn :: (a -> b) -> Renderable a -> Renderable b
    """  #110 (line in Coconut source)
    return _coconut_tail_call_of(mapMaybePickFn)(_coconut_base_compose(func, (Just, 0, False)), r)  #111 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapPickFn)  #107 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #114 (line in Coconut source)

def addMargins(margins: (_coconut.typing.Tuple[float, float, float, float]), r: Renderable[_coconut_typevar_A_5]) -> Renderable[_coconut_typevar_A_5]:  #114 (line in Coconut source)
    """
    addMargins :: (Double, Double, Double, Double) -> Renderable a -> Renderable a
    -- with space at its top, bottom, left, and right
    """  #118 (line in Coconut source)
    top, bottom, left, right = margins  #119 (line in Coconut source)

    @_coconut_tco  #121 (line in Coconut source)
    def render(size: RectSize) -> BackendProgram[PickFn[_coconut_typevar_A_5]]:  #121 (line in Coconut source)
        width, height = size  #122 (line in Coconut source)
        inside = lambda p: left <= p.x <= width - right and top <= p.y <= height - bottom  #123 (line in Coconut source)
        return _coconut_tail_call_of(withTranslation(Point(left, top), r.render((width - left - right, height - top - bottom))).__fmap__)(  #124 (line in Coconut source)
            lambda pick: lambda p: pick(Point(p.x - left, p.y - top)) if inside(p) else nothing)  #125 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(render, None, lambda: {"RectSize": lambda: RectSize, "BackendProgram": lambda: BackendProgram, "PickFn": lambda: PickFn, "_coconut_typevar_A_5": lambda: _coconut_typevar_A_5})  #121 (line in Coconut source)


    if TYPE_CHECKING:  #128 (line in Coconut source)
        _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([((width + left + right, height + top + bottom)) for [width, height] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #129 (line in Coconut source)
    else:  #128 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #128 (line in Coconut source)
        def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #128 (line in Coconut source)
            _coconut_match_check_0 = False  #128 (line in Coconut source)
            if TYPE_CHECKING:  #128 (line in Coconut source)
                _coconut_match_set_name_width = _coconut_sentinel  #128 (line in Coconut source)
                _coconut_match_set_name_height = _coconut_sentinel  #128 (line in Coconut source)
                width = _coconut_sentinel  #128 (line in Coconut source)
                height = _coconut_sentinel  #128 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #129 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #128 (line in Coconut source)
            if _coconut_match_args_len == 1:  #128 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #128 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_0) == 2):  #128 (line in Coconut source)
                    _coconut_match_set_name_width = _coconut_match_temp_0[0]  #128 (line in Coconut source)
                    _coconut_match_set_name_height = _coconut_match_temp_0[1]  #128 (line in Coconut source)
                    if not _coconut_match_kwargs:  #128 (line in Coconut source)
                        _coconut_match_check_0 = True  #128 (line in Coconut source)
            if _coconut_match_check_0:  #128 (line in Coconut source)
                width = _coconut_match_set_name_width  #128 (line in Coconut source)
                height = _coconut_match_set_name_height  #128 (line in Coconut source)
            if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #128 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'r.minsize.__fmap__((def ((width, height)) => (width + left + right, height + top + bottom))), render\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #128 (line in Coconut source)
            if _coconut_match_check_0 is False:  #128 (line in Coconut source)
                raise _coconut_FunctionMatchError('r.minsize.__fmap__((def ((width, height)) => (width + left + right, height + top + bottom))), render', _coconut_match_args, _coconut_match_kwargs)  #128 (line in Coconut source)
            return (width + left + right, height + top + bottom)  #129 (line in Coconut source)

    return Renderable(  #128 (line in Coconut source)
        r.minsize.__fmap__((((lambda _coconut_lambda_arg_0: ([((width + left + right, height + top + bottom)) for [width, height] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0))), render)  #129 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(addMargins)  #114 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #133 (line in Coconut source)

def fillBackground(style: FillStyle, r: Renderable[_coconut_typevar_A_6]) -> Renderable[_coconut_typevar_A_6]:  #133 (line in Coconut source)
    """
    fillBackground :: FillStyle -> Renderable a -> Renderable a
    """  #136 (line in Coconut source)
    return Renderable(r.minsize, lambda size: withFillStyle(  #137 (line in Coconut source)
        style, alignFillPath(rectPath(Rect(Point(0, 0), Point(*size)))).__bind__(fillPath)  #138 (line in Coconut source)
        ).__bind__(lambda _: r.render(size)))  #139 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fillBackground)  #133 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #142 (line in Coconut source)

def embedRenderable(program: BackendProgram[Renderable[_coconut_typevar_A_7]]) -> Renderable[_coconut_typevar_A_7]:  #142 (line in Coconut source)
    """
    embedRenderable :: BackendProgram (Renderable a) -> Renderable a
    -- something that depends on the size of text
    """  #146 (line in Coconut source)
    return Renderable(program.__bind__(lambda r: r.minsize), lambda size: program.__bind__(lambda r: r.render(size)))  #147 (line in Coconut source)


# Text:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(embedRenderable)  #142 (line in Coconut source)


@_coconut_tco  #153 (line in Coconut source)
def label(style: FontStyle, hta: HTextAnchor, vta: VTextAnchor, s: str) -> Renderable[str]:  #153 (line in Coconut source)
    """
    label :: FontStyle -> HTextAnchor -> VTextAnchor -> String -> Renderable String
    -- some text, in some part of the room that it gets
    """  #157 (line in Coconut source)
    return _coconut_tail_call_of(rlabel)(style, hta, vta, 0, s)  #158 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(label)  #153 (line in Coconut source)


def rlabel(style: FontStyle, hta: HTextAnchor, vta: VTextAnchor, angle: float, s: str) -> Renderable[str]:  #161 (line in Coconut source)
    """
    rlabel :: FontStyle -> HTextAnchor -> VTextAnchor -> Double -> String -> Renderable String
    -- at an angle in degrees
    """  #165 (line in Coconut source)
    radians = math.radians(angle)  #166 (line in Coconut source)
    c, s_ = abs(math.cos(radians)), abs(math.sin(radians))  #167 (line in Coconut source)

    def room(size: TextSize) -> RectSize:  #169 (line in Coconut source)
        return (size.textSizeWidth * c + size.textSizeHeight * s_, size.textSizeWidth * s_ + size.textSizeHeight * c)  #170 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(room, None, lambda: {"TextSize": lambda: TextSize, "RectSize": lambda: RectSize})  #169 (line in Coconut source)


    @_coconut_tco  #172 (line in Coconut source)
    def render(size: RectSize) -> BackendProgram[PickFn[str]]:  #172 (line in Coconut source)
        @_coconut_tco  #173 (line in Coconut source)
        def drawn(ts: TextSize) -> BackendProgram[Unit]:  #173 (line in Coconut source)
            width, height = room(ts)  #174 (line in Coconut source)
            place = Point(_across(hta, width, size[0]), _down(vta, height, size[1], ts.textSizeDescent * c))  #175 (line in Coconut source)
# (around the middle of the text's box)
            start = Point(-ts.textSizeWidth / 2, ts.textSizeHeight / 2 - ts.textSizeDescent)  #177 (line in Coconut source)
            return _coconut_tail_call_of(withTranslation)(place, withRotation(radians, drawText(start, s)))  #178 (line in Coconut source)

        if not TYPE_CHECKING: _coconut_lazy_annotate_def(drawn, None, lambda: {"TextSize": lambda: TextSize, "BackendProgram": lambda: BackendProgram, "Unit": lambda: Unit})  #173 (line in Coconut source)


        return _coconut_tail_call_of(withFontStyle(style, textSize(s).__bind__(drawn)).__fmap__)(lambda _: const(Just(s)))  #180 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(render, None, lambda: {"RectSize": lambda: RectSize, "BackendProgram": lambda: BackendProgram, "PickFn": lambda: PickFn, "str": lambda: str})  #172 (line in Coconut source)


    return Renderable(withFontStyle(style, textSize(s).__fmap__(room)), render)  #182 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(rlabel)  #161 (line in Coconut source)


if TYPE_CHECKING:  #185 (line in Coconut source)
    def _across(hta: HTextAnchor, width: float, full: float) -> float:  #185 (line in Coconut source)
        """Where the middle of something goes that's some width."""  #185 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #185 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_0(hta: HTextAnchor, width: float, full: float) -> None:  #185 (line in Coconut source)
        if _coconut.isinstance(hta, _coconut.unhandled_data_type(HTA_Left, 0)[0] or HTA_Left) or _coconut.isinstance(hta, _coconut.unhandled_data_type(HTA_Centre, 0)[0] or HTA_Centre) or _coconut.isinstance(hta, _coconut.unhandled_data_type(HTA_Right, 0)[0] or HTA_Right):  #185 (line in Coconut source)
            pass  #185 (line in Coconut source)
        else:  #185 (line in Coconut source)
            _coconut.match_must_be_total(hta)  #185 (line in Coconut source)

else:  #185 (line in Coconut source)
    @_coconut_match_params('1 hta, width, full', {"hta": 'HTextAnchor', "width": 'float', "full": 'float', "return": 'float'})  #185 (line in Coconut source)
    def _across(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #185 (line in Coconut source)
        """Where the middle of something goes that's some width."""  #185 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #185 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #185 (line in Coconut source)

        if TYPE_CHECKING:  #185 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #185 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #185 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #185 (line in Coconut source)
        if not _coconut_match_check_1:  #188 (line in Coconut source)
            if TYPE_CHECKING:  #188 (line in Coconut source)
                _coconut_match_set_name_width = _coconut_sentinel  #188 (line in Coconut source)
                width = _coconut_sentinel  #188 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("width" not in _coconut_match_kwargs):  #188 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0]  #188 (line in Coconut source)
                _coconut_match_set_name_width = _coconut_match_args[1]  #188 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_1, HTA_Left):  #188 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_fields(_coconut_match_temp_1, HTA_Left, 'HTA_Left', 0)  # type: _coconut_matched_fields  #188 (line in Coconut source)
                    if _coconut_match_temp_2 is not None:  #188 (line in Coconut source)
                        if not _coconut_match_kwargs:  #188 (line in Coconut source)
                            _coconut_match_check_1 = True  #188 (line in Coconut source)
            if _coconut_match_check_1:  #188 (line in Coconut source)
                width = _coconut_match_set_name_width  #188 (line in Coconut source)

                return width / 2  #188 (line in Coconut source)

        if not _coconut_match_check_1:  #189 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #189 (line in Coconut source)
            if TYPE_CHECKING:  #189 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #189 (line in Coconut source)
                _coconut_match_set_name_full = _coconut_sentinel  #189 (line in Coconut source)
                full = _coconut_sentinel  #189 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("full" in _coconut_match_kwargs)):  #189 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0]  #189 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("full")  #189 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_3, HTA_Centre):  #189 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_fields(_coconut_match_temp_3, HTA_Centre, 'HTA_Centre', 0)  # type: _coconut_matched_fields  #189 (line in Coconut source)
                    _coconut_match_set_name_full = _coconut_match_temp_4  #189 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #189 (line in Coconut source)
                        if not _coconut_match_kwargs:  #189 (line in Coconut source)
                            _coconut_match_check_1 = True  #189 (line in Coconut source)
            if _coconut_match_check_1:  #189 (line in Coconut source)
                full = _coconut_match_set_name_full  #189 (line in Coconut source)

                return full / 2  #189 (line in Coconut source)

        if not _coconut_match_check_1:  #190 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #190 (line in Coconut source)
            if TYPE_CHECKING:  #190 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #190 (line in Coconut source)
                _coconut_match_set_name_width = _coconut_sentinel  #190 (line in Coconut source)
                _coconut_match_set_name_full = _coconut_sentinel  #190 (line in Coconut source)
                width = _coconut_sentinel  #190 (line in Coconut source)
                full = _coconut_sentinel  #190 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("width" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("full" in _coconut_match_kwargs)):  #190 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0]  #190 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("width")  #190 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("full")  #190 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_6, HTA_Right):  #190 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_fields(_coconut_match_temp_6, HTA_Right, 'HTA_Right', 0)  # type: _coconut_matched_fields  #190 (line in Coconut source)
                    _coconut_match_set_name_width = _coconut_match_temp_7  #190 (line in Coconut source)
                    _coconut_match_set_name_full = _coconut_match_temp_8  #190 (line in Coconut source)
                    if _coconut_match_temp_9 is not None:  #190 (line in Coconut source)
                        if not _coconut_match_kwargs:  #190 (line in Coconut source)
                            _coconut_match_check_1 = True  #190 (line in Coconut source)
            if _coconut_match_check_1:  #190 (line in Coconut source)
                width = _coconut_match_set_name_width  #190 (line in Coconut source)
                full = _coconut_match_set_name_full  #190 (line in Coconut source)

                return full - width / 2  #190 (line in Coconut source)



        if _coconut_match_check_1 is False:  #185 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _across:', _coconut_match_args, _coconut_match_kwargs)  #185 (line in Coconut source)




if TYPE_CHECKING:  #193 (line in Coconut source)
    def _down(vta: VTextAnchor, height: float, full: float, descent: float) -> float:  #193 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #193 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_1(vta: VTextAnchor, height: float, full: float, descent: float) -> None:  #193 (line in Coconut source)
        if _coconut.isinstance(vta, _coconut.unhandled_data_type(VTA_Top, 0)[0] or VTA_Top) or _coconut.isinstance(vta, _coconut.unhandled_data_type(VTA_Centre, 0)[0] or VTA_Centre) or _coconut.isinstance(vta, _coconut.unhandled_data_type(VTA_Bottom, 0)[0] or VTA_Bottom) or _coconut.isinstance(vta, _coconut.unhandled_data_type(VTA_BaseLine, 0)[0] or VTA_BaseLine):  #193 (line in Coconut source)
            pass  #193 (line in Coconut source)
        else:  #193 (line in Coconut source)
            _coconut.match_must_be_total(vta)  #193 (line in Coconut source)

else:  #193 (line in Coconut source)
    @_coconut_match_params('1 vta, height, full, descent', {"vta": 'VTextAnchor', "height": 'float', "full": 'float', "descent": 'float', "return": 'float'})  #193 (line in Coconut source)
    def _down(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #193 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #193 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #193 (line in Coconut source)

        if TYPE_CHECKING:  #193 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #193 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #193 (line in Coconut source)
        if not _coconut_match_check_2:  #195 (line in Coconut source)
            if TYPE_CHECKING:  #195 (line in Coconut source)
                _coconut_match_set_name_height = _coconut_sentinel  #195 (line in Coconut source)
                height = _coconut_sentinel  #195 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("height" not in _coconut_match_kwargs):  #195 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[0]  #195 (line in Coconut source)
                _coconut_match_set_name_height = _coconut_match_args[1]  #195 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_10, VTA_Top):  #195 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_fields(_coconut_match_temp_10, VTA_Top, 'VTA_Top', 0)  # type: _coconut_matched_fields  #195 (line in Coconut source)
                    if _coconut_match_temp_11 is not None:  #195 (line in Coconut source)
                        if not _coconut_match_kwargs:  #195 (line in Coconut source)
                            _coconut_match_check_2 = True  #195 (line in Coconut source)
            if _coconut_match_check_2:  #195 (line in Coconut source)
                height = _coconut_match_set_name_height  #195 (line in Coconut source)

                return height / 2  #195 (line in Coconut source)

        if not _coconut_match_check_2:  #196 (line in Coconut source)
            if TYPE_CHECKING:  #196 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #196 (line in Coconut source)
                _coconut_match_set_name_full = _coconut_sentinel  #196 (line in Coconut source)
                full = _coconut_sentinel  #196 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("full" not in _coconut_match_kwargs):  #196 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[0]  #196 (line in Coconut source)
                _coconut_match_set_name_full = _coconut_match_args[2]  #196 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_12, VTA_Centre):  #196 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_fields(_coconut_match_temp_12, VTA_Centre, 'VTA_Centre', 0)  # type: _coconut_matched_fields  #196 (line in Coconut source)
                    if _coconut_match_temp_13 is not None:  #196 (line in Coconut source)
                        if not _coconut_match_kwargs:  #196 (line in Coconut source)
                            _coconut_match_check_2 = True  #196 (line in Coconut source)
            if _coconut_match_check_2:  #196 (line in Coconut source)
                full = _coconut_match_set_name_full  #196 (line in Coconut source)

                return full / 2  #196 (line in Coconut source)

        if not _coconut_match_check_2:  #197 (line in Coconut source)
            if TYPE_CHECKING:  #197 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #197 (line in Coconut source)
                _coconut_match_set_name_height = _coconut_sentinel  #197 (line in Coconut source)
                _coconut_match_set_name_full = _coconut_sentinel  #197 (line in Coconut source)
                height = _coconut_sentinel  #197 (line in Coconut source)
                full = _coconut_sentinel  #197 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("height" not in _coconut_match_kwargs) and ("full" not in _coconut_match_kwargs):  #197 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[0]  #197 (line in Coconut source)
                _coconut_match_set_name_height = _coconut_match_args[1]  #197 (line in Coconut source)
                _coconut_match_set_name_full = _coconut_match_args[2]  #197 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_14, VTA_Bottom):  #197 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_fields(_coconut_match_temp_14, VTA_Bottom, 'VTA_Bottom', 0)  # type: _coconut_matched_fields  #197 (line in Coconut source)
                    if _coconut_match_temp_15 is not None:  #197 (line in Coconut source)
                        if not _coconut_match_kwargs:  #197 (line in Coconut source)
                            _coconut_match_check_2 = True  #197 (line in Coconut source)
            if _coconut_match_check_2:  #197 (line in Coconut source)
                height = _coconut_match_set_name_height  #197 (line in Coconut source)
                full = _coconut_match_set_name_full  #197 (line in Coconut source)

                return full - height / 2  #197 (line in Coconut source)

        if not _coconut_match_check_2:  #198 (line in Coconut source)
            if TYPE_CHECKING:  #198 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #198 (line in Coconut source)
                _coconut_match_set_name_height = _coconut_sentinel  #198 (line in Coconut source)
                _coconut_match_set_name_full = _coconut_sentinel  #198 (line in Coconut source)
                _coconut_match_set_name_descent = _coconut_sentinel  #198 (line in Coconut source)
                height = _coconut_sentinel  #198 (line in Coconut source)
                full = _coconut_sentinel  #198 (line in Coconut source)
                descent = _coconut_sentinel  #198 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 1) != ("height" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("full" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("descent" in _coconut_match_kwargs)):  #198 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[0]  #198 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("height")  #198 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("full")  #198 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("descent")  #198 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_16, VTA_BaseLine):  #198 (line in Coconut source)
                    _coconut_match_temp_20 = _coconut_match_fields(_coconut_match_temp_16, VTA_BaseLine, 'VTA_BaseLine', 0)  # type: _coconut_matched_fields  #198 (line in Coconut source)
                    _coconut_match_set_name_height = _coconut_match_temp_17  #198 (line in Coconut source)
                    _coconut_match_set_name_full = _coconut_match_temp_18  #198 (line in Coconut source)
                    _coconut_match_set_name_descent = _coconut_match_temp_19  #198 (line in Coconut source)
                    if _coconut_match_temp_20 is not None:  #198 (line in Coconut source)
                        if not _coconut_match_kwargs:  #198 (line in Coconut source)
                            _coconut_match_check_2 = True  #198 (line in Coconut source)
            if _coconut_match_check_2:  #198 (line in Coconut source)
                height = _coconut_match_set_name_height  #198 (line in Coconut source)
                full = _coconut_match_set_name_full  #198 (line in Coconut source)
                descent = _coconut_match_set_name_descent  #198 (line in Coconut source)

                return full - height / 2 + descent  #198 (line in Coconut source)


# Rectangles:



        if _coconut_match_check_2 is False:  #193 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _down:', _coconut_match_args, _coconut_match_kwargs)  #193 (line in Coconut source)




class _coconut_union_RectCornerStyle(_coconut.union_base):  #204 (line in Coconut source)
    """
    data RectCornerStyle = RCornerSquare | RCornerBevel Double | RCornerRounded Double
    """  #207 (line in Coconut source)
    __slots__ = ()  #204 (line in Coconut source)
    if TYPE_CHECKING:  #204 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[RCornerSquare], _coconut.typing.Type[RCornerBevel], _coconut.typing.Type[RCornerRounded]], ...]]'  #204 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_RectCornerStyle]]'  #204 (line in Coconut source)
    else:  #204 (line in Coconut source)
        _coconut_union_variants = ('RCornerSquare', 'RCornerBevel', 'RCornerRounded')  #204 (line in Coconut source)
_coconut.class_named(_coconut_py_str('RectCornerStyle'))(_coconut_union_RectCornerStyle)  #204 (line in Coconut source)
class RCornerSquare(_coconut_union_RectCornerStyle, _coconut.collections.namedtuple("RCornerSquare", ()), _coconut.union_variant):  #208 (line in Coconut source)
    __slots__ = ()  #208 (line in Coconut source)
    _coconut_is_data = True  #208 (line in Coconut source)
    __match_args__ = ()  #208 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #208 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #208 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #208 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #208 (line in Coconut source)
    def __eq__(self, other):  #208 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #208 (line in Coconut source)
    def __hash__(self):  #208 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #208 (line in Coconut source)
    if not TYPE_CHECKING:  #208 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #208 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #208 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #208 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #208 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #208 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #208 (line in Coconut source)

class RCornerBevel(_coconut_union_RectCornerStyle, _coconut.typing.NamedTuple("RCornerBevel", [("size", 'float')]), _coconut.union_variant):  #209 (line in Coconut source)
    __slots__ = ()  #209 (line in Coconut source)
    _coconut_is_data = True  #209 (line in Coconut source)
    __match_args__ = ('size',)  #209 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #209 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #209 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #209 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #209 (line in Coconut source)
    def __eq__(self, other):  #209 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #209 (line in Coconut source)
    def __hash__(self):  #209 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #209 (line in Coconut source)
    if not TYPE_CHECKING:  #209 (line in Coconut source)
        size: float  #209 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #209 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #209 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #209 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #209 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #209 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (size,) = _coconut.data_field_getters(1)  #209 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #209 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('size',))  #209 (line in Coconut source)
class RCornerRounded(_coconut_union_RectCornerStyle, _coconut.typing.NamedTuple("RCornerRounded", [("radius", 'float')]), _coconut.union_variant):  #210 (line in Coconut source)
    __slots__ = ()  #210 (line in Coconut source)
    _coconut_is_data = True  #210 (line in Coconut source)
    __match_args__ = ('radius',)  #210 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #210 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #210 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #210 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #210 (line in Coconut source)
    def __eq__(self, other):  #210 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #210 (line in Coconut source)
    def __hash__(self):  #210 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #210 (line in Coconut source)
    if not TYPE_CHECKING:  #210 (line in Coconut source)
        radius: float  #210 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #210 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #210 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #210 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #210 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #210 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (radius,) = _coconut.data_field_getters(1)  #210 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #210 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('radius',))  #210 (line in Coconut source)


if TYPE_CHECKING:  #204 (line in Coconut source)
    RectCornerStyle = RCornerSquare | RCornerBevel | RCornerRounded  #204 (line in Coconut source)
else:  #204 (line in Coconut source)
    _coconut_union_RectCornerStyle.__union_variants__ = (RCornerSquare, RCornerBevel, RCornerRounded)  #204 (line in Coconut source)
    _coconut_union_RectCornerStyle.__union__ = _coconut_union_RectCornerStyle  #204 (line in Coconut source)
    RectCornerStyle = _coconut_union_RectCornerStyle  #204 (line in Coconut source)

class Rectangle(_coconut.typing.NamedTuple("Rectangle", [("minsize", 'RectSize'), ("fill_style", 'Maybe[FillStyle]'), ("line_style", 'Maybe[LineStyle]'), ("corner_style", 'RectCornerStyle')])):  #213 (line in Coconut source)
    """
    data Rectangle = Rectangle {_rect_minsize, _rect_fillStyle, _rect_lineStyle, _rect_cornerStyle}
    """  #221 (line in Coconut source)
    __slots__ = ()  #213 (line in Coconut source)
    _coconut_is_data = True  #213 (line in Coconut source)
    __match_args__ = ('minsize', 'fill_style', 'line_style', 'corner_style')  #213 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #213 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #213 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #213 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #213 (line in Coconut source)
    def __eq__(self, other):  #213 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #213 (line in Coconut source)
    def __hash__(self):  #213 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #213 (line in Coconut source)
    if not TYPE_CHECKING:  #213 (line in Coconut source)
        minsize: RectSize  #213 (line in Coconut source)
        fill_style: Maybe[FillStyle]  #213 (line in Coconut source)
        line_style: Maybe[LineStyle]  #213 (line in Coconut source)
        corner_style: RectCornerStyle  #213 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #213 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #213 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #213 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #213 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #213 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (minsize, fill_style, line_style, corner_style,) = _coconut.data_field_getters(4)  #213 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #213 (line in Coconut source)
    def __new__(cls,  #213 (line in Coconut source)
        minsize: RectSize=(0, 0),  #214 (line in Coconut source)
        fill_style: Maybe[FillStyle]=nothing,  #215 (line in Coconut source)
        line_style: Maybe[LineStyle]=nothing,  #216 (line in Coconut source)
        corner_style: RectCornerStyle=RCornerSquare()):  #217 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (minsize, fill_style, line_style, corner_style))  #213 (line in Coconut source)
    if not TYPE_CHECKING:  #213 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2], 3: __new__.__defaults__[3]}  #213 (line in Coconut source)
        _field_defaults = {"minsize": __new__.__defaults__[0], "fill_style": __new__.__defaults__[1], "line_style": __new__.__defaults__[2], "corner_style": __new__.__defaults__[3]}  #213 (line in Coconut source)

    @_coconut_tco  #222 (line in Coconut source)
    def __toRenderable__(self) -> Renderable[T.Any]:  #222 (line in Coconut source)
        return _coconut_tail_call_of(rectangleToRenderable)(self)  #222 (line in Coconut source)


#: rect_minsize :: Lens' Rectangle RectSize

    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('minsize', 'fill_style', 'line_style', 'corner_style'))  #222 (line in Coconut source)

rect_minsize: Lens = field("minsize")  #226 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #226 (line in Coconut source)
#: rect_fillStyle :: Lens' Rectangle (Maybe FillStyle)
rect_fillStyle: Lens = field("fill_style")  #228 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #228 (line in Coconut source)
#: rect_lineStyle :: Lens' Rectangle (Maybe LineStyle)
rect_lineStyle: Lens = field("line_style")  #230 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #230 (line in Coconut source)
#: rect_cornerStyle :: Lens' Rectangle RectCornerStyle
rect_cornerStyle: Lens = field("corner_style")  #232 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #232 (line in Coconut source)


def rectangleToRenderable(r: Rectangle) -> Renderable[T.Any]:  #235 (line in Coconut source)
    """
    rectangleToRenderable :: Rectangle -> Renderable a
    """  #238 (line in Coconut source)
    return Renderable(pure(r.minsize), lambda size: drawRectangle(Point(0, 0), r._replace(minsize=size)))  #239 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(rectangleToRenderable)  #235 (line in Coconut source)


@do  #242 (line in Coconut source)
async def drawRectangle(p: Point, r: Rectangle) -> BackendProgram[PickFn[T.Any]]:  #243 (line in Coconut source)
    """
    drawRectangle :: Point -> Rectangle -> BackendProgram (PickFn a)
    -- with its top left corner at a point
    """  #247 (line in Coconut source)
    outline = _outline(r.corner_style, p.x, p.y, p.x + r.minsize[0], p.y + r.minsize[1])  #248 (line in Coconut source)
    _coconut_case_match_to_0 = r.fill_style  #249 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #250 (line in Coconut source)
    if TYPE_CHECKING:  #250 (line in Coconut source)
        _coconut_match_set_name_style = _coconut_sentinel  #250 (line in Coconut source)
        style = _coconut_sentinel  #250 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Just):  #250 (line in Coconut source)
        _coconut_match_temp_21 = _coconut_match_fields(_coconut_case_match_to_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #250 (line in Coconut source)
        if _coconut_match_temp_21 is not None:  #250 (line in Coconut source)
            _coconut_match_set_name_style = _coconut_match_temp_21[0]  #250 (line in Coconut source)
            _coconut_case_match_check_0 = True  #250 (line in Coconut source)
    if _coconut_case_match_check_0:  #250 (line in Coconut source)
        style = _coconut_match_set_name_style  #250 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #250 (line in Coconut source)
        await withFillStyle(style, fillPath(outline))  #251 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #252 (line in Coconut source)
        pass  #253 (line in Coconut source)
    _coconut_case_match_to_1 = r.line_style  #254 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #255 (line in Coconut source)
    if TYPE_CHECKING:  #255 (line in Coconut source)
        _coconut_match_set_name_style_ = _coconut_sentinel  #255 (line in Coconut source)
        style_ = _coconut_sentinel  #255 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_1, Just):  #255 (line in Coconut source)
        _coconut_match_temp_22 = _coconut_match_fields(_coconut_case_match_to_1, Just, 'Just', 1)  # type: _coconut_matched_fields  #255 (line in Coconut source)
        if _coconut_match_temp_22 is not None:  #255 (line in Coconut source)
            _coconut_match_set_name_style_ = _coconut_match_temp_22[0]  #255 (line in Coconut source)
            _coconut_case_match_check_1 = True  #255 (line in Coconut source)
    if _coconut_case_match_check_1:  #255 (line in Coconut source)
        style_ = _coconut_match_set_name_style_  #255 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #255 (line in Coconut source)
        await withLineStyle(style_, strokePath(outline))  #256 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #257 (line in Coconut source)
        pass  #258 (line in Coconut source)
    return pure(nullPickFn)  #259 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(drawRectangle)  #242 (line in Coconut source)


if TYPE_CHECKING:  #262 (line in Coconut source)
    @_coconut_tco  #262 (line in Coconut source)
    def _outline(corner: RectCornerStyle, x0: float, y0: float, x1: float, y1: float) -> Path:  #262 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #262 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_2(corner: RectCornerStyle, x0: float, y0: float, x1: float, y1: float) -> None:  #262 (line in Coconut source)
        if _coconut.isinstance(corner, RCornerSquare) or _coconut.isinstance(corner, RCornerBevel) or _coconut.isinstance(corner, RCornerRounded):  #262 (line in Coconut source)
            pass  #262 (line in Coconut source)
        else:  #262 (line in Coconut source)
            _coconut.match_must_be_total(corner)  #262 (line in Coconut source)

else:  #262 (line in Coconut source)
    @_coconut_tco  #262 (line in Coconut source)
    @_coconut_match_params('1 corner, x0, y0, x1, y1', {"corner": 'RectCornerStyle', "x0": 'float', "y0": 'float', "x1": 'float', "y1": 'float', "return": 'Path'})  #263 (line in Coconut source)
    def _outline(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #262 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #262 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #262 (line in Coconut source)

        if TYPE_CHECKING:  #262 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #262 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #262 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #262 (line in Coconut source)
        if not _coconut_match_check_3:  #264 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #264 (line in Coconut source)
            if TYPE_CHECKING:  #264 (line in Coconut source)
                _coconut_match_set_name_x0 = _coconut_sentinel  #264 (line in Coconut source)
                _coconut_match_set_name_y0 = _coconut_sentinel  #264 (line in Coconut source)
                _coconut_match_set_name_x1 = _coconut_sentinel  #264 (line in Coconut source)
                _coconut_match_set_name_y1 = _coconut_sentinel  #264 (line in Coconut source)
                x0 = _coconut_sentinel  #264 (line in Coconut source)
                y0 = _coconut_sentinel  #264 (line in Coconut source)
                x1 = _coconut_sentinel  #264 (line in Coconut source)
                y1 = _coconut_sentinel  #264 (line in Coconut source)
            if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 5) and ((_coconut_match_args_len > 1) != ("x0" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("y0" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("x1" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 4) != ("y1" in _coconut_match_kwargs)):  #264 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[0]  #264 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x0")  #264 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("y0")  #264 (line in Coconut source)
                _coconut_match_temp_26 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("x1")  #264 (line in Coconut source)
                _coconut_match_temp_27 = _coconut_match_args[4] if _coconut_match_args_len > 4 else _coconut_match_kwargs.pop("y1")  #264 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_23, RCornerSquare):  #264 (line in Coconut source)
                    _coconut_match_temp_28 = _coconut_match_temp_23 if _coconut_type(_coconut_match_temp_23) is RCornerSquare and _coconut.len(_coconut_match_temp_23) == 0 else _coconut_match_data_fields(_coconut_match_temp_23, RCornerSquare, 'RCornerSquare', 0)  #264 (line in Coconut source)
                    _coconut_match_set_name_x0 = _coconut_match_temp_24  #264 (line in Coconut source)
                    _coconut_match_set_name_y0 = _coconut_match_temp_25  #264 (line in Coconut source)
                    _coconut_match_set_name_x1 = _coconut_match_temp_26  #264 (line in Coconut source)
                    _coconut_match_set_name_y1 = _coconut_match_temp_27  #264 (line in Coconut source)
                    if _coconut_match_temp_28 is not None:  #264 (line in Coconut source)
                        if not _coconut_match_kwargs:  #264 (line in Coconut source)
                            _coconut_match_check_3 = True  #264 (line in Coconut source)
            if _coconut_match_check_3:  #264 (line in Coconut source)
                x0 = _coconut_match_set_name_x0  #264 (line in Coconut source)
                y0 = _coconut_match_set_name_y0  #264 (line in Coconut source)
                x1 = _coconut_match_set_name_x1  #264 (line in Coconut source)
                y1 = _coconut_match_set_name_y1  #264 (line in Coconut source)

                return _coconut_tail_call_of(rectPath)(Rect(Point(x0, y0), Point(x1, y1)))  #264 (line in Coconut source)

        if not _coconut_match_check_3:  #265 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #265 (line in Coconut source)
            if TYPE_CHECKING:  #265 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #265 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_sentinel  #265 (line in Coconut source)
                _coconut_match_set_name_x0 = _coconut_sentinel  #265 (line in Coconut source)
                _coconut_match_set_name_y0 = _coconut_sentinel  #265 (line in Coconut source)
                _coconut_match_set_name_x1 = _coconut_sentinel  #265 (line in Coconut source)
                _coconut_match_set_name_y1 = _coconut_sentinel  #265 (line in Coconut source)
                s = _coconut_sentinel  #265 (line in Coconut source)
                x0 = _coconut_sentinel  #265 (line in Coconut source)
                y0 = _coconut_sentinel  #265 (line in Coconut source)
                x1 = _coconut_sentinel  #265 (line in Coconut source)
                y1 = _coconut_sentinel  #265 (line in Coconut source)
            if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 5) and ((_coconut_match_args_len > 1) != ("x0" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("y0" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("x1" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 4) != ("y1" in _coconut_match_kwargs)):  #265 (line in Coconut source)
                _coconut_match_temp_29 = _coconut_match_args[0]  #265 (line in Coconut source)
                _coconut_match_temp_30 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x0")  #265 (line in Coconut source)
                _coconut_match_temp_31 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("y0")  #265 (line in Coconut source)
                _coconut_match_temp_32 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("x1")  #265 (line in Coconut source)
                _coconut_match_temp_33 = _coconut_match_args[4] if _coconut_match_args_len > 4 else _coconut_match_kwargs.pop("y1")  #265 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_29, RCornerBevel):  #265 (line in Coconut source)
                    _coconut_match_temp_34 = _coconut_match_temp_29 if _coconut_type(_coconut_match_temp_29) is RCornerBevel and _coconut.len(_coconut_match_temp_29) == 1 else _coconut_match_data_fields(_coconut_match_temp_29, RCornerBevel, 'RCornerBevel', 1)  #265 (line in Coconut source)
                    _coconut_match_set_name_x0 = _coconut_match_temp_30  #265 (line in Coconut source)
                    _coconut_match_set_name_y0 = _coconut_match_temp_31  #265 (line in Coconut source)
                    _coconut_match_set_name_x1 = _coconut_match_temp_32  #265 (line in Coconut source)
                    _coconut_match_set_name_y1 = _coconut_match_temp_33  #265 (line in Coconut source)
                    if _coconut_match_temp_34 is not None:  #265 (line in Coconut source)
                        _coconut_match_set_name_s = _coconut_match_temp_34[0]  #265 (line in Coconut source)
                        if not _coconut_match_kwargs:  #265 (line in Coconut source)
                            _coconut_match_check_3 = True  #265 (line in Coconut source)
            if _coconut_match_check_3:  #265 (line in Coconut source)
                s = _coconut_match_set_name_s  #265 (line in Coconut source)
                x0 = _coconut_match_set_name_x0  #265 (line in Coconut source)
                y0 = _coconut_match_set_name_y0  #265 (line in Coconut source)
                x1 = _coconut_match_set_name_x1  #265 (line in Coconut source)
                y1 = _coconut_match_set_name_y1  #265 (line in Coconut source)

                return _coconut_tail_call_of(polyline(starmap(Point, [  #265 (line in Coconut source)
                    (x0, y0 + s), (x0, y1 - s), (x0 + s, y1), (x1 - s, y1), (x1, y1 - s), (x1, y0 + s), (x1 - s, y0), (x0 + s, y0)  #266 (line in Coconut source)
                    ])).__mappend__)(close)  #267 (line in Coconut source)

        if not _coconut_match_check_3:  #268 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #268 (line in Coconut source)
            if TYPE_CHECKING:  #268 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #268 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_sentinel  #268 (line in Coconut source)
                _coconut_match_set_name_x0 = _coconut_sentinel  #268 (line in Coconut source)
                _coconut_match_set_name_y0 = _coconut_sentinel  #268 (line in Coconut source)
                _coconut_match_set_name_x1 = _coconut_sentinel  #268 (line in Coconut source)
                _coconut_match_set_name_y1 = _coconut_sentinel  #268 (line in Coconut source)
                s = _coconut_sentinel  #268 (line in Coconut source)
                x0 = _coconut_sentinel  #268 (line in Coconut source)
                y0 = _coconut_sentinel  #268 (line in Coconut source)
                x1 = _coconut_sentinel  #268 (line in Coconut source)
                y1 = _coconut_sentinel  #268 (line in Coconut source)
            if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 5) and ((_coconut_match_args_len > 1) != ("x0" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("y0" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("x1" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 4) != ("y1" in _coconut_match_kwargs)):  #268 (line in Coconut source)
                _coconut_match_temp_35 = _coconut_match_args[0]  #268 (line in Coconut source)
                _coconut_match_temp_36 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x0")  #268 (line in Coconut source)
                _coconut_match_temp_37 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("y0")  #268 (line in Coconut source)
                _coconut_match_temp_38 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("x1")  #268 (line in Coconut source)
                _coconut_match_temp_39 = _coconut_match_args[4] if _coconut_match_args_len > 4 else _coconut_match_kwargs.pop("y1")  #268 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_35, RCornerRounded):  #268 (line in Coconut source)
                    _coconut_match_temp_40 = _coconut_match_temp_35 if _coconut_type(_coconut_match_temp_35) is RCornerRounded and _coconut.len(_coconut_match_temp_35) == 1 else _coconut_match_data_fields(_coconut_match_temp_35, RCornerRounded, 'RCornerRounded', 1)  #268 (line in Coconut source)
                    _coconut_match_set_name_x0 = _coconut_match_temp_36  #268 (line in Coconut source)
                    _coconut_match_set_name_y0 = _coconut_match_temp_37  #268 (line in Coconut source)
                    _coconut_match_set_name_x1 = _coconut_match_temp_38  #268 (line in Coconut source)
                    _coconut_match_set_name_y1 = _coconut_match_temp_39  #268 (line in Coconut source)
                    if _coconut_match_temp_40 is not None:  #268 (line in Coconut source)
                        _coconut_match_set_name_s = _coconut_match_temp_40[0]  #268 (line in Coconut source)
                        if not _coconut_match_kwargs:  #268 (line in Coconut source)
                            _coconut_match_check_3 = True  #268 (line in Coconut source)
            if _coconut_match_check_3:  #268 (line in Coconut source)
                s = _coconut_match_set_name_s  #268 (line in Coconut source)
                x0 = _coconut_match_set_name_x0  #268 (line in Coconut source)
                y0 = _coconut_match_set_name_y0  #268 (line in Coconut source)
                x1 = _coconut_match_set_name_x1  #268 (line in Coconut source)
                y1 = _coconut_match_set_name_y1  #268 (line in Coconut source)

                return _coconut_tail_call_of(arcNeg(Point(x0 + s, y1 - s), s, math.pi, math.pi / 2).__mconcat__)([  #268 (line in Coconut source)
                    arcNeg(Point(x1 - s, y1 - s), s, math.pi / 2, 0),  #269 (line in Coconut source)
                    arcNeg(Point(x1 - s, y0 + s), s, 0, -math.pi / 2),  #270 (line in Coconut source)
                    arcNeg(Point(x0 + s, y0 + s), s, -math.pi / 2, -math.pi),  #271 (line in Coconut source)
                    close])  #272 (line in Coconut source)



        if _coconut_match_check_3 is False:  #262 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _outline:', _coconut_match_args, _coconut_match_kwargs)  #262 (line in Coconut source)




__all__ = [  #276 (line in Coconut source)
    "PickFn",  #277 (line in Coconut source)
    "nullPickFn",  #278 (line in Coconut source)
    "Renderable",  #279 (line in Coconut source)
    "toRenderable",  #280 (line in Coconut source)
    "spacer",  #281 (line in Coconut source)
    "emptyRenderable",  #282 (line in Coconut source)
    "spacer1",  #283 (line in Coconut source)
    "setPickFn",  #284 (line in Coconut source)
    "mapMaybePickFn",  #285 (line in Coconut source)
    "mapPickFn",  #286 (line in Coconut source)
    "addMargins",  #287 (line in Coconut source)
    "fillBackground",  #288 (line in Coconut source)
    "embedRenderable",  #289 (line in Coconut source)
    "label",  #290 (line in Coconut source)
    "rlabel",  #291 (line in Coconut source)
    "RectCornerStyle",  #292 (line in Coconut source)
    "RCornerSquare",  #293 (line in Coconut source)
    "RCornerBevel",  #294 (line in Coconut source)
    "RCornerRounded",  #295 (line in Coconut source)
    "Rectangle",  #296 (line in Coconut source)
    "rect_minsize",  #297 (line in Coconut source)
    "rect_fillStyle",  #298 (line in Coconut source)
    "rect_lineStyle",  #299 (line in Coconut source)
    "rect_cornerStyle",  #300 (line in Coconut source)
    "rectangleToRenderable",  #301 (line in Coconut source)
    "drawRectangle"]  #302 (line in Coconut source)
