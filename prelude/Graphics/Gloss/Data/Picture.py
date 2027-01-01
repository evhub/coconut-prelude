#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x48236fe9

# Compiled with Coconut version 3.4.0-post_dev141
# This file was compiled from ../../../../prelude-source/Graphics/Gloss/Data/Picture.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Graphics.Gloss.Data.Picture (the gloss package): pictures, as values.

    house = pictures([
        color(red, polygon([(-60, 0), (0, 50), (60, 0)])),
        rectangleUpperSolid(100, 60) |> translate$(0, -60) |> color$(orange),
    ])

They can also be added up, with +, or mappend, as they're a Monoid.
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



import math as _math  #12 (line in Coconut source)

from prelude.base.io import IO  #14 (line in Coconut source)
from prelude.Graphics.Gloss.Data.Bitmap import BitmapData  #15 (line in Coconut source)
from prelude.Graphics.Gloss.Data.Bitmap import bitmapDataOfByteString  #15 (line in Coconut source)
from prelude.Graphics.Gloss.Data.Bitmap import BitmapFormat  #15 (line in Coconut source)
from prelude.Graphics.Gloss.Data.Bitmap import BottomToTop  #15 (line in Coconut source)
from prelude.Graphics.Gloss.Data.Bitmap import loadBMPData  #15 (line in Coconut source)
from prelude.Graphics.Gloss.Data.Bitmap import PixelFormat  #15 (line in Coconut source)
from prelude.Graphics.Gloss.Data.Bitmap import PxABGR  #15 (line in Coconut source)
from prelude.Graphics.Gloss.Data.Bitmap import PxRGBA  #15 (line in Coconut source)
from prelude.Graphics.Gloss.Data.Bitmap import rectAtOrigin  #15 (line in Coconut source)
from prelude.Graphics.Gloss.Data.Bitmap import Rectangle  #15 (line in Coconut source)
from prelude.Graphics.Gloss.Data.Bitmap import RowOrder  #15 (line in Coconut source)
from prelude.Graphics.Gloss.Data.Bitmap import TopToBottom  #15 (line in Coconut source)
from prelude.Graphics.Gloss.Data.Color import Color  #29 (line in Coconut source)
from prelude.Graphics.Gloss.Data.Point import Path  #30 (line in Coconut source)
from prelude.Graphics.Gloss.Data.Point import Point  #30 (line in Coconut source)
from prelude.Graphics.Gloss.Data.Vector import Vector  #31 (line in Coconut source)
from prelude.Graphics.Gloss.Geometry.Angle import degToRad  #32 (line in Coconut source)


class _coconut_union_Picture(_coconut.union_base):  #35 (line in Coconut source)
    """
    data Picture
    -- a polygon's path is filled, and a line's isn't; a circle has its radius,
    --  and how thick it is, half inside and half outside; an arc goes
    --  counter-clockwise from one angle to another, in degrees; text starts at
    --  the origin and is about 100 high; and the rest are another picture with
    --  a color, translated, rotated (clockwise, in degrees), or scaled, or
    --  several pictures, the first at the back. (Haskell's Color is Colored,
    --  as Color is the type of colors.)
    """  #45 (line in Coconut source)
    __slots__ = ()  #35 (line in Coconut source)
    if TYPE_CHECKING:  #35 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Blank], _coconut.typing.Type[Polygon], _coconut.typing.Type[Line], _coconut.typing.Type[Circle], _coconut.typing.Type[ThickCircle], _coconut.typing.Type[Arc], _coconut.typing.Type[ThickArc], _coconut.typing.Type[Text], _coconut.typing.Type[Bitmap], _coconut.typing.Type[BitmapSection], _coconut.typing.Type[Colored], _coconut.typing.Type[Translate], _coconut.typing.Type[Rotate], _coconut.typing.Type[Scale], _coconut.typing.Type[Pictures]], ...]]'  #35 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Picture]]'  #35 (line in Coconut source)
    else:  #35 (line in Coconut source)
        _coconut_union_variants = ('Blank', 'Polygon', 'Line', 'Circle', 'ThickCircle', 'Arc', 'ThickArc', 'Text', 'Bitmap', 'BitmapSection', 'Colored', 'Translate', 'Rotate', 'Scale', 'Pictures')  #35 (line in Coconut source)

    def __add__(self: Picture, other: Picture) -> Picture:  # pyright: ignore[reportGeneralTypeIssues]  #62 (line in Coconut source)
        return Pictures([self, other])  #62 (line in Coconut source)


    def __mappend__(self: Picture, other: Picture) -> Picture:  # pyright: ignore[reportGeneralTypeIssues]  #64 (line in Coconut source)
        return Pictures([self, other])  #64 (line in Coconut source)


    @staticmethod  #66 (line in Coconut source)
    def __mempty__() -> Picture:  #67 (line in Coconut source)
        return Blank()  #67 (line in Coconut source)


    @staticmethod  #69 (line in Coconut source)
    def __mconcat__(xs: _coconut.typing.Iterable[Picture]) -> Picture:  #70 (line in Coconut source)
        return Pictures(list(xs))  #70 (line in Coconut source)


    #: blank :: Picture

    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #35 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_Picture = _coconut.class_named(_coconut_py_str('Picture'))(_coconut_union_Picture)  #35 (line in Coconut source)
