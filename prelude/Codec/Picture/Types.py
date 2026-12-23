#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xeaa5c788

# Compiled with Coconut version 3.4.0-post_dev35
# This file was compiled from ../../../prelude-source/Codec/Picture/Types.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Codec.Picture.Types: images, their pixels, and conversions between them.

    gradient = generateImage((x, y) => PixelRGB8(x, y, 128), 256, 256)
    pixelAt(gradient, 3, 4) == PixelRGB8(3, 4, 128)
    pixelMap((def (PixelRGB8(r, g, b)) => PixelRGB8(b, g, r)), gradient)
    convertImage(Pixel8, gradient)  # greyscale

An Image knows what type its pixels are, so any image is a DynamicImage too:
there aren't Haskell's constructors for each type (ImageRGB8, …), just
img.pixelType. What a conversion makes is the first argument.

A Pixel8, Pixel16, or Pixel32 is a Word8, Word16, or Word32, and a PixelF is a
float. A function that makes pixels can return an int for a Pixel8 (or for
whatever the image it started with has).
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
import os as _coconut_os
_coconut_header_info = ('3.4.0-post_dev35', '39', True)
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



if TYPE_CHECKING:  #18 (line in Coconut source)
    import typing as T  #18 (line in Coconut source)
else:  #18 (line in Coconut source)
    try:  #18 (line in Coconut source)
        T = _coconut.typing  #18 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #18 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #18 (line in Coconut source)
from array import array  #19 (line in Coconut source)

from prelude.base.classes import fmap  #21 (line in Coconut source)
from prelude.base.foldable import foldMap  #22 (line in Coconut source)
from prelude.base.foldable import traverse  #22 (line in Coconut source)
from prelude.base.io import IO  #23 (line in Coconut source)
from prelude.base.types import Unit  #24 (line in Coconut source)
from prelude.Codec.Picture.Internal import interleaved  #25 (line in Coconut source)
from prelude.Control.Lens.Internal import plain  #26 (line in Coconut source)
from prelude.Control.Lens.Internal import withIndices  #26 (line in Coconut source)
from prelude.Control.Lens.Type import IndexedTraversal  #27 (line in Coconut source)
from prelude.Control.Lens.Type import Traversal  #27 (line in Coconut source)
from prelude.Control.Monad import foldM  #28 (line in Coconut source)
from prelude.Data.Word import Word16  #29 (line in Coconut source)
from prelude.Data.Word import Word32  #29 (line in Coconut source)
from prelude.Data.Word import Word8  #29 (line in Coconut source)

Pixel8 = Word8  #31 (line in Coconut source)
Pixel16 = Word16  #32 (line in Coconut source)
Pixel32 = Word32  #33 (line in Coconut source)
PixelF = float  #34 (line in Coconut source)


class PixelYA8(_coconut.typing.NamedTuple("PixelYA8", [("y", 'int'), ("a", 'int')])):  #37 (line in Coconut source)
    """data PixelYA8 -- a luminance and an alpha"""  #38 (line in Coconut source)


    __slots__ = ()  #37 (line in Coconut source)
    _coconut_is_data = True  #37 (line in Coconut source)
    __match_args__ = ('y', 'a')  #37 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #37 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #37 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #37 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #37 (line in Coconut source)
    def __eq__(self, other):  #37 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #37 (line in Coconut source)
    def __hash__(self):  #37 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #37 (line in Coconut source)
    if not TYPE_CHECKING:  #37 (line in Coconut source)
        y: int  #37 (line in Coconut source)
        a: int  #37 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #37 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #37 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #37 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #37 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #37 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (y, a,) = _coconut.data_field_getters(2)  #37 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #37 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('y', 'a'))  #37 (line in Coconut source)

class PixelYA16(_coconut.typing.NamedTuple("PixelYA16", [("y", 'int'), ("a", 'int')])):  #41 (line in Coconut source)
    """data PixelYA16"""  #42 (line in Coconut source)


    __slots__ = ()  #41 (line in Coconut source)
    _coconut_is_data = True  #41 (line in Coconut source)
    __match_args__ = ('y', 'a')  #41 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #41 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #41 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #41 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #41 (line in Coconut source)
    def __eq__(self, other):  #41 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #41 (line in Coconut source)
    def __hash__(self):  #41 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #41 (line in Coconut source)
    if not TYPE_CHECKING:  #41 (line in Coconut source)
        y: int  #41 (line in Coconut source)
        a: int  #41 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #41 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #41 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #41 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #41 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #41 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (y, a,) = _coconut.data_field_getters(2)  #41 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #41 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('y', 'a'))  #41 (line in Coconut source)

class PixelRGB8(_coconut.typing.NamedTuple("PixelRGB8", [("r", 'int'), ("g", 'int'), ("b", 'int')])):  #45 (line in Coconut source)
    """data PixelRGB8"""  #46 (line in Coconut source)


    __slots__ = ()  #45 (line in Coconut source)
    _coconut_is_data = True  #45 (line in Coconut source)
    __match_args__ = ('r', 'g', 'b')  #45 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #45 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #45 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #45 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #45 (line in Coconut source)
    def __eq__(self, other):  #45 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #45 (line in Coconut source)
    def __hash__(self):  #45 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #45 (line in Coconut source)
    if not TYPE_CHECKING:  #45 (line in Coconut source)
        r: int  #45 (line in Coconut source)
        g: int  #45 (line in Coconut source)
        b: int  #45 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #45 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #45 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #45 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #45 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #45 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (r, g, b,) = _coconut.data_field_getters(3)  #45 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #45 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('r', 'g', 'b'))  #45 (line in Coconut source)

class PixelRGB16(_coconut.typing.NamedTuple("PixelRGB16", [("r", 'int'), ("g", 'int'), ("b", 'int')])):  #49 (line in Coconut source)
    """data PixelRGB16"""  #50 (line in Coconut source)


    __slots__ = ()  #49 (line in Coconut source)
    _coconut_is_data = True  #49 (line in Coconut source)
    __match_args__ = ('r', 'g', 'b')  #49 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #49 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #49 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #49 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #49 (line in Coconut source)
    def __eq__(self, other):  #49 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #49 (line in Coconut source)
    def __hash__(self):  #49 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #49 (line in Coconut source)
    if not TYPE_CHECKING:  #49 (line in Coconut source)
        r: int  #49 (line in Coconut source)
        g: int  #49 (line in Coconut source)
        b: int  #49 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #49 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #49 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #49 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #49 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #49 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (r, g, b,) = _coconut.data_field_getters(3)  #49 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #49 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('r', 'g', 'b'))  #49 (line in Coconut source)

class PixelRGBF(_coconut.typing.NamedTuple("PixelRGBF", [("r", 'float'), ("g", 'float'), ("b", 'float')])):  #53 (line in Coconut source)
    """data PixelRGBF -- high dynamic range: 1 is as bright as the others can be"""  #54 (line in Coconut source)


    __slots__ = ()  #53 (line in Coconut source)
    _coconut_is_data = True  #53 (line in Coconut source)
    __match_args__ = ('r', 'g', 'b')  #53 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #53 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #53 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #53 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #53 (line in Coconut source)
    def __eq__(self, other):  #53 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #53 (line in Coconut source)
    def __hash__(self):  #53 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #53 (line in Coconut source)
    if not TYPE_CHECKING:  #53 (line in Coconut source)
        r: float  #53 (line in Coconut source)
        g: float  #53 (line in Coconut source)
        b: float  #53 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #53 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #53 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #53 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #53 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #53 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (r, g, b,) = _coconut.data_field_getters(3)  #53 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #53 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('r', 'g', 'b'))  #53 (line in Coconut source)

class PixelRGBA8(_coconut.typing.NamedTuple("PixelRGBA8", [("r", 'int'), ("g", 'int'), ("b", 'int'), ("a", 'int')])):  #57 (line in Coconut source)
    """data PixelRGBA8 -- an alpha of 255 is opaque"""  #58 (line in Coconut source)


    __slots__ = ()  #57 (line in Coconut source)
    _coconut_is_data = True  #57 (line in Coconut source)
    __match_args__ = ('r', 'g', 'b', 'a')  #57 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #57 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #57 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #57 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #57 (line in Coconut source)
    def __eq__(self, other):  #57 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #57 (line in Coconut source)
    def __hash__(self):  #57 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #57 (line in Coconut source)
    if not TYPE_CHECKING:  #57 (line in Coconut source)
        r: int  #57 (line in Coconut source)
        g: int  #57 (line in Coconut source)
        b: int  #57 (line in Coconut source)
        a: int  #57 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #57 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #57 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #57 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #57 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #57 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (r, g, b, a,) = _coconut.data_field_getters(4)  #57 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #57 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('r', 'g', 'b', 'a'))  #57 (line in Coconut source)

class PixelRGBA16(_coconut.typing.NamedTuple("PixelRGBA16", [("r", 'int'), ("g", 'int'), ("b", 'int'), ("a", 'int')])):  #61 (line in Coconut source)
    """data PixelRGBA16"""  #62 (line in Coconut source)


    __slots__ = ()  #61 (line in Coconut source)
    _coconut_is_data = True  #61 (line in Coconut source)
    __match_args__ = ('r', 'g', 'b', 'a')  #61 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #61 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #61 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #61 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #61 (line in Coconut source)
    def __eq__(self, other):  #61 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #61 (line in Coconut source)
    def __hash__(self):  #61 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #61 (line in Coconut source)
    if not TYPE_CHECKING:  #61 (line in Coconut source)
        r: int  #61 (line in Coconut source)
        g: int  #61 (line in Coconut source)
        b: int  #61 (line in Coconut source)
        a: int  #61 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #61 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #61 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #61 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #61 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #61 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (r, g, b, a,) = _coconut.data_field_getters(4)  #61 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #61 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('r', 'g', 'b', 'a'))  #61 (line in Coconut source)

class PixelYCbCr8(_coconut.typing.NamedTuple("PixelYCbCr8", [("y", 'int'), ("cb", 'int'), ("cr", 'int')])):  #65 (line in Coconut source)
    """data PixelYCbCr8 -- what JPEGs have"""  #66 (line in Coconut source)


    __slots__ = ()  #65 (line in Coconut source)
    _coconut_is_data = True  #65 (line in Coconut source)
    __match_args__ = ('y', 'cb', 'cr')  #65 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #65 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #65 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #65 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #65 (line in Coconut source)
    def __eq__(self, other):  #65 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #65 (line in Coconut source)
    def __hash__(self):  #65 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #65 (line in Coconut source)
    if not TYPE_CHECKING:  #65 (line in Coconut source)
        y: int  #65 (line in Coconut source)
        cb: int  #65 (line in Coconut source)
        cr: int  #65 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #65 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #65 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #65 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #65 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #65 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (y, cb, cr,) = _coconut.data_field_getters(3)  #65 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #65 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('y', 'cb', 'cr'))  #65 (line in Coconut source)

class PixelYCbCrK8(_coconut.typing.NamedTuple("PixelYCbCrK8", [("y", 'int'), ("cb", 'int'), ("cr", 'int'), ("k", 'int')])):  #69 (line in Coconut source)
    """data PixelYCbCrK8"""  #70 (line in Coconut source)


    __slots__ = ()  #69 (line in Coconut source)
    _coconut_is_data = True  #69 (line in Coconut source)
    __match_args__ = ('y', 'cb', 'cr', 'k')  #69 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #69 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #69 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #69 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #69 (line in Coconut source)
    def __eq__(self, other):  #69 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #69 (line in Coconut source)
    def __hash__(self):  #69 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #69 (line in Coconut source)
    if not TYPE_CHECKING:  #69 (line in Coconut source)
        y: int  #69 (line in Coconut source)
        cb: int  #69 (line in Coconut source)
        cr: int  #69 (line in Coconut source)
        k: int  #69 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #69 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #69 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #69 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #69 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #69 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (y, cb, cr, k,) = _coconut.data_field_getters(4)  #69 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #69 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('y', 'cb', 'cr', 'k'))  #69 (line in Coconut source)

class PixelCMYK8(_coconut.typing.NamedTuple("PixelCMYK8", [("c", 'int'), ("m", 'int'), ("y", 'int'), ("k", 'int')])):  #73 (line in Coconut source)
    """data PixelCMYK8 -- for printing"""  #74 (line in Coconut source)


    __slots__ = ()  #73 (line in Coconut source)
    _coconut_is_data = True  #73 (line in Coconut source)
    __match_args__ = ('c', 'm', 'y', 'k')  #73 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #73 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #73 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #73 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #73 (line in Coconut source)
    def __eq__(self, other):  #73 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #73 (line in Coconut source)
    def __hash__(self):  #73 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #73 (line in Coconut source)
    if not TYPE_CHECKING:  #73 (line in Coconut source)
        c: int  #73 (line in Coconut source)
        m: int  #73 (line in Coconut source)
        y: int  #73 (line in Coconut source)
        k: int  #73 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #73 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #73 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #73 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #73 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #73 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (c, m, y, k,) = _coconut.data_field_getters(4)  #73 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #73 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('c', 'm', 'y', 'k'))  #73 (line in Coconut source)

class PixelCMYK16(_coconut.typing.NamedTuple("PixelCMYK16", [("c", 'int'), ("m", 'int'), ("y", 'int'), ("k", 'int')])):  #77 (line in Coconut source)
    """data PixelCMYK16"""  #78 (line in Coconut source)


# each type's color space, and the array typecode of its components
    __slots__ = ()  #77 (line in Coconut source)
    _coconut_is_data = True  #77 (line in Coconut source)
    __match_args__ = ('c', 'm', 'y', 'k')  #77 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #77 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #77 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #77 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #77 (line in Coconut source)
    def __eq__(self, other):  #77 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #77 (line in Coconut source)
    def __hash__(self):  #77 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #77 (line in Coconut source)
    if not TYPE_CHECKING:  #77 (line in Coconut source)
        c: int  #77 (line in Coconut source)
        m: int  #77 (line in Coconut source)
        y: int  #77 (line in Coconut source)
        k: int  #77 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #77 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #77 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #77 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #77 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #77 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (c, m, y, k,) = _coconut.data_field_getters(4)  #77 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #77 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('c', 'm', 'y', 'k'))  #77 (line in Coconut source)

_KINDS: T.Mapping[T.Any, (_coconut.typing.Tuple[str, str])] = frozendict({  #82 (line in Coconut source)
    Pixel8: ("Y", "B"),  #83 (line in Coconut source)
    Pixel16: ("Y", "H"),  #84 (line in Coconut source)
    Pixel32: ("Y", "I"),  #85 (line in Coconut source)
    PixelF: ("Y", "f"),  #86 (line in Coconut source)
    PixelYA8: ("YA", "B"),  #87 (line in Coconut source)
    PixelYA16: ("YA", "H"),  #88 (line in Coconut source)
    PixelRGB8: ("RGB", "B"),  #89 (line in Coconut source)
    PixelRGB16: ("RGB", "H"),  #90 (line in Coconut source)
    PixelRGBF: ("RGB", "f"),  #91 (line in Coconut source)
    PixelRGBA8: ("RGBA", "B"),  #92 (line in Coconut source)
    PixelRGBA16: ("RGBA", "H"),  #93 (line in Coconut source)
    PixelYCbCr8: ("YCbCr", "B"),  #94 (line in Coconut source)
    PixelYCbCrK8: ("YCbCrK", "B"),  #95 (line in Coconut source)
    PixelCMYK8: ("CMYK", "B"),  #96 (line in Coconut source)
    PixelCMYK16: ("CMYK", "H")})  #97 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #82 (line in Coconut source)
_TYPES: T.Mapping[(_coconut.typing.Tuple[str, str]), T.Any] = frozendict({kind: tp for tp, kind in _KINDS.items()})  #99 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #99 (line in Coconut source)

_TOP: T.Mapping[str, int] = frozendict({"B": 255, "H": 65535, "I": 0xFFFFFFFF, "f": 1})  #101 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #101 (line in Coconut source)


if TYPE_CHECKING:  #104 (line in Coconut source)
    def _type_of_pixel(px: T.Any, like: T.Any) -> T.Any:  #104 (line in Coconut source)
        """like is the type of the pixels that it was made from, if there are some."""  #104 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #104 (line in Coconut source)
