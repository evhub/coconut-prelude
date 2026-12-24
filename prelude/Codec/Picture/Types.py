#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x592ef6f0

# Compiled with Coconut version 3.4.0-post_dev38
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
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev38', '39', True)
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

        _coconut_case_px_0 = px  #107 (line in Coconut source)
        if type(_coconut_case_px_0) in _KINDS:  #107 (line in Coconut source)
            return type(_coconut_case_px_0)  #107 (line in Coconut source)
        _coconut_case_item_0 = px  #108 (line in Coconut source)
        if _coconut.bool():  #108 (line in Coconut source)
            _coconut_case_px_1 = _coconut_sentinel  #108 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, int)  #108 (line in Coconut source)
            _coconut_case_like_0 = like  #108 (line in Coconut source)
            if _coconut_case_like_0 in (Pixel8, Pixel16, Pixel32):  #108 (line in Coconut source)
                return _coconut_case_like_0  #108 (line in Coconut source)
        if _coconut.isinstance(px, int):  #109 (line in Coconut source)
            _coconut_case_px_2 = _coconut_sentinel  #109 (line in Coconut source)
            return Pixel8  #109 (line in Coconut source)
        _coconut_case_px_3 = _coconut_sentinel  #110 (line in Coconut source)
        raise TypeError(f"not a pixel: {_coconut_case_px_3!r}")  #111 (line in Coconut source)