class Blank(_coconut_union_Picture, _coconut.collections.namedtuple("Blank", ()), _coconut.union_variant):  #46 (line in Coconut source)
    __slots__ = ()  #46 (line in Coconut source)
    _coconut_is_data = True  #46 (line in Coconut source)
    __match_args__ = ()  #46 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #46 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #46 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #46 (line in Coconut source)
    def __eq__(self, other):  #46 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #46 (line in Coconut source)
    def __hash__(self):  #46 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #46 (line in Coconut source)
    if not TYPE_CHECKING:  #46 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #46 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #46 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #46 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #46 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #46 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #46 (line in Coconut source)

class Polygon(_coconut_union_Picture, _coconut.NamedTuple("Polygon", [("path", 'Path')]), _coconut.union_variant):  #47 (line in Coconut source)
    __slots__ = ()  #47 (line in Coconut source)
    _coconut_is_data = True  #47 (line in Coconut source)
    __match_args__ = ('path',)  #47 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #47 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #47 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #47 (line in Coconut source)
    def __eq__(self, other):  #47 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #47 (line in Coconut source)
    def __hash__(self):  #47 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #47 (line in Coconut source)
    if not TYPE_CHECKING:  #47 (line in Coconut source)
        path: Path  #47 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #47 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #47 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #47 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #47 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #47 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (path,) = _coconut.data_field_getters(1)  #47 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #47 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('path',))  #47 (line in Coconut source)
class Line(_coconut_union_Picture, _coconut.NamedTuple("Line", [("path", 'Path')]), _coconut.union_variant):  #48 (line in Coconut source)
    __slots__ = ()  #48 (line in Coconut source)
    _coconut_is_data = True  #48 (line in Coconut source)
    __match_args__ = ('path',)  #48 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #48 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #48 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #48 (line in Coconut source)
    def __eq__(self, other):  #48 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #48 (line in Coconut source)
    def __hash__(self):  #48 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #48 (line in Coconut source)
    if not TYPE_CHECKING:  #48 (line in Coconut source)
        path: Path  #48 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #48 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #48 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #48 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #48 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #48 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (path,) = _coconut.data_field_getters(1)  #48 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #48 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('path',))  #48 (line in Coconut source)
class Circle(_coconut_union_Picture, _coconut.NamedTuple("Circle", [("radius", 'float')]), _coconut.union_variant):  #49 (line in Coconut source)
    __slots__ = ()  #49 (line in Coconut source)
    _coconut_is_data = True  #49 (line in Coconut source)
    __match_args__ = ('radius',)  #49 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #49 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #49 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #49 (line in Coconut source)
    def __eq__(self, other):  #49 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #49 (line in Coconut source)
    def __hash__(self):  #49 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #49 (line in Coconut source)
    if not TYPE_CHECKING:  #49 (line in Coconut source)
        radius: float  #49 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #49 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #49 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #49 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #49 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #49 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (radius,) = _coconut.data_field_getters(1)  #49 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #49 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('radius',))  #49 (line in Coconut source)
