#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xeb981ecb

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../../../prelude-source/Graphics/UI/Threepenny/Canvas.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Graphics.UI.Threepenny.Canvas (the threepenny-gui package): drawing on a canvas
element, pixel by pixel.

    canvas = await (UI.canvas |> set$(UI.width, 200) |> set$(UI.height, 200))
    await set(UI.fillStyle, UI.htmlColor("green"), canvas)
    await UI.fillRect((10, 10), 50, 80, canvas)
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



if TYPE_CHECKING:  #10 (line in Coconut source)
    import typing as T  #10 (line in Coconut source)
else:  #10 (line in Coconut source)
    try:  #10 (line in Coconut source)
        T = _coconut.typing  #10 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #10 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #10 (line in Coconut source)

from prelude.base.deriving import deriving  #12 (line in Coconut source)
from prelude.base.deriving import Read  #12 (line in Coconut source)
from prelude.base.types import Unit  #13 (line in Coconut source)
from prelude.Foreign.JavaScript import ffi  #14 (line in Coconut source)
from prelude.Graphics.UI.Threepenny.Core import Attr  #15 (line in Coconut source)
from prelude.Graphics.UI.Threepenny.Core import bimapAttr  #15 (line in Coconut source)
from prelude.Graphics.UI.Threepenny.Core import fromObjectProperty  #15 (line in Coconut source)
from prelude.Graphics.UI.Threepenny.Core import mkWriteAttr  #15 (line in Coconut source)
from prelude.Graphics.UI.Threepenny.Core import WriteAttr  #15 (line in Coconut source)
from prelude.Graphics.UI.Threepenny.Internal import Element  #18 (line in Coconut source)
from prelude.Graphics.UI.Threepenny.Internal import runFunction  #18 (line in Coconut source)
from prelude.Graphics.UI.Threepenny.Internal import UI  #18 (line in Coconut source)


#: type Canvas = Element
if TYPE_CHECKING:  #22 (line in Coconut source)
    Canvas = _coconut.TypeAliasType("Canvas", 'Element')  # type: _coconut.typing.TypeAlias  #22 (line in Coconut source)
else:  #22 (line in Coconut source)
    Canvas = _coconut_type_alias('Canvas', 'Element', _coconut.globals())  #22 (line in Coconut source)


#: type Point = (Double, Double)
if TYPE_CHECKING:  #25 (line in Coconut source)
    Point = _coconut.TypeAliasType("Point", '(_coconut.typing.Tuple[float, float])')  # type: _coconut.typing.TypeAlias  #25 (line in Coconut source)
else:  #25 (line in Coconut source)
    Point = _coconut_type_alias('Point', '(_coconut.typing.Tuple[float, float])', _coconut.globals())  #25 (line in Coconut source)


#: type Vector = Point
if TYPE_CHECKING:  #28 (line in Coconut source)
    Vector = _coconut.TypeAliasType("Vector", 'Point')  # type: _coconut.typing.TypeAlias  #28 (line in Coconut source)
else:  #28 (line in Coconut source)
    Vector = _coconut_type_alias('Vector', 'Point', _coconut.globals())  #28 (line in Coconut source)



class _coconut_union_Color(_coconut.union_base):  #31 (line in Coconut source)
    """
    data Color = RGB {red :: Int, green :: Int, blue :: Int} | RGBA {red :: Int, green :: Int, blue :: Int, alpha :: Double}
    -- from 0 to 255, and alpha from 0 (transparent) to 1
    """  #35 (line in Coconut source)
    __slots__ = ()  #31 (line in Coconut source)
    if TYPE_CHECKING:  #31 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[RGB], _coconut.typing.Type[RGBA]], ...]]'  #31 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Color]]'  #31 (line in Coconut source)
    else:  #31 (line in Coconut source)
        _coconut_union_variants = ('RGB', 'RGBA')  #31 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_Color = _coconut.class_named(_coconut_py_str('Color'))(_coconut_union_Color)  #31 (line in Coconut source)
class RGB(_coconut_union_Color, _coconut.NamedTuple("RGB", [("red", 'int'), ("green", 'int'), ("blue", 'int')]), _coconut.union_variant):  #36 (line in Coconut source)
    __slots__ = ()  #36 (line in Coconut source)
    _coconut_is_data = True  #36 (line in Coconut source)
    __match_args__ = ('red', 'green', 'blue')  #36 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #36 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #36 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #36 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #36 (line in Coconut source)
    def __eq__(self, other):  #36 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #36 (line in Coconut source)
    def __hash__(self):  #36 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #36 (line in Coconut source)
    if not TYPE_CHECKING:  #36 (line in Coconut source)
        red: int  #36 (line in Coconut source)
        green: int  #36 (line in Coconut source)
        blue: int  #36 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #36 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #36 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #36 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #36 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #36 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (red, green, blue,) = _coconut.data_field_getters(3)  #36 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #36 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('red', 'green', 'blue'))  #36 (line in Coconut source)
class RGBA(_coconut_union_Color, _coconut.NamedTuple("RGBA", [("red", 'int'), ("green", 'int'), ("blue", 'int'), ("alpha", 'float')]), _coconut.union_variant):  #37 (line in Coconut source)
    __slots__ = ()  #37 (line in Coconut source)
    _coconut_is_data = True  #37 (line in Coconut source)
    __match_args__ = ('red', 'green', 'blue', 'alpha')  #37 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #37 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #37 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #37 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #37 (line in Coconut source)
    def __eq__(self, other):  #37 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #37 (line in Coconut source)
    def __hash__(self):  #37 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #37 (line in Coconut source)
    if not TYPE_CHECKING:  #37 (line in Coconut source)
        red: int  #37 (line in Coconut source)
        green: int  #37 (line in Coconut source)
        blue: int  #37 (line in Coconut source)
        alpha: float  #37 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #37 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #37 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #37 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #37 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #37 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (red, green, blue, alpha,) = _coconut.data_field_getters(4)  #37 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #37 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('red', 'green', 'blue', 'alpha'))  #37 (line in Coconut source)