else:  #104 (line in Coconut source)
    @_coconut_match_params('0 px, like', {"px": 'T.Any', "like": 'T.Any', "return": 'T.Any'})  #104 (line in Coconut source)
    def _type_of_pixel(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #104 (line in Coconut source)
        """like is the type of the pixels that it was made from, if there are some."""  #104 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #104 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #104 (line in Coconut source)

        if TYPE_CHECKING:  #104 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #104 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #104 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #104 (line in Coconut source)
        if not _coconut_match_check_0:  #107 (line in Coconut source)
            if TYPE_CHECKING:  #107 (line in Coconut source)
                _coconut_match_set_name_px = _coconut_sentinel  #107 (line in Coconut source)
                px = _coconut_sentinel  #107 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("px" not in _coconut_match_kwargs):  #107 (line in Coconut source)
                _coconut_match_set_name_px = _coconut_match_args[0]  #107 (line in Coconut source)
                if not _coconut_match_kwargs:  #107 (line in Coconut source)
                    _coconut_match_check_0 = True  #107 (line in Coconut source)
            if _coconut_match_check_0:  #107 (line in Coconut source)
                px = _coconut_match_set_name_px  #107 (line in Coconut source)
                if type(px) in _KINDS:  #107 (line in Coconut source)

                    return type(px)  #107 (line in Coconut source)
                else:  #107 (line in Coconut source)
                    _coconut_match_check_0 = False  #107 (line in Coconut source)

        if not _coconut_match_check_0:  #108 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #108 (line in Coconut source)
            if TYPE_CHECKING:  #108 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #108 (line in Coconut source)
                _coconut_match_set_name_px = _coconut_sentinel  #108 (line in Coconut source)
                _coconut_match_set_name_like = _coconut_sentinel  #108 (line in Coconut source)
                px = _coconut_sentinel  #108 (line in Coconut source)
                like = _coconut_sentinel  #108 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("px" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("like" in _coconut_match_kwargs)):  #108 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("px")  #108 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("like")  #108 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_0, int):  #108 (line in Coconut source)
                    _coconut_match_set_name_px = _coconut_match_temp_0  #108 (line in Coconut source)
                    _coconut_match_set_name_like = _coconut_match_temp_1  #108 (line in Coconut source)
                    if not _coconut_match_kwargs:  #108 (line in Coconut source)
                        _coconut_match_check_0 = True  #108 (line in Coconut source)
            if _coconut_match_check_0:  #108 (line in Coconut source)
                px = _coconut_match_set_name_px  #108 (line in Coconut source)
                like = _coconut_match_set_name_like  #108 (line in Coconut source)
                if like in (Pixel8, Pixel16, Pixel32):  #108 (line in Coconut source)

                    return like  #108 (line in Coconut source)
                else:  #108 (line in Coconut source)
                    _coconut_match_check_0 = False  #108 (line in Coconut source)

        if not _coconut_match_check_0:  #109 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #109 (line in Coconut source)
            if TYPE_CHECKING:  #109 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #109 (line in Coconut source)
                _coconut_match_set_name_px = _coconut_sentinel  #109 (line in Coconut source)
                px = _coconut_sentinel  #109 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("px" not in _coconut_match_kwargs):  #109 (line in Coconut source)
                if (isinstance)(_coconut_match_args[0], int):  #109 (line in Coconut source)
                    _coconut_match_set_name_px = _coconut_match_args[0]  #109 (line in Coconut source)
                    if not _coconut_match_kwargs:  #109 (line in Coconut source)
                        _coconut_match_check_0 = True  #109 (line in Coconut source)
            if _coconut_match_check_0:  #109 (line in Coconut source)
                px = _coconut_match_set_name_px  #109 (line in Coconut source)

                return Pixel8  #109 (line in Coconut source)

        if not _coconut_match_check_0:  #110 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #110 (line in Coconut source)
            if TYPE_CHECKING:  #110 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #110 (line in Coconut source)
                _coconut_match_set_name_px = _coconut_sentinel  #110 (line in Coconut source)
                px = _coconut_sentinel  #110 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("px" not in _coconut_match_kwargs):  #110 (line in Coconut source)
                _coconut_match_set_name_px = _coconut_match_args[0]  #110 (line in Coconut source)
                if not _coconut_match_kwargs:  #110 (line in Coconut source)
                    _coconut_match_check_0 = True  #110 (line in Coconut source)
            if _coconut_match_check_0:  #110 (line in Coconut source)
                px = _coconut_match_set_name_px  #110 (line in Coconut source)

                raise TypeError(f"not a pixel: {px!r}")  #111 (line in Coconut source)



        if _coconut_match_check_0 is False:  #104 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _type_of_pixel:', _coconut_match_args, _coconut_match_kwargs)  #104 (line in Coconut source)




@_coconut_tco  #114 (line in Coconut source)
def _packed(code: str, components: _coconut.typing.Iterable[T.Any]) -> T.Any:  #114 (line in Coconut source)
    """Components, as they're kept in an image."""  #115 (line in Coconut source)
    if code == "B":  #116 (line in Coconut source)
        return bytes(components)  #116 (line in Coconut source)
    return _coconut_tail_call_of(array)(code, components)  #116 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_packed)  #114 (line in Coconut source)


def componentCount(px: T.Any) -> int:  #119 (line in Coconut source)
    """
    componentCount :: Pixel a => a -> Int
    -- of a pixel or a type of pixel
    """  #123 (line in Coconut source)
    return _COUNTS[_KINDS[px if px in _KINDS else _type_of_pixel(px, None)][0]]  #124 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(componentCount)  #119 (line in Coconut source)


_COUNTS: T.Mapping[str, int] = frozendict({"Y": 1, "YA": 2, "RGB": 3, "RGBA": 4, "YCbCr": 3, "YCbCrK": 4, "CMYK": 4})  #127 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #127 (line in Coconut source)


_coconut_typevar_P_0 = _coconut.typing.TypeVar("_coconut_typevar_P_0", infer_variance=True)  #130 (line in Coconut source)
if TYPE_CHECKING:  #130 (line in Coconut source)
    class _coconut_data_fields_Image(_coconut.typing.Tuple['int', 'int', 'T.Any', 'T.Any'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_P_0]):  #130 (line in Coconut source)
        __match_args__ = ('imageWidth', 'imageHeight', 'imageData', 'pixelType')  #130 (line in Coconut source)
        def __new__(cls, imageWidth: 'int', imageHeight: 'int', imageData: 'T.Any', pixelType: 'T.Any') -> 'Image[_coconut.typing.Any]':  #130 (line in Coconut source)
            raise _coconut.NotImplementedError()  #130 (line in Coconut source)
        @_coconut.property  #130 (line in Coconut source)
        def imageWidth(self) -> 'int':  #130 (line in Coconut source)
            raise _coconut.NotImplementedError()  #130 (line in Coconut source)
        @_coconut.property  #130 (line in Coconut source)
        def imageHeight(self) -> 'int':  #130 (line in Coconut source)
            raise _coconut.NotImplementedError()  #130 (line in Coconut source)
        @_coconut.property  #130 (line in Coconut source)
        def imageData(self) -> 'T.Any':  #130 (line in Coconut source)
            raise _coconut.NotImplementedError()  #130 (line in Coconut source)
        @_coconut.property  #130 (line in Coconut source)
        def pixelType(self) -> 'T.Any':  #130 (line in Coconut source)
            raise _coconut.NotImplementedError()  #130 (line in Coconut source)
else:  #130 (line in Coconut source)
    class _coconut_data_fields_Image(_coconut.typing.NamedTuple("Image", [("imageWidth", 'int'), ("imageHeight", 'int'), ("imageData", 'T.Any'), ("pixelType", 'T.Any')]), _coconut.typing.Generic[_coconut_typevar_P_0]):  #130 (line in Coconut source)
        __slots__ = ()  #130 (line in Coconut source)
class Image(_coconut_data_fields_Image[_coconut_typevar_P_0], _coconut.typing.Generic[_coconut_typevar_P_0]):  #130 (line in Coconut source)
    """
    data Image a = Image {imageWidth, imageHeight :: Int, imageData :: Vector (PixelBaseComponent a)}
    -- imageData has the components of the pixels, row by row from the top:
    --  bytes if they're 8 bits, and an array (which isn't to be changed)
    --  otherwise. A Functor, Foldable, and Traversable over its pixels
    """  #136 (line in Coconut source)

    __slots__ = ()  #130 (line in Coconut source)
    _coconut_is_data = True  #130 (line in Coconut source)
    __match_args__ = ('imageWidth', 'imageHeight', 'imageData', 'pixelType')  #130 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #130 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #130 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #130 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #130 (line in Coconut source)
    def __eq__(self, other):  #130 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #130 (line in Coconut source)
    def __hash__(self):  #130 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #130 (line in Coconut source)
    if not TYPE_CHECKING:  #130 (line in Coconut source)
        imageWidth: int  #130 (line in Coconut source)
        imageHeight: int  #130 (line in Coconut source)
        imageData: T.Any  #130 (line in Coconut source)
        pixelType: T.Any  #130 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #130 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #130 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #130 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #130 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (imageWidth, imageHeight, imageData, pixelType,) = _coconut.data_field_getters(4)  #130 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #130 (line in Coconut source)
    if not TYPE_CHECKING:  #130 (line in Coconut source)
        def __new__(cls, imageWidth: int, imageHeight: int, imageData: T.Any, pixelType: T.Any=Pixel8) -> 'Image[_coconut.typing.Any]':  #130 (line in Coconut source)
            return _coconut.tuple.__new__(cls, (imageWidth, imageHeight, imageData, pixelType))  #130 (line in Coconut source)
    if not TYPE_CHECKING:  #130 (line in Coconut source)
        _coconut_data_defaults = {3: __new__.__defaults__[0]}  #130 (line in Coconut source)
        _field_defaults = {"pixelType": __new__.__defaults__[0]}  #130 (line in Coconut source)

    def __new__(cls, imageWidth: int, imageHeight: int, imageData: T.Any, pixelType: T.Any=Pixel8) -> Image[_coconut_typevar_P_0]:  #138 (line in Coconut source)
        expected = imageWidth * imageHeight * componentCount(pixelType)  #139 (line in Coconut source)
        if len(imageData) != expected:  #140 (line in Coconut source)
            raise ValueError(  #141 (line in Coconut source)
                f"an image of {imageWidth}x{imageHeight} {pixelType.__name__}s has {expected} components, not {len(imageData)}")  #142 (line in Coconut source)
        return makedata(cls, imageWidth, imageHeight, imageData, pixelType)  #144 (line in Coconut source)


    def __repr__(self) -> str:  #146 (line in Coconut source)
        return f"<Image of {self.imageWidth}x{self.imageHeight} {self.pixelType.__name__}s>"  #146 (line in Coconut source)


    @_coconut_tco  #148 (line in Coconut source)
    def __fmap__(self, func: _coconut.typing.Callable[[T.Any], T.Any]) -> Image[T.Any]:  #148 (line in Coconut source)
        return _coconut_tail_call_of(pixelMap)(func, self)  #148 (line in Coconut source)


    def __toList__(self) -> T.List[_coconut_typevar_P_0]:  #150 (line in Coconut source)
        return list(pixels(self))  #150 (line in Coconut source)


    @_coconut_tco  #152 (line in Coconut source)
    def __traverse__(self, func: _coconut.typing.Callable[[T.Any], T.Any]) -> T.Any:  #152 (line in Coconut source)
        return _coconut_tail_call_of(fmap)(_coconut_partial(imageFrom, self.imageWidth, self.imageHeight, like=self.pixelType), traverse(func, list(pixels(self))))  #153 (line in Coconut source)


    @_coconut_tco  #155 (line in Coconut source)
    def __itraverse__(self, func: _coconut.typing.Callable[[T.Any, T.Any], T.Any]) -> T.Any:  #155 (line in Coconut source)
        if TYPE_CHECKING:  #156 (line in Coconut source)
            _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([(func(place, px)) for [place, px] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #158 (line in Coconut source)
        else:  #156 (line in Coconut source)
            @_coconut_tco  #156 (line in Coconut source)
            @_coconut_match_params('1 _coconut_match_arg_0')  #156 (line in Coconut source)
            def _coconut_lambda_0(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #156 (line in Coconut source)
                _coconut_match_check_1 = False  #156 (line in Coconut source)
                if TYPE_CHECKING:  #156 (line in Coconut source)
                    _coconut_match_set_name_place = _coconut_sentinel  #156 (line in Coconut source)
                    _coconut_match_set_name_px = _coconut_sentinel  #156 (line in Coconut source)
                    place = _coconut_sentinel  #156 (line in Coconut source)
                    px = _coconut_sentinel  #156 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #156 (line in Coconut source)
                if _coconut_match_first_arg is not _coconut_sentinel:  #156 (line in Coconut source)
                    _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #156 (line in Coconut source)
                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #156 (line in Coconut source)
                if _coconut_match_args_len == 1:  #156 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[0]  #156 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list) or _coconut.isinstance(_coconut_match_temp_2, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_2) == 2):  #156 (line in Coconut source)
                        _coconut_match_set_name_place = _coconut_match_temp_2[0]  #156 (line in Coconut source)
                        _coconut_match_set_name_px = _coconut_match_temp_2[1]  #156 (line in Coconut source)
                        if not _coconut_match_kwargs:  #156 (line in Coconut source)
                            _coconut_match_check_1 = True  #156 (line in Coconut source)
                if _coconut_match_check_1:  #156 (line in Coconut source)
                    place = _coconut_match_set_name_place  #156 (line in Coconut source)
                    px = _coconut_match_set_name_px  #156 (line in Coconut source)
                if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_2, _coconut.str_like_types)):  #156 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'traverse((def ((place, px)) => func(place, px)), list(zip(_places(self.imageWidth, self.imageHeight), pixels(self)))),\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #156 (line in Coconut source)
                if _coconut_match_check_1 is False:  #156 (line in Coconut source)
                    raise _coconut_FunctionMatchError('traverse((def ((place, px)) => func(place, px)), list(zip(_places(self.imageWidth, self.imageHeight), pixels(self)))),', _coconut_match_args, _coconut_match_kwargs)  #156 (line in Coconut source)
                return _coconut_tail_call_of(func)(place, px)  #158 (line in Coconut source)

        return _coconut_tail_call_of(fmap)(_coconut_partial(  #156 (line in Coconut source)
            imageFrom, self.imageWidth, self.imageHeight, like=self.pixelType),  #157 (line in Coconut source)
            traverse((((lambda _coconut_lambda_arg_0: ([(func(place, px)) for [place, px] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0)), list(zip(_places(self.imageWidth, self.imageHeight), pixels(self)))))  #158 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('imageWidth', 'imageHeight', 'imageData', 'pixelType'))  #156 (line in Coconut source)

if TYPE_CHECKING:  #162 (line in Coconut source)
    DynamicImage = _coconut.TypeAliasType("DynamicImage", 'Image[T.Any]')  # type: _coconut.typing.TypeAlias  #162 (line in Coconut source)
else:  #162 (line in Coconut source)
    DynamicImage = _coconut_type_alias('DynamicImage', 'Image[T.Any]', _coconut.globals())  #162 (line in Coconut source)



def _places(width: int, height: int) -> _coconut.typing.Iterable[(_coconut.typing.Tuple[int, int])]:  #165 (line in Coconut source)
    return ((x, y) for y in range(height) for x in range(width))  #165 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_places)  #165 (line in Coconut source)


_coconut_typevar_P_1 = _coconut.typing.TypeVar("_coconut_typevar_P_1", infer_variance=True)  #168 (line in Coconut source)

def pixels(img: Image[_coconut_typevar_P_1]) -> _coconut.typing.Iterable[_coconut_typevar_P_1]:  #168 (line in Coconut source)
    """
    -- the pixels of an image, row by row
    """  #171 (line in Coconut source)
    size = componentCount(img.pixelType)  #172 (line in Coconut source)
    components = iter(img.imageData)  #173 (line in Coconut source)
    return (  #174 (line in Coconut source)
        img.imageData if img.pixelType is PixelF  #175 (line in Coconut source)
        else map(img.pixelType, img.imageData) if size == 1  #176 (line in Coconut source)
        else starmap(img.pixelType, zip(*[components,] * size)))  #177 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pixels)  #168 (line in Coconut source)


def imageFrom(width: int, height: int, pxs: _coconut.typing.Iterable[T.Any], like: T.Any=Pixel8) -> Image[T.Any]:  #181 (line in Coconut source)
    """
    -- an image of these pixels. like is the type that ints are pixels of
    """  #184 (line in Coconut source)
    all_ = list(pxs)  #185 (line in Coconut source)
    tp = _type_of_pixel(all_[0], like) if all_ else like  #186 (line in Coconut source)
    code = _KINDS[tp][1]  #187 (line in Coconut source)
    return Image(width, height, _packed(code, all_ if componentCount(tp) == 1 else (flatten)(all_)), tp)  #188 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(imageFrom)  #181 (line in Coconut source)


_coconut_typevar_P_2 = _coconut.typing.TypeVar("_coconut_typevar_P_2", infer_variance=True)  #191 (line in Coconut source)

@_coconut_tco  #191 (line in Coconut source)
def pixelAt(img: Image[_coconut_typevar_P_2], x: int, y: int) -> _coconut_typevar_P_2:  #191 (line in Coconut source)
    """
    pixelAt :: Pixel a => Image a -> Int -> Int -> a
    """  #194 (line in Coconut source)
    if not (0 <= x < img.imageWidth and 0 <= y < img.imageHeight):  #195 (line in Coconut source)
        raise IndexError(f"pixelAt: {(x, y)} is outside of an image of {img.imageWidth}x{img.imageHeight}")  #196 (line in Coconut source)
    size = componentCount(img.pixelType)  #197 (line in Coconut source)
    start = (y * img.imageWidth + x) * size  #198 (line in Coconut source)
    return _coconut_tail_call_of(img.pixelType)(*img.imageData[start:start + size])  #199 (line in Coconut source)


# Making images:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pixelAt)  #191 (line in Coconut source)


@_coconut_tco  #205 (line in Coconut source)
def generateImage(func: _coconut.typing.Callable[[int, int], T.Any], width: int, height: int) -> Image[T.Any]:  #205 (line in Coconut source)
    """
    generateImage :: Pixel px => (Int -> Int -> px) -> Int -> Int -> Image px
    -- from a function of x and y
    """  #209 (line in Coconut source)
    return _coconut_tail_call_of(imageFrom)(width, height, starmap(func, _places(width, height)))  #210 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(generateImage)  #205 (line in Coconut source)


def generateFoldImage(  #213 (line in Coconut source)
    func: _coconut.typing.Callable[[T.Any, int, int], (_coconut.typing.Tuple[T.Any, T.Any])], start: T.Any, width: int, height: int  #214 (line in Coconut source)
    ) -> (_coconut.typing.Tuple[T.Any, Image[T.Any]]):  #215 (line in Coconut source)
    """
    generateFoldImage :: Pixel a => (acc -> Int -> Int -> (acc, a)) -> acc -> Int -> Int -> (acc, Image a)
    """  #218 (line in Coconut source)
    results = (  #219 (line in Coconut source)
        (list)(  #222 (line in Coconut source)
        (scan)(lambda state, place: func(state[0], *place),  #221 (line in Coconut source)
        _places(width, height)  #220 (line in Coconut source)
        , (start, None))))  #221 (line in Coconut source)
    return (results[-1][0], imageFrom(width, height, map(_coconut.operator.itemgetter((1)), results[1:])))  #224 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(generateFoldImage)  #213 (line in Coconut source)


@_coconut_tco  #227 (line in Coconut source)
def withImage(width: int, height: int, func: _coconut.typing.Callable[[int, int], T.Any]) -> T.Any:  #227 (line in Coconut source)
    """
    withImage :: (Pixel pixel, PrimMonad m) => Int -> Int -> (Int -> Int -> m pixel) -> m (Image pixel)
    -- generateImage, in a monad
    """  #231 (line in Coconut source)
    if TYPE_CHECKING:  #232 (line in Coconut source)
        _coconut_lambda_1 = (lambda _coconut_lambda_arg_0: ([(func(x, y)) for [x, y] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #232 (line in Coconut source)
    else:  #232 (line in Coconut source)
        @_coconut_tco  #232 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #232 (line in Coconut source)
        def _coconut_lambda_1(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #232 (line in Coconut source)
            _coconut_match_check_2 = False  #232 (line in Coconut source)
            if TYPE_CHECKING:  #232 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #232 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_sentinel  #232 (line in Coconut source)
                x = _coconut_sentinel  #232 (line in Coconut source)
                y = _coconut_sentinel  #232 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #232 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #232 (line in Coconut source)
            if _coconut_match_args_len == 1:  #232 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0]  #232 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_3, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_3, _coconut.list) or _coconut.isinstance(_coconut_match_temp_3, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_3) == 2):  #232 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_3[0]  #232 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_3[1]  #232 (line in Coconut source)
                    if not _coconut_match_kwargs:  #232 (line in Coconut source)
                        _coconut_match_check_2 = True  #232 (line in Coconut source)
            if _coconut_match_check_2:  #232 (line in Coconut source)
                x = _coconut_match_set_name_x  #232 (line in Coconut source)
                y = _coconut_match_set_name_y  #232 (line in Coconut source)
            if _coconut_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_3, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_3, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_3, _coconut.str_like_types)):  #232 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'\\fmap(imageFrom$(width, height), traverse((def ((x, y)) => func(x, y)), list(_places(width, height))))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #232 (line in Coconut source)
            if _coconut_match_check_2 is False:  #232 (line in Coconut source)
                raise _coconut_FunctionMatchError('\\fmap(imageFrom$(width, height), traverse((def ((x, y)) => func(x, y)), list(_places(width, height))))', _coconut_match_args, _coconut_match_kwargs)  #232 (line in Coconut source)
            return _coconut_tail_call_of(func)(x, y)  #232 (line in Coconut source)

    return _coconut_tail_call_of(fmap)(_coconut_partial(imageFrom, width, height), traverse((((lambda _coconut_lambda_arg_0: ([(func(x, y)) for [x, y] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_1)), list(_places(width, height))))  #232 (line in Coconut source)


# Going over the pixels:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withImage)  #227 (line in Coconut source)


@_coconut_tco  #238 (line in Coconut source)
def pixelMap(func: _coconut.typing.Callable[[T.Any], T.Any], img: Image[T.Any]) -> Image[T.Any]:  #238 (line in Coconut source)
    """
    pixelMap :: (Pixel a, Pixel b) => (a -> b) -> Image a -> Image b
    """  #241 (line in Coconut source)
    return _coconut_tail_call_of(imageFrom)(img.imageWidth, img.imageHeight, map(func, pixels(img)), like=img.pixelType)  #242 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pixelMap)  #238 (line in Coconut source)


@_coconut_tco  #245 (line in Coconut source)
def pixelMapXY(func: _coconut.typing.Callable[[int, int, T.Any], T.Any], img: Image[T.Any]) -> Image[T.Any]:  #245 (line in Coconut source)
    """
    pixelMapXY :: (Pixel a, Pixel b) => (Int -> Int -> a -> b) -> Image a -> Image b
    """  #248 (line in Coconut source)
    return _coconut_tail_call_of(imageFrom)(  #249 (line in Coconut source)
        img.imageWidth,  #250 (line in Coconut source)
        img.imageHeight,  #251 (line in Coconut source)
        (func(x, y, px) for (x, y), px in zip(_places(img.imageWidth, img.imageHeight), pixels(img))),  #252 (line in Coconut source)
        like=img.pixelType)  #253 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pixelMapXY)  #245 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #257 (line in Coconut source)

def pixelFold(func: _coconut.typing.Callable[[_coconut_typevar_A_0, int, int, T.Any], _coconut_typevar_A_0], start: _coconut_typevar_A_0, img: Image[T.Any]) -> _coconut_typevar_A_0:  #257 (line in Coconut source)
    """
    pixelFold :: Pixel pixel => (acc -> Int -> Int -> pixel -> acc) -> acc -> Image pixel -> acc
    """  #260 (line in Coconut source)
    if TYPE_CHECKING:  #261 (line in Coconut source)
        _coconut_lambda_2 = (lambda acc, _coconut_lambda_arg_1: ([(func(acc, x, y, px)) for [_coconut_lambda_arg_1_0, px] in ((_coconut_lambda_arg_1,) if _coconut.isinstance(_coconut_lambda_arg_1, _coconut.abc.Iterable) else ()) for [x, y] in ((_coconut_lambda_arg_1_0,) if _coconut.isinstance(_coconut_lambda_arg_1_0, _coconut.abc.Iterable) else ())][0]))  #262 (line in Coconut source)
    else:  #261 (line in Coconut source)
        @_coconut_tco  #261 (line in Coconut source)
        @_coconut_match_params('2 acc, _coconut_match_arg_1')  #261 (line in Coconut source)
        def _coconut_lambda_2(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #261 (line in Coconut source)
            _coconut_match_check_3 = False  #261 (line in Coconut source)
            if TYPE_CHECKING:  #261 (line in Coconut source)
                _coconut_match_set_name_acc = _coconut_sentinel  #261 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #261 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_sentinel  #261 (line in Coconut source)
                _coconut_match_set_name_px = _coconut_sentinel  #261 (line in Coconut source)
                acc = _coconut_sentinel  #261 (line in Coconut source)
                x = _coconut_sentinel  #261 (line in Coconut source)
                y = _coconut_sentinel  #261 (line in Coconut source)
                px = _coconut_sentinel  #261 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #261 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #261 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("acc" not in _coconut_match_kwargs):  #261 (line in Coconut source)
                _coconut_match_set_name_acc = _coconut_match_args[0]  #261 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[1]  #261 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_4, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_4, _coconut.list) or _coconut.isinstance(_coconut_match_temp_4, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_4) == 2):  #261 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_temp_4[0]  #261 (line in Coconut source)
                    _coconut_match_set_name_px = _coconut_match_temp_4[1]  #261 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_5, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_5, _coconut.list) or _coconut.isinstance(_coconut_match_temp_5, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_5) == 2):  #261 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_5[0]  #261 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_5[1]  #261 (line in Coconut source)
                        if not _coconut_match_kwargs:  #261 (line in Coconut source)
                            _coconut_match_check_3 = True  #261 (line in Coconut source)
            if _coconut_match_check_3:  #261 (line in Coconut source)
                acc = _coconut_match_set_name_acc  #261 (line in Coconut source)
                x = _coconut_match_set_name_x  #261 (line in Coconut source)
                y = _coconut_match_set_name_y  #261 (line in Coconut source)
                px = _coconut_match_set_name_px  #261 (line in Coconut source)
            if _coconut_match_check_3 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_4, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_4, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_4, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_5, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_5, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_5, _coconut.str_like_types)):  #261 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'(def (acc, ((x, y), px)) => func(acc, x, y, px)),\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #261 (line in Coconut source)
            if _coconut_match_check_3 is False:  #261 (line in Coconut source)
                raise _coconut_FunctionMatchError('(def (acc, ((x, y), px)) => func(acc, x, y, px)),', _coconut_match_args, _coconut_match_kwargs)  #261 (line in Coconut source)
            return _coconut_tail_call_of(func)(acc, x, y, px)  #262 (line in Coconut source)

    return reduce(  #261 (line in Coconut source)
        (((lambda acc, _coconut_lambda_arg_1: ([(func(acc, x, y, px)) for [_coconut_lambda_arg_1_0, px] in ((_coconut_lambda_arg_1,) if _coconut.isinstance(_coconut_lambda_arg_1, _coconut.abc.Iterable) else ()) for [x, y] in ((_coconut_lambda_arg_1_0,) if _coconut.isinstance(_coconut_lambda_arg_1_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_2)),  #262 (line in Coconut source)
        zip(_places(img.imageWidth, img.imageHeight), pixels(img)),  #263 (line in Coconut source)
        start)  #264 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pixelFold)  #257 (line in Coconut source)


@_coconut_tco  #268 (line in Coconut source)
def pixelFoldM(func: _coconut.typing.Callable[[T.Any, int, int, T.Any], T.Any], start: T.Any, img: Image[T.Any]) -> T.Any:  #268 (line in Coconut source)
    """
    pixelFoldM :: (Pixel pixel, Monad m) => (acc -> Int -> Int -> pixel -> m acc) -> acc -> Image pixel -> m acc
    """  #271 (line in Coconut source)
    if TYPE_CHECKING:  #272 (line in Coconut source)
        _coconut_lambda_3 = (lambda acc, _coconut_lambda_arg_1: ([(func(acc, x, y, px)) for [_coconut_lambda_arg_1_0, px] in ((_coconut_lambda_arg_1,) if _coconut.isinstance(_coconut_lambda_arg_1, _coconut.abc.Iterable) else ()) for [x, y] in ((_coconut_lambda_arg_1_0,) if _coconut.isinstance(_coconut_lambda_arg_1_0, _coconut.abc.Iterable) else ())][0]))  #273 (line in Coconut source)
    else:  #272 (line in Coconut source)
        @_coconut_tco  #272 (line in Coconut source)
        @_coconut_match_params('2 acc, _coconut_match_arg_1')  #272 (line in Coconut source)
        def _coconut_lambda_3(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #272 (line in Coconut source)
            _coconut_match_check_4 = False  #272 (line in Coconut source)
            if TYPE_CHECKING:  #272 (line in Coconut source)
                _coconut_match_set_name_acc = _coconut_sentinel  #272 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #272 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_sentinel  #272 (line in Coconut source)
                _coconut_match_set_name_px = _coconut_sentinel  #272 (line in Coconut source)
                acc = _coconut_sentinel  #272 (line in Coconut source)
                x = _coconut_sentinel  #272 (line in Coconut source)
                y = _coconut_sentinel  #272 (line in Coconut source)
                px = _coconut_sentinel  #272 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #272 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #272 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("acc" not in _coconut_match_kwargs):  #272 (line in Coconut source)
                _coconut_match_set_name_acc = _coconut_match_args[0]  #272 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[1]  #272 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_6, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_6, _coconut.list) or _coconut.isinstance(_coconut_match_temp_6, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_6) == 2):  #272 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_temp_6[0]  #272 (line in Coconut source)
                    _coconut_match_set_name_px = _coconut_match_temp_6[1]  #272 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_7, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_7, _coconut.list) or _coconut.isinstance(_coconut_match_temp_7, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_7) == 2):  #272 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_7[0]  #272 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_7[1]  #272 (line in Coconut source)
                        if not _coconut_match_kwargs:  #272 (line in Coconut source)
                            _coconut_match_check_4 = True  #272 (line in Coconut source)
            if _coconut_match_check_4:  #272 (line in Coconut source)
                acc = _coconut_match_set_name_acc  #272 (line in Coconut source)
                x = _coconut_match_set_name_x  #272 (line in Coconut source)
                y = _coconut_match_set_name_y  #272 (line in Coconut source)
                px = _coconut_match_set_name_px  #272 (line in Coconut source)
            if _coconut_match_check_4 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_6, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_6, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_6, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_7, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_7, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_7, _coconut.str_like_types)):  #272 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'(def (acc, ((x, y), px)) => func(acc, x, y, px)),\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #272 (line in Coconut source)
            if _coconut_match_check_4 is False:  #272 (line in Coconut source)
                raise _coconut_FunctionMatchError('(def (acc, ((x, y), px)) => func(acc, x, y, px)),', _coconut_match_args, _coconut_match_kwargs)  #272 (line in Coconut source)
            return _coconut_tail_call_of(func)(acc, x, y, px)  #273 (line in Coconut source)

    return _coconut_tail_call_of(foldM)(  #272 (line in Coconut source)
        (((lambda acc, _coconut_lambda_arg_1: ([(func(acc, x, y, px)) for [_coconut_lambda_arg_1_0, px] in ((_coconut_lambda_arg_1,) if _coconut.isinstance(_coconut_lambda_arg_1, _coconut.abc.Iterable) else ()) for [x, y] in ((_coconut_lambda_arg_1_0,) if _coconut.isinstance(_coconut_lambda_arg_1_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_3)),  #273 (line in Coconut source)
        start,  #274 (line in Coconut source)
        list(zip(_places(img.imageWidth, img.imageHeight), pixels(img))))  #275 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pixelFoldM)  #268 (line in Coconut source)


@_coconut_tco  #279 (line in Coconut source)
def pixelFoldMap(func: _coconut.typing.Callable[[T.Any], T.Any], img: Image[T.Any]) -> T.Any:  #279 (line in Coconut source)
    """
    pixelFoldMap :: (Pixel px, Monoid m) => (px -> m) -> Image px -> m
    """  #282 (line in Coconut source)
    return _coconut_tail_call_of(foldMap)(func, list(pixels(img)))  #283 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pixelFoldMap)  #279 (line in Coconut source)


@_coconut_tco  #286 (line in Coconut source)
def zipPixelComponent3(  #286 (line in Coconut source)
    func: _coconut.typing.Callable[[T.Any, T.Any, T.Any], T.Any], img1: Image[T.Any], img2: Image[T.Any], img3: Image[T.Any]  #287 (line in Coconut source)
    ) -> Image[T.Any]:  #288 (line in Coconut source)
    """
    zipPixelComponent3
        :: (PixelBaseComponent px -> PixelBaseComponent px -> PixelBaseComponent px -> PixelBaseComponent px)
        -> Image px -> Image px -> Image px -> Image px
    -- of the components of three images that have the same size
    """  #294 (line in Coconut source)
    if len({(img.imageWidth, img.imageHeight, img.pixelType) for img in (img1, img2, img3)}) > 1:  #295 (line in Coconut source)
        raise ValueError("Different image size zipPairwisePixelComponent")  #296 (line in Coconut source)
    return _coconut_tail_call_of(_with_data)(img1, map(func, img1.imageData, img2.imageData, img3.imageData))  #297 (line in Coconut source)


# One pixel:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(zipPixelComponent3)  #286 (line in Coconut source)


def pixelOpacity(px: T.Any) -> T.Any:  #303 (line in Coconut source)
    """
    pixelOpacity :: Pixel a => a -> PixelBaseComponent a
    -- its alpha, or as opaque as it can be if it hasn't got one
    """  #307 (line in Coconut source)
    return px.a if (hasattr)(px, "a") else _TOP[_KINDS[_type_of_pixel(px, None)][1]]  #308 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pixelOpacity)  #303 (line in Coconut source)


if TYPE_CHECKING:  #311 (line in Coconut source)
    @_coconut_tco  #311 (line in Coconut source)
    def mixWith(func: _coconut.typing.Callable[[int, T.Any, T.Any], T.Any], px1: T.Any, px2: T.Any) -> T.Any:  #311 (line in Coconut source)
        """
    mixWith
        :: Pixel a => (Int -> PixelBaseComponent a -> PixelBaseComponent a -> PixelBaseComponent a) -> a -> a -> a
    -- from a function of a component's number and what it is in each pixel
    """  #311 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #311 (line in Coconut source)
else:  #311 (line in Coconut source)
    @_coconut_tco  #311 (line in Coconut source)
    @_coconut_match_params('0 func, px1, px2', {"func": '_coconut.typing.Callable[[int, T.Any, T.Any], T.Any]', "px1": 'T.Any', "px2": 'T.Any', "return": 'T.Any'})  #316 (line in Coconut source)
    def mixWith(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #311 (line in Coconut source)
        """
    mixWith
        :: Pixel a => (Int -> PixelBaseComponent a -> PixelBaseComponent a -> PixelBaseComponent a) -> a -> a -> a
    -- from a function of a component's number and what it is in each pixel
    """  #311 (line in Coconut source)

        _coconut_match_check_5 = False  # type: _coconut.bool  #311 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #311 (line in Coconut source)

        if TYPE_CHECKING:  #311 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #311 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #311 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #311 (line in Coconut source)
        if not _coconut_match_check_5:  #318 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #318 (line in Coconut source)
            if TYPE_CHECKING:  #318 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #318 (line in Coconut source)
                _coconut_match_set_name_px1 = _coconut_sentinel  #318 (line in Coconut source)
                _coconut_match_set_name_px2 = _coconut_sentinel  #318 (line in Coconut source)
                func = _coconut_sentinel  #318 (line in Coconut source)
                px1 = _coconut_sentinel  #318 (line in Coconut source)
                px2 = _coconut_sentinel  #318 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("px1" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("px2" in _coconut_match_kwargs)):  #318 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #318 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("px1")  #318 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("px2")  #318 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_8  #318 (line in Coconut source)
                _coconut_match_set_name_px2 = _coconut_match_temp_10  #318 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_9, tuple):  #318 (line in Coconut source)
                    _coconut_match_set_name_px1 = _coconut_match_temp_9  #318 (line in Coconut source)
                    if not _coconut_match_kwargs:  #318 (line in Coconut source)
                        _coconut_match_check_5 = True  #318 (line in Coconut source)
            if _coconut_match_check_5:  #318 (line in Coconut source)
                func = _coconut_match_set_name_func  #318 (line in Coconut source)
                px1 = _coconut_match_set_name_px1  #318 (line in Coconut source)
                px2 = _coconut_match_set_name_px2  #318 (line in Coconut source)

                return _coconut_tail_call_of(type(px1))(*map(func, count(), px1, px2))  #318 (line in Coconut source)

        if not _coconut_match_check_5:  #319 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #319 (line in Coconut source)
            if TYPE_CHECKING:  #319 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #319 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #319 (line in Coconut source)
                _coconut_match_set_name_px1 = _coconut_sentinel  #319 (line in Coconut source)
                _coconut_match_set_name_px2 = _coconut_sentinel  #319 (line in Coconut source)
                func = _coconut_sentinel  #319 (line in Coconut source)
                px1 = _coconut_sentinel  #319 (line in Coconut source)
                px2 = _coconut_sentinel  #319 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("px1" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("px2" in _coconut_match_kwargs)):  #319 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #319 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("px1")  #319 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("px2")  #319 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_11  #319 (line in Coconut source)
                _coconut_match_set_name_px1 = _coconut_match_temp_12  #319 (line in Coconut source)
                _coconut_match_set_name_px2 = _coconut_match_temp_13  #319 (line in Coconut source)
                if not _coconut_match_kwargs:  #319 (line in Coconut source)
                    _coconut_match_check_5 = True  #319 (line in Coconut source)
            if _coconut_match_check_5:  #319 (line in Coconut source)
                func = _coconut_match_set_name_func  #319 (line in Coconut source)
                px1 = _coconut_match_set_name_px1  #319 (line in Coconut source)
                px2 = _coconut_match_set_name_px2  #319 (line in Coconut source)

                return _coconut_tail_call_of(func)(0, px1, px2)  #319 (line in Coconut source)



        if _coconut_match_check_5 is False:  #311 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def mixWith:', _coconut_match_args, _coconut_match_kwargs)  #311 (line in Coconut source)




if TYPE_CHECKING:  #322 (line in Coconut source)
    @_coconut_tco  #322 (line in Coconut source)
    def mixWithAlpha(func: _coconut.typing.Callable[[int, T.Any, T.Any], T.Any], alpha: _coconut.typing.Callable[[T.Any, T.Any], T.Any], px1: T.Any, px2: T.Any) -> T.Any:  #322 (line in Coconut source)
        """
    mixWithAlpha
        :: Pixel a => (Int -> PixelBaseComponent a -> PixelBaseComponent a -> PixelBaseComponent a)
        -> (PixelBaseComponent a -> PixelBaseComponent a -> PixelBaseComponent a) -> a -> a -> a
    -- mixWith, with another function for the alphas
    """  #322 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #322 (line in Coconut source)
else:  #322 (line in Coconut source)
    @_coconut_tco  #322 (line in Coconut source)
    @_coconut_match_params('0 func, alpha, px1, px2', {"func": '_coconut.typing.Callable[[int, T.Any, T.Any], T.Any]', "alpha": '_coconut.typing.Callable[[T.Any, T.Any], T.Any]', "px1": 'T.Any', "px2": 'T.Any', "return": 'T.Any'})  #328 (line in Coconut source)
    def mixWithAlpha(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #322 (line in Coconut source)
        """
    mixWithAlpha
        :: Pixel a => (Int -> PixelBaseComponent a -> PixelBaseComponent a -> PixelBaseComponent a)
        -> (PixelBaseComponent a -> PixelBaseComponent a -> PixelBaseComponent a) -> a -> a -> a
    -- mixWith, with another function for the alphas
    """  #322 (line in Coconut source)

        _coconut_match_check_6 = False  # type: _coconut.bool  #322 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #322 (line in Coconut source)

        if TYPE_CHECKING:  #322 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #322 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #322 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #322 (line in Coconut source)
        if not _coconut_match_check_6:  #330 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #330 (line in Coconut source)
            if TYPE_CHECKING:  #330 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #330 (line in Coconut source)
                _coconut_match_set_name_alpha = _coconut_sentinel  #330 (line in Coconut source)
                _coconut_match_set_name_px1 = _coconut_sentinel  #330 (line in Coconut source)
                _coconut_match_set_name_px2 = _coconut_sentinel  #330 (line in Coconut source)
                func = _coconut_sentinel  #330 (line in Coconut source)
                alpha = _coconut_sentinel  #330 (line in Coconut source)
                px1 = _coconut_sentinel  #330 (line in Coconut source)
                px2 = _coconut_sentinel  #330 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len <= 4) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("alpha" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("px1" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("px2" in _coconut_match_kwargs)):  #330 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #330 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("alpha")  #330 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("px1")  #330 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("px2")  #330 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_14  #330 (line in Coconut source)
                _coconut_match_set_name_alpha = _coconut_match_temp_15  #330 (line in Coconut source)
                _coconut_match_set_name_px1 = _coconut_match_temp_16  #330 (line in Coconut source)
                _coconut_match_set_name_px2 = _coconut_match_temp_17  #330 (line in Coconut source)
                if not _coconut_match_kwargs:  #330 (line in Coconut source)
                    _coconut_match_check_6 = True  #330 (line in Coconut source)
            if _coconut_match_check_6:  #330 (line in Coconut source)
                func = _coconut_match_set_name_func  #330 (line in Coconut source)
                alpha = _coconut_match_set_name_alpha  #330 (line in Coconut source)
                px1 = _coconut_match_set_name_px1  #330 (line in Coconut source)
                px2 = _coconut_match_set_name_px2  #330 (line in Coconut source)
                if (hasattr)(px1, "a"):  #330 (line in Coconut source)

                    return _coconut_tail_call_of(type(px1))(*map(func, count(), px1[:-1], px2[:-1]), alpha(px1.a, px2.a))  #331 (line in Coconut source)
                else:  #330 (line in Coconut source)
                    _coconut_match_check_6 = False  #330 (line in Coconut source)

        if not _coconut_match_check_6:  #332 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #332 (line in Coconut source)
            if TYPE_CHECKING:  #332 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #332 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #332 (line in Coconut source)
                _coconut_match_set_name_px1 = _coconut_sentinel  #332 (line in Coconut source)
                _coconut_match_set_name_px2 = _coconut_sentinel  #332 (line in Coconut source)
                func = _coconut_sentinel  #332 (line in Coconut source)
                px1 = _coconut_sentinel  #332 (line in Coconut source)
                px2 = _coconut_sentinel  #332 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 4) and ("func" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("px1" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("px2" in _coconut_match_kwargs)):  #332 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_args[0]  #332 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("px1")  #332 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("px2")  #332 (line in Coconut source)
                _coconut_match_set_name_px1 = _coconut_match_temp_18  #332 (line in Coconut source)
                _coconut_match_set_name_px2 = _coconut_match_temp_19  #332 (line in Coconut source)
                if not _coconut_match_kwargs:  #332 (line in Coconut source)
                    _coconut_match_check_6 = True  #332 (line in Coconut source)
            if _coconut_match_check_6:  #332 (line in Coconut source)
                func = _coconut_match_set_name_func  #332 (line in Coconut source)
                px1 = _coconut_match_set_name_px1  #332 (line in Coconut source)
                px2 = _coconut_match_set_name_px2  #332 (line in Coconut source)

                return _coconut_tail_call_of(mixWith)(func, px1, px2)  #332 (line in Coconut source)



        if _coconut_match_check_6 is False:  #322 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def mixWithAlpha:', _coconut_match_args, _coconut_match_kwargs)  #322 (line in Coconut source)




if TYPE_CHECKING:  #335 (line in Coconut source)
    @_coconut_tco  #335 (line in Coconut source)
    def colorMap(func: _coconut.typing.Callable[[T.Any], T.Any], px: T.Any) -> T.Any:  #335 (line in Coconut source)
        """
    colorMap :: Pixel a => (PixelBaseComponent a -> PixelBaseComponent a) -> a -> a
    -- applies a function to each component
    """  #335 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #335 (line in Coconut source)
else:  #335 (line in Coconut source)
    @_coconut_tco  #335 (line in Coconut source)
    @_coconut_match_params('0 func, px', {"func": '_coconut.typing.Callable[[T.Any], T.Any]', "px": 'T.Any', "return": 'T.Any'})  #339 (line in Coconut source)
    def colorMap(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #335 (line in Coconut source)
        """
    colorMap :: Pixel a => (PixelBaseComponent a -> PixelBaseComponent a) -> a -> a
    -- applies a function to each component
    """  #335 (line in Coconut source)

        _coconut_match_check_7 = False  # type: _coconut.bool  #335 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #335 (line in Coconut source)

        if TYPE_CHECKING:  #335 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #335 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #335 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #335 (line in Coconut source)
        if not _coconut_match_check_7:  #341 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #341 (line in Coconut source)
            if TYPE_CHECKING:  #341 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #341 (line in Coconut source)
                _coconut_match_set_name_px = _coconut_sentinel  #341 (line in Coconut source)
                func = _coconut_sentinel  #341 (line in Coconut source)
                px = _coconut_sentinel  #341 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("px" in _coconut_match_kwargs)):  #341 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #341 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("px")  #341 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_20  #341 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_21, tuple):  #341 (line in Coconut source)
                    _coconut_match_set_name_px = _coconut_match_temp_21  #341 (line in Coconut source)
                    if not _coconut_match_kwargs:  #341 (line in Coconut source)
                        _coconut_match_check_7 = True  #341 (line in Coconut source)
            if _coconut_match_check_7:  #341 (line in Coconut source)
                func = _coconut_match_set_name_func  #341 (line in Coconut source)
                px = _coconut_match_set_name_px  #341 (line in Coconut source)

                return _coconut_tail_call_of(type(px))(*map(func, px))  #341 (line in Coconut source)

        if not _coconut_match_check_7:  #342 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #342 (line in Coconut source)
            if TYPE_CHECKING:  #342 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #342 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #342 (line in Coconut source)
                _coconut_match_set_name_px = _coconut_sentinel  #342 (line in Coconut source)
                func = _coconut_sentinel  #342 (line in Coconut source)
                px = _coconut_sentinel  #342 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("px" in _coconut_match_kwargs)):  #342 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #342 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("px")  #342 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_22  #342 (line in Coconut source)
                _coconut_match_set_name_px = _coconut_match_temp_23  #342 (line in Coconut source)
                if not _coconut_match_kwargs:  #342 (line in Coconut source)
                    _coconut_match_check_7 = True  #342 (line in Coconut source)
            if _coconut_match_check_7:  #342 (line in Coconut source)
                func = _coconut_match_set_name_func  #342 (line in Coconut source)
                px = _coconut_match_set_name_px  #342 (line in Coconut source)

                return _coconut_tail_call_of(func)(px)  #342 (line in Coconut source)


# Components:



        if _coconut_match_check_7 is False:  #335 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def colorMap:', _coconut_match_args, _coconut_match_kwargs)  #335 (line in Coconut source)




class _coconut_union_ColorPlane(_coconut.union_base):  #348 (line in Coconut source)
    """
    PlaneRed, PlaneGreen, …
    -- which component of a pixel: for extractComponent
    """  #352 (line in Coconut source)
    __slots__ = ()  #348 (line in Coconut source)
    if TYPE_CHECKING:  #348 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[PlaneRed], _coconut.typing.Type[PlaneGreen], _coconut.typing.Type[PlaneBlue], _coconut.typing.Type[PlaneAlpha], _coconut.typing.Type[PlaneLuma], _coconut.typing.Type[PlaneCb], _coconut.typing.Type[PlaneCr], _coconut.typing.Type[PlaneCyan], _coconut.typing.Type[PlaneMagenta], _coconut.typing.Type[PlaneYellow], _coconut.typing.Type[PlaneBlack]], ...]]'  #348 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_ColorPlane]]'  #348 (line in Coconut source)
    else:  #348 (line in Coconut source)
        _coconut_union_variants = ('PlaneRed', 'PlaneGreen', 'PlaneBlue', 'PlaneAlpha', 'PlaneLuma', 'PlaneCb', 'PlaneCr', 'PlaneCyan', 'PlaneMagenta', 'PlaneYellow', 'PlaneBlack')  #348 (line in Coconut source)
_coconut.class_named(_coconut_py_str('ColorPlane'))(_coconut_union_ColorPlane)  #348 (line in Coconut source)
class PlaneRed(_coconut_union_ColorPlane, _coconut.collections.namedtuple("PlaneRed", ()), _coconut.union_variant):  #353 (line in Coconut source)
    __slots__ = ()  #353 (line in Coconut source)
    _coconut_is_data = True  #353 (line in Coconut source)
    __match_args__ = ()  #353 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #353 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #353 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #353 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #353 (line in Coconut source)
    def __eq__(self, other):  #353 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #353 (line in Coconut source)
    def __hash__(self):  #353 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #353 (line in Coconut source)
    if not TYPE_CHECKING:  #353 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #353 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #353 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #353 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #353 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #353 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #353 (line in Coconut source)

class PlaneGreen(_coconut_union_ColorPlane, _coconut.collections.namedtuple("PlaneGreen", ()), _coconut.union_variant):  #354 (line in Coconut source)
    __slots__ = ()  #354 (line in Coconut source)
    _coconut_is_data = True  #354 (line in Coconut source)
    __match_args__ = ()  #354 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #354 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #354 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #354 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #354 (line in Coconut source)
    def __eq__(self, other):  #354 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #354 (line in Coconut source)
    def __hash__(self):  #354 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #354 (line in Coconut source)
    if not TYPE_CHECKING:  #354 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #354 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #354 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #354 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #354 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #354 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #354 (line in Coconut source)

class PlaneBlue(_coconut_union_ColorPlane, _coconut.collections.namedtuple("PlaneBlue", ()), _coconut.union_variant):  #355 (line in Coconut source)
    __slots__ = ()  #355 (line in Coconut source)
    _coconut_is_data = True  #355 (line in Coconut source)
    __match_args__ = ()  #355 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #355 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #355 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #355 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #355 (line in Coconut source)
    def __eq__(self, other):  #355 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #355 (line in Coconut source)
    def __hash__(self):  #355 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #355 (line in Coconut source)
    if not TYPE_CHECKING:  #355 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #355 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #355 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #355 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #355 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #355 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #355 (line in Coconut source)

class PlaneAlpha(_coconut_union_ColorPlane, _coconut.collections.namedtuple("PlaneAlpha", ()), _coconut.union_variant):  #356 (line in Coconut source)
    __slots__ = ()  #356 (line in Coconut source)
    _coconut_is_data = True  #356 (line in Coconut source)
    __match_args__ = ()  #356 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #356 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #356 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #356 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #356 (line in Coconut source)
    def __eq__(self, other):  #356 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #356 (line in Coconut source)
    def __hash__(self):  #356 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #356 (line in Coconut source)
    if not TYPE_CHECKING:  #356 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #356 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #356 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #356 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #356 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #356 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #356 (line in Coconut source)

class PlaneLuma(_coconut_union_ColorPlane, _coconut.collections.namedtuple("PlaneLuma", ()), _coconut.union_variant):  #357 (line in Coconut source)
    __slots__ = ()  #357 (line in Coconut source)
    _coconut_is_data = True  #357 (line in Coconut source)
    __match_args__ = ()  #357 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #357 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #357 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #357 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #357 (line in Coconut source)
    def __eq__(self, other):  #357 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #357 (line in Coconut source)
    def __hash__(self):  #357 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #357 (line in Coconut source)
    if not TYPE_CHECKING:  #357 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #357 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #357 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #357 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #357 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #357 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #357 (line in Coconut source)

class PlaneCb(_coconut_union_ColorPlane, _coconut.collections.namedtuple("PlaneCb", ()), _coconut.union_variant):  #358 (line in Coconut source)
    __slots__ = ()  #358 (line in Coconut source)
    _coconut_is_data = True  #358 (line in Coconut source)
    __match_args__ = ()  #358 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #358 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #358 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #358 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #358 (line in Coconut source)
    def __eq__(self, other):  #358 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #358 (line in Coconut source)
    def __hash__(self):  #358 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #358 (line in Coconut source)
    if not TYPE_CHECKING:  #358 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #358 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #358 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #358 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #358 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #358 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #358 (line in Coconut source)

class PlaneCr(_coconut_union_ColorPlane, _coconut.collections.namedtuple("PlaneCr", ()), _coconut.union_variant):  #359 (line in Coconut source)
    __slots__ = ()  #359 (line in Coconut source)
    _coconut_is_data = True  #359 (line in Coconut source)
    __match_args__ = ()  #359 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #359 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #359 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #359 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #359 (line in Coconut source)
    def __eq__(self, other):  #359 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #359 (line in Coconut source)
    def __hash__(self):  #359 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #359 (line in Coconut source)
    if not TYPE_CHECKING:  #359 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #359 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #359 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #359 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #359 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #359 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #359 (line in Coconut source)

class PlaneCyan(_coconut_union_ColorPlane, _coconut.collections.namedtuple("PlaneCyan", ()), _coconut.union_variant):  #360 (line in Coconut source)
    __slots__ = ()  #360 (line in Coconut source)
    _coconut_is_data = True  #360 (line in Coconut source)
    __match_args__ = ()  #360 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #360 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #360 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #360 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #360 (line in Coconut source)
    def __eq__(self, other):  #360 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #360 (line in Coconut source)
    def __hash__(self):  #360 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #360 (line in Coconut source)
    if not TYPE_CHECKING:  #360 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #360 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #360 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #360 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #360 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #360 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #360 (line in Coconut source)

class PlaneMagenta(_coconut_union_ColorPlane, _coconut.collections.namedtuple("PlaneMagenta", ()), _coconut.union_variant):  #361 (line in Coconut source)
    __slots__ = ()  #361 (line in Coconut source)
    _coconut_is_data = True  #361 (line in Coconut source)
    __match_args__ = ()  #361 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #361 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #361 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #361 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #361 (line in Coconut source)
    def __eq__(self, other):  #361 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #361 (line in Coconut source)
    def __hash__(self):  #361 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #361 (line in Coconut source)
    if not TYPE_CHECKING:  #361 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #361 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #361 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #361 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #361 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #361 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #361 (line in Coconut source)

class PlaneYellow(_coconut_union_ColorPlane, _coconut.collections.namedtuple("PlaneYellow", ()), _coconut.union_variant):  #362 (line in Coconut source)
    __slots__ = ()  #362 (line in Coconut source)
    _coconut_is_data = True  #362 (line in Coconut source)
    __match_args__ = ()  #362 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #362 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #362 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #362 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #362 (line in Coconut source)
    def __eq__(self, other):  #362 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #362 (line in Coconut source)
    def __hash__(self):  #362 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #362 (line in Coconut source)
    if not TYPE_CHECKING:  #362 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #362 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #362 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #362 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #362 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #362 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #362 (line in Coconut source)

class PlaneBlack(_coconut_union_ColorPlane, _coconut.collections.namedtuple("PlaneBlack", ()), _coconut.union_variant):  #363 (line in Coconut source)
    __slots__ = ()  #363 (line in Coconut source)
    _coconut_is_data = True  #363 (line in Coconut source)
    __match_args__ = ()  #363 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #363 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #363 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #363 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #363 (line in Coconut source)
    def __eq__(self, other):  #363 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #363 (line in Coconut source)
    def __hash__(self):  #363 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #363 (line in Coconut source)
    if not TYPE_CHECKING:  #363 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #363 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #363 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #363 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #363 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #363 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #363 (line in Coconut source)



if TYPE_CHECKING:  #348 (line in Coconut source)
    ColorPlane = PlaneRed | PlaneGreen | PlaneBlue | PlaneAlpha | PlaneLuma | PlaneCb | PlaneCr | PlaneCyan | PlaneMagenta | PlaneYellow | PlaneBlack  #348 (line in Coconut source)
else:  #348 (line in Coconut source)
    _coconut_union_ColorPlane.__union_variants__ = (PlaneRed, PlaneGreen, PlaneBlue, PlaneAlpha, PlaneLuma, PlaneCb, PlaneCr, PlaneCyan, PlaneMagenta, PlaneYellow, PlaneBlack)  #348 (line in Coconut source)
    _coconut_union_ColorPlane.__union__ = _coconut_union_ColorPlane  #348 (line in Coconut source)
    ColorPlane = _coconut_union_ColorPlane  #348 (line in Coconut source)

_PLANES: T.Mapping[str, T.Tuple[T.Any, ...]] = frozendict({  #366 (line in Coconut source)
    "Y": (PlaneLuma,),  #367 (line in Coconut source)
    "YA": (PlaneLuma, PlaneAlpha),  #368 (line in Coconut source)
    "RGB": (PlaneRed, PlaneGreen, PlaneBlue),  #369 (line in Coconut source)
    "RGBA": (PlaneRed, PlaneGreen, PlaneBlue, PlaneAlpha),  #370 (line in Coconut source)
    "YCbCr": (PlaneLuma, PlaneCb, PlaneCr),  #371 (line in Coconut source)
    "YCbCrK": (PlaneLuma, PlaneCb, PlaneCr, PlaneBlack),  #372 (line in Coconut source)
    "CMYK": (PlaneCyan, PlaneMagenta, PlaneYellow, PlaneBlack)})  #373 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #366 (line in Coconut source)


@_coconut_tco  #377 (line in Coconut source)
def extractComponent(plane: ColorPlane, img: Image[T.Any]) -> Image[T.Any]:  #377 (line in Coconut source)
    """
    extractComponent :: (Pixel px, ColorPlane px plane) => plane -> Image px -> Image (PixelBaseComponent px)
    -- a greyscale image of one of the components
    """  #381 (line in Coconut source)
    planes = _PLANES[_KINDS[img.pixelType][0]]  #382 (line in Coconut source)
    if type(plane) not in planes:  #383 (line in Coconut source)
        raise ValueError(f"extractComponent: {img.pixelType.__name__} has no {type(plane).__name__}")  #384 (line in Coconut source)
    return _coconut_tail_call_of(unsafeExtractComponent)(planes.index(type(plane)), img)  #385 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(extractComponent)  #377 (line in Coconut source)


def unsafeExtractComponent(i: int, img: Image[T.Any]) -> Image[T.Any]:  #388 (line in Coconut source)
    """
    unsafeExtractComponent :: Int -> Image a -> Image (PixelBaseComponent a)
    -- the one with that number, from 0
    """  #392 (line in Coconut source)
    return Image(  #393 (line in Coconut source)
        img.imageWidth,  #394 (line in Coconut source)
        img.imageHeight,  #395 (line in Coconut source)
        img.imageData[i::componentCount(img.pixelType)],  #396 (line in Coconut source)
        _TYPES[("Y", _KINDS[img.pixelType][1])])  #397 (line in Coconut source)


# Conversions:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unsafeExtractComponent)  #388 (line in Coconut source)


_coconut_typevar_P_3 = _coconut.typing.TypeVar("_coconut_typevar_P_3", infer_variance=True)  #404 (line in Coconut source)

def convertImage(to: T.Type[_coconut_typevar_P_3], img: Image[T.Any]) -> Image[_coconut_typevar_P_3]:  #404 (line in Coconut source)
    """
    convertImage :: ColorSpaceConvertible a b => Image a -> Image b
    -- to any type of pixel, from any other. Alphas are dropped if there's no
    --  place for them, and a greyscale image is made from the luminances
    """  #409 (line in Coconut source)
    (space, code), (to_space, to_code) = _KINDS[img.pixelType], _KINDS[to]  #410 (line in Coconut source)
    if to_code == code and to_space == space:  #411 (line in Coconut source)
        return img  #412 (line in Coconut source)
# (whichever there are fewer bits for)
    losing = "BHIf".index(to_code) < "BHIf".index(code)  #414 (line in Coconut source)
    before = _recoded(code, to_code, img.imageData) if losing else img.imageData  #415 (line in Coconut source)
    moved = _respaced(space, to_space, to_code if losing else code, before)  #416 (line in Coconut source)
    return Image(img.imageWidth, img.imageHeight, moved if losing else _recoded(code, to_code, moved), to)  #417 (line in Coconut source)


#: promoteImage :: ColorConvertible a b => Image a -> Image b
if not TYPE_CHECKING: _coconut_lazy_annotate_def(convertImage)  #404 (line in Coconut source)


promoteImage = convertImage  #421 (line in Coconut source)


_coconut_typevar_P_4 = _coconut.typing.TypeVar("_coconut_typevar_P_4", infer_variance=True)  #424 (line in Coconut source)

@_coconut_tco  #424 (line in Coconut source)
def convertPixel(to: T.Type[_coconut_typevar_P_4], px: T.Any) -> _coconut_typevar_P_4:  #424 (line in Coconut source)
    """
    convertPixel :: ColorSpaceConvertible a b => a -> b
    """  #427 (line in Coconut source)
    return _coconut_tail_call_of(pixelAt)(convertImage(to, imageFrom(1, 1, [px,])), 0, 0)  #428 (line in Coconut source)


#: promotePixel :: ColorConvertible a b => a -> b
if not TYPE_CHECKING: _coconut_lazy_annotate_def(convertPixel)  #424 (line in Coconut source)


promotePixel = convertPixel  #432 (line in Coconut source)


@_coconut_tco  #435 (line in Coconut source)
def convertRGB8(img: Image[T.Any]) -> Image[PixelRGB8]:  #435 (line in Coconut source)
    """
    convertRGB8 :: DynamicImage -> Image PixelRGB8
    """  #438 (line in Coconut source)
    return _coconut_tail_call_of(convertImage)(PixelRGB8, img)  #439 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(convertRGB8)  #435 (line in Coconut source)


@_coconut_tco  #442 (line in Coconut source)
def convertRGB16(img: Image[T.Any]) -> Image[PixelRGB16]:  #442 (line in Coconut source)
    """
    convertRGB16 :: DynamicImage -> Image PixelRGB16
    """  #445 (line in Coconut source)
    return _coconut_tail_call_of(convertImage)(PixelRGB16, img)  #446 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(convertRGB16)  #442 (line in Coconut source)


@_coconut_tco  #449 (line in Coconut source)
def convertRGBA8(img: Image[T.Any]) -> Image[PixelRGBA8]:  #449 (line in Coconut source)
    """
    convertRGBA8 :: DynamicImage -> Image PixelRGBA8
    """  #452 (line in Coconut source)
    return _coconut_tail_call_of(convertImage)(PixelRGBA8, img)  #453 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(convertRGBA8)  #449 (line in Coconut source)


@_coconut_tco  #456 (line in Coconut source)
def dropAlphaLayer(img: Image[T.Any]) -> Image[T.Any]:  #456 (line in Coconut source)
    """
    dropAlphaLayer :: TransparentPixel a b => Image a -> Image b
    """  #459 (line in Coconut source)
    return _coconut_tail_call_of(convertImage)(_opaque_type(img.pixelType), img)  #460 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(dropAlphaLayer)  #456 (line in Coconut source)


def _opaque_type(tp: T.Any) -> T.Any:  #463 (line in Coconut source)
    _coconut_where_space_0, _coconut_where_code_0 = _KINDS[tp]  #465 (line in Coconut source)


    return _TYPES[(_coconut_where_space_0.rstrip("A"), _coconut_where_code_0)]  #464 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_opaque_type)  #463 (line in Coconut source)


@_coconut_tco  #468 (line in Coconut source)
def dropTransparency(px: T.Any) -> T.Any:  #468 (line in Coconut source)
    """
    dropTransparency :: TransparentPixel a b => a -> b
    """  #471 (line in Coconut source)
    return _coconut_tail_call_of(convertPixel)(_opaque_type(_type_of_pixel(px, None)), px)  #472 (line in Coconut source)


#: getTransparency :: TransparentPixel a b => a -> PixelBaseComponent a
if not TYPE_CHECKING: _coconut_lazy_annotate_def(dropTransparency)  #468 (line in Coconut source)


getTransparency = pixelOpacity  #476 (line in Coconut source)


@_coconut_tco  #479 (line in Coconut source)
def extractLumaPlane(img: Image[T.Any]) -> Image[T.Any]:  #479 (line in Coconut source)
    """
    extractLumaPlane :: LumaPlaneExtractable a => Image a -> Image (PixelBaseComponent a)
    -- in greyscale, but as many bits
    """  #483 (line in Coconut source)
    return _coconut_tail_call_of(convertImage)(_TYPES[("Y", _KINDS[img.pixelType][1])], img)  #484 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(extractLumaPlane)  #479 (line in Coconut source)


@_coconut_tco  #487 (line in Coconut source)
def computeLuma(px: T.Any) -> T.Any:  #487 (line in Coconut source)
    """
    computeLuma :: LumaPlaneExtractable a => a -> PixelBaseComponent a
    """  #490 (line in Coconut source)
    return _coconut_tail_call_of(convertPixel)(_TYPES[("Y", _KINDS[_type_of_pixel(px, None)][1])], px)  #491 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(computeLuma)  #487 (line in Coconut source)


if TYPE_CHECKING:  #494 (line in Coconut source)
    @_coconut_tco  #494 (line in Coconut source)
    def _recoded(code: str, to: str, data_: T.Any) -> T.Any:  #494 (line in Coconut source)
        """Components with another number of bits."""  #494 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #494 (line in Coconut source)
else:  #494 (line in Coconut source)
    @_coconut_tco  #494 (line in Coconut source)
    @_coconut_match_params('0 code, to, data_', {"code": 'str', "to": 'str', "data_": 'T.Any', "return": 'T.Any'})  #495 (line in Coconut source)
    def _recoded(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #494 (line in Coconut source)
        """Components with another number of bits."""  #494 (line in Coconut source)

        _coconut_match_check_8 = False  # type: _coconut.bool  #494 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #494 (line in Coconut source)

        if TYPE_CHECKING:  #494 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #494 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #494 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #494 (line in Coconut source)
        if not _coconut_match_check_8:  #497 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #497 (line in Coconut source)
            if TYPE_CHECKING:  #497 (line in Coconut source)
                _coconut_match_set_name_code = _coconut_sentinel  #497 (line in Coconut source)
                _coconut_match_set_name_to = _coconut_sentinel  #497 (line in Coconut source)
                _coconut_match_set_name_data_ = _coconut_sentinel  #497 (line in Coconut source)
                code = _coconut_sentinel  #497 (line in Coconut source)
                to = _coconut_sentinel  #497 (line in Coconut source)
                data_ = _coconut_sentinel  #497 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("code" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("to" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("data_" in _coconut_match_kwargs)):  #497 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("code")  #497 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("to")  #497 (line in Coconut source)
                _coconut_match_temp_26 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("data_")  #497 (line in Coconut source)
                _coconut_match_set_name_code = _coconut_match_temp_24  #497 (line in Coconut source)
                _coconut_match_set_name_to = _coconut_match_temp_25  #497 (line in Coconut source)
                _coconut_match_set_name_data_ = _coconut_match_temp_26  #497 (line in Coconut source)
                if not _coconut_match_kwargs:  #497 (line in Coconut source)
                    _coconut_match_check_8 = True  #497 (line in Coconut source)
            if _coconut_match_check_8:  #497 (line in Coconut source)
                code = _coconut_match_set_name_code  #497 (line in Coconut source)
                to = _coconut_match_set_name_to  #497 (line in Coconut source)
                data_ = _coconut_match_set_name_data_  #497 (line in Coconut source)
                if code == to:  #497 (line in Coconut source)

                    return data_  #497 (line in Coconut source)
                else:  #497 (line in Coconut source)
                    _coconut_match_check_8 = False  #497 (line in Coconut source)

        if not _coconut_match_check_8:  #498 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #498 (line in Coconut source)
            if TYPE_CHECKING:  #498 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #498 (line in Coconut source)
                _coconut_match_set_name_to = _coconut_sentinel  #498 (line in Coconut source)
                _coconut_match_set_name_data_ = _coconut_sentinel  #498 (line in Coconut source)
                to = _coconut_sentinel  #498 (line in Coconut source)
                data_ = _coconut_sentinel  #498 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("to" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("data_" in _coconut_match_kwargs)):  #498 (line in Coconut source)
                if _coconut_match_args[0] == "f":  #498 (line in Coconut source)
                    _coconut_match_temp_27 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("to")  #498 (line in Coconut source)
                    _coconut_match_temp_28 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("data_")  #498 (line in Coconut source)
                    _coconut_match_set_name_to = _coconut_match_temp_27  #498 (line in Coconut source)
                    _coconut_match_set_name_data_ = _coconut_match_temp_28  #498 (line in Coconut source)
                    if not _coconut_match_kwargs:  #498 (line in Coconut source)
                        _coconut_match_check_8 = True  #498 (line in Coconut source)
            if _coconut_match_check_8:  #498 (line in Coconut source)
                to = _coconut_match_set_name_to  #498 (line in Coconut source)
                data_ = _coconut_match_set_name_data_  #498 (line in Coconut source)

                _coconut_where_top_0 = _TOP[to]  #499 (line in Coconut source)
                return _coconut_tail_call_of(_packed)(to, (int(_coconut_where_top_0 * max(0, min(1, x))) for x in data_))  #498 (line in Coconut source)


        if not _coconut_match_check_8:  #500 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #500 (line in Coconut source)
            if TYPE_CHECKING:  #500 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #500 (line in Coconut source)
                _coconut_match_set_name_code = _coconut_sentinel  #500 (line in Coconut source)
                _coconut_match_set_name_data_ = _coconut_sentinel  #500 (line in Coconut source)
                code = _coconut_sentinel  #500 (line in Coconut source)
                data_ = _coconut_sentinel  #500 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("code" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("data_" in _coconut_match_kwargs)):  #500 (line in Coconut source)
                if _coconut_match_args[1] == "f":  #500 (line in Coconut source)
                    _coconut_match_set_name_code = _coconut_match_args[0]  #500 (line in Coconut source)
                    _coconut_match_temp_29 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("data_")  #500 (line in Coconut source)
                    _coconut_match_set_name_data_ = _coconut_match_temp_29  #500 (line in Coconut source)
                    if not _coconut_match_kwargs:  #500 (line in Coconut source)
                        _coconut_match_check_8 = True  #500 (line in Coconut source)
            if _coconut_match_check_8:  #500 (line in Coconut source)
                code = _coconut_match_set_name_code  #500 (line in Coconut source)
                data_ = _coconut_match_set_name_data_  #500 (line in Coconut source)

                _coconut_where_top_1 = _TOP[code]  #501 (line in Coconut source)
                return _coconut_tail_call_of(_packed)("f", (x / _coconut_where_top_1 for x in data_))  #500 (line in Coconut source)


        if not _coconut_match_check_8:  #502 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #502 (line in Coconut source)
            if TYPE_CHECKING:  #502 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #502 (line in Coconut source)
                _coconut_match_set_name_code = _coconut_sentinel  #502 (line in Coconut source)
                _coconut_match_set_name_to = _coconut_sentinel  #502 (line in Coconut source)
                _coconut_match_set_name_data_ = _coconut_sentinel  #502 (line in Coconut source)
                code = _coconut_sentinel  #502 (line in Coconut source)
                to = _coconut_sentinel  #502 (line in Coconut source)
                data_ = _coconut_sentinel  #502 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("code" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("to" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("data_" in _coconut_match_kwargs)):  #502 (line in Coconut source)
                _coconut_match_temp_30 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("code")  #502 (line in Coconut source)
                _coconut_match_temp_31 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("to")  #502 (line in Coconut source)
                _coconut_match_temp_32 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("data_")  #502 (line in Coconut source)
                _coconut_match_set_name_code = _coconut_match_temp_30  #502 (line in Coconut source)
                _coconut_match_set_name_to = _coconut_match_temp_31  #502 (line in Coconut source)
                _coconut_match_set_name_data_ = _coconut_match_temp_32  #502 (line in Coconut source)
                if not _coconut_match_kwargs:  #502 (line in Coconut source)
                    _coconut_match_check_8 = True  #502 (line in Coconut source)
            if _coconut_match_check_8:  #502 (line in Coconut source)
                code = _coconut_match_set_name_code  #502 (line in Coconut source)
                to = _coconut_match_set_name_to  #502 (line in Coconut source)
                data_ = _coconut_match_set_name_data_  #502 (line in Coconut source)
                if _TOP[code] < _TOP[to]:  #502 (line in Coconut source)

                    _coconut_where_scale_0 = _TOP[to] // _TOP[code]  #503 (line in Coconut source)
                    return _coconut_tail_call_of(_packed)(to, [x * _coconut_where_scale_0 for x in data_])  #502 (line in Coconut source)

                else:  #502 (line in Coconut source)
                    _coconut_match_check_8 = False  #502 (line in Coconut source)

        if not _coconut_match_check_8:  #504 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #504 (line in Coconut source)
            if TYPE_CHECKING:  #504 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #504 (line in Coconut source)
                _coconut_match_set_name_code = _coconut_sentinel  #504 (line in Coconut source)
                _coconut_match_set_name_to = _coconut_sentinel  #504 (line in Coconut source)
                _coconut_match_set_name_data_ = _coconut_sentinel  #504 (line in Coconut source)
                code = _coconut_sentinel  #504 (line in Coconut source)
                to = _coconut_sentinel  #504 (line in Coconut source)
                data_ = _coconut_sentinel  #504 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("code" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("to" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("data_" in _coconut_match_kwargs)):  #504 (line in Coconut source)
                _coconut_match_temp_33 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("code")  #504 (line in Coconut source)
                _coconut_match_temp_34 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("to")  #504 (line in Coconut source)
                _coconut_match_temp_35 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("data_")  #504 (line in Coconut source)
                _coconut_match_set_name_code = _coconut_match_temp_33  #504 (line in Coconut source)
                _coconut_match_set_name_to = _coconut_match_temp_34  #504 (line in Coconut source)
                _coconut_match_set_name_data_ = _coconut_match_temp_35  #504 (line in Coconut source)
                if not _coconut_match_kwargs:  #504 (line in Coconut source)
                    _coconut_match_check_8 = True  #504 (line in Coconut source)
            if _coconut_match_check_8:  #504 (line in Coconut source)
                code = _coconut_match_set_name_code  #504 (line in Coconut source)
                to = _coconut_match_set_name_to  #504 (line in Coconut source)
                data_ = _coconut_match_set_name_data_  #504 (line in Coconut source)

                _coconut_where_scale_1 = (_TOP[code] + 1) // (_TOP[to] + 1)  #505 (line in Coconut source)


                return _coconut_tail_call_of(_packed)(to, [x // _coconut_where_scale_1 for x in data_])  #504 (line in Coconut source)


        if _coconut_match_check_8 is False:  #494 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _recoded:', _coconut_match_args, _coconut_match_kwargs)  #494 (line in Coconut source)




@_coconut_tco  #505 (line in Coconut source)
def _respaced(space: str, to: str, code: str, data_: T.Any) -> T.Any:  #508 (line in Coconut source)
    """Components in another color space."""  #509 (line in Coconut source)
    if space == to:  #510 (line in Coconut source)
        return data_  #511 (line in Coconut source)
    planes = [data_[i::_COUNTS[space]] for i in range(_COUNTS[space])]  #512 (line in Coconut source)
    moved = _moved(space, to, _TOP[code], planes)  #513 (line in Coconut source)
    if not data_:  #514 (line in Coconut source)
        return data_[:0]  #514 (line in Coconut source)
    return _coconut_tail_call_of(_packed)(code, moved[0] if len(moved) == 1 else (flatten)(zip(*moved)))  #514 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_respaced)  #508 (line in Coconut source)


if TYPE_CHECKING:  #517 (line in Coconut source)
    _Planes = _coconut.TypeAliasType("_Planes", 'T.List[T.Any]')  # type: _coconut.typing.TypeAlias  #517 (line in Coconut source)
else:  #517 (line in Coconut source)
    _Planes = _coconut_type_alias('_Planes', 'T.List[T.Any]', _coconut.globals())  #517 (line in Coconut source)



if TYPE_CHECKING:  #520 (line in Coconut source)
    @_coconut_tco  #520 (line in Coconut source)
    def _moved(space: str, to: str, top: int, planes: _Planes) -> _Planes:  #520 (line in Coconut source)
        """Planes of components in another color space, where top is as bright as they can be."""  #520 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #520 (line in Coconut source)
else:  #520 (line in Coconut source)
    @_coconut_tco  #520 (line in Coconut source)
    @_coconut_match_params('0 space, to, top, planes', {"space": 'str', "to": 'str', "top": 'int', "planes": '_Planes', "return": '_Planes'})  #521 (line in Coconut source)
    def _moved(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #520 (line in Coconut source)
        """Planes of components in another color space, where top is as bright as they can be."""  #520 (line in Coconut source)
        def _coconut_mock_0(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #520 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #520 (line in Coconut source)
        while True:  #520 (line in Coconut source)

            _coconut_match_check_9 = False  # type: _coconut.bool  #520 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #520 (line in Coconut source)

            if TYPE_CHECKING:  #520 (line in Coconut source)
                _coconut_match_args_orig = _coconut_match_args  #520 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #520 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #520 (line in Coconut source)
            if not _coconut_match_check_9:  #523 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #523 (line in Coconut source)
                if TYPE_CHECKING:  #523 (line in Coconut source)
                    _coconut_match_set_name_space = _coconut_sentinel  #523 (line in Coconut source)
                    _coconut_match_set_name_to = _coconut_sentinel  #523 (line in Coconut source)
                    _coconut_match_set_name_planes = _coconut_sentinel  #523 (line in Coconut source)
                    space = _coconut_sentinel  #523 (line in Coconut source)
                    to = _coconut_sentinel  #523 (line in Coconut source)
                    planes = _coconut_sentinel  #523 (line in Coconut source)
                if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ("space" not in _coconut_match_kwargs) and ("to" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("planes" in _coconut_match_kwargs)):  #523 (line in Coconut source)
                    _coconut_match_set_name_space = _coconut_match_args[0]  #523 (line in Coconut source)
                    _coconut_match_set_name_to = _coconut_match_args[1]  #523 (line in Coconut source)
                    _coconut_match_temp_36 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("planes")  #523 (line in Coconut source)
                    _coconut_match_set_name_planes = _coconut_match_temp_36  #523 (line in Coconut source)
                    if not _coconut_match_kwargs:  #523 (line in Coconut source)
                        _coconut_match_check_9 = True  #523 (line in Coconut source)
                if _coconut_match_check_9:  #523 (line in Coconut source)
                    space = _coconut_match_set_name_space  #523 (line in Coconut source)
                    to = _coconut_match_set_name_to  #523 (line in Coconut source)
                    planes = _coconut_match_set_name_planes  #523 (line in Coconut source)
                    if space == to:  #523 (line in Coconut source)

                        return planes  #523 (line in Coconut source)
                    else:  #523 (line in Coconut source)
                        _coconut_match_check_9 = False  #523 (line in Coconut source)

            if not _coconut_match_check_9:  #524 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #524 (line in Coconut source)
                if TYPE_CHECKING:  #524 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #524 (line in Coconut source)
                    _coconut_match_set_name_top = _coconut_sentinel  #524 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_sentinel  #524 (line in Coconut source)
                    top = _coconut_sentinel  #524 (line in Coconut source)
                    y = _coconut_sentinel  #524 (line in Coconut source)
                if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("top" not in _coconut_match_kwargs):  #524 (line in Coconut source)
                    if (_coconut_match_args[0] == "Y") and (_coconut_match_args[1] == "YA"):  #524 (line in Coconut source)
                        _coconut_match_set_name_top = _coconut_match_args[2]  #524 (line in Coconut source)
                        _coconut_match_temp_37 = _coconut_match_args[3]  #524 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_37, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_37, _coconut.list) or _coconut.isinstance(_coconut_match_temp_37, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_37) == 1):  #524 (line in Coconut source)
                            _coconut_match_set_name_y = _coconut_match_temp_37[0]  #524 (line in Coconut source)
                            if not _coconut_match_kwargs:  #524 (line in Coconut source)
                                _coconut_match_check_9 = True  #524 (line in Coconut source)
                if _coconut_match_check_9:  #524 (line in Coconut source)
                    top = _coconut_match_set_name_top  #524 (line in Coconut source)
                    y = _coconut_match_set_name_y  #524 (line in Coconut source)
                    if _coconut_match_check_9 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_37, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_37, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_37, _coconut.str_like_types)):  #524 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _moved:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #524 (line in Coconut source)

                    return [y, [top,] * len(y)]  #524 (line in Coconut source)

            if not _coconut_match_check_9:  #525 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #525 (line in Coconut source)
                if TYPE_CHECKING:  #525 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #525 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_sentinel  #525 (line in Coconut source)
                    y = _coconut_sentinel  #525 (line in Coconut source)
                if _coconut_match_args_len == 4:  #525 (line in Coconut source)
                    if (_coconut_match_args[0] == "Y") and (_coconut_match_args[1] == "RGB"):  #525 (line in Coconut source)
                        _coconut_match_temp_38 = _coconut_match_args[3]  #525 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_38, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_38, _coconut.list) or _coconut.isinstance(_coconut_match_temp_38, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_38) == 1):  #525 (line in Coconut source)
                            _coconut_match_set_name_y = _coconut_match_temp_38[0]  #525 (line in Coconut source)
                            if not _coconut_match_kwargs:  #525 (line in Coconut source)
                                _coconut_match_check_9 = True  #525 (line in Coconut source)
                if _coconut_match_check_9:  #525 (line in Coconut source)
                    y = _coconut_match_set_name_y  #525 (line in Coconut source)
                    if _coconut_match_check_9 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_38, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_38, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_38, _coconut.str_like_types)):  #525 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _moved:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #525 (line in Coconut source)

                    return [y, y, y]  #525 (line in Coconut source)

            if not _coconut_match_check_9:  #526 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #526 (line in Coconut source)
                if TYPE_CHECKING:  #526 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #526 (line in Coconut source)
                    _coconut_match_set_name_top = _coconut_sentinel  #526 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_sentinel  #526 (line in Coconut source)
                    top = _coconut_sentinel  #526 (line in Coconut source)
                    y = _coconut_sentinel  #526 (line in Coconut source)
                if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("top" not in _coconut_match_kwargs):  #526 (line in Coconut source)
                    if (_coconut_match_args[0] == "Y") and (_coconut_match_args[1] == "RGBA"):  #526 (line in Coconut source)
                        _coconut_match_set_name_top = _coconut_match_args[2]  #526 (line in Coconut source)
                        _coconut_match_temp_39 = _coconut_match_args[3]  #526 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_39, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_39, _coconut.list) or _coconut.isinstance(_coconut_match_temp_39, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_39) == 1):  #526 (line in Coconut source)
                            _coconut_match_set_name_y = _coconut_match_temp_39[0]  #526 (line in Coconut source)
                            if not _coconut_match_kwargs:  #526 (line in Coconut source)
                                _coconut_match_check_9 = True  #526 (line in Coconut source)
                if _coconut_match_check_9:  #526 (line in Coconut source)
                    top = _coconut_match_set_name_top  #526 (line in Coconut source)
                    y = _coconut_match_set_name_y  #526 (line in Coconut source)
                    if _coconut_match_check_9 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_39, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_39, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_39, _coconut.str_like_types)):  #526 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _moved:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #526 (line in Coconut source)

                    return [y, y, y, [top,] * len(y)]  #526 (line in Coconut source)

            if not _coconut_match_check_9:  #527 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #527 (line in Coconut source)
                if TYPE_CHECKING:  #527 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #527 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_sentinel  #527 (line in Coconut source)
                    y = _coconut_sentinel  #527 (line in Coconut source)
                if _coconut_match_args_len == 4:  #527 (line in Coconut source)
                    if (_coconut_match_args[0] == "YA") and (_coconut_match_args[1] == "Y"):  #527 (line in Coconut source)
                        _coconut_match_temp_40 = _coconut_match_args[3]  #527 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_40, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_40, _coconut.list) or _coconut.isinstance(_coconut_match_temp_40, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_40) == 2):  #527 (line in Coconut source)
                            _coconut_match_set_name_y = _coconut_match_temp_40[0]  #527 (line in Coconut source)
                            if not _coconut_match_kwargs:  #527 (line in Coconut source)
                                _coconut_match_check_9 = True  #527 (line in Coconut source)
                if _coconut_match_check_9:  #527 (line in Coconut source)
                    y = _coconut_match_set_name_y  #527 (line in Coconut source)
                    if _coconut_match_check_9 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_40, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_40, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_40, _coconut.str_like_types)):  #527 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _moved:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #527 (line in Coconut source)

                    return [y,]  #527 (line in Coconut source)

            if not _coconut_match_check_9:  #528 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #528 (line in Coconut source)
                if TYPE_CHECKING:  #528 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #528 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_sentinel  #528 (line in Coconut source)
                    _coconut_match_set_name_a = _coconut_sentinel  #528 (line in Coconut source)
                    y = _coconut_sentinel  #528 (line in Coconut source)
                    a = _coconut_sentinel  #528 (line in Coconut source)
                if _coconut_match_args_len == 4:  #528 (line in Coconut source)
                    if (_coconut_match_args[0] == "YA") and (_coconut_match_args[1] == "RGBA"):  #528 (line in Coconut source)
                        _coconut_match_temp_41 = _coconut_match_args[3]  #528 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_41, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_41, _coconut.list) or _coconut.isinstance(_coconut_match_temp_41, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_41) == 2):  #528 (line in Coconut source)
                            _coconut_match_set_name_y = _coconut_match_temp_41[0]  #528 (line in Coconut source)
                            _coconut_match_set_name_a = _coconut_match_temp_41[1]  #528 (line in Coconut source)
                            if not _coconut_match_kwargs:  #528 (line in Coconut source)
                                _coconut_match_check_9 = True  #528 (line in Coconut source)
                if _coconut_match_check_9:  #528 (line in Coconut source)
                    y = _coconut_match_set_name_y  #528 (line in Coconut source)
                    a = _coconut_match_set_name_a  #528 (line in Coconut source)
                    if _coconut_match_check_9 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_41, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_41, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_41, _coconut.str_like_types)):  #528 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _moved:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #528 (line in Coconut source)

                    return [y, y, y, a]  #528 (line in Coconut source)

            if not _coconut_match_check_9:  #529 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #529 (line in Coconut source)
                if TYPE_CHECKING:  #529 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #529 (line in Coconut source)
                    _coconut_match_set_name_to = _coconut_sentinel  #529 (line in Coconut source)
                    _coconut_match_set_name_top = _coconut_sentinel  #529 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_sentinel  #529 (line in Coconut source)
                    to = _coconut_sentinel  #529 (line in Coconut source)
                    top = _coconut_sentinel  #529 (line in Coconut source)
                    y = _coconut_sentinel  #529 (line in Coconut source)
                if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("to" not in _coconut_match_kwargs) and ("top" not in _coconut_match_kwargs):  #529 (line in Coconut source)
                    if _coconut_match_args[0] == "YA":  #529 (line in Coconut source)
                        _coconut_match_set_name_to = _coconut_match_args[1]  #529 (line in Coconut source)
                        _coconut_match_set_name_top = _coconut_match_args[2]  #529 (line in Coconut source)
                        _coconut_match_temp_42 = _coconut_match_args[3]  #529 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_42, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_42, _coconut.list) or _coconut.isinstance(_coconut_match_temp_42, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_42) == 2):  #529 (line in Coconut source)
                            _coconut_match_set_name_y = _coconut_match_temp_42[0]  #529 (line in Coconut source)
                            if not _coconut_match_kwargs:  #529 (line in Coconut source)
                                _coconut_match_check_9 = True  #529 (line in Coconut source)
                if _coconut_match_check_9:  #529 (line in Coconut source)
                    to = _coconut_match_set_name_to  #529 (line in Coconut source)
                    top = _coconut_match_set_name_top  #529 (line in Coconut source)
                    y = _coconut_match_set_name_y  #529 (line in Coconut source)
                    if _coconut_match_check_9 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_42, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_42, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_42, _coconut.str_like_types)):  #529 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _moved:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #529 (line in Coconut source)

                    try:  #529 (line in Coconut source)
                        _coconut_tre_check_0 = _moved is _coconut_recursive_func_0  #529 (line in Coconut source)
                    except _coconut.NameError:  #529 (line in Coconut source)
                        _coconut_tre_check_0 = False  #529 (line in Coconut source)
                    if _coconut_tre_check_0:  #529 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0("Y", to, top, [y,])  #529 (line in Coconut source)
                        continue  #529 (line in Coconut source)
                    else:  #529 (line in Coconut source)
                        return _coconut_tail_call_of(_moved)("Y", to, top, [y,])  #529 (line in Coconut source)


            if not _coconut_match_check_9:  #530 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #530 (line in Coconut source)
                if TYPE_CHECKING:  #530 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #530 (line in Coconut source)
                    _coconut_match_set_name_top = _coconut_sentinel  #530 (line in Coconut source)
                    _coconut_match_set_name_r = _coconut_sentinel  #530 (line in Coconut source)
                    _coconut_match_set_name_g = _coconut_sentinel  #530 (line in Coconut source)
                    _coconut_match_set_name_b = _coconut_sentinel  #530 (line in Coconut source)
                    top = _coconut_sentinel  #530 (line in Coconut source)
                    r = _coconut_sentinel  #530 (line in Coconut source)
                    g = _coconut_sentinel  #530 (line in Coconut source)
                    b = _coconut_sentinel  #530 (line in Coconut source)
                if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("top" not in _coconut_match_kwargs):  #530 (line in Coconut source)
                    if (_coconut_match_args[0] == "RGB") and (_coconut_match_args[1] == "RGBA"):  #530 (line in Coconut source)
                        _coconut_match_set_name_top = _coconut_match_args[2]  #530 (line in Coconut source)
                        _coconut_match_temp_43 = _coconut_match_args[3]  #530 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_43, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_43, _coconut.list) or _coconut.isinstance(_coconut_match_temp_43, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_43) == 3):  #530 (line in Coconut source)
                            _coconut_match_set_name_r = _coconut_match_temp_43[0]  #530 (line in Coconut source)
                            _coconut_match_set_name_g = _coconut_match_temp_43[1]  #530 (line in Coconut source)
                            _coconut_match_set_name_b = _coconut_match_temp_43[2]  #530 (line in Coconut source)
                            if not _coconut_match_kwargs:  #530 (line in Coconut source)
                                _coconut_match_check_9 = True  #530 (line in Coconut source)
                if _coconut_match_check_9:  #530 (line in Coconut source)
                    top = _coconut_match_set_name_top  #530 (line in Coconut source)
                    r = _coconut_match_set_name_r  #530 (line in Coconut source)
                    g = _coconut_match_set_name_g  #530 (line in Coconut source)
                    b = _coconut_match_set_name_b  #530 (line in Coconut source)
                    if _coconut_match_check_9 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_43, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_43, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_43, _coconut.str_like_types)):  #530 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _moved:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #530 (line in Coconut source)

                    return [r, g, b, [top,] * len(r)]  #530 (line in Coconut source)

            if not _coconut_match_check_9:  #531 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #531 (line in Coconut source)
                if TYPE_CHECKING:  #531 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #531 (line in Coconut source)
                    _coconut_match_set_name_top = _coconut_sentinel  #531 (line in Coconut source)
                    _coconut_match_set_name_r = _coconut_sentinel  #531 (line in Coconut source)
                    _coconut_match_set_name_g = _coconut_sentinel  #531 (line in Coconut source)
                    _coconut_match_set_name_b = _coconut_sentinel  #531 (line in Coconut source)
                    top = _coconut_sentinel  #531 (line in Coconut source)
                    r = _coconut_sentinel  #531 (line in Coconut source)
                    g = _coconut_sentinel  #531 (line in Coconut source)
                    b = _coconut_sentinel  #531 (line in Coconut source)
                if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("top" not in _coconut_match_kwargs):  #531 (line in Coconut source)
                    if (_coconut_match_args[0] == "RGB") and (_coconut_match_args[1] == "Y"):  #531 (line in Coconut source)
                        _coconut_match_set_name_top = _coconut_match_args[2]  #531 (line in Coconut source)
                        _coconut_match_temp_44 = _coconut_match_args[3]  #531 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_44, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_44, _coconut.list) or _coconut.isinstance(_coconut_match_temp_44, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_44) == 3):  #531 (line in Coconut source)
                            _coconut_match_set_name_r = _coconut_match_temp_44[0]  #531 (line in Coconut source)
                            _coconut_match_set_name_g = _coconut_match_temp_44[1]  #531 (line in Coconut source)
                            _coconut_match_set_name_b = _coconut_match_temp_44[2]  #531 (line in Coconut source)
                            if not _coconut_match_kwargs:  #531 (line in Coconut source)
                                _coconut_match_check_9 = True  #531 (line in Coconut source)
                if _coconut_match_check_9:  #531 (line in Coconut source)
                    top = _coconut_match_set_name_top  #531 (line in Coconut source)
                    r = _coconut_match_set_name_r  #531 (line in Coconut source)
                    g = _coconut_match_set_name_g  #531 (line in Coconut source)
                    b = _coconut_match_set_name_b  #531 (line in Coconut source)
                    if _coconut_match_check_9 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_44, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_44, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_44, _coconut.str_like_types)):  #531 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _moved:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #531 (line in Coconut source)

                    return [[_luma(top, *px) for px in zip(r, g, b)],]  #531 (line in Coconut source)

            if not _coconut_match_check_9:  #532 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #532 (line in Coconut source)
                if TYPE_CHECKING:  #532 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #532 (line in Coconut source)
                    _coconut_match_set_name_top = _coconut_sentinel  #532 (line in Coconut source)
                    _coconut_match_set_name_planes = _coconut_sentinel  #532 (line in Coconut source)
                    top = _coconut_sentinel  #532 (line in Coconut source)
                    planes = _coconut_sentinel  #532 (line in Coconut source)
                if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 2) != ("top" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("planes" in _coconut_match_kwargs)):  #532 (line in Coconut source)
                    if (_coconut_match_args[0] == "RGB") and (_coconut_match_args[1] == "YA"):  #532 (line in Coconut source)
                        _coconut_match_temp_45 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("top")  #532 (line in Coconut source)
                        _coconut_match_temp_46 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("planes")  #532 (line in Coconut source)
                        _coconut_match_set_name_top = _coconut_match_temp_45  #532 (line in Coconut source)
                        _coconut_match_set_name_planes = _coconut_match_temp_46  #532 (line in Coconut source)
                        if not _coconut_match_kwargs:  #532 (line in Coconut source)
                            _coconut_match_check_9 = True  #532 (line in Coconut source)
                if _coconut_match_check_9:  #532 (line in Coconut source)
                    top = _coconut_match_set_name_top  #532 (line in Coconut source)
                    planes = _coconut_match_set_name_planes  #532 (line in Coconut source)

                    return [*_moved("RGB", "Y", top, planes), [top,] * len(planes[0])]  #532 (line in Coconut source)

            if not _coconut_match_check_9:  #533 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #533 (line in Coconut source)
                if TYPE_CHECKING:  #533 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #533 (line in Coconut source)
                    _coconut_match_set_name_top = _coconut_sentinel  #533 (line in Coconut source)
                    _coconut_match_set_name_r = _coconut_sentinel  #533 (line in Coconut source)
                    _coconut_match_set_name_g = _coconut_sentinel  #533 (line in Coconut source)
                    _coconut_match_set_name_b = _coconut_sentinel  #533 (line in Coconut source)
                    top = _coconut_sentinel  #533 (line in Coconut source)
                    r = _coconut_sentinel  #533 (line in Coconut source)
                    g = _coconut_sentinel  #533 (line in Coconut source)
                    b = _coconut_sentinel  #533 (line in Coconut source)
                if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("top" not in _coconut_match_kwargs):  #533 (line in Coconut source)
                    if (_coconut_match_args[0] == "RGB") and (_coconut_match_args[1] == "CMYK"):  #533 (line in Coconut source)
                        _coconut_match_set_name_top = _coconut_match_args[2]  #533 (line in Coconut source)
                        _coconut_match_temp_47 = _coconut_match_args[3]  #533 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_47, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_47, _coconut.list) or _coconut.isinstance(_coconut_match_temp_47, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_47) == 3):  #533 (line in Coconut source)
                            _coconut_match_set_name_r = _coconut_match_temp_47[0]  #533 (line in Coconut source)
                            _coconut_match_set_name_g = _coconut_match_temp_47[1]  #533 (line in Coconut source)
                            _coconut_match_set_name_b = _coconut_match_temp_47[2]  #533 (line in Coconut source)
                            if not _coconut_match_kwargs:  #533 (line in Coconut source)
                                _coconut_match_check_9 = True  #533 (line in Coconut source)
                if _coconut_match_check_9:  #533 (line in Coconut source)
                    top = _coconut_match_set_name_top  #533 (line in Coconut source)
                    r = _coconut_match_set_name_r  #533 (line in Coconut source)
                    g = _coconut_match_set_name_g  #533 (line in Coconut source)
                    b = _coconut_match_set_name_b  #533 (line in Coconut source)
                    if _coconut_match_check_9 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_47, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_47, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_47, _coconut.str_like_types)):  #533 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _moved:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #533 (line in Coconut source)

                    return _coconut_tail_call_of((_planes_of))([_rgb_to_cmyk(top, *px) for px in zip(r, g, b)])  #533 (line in Coconut source)

            if not _coconut_match_check_9:  #534 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #534 (line in Coconut source)
                if TYPE_CHECKING:  #534 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #534 (line in Coconut source)
                    _coconut_match_set_name_r = _coconut_sentinel  #534 (line in Coconut source)
                    _coconut_match_set_name_g = _coconut_sentinel  #534 (line in Coconut source)
                    _coconut_match_set_name_b = _coconut_sentinel  #534 (line in Coconut source)
                    r = _coconut_sentinel  #534 (line in Coconut source)
                    g = _coconut_sentinel  #534 (line in Coconut source)
                    b = _coconut_sentinel  #534 (line in Coconut source)
                if _coconut_match_args_len == 4:  #534 (line in Coconut source)
                    if (_coconut_match_args[0] == "RGB") and (_coconut_match_args[1] == "YCbCr"):  #534 (line in Coconut source)
                        _coconut_match_temp_48 = _coconut_match_args[3]  #534 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_48, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_48, _coconut.list) or _coconut.isinstance(_coconut_match_temp_48, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_48) == 3):  #534 (line in Coconut source)
                            _coconut_match_set_name_r = _coconut_match_temp_48[0]  #534 (line in Coconut source)
                            _coconut_match_set_name_g = _coconut_match_temp_48[1]  #534 (line in Coconut source)
                            _coconut_match_set_name_b = _coconut_match_temp_48[2]  #534 (line in Coconut source)
                            if not _coconut_match_kwargs:  #534 (line in Coconut source)
                                _coconut_match_check_9 = True  #534 (line in Coconut source)
                if _coconut_match_check_9:  #534 (line in Coconut source)
                    r = _coconut_match_set_name_r  #534 (line in Coconut source)
                    g = _coconut_match_set_name_g  #534 (line in Coconut source)
                    b = _coconut_match_set_name_b  #534 (line in Coconut source)
                    if _coconut_match_check_9 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_48, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_48, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_48, _coconut.str_like_types)):  #534 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _moved:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #534 (line in Coconut source)

                    return _coconut_tail_call_of((_planes_of))([_rgb_to_ycbcr(*px) for px in zip(r, g, b)])  #534 (line in Coconut source)

            if not _coconut_match_check_9:  #535 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #535 (line in Coconut source)
                if TYPE_CHECKING:  #535 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #535 (line in Coconut source)
                    _coconut_match_set_name_top = _coconut_sentinel  #535 (line in Coconut source)
                    _coconut_match_set_name_planes = _coconut_sentinel  #535 (line in Coconut source)
                    top = _coconut_sentinel  #535 (line in Coconut source)
                    planes = _coconut_sentinel  #535 (line in Coconut source)
                if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 2) != ("top" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("planes" in _coconut_match_kwargs)):  #535 (line in Coconut source)
                    if (_coconut_match_args[0] == "RGB") and (_coconut_match_args[1] == "YCbCrK"):  #535 (line in Coconut source)
                        _coconut_match_temp_49 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("top")  #535 (line in Coconut source)
                        _coconut_match_temp_50 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("planes")  #535 (line in Coconut source)
                        _coconut_match_set_name_top = _coconut_match_temp_49  #535 (line in Coconut source)
                        _coconut_match_set_name_planes = _coconut_match_temp_50  #535 (line in Coconut source)
                        if not _coconut_match_kwargs:  #535 (line in Coconut source)
                            _coconut_match_check_9 = True  #535 (line in Coconut source)
                if _coconut_match_check_9:  #535 (line in Coconut source)
                    top = _coconut_match_set_name_top  #535 (line in Coconut source)
                    planes = _coconut_match_set_name_planes  #535 (line in Coconut source)

                    [*_coconut_where_colors_0, _coconut_where_k_0] = _moved("RGB", "CMYK", top, planes)  #536 (line in Coconut source)
                    return [*_moved("RGB", "YCbCr", top, [[top - x for x in plane] for plane in _coconut_where_colors_0]), _coconut_where_k_0]  #535 (line in Coconut source)


            if not _coconut_match_check_9:  #537 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #537 (line in Coconut source)
                if TYPE_CHECKING:  #537 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #537 (line in Coconut source)
                    _coconut_match_set_name_top = _coconut_sentinel  #537 (line in Coconut source)
                    _coconut_match_set_name_r = _coconut_sentinel  #537 (line in Coconut source)
                    _coconut_match_set_name_g = _coconut_sentinel  #537 (line in Coconut source)
                    _coconut_match_set_name_b = _coconut_sentinel  #537 (line in Coconut source)
                    _coconut_match_set_name_a = _coconut_sentinel  #537 (line in Coconut source)
                    top = _coconut_sentinel  #537 (line in Coconut source)
                    r = _coconut_sentinel  #537 (line in Coconut source)
                    g = _coconut_sentinel  #537 (line in Coconut source)
                    b = _coconut_sentinel  #537 (line in Coconut source)
                    a = _coconut_sentinel  #537 (line in Coconut source)
                if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("top" not in _coconut_match_kwargs):  #537 (line in Coconut source)
                    if (_coconut_match_args[0] == "RGBA") and (_coconut_match_args[1] == "YA"):  #537 (line in Coconut source)
                        _coconut_match_set_name_top = _coconut_match_args[2]  #537 (line in Coconut source)
                        _coconut_match_temp_51 = _coconut_match_args[3]  #537 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_51, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_51, _coconut.list) or _coconut.isinstance(_coconut_match_temp_51, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_51) == 4):  #537 (line in Coconut source)
                            _coconut_match_set_name_r = _coconut_match_temp_51[0]  #537 (line in Coconut source)
                            _coconut_match_set_name_g = _coconut_match_temp_51[1]  #537 (line in Coconut source)
                            _coconut_match_set_name_b = _coconut_match_temp_51[2]  #537 (line in Coconut source)
                            _coconut_match_set_name_a = _coconut_match_temp_51[3]  #537 (line in Coconut source)
                            if not _coconut_match_kwargs:  #537 (line in Coconut source)
                                _coconut_match_check_9 = True  #537 (line in Coconut source)
                if _coconut_match_check_9:  #537 (line in Coconut source)
                    top = _coconut_match_set_name_top  #537 (line in Coconut source)
                    r = _coconut_match_set_name_r  #537 (line in Coconut source)
                    g = _coconut_match_set_name_g  #537 (line in Coconut source)
                    b = _coconut_match_set_name_b  #537 (line in Coconut source)
                    a = _coconut_match_set_name_a  #537 (line in Coconut source)
                    if _coconut_match_check_9 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_51, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_51, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_51, _coconut.str_like_types)):  #537 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _moved:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #537 (line in Coconut source)

                    return [*_moved("RGB", "Y", top, [r, g, b]), a]  #537 (line in Coconut source)

            if not _coconut_match_check_9:  #538 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #538 (line in Coconut source)
                if TYPE_CHECKING:  #538 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #538 (line in Coconut source)
                    _coconut_match_set_name_to = _coconut_sentinel  #538 (line in Coconut source)
                    _coconut_match_set_name_top = _coconut_sentinel  #538 (line in Coconut source)
                    _coconut_match_set_name_r = _coconut_sentinel  #538 (line in Coconut source)
                    _coconut_match_set_name_g = _coconut_sentinel  #538 (line in Coconut source)
                    _coconut_match_set_name_b = _coconut_sentinel  #538 (line in Coconut source)
                    to = _coconut_sentinel  #538 (line in Coconut source)
                    top = _coconut_sentinel  #538 (line in Coconut source)
                    r = _coconut_sentinel  #538 (line in Coconut source)
                    g = _coconut_sentinel  #538 (line in Coconut source)
                    b = _coconut_sentinel  #538 (line in Coconut source)
                if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("to" not in _coconut_match_kwargs) and ("top" not in _coconut_match_kwargs):  #538 (line in Coconut source)
                    if _coconut_match_args[0] == "RGBA":  #538 (line in Coconut source)
                        _coconut_match_set_name_to = _coconut_match_args[1]  #538 (line in Coconut source)
                        _coconut_match_set_name_top = _coconut_match_args[2]  #538 (line in Coconut source)
                        _coconut_match_temp_52 = _coconut_match_args[3]  #538 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_52, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_52, _coconut.list) or _coconut.isinstance(_coconut_match_temp_52, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_52) == 4):  #538 (line in Coconut source)
                            _coconut_match_set_name_r = _coconut_match_temp_52[0]  #538 (line in Coconut source)
                            _coconut_match_set_name_g = _coconut_match_temp_52[1]  #538 (line in Coconut source)
                            _coconut_match_set_name_b = _coconut_match_temp_52[2]  #538 (line in Coconut source)
                            if not _coconut_match_kwargs:  #538 (line in Coconut source)
                                _coconut_match_check_9 = True  #538 (line in Coconut source)
                if _coconut_match_check_9:  #538 (line in Coconut source)
                    to = _coconut_match_set_name_to  #538 (line in Coconut source)
                    top = _coconut_match_set_name_top  #538 (line in Coconut source)
                    r = _coconut_match_set_name_r  #538 (line in Coconut source)
                    g = _coconut_match_set_name_g  #538 (line in Coconut source)
                    b = _coconut_match_set_name_b  #538 (line in Coconut source)
                    if _coconut_match_check_9 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_52, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_52, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_52, _coconut.str_like_types)):  #538 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _moved:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #538 (line in Coconut source)

                    try:  #538 (line in Coconut source)
                        _coconut_tre_check_0 = _moved is _coconut_recursive_func_0  #538 (line in Coconut source)
                    except _coconut.NameError:  #538 (line in Coconut source)
                        _coconut_tre_check_0 = False  #538 (line in Coconut source)
                    if _coconut_tre_check_0:  #538 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0("RGB", to, top, [r, g, b])  #538 (line in Coconut source)
                        continue  #538 (line in Coconut source)
                    else:  #538 (line in Coconut source)
                        return _coconut_tail_call_of(_moved)("RGB", to, top, [r, g, b])  #538 (line in Coconut source)


            if not _coconut_match_check_9:  #539 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #539 (line in Coconut source)
                if TYPE_CHECKING:  #539 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #539 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_sentinel  #539 (line in Coconut source)
                    y = _coconut_sentinel  #539 (line in Coconut source)
                if _coconut_match_args_len == 4:  #539 (line in Coconut source)
                    if (_coconut_match_args[0] == "YCbCr") and (_coconut_match_args[1] == "Y"):  #539 (line in Coconut source)
                        _coconut_match_temp_53 = _coconut_match_args[3]  #539 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_53, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_53, _coconut.list) or _coconut.isinstance(_coconut_match_temp_53, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_53) == 3):  #539 (line in Coconut source)
                            _coconut_match_set_name_y = _coconut_match_temp_53[0]  #539 (line in Coconut source)
                            if not _coconut_match_kwargs:  #539 (line in Coconut source)
                                _coconut_match_check_9 = True  #539 (line in Coconut source)
                if _coconut_match_check_9:  #539 (line in Coconut source)
                    y = _coconut_match_set_name_y  #539 (line in Coconut source)
                    if _coconut_match_check_9 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_53, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_53, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_53, _coconut.str_like_types)):  #539 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _moved:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #539 (line in Coconut source)

                    return [y,]  #539 (line in Coconut source)

            if not _coconut_match_check_9:  #540 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #540 (line in Coconut source)
                if TYPE_CHECKING:  #540 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #540 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_sentinel  #540 (line in Coconut source)
                    _coconut_match_set_name_cb = _coconut_sentinel  #540 (line in Coconut source)
                    _coconut_match_set_name_cr = _coconut_sentinel  #540 (line in Coconut source)
                    y = _coconut_sentinel  #540 (line in Coconut source)
                    cb = _coconut_sentinel  #540 (line in Coconut source)
                    cr = _coconut_sentinel  #540 (line in Coconut source)
                if _coconut_match_args_len == 4:  #540 (line in Coconut source)
                    if (_coconut_match_args[0] == "YCbCr") and (_coconut_match_args[1] == "RGB"):  #540 (line in Coconut source)
                        _coconut_match_temp_54 = _coconut_match_args[3]  #540 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_54, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_54, _coconut.list) or _coconut.isinstance(_coconut_match_temp_54, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_54) == 3):  #540 (line in Coconut source)
                            _coconut_match_set_name_y = _coconut_match_temp_54[0]  #540 (line in Coconut source)
                            _coconut_match_set_name_cb = _coconut_match_temp_54[1]  #540 (line in Coconut source)
                            _coconut_match_set_name_cr = _coconut_match_temp_54[2]  #540 (line in Coconut source)
                            if not _coconut_match_kwargs:  #540 (line in Coconut source)
                                _coconut_match_check_9 = True  #540 (line in Coconut source)
                if _coconut_match_check_9:  #540 (line in Coconut source)
                    y = _coconut_match_set_name_y  #540 (line in Coconut source)
                    cb = _coconut_match_set_name_cb  #540 (line in Coconut source)
                    cr = _coconut_match_set_name_cr  #540 (line in Coconut source)
                    if _coconut_match_check_9 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_54, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_54, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_54, _coconut.str_like_types)):  #540 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _moved:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #540 (line in Coconut source)

                    return [[_CLAMPED[l + _CR_TO_R[c]] for l, c in zip(y, cr)],  #541 (line in Coconut source)
                        [_CLAMPED[l + ((_CB_TO_G[c] + _CR_TO_G[d]) >> 16)] for l, c, d in zip(y, cb, cr)],  #542 (line in Coconut source)
                        [_CLAMPED[l + _CB_TO_B[c]] for l, c in zip(y, cb)]]  #543 (line in Coconut source)

            if not _coconut_match_check_9:  #545 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #545 (line in Coconut source)
                if TYPE_CHECKING:  #545 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #545 (line in Coconut source)
                    _coconut_match_set_name_top = _coconut_sentinel  #545 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_sentinel  #545 (line in Coconut source)
                    _coconut_match_set_name_cb = _coconut_sentinel  #545 (line in Coconut source)
                    _coconut_match_set_name_cr = _coconut_sentinel  #545 (line in Coconut source)
                    _coconut_match_set_name_k = _coconut_sentinel  #545 (line in Coconut source)
                    top = _coconut_sentinel  #545 (line in Coconut source)
                    y = _coconut_sentinel  #545 (line in Coconut source)
                    cb = _coconut_sentinel  #545 (line in Coconut source)
                    cr = _coconut_sentinel  #545 (line in Coconut source)
                    k = _coconut_sentinel  #545 (line in Coconut source)
                if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("top" not in _coconut_match_kwargs):  #545 (line in Coconut source)
                    if (_coconut_match_args[0] == "YCbCrK") and (_coconut_match_args[1] == "CMYK"):  #545 (line in Coconut source)
                        _coconut_match_set_name_top = _coconut_match_args[2]  #545 (line in Coconut source)
                        _coconut_match_temp_55 = _coconut_match_args[3]  #545 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_55, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_55, _coconut.list) or _coconut.isinstance(_coconut_match_temp_55, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_55) == 4):  #545 (line in Coconut source)
                            _coconut_match_set_name_y = _coconut_match_temp_55[0]  #545 (line in Coconut source)
                            _coconut_match_set_name_cb = _coconut_match_temp_55[1]  #545 (line in Coconut source)
                            _coconut_match_set_name_cr = _coconut_match_temp_55[2]  #545 (line in Coconut source)
                            _coconut_match_set_name_k = _coconut_match_temp_55[3]  #545 (line in Coconut source)
                            if not _coconut_match_kwargs:  #545 (line in Coconut source)
                                _coconut_match_check_9 = True  #545 (line in Coconut source)
                if _coconut_match_check_9:  #545 (line in Coconut source)
                    top = _coconut_match_set_name_top  #545 (line in Coconut source)
                    y = _coconut_match_set_name_y  #545 (line in Coconut source)
                    cb = _coconut_match_set_name_cb  #545 (line in Coconut source)
                    cr = _coconut_match_set_name_cr  #545 (line in Coconut source)
                    k = _coconut_match_set_name_k  #545 (line in Coconut source)
                    if _coconut_match_check_9 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_55, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_55, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_55, _coconut.str_like_types)):  #545 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _moved:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #545 (line in Coconut source)

                    return [*([top - x for x in plane] for plane in zip(*(_ycbcr_to_rgb_f(*px) for px in zip(y, cb, cr)))), k]  #546 (line in Coconut source)

            if not _coconut_match_check_9:  #548 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #548 (line in Coconut source)
                if TYPE_CHECKING:  #548 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #548 (line in Coconut source)
                    _coconut_match_set_name_to = _coconut_sentinel  #548 (line in Coconut source)
                    _coconut_match_set_name_top = _coconut_sentinel  #548 (line in Coconut source)
                    _coconut_match_set_name_planes = _coconut_sentinel  #548 (line in Coconut source)
                    to = _coconut_sentinel  #548 (line in Coconut source)
                    top = _coconut_sentinel  #548 (line in Coconut source)
                    planes = _coconut_sentinel  #548 (line in Coconut source)
                if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 1) != ("to" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("top" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("planes" in _coconut_match_kwargs)):  #548 (line in Coconut source)
                    if _coconut_match_args[0] == "YCbCrK":  #548 (line in Coconut source)
                        _coconut_match_temp_56 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("to")  #548 (line in Coconut source)
                        _coconut_match_temp_57 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("top")  #548 (line in Coconut source)
                        _coconut_match_temp_58 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("planes")  #548 (line in Coconut source)
                        _coconut_match_set_name_to = _coconut_match_temp_56  #548 (line in Coconut source)
                        _coconut_match_set_name_top = _coconut_match_temp_57  #548 (line in Coconut source)
                        _coconut_match_set_name_planes = _coconut_match_temp_58  #548 (line in Coconut source)
                        if not _coconut_match_kwargs:  #548 (line in Coconut source)
                            _coconut_match_check_9 = True  #548 (line in Coconut source)
                if _coconut_match_check_9:  #548 (line in Coconut source)
                    to = _coconut_match_set_name_to  #548 (line in Coconut source)
                    top = _coconut_match_set_name_top  #548 (line in Coconut source)
                    planes = _coconut_match_set_name_planes  #548 (line in Coconut source)

                    return _coconut_tail_call_of(_moved)("CMYK", to, top, _moved("YCbCrK", "CMYK", top, planes))  #548 (line in Coconut source)

            if not _coconut_match_check_9:  #549 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #549 (line in Coconut source)
                if TYPE_CHECKING:  #549 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #549 (line in Coconut source)
                    _coconut_match_set_name_top = _coconut_sentinel  #549 (line in Coconut source)
                    _coconut_match_set_name_c = _coconut_sentinel  #549 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_sentinel  #549 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_sentinel  #549 (line in Coconut source)
                    _coconut_match_set_name_k = _coconut_sentinel  #549 (line in Coconut source)
                    top = _coconut_sentinel  #549 (line in Coconut source)
                    c = _coconut_sentinel  #549 (line in Coconut source)
                    m = _coconut_sentinel  #549 (line in Coconut source)
                    y = _coconut_sentinel  #549 (line in Coconut source)
                    k = _coconut_sentinel  #549 (line in Coconut source)
                if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("top" not in _coconut_match_kwargs):  #549 (line in Coconut source)
                    if (_coconut_match_args[0] == "CMYK") and (_coconut_match_args[1] == "RGB"):  #549 (line in Coconut source)
                        _coconut_match_set_name_top = _coconut_match_args[2]  #549 (line in Coconut source)
                        _coconut_match_temp_59 = _coconut_match_args[3]  #549 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_59, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_59, _coconut.list) or _coconut.isinstance(_coconut_match_temp_59, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_59) == 4):  #549 (line in Coconut source)
                            _coconut_match_set_name_c = _coconut_match_temp_59[0]  #549 (line in Coconut source)
                            _coconut_match_set_name_m = _coconut_match_temp_59[1]  #549 (line in Coconut source)
                            _coconut_match_set_name_y = _coconut_match_temp_59[2]  #549 (line in Coconut source)
                            _coconut_match_set_name_k = _coconut_match_temp_59[3]  #549 (line in Coconut source)
                            if not _coconut_match_kwargs:  #549 (line in Coconut source)
                                _coconut_match_check_9 = True  #549 (line in Coconut source)
                if _coconut_match_check_9:  #549 (line in Coconut source)
                    top = _coconut_match_set_name_top  #549 (line in Coconut source)
                    c = _coconut_match_set_name_c  #549 (line in Coconut source)
                    m = _coconut_match_set_name_m  #549 (line in Coconut source)
                    y = _coconut_match_set_name_y  #549 (line in Coconut source)
                    k = _coconut_match_set_name_k  #549 (line in Coconut source)
                    if _coconut_match_check_9 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_59, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_59, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_59, _coconut.str_like_types)):  #549 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _moved:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #549 (line in Coconut source)

                    return [[(top - x) * (top - dark) // top for x, dark in zip(plane, k)] for plane in (c, m, y)]  #550 (line in Coconut source)

            if not _coconut_match_check_9:  #552 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #552 (line in Coconut source)
                if TYPE_CHECKING:  #552 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #552 (line in Coconut source)
                    _coconut_match_set_name_space = _coconut_sentinel  #552 (line in Coconut source)
                    _coconut_match_set_name_to = _coconut_sentinel  #552 (line in Coconut source)
                    _coconut_match_set_name_top = _coconut_sentinel  #552 (line in Coconut source)
                    _coconut_match_set_name_planes = _coconut_sentinel  #552 (line in Coconut source)
                    space = _coconut_sentinel  #552 (line in Coconut source)
                    to = _coconut_sentinel  #552 (line in Coconut source)
                    top = _coconut_sentinel  #552 (line in Coconut source)
                    planes = _coconut_sentinel  #552 (line in Coconut source)
                if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len <= 4) and ((_coconut_match_args_len > 0) != ("space" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("to" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("top" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("planes" in _coconut_match_kwargs)):  #552 (line in Coconut source)
                    _coconut_match_temp_60 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("space")  #552 (line in Coconut source)
                    _coconut_match_temp_61 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("to")  #552 (line in Coconut source)
                    _coconut_match_temp_62 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("top")  #552 (line in Coconut source)
                    _coconut_match_temp_63 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("planes")  #552 (line in Coconut source)
                    _coconut_match_set_name_space = _coconut_match_temp_60  #552 (line in Coconut source)
                    _coconut_match_set_name_to = _coconut_match_temp_61  #552 (line in Coconut source)
                    _coconut_match_set_name_top = _coconut_match_temp_62  #552 (line in Coconut source)
                    _coconut_match_set_name_planes = _coconut_match_temp_63  #552 (line in Coconut source)
                    if not _coconut_match_kwargs:  #552 (line in Coconut source)
                        _coconut_match_check_9 = True  #552 (line in Coconut source)
                if _coconut_match_check_9:  #552 (line in Coconut source)
                    space = _coconut_match_set_name_space  #552 (line in Coconut source)
                    to = _coconut_match_set_name_to  #552 (line in Coconut source)
                    top = _coconut_match_set_name_top  #552 (line in Coconut source)
                    planes = _coconut_match_set_name_planes  #552 (line in Coconut source)

                    return _coconut_tail_call_of(_moved)("RGB", to, top, _moved(space, "RGB", top, planes))  #552 (line in Coconut source)



            if _coconut_match_check_9 is False:  #520 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def _moved:', _coconut_match_args, _coconut_match_kwargs)  #520 (line in Coconut source)
            return None  #520 (line in Coconut source)

    _coconut_recursive_func_0 = _moved  #520 (line in Coconut source)



def _planes_of(pxs: _coconut.typing.Iterable[T.Any]) -> _Planes:  #555 (line in Coconut source)
    return [*zip(*pxs),]  #555 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_planes_of)  #555 (line in Coconut source)


def _luma(top: int, r: T.Any, g: T.Any, b: T.Any) -> T.Any:  #558 (line in Coconut source)
    return 0.3 * r + 0.59 * g + 0.11 * b if top == 1 else (30 * r + 59 * g + 11 * b) // 100  #559 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_luma)  #558 (line in Coconut source)


def _rgb_to_cmyk(top: int, r: int, g: int, b: int) -> (_coconut.typing.Tuple[int, int, int, int]):  #562 (line in Coconut source)
    brightest = max(r, g, b)  #563 (line in Coconut source)
    if brightest == 0:  #564 (line in Coconut source)
        return (0, 0, 0, top)  #565 (line in Coconut source)
    c, m, y = (top * (brightest - x) // brightest for x in (r, g, b))  #566 (line in Coconut source)
    return (c, m, y, top - brightest)  #567 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_rgb_to_cmyk)  #562 (line in Coconut source)


def _fixed(x: float) -> int:  #570 (line in Coconut source)
    return int(x * 65536 + 0.5)  #570 (line in Coconut source)


# (in 16.16 fixed point, as libjpeg does)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_fixed)  #570 (line in Coconut source)


_HALF = 1 << 15  #574 (line in Coconut source)
_CR_TO_R = [(_fixed(1.402) * x + _HALF) >> 16 for x in range(-128, 128)]  #575 (line in Coconut source)
_CB_TO_B = [(_fixed(1.772) * x + _HALF) >> 16 for x in range(-128, 128)]  #576 (line in Coconut source)
_CR_TO_G = [-_fixed(0.71414) * x for x in range(-128, 128)]  #577 (line in Coconut source)
_CB_TO_G = [-_fixed(0.34414) * x + _HALF for x in range(-128, 128)]  #578 (line in Coconut source)
# (indexed from the end if negative)
_CLAMPED = bytes(range(256)) + bytes([255,] * 256) + bytes(256)  #580 (line in Coconut source)


def _rgb_to_ycbcr(r: int, g: int, b: int) -> (_coconut.typing.Tuple[int, int, int]):  #583 (line in Coconut source)
    return ((_fixed(0.299) * r + _fixed(0.587) * g + _fixed(0.114) * b + _HALF) >> 16,  #584 (line in Coconut source)
        (-_fixed(0.16874) * r - _fixed(0.33126) * g + _fixed(0.5) * b + _MIDDLE) >> 16,  #585 (line in Coconut source)
        (_fixed(0.5) * r - _fixed(0.41869) * g - _fixed(0.08131) * b + _MIDDLE) >> 16)  #586 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_rgb_to_ycbcr)  #583 (line in Coconut source)


_MIDDLE = (128 << 16) + _HALF - 1  #590 (line in Coconut source)


def _ycbcr_to_rgb_f(y: int, cb: int, cr: int) -> (_coconut.typing.Tuple[int, int, int]):  #593 (line in Coconut source)
    return (_clamped(y + 1.402 * cr - 179.456),  #594 (line in Coconut source)
        _clamped(y - 0.3441363 * cb - 0.71413636 * cr + 135.4589),  #595 (line in Coconut source)
        _clamped(y + 1.772 * cb - 226.816))  #596 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_ycbcr_to_rgb_f)  #593 (line in Coconut source)


def _clamped(x: float) -> int:  #600 (line in Coconut source)
    return round(max(0, min(255, x)))  #600 (line in Coconut source)


# High dynamic range:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_clamped)  #600 (line in Coconut source)


@_coconut_tco  #606 (line in Coconut source)
def gammaCorrection(gamma: float, img: Image[T.Any]) -> Image[T.Any]:  #606 (line in Coconut source)
    """
    gammaCorrection :: PixelF -> Image PixelRGBF -> Image PixelRGBF
    -- gamma should be from 0.5 to 3
    """  #610 (line in Coconut source)
    return _coconut_tail_call_of(_with_data)(img, (x**(1 / gamma) for x in img.imageData))  #611 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(gammaCorrection)  #606 (line in Coconut source)


@_coconut_tco  #614 (line in Coconut source)
def toneMapping(exposure: float, img: Image[T.Any]) -> Image[T.Any]:  #614 (line in Coconut source)
    """
    toneMapping :: PixelF -> Image PixelRGBF -> Image PixelRGBF
    -- makes the brightest pixel fit
    """  #618 (line in Coconut source)
    brightest = max(0, 0, *extractLumaPlane(img).imageData)  #619 (line in Coconut source)
    scale = exposure * (exposure / brightest + 1) / (exposure + 1)  #620 (line in Coconut source)
    return _coconut_tail_call_of(_with_data)(img, (x * scale for x in img.imageData))  #621 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toneMapping)  #614 (line in Coconut source)


def _with_data(img: Image[T.Any], components: _coconut.typing.Iterable[T.Any]) -> Image[T.Any]:  #624 (line in Coconut source)
    return Image(img.imageWidth, img.imageHeight, _packed(_KINDS[img.pixelType][1], components), img.pixelType)  #625 (line in Coconut source)


# Any type of image:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_data)  #624 (line in Coconut source)


@_coconut_tco  #631 (line in Coconut source)
def _each_pixel(func: _coconut.typing.Callable[[(_coconut.typing.Tuple[int, int]), T.Any], T.Any], img: Image[T.Any]) -> T.Any:  #631 (line in Coconut source)
    _coconut_where_places_0 = list(zip(_places(img.imageWidth, img.imageHeight), pixels(img)))  #633 (line in Coconut source)
    @_coconut_tco  #634 (line in Coconut source)
    @_coconut_match_params('1 _coconut_match_arg_0')  #634 (line in Coconut source)
    def _coconut_lambda_4(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #634 (line in Coconut source)
        _coconut_match_check_10 = False  #634 (line in Coconut source)
        if TYPE_CHECKING:  #634 (line in Coconut source)
            _coconut_match_set_name_place = _coconut_sentinel  #634 (line in Coconut source)
            _coconut_match_set_name_px = _coconut_sentinel  #634 (line in Coconut source)
            place = _coconut_sentinel  #634 (line in Coconut source)
            px = _coconut_sentinel  #634 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #634 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #634 (line in Coconut source)
        if _coconut_match_args_len == 1:  #634 (line in Coconut source)
            _coconut_match_temp_64 = _coconut_match_args[0]  #634 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_match_temp_64, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_64, _coconut.list) or _coconut.isinstance(_coconut_match_temp_64, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_64) == 2):  #634 (line in Coconut source)
                _coconut_match_set_name_place = _coconut_match_temp_64[0]  #634 (line in Coconut source)
                _coconut_match_set_name_px = _coconut_match_temp_64[1]  #634 (line in Coconut source)
                if not _coconut_match_kwargs:  #634 (line in Coconut source)
                    _coconut_match_check_10 = True  #634 (line in Coconut source)
        if _coconut_match_check_10:  #634 (line in Coconut source)
            place = _coconut_match_set_name_place  #634 (line in Coconut source)
            px = _coconut_match_set_name_px  #634 (line in Coconut source)
        if _coconut_match_check_10 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_64, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_64, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_64, _coconut.str_like_types)):  #634 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'at_place = def ((place, px)) => func(place, px)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #634 (line in Coconut source)
        if _coconut_match_check_10 is False:  #634 (line in Coconut source)
            raise _coconut_FunctionMatchError('at_place = def ((place, px)) => func(place, px)', _coconut_match_args, _coconut_match_kwargs)  #634 (line in Coconut source)
        return _coconut_tail_call_of(func)(place, px)  #634 (line in Coconut source)

    _coconut_where_at_place_0 = _coconut_lambda_4  #634 (line in Coconut source)


#: imagePixels :: (Pixel pxa, Pixel pxb) => Traversal (Image pxa) (Image pxb) pxa pxb
#: -- for Control.Lens
    return _coconut_tail_call_of(fmap)(_coconut_partial(imageFrom, img.imageWidth, img.imageHeight, like=img.pixelType), traverse(_coconut_where_at_place_0, _coconut_where_places_0))  #632 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_each_pixel)  #631 (line in Coconut source)


imagePixels: Traversal = _coconut_lambda_partial(plain, lambda k, img: _each_pixel(lambda _, px: k(px), img))  #639 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #639 (line in Coconut source)

#: imageIPixels :: (Pixel pxa, Pixel pxb) => IndexedTraversal (Int, Int) (Image pxa) (Image pxb) pxa pxb
#: -- with where each pixel is
imageIPixels: IndexedTraversal = _coconut_partial(withIndices, _each_pixel)  #643 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #643 (line in Coconut source)


_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #646 (line in Coconut source)

@_coconut_tco  #646 (line in Coconut source)
def dynamicMap(func: _coconut.typing.Callable[[Image[T.Any]], _coconut_typevar_B_0], img: Image[T.Any]) -> _coconut_typevar_B_0:  #646 (line in Coconut source)
    """
    dynamicMap :: (forall pixel. Pixel pixel => Image pixel -> a) -> DynamicImage -> a
    -- (which is only a call here)
    """  #650 (line in Coconut source)
    return _coconut_tail_call_of(func)(img)  #651 (line in Coconut source)


#: dynamicPixelMap :: (forall pixel. Pixel pixel => Image pixel -> Image pixel) -> DynamicImage -> DynamicImage
if not TYPE_CHECKING: _coconut_lazy_annotate_def(dynamicMap)  #646 (line in Coconut source)


dynamicPixelMap = dynamicMap  #655 (line in Coconut source)


# Palettes:


#: type Palette = Image PixelRGB8
#: -- whose height is 1
if TYPE_CHECKING:  #663 (line in Coconut source)
    Palette = _coconut.TypeAliasType("Palette", 'Image[PixelRGB8]')  # type: _coconut.typing.TypeAlias  #663 (line in Coconut source)
else:  #663 (line in Coconut source)
    Palette = _coconut_type_alias('Palette', 'Image[PixelRGB8]', _coconut.globals())  #663 (line in Coconut source)



class _coconut_union_PalettedImage(_coconut.union_base):  #666 (line in Coconut source)
    """
    data PalettedImage = TrueColorImage DynamicImage | PalettedRGB8 (Image Pixel8) (Palette' PixelRGB8) | …
    -- an image that may have a palette, which can have any type of pixel
    """  #670 (line in Coconut source)
    __slots__ = ()  #666 (line in Coconut source)
    if TYPE_CHECKING:  #666 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[TrueColorImage], _coconut.typing.Type[IndexedImage]], ...]]'  #666 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_PalettedImage]]'  #666 (line in Coconut source)
    else:  #666 (line in Coconut source)
        _coconut_union_variants = ('TrueColorImage', 'IndexedImage')  #666 (line in Coconut source)
_coconut.class_named(_coconut_py_str('PalettedImage'))(_coconut_union_PalettedImage)  #666 (line in Coconut source)
class TrueColorImage(_coconut_union_PalettedImage, _coconut.typing.NamedTuple("TrueColorImage", [("image", 'Image[T.Any]')]), _coconut.union_variant):  #671 (line in Coconut source)
    __slots__ = ()  #671 (line in Coconut source)
    _coconut_is_data = True  #671 (line in Coconut source)
    __match_args__ = ('image',)  #671 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #671 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #671 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #671 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #671 (line in Coconut source)
    def __eq__(self, other):  #671 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #671 (line in Coconut source)
    def __hash__(self):  #671 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #671 (line in Coconut source)
    if not TYPE_CHECKING:  #671 (line in Coconut source)
        image: Image[T.Any]  #671 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #671 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #671 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #671 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #671 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #671 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (image,) = _coconut.data_field_getters(1)  #671 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #671 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('image',))  #671 (line in Coconut source)
class IndexedImage(_coconut_union_PalettedImage, _coconut.typing.NamedTuple("IndexedImage", [("indices", 'Image[T.Any]'), ("palette", 'Image[T.Any]')]), _coconut.union_variant):  #672 (line in Coconut source)
    __slots__ = ()  #672 (line in Coconut source)
    _coconut_is_data = True  #672 (line in Coconut source)
    __match_args__ = ('indices', 'palette')  #672 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #672 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #672 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #672 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #672 (line in Coconut source)
    def __eq__(self, other):  #672 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #672 (line in Coconut source)
    def __hash__(self):  #672 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #672 (line in Coconut source)
    if not TYPE_CHECKING:  #672 (line in Coconut source)
        indices: Image[T.Any]  #672 (line in Coconut source)
        palette: Image[T.Any]  #672 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #672 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #672 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #672 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #672 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #672 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (indices, palette,) = _coconut.data_field_getters(2)  #672 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #672 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('indices', 'palette'))  #672 (line in Coconut source)


if TYPE_CHECKING:  #666 (line in Coconut source)
    PalettedImage = TrueColorImage | IndexedImage  #666 (line in Coconut source)
else:  #666 (line in Coconut source)
    _coconut_union_PalettedImage.__union_variants__ = (TrueColorImage, IndexedImage)  #666 (line in Coconut source)
    _coconut_union_PalettedImage.__union__ = _coconut_union_PalettedImage  #666 (line in Coconut source)
    PalettedImage = _coconut_union_PalettedImage  #666 (line in Coconut source)

if TYPE_CHECKING:  #675 (line in Coconut source)
    @_coconut_tco  #675 (line in Coconut source)
    def palettedToTrueColor(img: PalettedImage) -> DynamicImage:  #675 (line in Coconut source)
        """
    palettedToTrueColor :: PalettedImage -> DynamicImage
    """  #675 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #675 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_0(img: PalettedImage) -> None:  #675 (line in Coconut source)
        if _coconut.isinstance(img, TrueColorImage) or _coconut.isinstance(img, IndexedImage):  #675 (line in Coconut source)
            pass  #675 (line in Coconut source)
        else:  #675 (line in Coconut source)
            _coconut.match_must_be_total(img)  #675 (line in Coconut source)

else:  #675 (line in Coconut source)
    @_coconut_tco  #675 (line in Coconut source)
    @_coconut_match_params('1 img', {"img": 'PalettedImage', "return": 'DynamicImage'})  #678 (line in Coconut source)
    def palettedToTrueColor(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #675 (line in Coconut source)
        """
    palettedToTrueColor :: PalettedImage -> DynamicImage
    """  #675 (line in Coconut source)

        _coconut_match_check_11 = False  # type: _coconut.bool  #675 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #675 (line in Coconut source)

        if TYPE_CHECKING:  #675 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #675 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #675 (line in Coconut source)
        if not _coconut_match_check_11:  #680 (line in Coconut source)
            if TYPE_CHECKING:  #680 (line in Coconut source)
                _coconut_match_set_name_img = _coconut_sentinel  #680 (line in Coconut source)
                img = _coconut_sentinel  #680 (line in Coconut source)
            if _coconut_match_args_len == 1:  #680 (line in Coconut source)
                _coconut_match_temp_65 = _coconut_match_args[0]  #680 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_65, TrueColorImage):  #680 (line in Coconut source)
                    _coconut_match_temp_66 = _coconut_match_temp_65 if _coconut_type(_coconut_match_temp_65) is TrueColorImage and _coconut.len(_coconut_match_temp_65) == 1 else _coconut_match_data_fields(_coconut_match_temp_65, TrueColorImage, 'TrueColorImage', 1)  #680 (line in Coconut source)
                    if _coconut_match_temp_66 is not None:  #680 (line in Coconut source)
                        _coconut_match_set_name_img = _coconut_match_temp_66[0]  #680 (line in Coconut source)
                        if not _coconut_match_kwargs:  #680 (line in Coconut source)
                            _coconut_match_check_11 = True  #680 (line in Coconut source)
            if _coconut_match_check_11:  #680 (line in Coconut source)
                img = _coconut_match_set_name_img  #680 (line in Coconut source)

                return img  #680 (line in Coconut source)

        if not _coconut_match_check_11:  #681 (line in Coconut source)
            if TYPE_CHECKING:  #681 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #681 (line in Coconut source)
                _coconut_match_set_name_indices = _coconut_sentinel  #681 (line in Coconut source)
                _coconut_match_set_name_palette = _coconut_sentinel  #681 (line in Coconut source)
                indices = _coconut_sentinel  #681 (line in Coconut source)
                palette = _coconut_sentinel  #681 (line in Coconut source)
            if _coconut_match_args_len == 1:  #681 (line in Coconut source)
                _coconut_match_temp_67 = _coconut_match_args[0]  #681 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_67, IndexedImage):  #681 (line in Coconut source)
                    _coconut_match_temp_68 = _coconut_match_temp_67 if _coconut_type(_coconut_match_temp_67) is IndexedImage and _coconut.len(_coconut_match_temp_67) == 2 else _coconut_match_data_fields(_coconut_match_temp_67, IndexedImage, 'IndexedImage', 2)  #681 (line in Coconut source)
                    if _coconut_match_temp_68 is not None:  #681 (line in Coconut source)
                        _coconut_match_set_name_indices = _coconut_match_temp_68[0]  #681 (line in Coconut source)
                        _coconut_match_set_name_palette = _coconut_match_temp_68[1]  #681 (line in Coconut source)
                        if not _coconut_match_kwargs:  #681 (line in Coconut source)
                            _coconut_match_check_11 = True  #681 (line in Coconut source)
            if _coconut_match_check_11:  #681 (line in Coconut source)
                indices = _coconut_match_set_name_indices  #681 (line in Coconut source)
                palette = _coconut_match_set_name_palette  #681 (line in Coconut source)

                each = componentCount(palette.pixelType)  #682 (line in Coconut source)
                if palette.pixelType not in (Pixel8, PixelYA8, PixelRGB8, PixelRGBA8):  #683 (line in Coconut source)
                    colors = list(pixels(palette))  #684 (line in Coconut source)
                    chosen = [colors[i if i < len(colors) else 0] for i in indices.imageData]  #685 (line in Coconut source)
                    return _coconut_tail_call_of(imageFrom)(indices.imageWidth, indices.imageHeight, chosen, like=palette.pixelType)  #686 (line in Coconut source)
# (indices outside of the palette are its first color)
                tables = [(plane + plane[:1] * 256)[:256] for plane in (palette.imageData[i::each] for i in range(each))]  #688 (line in Coconut source)
                return Image(  #689 (line in Coconut source)
                    indices.imageWidth,  #690 (line in Coconut source)
                    indices.imageHeight,  #691 (line in Coconut source)
                    interleaved((indices.imageData.translate(table) for table in tables)),  #692 (line in Coconut source)
                    palette.pixelType)  #693 (line in Coconut source)


# Mutable images:



        if _coconut_match_check_11 is False:  #675 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def palettedToTrueColor:', _coconut_match_args, _coconut_match_kwargs)  #675 (line in Coconut source)




_coconut_typevar_P_5 = _coconut.typing.TypeVar("_coconut_typevar_P_5", infer_variance=True)  #700 (line in Coconut source)
class MutableImage(_coconut.typing.Generic[_coconut_typevar_P_5]):  #700 (line in Coconut source)
    """
    data MutableImage s a
    -- an image whose pixels can be written, in IO (or ST, which is the same)
    """  #704 (line in Coconut source)

    def __init__(  #706 (line in Coconut source)
        self, mutableImageWidth: int, mutableImageHeight: int, mutableImageData: T.Any, pixelType: T.Any  #707 (line in Coconut source)
        ) -> None:  #708 (line in Coconut source)
        self.mutableImageWidth = mutableImageWidth  # NOQA (mutable by design)  #709 (line in Coconut source)
        self.mutableImageHeight = mutableImageHeight  # NOQA (mutable by design)  #710 (line in Coconut source)
        self.mutableImageData = mutableImageData  # NOQA (mutable by design)  #711 (line in Coconut source)
        self.pixelType = pixelType  # NOQA (mutable by design)  #712 (line in Coconut source)


    def __repr__(self) -> str:  #714 (line in Coconut source)
        return "<MutableImage>"  #714 (line in Coconut source)


    @_coconut_tco  #716 (line in Coconut source)
    def _position(self, x: int, y: int) -> slice:  #716 (line in Coconut source)
        if not (0 <= x < self.mutableImageWidth and 0 <= y < self.mutableImageHeight):  #717 (line in Coconut source)
            raise IndexError(f"{(x, y)} is outside of an image of {self.mutableImageWidth}x{self.mutableImageHeight}")  #718 (line in Coconut source)
        size = componentCount(self.pixelType)  #719 (line in Coconut source)
        start = (y * self.mutableImageWidth + x) * size  #720 (line in Coconut source)
        return _coconut_tail_call_of(slice)(start, start + size)  #721 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #721 (line in Coconut source)

@_coconut_tco  #724 (line in Coconut source)
def createMutableImage(width: int, height: int, px: T.Any) -> IO[MutableImage[T.Any]]:  #724 (line in Coconut source)
    """
    createMutableImage :: (Pixel px, PrimMonad m) => Int -> Int -> px -> m (MutableImage (PrimState m) px)
    -- filled with a pixel
    """  #728 (line in Coconut source)
    return _coconut_tail_call_of(thawImage)(imageFrom(width, height, [px,] * (width * height)))  #729 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(createMutableImage)  #724 (line in Coconut source)


_coconut_typevar_P_6 = _coconut.typing.TypeVar("_coconut_typevar_P_6", infer_variance=True)  #732 (line in Coconut source)

@_coconut_tco  #732 (line in Coconut source)
def newMutableImage(tp: T.Type[_coconut_typevar_P_6], width: int, height: int) -> IO[MutableImage[_coconut_typevar_P_6]]:  #732 (line in Coconut source)
    """
    newMutableImage :: (Pixel px, PrimMonad m) => Int -> Int -> m (MutableImage (PrimState m) px)
    -- of the type of pixel, black (and transparent)
    """  #736 (line in Coconut source)
    return _coconut_tail_call_of(createMutableImage)(width, height, tp(*[0,] * componentCount(tp)))  #737 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(newMutableImage)  #732 (line in Coconut source)


_coconut_typevar_P_7 = _coconut.typing.TypeVar("_coconut_typevar_P_7", infer_variance=True)  #740 (line in Coconut source)

@_coconut_tco  #740 (line in Coconut source)
def thawImage(img: Image[_coconut_typevar_P_7]) -> IO[MutableImage[_coconut_typevar_P_7]]:  #740 (line in Coconut source)
    """
    thawImage :: (Storable (PixelBaseComponent px), PrimMonad m) => Image px -> m (MutableImage (PrimState m) px)
    -- a copy that can be changed
    """  #744 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: MutableImage(  #745 (line in Coconut source)
        img.imageWidth, img.imageHeight, array(_KINDS[img.pixelType][1], img.imageData), img.pixelType))  #746 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(thawImage)  #740 (line in Coconut source)


_coconut_typevar_P_8 = _coconut.typing.TypeVar("_coconut_typevar_P_8", infer_variance=True)  #750 (line in Coconut source)

@_coconut_tco  #750 (line in Coconut source)
def freezeImage(img: MutableImage[_coconut_typevar_P_8]) -> IO[Image[_coconut_typevar_P_8]]:  #750 (line in Coconut source)
    """
    freezeImage :: (Storable (PixelBaseComponent px), PrimMonad m) => MutableImage (PrimState m) px -> m (Image px)
    -- a copy that can't
    """  #754 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: Image(  #755 (line in Coconut source)
        img.mutableImageWidth,  #756 (line in Coconut source)
        img.mutableImageHeight,  #757 (line in Coconut source)
        _packed(_KINDS[img.pixelType][1], img.mutableImageData),  #758 (line in Coconut source)
        img.pixelType))  #759 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(freezeImage)  #750 (line in Coconut source)


unsafeThawImage = thawImage  #763 (line in Coconut source)
unsafeFreezeImage = freezeImage  #764 (line in Coconut source)


_coconut_typevar_P_9 = _coconut.typing.TypeVar("_coconut_typevar_P_9", infer_variance=True)  #767 (line in Coconut source)

@_coconut_tco  #767 (line in Coconut source)
def readPixel(img: MutableImage[_coconut_typevar_P_9], x: int, y: int) -> IO[_coconut_typevar_P_9]:  #767 (line in Coconut source)
    """
    readPixel :: (Pixel a, PrimMonad m) => MutableImage (PrimState m) a -> Int -> Int -> m a
    """  #770 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: img.pixelType(*img.mutableImageData[img._position(x, y)]))  #771 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(readPixel)  #767 (line in Coconut source)


_coconut_typevar_P_10 = _coconut.typing.TypeVar("_coconut_typevar_P_10", infer_variance=True)  #774 (line in Coconut source)

@_coconut_tco  #774 (line in Coconut source)
def writePixel(img: MutableImage[_coconut_typevar_P_10], x: int, y: int, px: _coconut_typevar_P_10) -> IO[Unit]:  #774 (line in Coconut source)
    """
    writePixel :: (Pixel a, PrimMonad m) => MutableImage (PrimState m) a -> Int -> Int -> a -> m ()
    """  #777 (line in Coconut source)

    def write() -> Unit:  #779 (line in Coconut source)
        data_ = img.mutableImageData  #780 (line in Coconut source)
        data_[img._position(x, y)] = array(data_.typecode, _components(px))  # NOQA (mutable by design)  #781 (line in Coconut source)
        return ()  #782 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(write, None, lambda: {"Unit": lambda: Unit})  #779 (line in Coconut source)


    return _coconut_tail_call_of(IO)(write)  #784 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(writePixel)  #774 (line in Coconut source)


def _components(px: T.Any) -> T.Any:  #787 (line in Coconut source)
    return px if (isinstance)(px, tuple) else (px,)  #787 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_components)  #787 (line in Coconut source)


_coconut_typevar_P_11 = _coconut.typing.TypeVar("_coconut_typevar_P_11", infer_variance=True)  #790 (line in Coconut source)

@_coconut_tco  #790 (line in Coconut source)
def fillImageWith(img: MutableImage[_coconut_typevar_P_11], px: _coconut_typevar_P_11) -> IO[Unit]:  #790 (line in Coconut source)
    """
    fillImageWith :: (Pixel px, PackeablePixel px, PrimMonad m) => MutableImage (PrimState m) px -> px -> m ()
    """  #793 (line in Coconut source)

    def fill() -> Unit:  #795 (line in Coconut source)
        data_ = img.mutableImageData  #796 (line in Coconut source)
        size = img.mutableImageWidth * img.mutableImageHeight  #797 (line in Coconut source)
        data_[:] = array(data_.typecode, _components(px)) * size  # NOQA (mutable by design)  #798 (line in Coconut source)
        return ()  #799 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(fill, None, lambda: {"Unit": lambda: Unit})  #795 (line in Coconut source)


    return _coconut_tail_call_of(IO)(fill)  #801 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fillImageWith)  #790 (line in Coconut source)


__all__ = [  #804 (line in Coconut source)
    "Pixel8",  #805 (line in Coconut source)
    "Pixel16",  #806 (line in Coconut source)
    "Pixel32",  #807 (line in Coconut source)
    "PixelF",  #808 (line in Coconut source)
    "PixelYA8",  #809 (line in Coconut source)
    "PixelYA16",  #810 (line in Coconut source)
    "PixelRGB8",  #811 (line in Coconut source)
    "PixelRGB16",  #812 (line in Coconut source)
    "PixelRGBF",  #813 (line in Coconut source)
    "PixelRGBA8",  #814 (line in Coconut source)
    "PixelRGBA16",  #815 (line in Coconut source)
    "PixelYCbCr8",  #816 (line in Coconut source)
    "PixelYCbCrK8",  #817 (line in Coconut source)
    "PixelCMYK8",  #818 (line in Coconut source)
    "PixelCMYK16",  #819 (line in Coconut source)
    "componentCount",  #820 (line in Coconut source)
    "Image",  #821 (line in Coconut source)
    "DynamicImage",  #822 (line in Coconut source)
    "pixels",  #823 (line in Coconut source)
    "imageFrom",  #824 (line in Coconut source)
    "pixelAt",  #825 (line in Coconut source)
    "generateImage",  #826 (line in Coconut source)
    "generateFoldImage",  #827 (line in Coconut source)
    "withImage",  #828 (line in Coconut source)
    "pixelMap",  #829 (line in Coconut source)
    "pixelMapXY",  #830 (line in Coconut source)
    "pixelFold",  #831 (line in Coconut source)
    "pixelFoldM",  #832 (line in Coconut source)
    "pixelFoldMap",  #833 (line in Coconut source)
    "zipPixelComponent3",  #834 (line in Coconut source)
    "pixelOpacity",  #835 (line in Coconut source)
    "mixWith",  #836 (line in Coconut source)
    "mixWithAlpha",  #837 (line in Coconut source)
    "colorMap",  #838 (line in Coconut source)
    "ColorPlane",  #839 (line in Coconut source)
    "PlaneRed",  #840 (line in Coconut source)
    "PlaneGreen",  #841 (line in Coconut source)
    "PlaneBlue",  #842 (line in Coconut source)
    "PlaneAlpha",  #843 (line in Coconut source)
    "PlaneLuma",  #844 (line in Coconut source)
    "PlaneCb",  #845 (line in Coconut source)
    "PlaneCr",  #846 (line in Coconut source)
    "PlaneCyan",  #847 (line in Coconut source)
    "PlaneMagenta",  #848 (line in Coconut source)
    "PlaneYellow",  #849 (line in Coconut source)
    "PlaneBlack",  #850 (line in Coconut source)
    "extractComponent",  #851 (line in Coconut source)
    "unsafeExtractComponent",  #852 (line in Coconut source)
    "convertImage",  #853 (line in Coconut source)
    "promoteImage",  #854 (line in Coconut source)
    "convertPixel",  #855 (line in Coconut source)
    "promotePixel",  #856 (line in Coconut source)
    "convertRGB8",  #857 (line in Coconut source)
    "convertRGB16",  #858 (line in Coconut source)
    "convertRGBA8",  #859 (line in Coconut source)
    "dropAlphaLayer",  #860 (line in Coconut source)
    "dropTransparency",  #861 (line in Coconut source)
    "getTransparency",  #862 (line in Coconut source)
    "extractLumaPlane",  #863 (line in Coconut source)
    "computeLuma",  #864 (line in Coconut source)
    "gammaCorrection",  #865 (line in Coconut source)
    "toneMapping",  #866 (line in Coconut source)
    "imagePixels",  #867 (line in Coconut source)
    "imageIPixels",  #868 (line in Coconut source)
    "dynamicMap",  #869 (line in Coconut source)
    "dynamicPixelMap",  #870 (line in Coconut source)
    "Palette",  #871 (line in Coconut source)
    "PalettedImage",  #872 (line in Coconut source)
    "TrueColorImage",  #873 (line in Coconut source)
    "IndexedImage",  #874 (line in Coconut source)
    "palettedToTrueColor",  #875 (line in Coconut source)
    "MutableImage",  #876 (line in Coconut source)
    "createMutableImage",  #877 (line in Coconut source)
    "newMutableImage",  #878 (line in Coconut source)
    "thawImage",  #879 (line in Coconut source)
    "freezeImage",  #880 (line in Coconut source)
    "unsafeThawImage",  #881 (line in Coconut source)
    "unsafeFreezeImage",  #882 (line in Coconut source)
    "readPixel",  #883 (line in Coconut source)
    "writePixel",  #884 (line in Coconut source)
    "fillImageWith"]  #885 (line in Coconut source)