else:  #104 (line in Coconut source)
    @_coconut_match_params('0 px, like', {"px": 'T.Any', "like": 'T.Any', "return": 'T.Any'})  #104 (line in Coconut source)
    def _type_of_pixel(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #104 (line in Coconut source)
        """like is the type of the pixels that it was made from, if there are some."""  #104 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #104 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #104 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #104 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #104 (line in Coconut source)
        if not _coconut_match_check_0:  #107 (line in Coconut source)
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


_COUNTS: T.Mapping[str, int] = frozendict(  #127 (line in Coconut source)
    {"Y": 1, "YA": 2, "RGB": 3, "RGBA": 4, "YCbCr": 3, "YCbCrK": 4, "CMYK": 4})  #128 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #127 (line in Coconut source)


_coconut_typevar_P_0 = _coconut.typing.TypeVar("_coconut_typevar_P_0", infer_variance=True)  #132 (line in Coconut source)
if TYPE_CHECKING:  #132 (line in Coconut source)
    class _coconut_data_fields_Image(_coconut.typing.Tuple['int', 'int', 'T.Any', 'T.Any'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_P_0]):  #132 (line in Coconut source)
        __match_args__ = ('imageWidth', 'imageHeight', 'imageData', 'pixelType')  #132 (line in Coconut source)
        def __new__(cls,  #132 (line in Coconut source)
            imageWidth: 'int',  #133 (line in Coconut source)
            imageHeight: 'int',  #134 (line in Coconut source)
            imageData: 'T.Any',  #135 (line in Coconut source)
            pixelType: 'T.Any') -> 'Image[_coconut.typing.Any]':  #136 (line in Coconut source)
            raise _coconut.NotImplementedError()  #132 (line in Coconut source)
        @_coconut.property  #132 (line in Coconut source)
        def imageWidth(self) -> 'int':  #132 (line in Coconut source)
            raise _coconut.NotImplementedError()  #132 (line in Coconut source)
        @_coconut.property  #132 (line in Coconut source)
        def imageHeight(self) -> 'int':  #132 (line in Coconut source)
            raise _coconut.NotImplementedError()  #132 (line in Coconut source)
        @_coconut.property  #132 (line in Coconut source)
        def imageData(self) -> 'T.Any':  #132 (line in Coconut source)
            raise _coconut.NotImplementedError()  #132 (line in Coconut source)
        @_coconut.property  #132 (line in Coconut source)
        def pixelType(self) -> 'T.Any':  #132 (line in Coconut source)
            raise _coconut.NotImplementedError()  #132 (line in Coconut source)
else:  #132 (line in Coconut source)
    class _coconut_data_fields_Image(_coconut.typing.NamedTuple("Image", [("imageWidth", 'int'), ("imageHeight", 'int'), ("imageData", 'T.Any'), ("pixelType", 'T.Any')]), _coconut.typing.Generic[_coconut_typevar_P_0]):  #132 (line in Coconut source)
        __slots__ = ()  #132 (line in Coconut source)
class Image(_coconut_data_fields_Image[_coconut_typevar_P_0], _coconut.typing.Generic[_coconut_typevar_P_0]):  #132 (line in Coconut source)
    """
    data Image a = Image {imageWidth, imageHeight :: Int, imageData :: Vector (PixelBaseComponent a)}
    -- imageData has the components of the pixels, row by row from the top:
    --  bytes if they're 8 bits, and an array (which isn't to be changed)
    --  otherwise. A Functor, Foldable, and Traversable over its pixels
    """  #143 (line in Coconut source)

    __slots__ = ()  #132 (line in Coconut source)
    _coconut_is_data = True  #132 (line in Coconut source)
    __match_args__ = ('imageWidth', 'imageHeight', 'imageData', 'pixelType')  #132 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #132 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #132 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #132 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #132 (line in Coconut source)
    def __eq__(self, other):  #132 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #132 (line in Coconut source)
    def __hash__(self):  #132 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #132 (line in Coconut source)
    if not TYPE_CHECKING:  #132 (line in Coconut source)
        imageWidth: int  #132 (line in Coconut source)
        imageHeight: int  #132 (line in Coconut source)
        imageData: T.Any  #132 (line in Coconut source)
        pixelType: T.Any  #132 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #132 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #132 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #132 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #132 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (imageWidth, imageHeight, imageData, pixelType,) = _coconut.data_field_getters(4)  #132 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #132 (line in Coconut source)
    if not TYPE_CHECKING:  #132 (line in Coconut source)
        def __new__(cls,  #132 (line in Coconut source)
            imageWidth: int,  #133 (line in Coconut source)
            imageHeight: int,  #134 (line in Coconut source)
            imageData: T.Any,  #135 (line in Coconut source)
            pixelType: T.Any=Pixel8) -> 'Image[_coconut.typing.Any]':  #136 (line in Coconut source)
            return _coconut.tuple.__new__(cls, (imageWidth, imageHeight, imageData, pixelType))  #132 (line in Coconut source)
    if not TYPE_CHECKING:  #132 (line in Coconut source)
        _coconut_data_defaults = {3: __new__.__defaults__[0]}  #132 (line in Coconut source)
        _field_defaults = {"pixelType": __new__.__defaults__[0]}  #132 (line in Coconut source)

    def __new__(  #145 (line in Coconut source)
        cls,  #146 (line in Coconut source)
        imageWidth: int,  #147 (line in Coconut source)
        imageHeight: int,  #148 (line in Coconut source)
        imageData: T.Any,  #149 (line in Coconut source)
        pixelType: T.Any=Pixel8  #150 (line in Coconut source)
        ) -> Image[_coconut_typevar_P_0]:  #151 (line in Coconut source)
        expected = imageWidth * imageHeight * componentCount(pixelType)  #152 (line in Coconut source)
        if len(imageData) != expected:  #153 (line in Coconut source)
            raise ValueError(  #154 (line in Coconut source)
                f"an image of {imageWidth}x{imageHeight} {pixelType.__name__}s has {expected} components, not {len(imageData)}")  #155 (line in Coconut source)
        return makedata(cls, imageWidth, imageHeight, imageData, pixelType)  #157 (line in Coconut source)


    def __repr__(self) -> str:  #159 (line in Coconut source)
        return (f"<Image of {self.imageWidth}x{self.imageHeight} {self.pixelType.__name__}s>")  #160 (line in Coconut source)


    @_coconut_tco  #163 (line in Coconut source)
    def __fmap__(self, func: _coconut.typing.Callable[[T.Any], T.Any]) -> Image[T.Any]:  #163 (line in Coconut source)
        return _coconut_tail_call_of(pixelMap)(func, self)  #163 (line in Coconut source)


    def __toList__(self) -> T.List[_coconut_typevar_P_0]:  #165 (line in Coconut source)
        return list(pixels(self))  #165 (line in Coconut source)


    @_coconut_tco  #167 (line in Coconut source)
    def __traverse__(self, func: _coconut.typing.Callable[[T.Any], T.Any]) -> T.Any:  #167 (line in Coconut source)
        return _coconut_tail_call_of(fmap)(_coconut_partial(  #168 (line in Coconut source)
            imageFrom, self.imageWidth, self.imageHeight, like=self.pixelType),  #169 (line in Coconut source)
            traverse(func, list(pixels(self))))  #170 (line in Coconut source)


    @_coconut_tco  #173 (line in Coconut source)
    def __itraverse__(self, func: _coconut.typing.Callable[[T.Any, T.Any], T.Any]) -> T.Any:  #173 (line in Coconut source)
        if TYPE_CHECKING:  #174 (line in Coconut source)
            _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([(func(place, px)) for [place, px] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #176 (line in Coconut source)
        else:  #174 (line in Coconut source)
            @_coconut_tco  #174 (line in Coconut source)
            @_coconut_match_params('1 _coconut_match_arg_0')  #174 (line in Coconut source)
            def _coconut_lambda_0(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #174 (line in Coconut source)
                _coconut_match_check_1 = False  #174 (line in Coconut source)
                if TYPE_CHECKING:  #174 (line in Coconut source)
                    _coconut_match_set_name_place = _coconut_sentinel  #174 (line in Coconut source)
                    _coconut_match_set_name_px = _coconut_sentinel  #174 (line in Coconut source)
                    place = _coconut_sentinel  #174 (line in Coconut source)
                    px = _coconut_sentinel  #174 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #174 (line in Coconut source)
                if _coconut_match_first_arg is not _coconut_sentinel:  #174 (line in Coconut source)
                    _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #174 (line in Coconut source)
                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #174 (line in Coconut source)
                if _coconut_match_args_len == 1:  #174 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[0]  #174 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list) or _coconut.isinstance(_coconut_match_temp_2, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_2) == 2):  #174 (line in Coconut source)
                        _coconut_match_set_name_place = _coconut_match_temp_2[0]  #174 (line in Coconut source)
                        _coconut_match_set_name_px = _coconut_match_temp_2[1]  #174 (line in Coconut source)
                        if not _coconut_match_kwargs:  #174 (line in Coconut source)
                            _coconut_match_check_1 = True  #174 (line in Coconut source)
                if _coconut_match_check_1:  #174 (line in Coconut source)
                    place = _coconut_match_set_name_place  #174 (line in Coconut source)
                    px = _coconut_match_set_name_px  #174 (line in Coconut source)
                if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_2, _coconut.str_like_types)):  #174 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'traverse((def ((place, px)) => func(place, px)), list(zip(_places(self.imageWidth, self.imageHeight), pixels(self)))),\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #174 (line in Coconut source)
                if _coconut_match_check_1 is False:  #174 (line in Coconut source)
                    raise _coconut_FunctionMatchError('traverse((def ((place, px)) => func(place, px)), list(zip(_places(self.imageWidth, self.imageHeight), pixels(self)))),', _coconut_match_args, _coconut_match_kwargs)  #174 (line in Coconut source)
                return _coconut_tail_call_of(func)(place, px)  #176 (line in Coconut source)

        return _coconut_tail_call_of(fmap)(_coconut_partial(  #174 (line in Coconut source)
            imageFrom, self.imageWidth, self.imageHeight, like=self.pixelType),  #175 (line in Coconut source)
            traverse((((lambda _coconut_lambda_arg_0: ([(func(place, px)) for [place, px] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0)), list(zip(_places(self.imageWidth, self.imageHeight), pixels(self)))))  #176 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('imageWidth', 'imageHeight', 'imageData', 'pixelType'))  #174 (line in Coconut source)

if TYPE_CHECKING:  #180 (line in Coconut source)
    DynamicImage = _coconut.TypeAliasType("DynamicImage", 'Image[T.Any]')  # type: _coconut.typing.TypeAlias  #180 (line in Coconut source)
else:  #180 (line in Coconut source)
    DynamicImage = _coconut_type_alias('DynamicImage', 'Image[T.Any]', _coconut.globals())  #180 (line in Coconut source)



def _places(width: int, height: int) -> _coconut.typing.Iterable[(_coconut.typing.Tuple[int, int])]:  #183 (line in Coconut source)
    return ((x, y) for y in range(height) for x in range(width))  #183 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_places)  #183 (line in Coconut source)


_coconut_typevar_P_1 = _coconut.typing.TypeVar("_coconut_typevar_P_1", infer_variance=True)  #186 (line in Coconut source)

def pixels(img: Image[_coconut_typevar_P_1]) -> _coconut.typing.Iterable[_coconut_typevar_P_1]:  #186 (line in Coconut source)
    """
    -- the pixels of an image, row by row
    """  #189 (line in Coconut source)
    size = componentCount(img.pixelType)  #190 (line in Coconut source)
    components = iter(img.imageData)  #191 (line in Coconut source)
    return (  #192 (line in Coconut source)
        img.imageData if img.pixelType is PixelF  #193 (line in Coconut source)
        else map(img.pixelType, img.imageData) if size == 1  #194 (line in Coconut source)
        else starmap(img.pixelType, zip(*[components,] * size)))  #195 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pixels)  #186 (line in Coconut source)


def imageFrom(  #199 (line in Coconut source)
    width: int,  #200 (line in Coconut source)
    height: int,  #201 (line in Coconut source)
    pxs: _coconut.typing.Iterable[T.Any],  #202 (line in Coconut source)
    like: T.Any=Pixel8  #203 (line in Coconut source)
    ) -> Image[T.Any]:  #204 (line in Coconut source)
    """
    -- an image of these pixels. like is the type that ints are pixels of
    """  #207 (line in Coconut source)
    all_ = list(pxs)  #208 (line in Coconut source)
    tp = _type_of_pixel(all_[0], like) if all_ else like  #209 (line in Coconut source)
    code = _KINDS[tp][1]  #210 (line in Coconut source)
    return Image(  #211 (line in Coconut source)
        width,  #212 (line in Coconut source)
        height,  #213 (line in Coconut source)
        _packed(code, all_ if componentCount(tp) == 1 else (flatten)(all_)),  #214 (line in Coconut source)
        tp)  #215 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(imageFrom)  #199 (line in Coconut source)


_coconut_typevar_P_2 = _coconut.typing.TypeVar("_coconut_typevar_P_2", infer_variance=True)  #219 (line in Coconut source)

@_coconut_tco  #219 (line in Coconut source)
def pixelAt(img: Image[_coconut_typevar_P_2], x: int, y: int) -> _coconut_typevar_P_2:  #219 (line in Coconut source)
    """
    pixelAt :: Pixel a => Image a -> Int -> Int -> a
    """  #222 (line in Coconut source)
    if not (0 <= x < img.imageWidth and 0 <= y < img.imageHeight):  #223 (line in Coconut source)
        raise IndexError(  #224 (line in Coconut source)
            f"pixelAt: {(x, y)} is outside of an image of {img.imageWidth}x{img.imageHeight}")  #225 (line in Coconut source)
    size = componentCount(img.pixelType)  #227 (line in Coconut source)
    start = (y * img.imageWidth + x) * size  #228 (line in Coconut source)
    return _coconut_tail_call_of(img.pixelType)(*img.imageData[start:start + size])  #229 (line in Coconut source)


# Making images:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pixelAt)  #219 (line in Coconut source)


@_coconut_tco  #235 (line in Coconut source)
def generateImage(func: _coconut.typing.Callable[[int, int], T.Any], width: int, height: int) -> Image[T.Any]:  #235 (line in Coconut source)
    """
    generateImage :: Pixel px => (Int -> Int -> px) -> Int -> Int -> Image px
    -- from a function of x and y
    """  #239 (line in Coconut source)
    return _coconut_tail_call_of(imageFrom)(width, height, starmap(func, _places(width, height)))  #240 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(generateImage)  #235 (line in Coconut source)


def generateFoldImage(  #243 (line in Coconut source)
    func: _coconut.typing.Callable[[T.Any, int, int], (_coconut.typing.Tuple[T.Any, T.Any])], start: T.Any, width: int, height: int  #244 (line in Coconut source)
    ) -> (_coconut.typing.Tuple[T.Any, Image[T.Any]]):  #245 (line in Coconut source)
    """
    generateFoldImage :: Pixel a => (acc -> Int -> Int -> (acc, a)) -> acc -> Int -> Int -> (acc, Image a)
    """  #248 (line in Coconut source)
    results = (  #249 (line in Coconut source)
        (list)(  #252 (line in Coconut source)
        (scan)(lambda state, place: func(state[0], *place),  #251 (line in Coconut source)
        _places(width, height)  #250 (line in Coconut source)
        , (start, None))))  #251 (line in Coconut source)
    return (results[-1][0], imageFrom(width, height, map(_coconut.operator.itemgetter((1)), results[1:])))  #254 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(generateFoldImage)  #243 (line in Coconut source)


@_coconut_tco  #257 (line in Coconut source)
def withImage(width: int, height: int, func: _coconut.typing.Callable[[int, int], T.Any]) -> T.Any:  #257 (line in Coconut source)
    """
    withImage :: (Pixel pixel, PrimMonad m) => Int -> Int -> (Int -> Int -> m pixel) -> m (Image pixel)
    -- generateImage, in a monad
    """  #261 (line in Coconut source)
    if TYPE_CHECKING:  #262 (line in Coconut source)
        _coconut_lambda_1 = (lambda _coconut_lambda_arg_0: ([(func(x, y)) for [x, y] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #262 (line in Coconut source)
    else:  #262 (line in Coconut source)
        @_coconut_tco  #262 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #262 (line in Coconut source)
        def _coconut_lambda_1(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #262 (line in Coconut source)
            _coconut_match_check_2 = False  #262 (line in Coconut source)
            if TYPE_CHECKING:  #262 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #262 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_sentinel  #262 (line in Coconut source)
                x = _coconut_sentinel  #262 (line in Coconut source)
                y = _coconut_sentinel  #262 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #262 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #262 (line in Coconut source)
            if _coconut_match_args_len == 1:  #262 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0]  #262 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_3, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_3, _coconut.list) or _coconut.isinstance(_coconut_match_temp_3, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_3) == 2):  #262 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_3[0]  #262 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_3[1]  #262 (line in Coconut source)
                    if not _coconut_match_kwargs:  #262 (line in Coconut source)
                        _coconut_match_check_2 = True  #262 (line in Coconut source)
            if _coconut_match_check_2:  #262 (line in Coconut source)
                x = _coconut_match_set_name_x  #262 (line in Coconut source)
                y = _coconut_match_set_name_y  #262 (line in Coconut source)
            if _coconut_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_3, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_3, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_3, _coconut.str_like_types)):  #262 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'\\fmap(imageFrom$(width, height), traverse((def ((x, y)) => func(x, y)), list(_places(width, height))))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #262 (line in Coconut source)
            if _coconut_match_check_2 is False:  #262 (line in Coconut source)
                raise _coconut_FunctionMatchError('\\fmap(imageFrom$(width, height), traverse((def ((x, y)) => func(x, y)), list(_places(width, height))))', _coconut_match_args, _coconut_match_kwargs)  #262 (line in Coconut source)
            return _coconut_tail_call_of(func)(x, y)  #262 (line in Coconut source)

    return _coconut_tail_call_of(fmap)(_coconut_partial(imageFrom, width, height), traverse((((lambda _coconut_lambda_arg_0: ([(func(x, y)) for [x, y] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_1)), list(_places(width, height))))  #262 (line in Coconut source)


# Going over the pixels:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withImage)  #257 (line in Coconut source)


@_coconut_tco  #268 (line in Coconut source)
def pixelMap(func: _coconut.typing.Callable[[T.Any], T.Any], img: Image[T.Any]) -> Image[T.Any]:  #268 (line in Coconut source)
    """
    pixelMap :: (Pixel a, Pixel b) => (a -> b) -> Image a -> Image b
    """  #271 (line in Coconut source)
    return _coconut_tail_call_of(imageFrom)(  #272 (line in Coconut source)
        img.imageWidth, img.imageHeight, map(func, pixels(img)), like=img.pixelType)  #273 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pixelMap)  #268 (line in Coconut source)


@_coconut_tco  #277 (line in Coconut source)
def pixelMapXY(func: _coconut.typing.Callable[[int, int, T.Any], T.Any], img: Image[T.Any]) -> Image[T.Any]:  #277 (line in Coconut source)
    """
    pixelMapXY :: (Pixel a, Pixel b) => (Int -> Int -> a -> b) -> Image a -> Image b
    """  #280 (line in Coconut source)
    return _coconut_tail_call_of(imageFrom)(  #281 (line in Coconut source)
        img.imageWidth,  #282 (line in Coconut source)
        img.imageHeight, (  #283 (line in Coconut source)
            func(x, y, px)  #285 (line in Coconut source)
            for (x, y), px in zip(_places(img.imageWidth, img.imageHeight), pixels(img))),  #286 (line in Coconut source)
        like=img.pixelType)  #288 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pixelMapXY)  #277 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #292 (line in Coconut source)

def pixelFold(func: _coconut.typing.Callable[[_coconut_typevar_A_0, int, int, T.Any], _coconut_typevar_A_0], start: _coconut_typevar_A_0, img: Image[T.Any]) -> _coconut_typevar_A_0:  #292 (line in Coconut source)
    """
    pixelFold :: Pixel pixel => (acc -> Int -> Int -> pixel -> acc) -> acc -> Image pixel -> acc
    """  #295 (line in Coconut source)
    if TYPE_CHECKING:  #296 (line in Coconut source)
        _coconut_lambda_2 = (lambda acc, _coconut_lambda_arg_1: ([(func(acc, x, y, px)) for [_coconut_lambda_arg_1_0, px] in ((_coconut_lambda_arg_1,) if _coconut.isinstance(_coconut_lambda_arg_1, _coconut.abc.Iterable) else ()) for [x, y] in ((_coconut_lambda_arg_1_0,) if _coconut.isinstance(_coconut_lambda_arg_1_0, _coconut.abc.Iterable) else ())][0]))  #297 (line in Coconut source)
    else:  #296 (line in Coconut source)
        @_coconut_tco  #296 (line in Coconut source)
        @_coconut_match_params('2 acc, _coconut_match_arg_1')  #296 (line in Coconut source)
        def _coconut_lambda_2(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #296 (line in Coconut source)
            _coconut_match_check_3 = False  #296 (line in Coconut source)
            if TYPE_CHECKING:  #296 (line in Coconut source)
                _coconut_match_set_name_acc = _coconut_sentinel  #296 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #296 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_sentinel  #296 (line in Coconut source)
                _coconut_match_set_name_px = _coconut_sentinel  #296 (line in Coconut source)
                acc = _coconut_sentinel  #296 (line in Coconut source)
                x = _coconut_sentinel  #296 (line in Coconut source)
                y = _coconut_sentinel  #296 (line in Coconut source)
                px = _coconut_sentinel  #296 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #296 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #296 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("acc" not in _coconut_match_kwargs):  #296 (line in Coconut source)
                _coconut_match_set_name_acc = _coconut_match_args[0]  #296 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[1]  #296 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_4, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_4, _coconut.list) or _coconut.isinstance(_coconut_match_temp_4, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_4) == 2):  #296 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_temp_4[0]  #296 (line in Coconut source)
                    _coconut_match_set_name_px = _coconut_match_temp_4[1]  #296 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_5, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_5, _coconut.list) or _coconut.isinstance(_coconut_match_temp_5, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_5) == 2):  #296 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_5[0]  #296 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_5[1]  #296 (line in Coconut source)
                        if not _coconut_match_kwargs:  #296 (line in Coconut source)
                            _coconut_match_check_3 = True  #296 (line in Coconut source)
            if _coconut_match_check_3:  #296 (line in Coconut source)
                acc = _coconut_match_set_name_acc  #296 (line in Coconut source)
                x = _coconut_match_set_name_x  #296 (line in Coconut source)
                y = _coconut_match_set_name_y  #296 (line in Coconut source)
                px = _coconut_match_set_name_px  #296 (line in Coconut source)
            if _coconut_match_check_3 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_4, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_4, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_4, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_5, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_5, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_5, _coconut.str_like_types)):  #296 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'(def (acc, ((x, y), px)) => func(acc, x, y, px)),\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #296 (line in Coconut source)
            if _coconut_match_check_3 is False:  #296 (line in Coconut source)
                raise _coconut_FunctionMatchError('(def (acc, ((x, y), px)) => func(acc, x, y, px)),', _coconut_match_args, _coconut_match_kwargs)  #296 (line in Coconut source)
            return _coconut_tail_call_of(func)(acc, x, y, px)  #297 (line in Coconut source)

    return reduce(  #296 (line in Coconut source)
        (((lambda acc, _coconut_lambda_arg_1: ([(func(acc, x, y, px)) for [_coconut_lambda_arg_1_0, px] in ((_coconut_lambda_arg_1,) if _coconut.isinstance(_coconut_lambda_arg_1, _coconut.abc.Iterable) else ()) for [x, y] in ((_coconut_lambda_arg_1_0,) if _coconut.isinstance(_coconut_lambda_arg_1_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_2)),  #297 (line in Coconut source)
        zip(_places(img.imageWidth, img.imageHeight), pixels(img)),  #298 (line in Coconut source)
        start)  #299 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pixelFold)  #292 (line in Coconut source)


@_coconut_tco  #303 (line in Coconut source)
def pixelFoldM(  #303 (line in Coconut source)
    func: _coconut.typing.Callable[[T.Any, int, int, T.Any], T.Any],  #304 (line in Coconut source)
    start: T.Any,  #305 (line in Coconut source)
    img: Image[T.Any]  #306 (line in Coconut source)
    ) -> T.Any:  #307 (line in Coconut source)
    """
    pixelFoldM :: (Pixel pixel, Monad m) => (acc -> Int -> Int -> pixel -> m acc) -> acc -> Image pixel -> m acc
    """  #310 (line in Coconut source)
    if TYPE_CHECKING:  #311 (line in Coconut source)
        _coconut_lambda_3 = (lambda acc, _coconut_lambda_arg_1: ([(func(acc, x, y, px)) for [_coconut_lambda_arg_1_0, px] in ((_coconut_lambda_arg_1,) if _coconut.isinstance(_coconut_lambda_arg_1, _coconut.abc.Iterable) else ()) for [x, y] in ((_coconut_lambda_arg_1_0,) if _coconut.isinstance(_coconut_lambda_arg_1_0, _coconut.abc.Iterable) else ())][0]))  #312 (line in Coconut source)
    else:  #311 (line in Coconut source)
        @_coconut_tco  #311 (line in Coconut source)
        @_coconut_match_params('2 acc, _coconut_match_arg_1')  #311 (line in Coconut source)
        def _coconut_lambda_3(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #311 (line in Coconut source)
            _coconut_match_check_4 = False  #311 (line in Coconut source)
            if TYPE_CHECKING:  #311 (line in Coconut source)
                _coconut_match_set_name_acc = _coconut_sentinel  #311 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #311 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_sentinel  #311 (line in Coconut source)
                _coconut_match_set_name_px = _coconut_sentinel  #311 (line in Coconut source)
                acc = _coconut_sentinel  #311 (line in Coconut source)
                x = _coconut_sentinel  #311 (line in Coconut source)
                y = _coconut_sentinel  #311 (line in Coconut source)
                px = _coconut_sentinel  #311 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #311 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #311 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("acc" not in _coconut_match_kwargs):  #311 (line in Coconut source)
                _coconut_match_set_name_acc = _coconut_match_args[0]  #311 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[1]  #311 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_6, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_6, _coconut.list) or _coconut.isinstance(_coconut_match_temp_6, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_6) == 2):  #311 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_temp_6[0]  #311 (line in Coconut source)
                    _coconut_match_set_name_px = _coconut_match_temp_6[1]  #311 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_7, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_7, _coconut.list) or _coconut.isinstance(_coconut_match_temp_7, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_7) == 2):  #311 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_7[0]  #311 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_7[1]  #311 (line in Coconut source)
                        if not _coconut_match_kwargs:  #311 (line in Coconut source)
                            _coconut_match_check_4 = True  #311 (line in Coconut source)
            if _coconut_match_check_4:  #311 (line in Coconut source)
                acc = _coconut_match_set_name_acc  #311 (line in Coconut source)
                x = _coconut_match_set_name_x  #311 (line in Coconut source)
                y = _coconut_match_set_name_y  #311 (line in Coconut source)
                px = _coconut_match_set_name_px  #311 (line in Coconut source)
            if _coconut_match_check_4 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_6, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_6, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_6, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_7, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_7, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_7, _coconut.str_like_types)):  #311 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'(def (acc, ((x, y), px)) => func(acc, x, y, px)),\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #311 (line in Coconut source)
            if _coconut_match_check_4 is False:  #311 (line in Coconut source)
                raise _coconut_FunctionMatchError('(def (acc, ((x, y), px)) => func(acc, x, y, px)),', _coconut_match_args, _coconut_match_kwargs)  #311 (line in Coconut source)
            return _coconut_tail_call_of(func)(acc, x, y, px)  #312 (line in Coconut source)

    return _coconut_tail_call_of(foldM)(  #311 (line in Coconut source)
        (((lambda acc, _coconut_lambda_arg_1: ([(func(acc, x, y, px)) for [_coconut_lambda_arg_1_0, px] in ((_coconut_lambda_arg_1,) if _coconut.isinstance(_coconut_lambda_arg_1, _coconut.abc.Iterable) else ()) for [x, y] in ((_coconut_lambda_arg_1_0,) if _coconut.isinstance(_coconut_lambda_arg_1_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_3)),  #312 (line in Coconut source)
        start,  #313 (line in Coconut source)
        list(zip(_places(img.imageWidth, img.imageHeight), pixels(img))))  #314 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pixelFoldM)  #303 (line in Coconut source)


@_coconut_tco  #318 (line in Coconut source)
def pixelFoldMap(func: _coconut.typing.Callable[[T.Any], T.Any], img: Image[T.Any]) -> T.Any:  #318 (line in Coconut source)
    """
    pixelFoldMap :: (Pixel px, Monoid m) => (px -> m) -> Image px -> m
    """  #321 (line in Coconut source)
    return _coconut_tail_call_of(foldMap)(func, list(pixels(img)))  #322 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pixelFoldMap)  #318 (line in Coconut source)


@_coconut_tco  #325 (line in Coconut source)
def zipPixelComponent3(  #325 (line in Coconut source)
    func: _coconut.typing.Callable[[T.Any, T.Any, T.Any], T.Any],  #326 (line in Coconut source)
    img1: Image[T.Any],  #327 (line in Coconut source)
    img2: Image[T.Any],  #328 (line in Coconut source)
    img3: Image[T.Any]  #329 (line in Coconut source)
    ) -> Image[T.Any]:  #330 (line in Coconut source)
    """
    zipPixelComponent3
        :: (PixelBaseComponent px -> PixelBaseComponent px -> PixelBaseComponent px -> PixelBaseComponent px)
        -> Image px -> Image px -> Image px -> Image px
    -- of the components of three images that have the same size
    """  #336 (line in Coconut source)
    if (  #337 (line in Coconut source)
        len({  #338 (line in Coconut source)
                (img.imageWidth, img.imageHeight, img.pixelType)  #340 (line in Coconut source)
                for img in (img1, img2, img3)})  #341 (line in Coconut source)
        > 1):  #344 (line in Coconut source)
        raise ValueError("Different image size zipPairwisePixelComponent")  #346 (line in Coconut source)
    return _coconut_tail_call_of(_with_data)(img1, map(func, img1.imageData, img2.imageData, img3.imageData))  #347 (line in Coconut source)


# One pixel:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(zipPixelComponent3)  #325 (line in Coconut source)


def pixelOpacity(px: T.Any) -> T.Any:  #353 (line in Coconut source)
    """
    pixelOpacity :: Pixel a => a -> PixelBaseComponent a
    -- its alpha, or as opaque as it can be if it hasn't got one
    """  #357 (line in Coconut source)
    return px.a if (hasattr)(px, "a") else _TOP[_KINDS[_type_of_pixel(px, None)][1]]  #358 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pixelOpacity)  #353 (line in Coconut source)


if TYPE_CHECKING:  #361 (line in Coconut source)
    @_coconut_tco  #361 (line in Coconut source)
    def mixWith(func: _coconut.typing.Callable[[int, T.Any, T.Any], T.Any], px1: T.Any, px2: T.Any) -> T.Any:  #361 (line in Coconut source)
        """
    mixWith
        :: Pixel a => (Int -> PixelBaseComponent a -> PixelBaseComponent a -> PixelBaseComponent a) -> a -> a -> a
    -- from a function of a component's number and what it is in each pixel
    """  #361 (line in Coconut source)

        if _coconut.isinstance(px1, tuple):  #368 (line in Coconut source)
            _coconut_case_px1_0 = px1  #368 (line in Coconut source)
            return type(_coconut_case_px1_0)(*map(func, count(), _coconut_case_px1_0, px2))  #368 (line in Coconut source)
        return func(0, px1, px2)  #369 (line in Coconut source)


else:  #361 (line in Coconut source)
    @_coconut_tco  #361 (line in Coconut source)
    @_coconut_match_params('0 func, px1, px2', {"func": '_coconut.typing.Callable[[int, T.Any, T.Any], T.Any]', "px1": 'T.Any', "px2": 'T.Any', "return": 'T.Any'})  #366 (line in Coconut source)
    def mixWith(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #361 (line in Coconut source)
        """
    mixWith
        :: Pixel a => (Int -> PixelBaseComponent a -> PixelBaseComponent a -> PixelBaseComponent a) -> a -> a -> a
    -- from a function of a component's number and what it is in each pixel
    """  #361 (line in Coconut source)

        _coconut_match_check_5 = False  # type: _coconut.bool  #361 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #361 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #361 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #361 (line in Coconut source)
        if not _coconut_match_check_5:  #368 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #368 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("px1" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("px2" in _coconut_match_kwargs)):  #368 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #368 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("px1")  #368 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("px2")  #368 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_8  #368 (line in Coconut source)
                _coconut_match_set_name_px2 = _coconut_match_temp_10  #368 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_9, tuple):  #368 (line in Coconut source)
                    _coconut_match_set_name_px1 = _coconut_match_temp_9  #368 (line in Coconut source)
                    if not _coconut_match_kwargs:  #368 (line in Coconut source)
                        _coconut_match_check_5 = True  #368 (line in Coconut source)
            if _coconut_match_check_5:  #368 (line in Coconut source)
                func = _coconut_match_set_name_func  #368 (line in Coconut source)
                px1 = _coconut_match_set_name_px1  #368 (line in Coconut source)
                px2 = _coconut_match_set_name_px2  #368 (line in Coconut source)

                return _coconut_tail_call_of(type(px1))(*map(func, count(), px1, px2))  #368 (line in Coconut source)

        if not _coconut_match_check_5:  #369 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #369 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("px1" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("px2" in _coconut_match_kwargs)):  #369 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #369 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("px1")  #369 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("px2")  #369 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_11  #369 (line in Coconut source)
                _coconut_match_set_name_px1 = _coconut_match_temp_12  #369 (line in Coconut source)
                _coconut_match_set_name_px2 = _coconut_match_temp_13  #369 (line in Coconut source)
                if not _coconut_match_kwargs:  #369 (line in Coconut source)
                    _coconut_match_check_5 = True  #369 (line in Coconut source)
            if _coconut_match_check_5:  #369 (line in Coconut source)
                func = _coconut_match_set_name_func  #369 (line in Coconut source)
                px1 = _coconut_match_set_name_px1  #369 (line in Coconut source)
                px2 = _coconut_match_set_name_px2  #369 (line in Coconut source)

                return _coconut_tail_call_of(func)(0, px1, px2)  #369 (line in Coconut source)



        if _coconut_match_check_5 is False:  #361 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def mixWith:', _coconut_match_args, _coconut_match_kwargs)  #361 (line in Coconut source)




if TYPE_CHECKING:  #372 (line in Coconut source)
    @_coconut_tco  #372 (line in Coconut source)
    def mixWithAlpha(func: _coconut.typing.Callable[[int, T.Any, T.Any], T.Any], alpha: _coconut.typing.Callable[[T.Any, T.Any], T.Any], px1: T.Any, px2: T.Any) -> T.Any:  #372 (line in Coconut source)
        """
    mixWithAlpha
        :: Pixel a => (Int -> PixelBaseComponent a -> PixelBaseComponent a -> PixelBaseComponent a)
        -> (PixelBaseComponent a -> PixelBaseComponent a -> PixelBaseComponent a) -> a -> a -> a
    -- mixWith, with another function for the alphas
    """  #372 (line in Coconut source)

        _coconut_case_px1_1 = px1  #385 (line in Coconut source)
        _coconut_case_px2_0 = px2  #385 (line in Coconut source)
        if (hasattr)(_coconut_case_px1_1, "a"):  #385 (line in Coconut source)
            return type(_coconut_case_px1_1)(*map(func, count(), _coconut_case_px1_1[:-1], _coconut_case_px2_0[:-1]), alpha(_coconut_case_px1_1.a, _coconut_case_px2_0.a))  #386 (line in Coconut source)
        _coconut_case_px1_2 = _coconut_sentinel  #387 (line in Coconut source)
        return mixWith(func, _coconut_case_px1_2, px2)  #387 (line in Coconut source)


else:  #372 (line in Coconut source)
    @_coconut_tco  #372 (line in Coconut source)
    @_coconut_match_params('0 func, alpha, px1, px2', {"func": '_coconut.typing.Callable[[int, T.Any, T.Any], T.Any]', "alpha": '_coconut.typing.Callable[[T.Any, T.Any], T.Any]', "px1": 'T.Any', "px2": 'T.Any', "return": 'T.Any'})  #378 (line in Coconut source)
    def mixWithAlpha(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #372 (line in Coconut source)
        """
    mixWithAlpha
        :: Pixel a => (Int -> PixelBaseComponent a -> PixelBaseComponent a -> PixelBaseComponent a)
        -> (PixelBaseComponent a -> PixelBaseComponent a -> PixelBaseComponent a) -> a -> a -> a
    -- mixWith, with another function for the alphas
    """  #372 (line in Coconut source)

        _coconut_match_check_6 = False  # type: _coconut.bool  #372 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #372 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #372 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #372 (line in Coconut source)
        if not _coconut_match_check_6:  #385 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #385 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len <= 4) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("alpha" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("px1" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("px2" in _coconut_match_kwargs)):  #385 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #385 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("alpha")  #385 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("px1")  #385 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("px2")  #385 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_14  #385 (line in Coconut source)
                _coconut_match_set_name_alpha = _coconut_match_temp_15  #385 (line in Coconut source)
                _coconut_match_set_name_px1 = _coconut_match_temp_16  #385 (line in Coconut source)
                _coconut_match_set_name_px2 = _coconut_match_temp_17  #385 (line in Coconut source)
                if not _coconut_match_kwargs:  #385 (line in Coconut source)
                    _coconut_match_check_6 = True  #385 (line in Coconut source)
            if _coconut_match_check_6:  #385 (line in Coconut source)
                func = _coconut_match_set_name_func  #385 (line in Coconut source)
                alpha = _coconut_match_set_name_alpha  #385 (line in Coconut source)
                px1 = _coconut_match_set_name_px1  #385 (line in Coconut source)
                px2 = _coconut_match_set_name_px2  #385 (line in Coconut source)
                if (hasattr)(px1, "a"):  #385 (line in Coconut source)

                    return _coconut_tail_call_of(type(px1))(*map(func, count(), px1[:-1], px2[:-1]), alpha(px1.a, px2.a))  #386 (line in Coconut source)
                else:  #385 (line in Coconut source)
                    _coconut_match_check_6 = False  #385 (line in Coconut source)

        if not _coconut_match_check_6:  #387 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #387 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 4) and ("func" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("px1" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("px2" in _coconut_match_kwargs)):  #387 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_args[0]  #387 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("px1")  #387 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("px2")  #387 (line in Coconut source)
                _coconut_match_set_name_px1 = _coconut_match_temp_18  #387 (line in Coconut source)
                _coconut_match_set_name_px2 = _coconut_match_temp_19  #387 (line in Coconut source)
                if not _coconut_match_kwargs:  #387 (line in Coconut source)
                    _coconut_match_check_6 = True  #387 (line in Coconut source)
            if _coconut_match_check_6:  #387 (line in Coconut source)
                func = _coconut_match_set_name_func  #387 (line in Coconut source)
                px1 = _coconut_match_set_name_px1  #387 (line in Coconut source)
                px2 = _coconut_match_set_name_px2  #387 (line in Coconut source)

                return _coconut_tail_call_of(mixWith)(func, px1, px2)  #387 (line in Coconut source)



        if _coconut_match_check_6 is False:  #372 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def mixWithAlpha:', _coconut_match_args, _coconut_match_kwargs)  #372 (line in Coconut source)




if TYPE_CHECKING:  #390 (line in Coconut source)
    @_coconut_tco  #390 (line in Coconut source)
    def colorMap(func: _coconut.typing.Callable[[T.Any], T.Any], px: T.Any) -> T.Any:  #390 (line in Coconut source)
        """
    colorMap :: Pixel a => (PixelBaseComponent a -> PixelBaseComponent a) -> a -> a
    -- applies a function to each component
    """  #390 (line in Coconut source)

        if _coconut.isinstance(px, tuple):  #396 (line in Coconut source)
            _coconut_case_px_4 = px  #396 (line in Coconut source)
            return type(_coconut_case_px_4)(*map(func, _coconut_case_px_4))  #396 (line in Coconut source)
        return func(px)  #397 (line in Coconut source)


# Components:


else:  #390 (line in Coconut source)
    @_coconut_tco  #390 (line in Coconut source)
    @_coconut_match_params('0 func, px', {"func": '_coconut.typing.Callable[[T.Any], T.Any]', "px": 'T.Any', "return": 'T.Any'})  #394 (line in Coconut source)
    def colorMap(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #390 (line in Coconut source)
        """
    colorMap :: Pixel a => (PixelBaseComponent a -> PixelBaseComponent a) -> a -> a
    -- applies a function to each component
    """  #390 (line in Coconut source)

        _coconut_match_check_7 = False  # type: _coconut.bool  #390 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #390 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #390 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #390 (line in Coconut source)
        if not _coconut_match_check_7:  #396 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #396 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("px" in _coconut_match_kwargs)):  #396 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #396 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("px")  #396 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_20  #396 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_21, tuple):  #396 (line in Coconut source)
                    _coconut_match_set_name_px = _coconut_match_temp_21  #396 (line in Coconut source)
                    if not _coconut_match_kwargs:  #396 (line in Coconut source)
                        _coconut_match_check_7 = True  #396 (line in Coconut source)
            if _coconut_match_check_7:  #396 (line in Coconut source)
                func = _coconut_match_set_name_func  #396 (line in Coconut source)
                px = _coconut_match_set_name_px  #396 (line in Coconut source)

                return _coconut_tail_call_of(type(px))(*map(func, px))  #396 (line in Coconut source)

        if not _coconut_match_check_7:  #397 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #397 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("px" in _coconut_match_kwargs)):  #397 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #397 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("px")  #397 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_22  #397 (line in Coconut source)
                _coconut_match_set_name_px = _coconut_match_temp_23  #397 (line in Coconut source)
                if not _coconut_match_kwargs:  #397 (line in Coconut source)
                    _coconut_match_check_7 = True  #397 (line in Coconut source)
            if _coconut_match_check_7:  #397 (line in Coconut source)
                func = _coconut_match_set_name_func  #397 (line in Coconut source)
                px = _coconut_match_set_name_px  #397 (line in Coconut source)

                return _coconut_tail_call_of(func)(px)  #397 (line in Coconut source)






        if _coconut_match_check_7 is False:  #390 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def colorMap:', _coconut_match_args, _coconut_match_kwargs)  #390 (line in Coconut source)




class _coconut_union_ColorPlane(_coconut.union_base):  #403 (line in Coconut source)
    """
    PlaneRed, PlaneGreen, …
    -- which component of a pixel: for extractComponent
    """  #407 (line in Coconut source)
    __slots__ = ()  #403 (line in Coconut source)
    if TYPE_CHECKING:  #403 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[PlaneRed], _coconut.typing.Type[PlaneGreen], _coconut.typing.Type[PlaneBlue], _coconut.typing.Type[PlaneAlpha], _coconut.typing.Type[PlaneLuma], _coconut.typing.Type[PlaneCb], _coconut.typing.Type[PlaneCr], _coconut.typing.Type[PlaneCyan], _coconut.typing.Type[PlaneMagenta], _coconut.typing.Type[PlaneYellow], _coconut.typing.Type[PlaneBlack]], ...]]'  #403 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_ColorPlane]]'  #403 (line in Coconut source)
    else:  #403 (line in Coconut source)
        _coconut_union_variants = ('PlaneRed', 'PlaneGreen', 'PlaneBlue', 'PlaneAlpha', 'PlaneLuma', 'PlaneCb', 'PlaneCr', 'PlaneCyan', 'PlaneMagenta', 'PlaneYellow', 'PlaneBlack')  #403 (line in Coconut source)
_coconut.class_named(_coconut_py_str('ColorPlane'))(_coconut_union_ColorPlane)  #403 (line in Coconut source)
class PlaneRed(_coconut_union_ColorPlane, _coconut.collections.namedtuple("PlaneRed", ()), _coconut.union_variant):  #408 (line in Coconut source)
    __slots__ = ()  #408 (line in Coconut source)
    _coconut_is_data = True  #408 (line in Coconut source)
    __match_args__ = ()  #408 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #408 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #408 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #408 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #408 (line in Coconut source)
    def __eq__(self, other):  #408 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #408 (line in Coconut source)
    def __hash__(self):  #408 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #408 (line in Coconut source)
    if not TYPE_CHECKING:  #408 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #408 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #408 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #408 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #408 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #408 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #408 (line in Coconut source)

class PlaneGreen(_coconut_union_ColorPlane, _coconut.collections.namedtuple("PlaneGreen", ()), _coconut.union_variant):  #409 (line in Coconut source)
    __slots__ = ()  #409 (line in Coconut source)
    _coconut_is_data = True  #409 (line in Coconut source)
    __match_args__ = ()  #409 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #409 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #409 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #409 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #409 (line in Coconut source)
    def __eq__(self, other):  #409 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #409 (line in Coconut source)
    def __hash__(self):  #409 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #409 (line in Coconut source)
    if not TYPE_CHECKING:  #409 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #409 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #409 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #409 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #409 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #409 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #409 (line in Coconut source)

class PlaneBlue(_coconut_union_ColorPlane, _coconut.collections.namedtuple("PlaneBlue", ()), _coconut.union_variant):  #410 (line in Coconut source)
    __slots__ = ()  #410 (line in Coconut source)
    _coconut_is_data = True  #410 (line in Coconut source)
    __match_args__ = ()  #410 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #410 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #410 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #410 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #410 (line in Coconut source)
    def __eq__(self, other):  #410 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #410 (line in Coconut source)
    def __hash__(self):  #410 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #410 (line in Coconut source)
    if not TYPE_CHECKING:  #410 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #410 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #410 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #410 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #410 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #410 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #410 (line in Coconut source)

class PlaneAlpha(_coconut_union_ColorPlane, _coconut.collections.namedtuple("PlaneAlpha", ()), _coconut.union_variant):  #411 (line in Coconut source)
    __slots__ = ()  #411 (line in Coconut source)
    _coconut_is_data = True  #411 (line in Coconut source)
    __match_args__ = ()  #411 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #411 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #411 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #411 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #411 (line in Coconut source)
    def __eq__(self, other):  #411 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #411 (line in Coconut source)
    def __hash__(self):  #411 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #411 (line in Coconut source)
    if not TYPE_CHECKING:  #411 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #411 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #411 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #411 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #411 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #411 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #411 (line in Coconut source)

class PlaneLuma(_coconut_union_ColorPlane, _coconut.collections.namedtuple("PlaneLuma", ()), _coconut.union_variant):  #412 (line in Coconut source)
    __slots__ = ()  #412 (line in Coconut source)
    _coconut_is_data = True  #412 (line in Coconut source)
    __match_args__ = ()  #412 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #412 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #412 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #412 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #412 (line in Coconut source)
    def __eq__(self, other):  #412 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #412 (line in Coconut source)
    def __hash__(self):  #412 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #412 (line in Coconut source)
    if not TYPE_CHECKING:  #412 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #412 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #412 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #412 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #412 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #412 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #412 (line in Coconut source)

class PlaneCb(_coconut_union_ColorPlane, _coconut.collections.namedtuple("PlaneCb", ()), _coconut.union_variant):  #413 (line in Coconut source)
    __slots__ = ()  #413 (line in Coconut source)
    _coconut_is_data = True  #413 (line in Coconut source)
    __match_args__ = ()  #413 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #413 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #413 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #413 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #413 (line in Coconut source)
    def __eq__(self, other):  #413 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #413 (line in Coconut source)
    def __hash__(self):  #413 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #413 (line in Coconut source)
    if not TYPE_CHECKING:  #413 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #413 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #413 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #413 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #413 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #413 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #413 (line in Coconut source)

class PlaneCr(_coconut_union_ColorPlane, _coconut.collections.namedtuple("PlaneCr", ()), _coconut.union_variant):  #414 (line in Coconut source)
    __slots__ = ()  #414 (line in Coconut source)
    _coconut_is_data = True  #414 (line in Coconut source)
    __match_args__ = ()  #414 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #414 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #414 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #414 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #414 (line in Coconut source)
    def __eq__(self, other):  #414 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #414 (line in Coconut source)
    def __hash__(self):  #414 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #414 (line in Coconut source)
    if not TYPE_CHECKING:  #414 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #414 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #414 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #414 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #414 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #414 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #414 (line in Coconut source)

class PlaneCyan(_coconut_union_ColorPlane, _coconut.collections.namedtuple("PlaneCyan", ()), _coconut.union_variant):  #415 (line in Coconut source)
    __slots__ = ()  #415 (line in Coconut source)
    _coconut_is_data = True  #415 (line in Coconut source)
    __match_args__ = ()  #415 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #415 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #415 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #415 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #415 (line in Coconut source)
    def __eq__(self, other):  #415 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #415 (line in Coconut source)
    def __hash__(self):  #415 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #415 (line in Coconut source)
    if not TYPE_CHECKING:  #415 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #415 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #415 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #415 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #415 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #415 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #415 (line in Coconut source)

class PlaneMagenta(_coconut_union_ColorPlane, _coconut.collections.namedtuple("PlaneMagenta", ()), _coconut.union_variant):  #416 (line in Coconut source)
    __slots__ = ()  #416 (line in Coconut source)
    _coconut_is_data = True  #416 (line in Coconut source)
    __match_args__ = ()  #416 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #416 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #416 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #416 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #416 (line in Coconut source)
    def __eq__(self, other):  #416 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #416 (line in Coconut source)
    def __hash__(self):  #416 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #416 (line in Coconut source)
    if not TYPE_CHECKING:  #416 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #416 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #416 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #416 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #416 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #416 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #416 (line in Coconut source)

class PlaneYellow(_coconut_union_ColorPlane, _coconut.collections.namedtuple("PlaneYellow", ()), _coconut.union_variant):  #417 (line in Coconut source)
    __slots__ = ()  #417 (line in Coconut source)
    _coconut_is_data = True  #417 (line in Coconut source)
    __match_args__ = ()  #417 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #417 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #417 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #417 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #417 (line in Coconut source)
    def __eq__(self, other):  #417 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #417 (line in Coconut source)
    def __hash__(self):  #417 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #417 (line in Coconut source)
    if not TYPE_CHECKING:  #417 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #417 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #417 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #417 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #417 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #417 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #417 (line in Coconut source)

class PlaneBlack(_coconut_union_ColorPlane, _coconut.collections.namedtuple("PlaneBlack", ()), _coconut.union_variant):  #418 (line in Coconut source)
    __slots__ = ()  #418 (line in Coconut source)
    _coconut_is_data = True  #418 (line in Coconut source)
    __match_args__ = ()  #418 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #418 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #418 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #418 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #418 (line in Coconut source)
    def __eq__(self, other):  #418 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #418 (line in Coconut source)
    def __hash__(self):  #418 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #418 (line in Coconut source)
    if not TYPE_CHECKING:  #418 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #418 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #418 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #418 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #418 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #418 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #418 (line in Coconut source)



if TYPE_CHECKING:  #403 (line in Coconut source)
    ColorPlane = PlaneRed | PlaneGreen | PlaneBlue | PlaneAlpha | PlaneLuma | PlaneCb | PlaneCr | PlaneCyan | PlaneMagenta | PlaneYellow | PlaneBlack  #403 (line in Coconut source)
else:  #403 (line in Coconut source)
    _coconut_union_ColorPlane.__union_variants__ = (PlaneRed, PlaneGreen, PlaneBlue, PlaneAlpha, PlaneLuma, PlaneCb, PlaneCr, PlaneCyan, PlaneMagenta, PlaneYellow, PlaneBlack)  #403 (line in Coconut source)
    _coconut_union_ColorPlane.__union__ = _coconut_union_ColorPlane  #403 (line in Coconut source)
    ColorPlane = _coconut_union_ColorPlane  #403 (line in Coconut source)

_PLANES: T.Mapping[str, T.Tuple[T.Any, ...]] = frozendict({  #421 (line in Coconut source)
    "Y": (PlaneLuma,),  #422 (line in Coconut source)
    "YA": (PlaneLuma, PlaneAlpha),  #423 (line in Coconut source)
    "RGB": (PlaneRed, PlaneGreen, PlaneBlue),  #424 (line in Coconut source)
    "RGBA": (PlaneRed, PlaneGreen, PlaneBlue, PlaneAlpha),  #425 (line in Coconut source)
    "YCbCr": (PlaneLuma, PlaneCb, PlaneCr),  #426 (line in Coconut source)
    "YCbCrK": (PlaneLuma, PlaneCb, PlaneCr, PlaneBlack),  #427 (line in Coconut source)
    "CMYK": (PlaneCyan, PlaneMagenta, PlaneYellow, PlaneBlack)})  #428 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #421 (line in Coconut source)


@_coconut_tco  #432 (line in Coconut source)
def extractComponent(plane: ColorPlane, img: Image[T.Any]) -> Image[T.Any]:  #432 (line in Coconut source)
    """
    extractComponent :: (Pixel px, ColorPlane px plane) => plane -> Image px -> Image (PixelBaseComponent px)
    -- a greyscale image of one of the components
    """  #436 (line in Coconut source)
    planes = _PLANES[_KINDS[img.pixelType][0]]  #437 (line in Coconut source)
    if type(plane) not in planes:  #438 (line in Coconut source)
        raise ValueError(  #439 (line in Coconut source)
            f"extractComponent: {img.pixelType.__name__} has no {type(plane).__name__}")  #440 (line in Coconut source)
    return _coconut_tail_call_of(unsafeExtractComponent)(planes.index(type(plane)), img)  #442 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(extractComponent)  #432 (line in Coconut source)


def unsafeExtractComponent(i: int, img: Image[T.Any]) -> Image[T.Any]:  #445 (line in Coconut source)
    """
    unsafeExtractComponent :: Int -> Image a -> Image (PixelBaseComponent a)
    -- the one with that number, from 0
    """  #449 (line in Coconut source)
    return Image(  #450 (line in Coconut source)
        img.imageWidth,  #451 (line in Coconut source)
        img.imageHeight,  #452 (line in Coconut source)
        img.imageData[i::componentCount(img.pixelType)],  #453 (line in Coconut source)
        _TYPES[("Y", _KINDS[img.pixelType][1])])  #454 (line in Coconut source)


# Conversions:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unsafeExtractComponent)  #445 (line in Coconut source)


_coconut_typevar_P_3 = _coconut.typing.TypeVar("_coconut_typevar_P_3", infer_variance=True)  #461 (line in Coconut source)

def convertImage(to: T.Type[_coconut_typevar_P_3], img: Image[T.Any]) -> Image[_coconut_typevar_P_3]:  #461 (line in Coconut source)
    """
    convertImage :: ColorSpaceConvertible a b => Image a -> Image b
    -- to any type of pixel, from any other. Alphas are dropped if there's no
    --  place for them, and a greyscale image is made from the luminances
    """  #466 (line in Coconut source)
    (space, code), (to_space, to_code) = _KINDS[img.pixelType], _KINDS[to]  #467 (line in Coconut source)
    if to_code == code and to_space == space:  #468 (line in Coconut source)
        return img  #469 (line in Coconut source)
# (whichever there are fewer bits for)
    losing = "BHIf".index(to_code) < "BHIf".index(code)  #471 (line in Coconut source)
    before = _recoded(code, to_code, img.imageData) if losing else img.imageData  #472 (line in Coconut source)
    moved = _respaced(space, to_space, to_code if losing else code, before)  #473 (line in Coconut source)
    return Image(  #474 (line in Coconut source)
        img.imageWidth,  #475 (line in Coconut source)
        img.imageHeight,  #476 (line in Coconut source)
        moved if losing else _recoded(code, to_code, moved),  #477 (line in Coconut source)
        to)  #478 (line in Coconut source)


#: promoteImage :: ColorConvertible a b => Image a -> Image b
if not TYPE_CHECKING: _coconut_lazy_annotate_def(convertImage)  #461 (line in Coconut source)


promoteImage = convertImage  #483 (line in Coconut source)


_coconut_typevar_P_4 = _coconut.typing.TypeVar("_coconut_typevar_P_4", infer_variance=True)  #486 (line in Coconut source)

@_coconut_tco  #486 (line in Coconut source)
def convertPixel(to: T.Type[_coconut_typevar_P_4], px: T.Any) -> _coconut_typevar_P_4:  #486 (line in Coconut source)
    """
    convertPixel :: ColorSpaceConvertible a b => a -> b
    """  #489 (line in Coconut source)
    return _coconut_tail_call_of(pixelAt)(convertImage(to, imageFrom(1, 1, [px,])), 0, 0)  #490 (line in Coconut source)


#: promotePixel :: ColorConvertible a b => a -> b
if not TYPE_CHECKING: _coconut_lazy_annotate_def(convertPixel)  #486 (line in Coconut source)


promotePixel = convertPixel  #494 (line in Coconut source)


@_coconut_tco  #497 (line in Coconut source)
def convertRGB8(img: Image[T.Any]) -> Image[PixelRGB8]:  #497 (line in Coconut source)
    """
    convertRGB8 :: DynamicImage -> Image PixelRGB8
    """  #500 (line in Coconut source)
    return _coconut_tail_call_of(convertImage)(PixelRGB8, img)  #501 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(convertRGB8)  #497 (line in Coconut source)


@_coconut_tco  #504 (line in Coconut source)
def convertRGB16(img: Image[T.Any]) -> Image[PixelRGB16]:  #504 (line in Coconut source)
    """
    convertRGB16 :: DynamicImage -> Image PixelRGB16
    """  #507 (line in Coconut source)
    return _coconut_tail_call_of(convertImage)(PixelRGB16, img)  #508 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(convertRGB16)  #504 (line in Coconut source)


@_coconut_tco  #511 (line in Coconut source)
def convertRGBA8(img: Image[T.Any]) -> Image[PixelRGBA8]:  #511 (line in Coconut source)
    """
    convertRGBA8 :: DynamicImage -> Image PixelRGBA8
    """  #514 (line in Coconut source)
    return _coconut_tail_call_of(convertImage)(PixelRGBA8, img)  #515 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(convertRGBA8)  #511 (line in Coconut source)


@_coconut_tco  #518 (line in Coconut source)
def dropAlphaLayer(img: Image[T.Any]) -> Image[T.Any]:  #518 (line in Coconut source)
    """
    dropAlphaLayer :: TransparentPixel a b => Image a -> Image b
    """  #521 (line in Coconut source)
    return _coconut_tail_call_of(convertImage)(_opaque_type(img.pixelType), img)  #522 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(dropAlphaLayer)  #518 (line in Coconut source)


def _opaque_type(tp: T.Any) -> T.Any:  #525 (line in Coconut source)
    _coconut_where_space_0, _coconut_where_code_0 = _KINDS[tp]  #527 (line in Coconut source)


    return _TYPES[(_coconut_where_space_0.rstrip("A"), _coconut_where_code_0)]  #526 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_opaque_type)  #525 (line in Coconut source)


@_coconut_tco  #530 (line in Coconut source)
def dropTransparency(px: T.Any) -> T.Any:  #530 (line in Coconut source)
    """
    dropTransparency :: TransparentPixel a b => a -> b
    """  #533 (line in Coconut source)
    return _coconut_tail_call_of(convertPixel)(_opaque_type(_type_of_pixel(px, None)), px)  #534 (line in Coconut source)


#: getTransparency :: TransparentPixel a b => a -> PixelBaseComponent a
if not TYPE_CHECKING: _coconut_lazy_annotate_def(dropTransparency)  #530 (line in Coconut source)


getTransparency = pixelOpacity  #538 (line in Coconut source)


@_coconut_tco  #541 (line in Coconut source)
def extractLumaPlane(img: Image[T.Any]) -> Image[T.Any]:  #541 (line in Coconut source)
    """
    extractLumaPlane :: LumaPlaneExtractable a => Image a -> Image (PixelBaseComponent a)
    -- in greyscale, but as many bits
    """  #545 (line in Coconut source)
    return _coconut_tail_call_of(convertImage)(_TYPES[("Y", _KINDS[img.pixelType][1])], img)  #546 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(extractLumaPlane)  #541 (line in Coconut source)


@_coconut_tco  #549 (line in Coconut source)
def computeLuma(px: T.Any) -> T.Any:  #549 (line in Coconut source)
    """
    computeLuma :: LumaPlaneExtractable a => a -> PixelBaseComponent a
    """  #552 (line in Coconut source)
    return _coconut_tail_call_of(convertPixel)(_TYPES[("Y", _KINDS[_type_of_pixel(px, None)][1])], px)  #553 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(computeLuma)  #549 (line in Coconut source)


if TYPE_CHECKING:  #556 (line in Coconut source)
    @_coconut_tco  #556 (line in Coconut source)
    def _recoded(code: str, to: str, data_: T.Any) -> T.Any:  #556 (line in Coconut source)
        """Components with another number of bits."""  #556 (line in Coconut source)

        _coconut_case_data__0 = data_  #559 (line in Coconut source)
        if code == to:  #559 (line in Coconut source)
            return _coconut_case_data__0  #559 (line in Coconut source)
        if code == "f":  #560 (line in Coconut source)
            _coconut_where_top_0 = _TOP[to]  #561 (line in Coconut source)
            return _packed(to, (int(_coconut_where_top_0 * max(0, min(1, x))) for x in data_))  #560 (line in Coconut source)

        if to == "f":  #562 (line in Coconut source)
            _coconut_where_top_1 = _TOP[code]  #563 (line in Coconut source)
            return _packed("f", (x / _coconut_where_top_1 for x in data_))  #562 (line in Coconut source)

        _coconut_case_data__1 = data_  #564 (line in Coconut source)
        if _TOP[code] < _TOP[to]:  #564 (line in Coconut source)
            _coconut_where_scale_0 = _TOP[to] // _TOP[code]  #565 (line in Coconut source)
            return _packed(to, [x * _coconut_where_scale_0 for x in _coconut_case_data__1])  #564 (line in Coconut source)

        _coconut_where_scale_1 = (_TOP[code] + 1) // (_TOP[to] + 1)  #567 (line in Coconut source)


        return _packed(to, [x // _coconut_where_scale_1 for x in data_])  #566 (line in Coconut source)

else:  #556 (line in Coconut source)
    @_coconut_tco  #556 (line in Coconut source)
    @_coconut_match_params('0 code, to, data_', {"code": 'str', "to": 'str', "data_": 'T.Any', "return": 'T.Any'})  #557 (line in Coconut source)
    def _recoded(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #556 (line in Coconut source)
        """Components with another number of bits."""  #556 (line in Coconut source)

        _coconut_match_check_8 = False  # type: _coconut.bool  #556 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #556 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #556 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #556 (line in Coconut source)
        if not _coconut_match_check_8:  #559 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #559 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("code" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("to" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("data_" in _coconut_match_kwargs)):  #559 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("code")  #559 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("to")  #559 (line in Coconut source)
                _coconut_match_temp_26 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("data_")  #559 (line in Coconut source)
                _coconut_match_set_name_code = _coconut_match_temp_24  #559 (line in Coconut source)
                _coconut_match_set_name_to = _coconut_match_temp_25  #559 (line in Coconut source)
                _coconut_match_set_name_data_ = _coconut_match_temp_26  #559 (line in Coconut source)
                if not _coconut_match_kwargs:  #559 (line in Coconut source)
                    _coconut_match_check_8 = True  #559 (line in Coconut source)
            if _coconut_match_check_8:  #559 (line in Coconut source)
                code = _coconut_match_set_name_code  #559 (line in Coconut source)
                to = _coconut_match_set_name_to  #559 (line in Coconut source)
                data_ = _coconut_match_set_name_data_  #559 (line in Coconut source)
                if code == to:  #559 (line in Coconut source)

                    return data_  #559 (line in Coconut source)
                else:  #559 (line in Coconut source)
                    _coconut_match_check_8 = False  #559 (line in Coconut source)

        if not _coconut_match_check_8:  #560 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #560 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("to" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("data_" in _coconut_match_kwargs)):  #560 (line in Coconut source)
                if _coconut_match_args[0] == "f":  #560 (line in Coconut source)
                    _coconut_match_temp_27 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("to")  #560 (line in Coconut source)
                    _coconut_match_temp_28 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("data_")  #560 (line in Coconut source)
                    _coconut_match_set_name_to = _coconut_match_temp_27  #560 (line in Coconut source)
                    _coconut_match_set_name_data_ = _coconut_match_temp_28  #560 (line in Coconut source)
                    if not _coconut_match_kwargs:  #560 (line in Coconut source)
                        _coconut_match_check_8 = True  #560 (line in Coconut source)
            if _coconut_match_check_8:  #560 (line in Coconut source)
                to = _coconut_match_set_name_to  #560 (line in Coconut source)
                data_ = _coconut_match_set_name_data_  #560 (line in Coconut source)

                _coconut_where_top_0 = _TOP[to]  #561 (line in Coconut source)
                return _coconut_tail_call_of(_packed)(to, (int(_coconut_where_top_0 * max(0, min(1, x))) for x in data_))  #560 (line in Coconut source)


        if not _coconut_match_check_8:  #562 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #562 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("code" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("data_" in _coconut_match_kwargs)):  #562 (line in Coconut source)
                if _coconut_match_args[1] == "f":  #562 (line in Coconut source)
                    _coconut_match_set_name_code = _coconut_match_args[0]  #562 (line in Coconut source)
                    _coconut_match_temp_29 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("data_")  #562 (line in Coconut source)
                    _coconut_match_set_name_data_ = _coconut_match_temp_29  #562 (line in Coconut source)
                    if not _coconut_match_kwargs:  #562 (line in Coconut source)
                        _coconut_match_check_8 = True  #562 (line in Coconut source)
            if _coconut_match_check_8:  #562 (line in Coconut source)
                code = _coconut_match_set_name_code  #562 (line in Coconut source)
                data_ = _coconut_match_set_name_data_  #562 (line in Coconut source)

                _coconut_where_top_1 = _TOP[code]  #563 (line in Coconut source)
                return _coconut_tail_call_of(_packed)("f", (x / _coconut_where_top_1 for x in data_))  #562 (line in Coconut source)


        if not _coconut_match_check_8:  #564 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #564 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("code" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("to" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("data_" in _coconut_match_kwargs)):  #564 (line in Coconut source)
                _coconut_match_temp_30 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("code")  #564 (line in Coconut source)
                _coconut_match_temp_31 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("to")  #564 (line in Coconut source)
                _coconut_match_temp_32 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("data_")  #564 (line in Coconut source)
                _coconut_match_set_name_code = _coconut_match_temp_30  #564 (line in Coconut source)
                _coconut_match_set_name_to = _coconut_match_temp_31  #564 (line in Coconut source)
                _coconut_match_set_name_data_ = _coconut_match_temp_32  #564 (line in Coconut source)
                if not _coconut_match_kwargs:  #564 (line in Coconut source)
                    _coconut_match_check_8 = True  #564 (line in Coconut source)
            if _coconut_match_check_8:  #564 (line in Coconut source)
                code = _coconut_match_set_name_code  #564 (line in Coconut source)
                to = _coconut_match_set_name_to  #564 (line in Coconut source)
                data_ = _coconut_match_set_name_data_  #564 (line in Coconut source)
                if _TOP[code] < _TOP[to]:  #564 (line in Coconut source)

                    _coconut_where_scale_0 = _TOP[to] // _TOP[code]  #565 (line in Coconut source)
                    return _coconut_tail_call_of(_packed)(to, [x * _coconut_where_scale_0 for x in data_])  #564 (line in Coconut source)

                else:  #564 (line in Coconut source)
                    _coconut_match_check_8 = False  #564 (line in Coconut source)

        if not _coconut_match_check_8:  #566 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #566 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("code" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("to" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("data_" in _coconut_match_kwargs)):  #566 (line in Coconut source)
                _coconut_match_temp_33 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("code")  #566 (line in Coconut source)
                _coconut_match_temp_34 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("to")  #566 (line in Coconut source)
                _coconut_match_temp_35 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("data_")  #566 (line in Coconut source)
                _coconut_match_set_name_code = _coconut_match_temp_33  #566 (line in Coconut source)
                _coconut_match_set_name_to = _coconut_match_temp_34  #566 (line in Coconut source)
                _coconut_match_set_name_data_ = _coconut_match_temp_35  #566 (line in Coconut source)
                if not _coconut_match_kwargs:  #566 (line in Coconut source)
                    _coconut_match_check_8 = True  #566 (line in Coconut source)
            if _coconut_match_check_8:  #566 (line in Coconut source)
                code = _coconut_match_set_name_code  #566 (line in Coconut source)
                to = _coconut_match_set_name_to  #566 (line in Coconut source)
                data_ = _coconut_match_set_name_data_  #566 (line in Coconut source)

                _coconut_where_scale_1 = (_TOP[code] + 1) // (_TOP[to] + 1)  #567 (line in Coconut source)


                return _coconut_tail_call_of(_packed)(to, [x // _coconut_where_scale_1 for x in data_])  #566 (line in Coconut source)


        if _coconut_match_check_8 is False:  #556 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _recoded:', _coconut_match_args, _coconut_match_kwargs)  #556 (line in Coconut source)




@_coconut_tco  #567 (line in Coconut source)
def _respaced(space: str, to: str, code: str, data_: T.Any) -> T.Any:  #570 (line in Coconut source)
    """Components in another color space."""  #571 (line in Coconut source)
    if space == to:  #572 (line in Coconut source)
        return data_  #573 (line in Coconut source)
    planes = [data_[i::_COUNTS[space]] for i in range(_COUNTS[space])]  #574 (line in Coconut source)
    moved = _moved(space, to, _TOP[code], planes)  #575 (line in Coconut source)
    if not data_:  #578 (line in Coconut source)
        return data_[:0]  #577 (line in Coconut source)
    return _coconut_tail_call_of(_packed)(code, moved[0] if len(moved) == 1 else (flatten)(zip(*moved)))  #579 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_respaced)  #570 (line in Coconut source)


if TYPE_CHECKING:  #583 (line in Coconut source)
    _Planes = _coconut.TypeAliasType("_Planes", 'T.List[T.Any]')  # type: _coconut.typing.TypeAlias  #583 (line in Coconut source)
else:  #583 (line in Coconut source)
    _Planes = _coconut_type_alias('_Planes', 'T.List[T.Any]', _coconut.globals())  #583 (line in Coconut source)



if TYPE_CHECKING:  #586 (line in Coconut source)
    @_coconut_tco  #586 (line in Coconut source)
    def _moved(space: str, to: str, top: int, planes: _Planes) -> _Planes:  #586 (line in Coconut source)
        """Planes of components in another color space, where top is as bright as they can be."""  #586 (line in Coconut source)

        if space == to:  #589 (line in Coconut source)
            return planes  #589 (line in Coconut source)
        _coconut_case_item_1 = planes  #590 (line in Coconut source)
        if space == "Y" and to == "YA" and _coconut.bool():  #590 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_1, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_1, (_coconut.str, _coconut.bytes))  #590 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_1) == 1  #590 (line in Coconut source)
            _coconut_case_y_0 = _coconut_case_item_1[0]  # pyright: ignore[reportGeneralTypeIssues]  #590 (line in Coconut source)
            return [_coconut_case_y_0, [top,] * len(_coconut_case_y_0)]  #590 (line in Coconut source)
        _coconut_case_item_2 = planes  #591 (line in Coconut source)
        if space == "Y" and to == "RGB" and _coconut.bool():  #591 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_2, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_2, (_coconut.str, _coconut.bytes))  #591 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_2) == 1  #591 (line in Coconut source)
            _coconut_case_y_1 = _coconut_case_item_2[0]  # pyright: ignore[reportGeneralTypeIssues]  #591 (line in Coconut source)
            return [_coconut_case_y_1, _coconut_case_y_1, _coconut_case_y_1]  #591 (line in Coconut source)
        _coconut_case_item_3 = planes  #592 (line in Coconut source)
        if space == "Y" and to == "RGBA" and _coconut.bool():  #592 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_3, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_3, (_coconut.str, _coconut.bytes))  #592 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_3) == 1  #592 (line in Coconut source)
            _coconut_case_y_2 = _coconut_case_item_3[0]  # pyright: ignore[reportGeneralTypeIssues]  #592 (line in Coconut source)
            return [_coconut_case_y_2, _coconut_case_y_2, _coconut_case_y_2, [top,] * len(_coconut_case_y_2)]  #592 (line in Coconut source)
        _coconut_case_item_4 = planes  #593 (line in Coconut source)
        if space == "YA" and to == "Y" and _coconut.bool():  #593 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_4, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_4, (_coconut.str, _coconut.bytes))  #593 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_4) == 2  #593 (line in Coconut source)
            _coconut_case_y_3 = _coconut_case_item_4[0]  # pyright: ignore[reportGeneralTypeIssues]  #593 (line in Coconut source)
            return [_coconut_case_y_3,]  #593 (line in Coconut source)
        _coconut_case_item_5 = planes  #594 (line in Coconut source)
        if space == "YA" and to == "RGBA" and _coconut.bool():  #594 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_5, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_5, (_coconut.str, _coconut.bytes))  #594 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_5) == 2  #594 (line in Coconut source)
            _coconut_case_y_4 = _coconut_case_item_5[0]  # pyright: ignore[reportGeneralTypeIssues]  #594 (line in Coconut source)
            _coconut_case_a_0 = _coconut_case_item_5[1]  # pyright: ignore[reportGeneralTypeIssues]  #594 (line in Coconut source)
            return [_coconut_case_y_4, _coconut_case_y_4, _coconut_case_y_4, _coconut_case_a_0]  #594 (line in Coconut source)
        _coconut_case_item_6 = planes  #595 (line in Coconut source)
        if space == "YA" and _coconut.bool():  #595 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_6, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_6, (_coconut.str, _coconut.bytes))  #595 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_6) == 2  #595 (line in Coconut source)
            _coconut_case_y_5 = _coconut_case_item_6[0]  # pyright: ignore[reportGeneralTypeIssues]  #595 (line in Coconut source)
            return _moved("Y", to, top, [_coconut_case_y_5,])  #595 (line in Coconut source)
        _coconut_case_item_7 = planes  #596 (line in Coconut source)
        if space == "RGB" and to == "RGBA" and _coconut.bool():  #596 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_7, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_7, (_coconut.str, _coconut.bytes))  #596 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_7) == 3  #596 (line in Coconut source)
            _coconut_case_r_0 = _coconut_case_item_7[0]  # pyright: ignore[reportGeneralTypeIssues]  #596 (line in Coconut source)
            _coconut_case_g_0 = _coconut_case_item_7[1]  # pyright: ignore[reportGeneralTypeIssues]  #596 (line in Coconut source)
            _coconut_case_b_0 = _coconut_case_item_7[2]  # pyright: ignore[reportGeneralTypeIssues]  #596 (line in Coconut source)
            return [_coconut_case_r_0, _coconut_case_g_0, _coconut_case_b_0, [top,] * len(_coconut_case_r_0)]  #596 (line in Coconut source)
        _coconut_case_item_8 = planes  #597 (line in Coconut source)
        if space == "RGB" and to == "Y" and _coconut.bool():  #597 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_8, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_8, (_coconut.str, _coconut.bytes))  #597 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_8) == 3  #597 (line in Coconut source)
            _coconut_case_r_1 = _coconut_case_item_8[0]  # pyright: ignore[reportGeneralTypeIssues]  #597 (line in Coconut source)
            _coconut_case_g_1 = _coconut_case_item_8[1]  # pyright: ignore[reportGeneralTypeIssues]  #597 (line in Coconut source)
            _coconut_case_b_1 = _coconut_case_item_8[2]  # pyright: ignore[reportGeneralTypeIssues]  #597 (line in Coconut source)
            return [[_luma(top, *px) for px in zip(_coconut_case_r_1, _coconut_case_g_1, _coconut_case_b_1)],]  #597 (line in Coconut source)
        if space == "RGB" and to == "YA":  #598 (line in Coconut source)
            return [*_moved("RGB", "Y", top, planes), [top,] * len(planes[0])]  #599 (line in Coconut source)
        _coconut_case_item_9 = planes  #601 (line in Coconut source)
        if space == "RGB" and to == "CMYK" and _coconut.bool():  #601 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_9, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_9, (_coconut.str, _coconut.bytes))  #601 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_9) == 3  #601 (line in Coconut source)
            _coconut_case_r_2 = _coconut_case_item_9[0]  # pyright: ignore[reportGeneralTypeIssues]  #601 (line in Coconut source)
            _coconut_case_g_2 = _coconut_case_item_9[1]  # pyright: ignore[reportGeneralTypeIssues]  #601 (line in Coconut source)
            _coconut_case_b_2 = _coconut_case_item_9[2]  # pyright: ignore[reportGeneralTypeIssues]  #601 (line in Coconut source)
            return ((_planes_of)([_rgb_to_cmyk(top, *px) for px in zip(_coconut_case_r_2, _coconut_case_g_2, _coconut_case_b_2)]))  #602 (line in Coconut source)
        _coconut_case_item_10 = planes  #604 (line in Coconut source)
        if space == "RGB" and to == "YCbCr" and _coconut.bool():  #604 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_10, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_10, (_coconut.str, _coconut.bytes))  #604 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_10) == 3  #604 (line in Coconut source)
            _coconut_case_r_3 = _coconut_case_item_10[0]  # pyright: ignore[reportGeneralTypeIssues]  #604 (line in Coconut source)
            _coconut_case_g_3 = _coconut_case_item_10[1]  # pyright: ignore[reportGeneralTypeIssues]  #604 (line in Coconut source)
            _coconut_case_b_3 = _coconut_case_item_10[2]  # pyright: ignore[reportGeneralTypeIssues]  #604 (line in Coconut source)
            return ((_planes_of)([_rgb_to_ycbcr(*px) for px in zip(_coconut_case_r_3, _coconut_case_g_3, _coconut_case_b_3)]))  #605 (line in Coconut source)
        if space == "RGB" and to == "YCbCrK":  #607 (line in Coconut source)
            [*_coconut_where_colors_0, _coconut_where_k_0] = _moved("RGB", "CMYK", top, planes)  #608 (line in Coconut source)
            return [*_moved("RGB", "YCbCr", top, [[top - x for x in plane] for plane in _coconut_where_colors_0]), _coconut_where_k_0]  #607 (line in Coconut source)

        _coconut_case_item_11 = planes  #609 (line in Coconut source)
        if space == "RGBA" and to == "YA" and _coconut.bool():  #609 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_11, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_11, (_coconut.str, _coconut.bytes))  #609 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_11) == 4  #609 (line in Coconut source)
            _coconut_case_r_4 = _coconut_case_item_11[0]  # pyright: ignore[reportGeneralTypeIssues]  #609 (line in Coconut source)
            _coconut_case_g_4 = _coconut_case_item_11[1]  # pyright: ignore[reportGeneralTypeIssues]  #609 (line in Coconut source)
            _coconut_case_b_4 = _coconut_case_item_11[2]  # pyright: ignore[reportGeneralTypeIssues]  #609 (line in Coconut source)
            _coconut_case_a_1 = _coconut_case_item_11[3]  # pyright: ignore[reportGeneralTypeIssues]  #609 (line in Coconut source)
            return [*_moved("RGB", "Y", top, [_coconut_case_r_4, _coconut_case_g_4, _coconut_case_b_4]), _coconut_case_a_1]  #609 (line in Coconut source)
        _coconut_case_item_12 = planes  #610 (line in Coconut source)
        if space == "RGBA" and _coconut.bool():  #610 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_12, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_12, (_coconut.str, _coconut.bytes))  #610 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_12) == 4  #610 (line in Coconut source)
            _coconut_case_r_5 = _coconut_case_item_12[0]  # pyright: ignore[reportGeneralTypeIssues]  #610 (line in Coconut source)
            _coconut_case_g_5 = _coconut_case_item_12[1]  # pyright: ignore[reportGeneralTypeIssues]  #610 (line in Coconut source)
            _coconut_case_b_5 = _coconut_case_item_12[2]  # pyright: ignore[reportGeneralTypeIssues]  #610 (line in Coconut source)
            return _moved("RGB", to, top, [_coconut_case_r_5, _coconut_case_g_5, _coconut_case_b_5])  #610 (line in Coconut source)
        _coconut_case_item_13 = planes  #611 (line in Coconut source)
        if space == "YCbCr" and to == "Y" and _coconut.bool():  #611 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_13, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_13, (_coconut.str, _coconut.bytes))  #611 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_13) == 3  #611 (line in Coconut source)
            _coconut_case_y_6 = _coconut_case_item_13[0]  # pyright: ignore[reportGeneralTypeIssues]  #611 (line in Coconut source)
            return [_coconut_case_y_6,]  #611 (line in Coconut source)
        _coconut_case_item_14 = planes  #612 (line in Coconut source)
        if space == "YCbCr" and to == "RGB" and _coconut.bool():  #612 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_14, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_14, (_coconut.str, _coconut.bytes))  #612 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_14) == 3  #612 (line in Coconut source)
            _coconut_case_y_7 = _coconut_case_item_14[0]  # pyright: ignore[reportGeneralTypeIssues]  #612 (line in Coconut source)
            _coconut_case_cb_0 = _coconut_case_item_14[1]  # pyright: ignore[reportGeneralTypeIssues]  #612 (line in Coconut source)
            _coconut_case_cr_0 = _coconut_case_item_14[2]  # pyright: ignore[reportGeneralTypeIssues]  #612 (line in Coconut source)
            return [[_CLAMPED[l + _CR_TO_R[c]] for l, c in zip(_coconut_case_y_7, _coconut_case_cr_0)], [  #613 (line in Coconut source)
                    _CLAMPED[l + ((_CB_TO_G[c] + _CR_TO_G[d]) >> 16)]  #615 (line in Coconut source)
                    for l, c, d in zip(_coconut_case_y_7, _coconut_case_cb_0, _coconut_case_cr_0)],  #616 (line in Coconut source)
                [_CLAMPED[l + _CB_TO_B[c]] for l, c in zip(_coconut_case_y_7, _coconut_case_cb_0)]]  #618 (line in Coconut source)
        _coconut_case_item_15 = planes  #620 (line in Coconut source)
        if space == "YCbCrK" and to == "CMYK" and _coconut.bool():  #620 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_15, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_15, (_coconut.str, _coconut.bytes))  #620 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_15) == 4  #620 (line in Coconut source)
            _coconut_case_y_8 = _coconut_case_item_15[0]  # pyright: ignore[reportGeneralTypeIssues]  #620 (line in Coconut source)
            _coconut_case_cb_1 = _coconut_case_item_15[1]  # pyright: ignore[reportGeneralTypeIssues]  #620 (line in Coconut source)
            _coconut_case_cr_1 = _coconut_case_item_15[2]  # pyright: ignore[reportGeneralTypeIssues]  #620 (line in Coconut source)
            _coconut_case_k_0 = _coconut_case_item_15[3]  # pyright: ignore[reportGeneralTypeIssues]  #620 (line in Coconut source)
            return [*([top - x for x in plane]  #622 (line in Coconut source)
                    for plane in zip(*(_ycbcr_to_rgb_f(*px) for px in zip(_coconut_case_y_8, _coconut_case_cb_1, _coconut_case_cr_1)))), _coconut_case_k_0]  #623 (line in Coconut source)
        if space == "YCbCrK":  #627 (line in Coconut source)
            return _moved(  #627 (line in Coconut source)
                "CMYK", to, top, _moved("YCbCrK", "CMYK", top, planes))  #628 (line in Coconut source)
        _coconut_case_item_16 = planes  #630 (line in Coconut source)
        if space == "CMYK" and to == "RGB" and _coconut.bool():  #630 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_16, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_16, (_coconut.str, _coconut.bytes))  #630 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_16) == 4  #630 (line in Coconut source)
            _coconut_case_c_0 = _coconut_case_item_16[0]  # pyright: ignore[reportGeneralTypeIssues]  #630 (line in Coconut source)
            m = _coconut_case_item_16[1]  # pyright: ignore[reportGeneralTypeIssues]  #630 (line in Coconut source)
            _coconut_case_y_9 = _coconut_case_item_16[2]  # pyright: ignore[reportGeneralTypeIssues]  #630 (line in Coconut source)
            _coconut_case_k_1 = _coconut_case_item_16[3]  # pyright: ignore[reportGeneralTypeIssues]  #630 (line in Coconut source)
            return [[(top - x) * (top - dark) // top for x, dark in zip(plane, _coconut_case_k_1)]  #631 (line in Coconut source)
                for plane in (_coconut_case_c_0, m, _coconut_case_y_9)]  #632 (line in Coconut source)
        return _moved(  #634 (line in Coconut source)
            "RGB", to, top, _moved(space, "RGB", top, planes))  #635 (line in Coconut source)


else:  #586 (line in Coconut source)
    @_coconut_tco  #586 (line in Coconut source)
    @_coconut_match_params('0 space, to, top, planes', {"space": 'str', "to": 'str', "top": 'int', "planes": '_Planes', "return": '_Planes'})  #587 (line in Coconut source)
    def _moved(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #586 (line in Coconut source)
        """Planes of components in another color space, where top is as bright as they can be."""  #586 (line in Coconut source)
        def _coconut_mock_0(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #586 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #586 (line in Coconut source)
        while True:  #586 (line in Coconut source)

            _coconut_match_check_9 = False  # type: _coconut.bool  #586 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #586 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #586 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #586 (line in Coconut source)
            if not _coconut_match_check_9:  #589 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #589 (line in Coconut source)
                if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ("space" not in _coconut_match_kwargs) and ("to" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("planes" in _coconut_match_kwargs)):  #589 (line in Coconut source)
                    _coconut_match_set_name_space = _coconut_match_args[0]  #589 (line in Coconut source)
                    _coconut_match_set_name_to = _coconut_match_args[1]  #589 (line in Coconut source)
                    _coconut_match_temp_36 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("planes")  #589 (line in Coconut source)
                    _coconut_match_set_name_planes = _coconut_match_temp_36  #589 (line in Coconut source)
                    if not _coconut_match_kwargs:  #589 (line in Coconut source)
                        _coconut_match_check_9 = True  #589 (line in Coconut source)
                if _coconut_match_check_9:  #589 (line in Coconut source)
                    space = _coconut_match_set_name_space  #589 (line in Coconut source)
                    to = _coconut_match_set_name_to  #589 (line in Coconut source)
                    planes = _coconut_match_set_name_planes  #589 (line in Coconut source)
                    if space == to:  #589 (line in Coconut source)

                        return planes  #589 (line in Coconut source)
                    else:  #589 (line in Coconut source)
                        _coconut_match_check_9 = False  #589 (line in Coconut source)

            if not _coconut_match_check_9:  #590 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #590 (line in Coconut source)
                if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("top" not in _coconut_match_kwargs):  #590 (line in Coconut source)
                    if (_coconut_match_args[0] == "Y") and (_coconut_match_args[1] == "YA"):  #590 (line in Coconut source)
                        _coconut_match_set_name_top = _coconut_match_args[2]  #590 (line in Coconut source)
                        _coconut_match_temp_37 = _coconut_match_args[3]  #590 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_37, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_37, _coconut.list) or _coconut.isinstance(_coconut_match_temp_37, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_37) == 1):  #590 (line in Coconut source)
                            _coconut_match_set_name_y = _coconut_match_temp_37[0]  #590 (line in Coconut source)
                            if not _coconut_match_kwargs:  #590 (line in Coconut source)
                                _coconut_match_check_9 = True  #590 (line in Coconut source)
                if _coconut_match_check_9:  #590 (line in Coconut source)
                    top = _coconut_match_set_name_top  #590 (line in Coconut source)
                    y = _coconut_match_set_name_y  #590 (line in Coconut source)
                    if _coconut_match_check_9 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_37, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_37, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_37, _coconut.str_like_types)):  #590 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _moved:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #590 (line in Coconut source)

                    return [y, [top,] * len(y)]  #590 (line in Coconut source)

            if not _coconut_match_check_9:  #591 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #591 (line in Coconut source)
                if _coconut_match_args_len == 4:  #591 (line in Coconut source)
                    if (_coconut_match_args[0] == "Y") and (_coconut_match_args[1] == "RGB"):  #591 (line in Coconut source)
                        _coconut_match_temp_38 = _coconut_match_args[3]  #591 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_38, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_38, _coconut.list) or _coconut.isinstance(_coconut_match_temp_38, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_38) == 1):  #591 (line in Coconut source)
                            _coconut_match_set_name_y = _coconut_match_temp_38[0]  #591 (line in Coconut source)
                            if not _coconut_match_kwargs:  #591 (line in Coconut source)
                                _coconut_match_check_9 = True  #591 (line in Coconut source)
                if _coconut_match_check_9:  #591 (line in Coconut source)
                    y = _coconut_match_set_name_y  #591 (line in Coconut source)
                    if _coconut_match_check_9 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_38, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_38, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_38, _coconut.str_like_types)):  #591 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _moved:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #591 (line in Coconut source)

                    return [y, y, y]  #591 (line in Coconut source)

            if not _coconut_match_check_9:  #592 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #592 (line in Coconut source)
                if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("top" not in _coconut_match_kwargs):  #592 (line in Coconut source)
                    if (_coconut_match_args[0] == "Y") and (_coconut_match_args[1] == "RGBA"):  #592 (line in Coconut source)
                        _coconut_match_set_name_top = _coconut_match_args[2]  #592 (line in Coconut source)
                        _coconut_match_temp_39 = _coconut_match_args[3]  #592 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_39, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_39, _coconut.list) or _coconut.isinstance(_coconut_match_temp_39, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_39) == 1):  #592 (line in Coconut source)
                            _coconut_match_set_name_y = _coconut_match_temp_39[0]  #592 (line in Coconut source)
                            if not _coconut_match_kwargs:  #592 (line in Coconut source)
                                _coconut_match_check_9 = True  #592 (line in Coconut source)
                if _coconut_match_check_9:  #592 (line in Coconut source)
                    top = _coconut_match_set_name_top  #592 (line in Coconut source)
                    y = _coconut_match_set_name_y  #592 (line in Coconut source)
                    if _coconut_match_check_9 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_39, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_39, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_39, _coconut.str_like_types)):  #592 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _moved:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #592 (line in Coconut source)

                    return [y, y, y, [top,] * len(y)]  #592 (line in Coconut source)

            if not _coconut_match_check_9:  #593 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #593 (line in Coconut source)
                if _coconut_match_args_len == 4:  #593 (line in Coconut source)
                    if (_coconut_match_args[0] == "YA") and (_coconut_match_args[1] == "Y"):  #593 (line in Coconut source)
                        _coconut_match_temp_40 = _coconut_match_args[3]  #593 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_40, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_40, _coconut.list) or _coconut.isinstance(_coconut_match_temp_40, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_40) == 2):  #593 (line in Coconut source)
                            _coconut_match_set_name_y = _coconut_match_temp_40[0]  #593 (line in Coconut source)
                            if not _coconut_match_kwargs:  #593 (line in Coconut source)
                                _coconut_match_check_9 = True  #593 (line in Coconut source)
                if _coconut_match_check_9:  #593 (line in Coconut source)
                    y = _coconut_match_set_name_y  #593 (line in Coconut source)
                    if _coconut_match_check_9 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_40, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_40, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_40, _coconut.str_like_types)):  #593 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _moved:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #593 (line in Coconut source)

                    return [y,]  #593 (line in Coconut source)

            if not _coconut_match_check_9:  #594 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #594 (line in Coconut source)
                if _coconut_match_args_len == 4:  #594 (line in Coconut source)
                    if (_coconut_match_args[0] == "YA") and (_coconut_match_args[1] == "RGBA"):  #594 (line in Coconut source)
                        _coconut_match_temp_41 = _coconut_match_args[3]  #594 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_41, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_41, _coconut.list) or _coconut.isinstance(_coconut_match_temp_41, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_41) == 2):  #594 (line in Coconut source)
                            _coconut_match_set_name_y = _coconut_match_temp_41[0]  #594 (line in Coconut source)
                            _coconut_match_set_name_a = _coconut_match_temp_41[1]  #594 (line in Coconut source)
                            if not _coconut_match_kwargs:  #594 (line in Coconut source)
                                _coconut_match_check_9 = True  #594 (line in Coconut source)
                if _coconut_match_check_9:  #594 (line in Coconut source)
                    y = _coconut_match_set_name_y  #594 (line in Coconut source)
                    a = _coconut_match_set_name_a  #594 (line in Coconut source)
                    if _coconut_match_check_9 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_41, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_41, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_41, _coconut.str_like_types)):  #594 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _moved:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #594 (line in Coconut source)

                    return [y, y, y, a]  #594 (line in Coconut source)

            if not _coconut_match_check_9:  #595 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #595 (line in Coconut source)
                if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("to" not in _coconut_match_kwargs) and ("top" not in _coconut_match_kwargs):  #595 (line in Coconut source)
                    if _coconut_match_args[0] == "YA":  #595 (line in Coconut source)
                        _coconut_match_set_name_to = _coconut_match_args[1]  #595 (line in Coconut source)
                        _coconut_match_set_name_top = _coconut_match_args[2]  #595 (line in Coconut source)
                        _coconut_match_temp_42 = _coconut_match_args[3]  #595 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_42, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_42, _coconut.list) or _coconut.isinstance(_coconut_match_temp_42, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_42) == 2):  #595 (line in Coconut source)
                            _coconut_match_set_name_y = _coconut_match_temp_42[0]  #595 (line in Coconut source)
                            if not _coconut_match_kwargs:  #595 (line in Coconut source)
                                _coconut_match_check_9 = True  #595 (line in Coconut source)
                if _coconut_match_check_9:  #595 (line in Coconut source)
                    to = _coconut_match_set_name_to  #595 (line in Coconut source)
                    top = _coconut_match_set_name_top  #595 (line in Coconut source)
                    y = _coconut_match_set_name_y  #595 (line in Coconut source)
                    if _coconut_match_check_9 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_42, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_42, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_42, _coconut.str_like_types)):  #595 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _moved:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #595 (line in Coconut source)

                    try:  #595 (line in Coconut source)
                        _coconut_tre_check_0 = _moved is _coconut_recursive_func_0  #595 (line in Coconut source)
                    except _coconut.NameError:  #595 (line in Coconut source)
                        _coconut_tre_check_0 = False  #595 (line in Coconut source)
                    if _coconut_tre_check_0:  #595 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0("Y", to, top, [y,])  #595 (line in Coconut source)
                        continue  #595 (line in Coconut source)
                    else:  #595 (line in Coconut source)
                        return _coconut_tail_call_of(_moved)("Y", to, top, [y,])  #595 (line in Coconut source)


            if not _coconut_match_check_9:  #596 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #596 (line in Coconut source)
                if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("top" not in _coconut_match_kwargs):  #596 (line in Coconut source)
                    if (_coconut_match_args[0] == "RGB") and (_coconut_match_args[1] == "RGBA"):  #596 (line in Coconut source)
                        _coconut_match_set_name_top = _coconut_match_args[2]  #596 (line in Coconut source)
                        _coconut_match_temp_43 = _coconut_match_args[3]  #596 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_43, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_43, _coconut.list) or _coconut.isinstance(_coconut_match_temp_43, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_43) == 3):  #596 (line in Coconut source)
                            _coconut_match_set_name_r = _coconut_match_temp_43[0]  #596 (line in Coconut source)
                            _coconut_match_set_name_g = _coconut_match_temp_43[1]  #596 (line in Coconut source)
                            _coconut_match_set_name_b = _coconut_match_temp_43[2]  #596 (line in Coconut source)
                            if not _coconut_match_kwargs:  #596 (line in Coconut source)
                                _coconut_match_check_9 = True  #596 (line in Coconut source)
                if _coconut_match_check_9:  #596 (line in Coconut source)
                    top = _coconut_match_set_name_top  #596 (line in Coconut source)
                    r = _coconut_match_set_name_r  #596 (line in Coconut source)
                    g = _coconut_match_set_name_g  #596 (line in Coconut source)
                    b = _coconut_match_set_name_b  #596 (line in Coconut source)
                    if _coconut_match_check_9 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_43, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_43, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_43, _coconut.str_like_types)):  #596 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _moved:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #596 (line in Coconut source)

                    return [r, g, b, [top,] * len(r)]  #596 (line in Coconut source)

            if not _coconut_match_check_9:  #597 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #597 (line in Coconut source)
                if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("top" not in _coconut_match_kwargs):  #597 (line in Coconut source)
                    if (_coconut_match_args[0] == "RGB") and (_coconut_match_args[1] == "Y"):  #597 (line in Coconut source)
                        _coconut_match_set_name_top = _coconut_match_args[2]  #597 (line in Coconut source)
                        _coconut_match_temp_44 = _coconut_match_args[3]  #597 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_44, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_44, _coconut.list) or _coconut.isinstance(_coconut_match_temp_44, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_44) == 3):  #597 (line in Coconut source)
                            _coconut_match_set_name_r = _coconut_match_temp_44[0]  #597 (line in Coconut source)
                            _coconut_match_set_name_g = _coconut_match_temp_44[1]  #597 (line in Coconut source)
                            _coconut_match_set_name_b = _coconut_match_temp_44[2]  #597 (line in Coconut source)
                            if not _coconut_match_kwargs:  #597 (line in Coconut source)
                                _coconut_match_check_9 = True  #597 (line in Coconut source)
                if _coconut_match_check_9:  #597 (line in Coconut source)
                    top = _coconut_match_set_name_top  #597 (line in Coconut source)
                    r = _coconut_match_set_name_r  #597 (line in Coconut source)
                    g = _coconut_match_set_name_g  #597 (line in Coconut source)
                    b = _coconut_match_set_name_b  #597 (line in Coconut source)
                    if _coconut_match_check_9 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_44, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_44, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_44, _coconut.str_like_types)):  #597 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _moved:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #597 (line in Coconut source)

                    return [[_luma(top, *px) for px in zip(r, g, b)],]  #597 (line in Coconut source)

            if not _coconut_match_check_9:  #598 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #598 (line in Coconut source)
                if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 2) != ("top" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("planes" in _coconut_match_kwargs)):  #598 (line in Coconut source)
                    if (_coconut_match_args[0] == "RGB") and (_coconut_match_args[1] == "YA"):  #598 (line in Coconut source)
                        _coconut_match_temp_45 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("top")  #598 (line in Coconut source)
                        _coconut_match_temp_46 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("planes")  #598 (line in Coconut source)
                        _coconut_match_set_name_top = _coconut_match_temp_45  #598 (line in Coconut source)
                        _coconut_match_set_name_planes = _coconut_match_temp_46  #598 (line in Coconut source)
                        if not _coconut_match_kwargs:  #598 (line in Coconut source)
                            _coconut_match_check_9 = True  #598 (line in Coconut source)
                if _coconut_match_check_9:  #598 (line in Coconut source)
                    top = _coconut_match_set_name_top  #598 (line in Coconut source)
                    planes = _coconut_match_set_name_planes  #598 (line in Coconut source)

                    return [*_moved("RGB", "Y", top, planes), [top,] * len(planes[0])]  #599 (line in Coconut source)

            if not _coconut_match_check_9:  #601 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #601 (line in Coconut source)
                if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("top" not in _coconut_match_kwargs):  #601 (line in Coconut source)
                    if (_coconut_match_args[0] == "RGB") and (_coconut_match_args[1] == "CMYK"):  #601 (line in Coconut source)
                        _coconut_match_set_name_top = _coconut_match_args[2]  #601 (line in Coconut source)
                        _coconut_match_temp_47 = _coconut_match_args[3]  #601 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_47, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_47, _coconut.list) or _coconut.isinstance(_coconut_match_temp_47, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_47) == 3):  #601 (line in Coconut source)
                            _coconut_match_set_name_r = _coconut_match_temp_47[0]  #601 (line in Coconut source)
                            _coconut_match_set_name_g = _coconut_match_temp_47[1]  #601 (line in Coconut source)
                            _coconut_match_set_name_b = _coconut_match_temp_47[2]  #601 (line in Coconut source)
                            if not _coconut_match_kwargs:  #601 (line in Coconut source)
                                _coconut_match_check_9 = True  #601 (line in Coconut source)
                if _coconut_match_check_9:  #601 (line in Coconut source)
                    top = _coconut_match_set_name_top  #601 (line in Coconut source)
                    r = _coconut_match_set_name_r  #601 (line in Coconut source)
                    g = _coconut_match_set_name_g  #601 (line in Coconut source)
                    b = _coconut_match_set_name_b  #601 (line in Coconut source)
                    if _coconut_match_check_9 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_47, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_47, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_47, _coconut.str_like_types)):  #601 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _moved:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #601 (line in Coconut source)

                    return _coconut_tail_call_of((_planes_of))([_rgb_to_cmyk(top, *px) for px in zip(r, g, b)])  #602 (line in Coconut source)

            if not _coconut_match_check_9:  #604 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #604 (line in Coconut source)
                if _coconut_match_args_len == 4:  #604 (line in Coconut source)
                    if (_coconut_match_args[0] == "RGB") and (_coconut_match_args[1] == "YCbCr"):  #604 (line in Coconut source)
                        _coconut_match_temp_48 = _coconut_match_args[3]  #604 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_48, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_48, _coconut.list) or _coconut.isinstance(_coconut_match_temp_48, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_48) == 3):  #604 (line in Coconut source)
                            _coconut_match_set_name_r = _coconut_match_temp_48[0]  #604 (line in Coconut source)
                            _coconut_match_set_name_g = _coconut_match_temp_48[1]  #604 (line in Coconut source)
                            _coconut_match_set_name_b = _coconut_match_temp_48[2]  #604 (line in Coconut source)
                            if not _coconut_match_kwargs:  #604 (line in Coconut source)
                                _coconut_match_check_9 = True  #604 (line in Coconut source)
                if _coconut_match_check_9:  #604 (line in Coconut source)
                    r = _coconut_match_set_name_r  #604 (line in Coconut source)
                    g = _coconut_match_set_name_g  #604 (line in Coconut source)
                    b = _coconut_match_set_name_b  #604 (line in Coconut source)
                    if _coconut_match_check_9 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_48, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_48, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_48, _coconut.str_like_types)):  #604 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _moved:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #604 (line in Coconut source)

                    return _coconut_tail_call_of((_planes_of))([_rgb_to_ycbcr(*px) for px in zip(r, g, b)])  #605 (line in Coconut source)

            if not _coconut_match_check_9:  #607 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #607 (line in Coconut source)
                if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 2) != ("top" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("planes" in _coconut_match_kwargs)):  #607 (line in Coconut source)
                    if (_coconut_match_args[0] == "RGB") and (_coconut_match_args[1] == "YCbCrK"):  #607 (line in Coconut source)
                        _coconut_match_temp_49 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("top")  #607 (line in Coconut source)
                        _coconut_match_temp_50 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("planes")  #607 (line in Coconut source)
                        _coconut_match_set_name_top = _coconut_match_temp_49  #607 (line in Coconut source)
                        _coconut_match_set_name_planes = _coconut_match_temp_50  #607 (line in Coconut source)
                        if not _coconut_match_kwargs:  #607 (line in Coconut source)
                            _coconut_match_check_9 = True  #607 (line in Coconut source)
                if _coconut_match_check_9:  #607 (line in Coconut source)
                    top = _coconut_match_set_name_top  #607 (line in Coconut source)
                    planes = _coconut_match_set_name_planes  #607 (line in Coconut source)

                    [*_coconut_where_colors_0, _coconut_where_k_0] = _moved("RGB", "CMYK", top, planes)  #608 (line in Coconut source)
                    return [*_moved("RGB", "YCbCr", top, [[top - x for x in plane] for plane in _coconut_where_colors_0]), _coconut_where_k_0]  #607 (line in Coconut source)


            if not _coconut_match_check_9:  #609 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #609 (line in Coconut source)
                if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("top" not in _coconut_match_kwargs):  #609 (line in Coconut source)
                    if (_coconut_match_args[0] == "RGBA") and (_coconut_match_args[1] == "YA"):  #609 (line in Coconut source)
                        _coconut_match_set_name_top = _coconut_match_args[2]  #609 (line in Coconut source)
                        _coconut_match_temp_51 = _coconut_match_args[3]  #609 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_51, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_51, _coconut.list) or _coconut.isinstance(_coconut_match_temp_51, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_51) == 4):  #609 (line in Coconut source)
                            _coconut_match_set_name_r = _coconut_match_temp_51[0]  #609 (line in Coconut source)
                            _coconut_match_set_name_g = _coconut_match_temp_51[1]  #609 (line in Coconut source)
                            _coconut_match_set_name_b = _coconut_match_temp_51[2]  #609 (line in Coconut source)
                            _coconut_match_set_name_a = _coconut_match_temp_51[3]  #609 (line in Coconut source)
                            if not _coconut_match_kwargs:  #609 (line in Coconut source)
                                _coconut_match_check_9 = True  #609 (line in Coconut source)
                if _coconut_match_check_9:  #609 (line in Coconut source)
                    top = _coconut_match_set_name_top  #609 (line in Coconut source)
                    r = _coconut_match_set_name_r  #609 (line in Coconut source)
                    g = _coconut_match_set_name_g  #609 (line in Coconut source)
                    b = _coconut_match_set_name_b  #609 (line in Coconut source)
                    a = _coconut_match_set_name_a  #609 (line in Coconut source)
                    if _coconut_match_check_9 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_51, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_51, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_51, _coconut.str_like_types)):  #609 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _moved:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #609 (line in Coconut source)

                    return [*_moved("RGB", "Y", top, [r, g, b]), a]  #609 (line in Coconut source)

            if not _coconut_match_check_9:  #610 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #610 (line in Coconut source)
                if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("to" not in _coconut_match_kwargs) and ("top" not in _coconut_match_kwargs):  #610 (line in Coconut source)
                    if _coconut_match_args[0] == "RGBA":  #610 (line in Coconut source)
                        _coconut_match_set_name_to = _coconut_match_args[1]  #610 (line in Coconut source)
                        _coconut_match_set_name_top = _coconut_match_args[2]  #610 (line in Coconut source)
                        _coconut_match_temp_52 = _coconut_match_args[3]  #610 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_52, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_52, _coconut.list) or _coconut.isinstance(_coconut_match_temp_52, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_52) == 4):  #610 (line in Coconut source)
                            _coconut_match_set_name_r = _coconut_match_temp_52[0]  #610 (line in Coconut source)
                            _coconut_match_set_name_g = _coconut_match_temp_52[1]  #610 (line in Coconut source)
                            _coconut_match_set_name_b = _coconut_match_temp_52[2]  #610 (line in Coconut source)
                            if not _coconut_match_kwargs:  #610 (line in Coconut source)
                                _coconut_match_check_9 = True  #610 (line in Coconut source)
                if _coconut_match_check_9:  #610 (line in Coconut source)
                    to = _coconut_match_set_name_to  #610 (line in Coconut source)
                    top = _coconut_match_set_name_top  #610 (line in Coconut source)
                    r = _coconut_match_set_name_r  #610 (line in Coconut source)
                    g = _coconut_match_set_name_g  #610 (line in Coconut source)
                    b = _coconut_match_set_name_b  #610 (line in Coconut source)
                    if _coconut_match_check_9 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_52, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_52, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_52, _coconut.str_like_types)):  #610 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _moved:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #610 (line in Coconut source)

                    try:  #610 (line in Coconut source)
                        _coconut_tre_check_0 = _moved is _coconut_recursive_func_0  #610 (line in Coconut source)
                    except _coconut.NameError:  #610 (line in Coconut source)
                        _coconut_tre_check_0 = False  #610 (line in Coconut source)
                    if _coconut_tre_check_0:  #610 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0("RGB", to, top, [r, g, b])  #610 (line in Coconut source)
                        continue  #610 (line in Coconut source)
                    else:  #610 (line in Coconut source)
                        return _coconut_tail_call_of(_moved)("RGB", to, top, [r, g, b])  #610 (line in Coconut source)


            if not _coconut_match_check_9:  #611 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #611 (line in Coconut source)
                if _coconut_match_args_len == 4:  #611 (line in Coconut source)
                    if (_coconut_match_args[0] == "YCbCr") and (_coconut_match_args[1] == "Y"):  #611 (line in Coconut source)
                        _coconut_match_temp_53 = _coconut_match_args[3]  #611 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_53, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_53, _coconut.list) or _coconut.isinstance(_coconut_match_temp_53, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_53) == 3):  #611 (line in Coconut source)
                            _coconut_match_set_name_y = _coconut_match_temp_53[0]  #611 (line in Coconut source)
                            if not _coconut_match_kwargs:  #611 (line in Coconut source)
                                _coconut_match_check_9 = True  #611 (line in Coconut source)
                if _coconut_match_check_9:  #611 (line in Coconut source)
                    y = _coconut_match_set_name_y  #611 (line in Coconut source)
                    if _coconut_match_check_9 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_53, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_53, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_53, _coconut.str_like_types)):  #611 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _moved:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #611 (line in Coconut source)

                    return [y,]  #611 (line in Coconut source)

            if not _coconut_match_check_9:  #612 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #612 (line in Coconut source)
                if _coconut_match_args_len == 4:  #612 (line in Coconut source)
                    if (_coconut_match_args[0] == "YCbCr") and (_coconut_match_args[1] == "RGB"):  #612 (line in Coconut source)
                        _coconut_match_temp_54 = _coconut_match_args[3]  #612 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_54, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_54, _coconut.list) or _coconut.isinstance(_coconut_match_temp_54, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_54) == 3):  #612 (line in Coconut source)
                            _coconut_match_set_name_y = _coconut_match_temp_54[0]  #612 (line in Coconut source)
                            _coconut_match_set_name_cb = _coconut_match_temp_54[1]  #612 (line in Coconut source)
                            _coconut_match_set_name_cr = _coconut_match_temp_54[2]  #612 (line in Coconut source)
                            if not _coconut_match_kwargs:  #612 (line in Coconut source)
                                _coconut_match_check_9 = True  #612 (line in Coconut source)
                if _coconut_match_check_9:  #612 (line in Coconut source)
                    y = _coconut_match_set_name_y  #612 (line in Coconut source)
                    cb = _coconut_match_set_name_cb  #612 (line in Coconut source)
                    cr = _coconut_match_set_name_cr  #612 (line in Coconut source)
                    if _coconut_match_check_9 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_54, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_54, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_54, _coconut.str_like_types)):  #612 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _moved:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #612 (line in Coconut source)

                    return [[_CLAMPED[l + _CR_TO_R[c]] for l, c in zip(y, cr)], [  #613 (line in Coconut source)
                            _CLAMPED[l + ((_CB_TO_G[c] + _CR_TO_G[d]) >> 16)]  #615 (line in Coconut source)
                            for l, c, d in zip(y, cb, cr)],  #616 (line in Coconut source)
                        [_CLAMPED[l + _CB_TO_B[c]] for l, c in zip(y, cb)]]  #618 (line in Coconut source)

            if not _coconut_match_check_9:  #620 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #620 (line in Coconut source)
                if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("top" not in _coconut_match_kwargs):  #620 (line in Coconut source)
                    if (_coconut_match_args[0] == "YCbCrK") and (_coconut_match_args[1] == "CMYK"):  #620 (line in Coconut source)
                        _coconut_match_set_name_top = _coconut_match_args[2]  #620 (line in Coconut source)
                        _coconut_match_temp_55 = _coconut_match_args[3]  #620 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_55, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_55, _coconut.list) or _coconut.isinstance(_coconut_match_temp_55, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_55) == 4):  #620 (line in Coconut source)
                            _coconut_match_set_name_y = _coconut_match_temp_55[0]  #620 (line in Coconut source)
                            _coconut_match_set_name_cb = _coconut_match_temp_55[1]  #620 (line in Coconut source)
                            _coconut_match_set_name_cr = _coconut_match_temp_55[2]  #620 (line in Coconut source)
                            _coconut_match_set_name_k = _coconut_match_temp_55[3]  #620 (line in Coconut source)
                            if not _coconut_match_kwargs:  #620 (line in Coconut source)
                                _coconut_match_check_9 = True  #620 (line in Coconut source)
                if _coconut_match_check_9:  #620 (line in Coconut source)
                    top = _coconut_match_set_name_top  #620 (line in Coconut source)
                    y = _coconut_match_set_name_y  #620 (line in Coconut source)
                    cb = _coconut_match_set_name_cb  #620 (line in Coconut source)
                    cr = _coconut_match_set_name_cr  #620 (line in Coconut source)
                    k = _coconut_match_set_name_k  #620 (line in Coconut source)
                    if _coconut_match_check_9 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_55, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_55, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_55, _coconut.str_like_types)):  #620 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _moved:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #620 (line in Coconut source)

                    return [*([top - x for x in plane]  #622 (line in Coconut source)
                            for plane in zip(*(_ycbcr_to_rgb_f(*px) for px in zip(y, cb, cr)))),  #623 (line in Coconut source)
                        k]  #625 (line in Coconut source)

            if not _coconut_match_check_9:  #627 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #627 (line in Coconut source)
                if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 1) != ("to" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("top" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("planes" in _coconut_match_kwargs)):  #627 (line in Coconut source)
                    if _coconut_match_args[0] == "YCbCrK":  #627 (line in Coconut source)
                        _coconut_match_temp_56 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("to")  #627 (line in Coconut source)
                        _coconut_match_temp_57 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("top")  #627 (line in Coconut source)
                        _coconut_match_temp_58 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("planes")  #627 (line in Coconut source)
                        _coconut_match_set_name_to = _coconut_match_temp_56  #627 (line in Coconut source)
                        _coconut_match_set_name_top = _coconut_match_temp_57  #627 (line in Coconut source)
                        _coconut_match_set_name_planes = _coconut_match_temp_58  #627 (line in Coconut source)
                        if not _coconut_match_kwargs:  #627 (line in Coconut source)
                            _coconut_match_check_9 = True  #627 (line in Coconut source)
                if _coconut_match_check_9:  #627 (line in Coconut source)
                    to = _coconut_match_set_name_to  #627 (line in Coconut source)
                    top = _coconut_match_set_name_top  #627 (line in Coconut source)
                    planes = _coconut_match_set_name_planes  #627 (line in Coconut source)

                    return _coconut_tail_call_of(_moved)(  #627 (line in Coconut source)
                        "CMYK", to, top, _moved("YCbCrK", "CMYK", top, planes))  #628 (line in Coconut source)

            if not _coconut_match_check_9:  #630 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #630 (line in Coconut source)
                if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("top" not in _coconut_match_kwargs):  #630 (line in Coconut source)
                    if (_coconut_match_args[0] == "CMYK") and (_coconut_match_args[1] == "RGB"):  #630 (line in Coconut source)
                        _coconut_match_set_name_top = _coconut_match_args[2]  #630 (line in Coconut source)
                        _coconut_match_temp_59 = _coconut_match_args[3]  #630 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_59, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_59, _coconut.list) or _coconut.isinstance(_coconut_match_temp_59, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_59) == 4):  #630 (line in Coconut source)
                            _coconut_match_set_name_c = _coconut_match_temp_59[0]  #630 (line in Coconut source)
                            _coconut_match_set_name_m = _coconut_match_temp_59[1]  #630 (line in Coconut source)
                            _coconut_match_set_name_y = _coconut_match_temp_59[2]  #630 (line in Coconut source)
                            _coconut_match_set_name_k = _coconut_match_temp_59[3]  #630 (line in Coconut source)
                            if not _coconut_match_kwargs:  #630 (line in Coconut source)
                                _coconut_match_check_9 = True  #630 (line in Coconut source)
                if _coconut_match_check_9:  #630 (line in Coconut source)
                    top = _coconut_match_set_name_top  #630 (line in Coconut source)
                    c = _coconut_match_set_name_c  #630 (line in Coconut source)
                    m = _coconut_match_set_name_m  #630 (line in Coconut source)
                    y = _coconut_match_set_name_y  #630 (line in Coconut source)
                    k = _coconut_match_set_name_k  #630 (line in Coconut source)
                    if _coconut_match_check_9 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_59, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_59, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_59, _coconut.str_like_types)):  #630 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _moved:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #630 (line in Coconut source)

                    return [[(top - x) * (top - dark) // top for x, dark in zip(plane, k)]  #631 (line in Coconut source)
                        for plane in (c, m, y)]  #632 (line in Coconut source)

            if not _coconut_match_check_9:  #634 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #634 (line in Coconut source)
                if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len <= 4) and ((_coconut_match_args_len > 0) != ("space" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("to" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("top" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("planes" in _coconut_match_kwargs)):  #634 (line in Coconut source)
                    _coconut_match_temp_60 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("space")  #634 (line in Coconut source)
                    _coconut_match_temp_61 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("to")  #634 (line in Coconut source)
                    _coconut_match_temp_62 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("top")  #634 (line in Coconut source)
                    _coconut_match_temp_63 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("planes")  #634 (line in Coconut source)
                    _coconut_match_set_name_space = _coconut_match_temp_60  #634 (line in Coconut source)
                    _coconut_match_set_name_to = _coconut_match_temp_61  #634 (line in Coconut source)
                    _coconut_match_set_name_top = _coconut_match_temp_62  #634 (line in Coconut source)
                    _coconut_match_set_name_planes = _coconut_match_temp_63  #634 (line in Coconut source)
                    if not _coconut_match_kwargs:  #634 (line in Coconut source)
                        _coconut_match_check_9 = True  #634 (line in Coconut source)
                if _coconut_match_check_9:  #634 (line in Coconut source)
                    space = _coconut_match_set_name_space  #634 (line in Coconut source)
                    to = _coconut_match_set_name_to  #634 (line in Coconut source)
                    top = _coconut_match_set_name_top  #634 (line in Coconut source)
                    planes = _coconut_match_set_name_planes  #634 (line in Coconut source)

                    return _coconut_tail_call_of(_moved)(  #634 (line in Coconut source)
                        "RGB", to, top, _moved(space, "RGB", top, planes))  #635 (line in Coconut source)



            if _coconut_match_check_9 is False:  #586 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def _moved:', _coconut_match_args, _coconut_match_kwargs)  #586 (line in Coconut source)
            return None  #586 (line in Coconut source)

    _coconut_recursive_func_0 = _moved  #586 (line in Coconut source)



def _planes_of(pxs: _coconut.typing.Iterable[T.Any]) -> _Planes:  #639 (line in Coconut source)
    return [*zip(*pxs),]  #639 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_planes_of)  #639 (line in Coconut source)


def _luma(top: int, r: T.Any, g: T.Any, b: T.Any) -> T.Any:  #642 (line in Coconut source)
    return 0.3 * r + 0.59 * g + 0.11 * b if top == 1 else (30 * r + 59 * g + 11 * b) // 100  #643 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_luma)  #642 (line in Coconut source)


def _rgb_to_cmyk(top: int, r: int, g: int, b: int) -> (_coconut.typing.Tuple[int, int, int, int]):  #646 (line in Coconut source)
    brightest = max(r, g, b)  #647 (line in Coconut source)
    if brightest == 0:  #648 (line in Coconut source)
        return (0, 0, 0, top)  #649 (line in Coconut source)
    c, m, y = (top * (brightest - x) // brightest for x in (r, g, b))  #650 (line in Coconut source)
    return (c, m, y, top - brightest)  #651 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_rgb_to_cmyk)  #646 (line in Coconut source)


def _fixed(x: float) -> int:  #654 (line in Coconut source)
    return int(x * 65536 + 0.5)  #654 (line in Coconut source)


# (in 16.16 fixed point, as libjpeg does)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_fixed)  #654 (line in Coconut source)


_HALF = 1 << 15  #658 (line in Coconut source)
_CR_TO_R = [(_fixed(1.402) * x + _HALF) >> 16 for x in range(-128, 128)]  #659 (line in Coconut source)
_CB_TO_B = [(_fixed(1.772) * x + _HALF) >> 16 for x in range(-128, 128)]  #660 (line in Coconut source)
_CR_TO_G = [-_fixed(0.71414) * x for x in range(-128, 128)]  #661 (line in Coconut source)
_CB_TO_G = [-_fixed(0.34414) * x + _HALF for x in range(-128, 128)]  #662 (line in Coconut source)
# (indexed from the end if negative)
_CLAMPED = bytes(range(256)) + bytes([255,] * 256) + bytes(256)  #664 (line in Coconut source)


def _rgb_to_ycbcr(r: int, g: int, b: int) -> (_coconut.typing.Tuple[int, int, int]):  #667 (line in Coconut source)
    return ((_fixed(0.299) * r + _fixed(0.587) * g + _fixed(0.114) * b + _HALF) >> 16,  #668 (line in Coconut source)
        (-_fixed(0.16874) * r - _fixed(0.33126) * g + _fixed(0.5) * b + _MIDDLE) >> 16,  #669 (line in Coconut source)
        (_fixed(0.5) * r - _fixed(0.41869) * g - _fixed(0.08131) * b + _MIDDLE) >> 16)  #670 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_rgb_to_ycbcr)  #667 (line in Coconut source)


_MIDDLE = (128 << 16) + _HALF - 1  #674 (line in Coconut source)


def _ycbcr_to_rgb_f(y: int, cb: int, cr: int) -> (_coconut.typing.Tuple[int, int, int]):  #677 (line in Coconut source)
    return (_clamped(y + 1.402 * cr - 179.456),  #678 (line in Coconut source)
        _clamped(y - 0.3441363 * cb - 0.71413636 * cr + 135.4589),  #679 (line in Coconut source)
        _clamped(y + 1.772 * cb - 226.816))  #680 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_ycbcr_to_rgb_f)  #677 (line in Coconut source)


def _clamped(x: float) -> int:  #684 (line in Coconut source)
    return round(max(0, min(255, x)))  #684 (line in Coconut source)


# High dynamic range:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_clamped)  #684 (line in Coconut source)


@_coconut_tco  #690 (line in Coconut source)
def gammaCorrection(gamma: float, img: Image[T.Any]) -> Image[T.Any]:  #690 (line in Coconut source)
    """
    gammaCorrection :: PixelF -> Image PixelRGBF -> Image PixelRGBF
    -- gamma should be from 0.5 to 3
    """  #694 (line in Coconut source)
    return _coconut_tail_call_of(_with_data)(img, (x**(1 / gamma) for x in img.imageData))  #695 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(gammaCorrection)  #690 (line in Coconut source)


@_coconut_tco  #698 (line in Coconut source)
def toneMapping(exposure: float, img: Image[T.Any]) -> Image[T.Any]:  #698 (line in Coconut source)
    """
    toneMapping :: PixelF -> Image PixelRGBF -> Image PixelRGBF
    -- makes the brightest pixel fit
    """  #702 (line in Coconut source)
    brightest = max(0, 0, *extractLumaPlane(img).imageData)  #703 (line in Coconut source)
    scale = exposure * (exposure / brightest + 1) / (exposure + 1)  #704 (line in Coconut source)
    return _coconut_tail_call_of(_with_data)(img, (x * scale for x in img.imageData))  #705 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toneMapping)  #698 (line in Coconut source)


def _with_data(img: Image[T.Any], components: _coconut.typing.Iterable[T.Any]) -> Image[T.Any]:  #708 (line in Coconut source)
    return Image(  #709 (line in Coconut source)
        img.imageWidth,  #710 (line in Coconut source)
        img.imageHeight,  #711 (line in Coconut source)
        _packed(_KINDS[img.pixelType][1], components),  #712 (line in Coconut source)
        img.pixelType)  #713 (line in Coconut source)


# Any type of image:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_data)  #708 (line in Coconut source)


@_coconut_tco  #720 (line in Coconut source)
def _each_pixel(func: _coconut.typing.Callable[[(_coconut.typing.Tuple[int, int]), T.Any], T.Any], img: Image[T.Any]) -> T.Any:  #720 (line in Coconut source)
    _coconut_where_places_0 = list(zip(_places(img.imageWidth, img.imageHeight), pixels(img)))  #722 (line in Coconut source)
    @_coconut_tco  #723 (line in Coconut source)
    @_coconut_match_params('1 _coconut_match_arg_0')  #723 (line in Coconut source)
    def _coconut_lambda_4(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #723 (line in Coconut source)
        _coconut_match_check_10 = False  #723 (line in Coconut source)
        if TYPE_CHECKING:  #723 (line in Coconut source)
            _coconut_match_set_name_place = _coconut_sentinel  #723 (line in Coconut source)
            _coconut_match_set_name_px = _coconut_sentinel  #723 (line in Coconut source)
            place = _coconut_sentinel  #723 (line in Coconut source)
            px = _coconut_sentinel  #723 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #723 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #723 (line in Coconut source)
        if _coconut_match_args_len == 1:  #723 (line in Coconut source)
            _coconut_match_temp_64 = _coconut_match_args[0]  #723 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_match_temp_64, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_64, _coconut.list) or _coconut.isinstance(_coconut_match_temp_64, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_64) == 2):  #723 (line in Coconut source)
                _coconut_match_set_name_place = _coconut_match_temp_64[0]  #723 (line in Coconut source)
                _coconut_match_set_name_px = _coconut_match_temp_64[1]  #723 (line in Coconut source)
                if not _coconut_match_kwargs:  #723 (line in Coconut source)
                    _coconut_match_check_10 = True  #723 (line in Coconut source)
        if _coconut_match_check_10:  #723 (line in Coconut source)
            place = _coconut_match_set_name_place  #723 (line in Coconut source)
            px = _coconut_match_set_name_px  #723 (line in Coconut source)
        if _coconut_match_check_10 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_64, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_64, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_64, _coconut.str_like_types)):  #723 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'at_place = def ((place, px)) => func(place, px)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #723 (line in Coconut source)
        if _coconut_match_check_10 is False:  #723 (line in Coconut source)
            raise _coconut_FunctionMatchError('at_place = def ((place, px)) => func(place, px)', _coconut_match_args, _coconut_match_kwargs)  #723 (line in Coconut source)
        return _coconut_tail_call_of(func)(place, px)  #723 (line in Coconut source)

    _coconut_where_at_place_0 = _coconut_lambda_4  #723 (line in Coconut source)


#: imagePixels :: (Pixel pxa, Pixel pxb) => Traversal (Image pxa) (Image pxb) pxa pxb
#: -- for Control.Lens
    return _coconut_tail_call_of(fmap)(_coconut_partial(imageFrom, img.imageWidth, img.imageHeight, like=img.pixelType), traverse(_coconut_where_at_place_0, _coconut_where_places_0))  #721 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_each_pixel)  #720 (line in Coconut source)


imagePixels: Traversal = _coconut_lambda_partial(plain, lambda k, img: _each_pixel(lambda _, px: k(px), img))  #728 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #728 (line in Coconut source)

#: imageIPixels :: (Pixel pxa, Pixel pxb) => IndexedTraversal (Int, Int) (Image pxa) (Image pxb) pxa pxb
#: -- with where each pixel is
imageIPixels: IndexedTraversal = _coconut_partial(withIndices, _each_pixel)  #732 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #732 (line in Coconut source)


_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #735 (line in Coconut source)

@_coconut_tco  #735 (line in Coconut source)
def dynamicMap(func: _coconut.typing.Callable[[Image[T.Any]], _coconut_typevar_B_0], img: Image[T.Any]) -> _coconut_typevar_B_0:  #735 (line in Coconut source)
    """
    dynamicMap :: (forall pixel. Pixel pixel => Image pixel -> a) -> DynamicImage -> a
    -- (which is only a call here)
    """  #739 (line in Coconut source)
    return _coconut_tail_call_of(func)(img)  #740 (line in Coconut source)


#: dynamicPixelMap :: (forall pixel. Pixel pixel => Image pixel -> Image pixel) -> DynamicImage -> DynamicImage
if not TYPE_CHECKING: _coconut_lazy_annotate_def(dynamicMap)  #735 (line in Coconut source)


dynamicPixelMap = dynamicMap  #744 (line in Coconut source)


# Palettes:


#: type Palette = Image PixelRGB8
#: -- whose height is 1
if TYPE_CHECKING:  #752 (line in Coconut source)
    Palette = _coconut.TypeAliasType("Palette", 'Image[PixelRGB8]')  # type: _coconut.typing.TypeAlias  #752 (line in Coconut source)
else:  #752 (line in Coconut source)
    Palette = _coconut_type_alias('Palette', 'Image[PixelRGB8]', _coconut.globals())  #752 (line in Coconut source)



class _coconut_union_PalettedImage(_coconut.union_base):  #755 (line in Coconut source)
    """
    data PalettedImage = TrueColorImage DynamicImage | PalettedRGB8 (Image Pixel8) (Palette' PixelRGB8) | …
    -- an image that may have a palette, which can have any type of pixel
    """  #759 (line in Coconut source)
    __slots__ = ()  #755 (line in Coconut source)
    if TYPE_CHECKING:  #755 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[TrueColorImage], _coconut.typing.Type[IndexedImage]], ...]]'  #755 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_PalettedImage]]'  #755 (line in Coconut source)
    else:  #755 (line in Coconut source)
        _coconut_union_variants = ('TrueColorImage', 'IndexedImage')  #755 (line in Coconut source)
_coconut.class_named(_coconut_py_str('PalettedImage'))(_coconut_union_PalettedImage)  #755 (line in Coconut source)
class TrueColorImage(_coconut_union_PalettedImage, _coconut.typing.NamedTuple("TrueColorImage", [("image", 'Image[T.Any]')]), _coconut.union_variant):  #760 (line in Coconut source)
    __slots__ = ()  #760 (line in Coconut source)
    _coconut_is_data = True  #760 (line in Coconut source)
    __match_args__ = ('image',)  #760 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #760 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #760 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #760 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #760 (line in Coconut source)
    def __eq__(self, other):  #760 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #760 (line in Coconut source)
    def __hash__(self):  #760 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #760 (line in Coconut source)
    if not TYPE_CHECKING:  #760 (line in Coconut source)
        image: Image[T.Any]  #760 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #760 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #760 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #760 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #760 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #760 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (image,) = _coconut.data_field_getters(1)  #760 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #760 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('image',))  #760 (line in Coconut source)
class IndexedImage(_coconut_union_PalettedImage, _coconut.typing.NamedTuple("IndexedImage", [("indices", 'Image[T.Any]'), ("palette", 'Image[T.Any]')]), _coconut.union_variant):  #761 (line in Coconut source)
    __slots__ = ()  #761 (line in Coconut source)
    _coconut_is_data = True  #761 (line in Coconut source)
    __match_args__ = ('indices', 'palette')  #761 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #761 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #761 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #761 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #761 (line in Coconut source)
    def __eq__(self, other):  #761 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #761 (line in Coconut source)
    def __hash__(self):  #761 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #761 (line in Coconut source)
    if not TYPE_CHECKING:  #761 (line in Coconut source)
        indices: Image[T.Any]  #761 (line in Coconut source)
        palette: Image[T.Any]  #761 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #761 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #761 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #761 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #761 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #761 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (indices, palette,) = _coconut.data_field_getters(2)  #761 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #761 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('indices', 'palette'))  #761 (line in Coconut source)


if TYPE_CHECKING:  #755 (line in Coconut source)
    PalettedImage = TrueColorImage | IndexedImage  #755 (line in Coconut source)
else:  #755 (line in Coconut source)
    _coconut_union_PalettedImage.__union_variants__ = (TrueColorImage, IndexedImage)  #755 (line in Coconut source)
    _coconut_union_PalettedImage.__union__ = _coconut_union_PalettedImage  #755 (line in Coconut source)
    PalettedImage = _coconut_union_PalettedImage  #755 (line in Coconut source)

if TYPE_CHECKING:  #764 (line in Coconut source)
    @_coconut_tco  #764 (line in Coconut source)
    def palettedToTrueColor(img: PalettedImage) -> DynamicImage:  #764 (line in Coconut source)
        """
    palettedToTrueColor :: PalettedImage -> DynamicImage
    """  #764 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #764 (line in Coconut source)
            if _coconut.isinstance(img, TrueColorImage) or _coconut.isinstance(img, IndexedImage):  #764 (line in Coconut source)
                pass  #764 (line in Coconut source)
            else:  #764 (line in Coconut source)
                _coconut.match_must_be_total(img)  #764 (line in Coconut source)
        if _coconut.isinstance(img, TrueColorImage):  #769 (line in Coconut source)
            _coconut_case_img_0 = img.image  #769 (line in Coconut source)
            return _coconut_case_img_0  #769 (line in Coconut source)
        if _coconut.isinstance(img, IndexedImage):  #770 (line in Coconut source)
            indices = img.indices  #770 (line in Coconut source)
            palette = img.palette  #770 (line in Coconut source)
            each = componentCount(palette.pixelType)  #771 (line in Coconut source)
            if palette.pixelType not in (Pixel8, PixelYA8, PixelRGB8, PixelRGBA8):  #772 (line in Coconut source)
                colors = list(pixels(palette))  #773 (line in Coconut source)
                chosen = [colors[i if i < len(colors) else 0] for i in indices.imageData]  #774 (line in Coconut source)
                return imageFrom(  #775 (line in Coconut source)
                    indices.imageWidth, indices.imageHeight, chosen, like=palette.pixelType)  #776 (line in Coconut source)
# (indices outside of the palette are its first color)
            tables = [  #779 (line in Coconut source)
                (plane + plane[:1] * 256)[:256]  #780 (line in Coconut source)
                for plane in (palette.imageData[i::each] for i in range(each))]  #781 (line in Coconut source)
            return Image(  #783 (line in Coconut source)
                indices.imageWidth,  #784 (line in Coconut source)
                indices.imageHeight,  #785 (line in Coconut source)
                interleaved((indices.imageData.translate(table) for table in tables)),  #786 (line in Coconut source)
                palette.pixelType)  #787 (line in Coconut source)


# Mutable images:


        raise _coconut.NotImplementedError  #764 (line in Coconut source)
else:  #764 (line in Coconut source)
    @_coconut_tco  #764 (line in Coconut source)
    @_coconut_match_params('1 img', {"img": 'PalettedImage', "return": 'DynamicImage'})  #767 (line in Coconut source)
    def palettedToTrueColor(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #764 (line in Coconut source)
        """
    palettedToTrueColor :: PalettedImage -> DynamicImage
    """  #764 (line in Coconut source)

        _coconut_match_check_11 = False  # type: _coconut.bool  #764 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #764 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #764 (line in Coconut source)
        if not _coconut_match_check_11:  #769 (line in Coconut source)
            if _coconut_match_args_len == 1:  #769 (line in Coconut source)
                _coconut_match_temp_65 = _coconut_match_args[0]  #769 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_65, TrueColorImage):  #769 (line in Coconut source)
                    _coconut_match_temp_66 = _coconut_match_temp_65 if _coconut_type(_coconut_match_temp_65) is TrueColorImage and _coconut.len(_coconut_match_temp_65) == 1 else _coconut_match_data_fields(_coconut_match_temp_65, TrueColorImage, 'TrueColorImage', 1)  #769 (line in Coconut source)
                    if _coconut_match_temp_66 is not None:  #769 (line in Coconut source)
                        _coconut_match_set_name_img = _coconut_match_temp_66[0]  #769 (line in Coconut source)
                        if not _coconut_match_kwargs:  #769 (line in Coconut source)
                            _coconut_match_check_11 = True  #769 (line in Coconut source)
            if _coconut_match_check_11:  #769 (line in Coconut source)
                img = _coconut_match_set_name_img  #769 (line in Coconut source)

                return img  #769 (line in Coconut source)

        if not _coconut_match_check_11:  #770 (line in Coconut source)
            if _coconut_match_args_len == 1:  #770 (line in Coconut source)
                _coconut_match_temp_67 = _coconut_match_args[0]  #770 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_67, IndexedImage):  #770 (line in Coconut source)
                    _coconut_match_temp_68 = _coconut_match_temp_67 if _coconut_type(_coconut_match_temp_67) is IndexedImage and _coconut.len(_coconut_match_temp_67) == 2 else _coconut_match_data_fields(_coconut_match_temp_67, IndexedImage, 'IndexedImage', 2)  #770 (line in Coconut source)
                    if _coconut_match_temp_68 is not None:  #770 (line in Coconut source)
                        _coconut_match_set_name_indices = _coconut_match_temp_68[0]  #770 (line in Coconut source)
                        _coconut_match_set_name_palette = _coconut_match_temp_68[1]  #770 (line in Coconut source)
                        if not _coconut_match_kwargs:  #770 (line in Coconut source)
                            _coconut_match_check_11 = True  #770 (line in Coconut source)
            if _coconut_match_check_11:  #770 (line in Coconut source)
                indices = _coconut_match_set_name_indices  #770 (line in Coconut source)
                palette = _coconut_match_set_name_palette  #770 (line in Coconut source)

                each = componentCount(palette.pixelType)  #771 (line in Coconut source)
                if palette.pixelType not in (Pixel8, PixelYA8, PixelRGB8, PixelRGBA8):  #772 (line in Coconut source)
                    colors = list(pixels(palette))  #773 (line in Coconut source)
                    chosen = [colors[i if i < len(colors) else 0] for i in indices.imageData]  #774 (line in Coconut source)
                    return _coconut_tail_call_of(imageFrom)(  #775 (line in Coconut source)
                        indices.imageWidth, indices.imageHeight, chosen, like=palette.pixelType)  #776 (line in Coconut source)

                tables = [  #779 (line in Coconut source)
                    (plane + plane[:1] * 256)[:256]  #780 (line in Coconut source)
                    for plane in (palette.imageData[i::each] for i in range(each))]  #781 (line in Coconut source)
                return Image(  #783 (line in Coconut source)
                    indices.imageWidth,  #784 (line in Coconut source)
                    indices.imageHeight,  #785 (line in Coconut source)
                    interleaved((indices.imageData.translate(table) for table in tables)),  #786 (line in Coconut source)
                    palette.pixelType)  #787 (line in Coconut source)






        if _coconut_match_check_11 is False:  #764 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def palettedToTrueColor:', _coconut_match_args, _coconut_match_kwargs)  #764 (line in Coconut source)




_coconut_typevar_P_5 = _coconut.typing.TypeVar("_coconut_typevar_P_5", infer_variance=True)  #794 (line in Coconut source)
class MutableImage(_coconut.typing.Generic[_coconut_typevar_P_5]):  #794 (line in Coconut source)
    """
    data MutableImage s a
    -- an image whose pixels can be written, in IO (or ST, which is the same)
    """  #798 (line in Coconut source)

    def __init__(  #800 (line in Coconut source)
        self,  #801 (line in Coconut source)
        mutableImageWidth: int,  #802 (line in Coconut source)
        mutableImageHeight: int,  #803 (line in Coconut source)
        mutableImageData: T.Any,  #804 (line in Coconut source)
        pixelType: T.Any  #805 (line in Coconut source)
        ) -> None:  #806 (line in Coconut source)
        self.mutableImageWidth = mutableImageWidth  # NOQA (mutable by design)  #807 (line in Coconut source)
        self.mutableImageHeight = mutableImageHeight  # NOQA (mutable by design)  #808 (line in Coconut source)
        self.mutableImageData = mutableImageData  # NOQA (mutable by design)  #809 (line in Coconut source)
        self.pixelType = pixelType  # NOQA (mutable by design)  #810 (line in Coconut source)


    def __repr__(self) -> str:  #812 (line in Coconut source)
        return "<MutableImage>"  #812 (line in Coconut source)


    @_coconut_tco  #814 (line in Coconut source)
    def _position(self, x: int, y: int) -> slice:  #814 (line in Coconut source)
        if not (0 <= x < self.mutableImageWidth and 0 <= y < self.mutableImageHeight):  #815 (line in Coconut source)
            raise IndexError(  #816 (line in Coconut source)
                f"{(x, y)} is outside of an image of {self.mutableImageWidth}x{self.mutableImageHeight}")  #817 (line in Coconut source)
        size = componentCount(self.pixelType)  #819 (line in Coconut source)
        start = (y * self.mutableImageWidth + x) * size  #820 (line in Coconut source)
        return _coconut_tail_call_of(slice)(start, start + size)  #821 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #821 (line in Coconut source)

@_coconut_tco  #824 (line in Coconut source)
def createMutableImage(width: int, height: int, px: T.Any) -> IO[MutableImage[T.Any]]:  #824 (line in Coconut source)
    """
    createMutableImage :: (Pixel px, PrimMonad m) => Int -> Int -> px -> m (MutableImage (PrimState m) px)
    -- filled with a pixel
    """  #828 (line in Coconut source)
    return _coconut_tail_call_of(thawImage)(imageFrom(width, height, [px,] * (width * height)))  #829 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(createMutableImage)  #824 (line in Coconut source)


_coconut_typevar_P_6 = _coconut.typing.TypeVar("_coconut_typevar_P_6", infer_variance=True)  #832 (line in Coconut source)

@_coconut_tco  #832 (line in Coconut source)
def newMutableImage(tp: T.Type[_coconut_typevar_P_6], width: int, height: int) -> IO[MutableImage[_coconut_typevar_P_6]]:  #832 (line in Coconut source)
    """
    newMutableImage :: (Pixel px, PrimMonad m) => Int -> Int -> m (MutableImage (PrimState m) px)
    -- of the type of pixel, black (and transparent)
    """  #836 (line in Coconut source)
    return _coconut_tail_call_of(createMutableImage)(width, height, tp(*[0,] * componentCount(tp)))  #837 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(newMutableImage)  #832 (line in Coconut source)


_coconut_typevar_P_7 = _coconut.typing.TypeVar("_coconut_typevar_P_7", infer_variance=True)  #840 (line in Coconut source)

@_coconut_tco  #840 (line in Coconut source)
def thawImage(img: Image[_coconut_typevar_P_7]) -> IO[MutableImage[_coconut_typevar_P_7]]:  #840 (line in Coconut source)
    """
    thawImage :: (Storable (PixelBaseComponent px), PrimMonad m) => Image px -> m (MutableImage (PrimState m) px)
    -- a copy that can be changed
    """  #844 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: MutableImage(  #845 (line in Coconut source)
        img.imageWidth,  #846 (line in Coconut source)
        img.imageHeight,  #847 (line in Coconut source)
        array(_KINDS[img.pixelType][1], img.imageData),  #848 (line in Coconut source)
        img.pixelType))  #849 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(thawImage)  #840 (line in Coconut source)


_coconut_typevar_P_8 = _coconut.typing.TypeVar("_coconut_typevar_P_8", infer_variance=True)  #853 (line in Coconut source)

@_coconut_tco  #853 (line in Coconut source)
def freezeImage(img: MutableImage[_coconut_typevar_P_8]) -> IO[Image[_coconut_typevar_P_8]]:  #853 (line in Coconut source)
    """
    freezeImage :: (Storable (PixelBaseComponent px), PrimMonad m) => MutableImage (PrimState m) px -> m (Image px)
    -- a copy that can't
    """  #857 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: Image(  #858 (line in Coconut source)
        img.mutableImageWidth,  #859 (line in Coconut source)
        img.mutableImageHeight,  #860 (line in Coconut source)
        _packed(_KINDS[img.pixelType][1], img.mutableImageData),  #861 (line in Coconut source)
        img.pixelType))  #862 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(freezeImage)  #853 (line in Coconut source)