class ThickCircle(_coconut_union_Picture, _coconut.NamedTuple("ThickCircle", [("radius", 'float'), ("thickness", 'float')]), _coconut.union_variant):  #50 (line in Coconut source)
    __slots__ = ()  #50 (line in Coconut source)
    _coconut_is_data = True  #50 (line in Coconut source)
    __match_args__ = ('radius', 'thickness')  #50 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #50 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #50 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #50 (line in Coconut source)
    def __eq__(self, other):  #50 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #50 (line in Coconut source)
    def __hash__(self):  #50 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #50 (line in Coconut source)
    if not TYPE_CHECKING:  #50 (line in Coconut source)
        radius: float  #50 (line in Coconut source)
        thickness: float  #50 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #50 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #50 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #50 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #50 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #50 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (radius, thickness,) = _coconut.data_field_getters(2)  #50 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #50 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('radius', 'thickness'))  #50 (line in Coconut source)
class Arc(_coconut_union_Picture, _coconut.NamedTuple("Arc", [("start", 'float'), ("end", 'float'), ("radius", 'float')]), _coconut.union_variant):  #51 (line in Coconut source)
    __slots__ = ()  #51 (line in Coconut source)
    _coconut_is_data = True  #51 (line in Coconut source)
    __match_args__ = ('start', 'end', 'radius')  #51 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #51 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #51 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #51 (line in Coconut source)
    def __eq__(self, other):  #51 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #51 (line in Coconut source)
    def __hash__(self):  #51 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #51 (line in Coconut source)
    if not TYPE_CHECKING:  #51 (line in Coconut source)
        start: float  #51 (line in Coconut source)
        end: float  #51 (line in Coconut source)
        radius: float  #51 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #51 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #51 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #51 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #51 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #51 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (start, end, radius,) = _coconut.data_field_getters(3)  #51 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #51 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('start', 'end', 'radius'))  #51 (line in Coconut source)
class ThickArc(_coconut_union_Picture, _coconut.NamedTuple("ThickArc", [("start", 'float'), ("end", 'float'), ("radius", 'float'), ("thickness", 'float')]), _coconut.union_variant):  #52 (line in Coconut source)
    __slots__ = ()  #52 (line in Coconut source)
    _coconut_is_data = True  #52 (line in Coconut source)
    __match_args__ = ('start', 'end', 'radius', 'thickness')  #52 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #52 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #52 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #52 (line in Coconut source)
    def __eq__(self, other):  #52 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #52 (line in Coconut source)
    def __hash__(self):  #52 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #52 (line in Coconut source)
    if not TYPE_CHECKING:  #52 (line in Coconut source)
        start: float  #52 (line in Coconut source)
        end: float  #52 (line in Coconut source)
        radius: float  #52 (line in Coconut source)
        thickness: float  #52 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #52 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #52 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #52 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #52 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #52 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (start, end, radius, thickness,) = _coconut.data_field_getters(4)  #52 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #52 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('start', 'end', 'radius', 'thickness'))  #52 (line in Coconut source)
class Text(_coconut_union_Picture, _coconut.NamedTuple("Text", [("text", 'str')]), _coconut.union_variant):  #53 (line in Coconut source)
    __slots__ = ()  #53 (line in Coconut source)
    _coconut_is_data = True  #53 (line in Coconut source)
    __match_args__ = ('text',)  #53 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #53 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #53 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #53 (line in Coconut source)
    def __eq__(self, other):  #53 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #53 (line in Coconut source)
    def __hash__(self):  #53 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #53 (line in Coconut source)
    if not TYPE_CHECKING:  #53 (line in Coconut source)
        text: str  #53 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #53 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #53 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #53 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #53 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #53 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (text,) = _coconut.data_field_getters(1)  #53 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #53 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('text',))  #53 (line in Coconut source)
