#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x17e2f784

# Compiled with Coconut version 3.4.0-post_dev142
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
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev142', '39', True)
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



import math  #9 (line in Coconut source)
if TYPE_CHECKING:  #10 (line in Coconut source)
    import typing as T  #10 (line in Coconut source)
else:  #10 (line in Coconut source)
    try:  #10 (line in Coconut source)
        T = _coconut.typing  #10 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #10 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #10 (line in Coconut source)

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
from prelude.Graphics.Rendering.Chart.Geometry import Path  #48 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Geometry import Point  #48 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Geometry import Rect  #48 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Geometry import RectSize  #48 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Geometry import arcNeg  #48 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Geometry import close  #48 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Geometry import polyline  #48 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Geometry import rectPath  #48 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #60 (line in Coconut source)
if TYPE_CHECKING:  #60 (line in Coconut source)
    PickFn = _coconut.TypeAliasType("PickFn", '_coconut.typing.Callable[[Point], Maybe[_coconut_typevar_A_0]]', type_params=(_coconut_typevar_A_0,))  # type: _coconut.typing.TypeAlias  #60 (line in Coconut source)
else:  #60 (line in Coconut source)
    PickFn = _coconut_type_alias('PickFn', '_coconut.typing.Callable[[Point], Maybe[_coconut_typevar_A_0]]', _coconut.globals(), None, None, (_coconut_typevar_A_0,))  #60 (line in Coconut source)



#: nullPickFn :: PickFn a
nullPickFn: PickFn[T.Any] = const(nothing)  #64 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #64 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #67 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #74 (line in Coconut source)
if TYPE_CHECKING:  #67 (line in Coconut source)
    class _coconut_data_fields_Renderable(_coconut.typing.Tuple['BackendProgram[RectSize]', '_coconut.typing.Callable[[RectSize], BackendProgram[PickFn[_coconut_typevar_A_1]]]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_1]):  #67 (line in Coconut source)
        __match_args__ = ('minsize', 'render')  #67 (line in Coconut source)
        def __new__(cls,  #67 (line in Coconut source)
            minsize: 'BackendProgram[RectSize]',  #68 (line in Coconut source)
            render: '_coconut.typing.Callable[[RectSize], BackendProgram[PickFn[_coconut_typevar_A_1]]]'):  #69 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #67 (line in Coconut source)
        @_coconut.property  #67 (line in Coconut source)
        def minsize(self) -> 'BackendProgram[RectSize]':  #67 (line in Coconut source)
            raise _coconut.NotImplementedError()  #67 (line in Coconut source)
        @_coconut.property  #67 (line in Coconut source)
        def render(self) -> '_coconut.typing.Callable[[RectSize], BackendProgram[PickFn[_coconut_typevar_A_1]]]':  #67 (line in Coconut source)
            raise _coconut.NotImplementedError()  #67 (line in Coconut source)
else:  #67 (line in Coconut source)
    class _coconut_data_fields_Renderable(_coconut.NamedTuple("Renderable", [("minsize", 'BackendProgram[RectSize]'), ("render", '_coconut.typing.Callable[[RectSize], BackendProgram[PickFn[_coconut_typevar_A_1]]]')]), _coconut.typing.Generic[_coconut_typevar_A_1]):  #67 (line in Coconut source)
        __slots__ = ()  #67 (line in Coconut source)
class Renderable(_coconut_data_fields_Renderable[_coconut_typevar_A_1], _coconut.typing.Generic[_coconut_typevar_A_1]):  #67 (line in Coconut source)
    """
    data Renderable a = Renderable {minsize :: BackendProgram RectSize, render :: RectSize -> BackendProgram (PickFn a)}
    """  #73 (line in Coconut source)
    __slots__ = ()  #67 (line in Coconut source)
    _coconut_is_data = True  #67 (line in Coconut source)
    __match_args__ = ('minsize', 'render')  #67 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #67 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #67 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #67 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #67 (line in Coconut source)
    def __eq__(self, other):  #67 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #67 (line in Coconut source)
    def __hash__(self):  #67 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #67 (line in Coconut source)
    if not TYPE_CHECKING:  #67 (line in Coconut source)
        minsize: BackendProgram[RectSize]  #67 (line in Coconut source)
        render: _coconut.typing.Callable[[RectSize], BackendProgram[PickFn[_coconut_typevar_A_1]]]  #67 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #67 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #67 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #67 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #67 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #67 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #67 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (minsize, render,) = _coconut.data_field_getters(2)  #67 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #67 (line in Coconut source)

    @_coconut_tco  #74 (line in Coconut source)
    def __fmap__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_1], _coconut_typevar_B_0]) -> Renderable[_coconut_typevar_B_0]:  #74 (line in Coconut source)
        return _coconut_tail_call_of(mapPickFn)(func, self)  #74 (line in Coconut source)


    def __toRenderable__(self) -> Renderable[T.Any]:  #76 (line in Coconut source)
        return self  #76 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('minsize', 'render'))  #76 (line in Coconut source)

@_coconut_tco  #79 (line in Coconut source)
def toRenderable(x: T.Any) -> Renderable[T.Any]:  #79 (line in Coconut source)
    """
    toRenderable :: ToRenderable a => a -> Renderable ()
    -- anything that defines __toRenderable__
    """  #83 (line in Coconut source)
    if not (defines)(x, "__toRenderable__"):  #84 (line in Coconut source)
        raise TypeError(f"can't be drawn as a chart: {x!r}")  #85 (line in Coconut source)
    return _coconut_tail_call_of(method(x, "__toRenderable__"))()  #86 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toRenderable)  #79 (line in Coconut source)


def spacer(size: RectSize) -> Renderable[T.Any]:  #89 (line in Coconut source)
    """
    spacer :: RectSize -> Renderable a
    -- nothing, that takes up room
    """  #93 (line in Coconut source)
    return Renderable(pure(size), lambda _: pure(nullPickFn))  #94 (line in Coconut source)


#: emptyRenderable :: Renderable a
if not TYPE_CHECKING: _coconut_lazy_annotate_def(spacer)  #89 (line in Coconut source)


emptyRenderable: Renderable[T.Any] = spacer((0, 0))  #98 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #98 (line in Coconut source)


def spacer1(r: Renderable) -> Renderable[T.Any]:  #101 (line in Coconut source)
    """
    spacer1 :: Renderable a -> Renderable b
    -- nothing, that takes up as much room as something else
    """  #105 (line in Coconut source)
    return Renderable(r.minsize, lambda _: pure(nullPickFn))  #106 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(spacer1)  #101 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #109 (line in Coconut source)

def setPickFn(pick: PickFn[_coconut_typevar_A_2], r: Renderable) -> Renderable[_coconut_typevar_A_2]:  #109 (line in Coconut source)
    """
    setPickFn :: PickFn b -> Renderable a -> Renderable b
    """  #112 (line in Coconut source)
    return Renderable(r.minsize, lambda size: r.render(size).__fmap__(lambda _: pick))  #113 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setPickFn)  #109 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #116 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #116 (line in Coconut source)

