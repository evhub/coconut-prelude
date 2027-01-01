#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xf4d0118e

# Compiled with Coconut version 3.4.0-post_dev141
# This file was compiled from ../../../prelude-source/Graphics/Text/TrueType.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Graphics.Text.TrueType (the FontyFruity package): the outlines of letters, from
the files of TrueType fonts.

    match unIO(loadFontFile("DejaVuSans.ttf")):
        case Right(font):
            contours = getStringCurveAtPoint(96, (0, 0), [(font, PointSize(12), "Hello")])

Each letter is a list of contours, and each contour is a list of points: one
that it goes through, one that it bends towards, one that it goes through, and
so on, until it's back at the first one. y goes down, as it does in images.

Nothing in a font is read until it's needed, since most of it never is. Fonts
whose outlines are cubic curves (which are most files that end in .otf) aren't
TrueType fonts, and are errors.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev141', '39', True)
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



import os  #18 (line in Coconut source)
import re  #19 (line in Coconut source)
if TYPE_CHECKING:  #20 (line in Coconut source)
    import typing as T  #20 (line in Coconut source)
else:  #20 (line in Coconut source)
    try:  #20 (line in Coconut source)
        T = _coconut.typing  #20 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #20 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #20 (line in Coconut source)
from functools import cached_property as _cached_property  #21 (line in Coconut source)
from struct import calcsize  #22 (line in Coconut source)
from struct import error as StructError  #22 (line in Coconut source)
from struct import unpack_from  #22 (line in Coconut source)

from prelude.base.deriving import deriving  #24 (line in Coconut source)
from prelude.base.deriving import Ord  #24 (line in Coconut source)
from prelude.base.deriving import Read  #24 (line in Coconut source)
from prelude.base.io import IO  #25 (line in Coconut source)
from prelude.base.types import Either  #26 (line in Coconut source)
from prelude.base.types import Just  #26 (line in Coconut source)
from prelude.base.types import Left  #26 (line in Coconut source)
from prelude.base.types import Maybe  #26 (line in Coconut source)
from prelude.base.types import nothing  #26 (line in Coconut source)
from prelude.base.types import Right  #26 (line in Coconut source)

if TYPE_CHECKING:  #28 (line in Coconut source)
    Dpi = _coconut.TypeAliasType("Dpi", 'int')  # type: _coconut.typing.TypeAlias  #28 (line in Coconut source)
else:  #28 (line in Coconut source)
    Dpi = _coconut_type_alias('Dpi', 'int', _coconut.globals())  #28 (line in Coconut source)


if TYPE_CHECKING:  #30 (line in Coconut source)
    Contour = _coconut.TypeAliasType("Contour", 'T.List[(_coconut.typing.Tuple[float, float])]')  # type: _coconut.typing.TypeAlias  #30 (line in Coconut source)
else:  #30 (line in Coconut source)
    Contour = _coconut_type_alias('Contour', 'T.List[(_coconut.typing.Tuple[float, float])]', _coconut.globals())  #30 (line in Coconut source)



@deriving(Ord, Read)  #33 (line in Coconut source)
class PointSize(_coconut.NamedTuple("PointSize", [("getPointSize", 'float')])):  #34 (line in Coconut source)
    """newtype PointSize = PointSize {getPointSize :: Float}"""  #35 (line in Coconut source)


    __slots__ = ()  #34 (line in Coconut source)
    _coconut_is_data = True  #34 (line in Coconut source)
    __match_args__ = ('getPointSize',)  #34 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #34 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #34 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #34 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #34 (line in Coconut source)
    def __eq__(self, other):  #34 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #34 (line in Coconut source)
    def __hash__(self):  #34 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #34 (line in Coconut source)
    if not TYPE_CHECKING:  #34 (line in Coconut source)
        getPointSize: float  #34 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #34 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #34 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #34 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #34 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #34 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getPointSize,) = _coconut.data_field_getters(1)  #34 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #34 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getPointSize',))  #34 (line in Coconut source)

@deriving(Ord, Read)  #38 (line in Coconut source)
class FontStyle(_coconut.NamedTuple("FontStyle", [("fontStyleBold", 'bool'), ("fontStyleItalic", 'bool')])):  #39 (line in Coconut source)
    """data FontStyle = FontStyle {_fontStyleBold, _fontStyleItalic :: !Bool}"""  #40 (line in Coconut source)


    __slots__ = ()  #39 (line in Coconut source)
    _coconut_is_data = True  #39 (line in Coconut source)
    __match_args__ = ('fontStyleBold', 'fontStyleItalic')  #39 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #39 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #39 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #39 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #39 (line in Coconut source)
    def __eq__(self, other):  #39 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #39 (line in Coconut source)
    def __hash__(self):  #39 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #39 (line in Coconut source)
    if not TYPE_CHECKING:  #39 (line in Coconut source)
        fontStyleBold: bool  #39 (line in Coconut source)
        fontStyleItalic: bool  #39 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #39 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #39 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #39 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #39 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #39 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (fontStyleBold, fontStyleItalic,) = _coconut.data_field_getters(2)  #39 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #39 (line in Coconut source)
    def __new__(cls, fontStyleBold: bool=False, fontStyleItalic: bool=False):  #39 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (fontStyleBold, fontStyleItalic))  #39 (line in Coconut source)
    if not TYPE_CHECKING:  #39 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1]}  #39 (line in Coconut source)
        _field_defaults = {"fontStyleBold": __new__.__defaults__[0], "fontStyleItalic": __new__.__defaults__[1]}  #39 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('fontStyleBold', 'fontStyleItalic'))  #39 (line in Coconut source)

class CompositeScaling(_coconut.NamedTuple("CompositeScaling", [("a", 'float'), ("b", 'float'), ("c", 'float'), ("d", 'float')])):  #43 (line in Coconut source)
    """
    data CompositeScaling = CompositeScaling {_a, _b, _c, _d :: !Int16}
    -- how a part of a letter is scaled: x is a * x + c * y, and y is
    --  b * x + d * y (as floats, rather than Haskell's 16384ths)
    """  #48 (line in Coconut source)


    __slots__ = ()  #43 (line in Coconut source)
    _coconut_is_data = True  #43 (line in Coconut source)
    __match_args__ = ('a', 'b', 'c', 'd')  #43 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #43 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #43 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #43 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #43 (line in Coconut source)
    def __eq__(self, other):  #43 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #43 (line in Coconut source)
    def __hash__(self):  #43 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #43 (line in Coconut source)
    if not TYPE_CHECKING:  #43 (line in Coconut source)
        a: float  #43 (line in Coconut source)
        b: float  #43 (line in Coconut source)
        c: float  #43 (line in Coconut source)
        d: float  #43 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #43 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #43 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #43 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #43 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #43 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (a, b, c, d,) = _coconut.data_field_getters(4)  #43 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #43 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('a', 'b', 'c', 'd'))  #43 (line in Coconut source)

class RawGlyph(_coconut.NamedTuple("RawGlyph", [("rawGlyphCompositionScale", '_coconut.typing.Sequence[CompositeScaling]'), ("rawGlyphIndex", 'int'), ("rawGlyphContour", 'T.List[Contour]')])):  #51 (line in Coconut source)
    """
    data RawGlyph = RawGlyph
        { _rawGlyphCompositionScale :: ![CompositeScaling]
        , _rawGlyphIndex :: !Int
        , _rawGlyphContour :: ![Vector (Int16, Int16)]
        }
    -- a part of a letter, before it's scaled. y goes up
    """  #63 (line in Coconut source)


    __slots__ = ()  #51 (line in Coconut source)
    _coconut_is_data = True  #51 (line in Coconut source)
    __match_args__ = ('rawGlyphCompositionScale', 'rawGlyphIndex', 'rawGlyphContour')  #51 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #51 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #51 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #51 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #51 (line in Coconut source)
    def __eq__(self, other):  #51 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #51 (line in Coconut source)
    def __hash__(self):  #51 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #51 (line in Coconut source)
    if not TYPE_CHECKING:  #51 (line in Coconut source)
        rawGlyphCompositionScale: _coconut.typing.Sequence[CompositeScaling]  #51 (line in Coconut source)
        rawGlyphIndex: int  #51 (line in Coconut source)
        rawGlyphContour: T.List[Contour]  #51 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #51 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #51 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #51 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #51 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #51 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (rawGlyphCompositionScale, rawGlyphIndex, rawGlyphContour,) = _coconut.data_field_getters(3)  #51 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #51 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('rawGlyphCompositionScale', 'rawGlyphIndex', 'rawGlyphContour'))  #51 (line in Coconut source)