class Bitmap(_coconut_union_Picture, _coconut.NamedTuple("Bitmap", [("bitmap", 'BitmapData')]), _coconut.union_variant):  #54 (line in Coconut source)
    __slots__ = ()  #54 (line in Coconut source)
    _coconut_is_data = True  #54 (line in Coconut source)
    __match_args__ = ('bitmap',)  #54 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #54 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #54 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #54 (line in Coconut source)
    def __eq__(self, other):  #54 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #54 (line in Coconut source)
    def __hash__(self):  #54 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #54 (line in Coconut source)
    if not TYPE_CHECKING:  #54 (line in Coconut source)
        bitmap: BitmapData  #54 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #54 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #54 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #54 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #54 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #54 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (bitmap,) = _coconut.data_field_getters(1)  #54 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #54 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('bitmap',))  #54 (line in Coconut source)
class BitmapSection(_coconut_union_Picture, _coconut.NamedTuple("BitmapSection", [("section", 'Rectangle'), ("bitmap", 'BitmapData')]), _coconut.union_variant):  #55 (line in Coconut source)
    __slots__ = ()  #55 (line in Coconut source)
    _coconut_is_data = True  #55 (line in Coconut source)
    __match_args__ = ('section', 'bitmap')  #55 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #55 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #55 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #55 (line in Coconut source)
    def __eq__(self, other):  #55 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #55 (line in Coconut source)
    def __hash__(self):  #55 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #55 (line in Coconut source)
    if not TYPE_CHECKING:  #55 (line in Coconut source)
        section: Rectangle  #55 (line in Coconut source)
        bitmap: BitmapData  #55 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #55 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #55 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #55 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #55 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #55 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (section, bitmap,) = _coconut.data_field_getters(2)  #55 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #55 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('section', 'bitmap'))  #55 (line in Coconut source)
class Colored(_coconut_union_Picture, _coconut.NamedTuple("Colored", [("color", 'Color'), ("picture", 'Picture')]), _coconut.union_variant):  #56 (line in Coconut source)
    __slots__ = ()  #56 (line in Coconut source)
    _coconut_is_data = True  #56 (line in Coconut source)
    __match_args__ = ('color', 'picture')  #56 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #56 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #56 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #56 (line in Coconut source)
    def __eq__(self, other):  #56 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #56 (line in Coconut source)
    def __hash__(self):  #56 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #56 (line in Coconut source)
    if not TYPE_CHECKING:  #56 (line in Coconut source)
        color: Color  #56 (line in Coconut source)
        picture: Picture  #56 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #56 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #56 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #56 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #56 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #56 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (color, picture,) = _coconut.data_field_getters(2)  #56 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #56 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('color', 'picture'))  #56 (line in Coconut source)
class Translate(_coconut_union_Picture, _coconut.NamedTuple("Translate", [("x", 'float'), ("y", 'float'), ("picture", 'Picture')]), _coconut.union_variant):  #57 (line in Coconut source)
    __slots__ = ()  #57 (line in Coconut source)
    _coconut_is_data = True  #57 (line in Coconut source)
    __match_args__ = ('x', 'y', 'picture')  #57 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #57 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #57 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #57 (line in Coconut source)
    def __eq__(self, other):  #57 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #57 (line in Coconut source)
    def __hash__(self):  #57 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #57 (line in Coconut source)
    if not TYPE_CHECKING:  #57 (line in Coconut source)
        x: float  #57 (line in Coconut source)
        y: float  #57 (line in Coconut source)
        picture: Picture  #57 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #57 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #57 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #57 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #57 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #57 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (x, y, picture,) = _coconut.data_field_getters(3)  #57 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #57 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('x', 'y', 'picture'))  #57 (line in Coconut source)