unsafeThawImage = thawImage  #866 (line in Coconut source)
unsafeFreezeImage = freezeImage  #867 (line in Coconut source)


_coconut_typevar_P_9 = _coconut.typing.TypeVar("_coconut_typevar_P_9", infer_variance=True)  #870 (line in Coconut source)

@_coconut_tco  #870 (line in Coconut source)
def readPixel(img: MutableImage[_coconut_typevar_P_9], x: int, y: int) -> IO[_coconut_typevar_P_9]:  #870 (line in Coconut source)
    """
    readPixel :: (Pixel a, PrimMonad m) => MutableImage (PrimState m) a -> Int -> Int -> m a
    """  #873 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: img.pixelType(*img.mutableImageData[img._position(x, y)]))  #874 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(readPixel)  #870 (line in Coconut source)


_coconut_typevar_P_10 = _coconut.typing.TypeVar("_coconut_typevar_P_10", infer_variance=True)  #877 (line in Coconut source)

@_coconut_tco  #877 (line in Coconut source)
def writePixel(img: MutableImage[_coconut_typevar_P_10], x: int, y: int, px: _coconut_typevar_P_10) -> IO[Unit]:  #877 (line in Coconut source)
    """
    writePixel :: (Pixel a, PrimMonad m) => MutableImage (PrimState m) a -> Int -> Int -> a -> m ()
    """  #880 (line in Coconut source)

    def write() -> Unit:  #882 (line in Coconut source)
        data_ = img.mutableImageData  #883 (line in Coconut source)
        data_[img._position(x, y)] = array(data_.typecode, _components(px))  # NOQA (mutable by design)  #884 (line in Coconut source)
        return ()  #885 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(write, None, lambda: {"Unit": lambda: Unit})  #882 (line in Coconut source)


    return _coconut_tail_call_of(IO)(write)  #887 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(writePixel)  #877 (line in Coconut source)