class BoundingBox(_coconut.NamedTuple("BoundingBox", [("xMin", 'float'), ("yMin", 'float'), ("xMax", 'float'), ("yMax", 'float'), ("baselineHeight", 'float')])):  #66 (line in Coconut source)
    """
    data BoundingBox = BoundingBox {_xMin, _yMin, _xMax, _yMax, _baselineHeight :: !Float}
    -- of some text, relative to where its baseline starts. y goes up
    """  #76 (line in Coconut source)


    __slots__ = ()  #66 (line in Coconut source)
    _coconut_is_data = True  #66 (line in Coconut source)
    __match_args__ = ('xMin', 'yMin', 'xMax', 'yMax', 'baselineHeight')  #66 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #66 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #66 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #66 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #66 (line in Coconut source)
    def __eq__(self, other):  #66 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #66 (line in Coconut source)
    def __hash__(self):  #66 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #66 (line in Coconut source)
    if not TYPE_CHECKING:  #66 (line in Coconut source)
        xMin: float  #66 (line in Coconut source)
        yMin: float  #66 (line in Coconut source)
        xMax: float  #66 (line in Coconut source)
        yMax: float  #66 (line in Coconut source)
        baselineHeight: float  #66 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #66 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #66 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #66 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #66 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #66 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (xMin, yMin, xMax, yMax, baselineHeight,) = _coconut.data_field_getters(5)  #66 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #66 (line in Coconut source)
    def __new__(cls,  #66 (line in Coconut source)
        xMin: float,  #67 (line in Coconut source)
        yMin: float,  #68 (line in Coconut source)
        xMax: float,  #69 (line in Coconut source)
        yMax: float,  #70 (line in Coconut source)
        baselineHeight: float=0.0):  #71 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (xMin, yMin, xMax, yMax, baselineHeight))  #66 (line in Coconut source)
    if not TYPE_CHECKING:  #66 (line in Coconut source)
        _coconut_data_defaults = {4: __new__.__defaults__[0]}  #66 (line in Coconut source)
        _field_defaults = {"baselineHeight": __new__.__defaults__[0]}  #66 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('xMin', 'yMin', 'xMax', 'yMax', 'baselineHeight'))  #66 (line in Coconut source)

@deriving(Ord, Read)  #79 (line in Coconut source)
class FontDescriptor(_coconut.NamedTuple("FontDescriptor", [("descriptorFamilyName", 'str'), ("descriptorStyle", 'FontStyle')])):  #80 (line in Coconut source)
    """data FontDescriptor = FontDescriptor {_descriptorFamilyName :: !Text, _descriptorStyle :: !FontStyle}"""  #81 (line in Coconut source)


    __slots__ = ()  #80 (line in Coconut source)
    _coconut_is_data = True  #80 (line in Coconut source)
    __match_args__ = ('descriptorFamilyName', 'descriptorStyle')  #80 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #80 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #80 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #80 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #80 (line in Coconut source)
    def __eq__(self, other):  #80 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #80 (line in Coconut source)
    def __hash__(self):  #80 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #80 (line in Coconut source)
    if not TYPE_CHECKING:  #80 (line in Coconut source)
        descriptorFamilyName: str  #80 (line in Coconut source)
        descriptorStyle: FontStyle  #80 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #80 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #80 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #80 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #80 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #80 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (descriptorFamilyName, descriptorStyle,) = _coconut.data_field_getters(2)  #80 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #80 (line in Coconut source)
    def __new__(cls, descriptorFamilyName: str, descriptorStyle: FontStyle=FontStyle()):  #80 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (descriptorFamilyName, descriptorStyle))  #80 (line in Coconut source)
    if not TYPE_CHECKING:  #80 (line in Coconut source)
        _coconut_data_defaults = {1: __new__.__defaults__[0]}  #80 (line in Coconut source)
        _field_defaults = {"descriptorStyle": __new__.__defaults__[0]}  #80 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('descriptorFamilyName', 'descriptorStyle'))  #80 (line in Coconut source)

class FontCache(_coconut.NamedTuple("FontCache", [("fonts", 'T.Mapping[FontDescriptor, str]')])):  #84 (line in Coconut source)
    """
    newtype FontCache = FontCache (Map FontDescriptor FilePath)
    -- where fonts are
    """  #88 (line in Coconut source)


    __slots__ = ()  #84 (line in Coconut source)
    _coconut_is_data = True  #84 (line in Coconut source)
    __match_args__ = ('fonts',)  #84 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #84 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #84 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #84 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #84 (line in Coconut source)
    def __eq__(self, other):  #84 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #84 (line in Coconut source)
    def __hash__(self):  #84 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #84 (line in Coconut source)
    if not TYPE_CHECKING:  #84 (line in Coconut source)
        fonts: T.Mapping[FontDescriptor, str]  #84 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #84 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #84 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #84 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #84 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #84 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (fonts,) = _coconut.data_field_getters(1)  #84 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #84 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('fonts',))  #84 (line in Coconut source)

class FontError(ValueError):  #91 (line in Coconut source)
    """What decodeFont turns into a Left."""  #92 (line in Coconut source)


class _Glyph(_coconut.NamedTuple("_Glyph", [("box", '_coconut.typing.Sequence[float]'), ("content", 'T.Any')])):  #95 (line in Coconut source)
    """What's drawn is contours, or a list of (the index of another glyph, its scaling, and its offset)."""  #96 (line in Coconut source)


    __slots__ = ()  #95 (line in Coconut source)
    _coconut_is_data = True  #95 (line in Coconut source)
    __match_args__ = ('box', 'content')  #95 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #95 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #95 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #95 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #95 (line in Coconut source)
    def __eq__(self, other):  #95 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #95 (line in Coconut source)
    def __hash__(self):  #95 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #95 (line in Coconut source)
    if not TYPE_CHECKING:  #95 (line in Coconut source)
        box: _coconut.typing.Sequence[float]  #95 (line in Coconut source)
        content: T.Any  #95 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #95 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #95 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #95 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #95 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #95 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (box, content,) = _coconut.data_field_getters(2)  #95 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #95 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('box', 'content'))  #95 (line in Coconut source)

_EMPTY = _Glyph((0, 0, 0, 0), ([], []))  #99 (line in Coconut source)


class Font():  #102 (line in Coconut source)
    """
    data Font
    -- the tables that are in a font's file
    """  #106 (line in Coconut source)

    def __init__(self, tables: T.Mapping[bytes, bytes]) -> None:  #108 (line in Coconut source)
        self._tables = tables  # NOQA (initialization)  #109 (line in Coconut source)


    def __repr__(self) -> str:  #111 (line in Coconut source)
        return f"<Font {self._family!r}>"  #111 (line in Coconut source)


    def _table(self, name: str) -> bytes:  #113 (line in Coconut source)
        if name.encode() not in self._tables:  #114 (line in Coconut source)
            raise FontError(f"Table not found {name}")  #115 (line in Coconut source)
        return self._tables[name.encode()]  #116 (line in Coconut source)


    @_cached_property  #118 (line in Coconut source)
    @_coconut_lazy_annotated_method  #119 (line in Coconut source)
    def _head(self) -> (_coconut.typing.Tuple[int, int, int]):  #119 (line in Coconut source)
        """The units in an em, the style, and how the places of glyphs are written."""  #120 (line in Coconut source)
        head = self._table("head")  #121 (line in Coconut source)
        return (  #122 (line in Coconut source)
            *unpack_from(">H", head, 18),  #123 (line in Coconut source)
            *unpack_from(">H", head, 44),  #124 (line in Coconut source)
            *unpack_from(">h", head, 50))  #125 (line in Coconut source)


    @_cached_property  #128 (line in Coconut source)
    @_coconut_lazy_annotated_method  #129 (line in Coconut source)
    def _count(self) -> int:  #129 (line in Coconut source)
        return unpack_from(">H", self._table("maxp"), 4)[0]  #129 (line in Coconut source)


    @_cached_property  #131 (line in Coconut source)
    @_coconut_tco  #132 (line in Coconut source)
    @_coconut_lazy_annotated_method  #132 (line in Coconut source)
    def _places(self) -> _coconut.typing.Sequence[int]:  #132 (line in Coconut source)
        """Where each glyph starts, and where the last one ends."""  #133 (line in Coconut source)
        loca, size = self._table("loca"), self._count + 1  #134 (line in Coconut source)
        if self._head[2] == 0:  #137 (line in Coconut source)
            return [x * 2 for x in unpack_from(f">{size}H", loca)]  #136 (line in Coconut source)
        return _coconut_tail_call_of(unpack_from)(f">{size}I", loca)  #138 (line in Coconut source)


    @_cached_property  #141 (line in Coconut source)
    @_coconut_lazy_annotated_method  #142 (line in Coconut source)
    def _metrics(self) -> T.List[(_coconut.typing.Tuple[int, int])]:  #142 (line in Coconut source)
        """How far to move after each glyph, and how far from its start its outline is."""  #143 (line in Coconut source)
        long_count, = unpack_from(">H", self._table("hhea"), 34)  #144 (line in Coconut source)
        hmtx, short_count = self._table("hmtx"), max(0, self._count - long_count)  #145 (line in Coconut source)
        both = unpack_from(">" + "Hh" * long_count, hmtx)  #146 (line in Coconut source)
        # (some fonts leave out the last few)
        shorts = unpack_from(  #148 (line in Coconut source)
            f">{min(short_count, (len(hmtx) - 4 * long_count) // 2)}h",  #149 (line in Coconut source)
            hmtx,  #150 (line in Coconut source)
            4 * long_count)  #151 (line in Coconut source)
        return list(zip(both[::2], both[1::2])) + [  #153 (line in Coconut source)
            (both[-2], bearing) for bearing in shorts]  #154 (line in Coconut source)


    @_cached_property  #157 (line in Coconut source)
    @_coconut_lazy_annotated_method  #158 (line in Coconut source)
    def _height(self) -> (_coconut.typing.Tuple[int, int]):  #158 (line in Coconut source)
        """How far letters go above the baseline, and below it."""  #159 (line in Coconut source)
        ascent, descent = unpack_from(">hh", self._table("hhea"), 4)  #160 (line in Coconut source)
        return (ascent, abs(descent))  #161 (line in Coconut source)


    @_cached_property  #163 (line in Coconut source)
    @_coconut_tco  #164 (line in Coconut source)
    @_coconut_lazy_annotated_method  #164 (line in Coconut source)
    def _characters(self) -> _coconut.typing.Callable[[int], int]:  #164 (line in Coconut source)
        return _coconut_tail_call_of(_character_map)(self._table("cmap"))  #164 (line in Coconut source)


    @_cached_property  #166 (line in Coconut source)
    @_coconut_tco  #167 (line in Coconut source)
    @_coconut_lazy_annotated_method  #167 (line in Coconut source)
    def _family(self) -> str:  #167 (line in Coconut source)
        return _coconut_tail_call_of(_family_name)(self._tables.get(b"name", b""))  #167 (line in Coconut source)


    def _index(self, char: str) -> int:  #169 (line in Coconut source)
        """Which glyph is a character's: 0 if there isn't one."""  #170 (line in Coconut source)
        index = self._characters(ord(char))  #171 (line in Coconut source)
        return index if index < self._count else 0  #172 (line in Coconut source)


    def _advance(self, index: int) -> (_coconut.typing.Tuple[int, int]):  #174 (line in Coconut source)
        return (self._metrics[index]  #175 (line in Coconut source)
            if index < len(self._metrics)  #176 (line in Coconut source)
            else (self._metrics[-1][0], int(self._glyph(index).box[0])))  #177 (line in Coconut source)


    @_cached_property  #180 (line in Coconut source)
    @_coconut_tco  #181 (line in Coconut source)
    @_coconut_lazy_annotated_method  #181 (line in Coconut source)
    def _glyph(self) -> _coconut.typing.Callable[[int], _Glyph]:  #181 (line in Coconut source)
        return _coconut_tail_call_of(memoize())(lambda index: _read_glyph(self, index))  #181 (line in Coconut source)


    # Reading tables:



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #181 (line in Coconut source)