class Rotate(_coconut_union_Picture, _coconut.NamedTuple("Rotate", [("angle", 'float'), ("picture", 'Picture')]), _coconut.union_variant):  #58 (line in Coconut source)
    __slots__ = ()  #58 (line in Coconut source)
    _coconut_is_data = True  #58 (line in Coconut source)
    __match_args__ = ('angle', 'picture')  #58 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #58 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #58 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #58 (line in Coconut source)
    def __eq__(self, other):  #58 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #58 (line in Coconut source)
    def __hash__(self):  #58 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #58 (line in Coconut source)
    if not TYPE_CHECKING:  #58 (line in Coconut source)
        angle: float  #58 (line in Coconut source)
        picture: Picture  #58 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #58 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #58 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #58 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #58 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #58 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (angle, picture,) = _coconut.data_field_getters(2)  #58 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #58 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('angle', 'picture'))  #58 (line in Coconut source)
class Scale(_coconut_union_Picture, _coconut.NamedTuple("Scale", [("x", 'float'), ("y", 'float'), ("picture", 'Picture')]), _coconut.union_variant):  #59 (line in Coconut source)
    __slots__ = ()  #59 (line in Coconut source)
    _coconut_is_data = True  #59 (line in Coconut source)
    __match_args__ = ('x', 'y', 'picture')  #59 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #59 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #59 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #59 (line in Coconut source)
    def __eq__(self, other):  #59 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #59 (line in Coconut source)
    def __hash__(self):  #59 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #59 (line in Coconut source)
    if not TYPE_CHECKING:  #59 (line in Coconut source)
        x: float  #59 (line in Coconut source)
        y: float  #59 (line in Coconut source)
        picture: Picture  #59 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #59 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #59 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #59 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #59 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #59 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (x, y, picture,) = _coconut.data_field_getters(3)  #59 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #59 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('x', 'y', 'picture'))  #59 (line in Coconut source)
class Pictures(_coconut_union_Picture, _coconut.NamedTuple("Pictures", [("pictures", '_coconut.typing.Sequence[Picture]')]), _coconut.union_variant):  #60 (line in Coconut source)
    __slots__ = ()  #60 (line in Coconut source)
    _coconut_is_data = True  #60 (line in Coconut source)
    __match_args__ = ('pictures',)  #60 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #60 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #60 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #60 (line in Coconut source)
    def __eq__(self, other):  #60 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #60 (line in Coconut source)
    def __hash__(self):  #60 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #60 (line in Coconut source)
    if not TYPE_CHECKING:  #60 (line in Coconut source)
        pictures: _coconut.typing.Sequence[Picture]  #60 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #60 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #60 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #60 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #60 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #60 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (pictures,) = _coconut.data_field_getters(1)  #60 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #60 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('pictures',))  #60 (line in Coconut source)
if TYPE_CHECKING:  #35 (line in Coconut source)
    Picture: _coconut.typing.TypeAlias = Blank | Polygon | Line | Circle | ThickCircle | Arc | ThickArc | Text | Bitmap | BitmapSection | Colored | Translate | Rotate | Scale | Pictures  #35 (line in Coconut source)
else:  #35 (line in Coconut source)
    _coconut_union_Picture.__union_variants__ = (Blank, Polygon, Line, Circle, ThickCircle, Arc, ThickArc, Text, Bitmap, BitmapSection, Colored, Translate, Rotate, Scale, Pictures)  #35 (line in Coconut source)
    _coconut_union_Picture.__union__ = _coconut_union_Picture  #35 (line in Coconut source)
    Picture = _coconut_union_Picture  #35 (line in Coconut source)

blank: Picture = Blank()  #74 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #74 (line in Coconut source)


def polygon(path: Path) -> Picture:  #77 (line in Coconut source)
    """
    polygon :: Path -> Picture
    -- filled
    """  #81 (line in Coconut source)
    return Polygon(path)  #82 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(polygon)  #77 (line in Coconut source)


def line(path: Path) -> Picture:  #85 (line in Coconut source)
    """
    line :: Path -> Picture
    """  #88 (line in Coconut source)
    return Line(path)  #89 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(line)  #85 (line in Coconut source)


def circle(radius: float) -> Picture:  #92 (line in Coconut source)
    """
    circle :: Float -> Picture
    """  #95 (line in Coconut source)
    return Circle(radius)  #96 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(circle)  #92 (line in Coconut source)