#: type ColorStop = (Double, Color)
#: -- a color, and where it is: 0 is the start of a gradient, and 1 its end
if TYPE_CHECKING:  #31 (line in Coconut source)
    Color: _coconut.typing.TypeAlias = RGB | RGBA  #31 (line in Coconut source)
else:  #31 (line in Coconut source)
    _coconut_union_Color.__union_variants__ = (RGB, RGBA)  #31 (line in Coconut source)
    _coconut_union_Color.__union__ = _coconut_union_Color  #31 (line in Coconut source)
    Color = _coconut_union_Color  #31 (line in Coconut source)

if TYPE_CHECKING:  #42 (line in Coconut source)
    ColorStop = _coconut.TypeAliasType("ColorStop", '(_coconut.typing.Tuple[float, Color])')  # type: _coconut.typing.TypeAlias  #42 (line in Coconut source)
else:  #42 (line in Coconut source)
    ColorStop = _coconut_type_alias('ColorStop', '(_coconut.typing.Tuple[float, Color])', _coconut.globals())  #42 (line in Coconut source)



class Gradient(_coconut.NamedTuple("Gradient", [("upperLeft", 'Vector'), ("gradWidth", 'float'), ("gradHeight", 'float'), ("colorStops", '_coconut.typing.Iterable[ColorStop]')])):  #45 (line in Coconut source)
    """
    data Gradient = LinearGradient {upperLeft :: Vector, gradWidth :: Double, gradHeight :: Double, colorStops :: [ColorStop]}
    """  #53 (line in Coconut source)


    __slots__ = ()  #45 (line in Coconut source)
    _coconut_is_data = True  #45 (line in Coconut source)
    __match_args__ = ('upperLeft', 'gradWidth', 'gradHeight', 'colorStops')  #45 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #45 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #45 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #45 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #45 (line in Coconut source)
    def __eq__(self, other):  #45 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #45 (line in Coconut source)
    def __hash__(self):  #45 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #45 (line in Coconut source)
    if not TYPE_CHECKING:  #45 (line in Coconut source)
        upperLeft: Vector  #45 (line in Coconut source)
        gradWidth: float  #45 (line in Coconut source)
        gradHeight: float  #45 (line in Coconut source)
        colorStops: _coconut.typing.Iterable[ColorStop]  #45 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #45 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #45 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #45 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #45 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #45 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (upperLeft, gradWidth, gradHeight, colorStops,) = _coconut.data_field_getters(4)  #45 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #45 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('upperLeft', 'gradWidth', 'gradHeight', 'colorStops'))  #45 (line in Coconut source)

class _coconut_union_FillStyle(_coconut.union_base):  #56 (line in Coconut source)
    """
    data FillStyle
    """  #59 (line in Coconut source)
    __slots__ = ()  #56 (line in Coconut source)
    if TYPE_CHECKING:  #56 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[SolidColor], _coconut.typing.Type[HtmlColor], _coconut.typing.Type[GradientStyle]], ...]]'  #56 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_FillStyle]]'  #56 (line in Coconut source)
    else:  #56 (line in Coconut source)
        _coconut_union_variants = ('SolidColor', 'HtmlColor', 'GradientStyle')  #56 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_FillStyle = _coconut.class_named(_coconut_py_str('FillStyle'))(_coconut_union_FillStyle)  #56 (line in Coconut source)
class SolidColor(_coconut_union_FillStyle, _coconut.NamedTuple("SolidColor", [("color", 'Color')]), _coconut.union_variant):  #60 (line in Coconut source)
    __slots__ = ()  #60 (line in Coconut source)
    _coconut_is_data = True  #60 (line in Coconut source)
    __match_args__ = ('color',)  #60 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #60 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #60 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #60 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #60 (line in Coconut source)
    def __eq__(self, other):  #60 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #60 (line in Coconut source)
    def __hash__(self):  #60 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #60 (line in Coconut source)
    if not TYPE_CHECKING:  #60 (line in Coconut source)
        color: Color  #60 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #60 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #60 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #60 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #60 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #60 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (color,) = _coconut.data_field_getters(1)  #60 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #60 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('color',))  #60 (line in Coconut source)
class HtmlColor(_coconut_union_FillStyle, _coconut.NamedTuple("HtmlColor", [("name", 'str')]), _coconut.union_variant):  #61 (line in Coconut source)
    __slots__ = ()  #61 (line in Coconut source)
    _coconut_is_data = True  #61 (line in Coconut source)
    __match_args__ = ('name',)  #61 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #61 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #61 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #61 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #61 (line in Coconut source)
    def __eq__(self, other):  #61 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #61 (line in Coconut source)
    def __hash__(self):  #61 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #61 (line in Coconut source)
    if not TYPE_CHECKING:  #61 (line in Coconut source)
        name: str  #61 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #61 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #61 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #61 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #61 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #61 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name,) = _coconut.data_field_getters(1)  #61 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #61 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name',))  #61 (line in Coconut source)
class GradientStyle(_coconut_union_FillStyle, _coconut.NamedTuple("GradientStyle", [("gradient", 'Gradient')]), _coconut.union_variant):  #62 (line in Coconut source)
    __slots__ = ()  #62 (line in Coconut source)
    _coconut_is_data = True  #62 (line in Coconut source)
    __match_args__ = ('gradient',)  #62 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #62 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #62 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #62 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #62 (line in Coconut source)
    def __eq__(self, other):  #62 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #62 (line in Coconut source)
    def __hash__(self):  #62 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #62 (line in Coconut source)
    if not TYPE_CHECKING:  #62 (line in Coconut source)
        gradient: Gradient  #62 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #62 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #62 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #62 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #62 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #62 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (gradient,) = _coconut.data_field_getters(1)  #62 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #62 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('gradient',))  #62 (line in Coconut source)