@_coconut_tco  #187 (line in Coconut source)
def _read_tables(raw: bytes) -> T.Mapping[bytes, bytes]:  #187 (line in Coconut source)
    """The tables in a file, or in the first font of a file with several."""  #188 (line in Coconut source)
    start = unpack_from(">I", raw, 12)[0] if raw[:4] == b"ttcf" else 0  #189 (line in Coconut source)
    if raw[start:start + 4] == b"OTTO":  #190 (line in Coconut source)
        raise FontError("The font has cubic outlines, which aren't supported")  #191 (line in Coconut source)
    if raw[start:start + 4] not in (b"\0\1\0\0", b"true"):  #192 (line in Coconut source)
        raise FontError("Not a TrueType font")  #193 (line in Coconut source)
    entries = [  #194 (line in Coconut source)
        unpack_from(">4sIII", raw, start + 12 + 16 * i)  #195 (line in Coconut source)
        for i in range(unpack_from(">H", raw, start + 4)[0])]  #196 (line in Coconut source)
    return _coconut_tail_call_of(frozendict)(  #198 (line in Coconut source)
        {name: raw[offset:offset + size] for name, _, offset, size in entries})  #199 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_read_tables)  #187 (line in Coconut source)


if TYPE_CHECKING:  #203 (line in Coconut source)
    def _character_map(cmap: bytes) -> _coconut.typing.Callable[[int], int]:  #203 (line in Coconut source)
        """From a character's code to the number of its glyph."""  #203 (line in Coconut source)

        records = {  #207 (line in Coconut source)
            unpack_from(">HHI", cmap, 4 + 8 * i)  #208 (line in Coconut source)
            for i in range(unpack_from(">H", cmap, 2)[0])}  #209 (line in Coconut source)
        # (the ones for all of Unicode first, then those for its first 65536 characters, and then the old ones)
        ranked = sorted(records, key=lambda record: (  #212 (line in Coconut source)
            {(3, 10): 0, (0, 4): 1, (0, 6): 1, (3, 1): 2, (0, 3): 2}.get(  #213 (line in Coconut source)
                record[:2], 4 if record[0] == 1 else 3)))  #214 (line in Coconut source)
        found = [  #217 (line in Coconut source)
            _coded(platform, encoding, table)  #218 (line in Coconut source)
            for platform, encoding, offset in ranked  #219 (line in Coconut source)
            for table in [_subtable(cmap[offset:]),]  #220 (line in Coconut source)
            if table is not None]  #221 (line in Coconut source)
        return lambda code: next(filter(ident, (table(code) for table in found)), 0)  #223 (line in Coconut source)