def mapMaybePickFn(func: _coconut.typing.Callable[[_coconut_typevar_A_3], Maybe[_coconut_typevar_B_1]], r: Renderable[_coconut_typevar_A_3]) -> Renderable[_coconut_typevar_B_1]:  #116 (line in Coconut source)
    """
    mapMaybePickFn :: (a -> Maybe b) -> Renderable a -> Renderable b
    """  #119 (line in Coconut source)
    return Renderable(  #120 (line in Coconut source)
        r.minsize, lambda size: r.render(size).__fmap__(lambda pick: lambda p: pick(p).__bind__(func)))  #121 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapMaybePickFn)  #116 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #125 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #125 (line in Coconut source)

@_coconut_tco  #128 (line in Coconut source)
def mapPickFn(func: _coconut.typing.Callable[[_coconut_typevar_A_4], _coconut_typevar_B_2], r: Renderable[_coconut_typevar_A_4]) -> Renderable[_coconut_typevar_B_2]:  #125 (line in Coconut source)
    """
    mapPickFn :: (a -> b) -> Renderable a -> Renderable b
    """  #128 (line in Coconut source)
    return _coconut_tail_call_of(mapMaybePickFn)(_coconut_base_compose(func, (Just, 0, False)), r)  #129 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapPickFn)  #125 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #132 (line in Coconut source)