def thickCircle(radius: float, thickness: float) -> Picture:  #99 (line in Coconut source)
    """
    thickCircle :: Float -> Float -> Picture
    """  #102 (line in Coconut source)
    return ThickCircle(radius, thickness)  #103 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(thickCircle)  #99 (line in Coconut source)


def arc(start: float, end: float, radius: float) -> Picture:  #106 (line in Coconut source)
    """
    arc :: Float -> Float -> Float -> Picture
    -- counter-clockwise between two angles in degrees, also if it passes 0,
    --  where Haskell's has the other part of the circle
    """  #111 (line in Coconut source)
    return Arc(start, end, radius)  #112 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(arc)  #106 (line in Coconut source)


def thickArc(start: float, end: float, radius: float, thickness: float) -> Picture:  #115 (line in Coconut source)
    """
    thickArc :: Float -> Float -> Float -> Float -> Picture
    """  #118 (line in Coconut source)
    return ThickArc(start, end, radius, thickness)  #119 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(thickArc)  #115 (line in Coconut source)


def text(s: str) -> Picture:  #122 (line in Coconut source)
    """
    text :: String -> Picture
    -- in a font made of lines, which has ASCII's characters
    """  #126 (line in Coconut source)
    return Text(s)  #127 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(text)  #122 (line in Coconut source)


def bitmap(data_: BitmapData) -> Picture:  #130 (line in Coconut source)
    """
    bitmap :: BitmapData -> Picture
    -- with its middle at the origin
    """  #134 (line in Coconut source)
    return Bitmap(data_)  #135 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bitmap)  #130 (line in Coconut source)


def bitmapSection(section: Rectangle, data_: BitmapData) -> Picture:  #138 (line in Coconut source)
    """
    bitmapSection :: Rectangle -> BitmapData -> Picture
    """  #141 (line in Coconut source)
    return BitmapSection(section, data_)  #142 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bitmapSection)  #138 (line in Coconut source)


def color(c: Color, picture: Picture) -> Picture:  #145 (line in Coconut source)
    """
    color :: Color -> Picture -> Picture
    -- parts that have a color already keep theirs
    """  #149 (line in Coconut source)
    return Colored(c, picture)  #150 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(color)  #145 (line in Coconut source)


def translate(x: float, y: float, picture: Picture) -> Picture:  #153 (line in Coconut source)
    """
    translate :: Float -> Float -> Picture -> Picture
    """  #156 (line in Coconut source)
    return Translate(x, y, picture)  #157 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(translate)  #153 (line in Coconut source)


def rotate(angle: float, picture: Picture) -> Picture:  #160 (line in Coconut source)
    """
    rotate :: Float -> Picture -> Picture
    -- clockwise, in degrees
    """  #164 (line in Coconut source)
    return Rotate(angle, picture)  #165 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(rotate)  #160 (line in Coconut source)


def scale(x: float, y: float, picture: Picture) -> Picture:  #168 (line in Coconut source)
    """
    scale :: Float -> Float -> Picture -> Picture
    """  #171 (line in Coconut source)
    return Scale(x, y, picture)  #172 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(scale)  #168 (line in Coconut source)


def pictures(xs: _coconut.typing.Iterable[Picture]) -> Picture:  #175 (line in Coconut source)
    """
    pictures :: [Picture] -> Picture
    """  #178 (line in Coconut source)
    return Pictures(list(xs))  #179 (line in Coconut source)


# Other shapes:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pictures)  #175 (line in Coconut source)


def lineLoop(path: Path) -> Picture:  #185 (line in Coconut source)
    """
    lineLoop :: Path -> Picture
    -- a line that goes back to its start
    """  #189 (line in Coconut source)
    return Line([*path, *path[:1]])  #190 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lineLoop)  #185 (line in Coconut source)


def circleSolid(radius: float) -> Picture:  #193 (line in Coconut source)
    """
    circleSolid :: Float -> Picture
    """  #196 (line in Coconut source)
    return ThickCircle(radius / 2, radius)  #197 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(circleSolid)  #193 (line in Coconut source)