else:  #203 (line in Coconut source)
    @_coconut_match_params('0 cmap', {"cmap": 'bytes', "return": '_coconut.typing.Callable[[int], int]'})  #203 (line in Coconut source)
    def _character_map(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #203 (line in Coconut source)
        """From a character's code to the number of its glyph."""  #203 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #203 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #203 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #203 (line in Coconut source)
        if not _coconut_match_check_0:  #206 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("cmap" in _coconut_match_kwargs)):  #206 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("cmap")  #206 (line in Coconut source)
                _coconut_match_set_name_cmap = _coconut_match_temp_0  #206 (line in Coconut source)
                if not _coconut_match_kwargs:  #206 (line in Coconut source)
                    _coconut_match_check_0 = True  #206 (line in Coconut source)
            if _coconut_match_check_0:  #206 (line in Coconut source)
                cmap = _coconut_match_set_name_cmap  #206 (line in Coconut source)

                records = {  #207 (line in Coconut source)
                    unpack_from(">HHI", cmap, 4 + 8 * i)  #208 (line in Coconut source)
                    for i in range(unpack_from(">H", cmap, 2)[0])}  #209 (line in Coconut source)

                ranked = sorted(records, key=lambda record: (  #212 (line in Coconut source)
                    {(3, 10): 0, (0, 4): 1, (0, 6): 1, (3, 1): 2, (0, 3): 2}.get(  #213 (line in Coconut source)
                        record[:2], 4 if record[0] == 1 else 3)))  #214 (line in Coconut source)
                found = [  #217 (line in Coconut source)
                    _coded(platform, encoding, table)  #218 (line in Coconut source)
                    for platform, encoding, offset in ranked  #219 (line in Coconut source)
                    for table in [_subtable(cmap[offset:]),]  #220 (line in Coconut source)
                    if table is not None]  #221 (line in Coconut source)
                return lambda code: next(filter(ident, (table(code) for table in found)), 0)  #223 (line in Coconut source)



        if _coconut_match_check_0 is False:  #203 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _character_map', _coconut_match_args, _coconut_match_kwargs)  #203 (line in Coconut source)




if TYPE_CHECKING:  #226 (line in Coconut source)
    def _coded(platform: int, encoding: int, table: _coconut.typing.Callable[[int], int]) -> _coconut.typing.Callable[[int], int]:  #226 (line in Coconut source)
        """A table of the characters of an encoding, as one of Unicode's."""  #226 (line in Coconut source)

        if platform == 1:  #229 (line in Coconut source)
            @_coconut_tco  #230 (line in Coconut source)
            def look(code: int) -> int:  #230 (line in Coconut source)
                old = chr(code).encode("mac-roman", "ignore")  #231 (line in Coconut source)
                if old:  #232 (line in Coconut source)
                    return _coconut_tail_call_of(table)(old[0])  #232 (line in Coconut source)
                return 0  #232 (line in Coconut source)

            if not TYPE_CHECKING: _coconut_lazy_annotate_def(look, None, lambda: {"int": lambda: int})  #230 (line in Coconut source)


            return look  #234 (line in Coconut source)
        # (symbols are at the end of a private part of Unicode)
        if platform == 3 and encoding == 0:  #236 (line in Coconut source)
            return lambda code: table(code) or (  #236 (line in Coconut source)
                table(0xF000 + code) if code < 256 else 0)  #237 (line in Coconut source)
        return table  #239 (line in Coconut source)


else:  #226 (line in Coconut source)
    @_coconut_match_params('2 platform, encoding, table', {"platform": 'int', "encoding": 'int', "table": '_coconut.typing.Callable[[int], int]', "return": '_coconut.typing.Callable[[int], int]'})  #226 (line in Coconut source)
    def _coded(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #226 (line in Coconut source)
        """A table of the characters of an encoding, as one of Unicode's."""  #226 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #226 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #226 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #226 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #226 (line in Coconut source)
        if not _coconut_match_check_1:  #229 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #229 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("table" in _coconut_match_kwargs)):  #229 (line in Coconut source)
                if _coconut_match_args[0] == 1:  #229 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("table")  #229 (line in Coconut source)
                    _coconut_match_set_name_table = _coconut_match_temp_1  #229 (line in Coconut source)
                    if not _coconut_match_kwargs:  #229 (line in Coconut source)
                        _coconut_match_check_1 = True  #229 (line in Coconut source)
            if _coconut_match_check_1:  #229 (line in Coconut source)
                table = _coconut_match_set_name_table  #229 (line in Coconut source)

                @_coconut_tco  #230 (line in Coconut source)
                def look(code: int) -> int:  #230 (line in Coconut source)
                    old = chr(code).encode("mac-roman", "ignore")  #231 (line in Coconut source)
                    if old:  #232 (line in Coconut source)
                        return _coconut_tail_call_of(table)(old[0])  #232 (line in Coconut source)
                    return 0  #232 (line in Coconut source)

                if not TYPE_CHECKING: _coconut_lazy_annotate_def(look, None, lambda: {"int": lambda: int})  #230 (line in Coconut source)


                return look  #234 (line in Coconut source)


        if not _coconut_match_check_1:  #236 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #236 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("table" in _coconut_match_kwargs)):  #236 (line in Coconut source)
                if (_coconut_match_args[0] == 3) and (_coconut_match_args[1] == 0):  #236 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("table")  #236 (line in Coconut source)
                    _coconut_match_set_name_table = _coconut_match_temp_2  #236 (line in Coconut source)
                    if not _coconut_match_kwargs:  #236 (line in Coconut source)
                        _coconut_match_check_1 = True  #236 (line in Coconut source)
            if _coconut_match_check_1:  #236 (line in Coconut source)
                table = _coconut_match_set_name_table  #236 (line in Coconut source)

                return lambda code: table(code) or (  #236 (line in Coconut source)
                    table(0xF000 + code) if code < 256 else 0)  #237 (line in Coconut source)

        if not _coconut_match_check_1:  #239 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #239 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("table" in _coconut_match_kwargs)):  #239 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("table")  #239 (line in Coconut source)
                _coconut_match_set_name_table = _coconut_match_temp_3  #239 (line in Coconut source)
                if not _coconut_match_kwargs:  #239 (line in Coconut source)
                    _coconut_match_check_1 = True  #239 (line in Coconut source)
            if _coconut_match_check_1:  #239 (line in Coconut source)
                table = _coconut_match_set_name_table  #239 (line in Coconut source)

                return table  #239 (line in Coconut source)



        if _coconut_match_check_1 is False:  #226 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _coded', _coconut_match_args, _coconut_match_kwargs)  #226 (line in Coconut source)




if TYPE_CHECKING:  #242 (line in Coconut source)
    @_coconut_tco  #242 (line in Coconut source)
    def _subtable(table: bytes) -> _coconut.typing.Union[(_coconut.typing.Callable[[int], int]), None]:  #242 (line in Coconut source)
        """One of the tables of characters, if it's in a format that's known."""  #242 (line in Coconut source)

        if table[:2] == b"\0\0":  #245 (line in Coconut source)
            return lambda code: table[6 + code] if code < 256 else 0  #245 (line in Coconut source)
        if table[:2] == b"\0\4":  #246 (line in Coconut source)
            return _segments(table)  #246 (line in Coconut source)
        if table[:2] == b"\0\6":  #247 (line in Coconut source)
            _coconut_case_first_0, size = unpack_from(">HH", table, 6)  #248 (line in Coconut source)
            glyphs = unpack_from(f">{size}H", table, 10)  #249 (line in Coconut source)
            return lambda code: glyphs[code - _coconut_case_first_0] if _coconut_case_first_0 <= code < _coconut_case_first_0 + size else 0  #250 (line in Coconut source)
        if table[:2] == b"\0\x0c":  #251 (line in Coconut source)
            groups = [  #252 (line in Coconut source)
                unpack_from(">III", table, 16 + 12 * i)  #253 (line in Coconut source)
                for i in range(unpack_from(">I", table, 12)[0])]  #254 (line in Coconut source)
            return lambda code: next((  #256 (line in Coconut source)
                    glyph + code - first  #258 (line in Coconut source)
                    for first, end, glyph in groups  #259 (line in Coconut source)
                    if first <= code <= end),  #260 (line in Coconut source)
                0)  #262 (line in Coconut source)
        return None  #264 (line in Coconut source)


else:  #242 (line in Coconut source)
    @_coconut_tco  #242 (line in Coconut source)
    @_coconut_match_params('0 table', {"table": 'bytes', "return": '_coconut.typing.Union[(_coconut.typing.Callable[[int], int]), None]'})  #242 (line in Coconut source)
    def _subtable(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #242 (line in Coconut source)
        """One of the tables of characters, if it's in a format that's known."""  #242 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #242 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #242 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #242 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #242 (line in Coconut source)
        if not _coconut_match_check_2:  #245 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #245 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("table" in _coconut_match_kwargs)):  #245 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("table")  #245 (line in Coconut source)
                _coconut_match_set_name_table = _coconut_match_temp_4  #245 (line in Coconut source)
                if not _coconut_match_kwargs:  #245 (line in Coconut source)
                    _coconut_match_check_2 = True  #245 (line in Coconut source)
            if _coconut_match_check_2:  #245 (line in Coconut source)
                table = _coconut_match_set_name_table  #245 (line in Coconut source)
                if table[:2] == b"\0\0":  #245 (line in Coconut source)

                    return lambda code: table[6 + code] if code < 256 else 0  #245 (line in Coconut source)
                else:  #245 (line in Coconut source)
                    _coconut_match_check_2 = False  #245 (line in Coconut source)

        if not _coconut_match_check_2:  #246 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #246 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("table" in _coconut_match_kwargs)):  #246 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("table")  #246 (line in Coconut source)
                _coconut_match_set_name_table = _coconut_match_temp_5  #246 (line in Coconut source)
                if not _coconut_match_kwargs:  #246 (line in Coconut source)
                    _coconut_match_check_2 = True  #246 (line in Coconut source)
            if _coconut_match_check_2:  #246 (line in Coconut source)
                table = _coconut_match_set_name_table  #246 (line in Coconut source)
                if table[:2] == b"\0\4":  #246 (line in Coconut source)

                    return _coconut_tail_call_of(_segments)(table)  #246 (line in Coconut source)
                else:  #246 (line in Coconut source)
                    _coconut_match_check_2 = False  #246 (line in Coconut source)

        if not _coconut_match_check_2:  #247 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #247 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("table" in _coconut_match_kwargs)):  #247 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("table")  #247 (line in Coconut source)
                _coconut_match_set_name_table = _coconut_match_temp_6  #247 (line in Coconut source)
                if not _coconut_match_kwargs:  #247 (line in Coconut source)
                    _coconut_match_check_2 = True  #247 (line in Coconut source)
            if _coconut_match_check_2:  #247 (line in Coconut source)
                table = _coconut_match_set_name_table  #247 (line in Coconut source)
                if table[:2] == b"\0\6":  #247 (line in Coconut source)

                    first, size = unpack_from(">HH", table, 6)  #248 (line in Coconut source)
                    glyphs = unpack_from(f">{size}H", table, 10)  #249 (line in Coconut source)
                    return lambda code: glyphs[code - first] if first <= code < first + size else 0  #250 (line in Coconut source)
                else:  #247 (line in Coconut source)
                    _coconut_match_check_2 = False  #247 (line in Coconut source)

        if not _coconut_match_check_2:  #251 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #251 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("table" in _coconut_match_kwargs)):  #251 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("table")  #251 (line in Coconut source)
                _coconut_match_set_name_table = _coconut_match_temp_7  #251 (line in Coconut source)
                if not _coconut_match_kwargs:  #251 (line in Coconut source)
                    _coconut_match_check_2 = True  #251 (line in Coconut source)
            if _coconut_match_check_2:  #251 (line in Coconut source)
                table = _coconut_match_set_name_table  #251 (line in Coconut source)
                if table[:2] == b"\0\x0c":  #251 (line in Coconut source)

                    groups = [  #252 (line in Coconut source)
                        unpack_from(">III", table, 16 + 12 * i)  #253 (line in Coconut source)
                        for i in range(unpack_from(">I", table, 12)[0])]  #254 (line in Coconut source)
                    return lambda code: next((  #256 (line in Coconut source)
                            glyph + code - first  #258 (line in Coconut source)
                            for first, end, glyph in groups  #259 (line in Coconut source)
                            if first <= code <= end),  #260 (line in Coconut source)
                        0)  #262 (line in Coconut source)
                else:  #251 (line in Coconut source)
                    _coconut_match_check_2 = False  #251 (line in Coconut source)

        if not _coconut_match_check_2:  #264 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #264 (line in Coconut source)
            if _coconut_match_args_len == 1:  #264 (line in Coconut source)
                if not _coconut_match_kwargs:  #264 (line in Coconut source)
                    _coconut_match_check_2 = True  #264 (line in Coconut source)
            if _coconut_match_check_2:  #264 (line in Coconut source)

                return None  #264 (line in Coconut source)



        if _coconut_match_check_2 is False:  #242 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _subtable', _coconut_match_args, _coconut_match_kwargs)  #242 (line in Coconut source)




def _segments(table: bytes) -> _coconut.typing.Callable[[int], int]:  #267 (line in Coconut source)
    """Format 4: runs of characters."""  #268 (line in Coconut source)
    size, = unpack_from(">H", table, 6)  #269 (line in Coconut source)
    ends = unpack_from(f">{size // 2}H", table, 14)  #270 (line in Coconut source)
    starts, deltas, offsets = (  #271 (line in Coconut source)
        unpack_from(f">{size // 2}H", table, 16 + size * i) for i in (1, 2, 3))  #272 (line in Coconut source)

    def look(code: int) -> int:  #275 (line in Coconut source)
        found = next((i for i, end in enumerate(ends) if code <= end), None)  #276 (line in Coconut source)
        if found is None or starts[found] > code:  #277 (line in Coconut source)
            return 0  #278 (line in Coconut source)
        elif offsets[found] == 0:  #279 (line in Coconut source)
            return (code + deltas[found]) % 65536  #280 (line in Coconut source)
        # (offsets are from where they are themselves)
        place = 16 + size * 3 + 2 * found + offsets[found] + 2 * (code - starts[found])  #282 (line in Coconut source)
        glyph, = unpack_from(">H", table, place)  #283 (line in Coconut source)
        return (glyph + deltas[found]) % 65536 if glyph else 0  #284 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(look, None, lambda: {"int": lambda: int})  #275 (line in Coconut source)


    return look  #286 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_segments)  #267 (line in Coconut source)


def _family_name(table: bytes) -> str:  #289 (line in Coconut source)
    """The name that a font's family has in the first of FontyFruity's places that's there."""  #290 (line in Coconut source)
    if not table:  #291 (line in Coconut source)
        return ""  #292 (line in Coconut source)
    amount, strings = unpack_from(">HH", table, 2)  #293 (line in Coconut source)
    records = [unpack_from(">HHHHHH", table, 6 + 12 * i) for i in range(amount)]  #294 (line in Coconut source)
    # (for Windows, English is chosen over other languages)
    named = {  #296 (line in Coconut source)
        (platform, encoding): (  #297 (line in Coconut source)
            table[strings + offset:strings + offset + size], platform)  #298 (line in Coconut source)
        for platform,  #300 (line in Coconut source)
        encoding,  #301 (line in Coconut source)
        language,  #302 (line in Coconut source)
        name,  #303 (line in Coconut source)
        size,  #304 (line in Coconut source)
        offset in sorted(records, key=lambda record: record[2] == 0x409)  #305 (line in Coconut source)
        if name == 1}  #306 (line in Coconut source)
    order = [(0, 3), (0, 4), (3, 1), (3, 10), (1, 0), (3, 0)]  #308 (line in Coconut source)
    return next((  #309 (line in Coconut source)
            text.decode("mac-roman" if platform == 1 else "utf-16-be", "replace")  #311 (line in Coconut source)
            for text, platform in (named[key] for key in order if key in named)),  #312 (line in Coconut source)
        "")  #314 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_family_name)  #289 (line in Coconut source)


def _read_glyph(font: Font, index: int) -> _Glyph:  #318 (line in Coconut source)
    start, end = font._places[index:index + 2]  #319 (line in Coconut source)
    if end <= start:  #320 (line in Coconut source)
        return _EMPTY  #321 (line in Coconut source)
    raw = font._table("glyf")[start:end]  #322 (line in Coconut source)
    amount, *box = unpack_from(">hhhhh", raw)  #323 (line in Coconut source)
    return _Glyph(  #324 (line in Coconut source)
        box, (_simple(raw, amount), []) if amount >= 0 else ([], (list)(_parts(raw, 10))))  #325 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_read_glyph)  #318 (line in Coconut source)


def _simple(raw: bytes, amount: int) -> T.List[Contour]:  #329 (line in Coconut source)
    """The contours of a glyph that isn't made of others."""  #330 (line in Coconut source)
    if amount == 0:  #331 (line in Coconut source)
        return []  #332 (line in Coconut source)
    ends = unpack_from(f">{amount}H", raw, 10)  #333 (line in Coconut source)
    after = 12 + 2 * amount + unpack_from(">H", raw, 10 + 2 * amount)[0]  #334 (line in Coconut source)
    total = ends[-1] + 1  #335 (line in Coconut source)
    flags, xs_at = _flags(raw, total, after)  #336 (line in Coconut source)
    xs, ys_at = _coordinates(raw, flags, xs_at, 0x02, 0x10)  #337 (line in Coconut source)
    ys, _ = _coordinates(raw, flags, ys_at, 0x04, 0x20)  #338 (line in Coconut source)
    points = [(flag & 1 == 1, x, y) for flag, x, y in zip(flags, xs, ys)]  #339 (line in Coconut source)
    return [  #340 (line in Coconut source)
        _flat(points[first:end])  #341 (line in Coconut source)
        for first, end in zip([0, *(end + 1 for end in ends)], (end + 1 for end in ends))  #342 (line in Coconut source)
        if first < end]  #343 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_simple)  #329 (line in Coconut source)


def _flags(raw: bytes, total: int, at: int) -> (_coconut.typing.Tuple[_coconut.typing.Sequence[int], int]):  #347 (line in Coconut source)
    """The flags of each point, some of which are repeated, and where they end."""  #348 (line in Coconut source)

    def step(state: (_coconut.typing.Tuple[int, int])) -> (_coconut.typing.Tuple[int, int]):  #350 (line in Coconut source)
        here, done = state  #351 (line in Coconut source)
        return (  #352 (line in Coconut source)
            (here + 2, done + raw[here + 1] + 1)  #353 (line in Coconut source)
            if raw[here] & 8  #354 (line in Coconut source)
            else (here + 1, done + 1))  #355 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(step, None, lambda: {"_coconut": lambda: _coconut, "int": lambda: int})  #350 (line in Coconut source)


    steps: T.List[(_coconut.typing.Tuple[int, int])] = (  #358 (line in Coconut source)
        (list)(  #361 (line in Coconut source)
        (takewhile)(lambda state: state[1] < total,  #360 (line in Coconut source)
        iterate(step, (at, 0)))))  #359 (line in Coconut source)
    place, _ = steps[-1]  #363 (line in Coconut source)
    runs = [(raw[here], raw[here + 1] + 1 if raw[here] & 8 else 1) for here, _ in steps]  #364 (line in Coconut source)
    return (  #365 (line in Coconut source)
        [flag for flag, times in runs for _ in range(times)][:total],  #366 (line in Coconut source)
        place + (2 if raw[place] & 8 else 1))  #367 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_flags)  #347 (line in Coconut source)


def _coordinates(  #371 (line in Coconut source)
    raw: bytes,  #372 (line in Coconut source)
    flags: _coconut.typing.Sequence[int],  #373 (line in Coconut source)
    at: int,  #374 (line in Coconut source)
    short: int,  #375 (line in Coconut source)
    same: int) -> (  #376 (line in Coconut source)
    _coconut.typing.Tuple[_coconut.typing.Sequence[int], int]):  #377 (line in Coconut source)
    """The xs or ys of points, each of which is written as a difference from the last, and where they end."""  #378 (line in Coconut source)
    sizes = [1 if flag & short else 0 if flag & same else 2 for flag in flags]  #379 (line in Coconut source)
    places = (list)(scan((_coconut.operator.add), sizes, at))  #380 (line in Coconut source)
    moves = (  #381 (line in Coconut source)
        (raw[place] if flag & same else -raw[place]) if size == 1 else unpack_from(  #382 (line in Coconut source)
            ">h", raw, place  #383 (line in Coconut source)
        )[0] if size else 0  #384 (line in Coconut source)
        for flag, size, place in zip(flags, sizes, places))  #385 (line in Coconut source)
    return (list(scan((_coconut.operator.add), moves)), places[-1])  #387 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coordinates)  #371 (line in Coconut source)


def _parts(raw: bytes, at: int) -> _coconut.typing.Iterable[(_coconut.typing.Tuple[int, CompositeScaling, bool, int, int])]:  #390 (line in Coconut source)
    """The glyphs that one is made of: which they are, how to scale them, whether their arguments are offsets, and those."""  #391 (line in Coconut source)
    flags, index = unpack_from(">HH", raw, at)  #392 (line in Coconut source)
    form = ">hh" if flags & 1 else ">bb"  #393 (line in Coconut source)
    first, second = unpack_from(form, raw, at + 4)  #394 (line in Coconut source)
    scale_at = at + 4 + calcsize(form)  #395 (line in Coconut source)
    amount = 1 if flags & 0x08 else 2 if flags & 0x40 else 4 if flags & 0x80 else 0  #396 (line in Coconut source)
    scales = [x / 0x4000 for x in unpack_from(f">{amount}h", raw, scale_at)]  #397 (line in Coconut source)
    part = (index, _scaling(scales), flags & 2 == 2, first, second)  #398 (line in Coconut source)
    return _coconut_chain(_coconut_lazy_list(_coconut_func() for _coconut_func in (lambda: [part,], lambda: (_parts(raw, scale_at + 2 * amount) if flags & 0x20 else []))))  #399 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parts)  #390 (line in Coconut source)


if TYPE_CHECKING:  #402 (line in Coconut source)
    def _scaling(scales: _coconut.typing.Sequence[float]) -> CompositeScaling:  #402 (line in Coconut source)

        _coconut.must_not_be_text(_coconut.matched_text((scales,)))  #404 (line in Coconut source)
        if _coconut.isinstance(scales, _coconut.abc.Sequence) and not _coconut.isinstance(scales, (_coconut.str, _coconut.bytes)) and _coconut.len(scales) == 0:  #404 (line in Coconut source)
            return CompositeScaling(1, 0, 0, 1)  #404 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((scales,)))  #405 (line in Coconut source)
        if _coconut.isinstance(scales, _coconut.abc.Sequence) and not _coconut.isinstance(scales, (_coconut.str, _coconut.bytes)) and _coconut.len(scales) == 1:  #405 (line in Coconut source)
            _coconut_case_x_0 = scales[0]  # pyright: ignore[reportGeneralTypeIssues]  #405 (line in Coconut source)
            return CompositeScaling(_coconut_case_x_0, 0, 0, _coconut_case_x_0)  #405 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((scales,)))  #406 (line in Coconut source)
        if _coconut.isinstance(scales, _coconut.abc.Sequence) and not _coconut.isinstance(scales, (_coconut.str, _coconut.bytes)) and _coconut.len(scales) == 2:  #406 (line in Coconut source)
            _coconut_case_x_1 = scales[0]  # pyright: ignore[reportGeneralTypeIssues]  #406 (line in Coconut source)
            y = scales[1]  # pyright: ignore[reportGeneralTypeIssues]  #406 (line in Coconut source)
            return CompositeScaling(_coconut_case_x_1, 0, 0, y)  #406 (line in Coconut source)
        return CompositeScaling(*scales)  #407 (line in Coconut source)


else:  #402 (line in Coconut source)
    @_coconut_match_params('0 scales', {"scales": '_coconut.typing.Sequence[float]', "return": 'CompositeScaling'})  #402 (line in Coconut source)
    def _scaling(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #402 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #402 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #402 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #402 (line in Coconut source)
        if not _coconut_match_check_3:  #404 (line in Coconut source)
            if not TYPE_CHECKING:  #404 (line in Coconut source)
                _coconut_case_fact_0 = (_coconut.len(_coconut_match_args[0]) if (_coconut.isinstance(_coconut_match_args[0], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[0], _coconut.list) or _coconut.isinstance(_coconut_match_args[0], _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_args[0], "ndim", 1) != 0)) else -1) if _coconut_match_args_len == 1 else -1  #404 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 == 0:  #404 (line in Coconut source)
                if _coconut_match_args_len == 1:  #404 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_args[0]  #404 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_8, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_8, _coconut.list) or _coconut.isinstance(_coconut_match_temp_8, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_8, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_8) == 0):  #404 (line in Coconut source)
                        if not _coconut_match_kwargs:  #404 (line in Coconut source)
                            _coconut_match_check_3 = True  #404 (line in Coconut source)
                if _coconut_match_check_3:  #404 (line in Coconut source)
                    if _coconut_match_check_3 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_8, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_8, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_8, _coconut.str_like_types)):  #404 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case([])\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #404 (line in Coconut source)

                    return CompositeScaling(1, 0, 0, 1)  #404 (line in Coconut source)

        if not _coconut_match_check_3:  #405 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 == 1:  #405 (line in Coconut source)
                if _coconut_match_args_len == 1:  #405 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_args[0]  #405 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_9, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_9, _coconut.list) or _coconut.isinstance(_coconut_match_temp_9, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_9, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_9) == 1):  #405 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_9[0]  #405 (line in Coconut source)
                        if not _coconut_match_kwargs:  #405 (line in Coconut source)
                            _coconut_match_check_3 = True  #405 (line in Coconut source)
                if _coconut_match_check_3:  #405 (line in Coconut source)
                    x = _coconut_match_set_name_x  #405 (line in Coconut source)
                    if _coconut_match_check_3 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_9, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_9, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_9, _coconut.str_like_types)):  #405 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case([x])\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #405 (line in Coconut source)

                    return CompositeScaling(x, 0, 0, x)  #405 (line in Coconut source)

        if not _coconut_match_check_3:  #406 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #406 (line in Coconut source)
                if _coconut_match_args_len == 1:  #406 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_args[0]  #406 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_10, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_10, _coconut.list) or _coconut.isinstance(_coconut_match_temp_10, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_10, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_10) == 2):  #406 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_10[0]  #406 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_10[1]  #406 (line in Coconut source)
                        if not _coconut_match_kwargs:  #406 (line in Coconut source)
                            _coconut_match_check_3 = True  #406 (line in Coconut source)
                if _coconut_match_check_3:  #406 (line in Coconut source)
                    x = _coconut_match_set_name_x  #406 (line in Coconut source)
                    y = _coconut_match_set_name_y  #406 (line in Coconut source)
                    if _coconut_match_check_3 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_10, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_10, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_10, _coconut.str_like_types)):  #406 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case([x, y])\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #406 (line in Coconut source)

                    return CompositeScaling(x, 0, 0, y)  #406 (line in Coconut source)

        if not _coconut_match_check_3:  #407 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("scales" in _coconut_match_kwargs)):  #407 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("scales")  #407 (line in Coconut source)
                _coconut_match_set_name_scales = _coconut_match_temp_11  #407 (line in Coconut source)
                if not _coconut_match_kwargs:  #407 (line in Coconut source)
                    _coconut_match_check_3 = True  #407 (line in Coconut source)
            if _coconut_match_check_3:  #407 (line in Coconut source)
                scales = _coconut_match_set_name_scales  #407 (line in Coconut source)

                return CompositeScaling(*scales)  #407 (line in Coconut source)



        if _coconut_match_check_3 is False:  #402 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _scaling', _coconut_match_args, _coconut_match_kwargs)  #402 (line in Coconut source)