if TYPE_CHECKING:  #56 (line in Coconut source)
    FillStyle: _coconut.typing.TypeAlias = SolidColor | HtmlColor | GradientStyle  #56 (line in Coconut source)
else:  #56 (line in Coconut source)
    _coconut_union_FillStyle.__union_variants__ = (SolidColor, HtmlColor, GradientStyle)  #56 (line in Coconut source)
    _coconut_union_FillStyle.__union__ = _coconut_union_FillStyle  #56 (line in Coconut source)
    FillStyle = _coconut_union_FillStyle  #56 (line in Coconut source)

@_coconut_tco  #65 (line in Coconut source)
def _run(code: str, canvas: Canvas, *args: T.Any) -> UI[Unit]:  #65 (line in Coconut source)
    """Runs a method of a canvas's context."""  #66 (line in Coconut source)
    return _coconut_tail_call_of(runFunction)(ffi("%1.getContext('2d')." + code, canvas, *args))  #67 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_run)  #65 (line in Coconut source)


@_coconut_tco  #70 (line in Coconut source)
def drawImage(image: Element, at: Vector, canvas: Canvas) -> UI[Unit]:  #70 (line in Coconut source)
    """
    drawImage :: Element -> Vector -> Canvas -> UI ()
    -- image is an img element that has been loaded, or another canvas
    """  #74 (line in Coconut source)
    return _coconut_tail_call_of(_run)("drawImage(%2,%3,%4)", canvas, image, *at)  #75 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(drawImage)  #70 (line in Coconut source)


def solidColor(color: Color) -> FillStyle:  #78 (line in Coconut source)
    """
    solidColor :: Color -> FillStyle
    """  #81 (line in Coconut source)
    return SolidColor(color)  #82 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(solidColor)  #78 (line in Coconut source)


def htmlColor(name: str) -> FillStyle:  #85 (line in Coconut source)
    """
    htmlColor :: String -> FillStyle
    -- like "green" or "#ddddff"
    """  #89 (line in Coconut source)
    return HtmlColor(name)  #90 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(htmlColor)  #85 (line in Coconut source)


def linearGradient(  #93 (line in Coconut source)
    at: Point,  #94 (line in Coconut source)
    width: float,  #95 (line in Coconut source)
    height: float,  #96 (line in Coconut source)
    stops: _coconut.typing.Iterable[ColorStop]  #97 (line in Coconut source)
    ) -> FillStyle:  #98 (line in Coconut source)
    """
    linearGradient :: Point -> Double -> Double -> [ColorStop] -> FillStyle
    -- from a point to the one that's width to its right and height below it
    """  #102 (line in Coconut source)
    return GradientStyle(Gradient(at, width, height, stops))  #103 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(linearGradient)  #93 (line in Coconut source)


@_coconut_tco  #106 (line in Coconut source)
def horizontalLinearGradient(  #106 (line in Coconut source)
    at: Point,  #107 (line in Coconut source)
    width: float,  #108 (line in Coconut source)
    start: Color,  #109 (line in Coconut source)
    end: Color  #110 (line in Coconut source)
    ) -> FillStyle:  #111 (line in Coconut source)
    """
    horizontalLinearGradient :: Point -> Double -> Color -> Color -> FillStyle
    """  #114 (line in Coconut source)
    return _coconut_tail_call_of(linearGradient)(at, width, 0, [(0, start), (1, end)])  #115 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(horizontalLinearGradient)  #106 (line in Coconut source)


@_coconut_tco  #118 (line in Coconut source)
def verticalLinearGradient(  #118 (line in Coconut source)
    at: Point,  #119 (line in Coconut source)
    height: float,  #120 (line in Coconut source)
    start: Color,  #121 (line in Coconut source)
    end: Color  #122 (line in Coconut source)
    ) -> FillStyle:  #123 (line in Coconut source)
    """
    verticalLinearGradient :: Point -> Double -> Color -> Color -> FillStyle
    """  #126 (line in Coconut source)
    return _coconut_tail_call_of(linearGradient)(at, 0, height, [(0, start), (1, end)])  #127 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(verticalLinearGradient)  #118 (line in Coconut source)


@_coconut_tco  #130 (line in Coconut source)
def clearCanvas(canvas: Canvas) -> UI[Unit]:  #130 (line in Coconut source)
    """
    clearCanvas :: Canvas -> UI ()
    """  #133 (line in Coconut source)
    return _coconut_tail_call_of(_run)("clear()", canvas)  #134 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(clearCanvas)  #130 (line in Coconut source)


@_coconut_tco  #137 (line in Coconut source)
def fillRect(at: Point, width: float, height: float, canvas: Canvas) -> UI[Unit]:  #137 (line in Coconut source)
    """
    fillRect :: Point -> Double -> Double -> Canvas -> UI ()
    """  #140 (line in Coconut source)
    return _coconut_tail_call_of(_run)("fillRect(%2,%3,%4,%5)", canvas, *at, width, height)  #141 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fillRect)  #137 (line in Coconut source)