def arcSolid(start: float, end: float, radius: float) -> Picture:  #200 (line in Coconut source)
    """
    arcSolid :: Float -> Float -> Float -> Picture
    -- like a slice of a pie
    """  #204 (line in Coconut source)
    return ThickArc(start, end, radius / 2, radius)  #205 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(arcSolid)  #200 (line in Coconut source)


def sectorWire(start: float, end: float, radius: float) -> Picture:  #208 (line in Coconut source)
    """
    sectorWire :: Float -> Float -> Float -> Picture
    -- the outline of a slice
    """  #212 (line in Coconut source)
    _coconut_where_r_0 = abs(radius)  #214 (line in Coconut source)

    def _coconut_where_spoke_0(angle: float) -> Picture:  #216 (line in Coconut source)
        return Line([  #217 (line in Coconut source)
                (0, 0),  #219 (line in Coconut source)
                (_coconut_where_r_0 * _math.cos(degToRad(angle)), _coconut_where_r_0 * _math.sin(degToRad(angle)))])  #220 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_where_spoke_0, None, lambda: {"float": lambda: float, "Picture": lambda: Picture})  #216 (line in Coconut source)


    return Pictures([Arc(start, end, _coconut_where_r_0), _coconut_where_spoke_0(start), _coconut_where_spoke_0(end)])  #213 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(sectorWire)  #208 (line in Coconut source)


def rectanglePath(width: float, height: float) -> Path:  #225 (line in Coconut source)
    """
    rectanglePath :: Float -> Float -> Path
    -- with its middle at the origin
    """  #229 (line in Coconut source)
    _coconut_where_x_0, _coconut_where_y_0 = width / 2, height / 2  #231 (line in Coconut source)


    return [(-_coconut_where_x_0, -_coconut_where_y_0), (-_coconut_where_x_0, _coconut_where_y_0), (_coconut_where_x_0, _coconut_where_y_0), (_coconut_where_x_0, -_coconut_where_y_0)]  #230 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(rectanglePath)  #225 (line in Coconut source)


@_coconut_tco  #234 (line in Coconut source)
def rectangleWire(width: float, height: float) -> Picture:  #234 (line in Coconut source)
    """
    rectangleWire :: Float -> Float -> Picture
    """  #237 (line in Coconut source)
    return _coconut_tail_call_of(lineLoop)(rectanglePath(width, height))  #238 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(rectangleWire)  #234 (line in Coconut source)


def rectangleSolid(width: float, height: float) -> Picture:  #241 (line in Coconut source)
    """
    rectangleSolid :: Float -> Float -> Picture
    """  #244 (line in Coconut source)
    return Polygon(rectanglePath(width, height))  #245 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(rectangleSolid)  #241 (line in Coconut source)


def rectangleUpperPath(width: float, height: float) -> Path:  #248 (line in Coconut source)
    """
    rectangleUpperPath :: Float -> Float -> Path
    -- with the middle of its lower side at the origin
    """  #252 (line in Coconut source)
    _coconut_where_x_1 = width / 2  #254 (line in Coconut source)


    return [(-_coconut_where_x_1, 0), (-_coconut_where_x_1, height), (_coconut_where_x_1, height), (_coconut_where_x_1, 0)]  #253 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(rectangleUpperPath)  #248 (line in Coconut source)


@_coconut_tco  #257 (line in Coconut source)
def rectangleUpperWire(width: float, height: float) -> Picture:  #257 (line in Coconut source)
    """
    rectangleUpperWire :: Float -> Float -> Picture
    """  #260 (line in Coconut source)
    return _coconut_tail_call_of(lineLoop)(rectangleUpperPath(width, height))  #261 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(rectangleUpperWire)  #257 (line in Coconut source)


def rectangleUpperSolid(width: float, height: float) -> Picture:  #264 (line in Coconut source)
    """
    rectangleUpperSolid :: Float -> Float -> Picture
    """  #267 (line in Coconut source)
    return Polygon(rectangleUpperPath(width, height))  #268 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(rectangleUpperSolid)  #264 (line in Coconut source)