def _flat(points: _coconut.typing.Sequence[(_coconut.typing.Tuple[bool, int, int])]) -> Contour:  #410 (line in Coconut source)
    """
    A contour whose points are on it and beside it by turns, from one with flags:
    there's a point in the middle of any two that are next to each other and the same.
    """  #414 (line in Coconut source)
    middle = lambda one, other: ((one[1] + other[1]) / 2, (one[2] + other[2]) / 2)  #415 (line in Coconut source)
    pairs = zip(points, [*points[1:], points[0]])  #416 (line in Coconut source)
    filled = [  #417 (line in Coconut source)
        place  #418 (line in Coconut source)
        for one, other in pairs  #419 (line in Coconut source)
        for place in ([one[1:], middle(one, other)] if one[0] == other[0] else [one[1:],])]  #420 (line in Coconut source)
    turned = filled if points[0][0] else [filled[-1], *filled[:-1]]  #422 (line in Coconut source)
    return [*turned, turned[0]]  #423 (line in Coconut source)


# Fonts:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_flat)  #410 (line in Coconut source)


@_coconut_tco  #429 (line in Coconut source)
def decodeFont(raw: bytes) -> Either[str, Font]:  #429 (line in Coconut source)
    """
    decodeFont :: ByteString -> Either String Font
    """  #432 (line in Coconut source)
    try:  #433 (line in Coconut source)
        font = Font(_read_tables(raw))  #434 (line in Coconut source)
        # (so that a font that's missing anything is an error here)
        _ = (  #436 (line in Coconut source)
            font._head,  #437 (line in Coconut source)
            font._places,  #438 (line in Coconut source)
            font._metrics,  #439 (line in Coconut source)
            font._characters,  #440 (line in Coconut source)
            font._table("glyf"))  #441 (line in Coconut source)
    except FontError as err:  #443 (line in Coconut source)
        return _coconut_tail_call_of(Left)(str(err))  #444 (line in Coconut source)
    except (StructError, IndexError) as err:  #445 (line in Coconut source)
        return _coconut_tail_call_of(Left)(f"The font is damaged: {err}")  #446 (line in Coconut source)
    return _coconut_tail_call_of(Right)(font)  #447 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(decodeFont)  #429 (line in Coconut source)