def addMargins(  #132 (line in Coconut source)
    margins: (_coconut.typing.Tuple[float, float, float, float]),  #133 (line in Coconut source)
    r: Renderable[_coconut_typevar_A_5]  #134 (line in Coconut source)
    ) -> Renderable[_coconut_typevar_A_5]:  #135 (line in Coconut source)
    """
    addMargins :: (Double, Double, Double, Double) -> Renderable a -> Renderable a
    -- with space at its top, bottom, left, and right
    """  #139 (line in Coconut source)
    top, bottom, left, right = margins  #140 (line in Coconut source)

    @_coconut_tco  #142 (line in Coconut source)
    def render(size: RectSize) -> BackendProgram[PickFn[_coconut_typevar_A_5]]:  #142 (line in Coconut source)
        width, height = size  #143 (line in Coconut source)
        inside = lambda p: left <= p.x <= width - right and top <= p.y <= height - bottom  #144 (line in Coconut source)
        return _coconut_tail_call_of(withTranslation(Point(left, top), r.render((width - left - right, height - top - bottom))).__fmap__)(  #145 (line in Coconut source)
            lambda pick: lambda p: pick(Point(p.x - left, p.y - top)) if inside(p) else nothing)  #146 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(render, None, lambda: {"RectSize": lambda: RectSize, "BackendProgram": lambda: BackendProgram, "PickFn": lambda: PickFn, "_coconut_typevar_A_5": lambda: _coconut_typevar_A_5})  #142 (line in Coconut source)


    if TYPE_CHECKING:  #149 (line in Coconut source)
        _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([((width + left + right, height + top + bottom)) for [width, height] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #151 (line in Coconut source)
    else:  #149 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #149 (line in Coconut source)
        def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #149 (line in Coconut source)
            if TYPE_CHECKING:  #149 (line in Coconut source)
                _coconut_match_set_name_width = _coconut.unmatched  #149 (line in Coconut source)
                _coconut_match_set_name_height = _coconut.unmatched  #149 (line in Coconut source)
                width = _coconut.unmatched  #151 (line in Coconut source)
                height = _coconut.unmatched  #151 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #151 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #149 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #149 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((width, height))', _coconut_match_args, _coconut_match_kwargs)  #149 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_match_args[0]  #149 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_0) == 2)):  #149 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((width, height))', _coconut_match_args, _coconut_match_kwargs)  #149 (line in Coconut source)
            _coconut_match_set_name_width = _coconut_match_temp_0[0]  #149 (line in Coconut source)
            _coconut_match_set_name_height = _coconut_match_temp_0[1]  #149 (line in Coconut source)
            if _coconut_match_kwargs:  #149 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((width, height))', _coconut_match_args, _coconut_match_kwargs)  #149 (line in Coconut source)
            width = _coconut_match_set_name_width  #149 (line in Coconut source)
            height = _coconut_match_set_name_height  #149 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #149 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((width, height))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #149 (line in Coconut source)
            return (width + left + right, height + top + bottom)  #151 (line in Coconut source)

    return Renderable(  #149 (line in Coconut source)
        r.minsize.__fmap__(  #150 (line in Coconut source)
            (((lambda _coconut_lambda_arg_0: ([((width + left + right, height + top + bottom)) for [width, height] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0))),  #151 (line in Coconut source)
        render)  #153 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(addMargins)  #132 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #157 (line in Coconut source)

def fillBackground(style: FillStyle, r: Renderable[_coconut_typevar_A_6]) -> Renderable[_coconut_typevar_A_6]:  #157 (line in Coconut source)
    """
    fillBackground :: FillStyle -> Renderable a -> Renderable a
    """  #160 (line in Coconut source)
    return Renderable(r.minsize, lambda size: withFillStyle(  #161 (line in Coconut source)
        style,  #162 (line in Coconut source)
        alignFillPath(rectPath(Rect(Point(0, 0), Point(*size)))).__bind__(fillPath)  #163 (line in Coconut source)
        ).__bind__(lambda _: r.render(size)))  #164 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fillBackground)  #157 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #167 (line in Coconut source)

def embedRenderable(program: BackendProgram[Renderable[_coconut_typevar_A_7]]) -> Renderable[_coconut_typevar_A_7]:  #167 (line in Coconut source)
    """
    embedRenderable :: BackendProgram (Renderable a) -> Renderable a
    -- something that depends on the size of text
    """  #171 (line in Coconut source)
    return Renderable(  #172 (line in Coconut source)
        program.__bind__(((lambda _coconut_obj: _coconut_obj.minsize) if TYPE_CHECKING else _coconut.operator.attrgetter("minsize"))), lambda size: program.__bind__(_coconut.operator.methodcaller("render", size)))  #173 (line in Coconut source)


# Text:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(embedRenderable)  #167 (line in Coconut source)


@_coconut_tco  #180 (line in Coconut source)
def label(  #180 (line in Coconut source)
    style: FontStyle,  #181 (line in Coconut source)
    hta: HTextAnchor,  #182 (line in Coconut source)
    vta: VTextAnchor,  #183 (line in Coconut source)
    s: str  #184 (line in Coconut source)
    ) -> Renderable[str]:  #185 (line in Coconut source)
    """
    label :: FontStyle -> HTextAnchor -> VTextAnchor -> String -> Renderable String
    -- some text, in some part of the room that it gets
    """  #189 (line in Coconut source)
    return _coconut_tail_call_of(rlabel)(style, hta, vta, 0, s)  #190 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(label)  #180 (line in Coconut source)


def rlabel(  #193 (line in Coconut source)
    style: FontStyle,  #194 (line in Coconut source)
    hta: HTextAnchor,  #195 (line in Coconut source)
    vta: VTextAnchor,  #196 (line in Coconut source)
    angle: float,  #197 (line in Coconut source)
    s: str  #198 (line in Coconut source)
    ) -> Renderable[str]:  #199 (line in Coconut source)
    """
    rlabel :: FontStyle -> HTextAnchor -> VTextAnchor -> Double -> String -> Renderable String
    -- at an angle in degrees
    """  #203 (line in Coconut source)
    radians = math.radians(angle)  #204 (line in Coconut source)
    c, s_ = abs(math.cos(radians)), abs(math.sin(radians))  #205 (line in Coconut source)

    def room(size: TextSize) -> RectSize:  #207 (line in Coconut source)
        return (size.textSizeWidth * c + size.textSizeHeight * s_,  #208 (line in Coconut source)
            size.textSizeWidth * s_ + size.textSizeHeight * c)  #209 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(room, None, lambda: {"TextSize": lambda: TextSize, "RectSize": lambda: RectSize})  #207 (line in Coconut source)


    @_coconut_tco  #212 (line in Coconut source)
    def render(size: RectSize) -> BackendProgram[PickFn[str]]:  #212 (line in Coconut source)
        @_coconut_tco  #213 (line in Coconut source)
        def drawn(ts: TextSize) -> BackendProgram[Unit]:  #213 (line in Coconut source)
            width, height = room(ts)  #214 (line in Coconut source)
            place = Point(  #215 (line in Coconut source)
                _across(hta, width, size[0]),  #216 (line in Coconut source)
                _down(vta, height, size[1], ts.textSizeDescent * c))  #217 (line in Coconut source)
            # (around the middle of the text's box)
            start = Point(  #220 (line in Coconut source)
                -ts.textSizeWidth / 2, ts.textSizeHeight / 2 - ts.textSizeDescent)  #221 (line in Coconut source)
            return _coconut_tail_call_of(withTranslation)(place, withRotation(radians, drawText(start, s)))  #223 (line in Coconut source)

        if not TYPE_CHECKING: _coconut_lazy_annotate_def(drawn, None, lambda: {"TextSize": lambda: TextSize, "BackendProgram": lambda: BackendProgram, "Unit": lambda: Unit})  #213 (line in Coconut source)


        return _coconut_tail_call_of(withFontStyle(style, textSize(s).__bind__(drawn)).__fmap__)(  #225 (line in Coconut source)
            lambda _: const(Just(s)))  #226 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(render, None, lambda: {"RectSize": lambda: RectSize, "BackendProgram": lambda: BackendProgram, "PickFn": lambda: PickFn, "str": lambda: str})  #212 (line in Coconut source)


    return Renderable(withFontStyle(style, textSize(s).__fmap__(room)), render)  #229 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(rlabel)  #193 (line in Coconut source)


if TYPE_CHECKING:  #232 (line in Coconut source)
    def _across(hta: HTextAnchor, width: float, full: float) -> float:  #232 (line in Coconut source)
        """Where the middle of something goes that's some width."""  #232 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #232 (line in Coconut source)
            if _coconut.isinstance(hta, _coconut.unhandled_data_type(HTA_Left, 0)[0] or HTA_Left) or _coconut.isinstance(hta, _coconut.unhandled_data_type(HTA_Centre, 0)[0] or HTA_Centre) or _coconut.isinstance(hta, _coconut.unhandled_data_type(HTA_Right, 0)[0] or HTA_Right):  #232 (line in Coconut source)
                pass  #232 (line in Coconut source)
            else:  #232 (line in Coconut source)
                _coconut.match_must_be_total(hta)  #232 (line in Coconut source)
        _coconut_case_fields_0 = _coconut_match_fields(None, HTA_Left, 'HTA_Left', 0)  # type: _coconut_matched_fields  #235 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, HTA_Centre, 'HTA_Centre', 0)  # type: _coconut_matched_fields  #236 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, HTA_Right, 'HTA_Right', 0)  # type: _coconut_matched_fields  #237 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(HTA_Left, _coconut.typing.cast(HTA_Left, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #235 (line in Coconut source)
        if _coconut.is_instance(hta, _coconut_case_instance_0):  #235 (line in Coconut source)
            return width / 2  #235 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(HTA_Centre, _coconut.typing.cast(HTA_Centre, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #236 (line in Coconut source)
        if _coconut.is_instance(hta, _coconut_case_instance_1):  #236 (line in Coconut source)
            return full / 2  #236 (line in Coconut source)
        _coconut_case_instance_2 = _coconut.instance_of(HTA_Right, _coconut.typing.cast(HTA_Right, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #237 (line in Coconut source)
        if _coconut.is_instance(hta, _coconut_case_instance_2):  #237 (line in Coconut source)
            return full - width / 2  #237 (line in Coconut source)


        raise _coconut.NotImplementedError  #232 (line in Coconut source)
else:  #232 (line in Coconut source)
    @_coconut_match_params('1 hta, width, full', {"hta": 'HTextAnchor', "width": 'float', "full": 'float', "return": 'float'})  #232 (line in Coconut source)
    def _across(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #232 (line in Coconut source)
        """Where the middle of something goes that's some width."""  #232 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #232 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #232 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #232 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #232 (line in Coconut source)
        if not _coconut_match_check_0:  #235 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("width" not in _coconut_match_kwargs):  #235 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0]  #235 (line in Coconut source)
                _coconut_match_set_name_width = _coconut_match_args[1]  #235 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_1, HTA_Left if TYPE_CHECKING or _coconut_type(HTA_Left) is _coconut_type else _coconut_checkable(HTA_Left)):  #235 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_fields(_coconut_match_temp_1, HTA_Left, 'HTA_Left', 0)  # type: _coconut_matched_fields  #235 (line in Coconut source)
                    if _coconut_match_temp_2 is not None:  #235 (line in Coconut source)
                        if not _coconut_match_kwargs:  #235 (line in Coconut source)
                            _coconut_match_check_0 = True  #235 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_2 is None:  #235 (line in Coconut source)
                        _coconut_match_check_0 = None  #235 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_1, HTA_Left, 'HTA_Left', 0, ())  #235 (line in Coconut source)
            if _coconut_match_check_0:  #235 (line in Coconut source)
                width = _coconut_match_set_name_width  #235 (line in Coconut source)

                return width / 2  #235 (line in Coconut source)

        if not _coconut_match_check_0:  #236 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #236 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("full" in _coconut_match_kwargs)):  #236 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0]  #236 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("full")  #236 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_3, HTA_Centre if TYPE_CHECKING or _coconut_type(HTA_Centre) is _coconut_type else _coconut_checkable(HTA_Centre)):  #236 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_fields(_coconut_match_temp_3, HTA_Centre, 'HTA_Centre', 0)  # type: _coconut_matched_fields  #236 (line in Coconut source)
                    _coconut_match_set_name_full = _coconut_match_temp_4  #236 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #236 (line in Coconut source)
                        if not _coconut_match_kwargs:  #236 (line in Coconut source)
                            _coconut_match_check_0 = True  #236 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_5 is None:  #236 (line in Coconut source)
                        _coconut_match_check_0 = None  #236 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_3, HTA_Centre, 'HTA_Centre', 0, ())  #236 (line in Coconut source)
            if _coconut_match_check_0:  #236 (line in Coconut source)
                full = _coconut_match_set_name_full  #236 (line in Coconut source)

                return full / 2  #236 (line in Coconut source)

        if not _coconut_match_check_0:  #237 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #237 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("width" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("full" in _coconut_match_kwargs)):  #237 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0]  #237 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("width")  #237 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("full")  #237 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_6, HTA_Right if TYPE_CHECKING or _coconut_type(HTA_Right) is _coconut_type else _coconut_checkable(HTA_Right)):  #237 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_fields(_coconut_match_temp_6, HTA_Right, 'HTA_Right', 0)  # type: _coconut_matched_fields  #237 (line in Coconut source)
                    _coconut_match_set_name_width = _coconut_match_temp_7  #237 (line in Coconut source)
                    _coconut_match_set_name_full = _coconut_match_temp_8  #237 (line in Coconut source)
                    if _coconut_match_temp_9 is not None:  #237 (line in Coconut source)
                        if not _coconut_match_kwargs:  #237 (line in Coconut source)
                            _coconut_match_check_0 = True  #237 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_9 is None:  #237 (line in Coconut source)
                        _coconut_match_check_0 = None  #237 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_6, HTA_Right, 'HTA_Right', 0, ())  #237 (line in Coconut source)
            if _coconut_match_check_0:  #237 (line in Coconut source)
                width = _coconut_match_set_name_width  #237 (line in Coconut source)
                full = _coconut_match_set_name_full  #237 (line in Coconut source)

                return full - width / 2  #237 (line in Coconut source)



        if not _coconut_match_check_0:  #232 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _across', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #232 (line in Coconut source)




if TYPE_CHECKING:  #240 (line in Coconut source)
    def _down(vta: VTextAnchor, height: float, full: float, descent: float) -> float:  #240 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #240 (line in Coconut source)
            if _coconut.isinstance(vta, _coconut.unhandled_data_type(VTA_Top, 0)[0] or VTA_Top) or _coconut.isinstance(vta, _coconut.unhandled_data_type(VTA_Centre, 0)[0] or VTA_Centre) or _coconut.isinstance(vta, _coconut.unhandled_data_type(VTA_Bottom, 0)[0] or VTA_Bottom) or _coconut.isinstance(vta, _coconut.unhandled_data_type(VTA_BaseLine, 0)[0] or VTA_BaseLine):  #240 (line in Coconut source)
                pass  #240 (line in Coconut source)
            else:  #240 (line in Coconut source)
                _coconut.match_must_be_total(vta)  #240 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, VTA_Top, 'VTA_Top', 0)  # type: _coconut_matched_fields  #242 (line in Coconut source)
        _coconut_case_fields_4 = _coconut_match_fields(None, VTA_Centre, 'VTA_Centre', 0)  # type: _coconut_matched_fields  #243 (line in Coconut source)
        _coconut_case_fields_5 = _coconut_match_fields(None, VTA_Bottom, 'VTA_Bottom', 0)  # type: _coconut_matched_fields  #244 (line in Coconut source)
        _coconut_case_fields_6 = _coconut_match_fields(None, VTA_BaseLine, 'VTA_BaseLine', 0)  # type: _coconut_matched_fields  #245 (line in Coconut source)
        _coconut_case_instance_3 = _coconut.instance_of(VTA_Top, _coconut.typing.cast(VTA_Top, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #242 (line in Coconut source)
        if _coconut.is_instance(vta, _coconut_case_instance_3):  #242 (line in Coconut source)
            return height / 2  #242 (line in Coconut source)
        _coconut_case_instance_4 = _coconut.instance_of(VTA_Centre, _coconut.typing.cast(VTA_Centre, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #243 (line in Coconut source)
        if _coconut.is_instance(vta, _coconut_case_instance_4):  #243 (line in Coconut source)
            return full / 2  #243 (line in Coconut source)
        _coconut_case_instance_5 = _coconut.instance_of(VTA_Bottom, _coconut.typing.cast(VTA_Bottom, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #244 (line in Coconut source)
        if _coconut.is_instance(vta, _coconut_case_instance_5):  #244 (line in Coconut source)
            return full - height / 2  #244 (line in Coconut source)
        _coconut_case_instance_6 = _coconut.instance_of(VTA_BaseLine, _coconut.typing.cast(VTA_BaseLine, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #245 (line in Coconut source)
        if _coconut.is_instance(vta, _coconut_case_instance_6):  #245 (line in Coconut source)
            return full - height / 2 + descent  #245 (line in Coconut source)


        # Rectangles:


        raise _coconut.NotImplementedError  #240 (line in Coconut source)
else:  #240 (line in Coconut source)
    @_coconut_match_params('1 vta, height, full, descent', {"vta": 'VTextAnchor', "height": 'float', "full": 'float', "descent": 'float', "return": 'float'})  #240 (line in Coconut source)
    def _down(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #240 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #240 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #240 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #240 (line in Coconut source)
        if not _coconut_match_check_1:  #242 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("height" not in _coconut_match_kwargs):  #242 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[0]  #242 (line in Coconut source)
                _coconut_match_set_name_height = _coconut_match_args[1]  #242 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_10, VTA_Top if TYPE_CHECKING or _coconut_type(VTA_Top) is _coconut_type else _coconut_checkable(VTA_Top)):  #242 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_fields(_coconut_match_temp_10, VTA_Top, 'VTA_Top', 0)  # type: _coconut_matched_fields  #242 (line in Coconut source)
                    if _coconut_match_temp_11 is not None:  #242 (line in Coconut source)
                        if not _coconut_match_kwargs:  #242 (line in Coconut source)
                            _coconut_match_check_1 = True  #242 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_11 is None:  #242 (line in Coconut source)
                        _coconut_match_check_1 = None  #242 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_10, VTA_Top, 'VTA_Top', 0, ())  #242 (line in Coconut source)
            if _coconut_match_check_1:  #242 (line in Coconut source)
                height = _coconut_match_set_name_height  #242 (line in Coconut source)

                return height / 2  #242 (line in Coconut source)

        if not _coconut_match_check_1:  #243 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("full" not in _coconut_match_kwargs):  #243 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[0]  #243 (line in Coconut source)
                _coconut_match_set_name_full = _coconut_match_args[2]  #243 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_12, VTA_Centre if TYPE_CHECKING or _coconut_type(VTA_Centre) is _coconut_type else _coconut_checkable(VTA_Centre)):  #243 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_fields(_coconut_match_temp_12, VTA_Centre, 'VTA_Centre', 0)  # type: _coconut_matched_fields  #243 (line in Coconut source)
                    if _coconut_match_temp_13 is not None:  #243 (line in Coconut source)
                        if not _coconut_match_kwargs:  #243 (line in Coconut source)
                            _coconut_match_check_1 = True  #243 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_13 is None:  #243 (line in Coconut source)
                        _coconut_match_check_1 = None  #243 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_12, VTA_Centre, 'VTA_Centre', 0, ())  #243 (line in Coconut source)
            if _coconut_match_check_1:  #243 (line in Coconut source)
                full = _coconut_match_set_name_full  #243 (line in Coconut source)

                return full / 2  #243 (line in Coconut source)

        if not _coconut_match_check_1:  #244 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("height" not in _coconut_match_kwargs) and ("full" not in _coconut_match_kwargs):  #244 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[0]  #244 (line in Coconut source)
                _coconut_match_set_name_height = _coconut_match_args[1]  #244 (line in Coconut source)
                _coconut_match_set_name_full = _coconut_match_args[2]  #244 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_14, VTA_Bottom if TYPE_CHECKING or _coconut_type(VTA_Bottom) is _coconut_type else _coconut_checkable(VTA_Bottom)):  #244 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_fields(_coconut_match_temp_14, VTA_Bottom, 'VTA_Bottom', 0)  # type: _coconut_matched_fields  #244 (line in Coconut source)
                    if _coconut_match_temp_15 is not None:  #244 (line in Coconut source)
                        if not _coconut_match_kwargs:  #244 (line in Coconut source)
                            _coconut_match_check_1 = True  #244 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_15 is None:  #244 (line in Coconut source)
                        _coconut_match_check_1 = None  #244 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_14, VTA_Bottom, 'VTA_Bottom', 0, ())  #244 (line in Coconut source)
            if _coconut_match_check_1:  #244 (line in Coconut source)
                height = _coconut_match_set_name_height  #244 (line in Coconut source)
                full = _coconut_match_set_name_full  #244 (line in Coconut source)

                return full - height / 2  #244 (line in Coconut source)

        if not _coconut_match_check_1:  #245 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 1) != ("height" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("full" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("descent" in _coconut_match_kwargs)):  #245 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[0]  #245 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("height")  #245 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("full")  #245 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("descent")  #245 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_16, VTA_BaseLine if TYPE_CHECKING or _coconut_type(VTA_BaseLine) is _coconut_type else _coconut_checkable(VTA_BaseLine)):  #245 (line in Coconut source)
                    _coconut_match_temp_20 = _coconut_match_fields(_coconut_match_temp_16, VTA_BaseLine, 'VTA_BaseLine', 0)  # type: _coconut_matched_fields  #245 (line in Coconut source)
                    _coconut_match_set_name_height = _coconut_match_temp_17  #245 (line in Coconut source)
                    _coconut_match_set_name_full = _coconut_match_temp_18  #245 (line in Coconut source)
                    _coconut_match_set_name_descent = _coconut_match_temp_19  #245 (line in Coconut source)
                    if _coconut_match_temp_20 is not None:  #245 (line in Coconut source)
                        if not _coconut_match_kwargs:  #245 (line in Coconut source)
                            _coconut_match_check_1 = True  #245 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_20 is None:  #245 (line in Coconut source)
                        _coconut_match_check_1 = None  #245 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_16, VTA_BaseLine, 'VTA_BaseLine', 0, ())  #245 (line in Coconut source)
            if _coconut_match_check_1:  #245 (line in Coconut source)
                height = _coconut_match_set_name_height  #245 (line in Coconut source)
                full = _coconut_match_set_name_full  #245 (line in Coconut source)
                descent = _coconut_match_set_name_descent  #245 (line in Coconut source)

                return full - height / 2 + descent  #245 (line in Coconut source)






        if not _coconut_match_check_1:  #240 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _down', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_1 is None and _coconut_match_left_out_1)  #240 (line in Coconut source)




class _coconut_union_RectCornerStyle(_coconut.union_base):  #251 (line in Coconut source)
    """
    data RectCornerStyle = RCornerSquare | RCornerBevel Double | RCornerRounded Double
    """  #254 (line in Coconut source)
    __slots__ = ()  #251 (line in Coconut source)
    if TYPE_CHECKING:  #251 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[RCornerSquare], _coconut.typing.Type[RCornerBevel], _coconut.typing.Type[RCornerRounded]], ...]]'  #251 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_RectCornerStyle]]'  #251 (line in Coconut source)
    else:  #251 (line in Coconut source)
        _coconut_union_variants = ('RCornerSquare', 'RCornerBevel', 'RCornerRounded')  #251 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_RectCornerStyle = _coconut.class_named(_coconut_py_str('RectCornerStyle'))(_coconut_union_RectCornerStyle)  #251 (line in Coconut source)
class RCornerSquare(_coconut_union_RectCornerStyle, _coconut.collections.namedtuple("RCornerSquare", ()), _coconut.union_variant):  #255 (line in Coconut source)
    __slots__ = ()  #255 (line in Coconut source)
    _coconut_is_data = True  #255 (line in Coconut source)
    __match_args__ = ()  #255 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #255 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #255 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #255 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #255 (line in Coconut source)
    def __eq__(self, other):  #255 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #255 (line in Coconut source)
    def __hash__(self):  #255 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #255 (line in Coconut source)
    if not TYPE_CHECKING:  #255 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #255 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #255 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #255 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #255 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #255 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #255 (line in Coconut source)

class RCornerBevel(_coconut_union_RectCornerStyle, _coconut.NamedTuple("RCornerBevel", [("size", 'float')]), _coconut.union_variant):  #256 (line in Coconut source)
    __slots__ = ()  #256 (line in Coconut source)
    _coconut_is_data = True  #256 (line in Coconut source)
    __match_args__ = ('size',)  #256 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #256 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #256 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #256 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #256 (line in Coconut source)
    def __eq__(self, other):  #256 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #256 (line in Coconut source)
    def __hash__(self):  #256 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #256 (line in Coconut source)
    if not TYPE_CHECKING:  #256 (line in Coconut source)
        size: float  #256 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #256 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #256 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #256 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #256 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #256 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (size,) = _coconut.data_field_getters(1)  #256 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #256 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('size',))  #256 (line in Coconut source)
class RCornerRounded(_coconut_union_RectCornerStyle, _coconut.NamedTuple("RCornerRounded", [("radius", 'float')]), _coconut.union_variant):  #257 (line in Coconut source)
    __slots__ = ()  #257 (line in Coconut source)
    _coconut_is_data = True  #257 (line in Coconut source)
    __match_args__ = ('radius',)  #257 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #257 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #257 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #257 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #257 (line in Coconut source)
    def __eq__(self, other):  #257 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #257 (line in Coconut source)
    def __hash__(self):  #257 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #257 (line in Coconut source)
    if not TYPE_CHECKING:  #257 (line in Coconut source)
        radius: float  #257 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #257 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #257 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #257 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #257 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #257 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (radius,) = _coconut.data_field_getters(1)  #257 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #257 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('radius',))  #257 (line in Coconut source)


if TYPE_CHECKING:  #251 (line in Coconut source)
    RectCornerStyle: _coconut.typing.TypeAlias = RCornerSquare | RCornerBevel | RCornerRounded  #251 (line in Coconut source)
else:  #251 (line in Coconut source)
    _coconut_union_RectCornerStyle.__union_variants__ = (RCornerSquare, RCornerBevel, RCornerRounded)  #251 (line in Coconut source)
    _coconut_union_RectCornerStyle.__union__ = _coconut_union_RectCornerStyle  #251 (line in Coconut source)
    RectCornerStyle = _coconut_union_RectCornerStyle  #251 (line in Coconut source)

class Rectangle(_coconut.NamedTuple("Rectangle", [("minsize", 'RectSize'), ("fill_style", 'Maybe[FillStyle]'), ("line_style", 'Maybe[LineStyle]'), ("corner_style", 'RectCornerStyle')])):  #260 (line in Coconut source)
    """
    data Rectangle = Rectangle {_rect_minsize, _rect_fillStyle, _rect_lineStyle, _rect_cornerStyle}
    """  #268 (line in Coconut source)
    __slots__ = ()  #260 (line in Coconut source)
    _coconut_is_data = True  #260 (line in Coconut source)
    __match_args__ = ('minsize', 'fill_style', 'line_style', 'corner_style')  #260 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #260 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #260 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #260 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #260 (line in Coconut source)
    def __eq__(self, other):  #260 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #260 (line in Coconut source)
    def __hash__(self):  #260 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #260 (line in Coconut source)
    if not TYPE_CHECKING:  #260 (line in Coconut source)
        minsize: RectSize  #260 (line in Coconut source)
        fill_style: Maybe[FillStyle]  #260 (line in Coconut source)
        line_style: Maybe[LineStyle]  #260 (line in Coconut source)
        corner_style: RectCornerStyle  #260 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #260 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #260 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #260 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #260 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #260 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (minsize, fill_style, line_style, corner_style,) = _coconut.data_field_getters(4)  #260 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #260 (line in Coconut source)
    def __new__(cls,  #260 (line in Coconut source)
        minsize: RectSize=(0, 0),  #261 (line in Coconut source)
        fill_style: Maybe[FillStyle]=nothing,  #262 (line in Coconut source)
        line_style: Maybe[LineStyle]=nothing,  #263 (line in Coconut source)
        corner_style: RectCornerStyle=RCornerSquare()):  #264 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (minsize, fill_style, line_style, corner_style))  #260 (line in Coconut source)
    if not TYPE_CHECKING:  #260 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2], 3: __new__.__defaults__[3]}  #260 (line in Coconut source)
        _field_defaults = {"minsize": __new__.__defaults__[0], "fill_style": __new__.__defaults__[1], "line_style": __new__.__defaults__[2], "corner_style": __new__.__defaults__[3]}  #260 (line in Coconut source)

    @_coconut_tco  #269 (line in Coconut source)
    def __toRenderable__(self) -> Renderable[T.Any]:  #269 (line in Coconut source)
        return _coconut_tail_call_of(rectangleToRenderable)(self)  #269 (line in Coconut source)


    #: rect_minsize :: Lens' Rectangle RectSize

    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('minsize', 'fill_style', 'line_style', 'corner_style'))  #269 (line in Coconut source)

rect_minsize: Lens = field("minsize")  #273 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #273 (line in Coconut source)
#: rect_fillStyle :: Lens' Rectangle (Maybe FillStyle)
rect_fillStyle: Lens = field("fill_style")  #275 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #275 (line in Coconut source)
#: rect_lineStyle :: Lens' Rectangle (Maybe LineStyle)
rect_lineStyle: Lens = field("line_style")  #277 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #277 (line in Coconut source)
#: rect_cornerStyle :: Lens' Rectangle RectCornerStyle
rect_cornerStyle: Lens = field("corner_style")  #279 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #279 (line in Coconut source)


def rectangleToRenderable(r: Rectangle) -> Renderable[T.Any]:  #282 (line in Coconut source)
    """
    rectangleToRenderable :: Rectangle -> Renderable a
    """  #285 (line in Coconut source)
    return Renderable(  #286 (line in Coconut source)
        pure(r.minsize), lambda size: drawRectangle(Point(0, 0), r._replace(minsize=size)))  #287 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(rectangleToRenderable)  #282 (line in Coconut source)


@do  #291 (line in Coconut source)
@_coconut_lazy_annotated  #292 (line in Coconut source)
async def drawRectangle(p: Point, r: Rectangle) -> BackendProgram[PickFn[T.Any]]:  #292 (line in Coconut source)
    """
    drawRectangle :: Point -> Rectangle -> BackendProgram (PickFn a)
    -- with its top left corner at a point
    """  #296 (line in Coconut source)
    outline = _outline(r.corner_style, p.x, p.y, p.x + r.minsize[0], p.y + r.minsize[1])  #297 (line in Coconut source)
    _coconut_case_match_to_0 = r.fill_style  #298 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #299 (line in Coconut source)
    if TYPE_CHECKING:  #299 (line in Coconut source)
        _coconut_match_set_name_style = _coconut.unmatched  #299 (line in Coconut source)
        style = _coconut.unmatched  #299 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #299 (line in Coconut source)
        _coconut_match_temp_21 = _coconut_match_fields(_coconut_case_match_to_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #299 (line in Coconut source)
        if _coconut_match_temp_21 is not None:  #299 (line in Coconut source)
            _coconut_match_set_name_style = _coconut_match_temp_21[0]  #299 (line in Coconut source)
            _coconut_case_match_check_0 = True  #299 (line in Coconut source)
    if _coconut_case_match_check_0:  #299 (line in Coconut source)
        style = _coconut_match_set_name_style  #299 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #299 (line in Coconut source)
        await withFillStyle(style, fillPath(outline))  #300 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #301 (line in Coconut source)
        pass  #302 (line in Coconut source)
    _coconut_case_match_to_1 = r.line_style  #303 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #304 (line in Coconut source)
    if TYPE_CHECKING:  #304 (line in Coconut source)
        _coconut_match_set_name_style_ = _coconut.unmatched  #304 (line in Coconut source)
        style_ = _coconut.unmatched  #304 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_1, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #304 (line in Coconut source)
        _coconut_match_temp_22 = _coconut_match_fields(_coconut_case_match_to_1, Just, 'Just', 1)  # type: _coconut_matched_fields  #304 (line in Coconut source)
        if _coconut_match_temp_22 is not None:  #304 (line in Coconut source)
            _coconut_match_set_name_style_ = _coconut_match_temp_22[0]  #304 (line in Coconut source)
            _coconut_case_match_check_1 = True  #304 (line in Coconut source)
    if _coconut_case_match_check_1:  #304 (line in Coconut source)
        style_ = _coconut_match_set_name_style_  #304 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #304 (line in Coconut source)
        await withLineStyle(style_, strokePath(outline))  #305 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #306 (line in Coconut source)
        pass  #307 (line in Coconut source)
    return pure(nullPickFn)  #308 (line in Coconut source)



if TYPE_CHECKING:  #311 (line in Coconut source)
    @_coconut_tco  #311 (line in Coconut source)
    def _outline(corner: RectCornerStyle, x0: float, y0: float, x1: float, y1: float) -> Path:  #311 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_2() -> None:  #311 (line in Coconut source)
            if _coconut.isinstance(corner, RCornerSquare) or _coconut.isinstance(corner, RCornerBevel) or _coconut.isinstance(corner, RCornerRounded):  #311 (line in Coconut source)
                pass  #311 (line in Coconut source)
            else:  #311 (line in Coconut source)
                _coconut.match_must_be_total(corner)  #311 (line in Coconut source)
        if _coconut.isinstance(corner, RCornerSquare):  #313 (line in Coconut source)
            return rectPath(Rect(Point(x0, y0), Point(x1, y1)))  #313 (line in Coconut source)
        if _coconut.isinstance(corner, RCornerBevel):  #314 (line in Coconut source)
            _coconut_case_s_0 = corner.size  #314 (line in Coconut source)
            return polyline(starmap(Point, [  #314 (line in Coconut source)
                (x0, y0 + _coconut_case_s_0),  #315 (line in Coconut source)
                (x0, y1 - _coconut_case_s_0),  #316 (line in Coconut source)
                (x0 + _coconut_case_s_0, y1),  #317 (line in Coconut source)
                (x1 - _coconut_case_s_0, y1),  #318 (line in Coconut source)
                (x1, y1 - _coconut_case_s_0),  #319 (line in Coconut source)
                (x1, y0 + _coconut_case_s_0),  #320 (line in Coconut source)
                (x1 - _coconut_case_s_0, y0),  #321 (line in Coconut source)
                (x0 + _coconut_case_s_0, y0)  #322 (line in Coconut source)
                ])).__mappend__(close)  #323 (line in Coconut source)
        if _coconut.isinstance(corner, RCornerRounded):  #325 (line in Coconut source)
            _coconut_case_s_1 = corner.radius  #330 (line in Coconut source)
            return arcNeg(Point(x0 + _coconut_case_s_1, y1 - _coconut_case_s_1), _coconut_case_s_1, math.pi, math.pi / 2).__mconcat__([  #330 (line in Coconut source)
                arcNeg(Point(x1 - _coconut_case_s_1, y1 - _coconut_case_s_1), _coconut_case_s_1, math.pi / 2, 0),  #331 (line in Coconut source)
                arcNeg(Point(x1 - _coconut_case_s_1, y0 + _coconut_case_s_1), _coconut_case_s_1, 0, -math.pi / 2),  #332 (line in Coconut source)
                arcNeg(Point(x0 + _coconut_case_s_1, y0 + _coconut_case_s_1), _coconut_case_s_1, -math.pi / 2, -math.pi),  #333 (line in Coconut source)
                close])  #334 (line in Coconut source)


        raise _coconut.NotImplementedError  #311 (line in Coconut source)
else:  #311 (line in Coconut source)
    @_coconut_tco  #311 (line in Coconut source)
    @_coconut_match_params('1 corner, x0, y0, x1, y1', {"corner": 'RectCornerStyle', "x0": 'float', "y0": 'float', "x1": 'float', "y1": 'float', "return": 'Path'})  #311 (line in Coconut source)
    def _outline(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #311 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #311 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #311 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #311 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #311 (line in Coconut source)
        if not _coconut_match_check_2:  #313 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #313 (line in Coconut source)
            if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 5) and ((_coconut_match_args_len > 1) != ("x0" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("y0" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("x1" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 4) != ("y1" in _coconut_match_kwargs)):  #313 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[0]  #313 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x0")  #313 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("y0")  #313 (line in Coconut source)
                _coconut_match_temp_26 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("x1")  #313 (line in Coconut source)
                _coconut_match_temp_27 = _coconut_match_args[4] if _coconut_match_args_len > 4 else _coconut_match_kwargs.pop("y1")  #313 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_23, RCornerSquare):  #313 (line in Coconut source)
                    _coconut_match_temp_28 = _coconut_match_temp_23 if _coconut_type(_coconut_match_temp_23) is RCornerSquare and _coconut.len(_coconut_match_temp_23) == 0 else _coconut_match_data_fields(_coconut_match_temp_23, RCornerSquare, 'RCornerSquare', 0)  #313 (line in Coconut source)
                    _coconut_match_set_name_x0 = _coconut_match_temp_24  #313 (line in Coconut source)
                    _coconut_match_set_name_y0 = _coconut_match_temp_25  #313 (line in Coconut source)
                    _coconut_match_set_name_x1 = _coconut_match_temp_26  #313 (line in Coconut source)
                    _coconut_match_set_name_y1 = _coconut_match_temp_27  #313 (line in Coconut source)
                    if _coconut_match_temp_28 is not None:  #313 (line in Coconut source)
                        if not _coconut_match_kwargs:  #313 (line in Coconut source)
                            _coconut_match_check_2 = True  #313 (line in Coconut source)
            if _coconut_match_check_2:  #313 (line in Coconut source)
                x0 = _coconut_match_set_name_x0  #313 (line in Coconut source)
                y0 = _coconut_match_set_name_y0  #313 (line in Coconut source)
                x1 = _coconut_match_set_name_x1  #313 (line in Coconut source)
                y1 = _coconut_match_set_name_y1  #313 (line in Coconut source)

                return _coconut_tail_call_of(rectPath)(Rect(Point(x0, y0), Point(x1, y1)))  #313 (line in Coconut source)

        if not _coconut_match_check_2:  #314 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #314 (line in Coconut source)
            if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 5) and ((_coconut_match_args_len > 1) != ("x0" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("y0" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("x1" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 4) != ("y1" in _coconut_match_kwargs)):  #314 (line in Coconut source)
                _coconut_match_temp_29 = _coconut_match_args[0]  #314 (line in Coconut source)
                _coconut_match_temp_30 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x0")  #314 (line in Coconut source)
                _coconut_match_temp_31 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("y0")  #314 (line in Coconut source)
                _coconut_match_temp_32 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("x1")  #314 (line in Coconut source)
                _coconut_match_temp_33 = _coconut_match_args[4] if _coconut_match_args_len > 4 else _coconut_match_kwargs.pop("y1")  #314 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_29, RCornerBevel):  #314 (line in Coconut source)
                    _coconut_match_temp_34 = _coconut_match_temp_29 if _coconut_type(_coconut_match_temp_29) is RCornerBevel and _coconut.len(_coconut_match_temp_29) == 1 else _coconut_match_data_fields(_coconut_match_temp_29, RCornerBevel, 'RCornerBevel', 1)  #314 (line in Coconut source)
                    _coconut_match_set_name_x0 = _coconut_match_temp_30  #314 (line in Coconut source)
                    _coconut_match_set_name_y0 = _coconut_match_temp_31  #314 (line in Coconut source)
                    _coconut_match_set_name_x1 = _coconut_match_temp_32  #314 (line in Coconut source)
                    _coconut_match_set_name_y1 = _coconut_match_temp_33  #314 (line in Coconut source)
                    if _coconut_match_temp_34 is not None:  #314 (line in Coconut source)
                        _coconut_match_set_name_s = _coconut_match_temp_34[0]  #314 (line in Coconut source)
                        if not _coconut_match_kwargs:  #314 (line in Coconut source)
                            _coconut_match_check_2 = True  #314 (line in Coconut source)
            if _coconut_match_check_2:  #314 (line in Coconut source)
                s = _coconut_match_set_name_s  #314 (line in Coconut source)
                x0 = _coconut_match_set_name_x0  #314 (line in Coconut source)
                y0 = _coconut_match_set_name_y0  #314 (line in Coconut source)
                x1 = _coconut_match_set_name_x1  #314 (line in Coconut source)
                y1 = _coconut_match_set_name_y1  #314 (line in Coconut source)

                return _coconut_tail_call_of(polyline(starmap(Point, [  #314 (line in Coconut source)
                    (x0, y0 + s),  #315 (line in Coconut source)
                    (x0, y1 - s),  #316 (line in Coconut source)
                    (x0 + s, y1),  #317 (line in Coconut source)
                    (x1 - s, y1),  #318 (line in Coconut source)
                    (x1, y1 - s),  #319 (line in Coconut source)
                    (x1, y0 + s),  #320 (line in Coconut source)
                    (x1 - s, y0),  #321 (line in Coconut source)
                    (x0 + s, y0)  #322 (line in Coconut source)
                    ])).__mappend__)(close)  #323 (line in Coconut source)

        if not _coconut_match_check_2:  #324 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #324 (line in Coconut source)
            if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 5) and ((_coconut_match_args_len > 1) != ("x0" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("y0" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("x1" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 4) != ("y1" in _coconut_match_kwargs)):  #324 (line in Coconut source)
                _coconut_match_temp_35 = _coconut_match_args[0]  #324 (line in Coconut source)
                _coconut_match_temp_36 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x0")  #324 (line in Coconut source)
                _coconut_match_temp_37 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("y0")  #324 (line in Coconut source)
                _coconut_match_temp_38 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("x1")  #324 (line in Coconut source)
                _coconut_match_temp_39 = _coconut_match_args[4] if _coconut_match_args_len > 4 else _coconut_match_kwargs.pop("y1")  #324 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_35, RCornerRounded):  #324 (line in Coconut source)
                    _coconut_match_temp_40 = _coconut_match_temp_35 if _coconut_type(_coconut_match_temp_35) is RCornerRounded and _coconut.len(_coconut_match_temp_35) == 1 else _coconut_match_data_fields(_coconut_match_temp_35, RCornerRounded, 'RCornerRounded', 1)  #324 (line in Coconut source)
                    _coconut_match_set_name_x0 = _coconut_match_temp_36  #324 (line in Coconut source)
                    _coconut_match_set_name_y0 = _coconut_match_temp_37  #324 (line in Coconut source)
                    _coconut_match_set_name_x1 = _coconut_match_temp_38  #324 (line in Coconut source)
                    _coconut_match_set_name_y1 = _coconut_match_temp_39  #324 (line in Coconut source)
                    if _coconut_match_temp_40 is not None:  #324 (line in Coconut source)
                        _coconut_match_set_name_s = _coconut_match_temp_40[0]  #324 (line in Coconut source)
                        if not _coconut_match_kwargs:  #324 (line in Coconut source)
                            _coconut_match_check_2 = True  #324 (line in Coconut source)
            if _coconut_match_check_2:  #324 (line in Coconut source)
                s = _coconut_match_set_name_s  #324 (line in Coconut source)
                x0 = _coconut_match_set_name_x0  #324 (line in Coconut source)
                y0 = _coconut_match_set_name_y0  #324 (line in Coconut source)
                x1 = _coconut_match_set_name_x1  #324 (line in Coconut source)
                y1 = _coconut_match_set_name_y1  #324 (line in Coconut source)

                return _coconut_tail_call_of(arcNeg(Point(x0 + s, y1 - s), s, math.pi, math.pi / 2).__mconcat__)([  #330 (line in Coconut source)
                    arcNeg(Point(x1 - s, y1 - s), s, math.pi / 2, 0),  #331 (line in Coconut source)
                    arcNeg(Point(x1 - s, y0 + s), s, 0, -math.pi / 2),  #332 (line in Coconut source)
                    arcNeg(Point(x0 + s, y0 + s), s, -math.pi / 2, -math.pi),  #333 (line in Coconut source)
                    close])  #334 (line in Coconut source)



        if _coconut_match_check_2 is False:  #311 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _outline', _coconut_match_args, _coconut_match_kwargs)  #311 (line in Coconut source)




__all__ = [  #338 (line in Coconut source)
    "PickFn",  #339 (line in Coconut source)
    "nullPickFn",  #340 (line in Coconut source)
    "Renderable",  #341 (line in Coconut source)
    "toRenderable",  #342 (line in Coconut source)
    "spacer",  #343 (line in Coconut source)
    "emptyRenderable",  #344 (line in Coconut source)
    "spacer1",  #345 (line in Coconut source)
    "setPickFn",  #346 (line in Coconut source)
    "mapMaybePickFn",  #347 (line in Coconut source)
    "mapPickFn",  #348 (line in Coconut source)
    "addMargins",  #349 (line in Coconut source)
    "fillBackground",  #350 (line in Coconut source)
    "embedRenderable",  #351 (line in Coconut source)
    "label",  #352 (line in Coconut source)
    "rlabel",  #353 (line in Coconut source)
    "RectCornerStyle",  #354 (line in Coconut source)
    "RCornerSquare",  #355 (line in Coconut source)
    "RCornerBevel",  #356 (line in Coconut source)
    "RCornerRounded",  #357 (line in Coconut source)
    "Rectangle",  #358 (line in Coconut source)
    "rect_minsize",  #359 (line in Coconut source)
    "rect_fillStyle",  #360 (line in Coconut source)
    "rect_lineStyle",  #361 (line in Coconut source)
    "rect_cornerStyle",  #362 (line in Coconut source)
    "rectangleToRenderable",  #363 (line in Coconut source)
    "drawRectangle"]  #364 (line in Coconut source)