def bitmapOfByteString(  #271 (line in Coconut source)
    width: int,  #272 (line in Coconut source)
    height: int,  #273 (line in Coconut source)
    form: BitmapFormat,  #274 (line in Coconut source)
    data_: bytes,  #275 (line in Coconut source)
    cache: bool=True  #276 (line in Coconut source)
    ) -> Picture:  #277 (line in Coconut source)
    """
    bitmapOfByteString :: Int -> Int -> BitmapFormat -> ByteString -> Bool -> Picture
    """  #280 (line in Coconut source)
    return Bitmap(bitmapDataOfByteString(width, height, form, data_, cache))  #281 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bitmapOfByteString)  #271 (line in Coconut source)


@_coconut_tco  #284 (line in Coconut source)
def loadBMP(path: str) -> IO[Picture]:  #284 (line in Coconut source)
    """
    loadBMP :: FilePath -> IO Picture
    """  #287 (line in Coconut source)
    return _coconut_tail_call_of(loadBMPData(path).__fmap__)(bitmap)  #288 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(loadBMP)  #284 (line in Coconut source)


__all__ = [  #291 (line in Coconut source)
    "Picture",  #292 (line in Coconut source)
    "Blank",  #293 (line in Coconut source)
    "Polygon",  #294 (line in Coconut source)
    "Line",  #295 (line in Coconut source)
    "Circle",  #296 (line in Coconut source)
    "ThickCircle",  #297 (line in Coconut source)
    "Arc",  #298 (line in Coconut source)
    "ThickArc",  #299 (line in Coconut source)
    "Text",  #300 (line in Coconut source)
    "Bitmap",  #301 (line in Coconut source)
    "BitmapSection",  #302 (line in Coconut source)
    "Colored",  #303 (line in Coconut source)
    "Translate",  #304 (line in Coconut source)
    "Rotate",  #305 (line in Coconut source)
    "Scale",  #306 (line in Coconut source)
    "Pictures",  #307 (line in Coconut source)
    "Point",  #308 (line in Coconut source)
    "Vector",  #309 (line in Coconut source)
    "Path",  #310 (line in Coconut source)
    "blank",  #311 (line in Coconut source)
    "polygon",  #312 (line in Coconut source)
    "line",  #313 (line in Coconut source)
    "circle",  #314 (line in Coconut source)
    "thickCircle",  #315 (line in Coconut source)
    "arc",  #316 (line in Coconut source)
    "thickArc",  #317 (line in Coconut source)
    "text",  #318 (line in Coconut source)
    "bitmap",  #319 (line in Coconut source)
    "bitmapSection",  #320 (line in Coconut source)
    "color",  #321 (line in Coconut source)
    "translate",  #322 (line in Coconut source)
    "rotate",  #323 (line in Coconut source)
    "scale",  #324 (line in Coconut source)
    "pictures",  #325 (line in Coconut source)
    "lineLoop",  #326 (line in Coconut source)
    "circleSolid",  #327 (line in Coconut source)
    "arcSolid",  #328 (line in Coconut source)
    "sectorWire",  #329 (line in Coconut source)
    "rectanglePath",  #330 (line in Coconut source)
    "rectangleWire",  #331 (line in Coconut source)
    "rectangleSolid",  #332 (line in Coconut source)
    "rectangleUpperPath",  #333 (line in Coconut source)
    "rectangleUpperWire",  #334 (line in Coconut source)
    "rectangleUpperSolid",  #335 (line in Coconut source)
    "BitmapData",  #336 (line in Coconut source)
    "BitmapFormat",  #337 (line in Coconut source)
    "RowOrder",  #338 (line in Coconut source)
    "TopToBottom",  #339 (line in Coconut source)
    "BottomToTop",  #340 (line in Coconut source)
    "PixelFormat",  #341 (line in Coconut source)
    "PxRGBA",  #342 (line in Coconut source)
    "PxABGR",  #343 (line in Coconut source)
    "Rectangle",  #344 (line in Coconut source)
    "rectAtOrigin",  #345 (line in Coconut source)
    "bitmapDataOfByteString",  #346 (line in Coconut source)
    "bitmapOfByteString",  #347 (line in Coconut source)
    "loadBMP"]  #348 (line in Coconut source)