@_coconut_tco  #450 (line in Coconut source)
def loadFontFile(path: str) -> IO[Either[str, Font]]:  #450 (line in Coconut source)
    """
    loadFontFile :: FilePath -> IO (Either String Font)
    """  #453 (line in Coconut source)

    def load() -> Either[str, Font]:  #455 (line in Coconut source)
        with open(path, "rb") as file:  #456 (line in Coconut source)
            return decodeFont(file.read())  #457 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(load, None, lambda: {"Either": lambda: Either, "str": lambda: str, "Font": lambda: Font})  #455 (line in Coconut source)


    return _coconut_tail_call_of(IO)(load)  #459 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(loadFontFile)  #450 (line in Coconut source)


def unitsPerEm(font: Font) -> int:  #462 (line in Coconut source)
    """
    unitsPerEm :: Font -> Word16
    -- how many units, which a RawGlyph's points are in, there are in the
    --  size of the font
    """  #467 (line in Coconut source)
    return font._head[0]  #468 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unitsPerEm)  #462 (line in Coconut source)


def isPlaceholder(font: Font, char: str) -> bool:  #471 (line in Coconut source)
    """
    isPlaceholder :: Font -> Char -> Bool
    -- whether the font doesn't have a character
    """  #475 (line in Coconut source)
    return font._index(char) == 0  #476 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isPlaceholder)  #471 (line in Coconut source)