if TYPE_CHECKING:  #144 (line in Coconut source)
    @_coconut_tco  #144 (line in Coconut source)
    def _fill_with(style: FillStyle, canvas: Canvas) -> UI[Unit]:  #144 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #144 (line in Coconut source)
            if _coconut.isinstance(style, SolidColor) or _coconut.isinstance(style, HtmlColor):  #144 (line in Coconut source)
                pass  #144 (line in Coconut source)
            elif _coconut.isinstance(style, GradientStyle):  #144 (line in Coconut source)
                _coconut.match_unhandled(style)  #144 (line in Coconut source)
                _coconut_exhaustiveness_field_0 = style[0]  #144 (line in Coconut source)
                if _coconut.isinstance(_coconut_exhaustiveness_field_0, Gradient):  #144 (line in Coconut source)
                    _coconut_exhaustiveness_field_1 = _coconut_exhaustiveness_field_0[0]  #144 (line in Coconut source)
                    if _coconut.isinstance(_coconut_exhaustiveness_field_1, _coconut.tuple) and _coconut.len(_coconut_exhaustiveness_field_1) == 2:  #144 (line in Coconut source)
                        pass  #144 (line in Coconut source)
                    else:  #144 (line in Coconut source)
                        _coconut.match_must_be_total(_coconut.tuple_leftover(_coconut_exhaustiveness_field_1, _coconut_exhaustiveness_field_1 if not _coconut.isinstance(_coconut_exhaustiveness_field_1, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #144 (line in Coconut source)
                else:  #144 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_exhaustiveness_field_0)  #144 (line in Coconut source)
            else:  #144 (line in Coconut source)
                _coconut.match_must_be_total(style)  #144 (line in Coconut source)
        if _coconut.isinstance(style, SolidColor):  #146 (line in Coconut source)
            _coconut_case_color_0 = style.color  #146 (line in Coconut source)
            return _run("fillStyle=%2", canvas, rgbString(_coconut_case_color_0))  #146 (line in Coconut source)
        if _coconut.isinstance(style, HtmlColor):  #147 (line in Coconut source)
            name = style.name  #147 (line in Coconut source)
            return _run("fillStyle=%2", canvas, name)  #147 (line in Coconut source)
        if _coconut.isinstance(style, GradientStyle) and _coconut.isinstance(style.gradient, Gradient) and _coconut.isinstance(style.gradient.upperLeft, _coconut.abc.Sequence) and not _coconut.isinstance(style.gradient.upperLeft, (_coconut.str, _coconut.bytes)) and _coconut.len(style.gradient.upperLeft) == 2 and _coconut.bool():  #149 (line in Coconut source)
            x = style.gradient.upperLeft[0]  # pyright: ignore[reportGeneralTypeIssues]  #148 (line in Coconut source)
            y = style.gradient.upperLeft[1]  # pyright: ignore[reportGeneralTypeIssues]  #148 (line in Coconut source)
            width = style.gradient.gradWidth  #151 (line in Coconut source)
            height = style.gradient.gradHeight  #151 (line in Coconut source)
            stops = style.gradient.colorStops  #151 (line in Coconut source)
            return runFunction(ffi(  #151 (line in Coconut source)
                "(function (ctx, stops) {"  #152 (line in Coconut source)
                + " var grd = ctx.createLinearGradient(%2,%3,%4,%5);"  #153 (line in Coconut source)
                + " stops.forEach(function (stop) { grd.addColorStop(stop[0], stop[1]); });"  #154 (line in Coconut source)
                + " ctx.fillStyle = grd; })(%1.getContext('2d'), %6)",  #155 (line in Coconut source)
                canvas, x, y, x + width, y + height,  #156 (line in Coconut source)
                [[where, rgbString(color)] for where, color in stops]))  #157 (line in Coconut source)


        #: fillStyle :: WriteAttr Canvas FillStyle
        raise _coconut.NotImplementedError  #144 (line in Coconut source)
else:  #144 (line in Coconut source)
    @_coconut_tco  #144 (line in Coconut source)
    @_coconut_match_params('1 style, canvas', {"style": 'FillStyle', "canvas": 'Canvas', "return": 'UI[Unit]'})  #144 (line in Coconut source)
    def _fill_with(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #144 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #144 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #144 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #144 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #144 (line in Coconut source)
        if not _coconut_match_check_0:  #146 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #146 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("canvas" in _coconut_match_kwargs)):  #146 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #146 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("canvas")  #146 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, SolidColor):  #146 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_temp_0 if _coconut_type(_coconut_match_temp_0) is SolidColor and _coconut.len(_coconut_match_temp_0) == 1 else _coconut_match_data_fields(_coconut_match_temp_0, SolidColor, 'SolidColor', 1)  #146 (line in Coconut source)
                    _coconut_match_set_name_canvas = _coconut_match_temp_1  #146 (line in Coconut source)
                    if _coconut_match_temp_2 is not None:  #146 (line in Coconut source)
                        _coconut_match_set_name_color = _coconut_match_temp_2[0]  #146 (line in Coconut source)
                        if not _coconut_match_kwargs:  #146 (line in Coconut source)
                            _coconut_match_check_0 = True  #146 (line in Coconut source)
            if _coconut_match_check_0:  #146 (line in Coconut source)
                color = _coconut_match_set_name_color  #146 (line in Coconut source)
                canvas = _coconut_match_set_name_canvas  #146 (line in Coconut source)

                return _coconut_tail_call_of(_run)("fillStyle=%2", canvas, rgbString(color))  #146 (line in Coconut source)

        if not _coconut_match_check_0:  #147 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #147 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("canvas" in _coconut_match_kwargs)):  #147 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0]  #147 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("canvas")  #147 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_3, HtmlColor):  #147 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_temp_3 if _coconut_type(_coconut_match_temp_3) is HtmlColor and _coconut.len(_coconut_match_temp_3) == 1 else _coconut_match_data_fields(_coconut_match_temp_3, HtmlColor, 'HtmlColor', 1)  #147 (line in Coconut source)
                    _coconut_match_set_name_canvas = _coconut_match_temp_4  #147 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #147 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_5[0]  #147 (line in Coconut source)
                        if not _coconut_match_kwargs:  #147 (line in Coconut source)
                            _coconut_match_check_0 = True  #147 (line in Coconut source)
            if _coconut_match_check_0:  #147 (line in Coconut source)
                name = _coconut_match_set_name_name  #147 (line in Coconut source)
                canvas = _coconut_match_set_name_canvas  #147 (line in Coconut source)

                return _coconut_tail_call_of(_run)("fillStyle=%2", canvas, name)  #147 (line in Coconut source)

        if not _coconut_match_check_0:  #148 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #148 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("canvas" in _coconut_match_kwargs)):  #148 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0]  #148 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("canvas")  #148 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_6, GradientStyle):  #148 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_temp_6 if _coconut_type(_coconut_match_temp_6) is GradientStyle and _coconut.len(_coconut_match_temp_6) == 1 else _coconut_match_data_fields(_coconut_match_temp_6, GradientStyle, 'GradientStyle', 1)  #148 (line in Coconut source)
                    _coconut_match_set_name_canvas = _coconut_match_temp_7  #148 (line in Coconut source)
                    if _coconut_match_temp_8 is not None:  #148 (line in Coconut source)
                        _coconut_match_temp_9 = _coconut_match_temp_8[0]  #148 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_9, Gradient):  #148 (line in Coconut source)
                            _coconut_match_temp_10 = _coconut_match_temp_9 if _coconut_type(_coconut_match_temp_9) is Gradient and _coconut.len(_coconut_match_temp_9) == 4 else _coconut_match_data_fields(_coconut_match_temp_9, Gradient, 'Gradient', 4)  #148 (line in Coconut source)
                            if _coconut_match_temp_10 is not None:  #148 (line in Coconut source)
                                _coconut_match_temp_11 = _coconut_match_temp_10[0]  #148 (line in Coconut source)
                                _coconut_match_set_name_width = _coconut_match_temp_10[1]  #148 (line in Coconut source)
                                _coconut_match_set_name_height = _coconut_match_temp_10[2]  #148 (line in Coconut source)
                                _coconut_match_set_name_stops = _coconut_match_temp_10[3]  #148 (line in Coconut source)
                                if ((_coconut.isinstance(_coconut_match_temp_11, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_11, _coconut.list) or _coconut.isinstance(_coconut_match_temp_11, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_11, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_11) == 2):  #148 (line in Coconut source)
                                    _coconut_match_set_name_x = _coconut_match_temp_11[0]  #148 (line in Coconut source)
                                    _coconut_match_set_name_y = _coconut_match_temp_11[1]  #148 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #148 (line in Coconut source)
                                        _coconut_match_check_0 = True  #148 (line in Coconut source)
            if _coconut_match_check_0:  #148 (line in Coconut source)
                x = _coconut_match_set_name_x  #148 (line in Coconut source)
                y = _coconut_match_set_name_y  #148 (line in Coconut source)
                width = _coconut_match_set_name_width  #148 (line in Coconut source)
                height = _coconut_match_set_name_height  #148 (line in Coconut source)
                stops = _coconut_match_set_name_stops  #148 (line in Coconut source)
                canvas = _coconut_match_set_name_canvas  #148 (line in Coconut source)
                if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_11, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_11, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_11, _coconut.str_like_types)):  #148 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(GradientStyle(Gradient((x, y), width, height, stops)), canvas)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #148 (line in Coconut source)

                return _coconut_tail_call_of(runFunction)(ffi(  #151 (line in Coconut source)
                    "(function (ctx, stops) {"  #152 (line in Coconut source)
                    + " var grd = ctx.createLinearGradient(%2,%3,%4,%5);"  #153 (line in Coconut source)
                    + " stops.forEach(function (stop) { grd.addColorStop(stop[0], stop[1]); });"  #154 (line in Coconut source)
                    + " ctx.fillStyle = grd; })(%1.getContext('2d'), %6)",  #155 (line in Coconut source)
                    canvas, x, y, x + width, y + height,  #156 (line in Coconut source)
                    [[where, rgbString(color)] for where, color in stops]))  #157 (line in Coconut source)




        if _coconut_match_check_0 is False:  #144 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _fill_with', _coconut_match_args, _coconut_match_kwargs)  #144 (line in Coconut source)




fillStyle: WriteAttr[Canvas, FillStyle] = mkWriteAttr(_fill_with)  #162 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #162 (line in Coconut source)

#: strokeStyle :: Attr Canvas String
strokeStyle: Attr[Canvas, str] = fromObjectProperty(str, "getContext('2d').strokeStyle")  #165 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #165 (line in Coconut source)

#: lineWidth :: Attr Canvas Double
lineWidth: Attr[Canvas, float] = fromObjectProperty(float, "getContext('2d').lineWidth")  #168 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #168 (line in Coconut source)

#: textFont :: Attr Canvas String
#: -- like in CSS: "30px sans-serif"
textFont: Attr[Canvas, str] = fromObjectProperty(str, "getContext('2d').font")  #172 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #172 (line in Coconut source)


@deriving(Read)  #175 (line in Coconut source)
@_coconut.class_named(_coconut_py_str('TextAlign'))  #176 (line in Coconut source)
class _coconut_union_TextAlign(_coconut.union_base):  #176 (line in Coconut source)
    """
    data TextAlign
    -- what part of a text is where fillText is told to draw it
    """  #180 (line in Coconut source)
    __slots__ = ()  #176 (line in Coconut source)
    if TYPE_CHECKING:  #176 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Start], _coconut.typing.Type[End], _coconut.typing.Type[LeftAligned], _coconut.typing.Type[RightAligned], _coconut.typing.Type[Center]], ...]]'  #176 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_TextAlign]]'  #176 (line in Coconut source)
    else:  #176 (line in Coconut source)
        _coconut_union_variants = ('Start', 'End', 'LeftAligned', 'RightAligned', 'Center')  #176 (line in Coconut source)
class Start(_coconut_union_TextAlign, _coconut.collections.namedtuple("Start", ()), _coconut.union_variant):  #181 (line in Coconut source)
    __slots__ = ()  #181 (line in Coconut source)
    _coconut_is_data = True  #181 (line in Coconut source)
    __match_args__ = ()  #181 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #181 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #181 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #181 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #181 (line in Coconut source)
    def __eq__(self, other):  #181 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #181 (line in Coconut source)
    def __hash__(self):  #181 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #181 (line in Coconut source)
    if not TYPE_CHECKING:  #181 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #181 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #181 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #181 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #181 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #181 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #181 (line in Coconut source)

class End(_coconut_union_TextAlign, _coconut.collections.namedtuple("End", ()), _coconut.union_variant):  #182 (line in Coconut source)
    __slots__ = ()  #182 (line in Coconut source)
    _coconut_is_data = True  #182 (line in Coconut source)
    __match_args__ = ()  #182 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #182 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #182 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #182 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #182 (line in Coconut source)
    def __eq__(self, other):  #182 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #182 (line in Coconut source)
    def __hash__(self):  #182 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #182 (line in Coconut source)
    if not TYPE_CHECKING:  #182 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #182 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #182 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #182 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #182 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #182 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #182 (line in Coconut source)

class LeftAligned(_coconut_union_TextAlign, _coconut.collections.namedtuple("LeftAligned", ()), _coconut.union_variant):  #183 (line in Coconut source)
    __slots__ = ()  #183 (line in Coconut source)
    _coconut_is_data = True  #183 (line in Coconut source)
    __match_args__ = ()  #183 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #183 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #183 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #183 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #183 (line in Coconut source)
    def __eq__(self, other):  #183 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #183 (line in Coconut source)
    def __hash__(self):  #183 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #183 (line in Coconut source)
    if not TYPE_CHECKING:  #183 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #183 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #183 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #183 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #183 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #183 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #183 (line in Coconut source)

class RightAligned(_coconut_union_TextAlign, _coconut.collections.namedtuple("RightAligned", ()), _coconut.union_variant):  #184 (line in Coconut source)
    __slots__ = ()  #184 (line in Coconut source)
    _coconut_is_data = True  #184 (line in Coconut source)
    __match_args__ = ()  #184 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #184 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #184 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #184 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #184 (line in Coconut source)
    def __eq__(self, other):  #184 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #184 (line in Coconut source)
    def __hash__(self):  #184 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #184 (line in Coconut source)
    if not TYPE_CHECKING:  #184 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #184 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #184 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #184 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #184 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #184 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #184 (line in Coconut source)

class Center(_coconut_union_TextAlign, _coconut.collections.namedtuple("Center", ()), _coconut.union_variant):  #185 (line in Coconut source)
    __slots__ = ()  #185 (line in Coconut source)
    _coconut_is_data = True  #185 (line in Coconut source)
    __match_args__ = ()  #185 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #185 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #185 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #185 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #185 (line in Coconut source)
    def __eq__(self, other):  #185 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #185 (line in Coconut source)
    def __hash__(self):  #185 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #185 (line in Coconut source)
    if not TYPE_CHECKING:  #185 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #185 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #185 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #185 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #185 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #185 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #185 (line in Coconut source)



if TYPE_CHECKING:  #176 (line in Coconut source)
    TextAlign: _coconut.typing.TypeAlias = Start | End | LeftAligned | RightAligned | Center  #176 (line in Coconut source)
else:  #176 (line in Coconut source)
    _coconut_union_TextAlign.__union_variants__ = (Start, End, LeftAligned, RightAligned, Center)  #176 (line in Coconut source)
    _coconut_union_TextAlign.__union__ = _coconut_union_TextAlign  #176 (line in Coconut source)
    TextAlign = _coconut_union_TextAlign  #176 (line in Coconut source)

_alignments: T.Mapping[TextAlign, str] = {  #188 (line in Coconut source)
    Start(): "start",  #189 (line in Coconut source)
    End(): "end",  #190 (line in Coconut source)
    LeftAligned(): "left",  #191 (line in Coconut source)
    RightAligned(): "right",  #192 (line in Coconut source)
    Center(): "center"}  #193 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #188 (line in Coconut source)


@_coconut_tco  #197 (line in Coconut source)
def _alignment(name: str) -> TextAlign:  #197 (line in Coconut source)
    return _coconut_tail_call_of({v: k for k, v in _alignments.items()}.get)(name, Start())  #198 (line in Coconut source)


#: textAlign :: Attr Canvas TextAlign
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_alignment)  #197 (line in Coconut source)


textAlign: Attr[Canvas, TextAlign] = bimapAttr(  #202 (line in Coconut source)
    lambda align: _alignments[align],  #203 (line in Coconut source)
    _alignment,  #204 (line in Coconut source)
    fromObjectProperty(str, "getContext('2d').textAlign"))  #205 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #202 (line in Coconut source)


@_coconut_tco  #209 (line in Coconut source)
def beginPath(canvas: Canvas) -> UI[Unit]:  #209 (line in Coconut source)
    """
    beginPath :: Canvas -> UI ()
    -- start a new path, which moveTo, lineTo, and arc add to, and fill or stroke draws
    """  #213 (line in Coconut source)
    return _coconut_tail_call_of(_run)("beginPath()", canvas)  #214 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(beginPath)  #209 (line in Coconut source)


@_coconut_tco  #217 (line in Coconut source)
def moveTo(at: Point, canvas: Canvas) -> UI[Unit]:  #217 (line in Coconut source)
    """
    moveTo :: Point -> Canvas -> UI ()
    """  #220 (line in Coconut source)
    return _coconut_tail_call_of(_run)("moveTo(%2,%3)", canvas, *at)  #221 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(moveTo)  #217 (line in Coconut source)


@_coconut_tco  #224 (line in Coconut source)
def lineTo(at: Point, canvas: Canvas) -> UI[Unit]:  #224 (line in Coconut source)
    """
    lineTo :: Point -> Canvas -> UI ()
    """  #227 (line in Coconut source)
    return _coconut_tail_call_of(_run)("lineTo(%2,%3)", canvas, *at)  #228 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lineTo)  #224 (line in Coconut source)


@_coconut_tco  #231 (line in Coconut source)
def closePath(canvas: Canvas) -> UI[Unit]:  #231 (line in Coconut source)
    """
    closePath :: Canvas -> UI ()
    -- a line back to where the path started
    """  #235 (line in Coconut source)
    return _coconut_tail_call_of(_run)("closePath()", canvas)  #236 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(closePath)  #231 (line in Coconut source)


@_coconut_tco  #239 (line in Coconut source)
def arc(  #239 (line in Coconut source)
    center: Point,  #240 (line in Coconut source)
    radius: float,  #241 (line in Coconut source)
    start: float,  #242 (line in Coconut source)
    end: float,  #243 (line in Coconut source)
    canvas: Canvas  #244 (line in Coconut source)
    ) -> UI[Unit]:  #245 (line in Coconut source)
    """
    arc :: Point -> Double -> Double -> Double -> Canvas -> UI ()
    -- a part of a circle, between two angles, in radians
    """  #249 (line in Coconut source)
    return _coconut_tail_call_of(arc_)(center, radius, start, end, False, canvas)  #250 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(arc)  #239 (line in Coconut source)


@_coconut_tco  #253 (line in Coconut source)
def arc_(  #253 (line in Coconut source)
    center: Point,  #254 (line in Coconut source)
    radius: float,  #255 (line in Coconut source)
    start: float,  #256 (line in Coconut source)
    end: float,  #257 (line in Coconut source)
    counterclockwise: bool,  #258 (line in Coconut source)
    canvas: Canvas  #259 (line in Coconut source)
    ) -> UI[Unit]:  #260 (line in Coconut source)
    """
    arc' :: Point -> Double -> Double -> Double -> Bool -> Canvas -> UI ()
    """  #263 (line in Coconut source)
    return _coconut_tail_call_of(_run)("arc(%2,%3,%4,%5,%6,%7)", canvas, *center, radius, start, end, counterclockwise)  #264 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(arc_)  #253 (line in Coconut source)


@_coconut_tco  #267 (line in Coconut source)
def fill(canvas: Canvas) -> UI[Unit]:  #267 (line in Coconut source)
    """
    fill :: Canvas -> UI ()
    """  #270 (line in Coconut source)
    return _coconut_tail_call_of(_run)("fill()", canvas)  #271 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fill)  #267 (line in Coconut source)


@_coconut_tco  #274 (line in Coconut source)
def stroke(canvas: Canvas) -> UI[Unit]:  #274 (line in Coconut source)
    """
    stroke :: Canvas -> UI ()
    """  #277 (line in Coconut source)
    return _coconut_tail_call_of(_run)("stroke()", canvas)  #278 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(stroke)  #274 (line in Coconut source)


@_coconut_tco  #281 (line in Coconut source)
def fillText(text: str, at: Point, canvas: Canvas) -> UI[Unit]:  #281 (line in Coconut source)
    """
    fillText :: String -> Point -> Canvas -> UI ()
    """  #284 (line in Coconut source)
    return _coconut_tail_call_of(_run)("fillText(%2,%3,%4)", canvas, text, *at)  #285 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fillText)  #281 (line in Coconut source)


@_coconut_tco  #288 (line in Coconut source)
def strokeText(text: str, at: Point, canvas: Canvas) -> UI[Unit]:  #288 (line in Coconut source)
    """
    strokeText :: String -> Point -> Canvas -> UI ()
    """  #291 (line in Coconut source)
    return _coconut_tail_call_of(_run)("strokeText(%2,%3,%4)", canvas, text, *at)  #292 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(strokeText)  #288 (line in Coconut source)


if TYPE_CHECKING:  #295 (line in Coconut source)
    def rgbString(color: Color) -> str:  #295 (line in Coconut source)
        """
    rgbString :: Color -> String
    -- as CSS writes it
    """  #295 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #295 (line in Coconut source)
            if _coconut.isinstance(color, RGB) or _coconut.isinstance(color, RGBA):  #295 (line in Coconut source)
                pass  #295 (line in Coconut source)
            else:  #295 (line in Coconut source)
                _coconut.match_must_be_total(color)  #295 (line in Coconut source)
        if _coconut.isinstance(color, RGB):  #301 (line in Coconut source)
            _coconut_case_r_0 = color.red  #301 (line in Coconut source)
            _coconut_case_g_0 = color.green  #301 (line in Coconut source)
            _coconut_case_b_0 = color.blue  #301 (line in Coconut source)
            return f"#{_coconut_case_r_0:02X}{_coconut_case_g_0:02X}{_coconut_case_b_0:02X}"  #301 (line in Coconut source)
        if _coconut.isinstance(color, RGBA):  #302 (line in Coconut source)
            _coconut_case_r_1 = color.red  #302 (line in Coconut source)
            _coconut_case_g_1 = color.green  #302 (line in Coconut source)
            _coconut_case_b_1 = color.blue  #302 (line in Coconut source)
            a = color.alpha  #302 (line in Coconut source)
            return f"rgba({_coconut_case_r_1},{_coconut_case_g_1},{_coconut_case_b_1},{a})"  #302 (line in Coconut source)


        raise _coconut.NotImplementedError  #295 (line in Coconut source)
else:  #295 (line in Coconut source)
    @_coconut_match_params('1 color', {"color": 'Color', "return": 'str'})  #295 (line in Coconut source)
    def rgbString(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #295 (line in Coconut source)
        """
    rgbString :: Color -> String
    -- as CSS writes it
    """  #295 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #295 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #295 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #295 (line in Coconut source)
        if not _coconut_match_check_1:  #301 (line in Coconut source)
            if _coconut_match_args_len == 1:  #301 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[0]  #301 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_12, RGB):  #301 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_temp_12 if _coconut_type(_coconut_match_temp_12) is RGB and _coconut.len(_coconut_match_temp_12) == 3 else _coconut_match_data_fields(_coconut_match_temp_12, RGB, 'RGB', 3)  #301 (line in Coconut source)
                    if _coconut_match_temp_13 is not None:  #301 (line in Coconut source)
                        _coconut_match_set_name_r = _coconut_match_temp_13[0]  #301 (line in Coconut source)
                        _coconut_match_set_name_g = _coconut_match_temp_13[1]  #301 (line in Coconut source)
                        _coconut_match_set_name_b = _coconut_match_temp_13[2]  #301 (line in Coconut source)
                        if not _coconut_match_kwargs:  #301 (line in Coconut source)
                            _coconut_match_check_1 = True  #301 (line in Coconut source)
            if _coconut_match_check_1:  #301 (line in Coconut source)
                r = _coconut_match_set_name_r  #301 (line in Coconut source)
                g = _coconut_match_set_name_g  #301 (line in Coconut source)
                b = _coconut_match_set_name_b  #301 (line in Coconut source)

                return f"#{r:02X}{g:02X}{b:02X}"  #301 (line in Coconut source)

        if not _coconut_match_check_1:  #302 (line in Coconut source)
            if _coconut_match_args_len == 1:  #302 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[0]  #302 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_14, RGBA):  #302 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_temp_14 if _coconut_type(_coconut_match_temp_14) is RGBA and _coconut.len(_coconut_match_temp_14) == 4 else _coconut_match_data_fields(_coconut_match_temp_14, RGBA, 'RGBA', 4)  #302 (line in Coconut source)
                    if _coconut_match_temp_15 is not None:  #302 (line in Coconut source)
                        _coconut_match_set_name_r = _coconut_match_temp_15[0]  #302 (line in Coconut source)
                        _coconut_match_set_name_g = _coconut_match_temp_15[1]  #302 (line in Coconut source)
                        _coconut_match_set_name_b = _coconut_match_temp_15[2]  #302 (line in Coconut source)
                        _coconut_match_set_name_a = _coconut_match_temp_15[3]  #302 (line in Coconut source)
                        if not _coconut_match_kwargs:  #302 (line in Coconut source)
                            _coconut_match_check_1 = True  #302 (line in Coconut source)
            if _coconut_match_check_1:  #302 (line in Coconut source)
                r = _coconut_match_set_name_r  #302 (line in Coconut source)
                g = _coconut_match_set_name_g  #302 (line in Coconut source)
                b = _coconut_match_set_name_b  #302 (line in Coconut source)
                a = _coconut_match_set_name_a  #302 (line in Coconut source)

                return f"rgba({r},{g},{b},{a})"  #302 (line in Coconut source)



        if _coconut_match_check_1 is False:  #295 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def rgbString', _coconut_match_args, _coconut_match_kwargs)  #295 (line in Coconut source)




__all__ = [  #305 (line in Coconut source)
    "Canvas",  #306 (line in Coconut source)
    "Point",  #307 (line in Coconut source)
    "Vector",  #308 (line in Coconut source)
    "Color",  #309 (line in Coconut source)
    "RGB",  #310 (line in Coconut source)
    "RGBA",  #311 (line in Coconut source)
    "ColorStop",  #312 (line in Coconut source)
    "Gradient",  #313 (line in Coconut source)
    "FillStyle",  #314 (line in Coconut source)
    "SolidColor",  #315 (line in Coconut source)
    "HtmlColor",  #316 (line in Coconut source)
    "GradientStyle",  #317 (line in Coconut source)
    "drawImage",  #318 (line in Coconut source)
    "solidColor",  #319 (line in Coconut source)
    "htmlColor",  #320 (line in Coconut source)
    "linearGradient",  #321 (line in Coconut source)
    "horizontalLinearGradient",  #322 (line in Coconut source)
    "verticalLinearGradient",  #323 (line in Coconut source)
    "clearCanvas",  #324 (line in Coconut source)
    "fillRect",  #325 (line in Coconut source)
    "fillStyle",  #326 (line in Coconut source)
    "strokeStyle",  #327 (line in Coconut source)
    "lineWidth",  #328 (line in Coconut source)
    "textFont",  #329 (line in Coconut source)
    "TextAlign",  #330 (line in Coconut source)
    "Start",  #331 (line in Coconut source)
    "End",  #332 (line in Coconut source)
    "LeftAligned",  #333 (line in Coconut source)
    "RightAligned",  #334 (line in Coconut source)
    "Center",  #335 (line in Coconut source)
    "textAlign",  #336 (line in Coconut source)
    "beginPath",  #337 (line in Coconut source)
    "moveTo",  #338 (line in Coconut source)
    "lineTo",  #339 (line in Coconut source)
    "closePath",  #340 (line in Coconut source)
    "arc",  #341 (line in Coconut source)
    "arc_",  #342 (line in Coconut source)
    "fill",  #343 (line in Coconut source)
    "stroke",  #344 (line in Coconut source)
    "fillText",  #345 (line in Coconut source)
    "strokeText",  #346 (line in Coconut source)
    "rgbString"]  #347 (line in Coconut source)