def _components(px: T.Any) -> T.Any:  #890 (line in Coconut source)
    return px if (isinstance)(px, tuple) else (px,)  #890 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_components)  #890 (line in Coconut source)


_coconut_typevar_P_11 = _coconut.typing.TypeVar("_coconut_typevar_P_11", infer_variance=True)  #893 (line in Coconut source)

@_coconut_tco  #893 (line in Coconut source)
def fillImageWith(img: MutableImage[_coconut_typevar_P_11], px: _coconut_typevar_P_11) -> IO[Unit]:  #893 (line in Coconut source)
    """
    fillImageWith :: (Pixel px, PackeablePixel px, PrimMonad m) => MutableImage (PrimState m) px -> px -> m ()
    """  #896 (line in Coconut source)

    def fill() -> Unit:  #898 (line in Coconut source)
        data_ = img.mutableImageData  #899 (line in Coconut source)
        size = img.mutableImageWidth * img.mutableImageHeight  #900 (line in Coconut source)
        data_[:] = array(data_.typecode, _components(px)) * size  # NOQA (mutable by design)  #901 (line in Coconut source)
        return ()  #902 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(fill, None, lambda: {"Unit": lambda: Unit})  #898 (line in Coconut source)


    return _coconut_tail_call_of(IO)(fill)  #904 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fillImageWith)  #893 (line in Coconut source)