def pointInPixelAtDpi(size: PointSize, dpi: Dpi) -> float:  #479 (line in Coconut source)
    """
    pointInPixelAtDpi :: PointSize -> Dpi -> Float
    -- a size in pixels
    """  #483 (line in Coconut source)
    return size.getPointSize * dpi / 72  #484 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pointInPixelAtDpi)  #479 (line in Coconut source)


@_coconut_tco  #487 (line in Coconut source)
def pixelSizeInPointAtDpi(pixels: float, dpi: Dpi) -> PointSize:  #487 (line in Coconut source)
    """
    pixelSizeInPointAtDpi :: Float -> Dpi -> PointSize
    """  #490 (line in Coconut source)
    return _coconut_tail_call_of(PointSize)(pixels * 72 / dpi)  #491 (line in Coconut source)


# Letters:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pixelSizeInPointAtDpi)  #487 (line in Coconut source)


def getCharacterGlyphsAndMetrics(font: Font, char: str) -> (_coconut.typing.Tuple[float, T.List[RawGlyph]]):  #497 (line in Coconut source)
    """
    getCharacterGlyphsAndMetrics :: Font -> Char -> (Float, Vector RawGlyph)
    -- how far to move after a letter, and its parts
    """  #501 (line in Coconut source)
    index = font._index(char)  #502 (line in Coconut source)
    return (float(font._advance(index)[0]), _raw(font, index, ()))  #503 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getCharacterGlyphsAndMetrics)  #497 (line in Coconut source)


def _raw(  #506 (line in Coconut source)
    font: Font,  #507 (line in Coconut source)
    index: int,  #508 (line in Coconut source)
    scales: T.Tuple[CompositeScaling, ...]  #509 (line in Coconut source)
    ) -> T.List[RawGlyph]:  #510 (line in Coconut source)
    contours, parts = font._glyph(index).content  #511 (line in Coconut source)
    simple = [RawGlyph(scales, index, contours),] if contours else []  #512 (line in Coconut source)
    return simple + [  #513 (line in Coconut source)
        raw for part, scale, *_ in parts for raw in _raw(font, part, (*scales, scale))]  #514 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_raw)  #506 (line in Coconut source)


def _contours(font: Font, index: int) -> T.List[Contour]:  #518 (line in Coconut source)
    """The contours of a glyph, in the font's units, with its parts where they belong."""  #519 (line in Coconut source)
    contours, parts = font._glyph(index).content  #520 (line in Coconut source)
    return reduce(lambda done, part: done + _placed(font, done, part), parts, contours)  #521 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_contours)  #518 (line in Coconut source)


def _placed(  #524 (line in Coconut source)
    font: Font,  #525 (line in Coconut source)
    before: T.List[Contour],  #526 (line in Coconut source)
    part: (_coconut.typing.Tuple[int, CompositeScaling, bool, int, int])  #527 (line in Coconut source)
    ) -> T.List[Contour]:  #528 (line in Coconut source)
    """
    A part of a glyph, which is moved by an offset, or so that one of its
    points is where one of the points before it is.
    """  #532 (line in Coconut source)
    index, scale, is_offset, first, second = part  #533 (line in Coconut source)
    a, b, c, d = scale  #534 (line in Coconut source)
    scaled = [  #535 (line in Coconut source)
        [(a * x + c * y, b * x + d * y) for x, y in contour]  #536 (line in Coconut source)
        for contour in _contours(font, index)]  #537 (line in Coconut source)
    (x1, y1), (x0, y0) = (  #539 (line in Coconut source)
        ((first, second), (0, 0))  #540 (line in Coconut source)
        if is_offset  #541 (line in Coconut source)
        else (((list)(flatten(before)))[first], ((list)(flatten(scaled)))[second]))  #542 (line in Coconut source)
    return [[(x + x1 - x0, y + y1 - y0) for x, y in contour] for contour in scaled]  #544 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_placed)  #524 (line in Coconut source)


def getStringCurveAtPoint(  #547 (line in Coconut source)
    dpi: Dpi,  #548 (line in Coconut source)
    start: (_coconut.typing.Tuple[float, float]),  #549 (line in Coconut source)
    texts: _coconut.typing.Sequence[(_coconut.typing.Tuple[Font, PointSize, str])]  #550 (line in Coconut source)
    ) -> T.List[T.List[Contour]]:  #551 (line in Coconut source)
    """
    getStringCurveAtPoint
        :: Dpi -> (Float, Float) -> [(Font, PointSize, String)] -> [[Vector (Float, Float)]]
    -- the contours of each letter of some texts, one after another, in
    --  pixels, with the start of the baseline at a point
    """  #557 (line in Coconut source)
    letters = [  #558 (line in Coconut source)
        (font, pointInPixelAtDpi(size, dpi) / unitsPerEm(font), font._index(char))  #559 (line in Coconut source)
        for font, size, text in texts for char in text]  #560 (line in Coconut source)
    xs = scan(  #562 (line in Coconut source)
        (_coconut.operator.add),  #563 (line in Coconut source)
        (font._advance(index)[0] * scale for font, scale, index in letters),  #564 (line in Coconut source)
        start[0])  #565 (line in Coconut source)
    return [  #567 (line in Coconut source)
        _letter(font, scale, index, x, start[1])  #568 (line in Coconut source)
        for (font, scale, index), x in zip(letters, xs)]  #569 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getStringCurveAtPoint)  #547 (line in Coconut source)


def _letter(font: Font, scale: float, index: int, x: float, y: float) -> T.List[Contour]:  #573 (line in Coconut source)
    # (an outline is moved so that its left is where the metrics say, which nearly always is where it was)
    shift = font._advance(index)[1] - font._glyph(index).box[0]  #575 (line in Coconut source)
    return [  #576 (line in Coconut source)
        [(x + (px + shift) * scale, y - py * scale) for px, py in contour]  #577 (line in Coconut source)
        for contour in _contours(font, index)]  #578 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_letter)  #573 (line in Coconut source)


def getGlyphForStrings(  #582 (line in Coconut source)
    dpi: Dpi,  #583 (line in Coconut source)
    texts: _coconut.typing.Sequence[(_coconut.typing.Tuple[Font, PointSize, str])]  #584 (line in Coconut source)
    ) -> T.List[T.List[Contour]]:  #585 (line in Coconut source)
    """
    getGlyphForStrings :: Dpi -> [(Font, PointSize, String)] -> [[Vector (Float, Float)]]
    -- the contours of each letter, all of them at the origin
    """  #589 (line in Coconut source)
    return [  #590 (line in Coconut source)
        _letter(  #591 (line in Coconut source)
            font,  #592 (line in Coconut source)
            pointInPixelAtDpi(size, dpi) / unitsPerEm(font),  #593 (line in Coconut source)
            font._index(char),  #594 (line in Coconut source)
            0,  #595 (line in Coconut source)
            0)  #596 (line in Coconut source)
        for font, size, text in texts for char in text]  #598 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getGlyphForStrings)  #582 (line in Coconut source)


def stringBoundingBox(font: Font, dpi: Dpi, size: PointSize, text: str) -> BoundingBox:  #602 (line in Coconut source)
    """
    stringBoundingBox :: Font -> Dpi -> PointSize -> String -> BoundingBox
    -- its xMax is where the next letter would start
    """  #606 (line in Coconut source)
    scale = pointInPixelAtDpi(size, dpi) / unitsPerEm(font)  #607 (line in Coconut source)
    indices = [font._index(char) for char in text]  #608 (line in Coconut source)
    boxes = [font._glyph(index).box for index in indices]  #609 (line in Coconut source)
    return BoundingBox(  #610 (line in Coconut source)
        boxes[0][0] * scale if boxes else 0.0,  #611 (line in Coconut source)
        (min)(0.0, min((box[1] for box in boxes), default=0) * scale),  #612 (line in Coconut source)
        sum((font._advance(index)[0] for index in indices)) * scale,  #613 (line in Coconut source)
        (max)(0.0, max((box[3] for box in boxes), default=0) * scale))  #614 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(stringBoundingBox)  #602 (line in Coconut source)