__all__ = [  #907 (line in Coconut source)
    "Pixel8",  #908 (line in Coconut source)
    "Pixel16",  #909 (line in Coconut source)
    "Pixel32",  #910 (line in Coconut source)
    "PixelF",  #911 (line in Coconut source)
    "PixelYA8",  #912 (line in Coconut source)
    "PixelYA16",  #913 (line in Coconut source)
    "PixelRGB8",  #914 (line in Coconut source)
    "PixelRGB16",  #915 (line in Coconut source)
    "PixelRGBF",  #916 (line in Coconut source)
    "PixelRGBA8",  #917 (line in Coconut source)
    "PixelRGBA16",  #918 (line in Coconut source)
    "PixelYCbCr8",  #919 (line in Coconut source)
    "PixelYCbCrK8",  #920 (line in Coconut source)
    "PixelCMYK8",  #921 (line in Coconut source)
    "PixelCMYK16",  #922 (line in Coconut source)
    "componentCount",  #923 (line in Coconut source)
    "Image",  #924 (line in Coconut source)
    "DynamicImage",  #925 (line in Coconut source)
    "pixels",  #926 (line in Coconut source)
    "imageFrom",  #927 (line in Coconut source)
    "pixelAt",  #928 (line in Coconut source)
    "generateImage",  #929 (line in Coconut source)
    "generateFoldImage",  #930 (line in Coconut source)
    "withImage",  #931 (line in Coconut source)
    "pixelMap",  #932 (line in Coconut source)
    "pixelMapXY",  #933 (line in Coconut source)
    "pixelFold",  #934 (line in Coconut source)
    "pixelFoldM",  #935 (line in Coconut source)
    "pixelFoldMap",  #936 (line in Coconut source)
    "zipPixelComponent3",  #937 (line in Coconut source)
    "pixelOpacity",  #938 (line in Coconut source)
    "mixWith",  #939 (line in Coconut source)
    "mixWithAlpha",  #940 (line in Coconut source)
    "colorMap",  #941 (line in Coconut source)
    "ColorPlane",  #942 (line in Coconut source)
    "PlaneRed",  #943 (line in Coconut source)
    "PlaneGreen",  #944 (line in Coconut source)
    "PlaneBlue",  #945 (line in Coconut source)
    "PlaneAlpha",  #946 (line in Coconut source)
    "PlaneLuma",  #947 (line in Coconut source)
    "PlaneCb",  #948 (line in Coconut source)
    "PlaneCr",  #949 (line in Coconut source)
    "PlaneCyan",  #950 (line in Coconut source)
    "PlaneMagenta",  #951 (line in Coconut source)
    "PlaneYellow",  #952 (line in Coconut source)
    "PlaneBlack",  #953 (line in Coconut source)
    "extractComponent",  #954 (line in Coconut source)
    "unsafeExtractComponent",  #955 (line in Coconut source)
    "convertImage",  #956 (line in Coconut source)
    "promoteImage",  #957 (line in Coconut source)
    "convertPixel",  #958 (line in Coconut source)
    "promotePixel",  #959 (line in Coconut source)
    "convertRGB8",  #960 (line in Coconut source)
    "convertRGB16",  #961 (line in Coconut source)
    "convertRGBA8",  #962 (line in Coconut source)
    "dropAlphaLayer",  #963 (line in Coconut source)
    "dropTransparency",  #964 (line in Coconut source)
    "getTransparency",  #965 (line in Coconut source)
    "extractLumaPlane",  #966 (line in Coconut source)
    "computeLuma",  #967 (line in Coconut source)
    "gammaCorrection",  #968 (line in Coconut source)
    "toneMapping",  #969 (line in Coconut source)
    "imagePixels",  #970 (line in Coconut source)
    "imageIPixels",  #971 (line in Coconut source)
    "dynamicMap",  #972 (line in Coconut source)
    "dynamicPixelMap",  #973 (line in Coconut source)
    "Palette",  #974 (line in Coconut source)
    "PalettedImage",  #975 (line in Coconut source)
    "TrueColorImage",  #976 (line in Coconut source)
    "IndexedImage",  #977 (line in Coconut source)
    "palettedToTrueColor",  #978 (line in Coconut source)
    "MutableImage",  #979 (line in Coconut source)
    "createMutableImage",  #980 (line in Coconut source)
    "newMutableImage",  #981 (line in Coconut source)
    "thawImage",  #982 (line in Coconut source)
    "freezeImage",  #983 (line in Coconut source)
    "unsafeThawImage",  #984 (line in Coconut source)
    "unsafeFreezeImage",  #985 (line in Coconut source)
    "readPixel",  #986 (line in Coconut source)
    "writePixel",  #987 (line in Coconut source)
    "fillImageWith"]  #988 (line in Coconut source)