def fontHeightAtDpi(font: Font, dpi: Dpi, size: PointSize) -> (_coconut.typing.Tuple[float, float]):  #618 (line in Coconut source)
    """
    -- how far any of a font's letters go above the baseline, and below it
    """  #621 (line in Coconut source)
    scale = pointInPixelAtDpi(size, dpi) / unitsPerEm(font)  #622 (line in Coconut source)
    return (font._height[0] * scale, font._height[1] * scale)  #623 (line in Coconut source)


# Finding fonts:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fontHeightAtDpi)  #618 (line in Coconut source)


def _font_folders() -> T.List[str]:  #629 (line in Coconut source)
    """Where fonts usually are, on every system."""  #630 (line in Coconut source)
    conf = "/etc/fonts/fonts.conf"  #631 (line in Coconut source)
    home = os.path.expanduser("~")  #632 (line in Coconut source)
    return [*(  #633 (line in Coconut source)
            _dirs_in(conf)  #635 (line in Coconut source)
            if os.path.isfile(conf)  #636 (line in Coconut source)
            else ["/usr/share/fonts", "/usr/local/share/fonts"]),  #637 (line in Coconut source)
        os.path.join(home, ".fonts"),  #639 (line in Coconut source)
        os.path.join(home, ".local", "share", "fonts"), *(  #640 (line in Coconut source)
            [os.path.join(os.environ["WINDIR"], "Fonts"),]  #642 (line in Coconut source)
            if "WINDIR" in os.environ  #643 (line in Coconut source)
            else []),  #644 (line in Coconut source)
        os.path.join(home, "Library", "Fonts"),  #646 (line in Coconut source)
        "/Library/Fonts",  #647 (line in Coconut source)
        "/System/Library/Fonts"]  #648 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_font_folders)  #629 (line in Coconut source)


def _dirs_in(conf: str) -> T.List[str]:  #652 (line in Coconut source)
    with open(conf, encoding="utf-8") as file:  #653 (line in Coconut source)
        return [  #654 (line in Coconut source)
            os.path.expanduser(folder)  #655 (line in Coconut source)
            for folder in re.findall(r"<dir>([^<]*)</dir>", file.read())]  #656 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_dirs_in)  #652 (line in Coconut source)


def _font_files() -> _coconut.typing.Iterable[str]:  #660 (line in Coconut source)
    return (os.path.join(folder, name)  #661 (line in Coconut source)
        for top in dict.fromkeys(_font_folders())  #662 (line in Coconut source)
        for folder, _, names in os.walk(top)  #663 (line in Coconut source)
        for name in sorted(names)  #664 (line in Coconut source)
        if name.lower().endswith((".ttf", ".ttc")))  #665 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_font_files)  #660 (line in Coconut source)


def _described(path: str) -> _coconut.typing.Union[(_coconut.typing.Tuple[FontDescriptor, str]), None]:  #669 (line in Coconut source)
    """The font that's in a file, if it's one that can be read."""  #670 (line in Coconut source)
    try:  #671 (line in Coconut source)
        with open(path, "rb") as file:  #672 (line in Coconut source)
            tables = _read_tables(file.read())  #673 (line in Coconut source)
        descriptor = _descriptor(Font(tables))  #674 (line in Coconut source)
    except (OSError, FontError, StructError, IndexError):  #675 (line in Coconut source)
        return None  #676 (line in Coconut source)
    return (  #677 (line in Coconut source)
        (descriptor, path)  #678 (line in Coconut source)
        if b"glyf" in tables and descriptor.descriptorFamilyName  #679 (line in Coconut source)
        else None)  #680 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_described)  #669 (line in Coconut source)


def _all_fonts() -> _coconut.typing.Iterable[(_coconut.typing.Tuple[FontDescriptor, str])]:  #684 (line in Coconut source)
    return (font for font in map(_described, _font_files()) if font is not None)  #685 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_all_fonts)  #684 (line in Coconut source)


@_coconut_tco  #688 (line in Coconut source)
def _descriptor(font: Font) -> FontDescriptor:  #688 (line in Coconut source)
    style = font._head[1]  #689 (line in Coconut source)
    return _coconut_tail_call_of(FontDescriptor)(font._family, FontStyle(style & 1 == 1, style & 2 == 2))  #690 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_descriptor)  #688 (line in Coconut source)


@_coconut_tco  #693 (line in Coconut source)
def descriptorOf(font: Font) -> Maybe[FontDescriptor]:  #693 (line in Coconut source)
    """
    descriptorOf :: Font -> Maybe FontDescriptor
    """  #696 (line in Coconut source)
    return _coconut_tail_call_of(Just)(_descriptor(font))  #697 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(descriptorOf)  #693 (line in Coconut source)


emptyFontCache: FontCache = FontCache(frozendict({}))  #700 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #700 (line in Coconut source)
"""
emptyFontCache :: FontCache
"""  #703 (line in Coconut source)


buildCache: IO[FontCache] = IO(lambda: (  #706 (line in Coconut source)
    # (the first of two with the same name is kept)
    FontCache(frozendict(reversed((list)(_all_fonts()))))))  #708 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #706 (line in Coconut source)
"""
buildCache :: IO FontCache
-- all of the fonts that there are, which can take a few seconds
"""  #713 (line in Coconut source)


def enumerateFonts(cache: FontCache) -> T.List[FontDescriptor]:  #716 (line in Coconut source)
    """
    enumerateFonts :: FontCache -> [FontDescriptor]
    """  #719 (line in Coconut source)
    return sorted(cache.fonts)  #720 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(enumerateFonts)  #716 (line in Coconut source)


@_coconut_tco  #723 (line in Coconut source)
def findFontInCache(cache: FontCache, descriptor: FontDescriptor) -> Maybe[str]:  #723 (line in Coconut source)
    """
    findFontInCache :: FontCache -> FontDescriptor -> Maybe FilePath
    """  #726 (line in Coconut source)
    if descriptor in cache.fonts:  #727 (line in Coconut source)
        return _coconut_tail_call_of(Just)(cache.fonts[descriptor])  #727 (line in Coconut source)
    return nothing  #727 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(findFontInCache)  #723 (line in Coconut source)


@_coconut_tco  #730 (line in Coconut source)
def findFontOfFamily(family: str, style: FontStyle=FontStyle()) -> IO[Maybe[str]]:  #730 (line in Coconut source)
    """
    findFontOfFamily :: String -> FontStyle -> IO (Maybe FilePath)
    -- where a font's file is, without looking further than it has to
    """  #734 (line in Coconut source)
    return _coconut_tail_call_of(IO)(  #735 (line in Coconut source)
        lambda: ((next)((  #741 (line in Coconut source)
            Just(path)  #737 (line in Coconut source)
            for descriptor, path in _all_fonts()  #738 (line in Coconut source)
            if descriptor == FontDescriptor(family, style))  #739 (line in Coconut source)
        , nothing)))  #741 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(findFontOfFamily)  #730 (line in Coconut source)


__all__ = [  #745 (line in Coconut source)
    "Contour",  #746 (line in Coconut source)
    "Dpi",  #747 (line in Coconut source)
    "PointSize",  #748 (line in Coconut source)
    "FontStyle",  #749 (line in Coconut source)
    "CompositeScaling",  #750 (line in Coconut source)
    "RawGlyph",  #751 (line in Coconut source)
    "BoundingBox",  #752 (line in Coconut source)
    "FontDescriptor",  #753 (line in Coconut source)
    "FontCache",  #754 (line in Coconut source)
    "FontError",  #755 (line in Coconut source)
    "Font",  #756 (line in Coconut source)
    "decodeFont",  #757 (line in Coconut source)
    "loadFontFile",  #758 (line in Coconut source)
    "unitsPerEm",  #759 (line in Coconut source)
    "isPlaceholder",  #760 (line in Coconut source)
    "pointInPixelAtDpi",  #761 (line in Coconut source)
    "pixelSizeInPointAtDpi",  #762 (line in Coconut source)
    "getCharacterGlyphsAndMetrics",  #763 (line in Coconut source)
    "getStringCurveAtPoint",  #764 (line in Coconut source)
    "getGlyphForStrings",  #765 (line in Coconut source)
    "stringBoundingBox",  #766 (line in Coconut source)
    "fontHeightAtDpi",  #767 (line in Coconut source)
    "descriptorOf",  #768 (line in Coconut source)
    "emptyFontCache",  #769 (line in Coconut source)
    "buildCache",  #770 (line in Coconut source)
    "enumerateFonts",  #771 (line in Coconut source)
    "findFontInCache",  #772 (line in Coconut source)
    "findFontOfFamily"]  #773 (line in Coconut source)
