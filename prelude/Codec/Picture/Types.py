#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xd618dded

# Compiled with Coconut version 3.4.0-post_dev140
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
    _coconut_header_info = ('3.4.0-post_dev140', '39', True)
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
if TYPE_CHECKING:
    from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, count, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, starmap, reiterable, scan, groupsof, memoize, zip_longest, override, flatten, ident, call, safe_call, flip, const, lift, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, unfold, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, py_isinstance, py_issubclass, MatchError, CoconutWarning, MYPY, enumerate, filter, isinstance, issubclass, map, max, min, reversed, zip, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
else:
    from __coconut__ import *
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



if TYPE_CHECKING:  #18 (line in Coconut source)
    import typing as T  #18 (line in Coconut source)
else:  #18 (line in Coconut source)
    try:  #18 (line in Coconut source)
        T = _coconut.typing  #18 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #18 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #18 (line in Coconut source)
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


class PixelYA8(_coconut.NamedTuple("PixelYA8", [("y", 'int'), ("a", 'int')])):  #37 (line in Coconut source)
    """data PixelYA8 -- a luminance and an alpha"""  #38 (line in Coconut source)


    __slots__ = ()  #37 (line in Coconut source)
    _coconut_is_data = True  #37 (line in Coconut source)
    __match_args__ = ('y', 'a')  #37 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #37 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #37 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #37 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #37 (line in Coconut source)
    def __eq__(self, other):  #37 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #37 (line in Coconut source)
    def __hash__(self):  #37 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #37 (line in Coconut source)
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

class PixelYA16(_coconut.NamedTuple("PixelYA16", [("y", 'int'), ("a", 'int')])):  #41 (line in Coconut source)
    """data PixelYA16"""  #42 (line in Coconut source)


    __slots__ = ()  #41 (line in Coconut source)
    _coconut_is_data = True  #41 (line in Coconut source)
    __match_args__ = ('y', 'a')  #41 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #41 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #41 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #41 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #41 (line in Coconut source)
    def __eq__(self, other):  #41 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #41 (line in Coconut source)
    def __hash__(self):  #41 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #41 (line in Coconut source)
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

class PixelRGB8(_coconut.NamedTuple("PixelRGB8", [("r", 'int'), ("g", 'int'), ("b", 'int')])):  #45 (line in Coconut source)
    """data PixelRGB8"""  #46 (line in Coconut source)


    __slots__ = ()  #45 (line in Coconut source)
    _coconut_is_data = True  #45 (line in Coconut source)
    __match_args__ = ('r', 'g', 'b')  #45 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #45 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #45 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #45 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #45 (line in Coconut source)
    def __eq__(self, other):  #45 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #45 (line in Coconut source)
    def __hash__(self):  #45 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #45 (line in Coconut source)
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

class PixelRGB16(_coconut.NamedTuple("PixelRGB16", [("r", 'int'), ("g", 'int'), ("b", 'int')])):  #49 (line in Coconut source)
    """data PixelRGB16"""  #50 (line in Coconut source)


    __slots__ = ()  #49 (line in Coconut source)
    _coconut_is_data = True  #49 (line in Coconut source)
    __match_args__ = ('r', 'g', 'b')  #49 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #49 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #49 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #49 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #49 (line in Coconut source)
    def __eq__(self, other):  #49 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #49 (line in Coconut source)
    def __hash__(self):  #49 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #49 (line in Coconut source)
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

class PixelRGBF(_coconut.NamedTuple("PixelRGBF", [("r", 'float'), ("g", 'float'), ("b", 'float')])):  #53 (line in Coconut source)
    """data PixelRGBF -- high dynamic range: 1 is as bright as the others can be"""  #54 (line in Coconut source)


    __slots__ = ()  #53 (line in Coconut source)
    _coconut_is_data = True  #53 (line in Coconut source)
    __match_args__ = ('r', 'g', 'b')  #53 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #53 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #53 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #53 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #53 (line in Coconut source)
    def __eq__(self, other):  #53 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #53 (line in Coconut source)
    def __hash__(self):  #53 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #53 (line in Coconut source)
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

class PixelRGBA8(_coconut.NamedTuple("PixelRGBA8", [("r", 'int'), ("g", 'int'), ("b", 'int'), ("a", 'int')])):  #57 (line in Coconut source)
    """data PixelRGBA8 -- an alpha of 255 is opaque"""  #58 (line in Coconut source)


    __slots__ = ()  #57 (line in Coconut source)
    _coconut_is_data = True  #57 (line in Coconut source)
    __match_args__ = ('r', 'g', 'b', 'a')  #57 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #57 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #57 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #57 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #57 (line in Coconut source)
    def __eq__(self, other):  #57 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #57 (line in Coconut source)
    def __hash__(self):  #57 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #57 (line in Coconut source)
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

class PixelRGBA16(_coconut.NamedTuple("PixelRGBA16", [("r", 'int'), ("g", 'int'), ("b", 'int'), ("a", 'int')])):  #61 (line in Coconut source)
    """data PixelRGBA16"""  #62 (line in Coconut source)


    __slots__ = ()  #61 (line in Coconut source)
    _coconut_is_data = True  #61 (line in Coconut source)
    __match_args__ = ('r', 'g', 'b', 'a')  #61 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #61 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #61 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #61 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #61 (line in Coconut source)
    def __eq__(self, other):  #61 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #61 (line in Coconut source)
    def __hash__(self):  #61 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #61 (line in Coconut source)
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

class PixelYCbCr8(_coconut.NamedTuple("PixelYCbCr8", [("y", 'int'), ("cb", 'int'), ("cr", 'int')])):  #65 (line in Coconut source)
    """data PixelYCbCr8 -- what JPEGs have"""  #66 (line in Coconut source)


    __slots__ = ()  #65 (line in Coconut source)
    _coconut_is_data = True  #65 (line in Coconut source)
    __match_args__ = ('y', 'cb', 'cr')  #65 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #65 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #65 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #65 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #65 (line in Coconut source)
    def __eq__(self, other):  #65 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #65 (line in Coconut source)
    def __hash__(self):  #65 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #65 (line in Coconut source)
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

class PixelYCbCrK8(_coconut.NamedTuple("PixelYCbCrK8", [("y", 'int'), ("cb", 'int'), ("cr", 'int'), ("k", 'int')])):  #69 (line in Coconut source)
    """data PixelYCbCrK8"""  #70 (line in Coconut source)


    __slots__ = ()  #69 (line in Coconut source)
    _coconut_is_data = True  #69 (line in Coconut source)
    __match_args__ = ('y', 'cb', 'cr', 'k')  #69 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #69 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #69 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #69 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #69 (line in Coconut source)
    def __eq__(self, other):  #69 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #69 (line in Coconut source)
    def __hash__(self):  #69 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #69 (line in Coconut source)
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

class PixelCMYK8(_coconut.NamedTuple("PixelCMYK8", [("c", 'int'), ("m", 'int'), ("y", 'int'), ("k", 'int')])):  #73 (line in Coconut source)
    """data PixelCMYK8 -- for printing"""  #74 (line in Coconut source)


    __slots__ = ()  #73 (line in Coconut source)
    _coconut_is_data = True  #73 (line in Coconut source)
    __match_args__ = ('c', 'm', 'y', 'k')  #73 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #73 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #73 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #73 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #73 (line in Coconut source)
    def __eq__(self, other):  #73 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #73 (line in Coconut source)
    def __hash__(self):  #73 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #73 (line in Coconut source)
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

class PixelCMYK16(_coconut.NamedTuple("PixelCMYK16", [("c", 'int'), ("m", 'int'), ("y", 'int'), ("k", 'int')])):  #77 (line in Coconut source)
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
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #77 (line in Coconut source)
    def __hash__(self):  #77 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #77 (line in Coconut source)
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
_TYPES: T.Mapping[(_coconut.typing.Tuple[str, str]), T.Any] = frozendict(  #99 (line in Coconut source)
    {kind: tp for tp, kind in _KINDS.items()})  #100 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #99 (line in Coconut source)

_TOP: T.Mapping[str, int] = frozendict({"B": 255, "H": 65535, "I": 0xFFFFFFFF, "f": 1})  #103 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #103 (line in Coconut source)


if TYPE_CHECKING:  #106 (line in Coconut source)
    def _type_of_pixel(px: T.Any, like: T.Any) -> T.Any:  #106 (line in Coconut source)
        """like is the type of the pixels that it was made from, if there are some."""  #106 (line in Coconut source)

        _coconut_case_px_0 = px  #109 (line in Coconut source)
        if type(_coconut_case_px_0) in _KINDS:  #109 (line in Coconut source)
            return type(_coconut_case_px_0)  #109 (line in Coconut source)
        _coconut_case_item_0 = px  #110 (line in Coconut source)
        if _coconut.bool():  #110 (line in Coconut source)
            _coconut_case_px_1 = _coconut_sentinel  #110 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, int)  #110 (line in Coconut source)
            _coconut_case_like_0 = like  #110 (line in Coconut source)
            if _coconut_case_like_0 in (Pixel8, Pixel16, Pixel32):  #110 (line in Coconut source)
                return _coconut_case_like_0  #110 (line in Coconut source)
        if _coconut.isinstance(px, int):  #111 (line in Coconut source)
            _coconut_case_px_2 = _coconut_sentinel  #111 (line in Coconut source)
            return Pixel8  #111 (line in Coconut source)
        _coconut_case_px_3 = _coconut_sentinel  #112 (line in Coconut source)
        raise TypeError(f"not a pixel: {_coconut_case_px_3!r}")  #113 (line in Coconut source)


else:  #106 (line in Coconut source)
    @_coconut_match_params('0 px, like', {"px": 'T.Any', "like": 'T.Any', "return": 'T.Any'})  #106 (line in Coconut source)
    def _type_of_pixel(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #106 (line in Coconut source)
        """like is the type of the pixels that it was made from, if there are some."""  #106 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #106 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #106 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #106 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #106 (line in Coconut source)
        if not _coconut_match_check_0:  #109 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("px" not in _coconut_match_kwargs):  #109 (line in Coconut source)
                _coconut_match_set_name_px = _coconut_match_args[0]  #109 (line in Coconut source)
                if not _coconut_match_kwargs:  #109 (line in Coconut source)
                    _coconut_match_check_0 = True  #109 (line in Coconut source)
            if _coconut_match_check_0:  #109 (line in Coconut source)
                px = _coconut_match_set_name_px  #109 (line in Coconut source)
                if type(px) in _KINDS:  #109 (line in Coconut source)

                    return type(px)  #109 (line in Coconut source)
                else:  #109 (line in Coconut source)
                    _coconut_match_check_0 = False  #109 (line in Coconut source)

        if not _coconut_match_check_0:  #110 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #110 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("px" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("like" in _coconut_match_kwargs)):  #110 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("px")  #110 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("like")  #110 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_temp_0, int):  #110 (line in Coconut source)
                    _coconut_match_set_name_px = _coconut_match_temp_0  #110 (line in Coconut source)
                    _coconut_match_set_name_like = _coconut_match_temp_1  #110 (line in Coconut source)
                    if not _coconut_match_kwargs:  #110 (line in Coconut source)
                        _coconut_match_check_0 = True  #110 (line in Coconut source)
            if _coconut_match_check_0:  #110 (line in Coconut source)
                px = _coconut_match_set_name_px  #110 (line in Coconut source)
                like = _coconut_match_set_name_like  #110 (line in Coconut source)
                if like in (Pixel8, Pixel16, Pixel32):  #110 (line in Coconut source)

                    return like  #110 (line in Coconut source)
                else:  #110 (line in Coconut source)
                    _coconut_match_check_0 = False  #110 (line in Coconut source)

        if not _coconut_match_check_0:  #111 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #111 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("px" not in _coconut_match_kwargs):  #111 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_args[0], int):  #111 (line in Coconut source)
                    _coconut_match_set_name_px = _coconut_match_args[0]  #111 (line in Coconut source)
                    if not _coconut_match_kwargs:  #111 (line in Coconut source)
                        _coconut_match_check_0 = True  #111 (line in Coconut source)
            if _coconut_match_check_0:  #111 (line in Coconut source)
                px = _coconut_match_set_name_px  #111 (line in Coconut source)

                return Pixel8  #111 (line in Coconut source)

        if not _coconut_match_check_0:  #112 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #112 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("px" not in _coconut_match_kwargs):  #112 (line in Coconut source)
                _coconut_match_set_name_px = _coconut_match_args[0]  #112 (line in Coconut source)
                if not _coconut_match_kwargs:  #112 (line in Coconut source)
                    _coconut_match_check_0 = True  #112 (line in Coconut source)
            if _coconut_match_check_0:  #112 (line in Coconut source)
                px = _coconut_match_set_name_px  #112 (line in Coconut source)

                raise TypeError(f"not a pixel: {px!r}")  #113 (line in Coconut source)



        if _coconut_match_check_0 is False:  #106 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _type_of_pixel', _coconut_match_args, _coconut_match_kwargs)  #106 (line in Coconut source)




@_coconut_tco  #116 (line in Coconut source)
def _packed(code: str, components: _coconut.typing.Iterable[T.Any]) -> T.Any:  #116 (line in Coconut source)
    """Components, as they're kept in an image."""  #117 (line in Coconut source)
    if code == "B":  #118 (line in Coconut source)
        return bytes(components)  #118 (line in Coconut source)
    return _coconut_tail_call_of(array)(code, components)  #118 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_packed)  #116 (line in Coconut source)


def componentCount(px: T.Any) -> int:  #121 (line in Coconut source)
    """
    componentCount :: Pixel a => a -> Int
    -- of a pixel or a type of pixel
    """  #125 (line in Coconut source)
    return _COUNTS[_KINDS[px if px in _KINDS else _type_of_pixel(px, None)][0]]  #126 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(componentCount)  #121 (line in Coconut source)


_COUNTS: T.Mapping[str, int] = frozendict(  #129 (line in Coconut source)
    {"Y": 1, "YA": 2, "RGB": 3, "RGBA": 4, "YCbCr": 3, "YCbCrK": 4, "CMYK": 4})  #130 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #129 (line in Coconut source)


_coconut_typevar_P_0 = _coconut.typing.TypeVar("_coconut_typevar_P_0", infer_variance=True)  #134 (line in Coconut source)
if TYPE_CHECKING:  #134 (line in Coconut source)
    class _coconut_data_fields_Image(_coconut.typing.Tuple['int', 'int', 'T.Any', 'T.Any'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_P_0]):  #134 (line in Coconut source)
        __match_args__ = ('imageWidth', 'imageHeight', 'imageData', 'pixelType')  #134 (line in Coconut source)
        def __new__(cls,  #134 (line in Coconut source)
            imageWidth: 'int',  #135 (line in Coconut source)
            imageHeight: 'int',  #136 (line in Coconut source)
            imageData: 'T.Any',  #137 (line in Coconut source)
            pixelType: 'T.Any') -> 'Image[_coconut.typing.Any]':  #138 (line in Coconut source)
            raise _coconut.NotImplementedError()  #134 (line in Coconut source)
        @_coconut.property  #134 (line in Coconut source)
        def imageWidth(self) -> 'int':  #134 (line in Coconut source)
            raise _coconut.NotImplementedError()  #134 (line in Coconut source)
        @_coconut.property  #134 (line in Coconut source)
        def imageHeight(self) -> 'int':  #134 (line in Coconut source)
            raise _coconut.NotImplementedError()  #134 (line in Coconut source)
        @_coconut.property  #134 (line in Coconut source)
        def imageData(self) -> 'T.Any':  #134 (line in Coconut source)
            raise _coconut.NotImplementedError()  #134 (line in Coconut source)
        @_coconut.property  #134 (line in Coconut source)
        def pixelType(self) -> 'T.Any':  #134 (line in Coconut source)
            raise _coconut.NotImplementedError()  #134 (line in Coconut source)
else:  #134 (line in Coconut source)
    class _coconut_data_fields_Image(_coconut.NamedTuple("Image", [("imageWidth", 'int'), ("imageHeight", 'int'), ("imageData", 'T.Any'), ("pixelType", 'T.Any')]), _coconut.typing.Generic[_coconut_typevar_P_0]):  #134 (line in Coconut source)
        __slots__ = ()  #134 (line in Coconut source)
class Image(_coconut_data_fields_Image[_coconut_typevar_P_0], _coconut.typing.Generic[_coconut_typevar_P_0]):  #134 (line in Coconut source)
    """
    data Image a = Image {imageWidth, imageHeight :: Int, imageData :: Vector (PixelBaseComponent a)}
    -- imageData has the components of the pixels, row by row from the top:
    --  bytes if they're 8 bits, and an array (which isn't to be changed)
    --  otherwise. A Functor, Foldable, and Traversable over its pixels
    """  #145 (line in Coconut source)

    __slots__ = ()  #134 (line in Coconut source)
    _coconut_is_data = True  #134 (line in Coconut source)
    __match_args__ = ('imageWidth', 'imageHeight', 'imageData', 'pixelType')  #134 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #134 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #134 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #134 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #134 (line in Coconut source)
    def __eq__(self, other):  #134 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #134 (line in Coconut source)
    def __hash__(self):  #134 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #134 (line in Coconut source)
    if not TYPE_CHECKING:  #134 (line in Coconut source)
        imageWidth: int  #134 (line in Coconut source)
        imageHeight: int  #134 (line in Coconut source)
        imageData: T.Any  #134 (line in Coconut source)
        pixelType: T.Any  #134 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #134 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #134 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #134 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #134 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (imageWidth, imageHeight, imageData, pixelType,) = _coconut.data_field_getters(4)  #134 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #134 (line in Coconut source)
    if not TYPE_CHECKING:  #134 (line in Coconut source)
        def __new__(cls,  #134 (line in Coconut source)
            imageWidth: int,  #135 (line in Coconut source)
            imageHeight: int,  #136 (line in Coconut source)
            imageData: T.Any,  #137 (line in Coconut source)
            pixelType: T.Any=Pixel8) -> 'Image[_coconut.typing.Any]':  #138 (line in Coconut source)
            return _coconut.tuple.__new__(cls, (imageWidth, imageHeight, imageData, pixelType))  #134 (line in Coconut source)
    if not TYPE_CHECKING:  #134 (line in Coconut source)
        _coconut_data_defaults = {3: __new__.__defaults__[0]}  #134 (line in Coconut source)
        _field_defaults = {"pixelType": __new__.__defaults__[0]}  #134 (line in Coconut source)

    def __new__(  #147 (line in Coconut source)
        cls,  #148 (line in Coconut source)
        imageWidth: int,  #149 (line in Coconut source)
        imageHeight: int,  #150 (line in Coconut source)
        imageData: T.Any,  #151 (line in Coconut source)
        pixelType: T.Any=Pixel8  #152 (line in Coconut source)
        ) -> Image[_coconut_typevar_P_0]:  #153 (line in Coconut source)
        expected = imageWidth * imageHeight * componentCount(pixelType)  #154 (line in Coconut source)
        if len(imageData) != expected:  #155 (line in Coconut source)
            raise ValueError(  #156 (line in Coconut source)
                f"an image of {imageWidth}x{imageHeight} {pixelType.__name__}s has {expected} components, not {len(imageData)}")  #157 (line in Coconut source)
        return makedata(cls, imageWidth, imageHeight, imageData, pixelType)  #159 (line in Coconut source)


    def __repr__(self) -> str:  #161 (line in Coconut source)
        return (f"<Image of {self.imageWidth}x{self.imageHeight} {self.pixelType.__name__}s>")  #162 (line in Coconut source)


    @_coconut_tco  #165 (line in Coconut source)
    def __fmap__(self, func: _coconut.typing.Callable[[T.Any], T.Any]) -> Image[T.Any]:  #165 (line in Coconut source)
        return _coconut_tail_call_of(pixelMap)(func, self)  #165 (line in Coconut source)


    def __toList__(self) -> T.List[_coconut_typevar_P_0]:  #167 (line in Coconut source)
        return list(pixels(self))  #167 (line in Coconut source)


    @_coconut_tco  #169 (line in Coconut source)
    def __traverse__(self, func: _coconut.typing.Callable[[T.Any], T.Any]) -> T.Any:  #169 (line in Coconut source)
        return _coconut_tail_call_of(fmap)(_coconut_partial(  #170 (line in Coconut source)
            imageFrom, self.imageWidth, self.imageHeight, like=self.pixelType),  #171 (line in Coconut source)
            traverse(func, list(pixels(self))))  #172 (line in Coconut source)


    @_coconut_tco  #175 (line in Coconut source)
    def __itraverse__(self, func: _coconut.typing.Callable[[T.Any, T.Any], T.Any]) -> T.Any:  #175 (line in Coconut source)
        if TYPE_CHECKING:  #176 (line in Coconut source)
            _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([(func(place, px)) for [place, px] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #179 (line in Coconut source)
        else:  #176 (line in Coconut source)
            @_coconut_tco  #176 (line in Coconut source)
            @_coconut_match_params('1 _coconut_match_arg_0')  #176 (line in Coconut source)
            def _coconut_lambda_0(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #176 (line in Coconut source)
                if TYPE_CHECKING:  #176 (line in Coconut source)
                    _coconut_match_set_name_place = _coconut_sentinel  #176 (line in Coconut source)
                    _coconut_match_set_name_px = _coconut_sentinel  #176 (line in Coconut source)
                    place = _coconut_sentinel  #176 (line in Coconut source)
                    px = _coconut_sentinel  #176 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #176 (line in Coconut source)
                if not TYPE_CHECKING and (_coconut_match_first_arg is not _coconut_sentinel):  #176 (line in Coconut source)
                    _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #176 (line in Coconut source)
                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #176 (line in Coconut source)
                if not (_coconut_match_args_len == 1):  #176 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((place, px))', _coconut_match_args, _coconut_match_kwargs)  #176 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0]  #176 (line in Coconut source)
                if not (((_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list) or _coconut.isinstance(_coconut_match_temp_2, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_2, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_2) == 2)):  #176 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((place, px))', _coconut_match_args, _coconut_match_kwargs)  #176 (line in Coconut source)
                _coconut_match_set_name_place = _coconut_match_temp_2[0]  #176 (line in Coconut source)
                _coconut_match_set_name_px = _coconut_match_temp_2[1]  #176 (line in Coconut source)
                if _coconut_match_kwargs:  #176 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((place, px))', _coconut_match_args, _coconut_match_kwargs)  #176 (line in Coconut source)
                place = _coconut_match_set_name_place  #176 (line in Coconut source)
                px = _coconut_match_set_name_px  #176 (line in Coconut source)
                if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_2, _coconut.str_like_types)):  #176 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((place, px))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #176 (line in Coconut source)
                return _coconut_tail_call_of(func)(place, px)  #179 (line in Coconut source)

        return _coconut_tail_call_of(fmap)(_coconut_partial(  #176 (line in Coconut source)
            imageFrom, self.imageWidth, self.imageHeight, like=self.pixelType),  #177 (line in Coconut source)
            traverse(  #178 (line in Coconut source)
                (((lambda _coconut_lambda_arg_0: ([(func(place, px)) for [place, px] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0)),  #179 (line in Coconut source)
                list(zip(_places(self.imageWidth, self.imageHeight), pixels(self)))))  #180 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('imageWidth', 'imageHeight', 'imageData', 'pixelType'))  #176 (line in Coconut source)

if TYPE_CHECKING:  #185 (line in Coconut source)
    DynamicImage = _coconut.TypeAliasType("DynamicImage", 'Image[T.Any]')  # type: _coconut.typing.TypeAlias  #185 (line in Coconut source)
else:  #185 (line in Coconut source)
    DynamicImage = _coconut_type_alias('DynamicImage', 'Image[T.Any]', _coconut.globals())  #185 (line in Coconut source)



def _places(width: int, height: int) -> _coconut.typing.Iterable[(_coconut.typing.Tuple[int, int])]:  #188 (line in Coconut source)
    return ((x, y) for y in range(height) for x in range(width))  #189 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_places)  #188 (line in Coconut source)


_coconut_typevar_P_1 = _coconut.typing.TypeVar("_coconut_typevar_P_1", infer_variance=True)  #193 (line in Coconut source)

def pixels(img: Image[_coconut_typevar_P_1]) -> _coconut.typing.Iterable[_coconut_typevar_P_1]:  #193 (line in Coconut source)
    """
    -- the pixels of an image, row by row
    """  #196 (line in Coconut source)
    size = componentCount(img.pixelType)  #197 (line in Coconut source)
    components = iter(img.imageData)  #198 (line in Coconut source)
    return (  #199 (line in Coconut source)
        img.imageData if img.pixelType is PixelF  #200 (line in Coconut source)
        else map(img.pixelType, img.imageData) if size == 1  #201 (line in Coconut source)
        else starmap(img.pixelType, zip(*[components,] * size)))  #202 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pixels)  #193 (line in Coconut source)


def imageFrom(  #206 (line in Coconut source)
    width: int,  #207 (line in Coconut source)
    height: int,  #208 (line in Coconut source)
    pxs: _coconut.typing.Iterable[T.Any],  #209 (line in Coconut source)
    like: T.Any=Pixel8  #210 (line in Coconut source)
    ) -> Image[T.Any]:  #211 (line in Coconut source)
    """
    -- an image of these pixels. like is the type that ints are pixels of
    """  #214 (line in Coconut source)
    all_ = list(pxs)  #215 (line in Coconut source)
    tp = _type_of_pixel(all_[0], like) if all_ else like  #216 (line in Coconut source)
    code = _KINDS[tp][1]  #217 (line in Coconut source)
    return Image(  #218 (line in Coconut source)
        width,  #219 (line in Coconut source)
        height,  #220 (line in Coconut source)
        _packed(code, all_ if componentCount(tp) == 1 else (flatten)(all_)),  #221 (line in Coconut source)
        tp)  #222 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(imageFrom)  #206 (line in Coconut source)


_coconut_typevar_P_2 = _coconut.typing.TypeVar("_coconut_typevar_P_2", infer_variance=True)  #226 (line in Coconut source)

@_coconut_tco  #229 (line in Coconut source)
def pixelAt(img: Image[_coconut_typevar_P_2], x: int, y: int) -> _coconut_typevar_P_2:  #226 (line in Coconut source)
    """
    pixelAt :: Pixel a => Image a -> Int -> Int -> a
    """  #229 (line in Coconut source)
    if not (0 <= x < img.imageWidth and 0 <= y < img.imageHeight):  #230 (line in Coconut source)
        raise IndexError(  #231 (line in Coconut source)
            f"pixelAt: {(x, y)} is outside of an image of {img.imageWidth}x{img.imageHeight}")  #232 (line in Coconut source)
    size = componentCount(img.pixelType)  #234 (line in Coconut source)
    start = (y * img.imageWidth + x) * size  #235 (line in Coconut source)
    return _coconut_tail_call_of(img.pixelType)(*img.imageData[start:start + size])  #236 (line in Coconut source)


# Making images:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pixelAt)  #226 (line in Coconut source)


@_coconut_tco  #242 (line in Coconut source)
def generateImage(func: _coconut.typing.Callable[[int, int], T.Any], width: int, height: int) -> Image[T.Any]:  #242 (line in Coconut source)
    """
    generateImage :: Pixel px => (Int -> Int -> px) -> Int -> Int -> Image px
    -- from a function of x and y
    """  #246 (line in Coconut source)
    return _coconut_tail_call_of(imageFrom)(width, height, starmap(func, _places(width, height)))  #247 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(generateImage)  #242 (line in Coconut source)


def generateFoldImage(  #250 (line in Coconut source)
    func: _coconut.typing.Callable[[T.Any, int, int], (_coconut.typing.Tuple[T.Any, T.Any])],  #251 (line in Coconut source)
    start: T.Any,  #252 (line in Coconut source)
    width: int,  #253 (line in Coconut source)
    height: int) -> (  #254 (line in Coconut source)
    _coconut.typing.Tuple[T.Any, Image[T.Any]]):  #255 (line in Coconut source)
    """
    generateFoldImage :: Pixel a => (acc -> Int -> Int -> (acc, a)) -> acc -> Int -> Int -> (acc, Image a)
    """  #258 (line in Coconut source)
    results = (  #259 (line in Coconut source)
        (list)(  #262 (line in Coconut source)
        (scan)(lambda state, place: func(state[0], *place),  #261 (line in Coconut source)
        _places(width, height)  #260 (line in Coconut source)
        , (start, None))))  #261 (line in Coconut source)
    return (results[-1][0], imageFrom(width, height, map(_coconut.operator.itemgetter((1)), results[1:])))  #264 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(generateFoldImage)  #250 (line in Coconut source)


@_coconut_tco  #267 (line in Coconut source)
def withImage(width: int, height: int, func: _coconut.typing.Callable[[int, int], T.Any]) -> T.Any:  #267 (line in Coconut source)
    """
    withImage :: (Pixel pixel, PrimMonad m) => Int -> Int -> (Int -> Int -> m pixel) -> m (Image pixel)
    -- generateImage, in a monad
    """  #271 (line in Coconut source)
    if TYPE_CHECKING:  #272 (line in Coconut source)
        _coconut_lambda_1 = (lambda _coconut_lambda_arg_0: ([(func(x, y)) for [x, y] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #274 (line in Coconut source)
    else:  #272 (line in Coconut source)
        @_coconut_tco  #272 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #272 (line in Coconut source)
        def _coconut_lambda_1(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #272 (line in Coconut source)
            if TYPE_CHECKING:  #272 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #272 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_sentinel  #272 (line in Coconut source)
                x = _coconut_sentinel  #272 (line in Coconut source)
                y = _coconut_sentinel  #272 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #274 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #272 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #272 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((x, y))', _coconut_match_args, _coconut_match_kwargs)  #272 (line in Coconut source)
            _coconut_match_temp_3 = _coconut_match_args[0]  #272 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_3, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_3, _coconut.list) or _coconut.isinstance(_coconut_match_temp_3, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_3, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_3) == 2)):  #272 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((x, y))', _coconut_match_args, _coconut_match_kwargs)  #272 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_match_temp_3[0]  #272 (line in Coconut source)
            _coconut_match_set_name_y = _coconut_match_temp_3[1]  #272 (line in Coconut source)
            if _coconut_match_kwargs:  #272 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((x, y))', _coconut_match_args, _coconut_match_kwargs)  #272 (line in Coconut source)
            x = _coconut_match_set_name_x  #272 (line in Coconut source)
            y = _coconut_match_set_name_y  #272 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_3, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_3, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_3, _coconut.str_like_types)):  #272 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((x, y))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #272 (line in Coconut source)
            return _coconut_tail_call_of(func)(x, y)  #274 (line in Coconut source)

    return _coconut_tail_call_of(fmap)(_coconut_partial(  #272 (line in Coconut source)
        imageFrom, width, height),  #273 (line in Coconut source)
        traverse((((lambda _coconut_lambda_arg_0: ([(func(x, y)) for [x, y] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_1)), list(_places(width, height))))  #274 (line in Coconut source)


# Going over the pixels:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withImage)  #267 (line in Coconut source)


@_coconut_tco  #281 (line in Coconut source)
def pixelMap(func: _coconut.typing.Callable[[T.Any], T.Any], img: Image[T.Any]) -> Image[T.Any]:  #281 (line in Coconut source)
    """
    pixelMap :: (Pixel a, Pixel b) => (a -> b) -> Image a -> Image b
    """  #284 (line in Coconut source)
    return _coconut_tail_call_of(imageFrom)(  #285 (line in Coconut source)
        img.imageWidth, img.imageHeight, map(func, pixels(img)), like=img.pixelType)  #286 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pixelMap)  #281 (line in Coconut source)


@_coconut_tco  #290 (line in Coconut source)
def pixelMapXY(func: _coconut.typing.Callable[[int, int, T.Any], T.Any], img: Image[T.Any]) -> Image[T.Any]:  #290 (line in Coconut source)
    """
    pixelMapXY :: (Pixel a, Pixel b) => (Int -> Int -> a -> b) -> Image a -> Image b
    """  #293 (line in Coconut source)
    return _coconut_tail_call_of(imageFrom)(  #294 (line in Coconut source)
        img.imageWidth,  #295 (line in Coconut source)
        img.imageHeight, (  #296 (line in Coconut source)
            func(x, y, px)  #298 (line in Coconut source)
            for (x, y), px in zip(_places(img.imageWidth, img.imageHeight), pixels(img))),  #299 (line in Coconut source)
        like=img.pixelType)  #301 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pixelMapXY)  #290 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #305 (line in Coconut source)

def pixelFold(func: _coconut.typing.Callable[[_coconut_typevar_A_0, int, int, T.Any], _coconut_typevar_A_0], start: _coconut_typevar_A_0, img: Image[T.Any]) -> _coconut_typevar_A_0:  #305 (line in Coconut source)
    """
    pixelFold :: Pixel pixel => (acc -> Int -> Int -> pixel -> acc) -> acc -> Image pixel -> acc
    """  #308 (line in Coconut source)
    if TYPE_CHECKING:  #309 (line in Coconut source)
        _coconut_lambda_2 = (lambda acc, _coconut_lambda_arg_1: ([(func(acc, x, y, px)) for [_coconut_lambda_arg_1_0, px] in ((_coconut_lambda_arg_1,) if _coconut.isinstance(_coconut_lambda_arg_1, _coconut.abc.Iterable) else ()) for [x, y] in ((_coconut_lambda_arg_1_0,) if _coconut.isinstance(_coconut_lambda_arg_1_0, _coconut.abc.Iterable) else ())][0]))  #310 (line in Coconut source)
    else:  #309 (line in Coconut source)
        @_coconut_tco  #309 (line in Coconut source)
        @_coconut_match_params('2 acc, _coconut_match_arg_1')  #309 (line in Coconut source)
        def _coconut_lambda_2(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #309 (line in Coconut source)
            if TYPE_CHECKING:  #309 (line in Coconut source)
                _coconut_match_set_name_acc = _coconut_sentinel  #309 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #309 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_sentinel  #309 (line in Coconut source)
                _coconut_match_set_name_px = _coconut_sentinel  #309 (line in Coconut source)
                acc = _coconut_sentinel  #309 (line in Coconut source)
                x = _coconut_sentinel  #309 (line in Coconut source)
                y = _coconut_sentinel  #309 (line in Coconut source)
                px = _coconut_sentinel  #309 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #309 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #309 (line in Coconut source)
            if not (_coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("acc" not in _coconut_match_kwargs)):  #309 (line in Coconut source)
                raise _coconut_FunctionMatchError('def (acc, ((x, y), px))', _coconut_match_args, _coconut_match_kwargs)  #309 (line in Coconut source)
            _coconut_match_set_name_acc = _coconut_match_args[0]  #309 (line in Coconut source)
            _coconut_match_temp_4 = _coconut_match_args[1]  #309 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_4, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_4, _coconut.list) or _coconut.isinstance(_coconut_match_temp_4, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_4, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_4) == 2)):  #309 (line in Coconut source)
                raise _coconut_FunctionMatchError('def (acc, ((x, y), px))', _coconut_match_args, _coconut_match_kwargs)  #309 (line in Coconut source)
            _coconut_match_temp_5 = _coconut_match_temp_4[0]  #309 (line in Coconut source)
            _coconut_match_set_name_px = _coconut_match_temp_4[1]  #309 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_5, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_5, _coconut.list) or _coconut.isinstance(_coconut_match_temp_5, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_5, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_5) == 2)):  #309 (line in Coconut source)
                raise _coconut_FunctionMatchError('def (acc, ((x, y), px))', _coconut_match_args, _coconut_match_kwargs)  #309 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_match_temp_5[0]  #309 (line in Coconut source)
            _coconut_match_set_name_y = _coconut_match_temp_5[1]  #309 (line in Coconut source)
            if _coconut_match_kwargs:  #309 (line in Coconut source)
                raise _coconut_FunctionMatchError('def (acc, ((x, y), px))', _coconut_match_args, _coconut_match_kwargs)  #309 (line in Coconut source)
            acc = _coconut_match_set_name_acc  #309 (line in Coconut source)
            x = _coconut_match_set_name_x  #309 (line in Coconut source)
            y = _coconut_match_set_name_y  #309 (line in Coconut source)
            px = _coconut_match_set_name_px  #309 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_4, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_4, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_4, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_5, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_5, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_5, _coconut.str_like_types)):  #309 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def (acc, ((x, y), px))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #309 (line in Coconut source)
            return _coconut_tail_call_of(func)(acc, x, y, px)  #310 (line in Coconut source)

    return reduce(  #309 (line in Coconut source)
        (((lambda acc, _coconut_lambda_arg_1: ([(func(acc, x, y, px)) for [_coconut_lambda_arg_1_0, px] in ((_coconut_lambda_arg_1,) if _coconut.isinstance(_coconut_lambda_arg_1, _coconut.abc.Iterable) else ()) for [x, y] in ((_coconut_lambda_arg_1_0,) if _coconut.isinstance(_coconut_lambda_arg_1_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_2)),  #310 (line in Coconut source)
        zip(_places(img.imageWidth, img.imageHeight), pixels(img)),  #311 (line in Coconut source)
        start)  #312 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pixelFold)  #305 (line in Coconut source)


@_coconut_tco  #316 (line in Coconut source)
def pixelFoldM(  #316 (line in Coconut source)
    func: _coconut.typing.Callable[[T.Any, int, int, T.Any], T.Any],  #317 (line in Coconut source)
    start: T.Any,  #318 (line in Coconut source)
    img: Image[T.Any]  #319 (line in Coconut source)
    ) -> T.Any:  #320 (line in Coconut source)
    """
    pixelFoldM :: (Pixel pixel, Monad m) => (acc -> Int -> Int -> pixel -> m acc) -> acc -> Image pixel -> m acc
    """  #323 (line in Coconut source)
    if TYPE_CHECKING:  #324 (line in Coconut source)
        _coconut_lambda_3 = (lambda acc, _coconut_lambda_arg_1: ([(func(acc, x, y, px)) for [_coconut_lambda_arg_1_0, px] in ((_coconut_lambda_arg_1,) if _coconut.isinstance(_coconut_lambda_arg_1, _coconut.abc.Iterable) else ()) for [x, y] in ((_coconut_lambda_arg_1_0,) if _coconut.isinstance(_coconut_lambda_arg_1_0, _coconut.abc.Iterable) else ())][0]))  #325 (line in Coconut source)
    else:  #324 (line in Coconut source)
        @_coconut_tco  #324 (line in Coconut source)
        @_coconut_match_params('2 acc, _coconut_match_arg_1')  #324 (line in Coconut source)
        def _coconut_lambda_3(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #324 (line in Coconut source)
            if TYPE_CHECKING:  #324 (line in Coconut source)
                _coconut_match_set_name_acc = _coconut_sentinel  #324 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #324 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_sentinel  #324 (line in Coconut source)
                _coconut_match_set_name_px = _coconut_sentinel  #324 (line in Coconut source)
                acc = _coconut_sentinel  #324 (line in Coconut source)
                x = _coconut_sentinel  #324 (line in Coconut source)
                y = _coconut_sentinel  #324 (line in Coconut source)
                px = _coconut_sentinel  #324 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #324 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #324 (line in Coconut source)
            if not (_coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("acc" not in _coconut_match_kwargs)):  #324 (line in Coconut source)
                raise _coconut_FunctionMatchError('def (acc, ((x, y), px))', _coconut_match_args, _coconut_match_kwargs)  #324 (line in Coconut source)
            _coconut_match_set_name_acc = _coconut_match_args[0]  #324 (line in Coconut source)
            _coconut_match_temp_6 = _coconut_match_args[1]  #324 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_6, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_6, _coconut.list) or _coconut.isinstance(_coconut_match_temp_6, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_6, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_6) == 2)):  #324 (line in Coconut source)
                raise _coconut_FunctionMatchError('def (acc, ((x, y), px))', _coconut_match_args, _coconut_match_kwargs)  #324 (line in Coconut source)
            _coconut_match_temp_7 = _coconut_match_temp_6[0]  #324 (line in Coconut source)
            _coconut_match_set_name_px = _coconut_match_temp_6[1]  #324 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_7, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_7, _coconut.list) or _coconut.isinstance(_coconut_match_temp_7, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_7, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_7) == 2)):  #324 (line in Coconut source)
                raise _coconut_FunctionMatchError('def (acc, ((x, y), px))', _coconut_match_args, _coconut_match_kwargs)  #324 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_match_temp_7[0]  #324 (line in Coconut source)
            _coconut_match_set_name_y = _coconut_match_temp_7[1]  #324 (line in Coconut source)
            if _coconut_match_kwargs:  #324 (line in Coconut source)
                raise _coconut_FunctionMatchError('def (acc, ((x, y), px))', _coconut_match_args, _coconut_match_kwargs)  #324 (line in Coconut source)
            acc = _coconut_match_set_name_acc  #324 (line in Coconut source)
            x = _coconut_match_set_name_x  #324 (line in Coconut source)
            y = _coconut_match_set_name_y  #324 (line in Coconut source)
            px = _coconut_match_set_name_px  #324 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_6, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_6, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_6, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_7, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_7, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_7, _coconut.str_like_types)):  #324 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def (acc, ((x, y), px))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #324 (line in Coconut source)
            return _coconut_tail_call_of(func)(acc, x, y, px)  #325 (line in Coconut source)

    return _coconut_tail_call_of(foldM)(  #324 (line in Coconut source)
        (((lambda acc, _coconut_lambda_arg_1: ([(func(acc, x, y, px)) for [_coconut_lambda_arg_1_0, px] in ((_coconut_lambda_arg_1,) if _coconut.isinstance(_coconut_lambda_arg_1, _coconut.abc.Iterable) else ()) for [x, y] in ((_coconut_lambda_arg_1_0,) if _coconut.isinstance(_coconut_lambda_arg_1_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_3)),  #325 (line in Coconut source)
        start,  #326 (line in Coconut source)
        list(zip(_places(img.imageWidth, img.imageHeight), pixels(img))))  #327 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pixelFoldM)  #316 (line in Coconut source)


@_coconut_tco  #331 (line in Coconut source)
def pixelFoldMap(func: _coconut.typing.Callable[[T.Any], T.Any], img: Image[T.Any]) -> T.Any:  #331 (line in Coconut source)
    """
    pixelFoldMap :: (Pixel px, Monoid m) => (px -> m) -> Image px -> m
    """  #334 (line in Coconut source)
    return _coconut_tail_call_of(foldMap)(func, list(pixels(img)))  #335 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pixelFoldMap)  #331 (line in Coconut source)


@_coconut_tco  #338 (line in Coconut source)
def zipPixelComponent3(  #338 (line in Coconut source)
    func: _coconut.typing.Callable[[T.Any, T.Any, T.Any], T.Any],  #339 (line in Coconut source)
    img1: Image[T.Any],  #340 (line in Coconut source)
    img2: Image[T.Any],  #341 (line in Coconut source)
    img3: Image[T.Any]  #342 (line in Coconut source)
    ) -> Image[T.Any]:  #343 (line in Coconut source)
    """
    zipPixelComponent3
        :: (PixelBaseComponent px -> PixelBaseComponent px -> PixelBaseComponent px -> PixelBaseComponent px)
        -> Image px -> Image px -> Image px -> Image px
    -- of the components of three images that have the same size
    """  #349 (line in Coconut source)
    if (  #350 (line in Coconut source)
        len({  #351 (line in Coconut source)
                (img.imageWidth, img.imageHeight, img.pixelType)  #353 (line in Coconut source)
                for img in (img1, img2, img3)})  #354 (line in Coconut source)
        > 1):  #357 (line in Coconut source)
        raise ValueError("Different image size zipPairwisePixelComponent")  #359 (line in Coconut source)
    return _coconut_tail_call_of(_with_data)(img1, map(func, img1.imageData, img2.imageData, img3.imageData))  #360 (line in Coconut source)


# One pixel:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(zipPixelComponent3)  #338 (line in Coconut source)


def pixelOpacity(px: T.Any) -> T.Any:  #366 (line in Coconut source)
    """
    pixelOpacity :: Pixel a => a -> PixelBaseComponent a
    -- its alpha, or as opaque as it can be if it hasn't got one
    """  #370 (line in Coconut source)
    return px.a if (hasattr)(px, "a") else _TOP[_KINDS[_type_of_pixel(px, None)][1]]  #371 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pixelOpacity)  #366 (line in Coconut source)


if TYPE_CHECKING:  #374 (line in Coconut source)
    @_coconut_tco  #374 (line in Coconut source)
    def mixWith(func: _coconut.typing.Callable[[int, T.Any, T.Any], T.Any], px1: T.Any, px2: T.Any) -> T.Any:  #374 (line in Coconut source)
        """
    mixWith
        :: Pixel a => (Int -> PixelBaseComponent a -> PixelBaseComponent a -> PixelBaseComponent a) -> a -> a -> a
    -- from a function of a component's number and what it is in each pixel
    """  #374 (line in Coconut source)

        if _coconut.isinstance(px1, tuple):  #381 (line in Coconut source)
            _coconut_case_px1_0 = px1  #381 (line in Coconut source)
            return type(_coconut_case_px1_0)(*map(func, count(), _coconut_case_px1_0, px2))  #381 (line in Coconut source)
        return func(0, px1, px2)  #382 (line in Coconut source)


else:  #374 (line in Coconut source)
    @_coconut_tco  #374 (line in Coconut source)
    @_coconut_match_params('0 func, px1, px2', {"func": '_coconut.typing.Callable[[int, T.Any, T.Any], T.Any]', "px1": 'T.Any', "px2": 'T.Any', "return": 'T.Any'})  #374 (line in Coconut source)
    def mixWith(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #374 (line in Coconut source)
        """
    mixWith
        :: Pixel a => (Int -> PixelBaseComponent a -> PixelBaseComponent a -> PixelBaseComponent a) -> a -> a -> a
    -- from a function of a component's number and what it is in each pixel
    """  #374 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #374 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #374 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #374 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #374 (line in Coconut source)
        if not _coconut_match_check_1:  #381 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #381 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("px1" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("px2" in _coconut_match_kwargs)):  #381 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #381 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("px1")  #381 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("px2")  #381 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_8  #381 (line in Coconut source)
                _coconut_match_set_name_px2 = _coconut_match_temp_10  #381 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_temp_9, tuple):  #381 (line in Coconut source)
                    _coconut_match_set_name_px1 = _coconut_match_temp_9  #381 (line in Coconut source)
                    if not _coconut_match_kwargs:  #381 (line in Coconut source)
                        _coconut_match_check_1 = True  #381 (line in Coconut source)
            if _coconut_match_check_1:  #381 (line in Coconut source)
                func = _coconut_match_set_name_func  #381 (line in Coconut source)
                px1 = _coconut_match_set_name_px1  #381 (line in Coconut source)
                px2 = _coconut_match_set_name_px2  #381 (line in Coconut source)

                return _coconut_tail_call_of(type(px1))(*map(func, count(), px1, px2))  #381 (line in Coconut source)

        if not _coconut_match_check_1:  #382 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #382 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("px1" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("px2" in _coconut_match_kwargs)):  #382 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #382 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("px1")  #382 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("px2")  #382 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_11  #382 (line in Coconut source)
                _coconut_match_set_name_px1 = _coconut_match_temp_12  #382 (line in Coconut source)
                _coconut_match_set_name_px2 = _coconut_match_temp_13  #382 (line in Coconut source)
                if not _coconut_match_kwargs:  #382 (line in Coconut source)
                    _coconut_match_check_1 = True  #382 (line in Coconut source)
            if _coconut_match_check_1:  #382 (line in Coconut source)
                func = _coconut_match_set_name_func  #382 (line in Coconut source)
                px1 = _coconut_match_set_name_px1  #382 (line in Coconut source)
                px2 = _coconut_match_set_name_px2  #382 (line in Coconut source)

                return _coconut_tail_call_of(func)(0, px1, px2)  #382 (line in Coconut source)



        if _coconut_match_check_1 is False:  #374 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def mixWith', _coconut_match_args, _coconut_match_kwargs)  #374 (line in Coconut source)




if TYPE_CHECKING:  #385 (line in Coconut source)
    @_coconut_tco  #385 (line in Coconut source)
    def mixWithAlpha(func: _coconut.typing.Callable[[int, T.Any, T.Any], T.Any], alpha: _coconut.typing.Callable[[T.Any, T.Any], T.Any], px1: T.Any, px2: T.Any) -> T.Any:  #385 (line in Coconut source)
        """
    mixWithAlpha
        :: Pixel a => (Int -> PixelBaseComponent a -> PixelBaseComponent a -> PixelBaseComponent a)
        -> (PixelBaseComponent a -> PixelBaseComponent a -> PixelBaseComponent a) -> a -> a -> a
    -- mixWith, with another function for the alphas
    """  #385 (line in Coconut source)

        _coconut_case_px1_1 = px1  #398 (line in Coconut source)
        _coconut_case_px2_0 = px2  #398 (line in Coconut source)
        if (hasattr)(_coconut_case_px1_1, "a"):  #398 (line in Coconut source)
            return type(_coconut_case_px1_1)(*map(func, count(), _coconut_case_px1_1[:-1], _coconut_case_px2_0[:-1]), alpha(_coconut_case_px1_1.a, _coconut_case_px2_0.a))  #399 (line in Coconut source)
        _coconut_case_px1_2 = _coconut_sentinel  #400 (line in Coconut source)
        return mixWith(func, _coconut_case_px1_2, px2)  #400 (line in Coconut source)


else:  #385 (line in Coconut source)
    @_coconut_tco  #385 (line in Coconut source)
    @_coconut_match_params('0 func, alpha, px1, px2', {"func": '_coconut.typing.Callable[[int, T.Any, T.Any], T.Any]', "alpha": '_coconut.typing.Callable[[T.Any, T.Any], T.Any]', "px1": 'T.Any', "px2": 'T.Any', "return": 'T.Any'})  #385 (line in Coconut source)
    def mixWithAlpha(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #385 (line in Coconut source)
        """
    mixWithAlpha
        :: Pixel a => (Int -> PixelBaseComponent a -> PixelBaseComponent a -> PixelBaseComponent a)
        -> (PixelBaseComponent a -> PixelBaseComponent a -> PixelBaseComponent a) -> a -> a -> a
    -- mixWith, with another function for the alphas
    """  #385 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #385 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #385 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #385 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #385 (line in Coconut source)
        if not _coconut_match_check_2:  #398 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #398 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len <= 4) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("alpha" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("px1" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("px2" in _coconut_match_kwargs)):  #398 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #398 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("alpha")  #398 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("px1")  #398 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("px2")  #398 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_14  #398 (line in Coconut source)
                _coconut_match_set_name_alpha = _coconut_match_temp_15  #398 (line in Coconut source)
                _coconut_match_set_name_px1 = _coconut_match_temp_16  #398 (line in Coconut source)
                _coconut_match_set_name_px2 = _coconut_match_temp_17  #398 (line in Coconut source)
                if not _coconut_match_kwargs:  #398 (line in Coconut source)
                    _coconut_match_check_2 = True  #398 (line in Coconut source)
            if _coconut_match_check_2:  #398 (line in Coconut source)
                func = _coconut_match_set_name_func  #398 (line in Coconut source)
                alpha = _coconut_match_set_name_alpha  #398 (line in Coconut source)
                px1 = _coconut_match_set_name_px1  #398 (line in Coconut source)
                px2 = _coconut_match_set_name_px2  #398 (line in Coconut source)
                if (hasattr)(px1, "a"):  #398 (line in Coconut source)

                    return _coconut_tail_call_of(type(px1))(*map(func, count(), px1[:-1], px2[:-1]), alpha(px1.a, px2.a))  #399 (line in Coconut source)
                else:  #398 (line in Coconut source)
                    _coconut_match_check_2 = False  #398 (line in Coconut source)

        if not _coconut_match_check_2:  #400 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #400 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 4) and ("func" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("px1" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("px2" in _coconut_match_kwargs)):  #400 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_args[0]  #400 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("px1")  #400 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("px2")  #400 (line in Coconut source)
                _coconut_match_set_name_px1 = _coconut_match_temp_18  #400 (line in Coconut source)
                _coconut_match_set_name_px2 = _coconut_match_temp_19  #400 (line in Coconut source)
                if not _coconut_match_kwargs:  #400 (line in Coconut source)
                    _coconut_match_check_2 = True  #400 (line in Coconut source)
            if _coconut_match_check_2:  #400 (line in Coconut source)
                func = _coconut_match_set_name_func  #400 (line in Coconut source)
                px1 = _coconut_match_set_name_px1  #400 (line in Coconut source)
                px2 = _coconut_match_set_name_px2  #400 (line in Coconut source)

                return _coconut_tail_call_of(mixWith)(func, px1, px2)  #400 (line in Coconut source)



        if _coconut_match_check_2 is False:  #385 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def mixWithAlpha', _coconut_match_args, _coconut_match_kwargs)  #385 (line in Coconut source)




if TYPE_CHECKING:  #403 (line in Coconut source)
    @_coconut_tco  #403 (line in Coconut source)
    def colorMap(func: _coconut.typing.Callable[[T.Any], T.Any], px: T.Any) -> T.Any:  #403 (line in Coconut source)
        """
    colorMap :: Pixel a => (PixelBaseComponent a -> PixelBaseComponent a) -> a -> a
    -- applies a function to each component
    """  #403 (line in Coconut source)

        if _coconut.isinstance(px, tuple):  #409 (line in Coconut source)
            _coconut_case_px_4 = px  #409 (line in Coconut source)
            return type(_coconut_case_px_4)(*map(func, _coconut_case_px_4))  #409 (line in Coconut source)
        return func(px)  #410 (line in Coconut source)


# Components:


else:  #403 (line in Coconut source)
    @_coconut_tco  #403 (line in Coconut source)
    @_coconut_match_params('0 func, px', {"func": '_coconut.typing.Callable[[T.Any], T.Any]', "px": 'T.Any', "return": 'T.Any'})  #403 (line in Coconut source)
    def colorMap(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #403 (line in Coconut source)
        """
    colorMap :: Pixel a => (PixelBaseComponent a -> PixelBaseComponent a) -> a -> a
    -- applies a function to each component
    """  #403 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #403 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #403 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #403 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #403 (line in Coconut source)
        if not _coconut_match_check_3:  #409 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #409 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("px" in _coconut_match_kwargs)):  #409 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #409 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("px")  #409 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_20  #409 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_temp_21, tuple):  #409 (line in Coconut source)
                    _coconut_match_set_name_px = _coconut_match_temp_21  #409 (line in Coconut source)
                    if not _coconut_match_kwargs:  #409 (line in Coconut source)
                        _coconut_match_check_3 = True  #409 (line in Coconut source)
            if _coconut_match_check_3:  #409 (line in Coconut source)
                func = _coconut_match_set_name_func  #409 (line in Coconut source)
                px = _coconut_match_set_name_px  #409 (line in Coconut source)

                return _coconut_tail_call_of(type(px))(*map(func, px))  #409 (line in Coconut source)

        if not _coconut_match_check_3:  #410 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #410 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("px" in _coconut_match_kwargs)):  #410 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #410 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("px")  #410 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_22  #410 (line in Coconut source)
                _coconut_match_set_name_px = _coconut_match_temp_23  #410 (line in Coconut source)
                if not _coconut_match_kwargs:  #410 (line in Coconut source)
                    _coconut_match_check_3 = True  #410 (line in Coconut source)
            if _coconut_match_check_3:  #410 (line in Coconut source)
                func = _coconut_match_set_name_func  #410 (line in Coconut source)
                px = _coconut_match_set_name_px  #410 (line in Coconut source)

                return _coconut_tail_call_of(func)(px)  #410 (line in Coconut source)






        if _coconut_match_check_3 is False:  #403 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def colorMap', _coconut_match_args, _coconut_match_kwargs)  #403 (line in Coconut source)




class _coconut_union_ColorPlane(_coconut.union_base):  #416 (line in Coconut source)
    """
    PlaneRed, PlaneGreen, …
    -- which component of a pixel: for extractComponent
    """  #420 (line in Coconut source)
    __slots__ = ()  #416 (line in Coconut source)
    if TYPE_CHECKING:  #416 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[PlaneRed], _coconut.typing.Type[PlaneGreen], _coconut.typing.Type[PlaneBlue], _coconut.typing.Type[PlaneAlpha], _coconut.typing.Type[PlaneLuma], _coconut.typing.Type[PlaneCb], _coconut.typing.Type[PlaneCr], _coconut.typing.Type[PlaneCyan], _coconut.typing.Type[PlaneMagenta], _coconut.typing.Type[PlaneYellow], _coconut.typing.Type[PlaneBlack]], ...]]'  #416 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_ColorPlane]]'  #416 (line in Coconut source)
    else:  #416 (line in Coconut source)
        _coconut_union_variants = ('PlaneRed', 'PlaneGreen', 'PlaneBlue', 'PlaneAlpha', 'PlaneLuma', 'PlaneCb', 'PlaneCr', 'PlaneCyan', 'PlaneMagenta', 'PlaneYellow', 'PlaneBlack')  #416 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_ColorPlane = _coconut.class_named(_coconut_py_str('ColorPlane'))(_coconut_union_ColorPlane)  #416 (line in Coconut source)
class PlaneRed(_coconut_union_ColorPlane, _coconut.collections.namedtuple("PlaneRed", ()), _coconut.union_variant):  #421 (line in Coconut source)
    __slots__ = ()  #421 (line in Coconut source)
    _coconut_is_data = True  #421 (line in Coconut source)
    __match_args__ = ()  #421 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #421 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #421 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #421 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #421 (line in Coconut source)
    def __eq__(self, other):  #421 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #421 (line in Coconut source)
    def __hash__(self):  #421 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #421 (line in Coconut source)
    if not TYPE_CHECKING:  #421 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #421 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #421 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #421 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #421 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #421 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #421 (line in Coconut source)

class PlaneGreen(_coconut_union_ColorPlane, _coconut.collections.namedtuple("PlaneGreen", ()), _coconut.union_variant):  #422 (line in Coconut source)
    __slots__ = ()  #422 (line in Coconut source)
    _coconut_is_data = True  #422 (line in Coconut source)
    __match_args__ = ()  #422 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #422 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #422 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #422 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #422 (line in Coconut source)
    def __eq__(self, other):  #422 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #422 (line in Coconut source)
    def __hash__(self):  #422 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #422 (line in Coconut source)
    if not TYPE_CHECKING:  #422 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #422 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #422 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #422 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #422 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #422 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #422 (line in Coconut source)

class PlaneBlue(_coconut_union_ColorPlane, _coconut.collections.namedtuple("PlaneBlue", ()), _coconut.union_variant):  #423 (line in Coconut source)
    __slots__ = ()  #423 (line in Coconut source)
    _coconut_is_data = True  #423 (line in Coconut source)
    __match_args__ = ()  #423 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #423 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #423 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #423 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #423 (line in Coconut source)
    def __eq__(self, other):  #423 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #423 (line in Coconut source)
    def __hash__(self):  #423 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #423 (line in Coconut source)
    if not TYPE_CHECKING:  #423 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #423 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #423 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #423 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #423 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #423 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #423 (line in Coconut source)

class PlaneAlpha(_coconut_union_ColorPlane, _coconut.collections.namedtuple("PlaneAlpha", ()), _coconut.union_variant):  #424 (line in Coconut source)
    __slots__ = ()  #424 (line in Coconut source)
    _coconut_is_data = True  #424 (line in Coconut source)
    __match_args__ = ()  #424 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #424 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #424 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #424 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #424 (line in Coconut source)
    def __eq__(self, other):  #424 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #424 (line in Coconut source)
    def __hash__(self):  #424 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #424 (line in Coconut source)
    if not TYPE_CHECKING:  #424 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #424 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #424 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #424 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #424 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #424 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #424 (line in Coconut source)

class PlaneLuma(_coconut_union_ColorPlane, _coconut.collections.namedtuple("PlaneLuma", ()), _coconut.union_variant):  #425 (line in Coconut source)
    __slots__ = ()  #425 (line in Coconut source)
    _coconut_is_data = True  #425 (line in Coconut source)
    __match_args__ = ()  #425 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #425 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #425 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #425 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #425 (line in Coconut source)
    def __eq__(self, other):  #425 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #425 (line in Coconut source)
    def __hash__(self):  #425 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #425 (line in Coconut source)
    if not TYPE_CHECKING:  #425 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #425 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #425 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #425 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #425 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #425 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #425 (line in Coconut source)

class PlaneCb(_coconut_union_ColorPlane, _coconut.collections.namedtuple("PlaneCb", ()), _coconut.union_variant):  #426 (line in Coconut source)
    __slots__ = ()  #426 (line in Coconut source)
    _coconut_is_data = True  #426 (line in Coconut source)
    __match_args__ = ()  #426 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #426 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #426 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #426 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #426 (line in Coconut source)
    def __eq__(self, other):  #426 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #426 (line in Coconut source)
    def __hash__(self):  #426 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #426 (line in Coconut source)
    if not TYPE_CHECKING:  #426 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #426 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #426 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #426 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #426 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #426 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #426 (line in Coconut source)

class PlaneCr(_coconut_union_ColorPlane, _coconut.collections.namedtuple("PlaneCr", ()), _coconut.union_variant):  #427 (line in Coconut source)
    __slots__ = ()  #427 (line in Coconut source)
    _coconut_is_data = True  #427 (line in Coconut source)
    __match_args__ = ()  #427 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #427 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #427 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #427 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #427 (line in Coconut source)
    def __eq__(self, other):  #427 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #427 (line in Coconut source)
    def __hash__(self):  #427 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #427 (line in Coconut source)
    if not TYPE_CHECKING:  #427 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #427 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #427 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #427 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #427 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #427 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #427 (line in Coconut source)

class PlaneCyan(_coconut_union_ColorPlane, _coconut.collections.namedtuple("PlaneCyan", ()), _coconut.union_variant):  #428 (line in Coconut source)
    __slots__ = ()  #428 (line in Coconut source)
    _coconut_is_data = True  #428 (line in Coconut source)
    __match_args__ = ()  #428 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #428 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #428 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #428 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #428 (line in Coconut source)
    def __eq__(self, other):  #428 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #428 (line in Coconut source)
    def __hash__(self):  #428 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #428 (line in Coconut source)
    if not TYPE_CHECKING:  #428 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #428 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #428 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #428 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #428 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #428 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #428 (line in Coconut source)

class PlaneMagenta(_coconut_union_ColorPlane, _coconut.collections.namedtuple("PlaneMagenta", ()), _coconut.union_variant):  #429 (line in Coconut source)
    __slots__ = ()  #429 (line in Coconut source)
    _coconut_is_data = True  #429 (line in Coconut source)
    __match_args__ = ()  #429 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #429 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #429 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #429 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #429 (line in Coconut source)
    def __eq__(self, other):  #429 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #429 (line in Coconut source)
    def __hash__(self):  #429 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #429 (line in Coconut source)
    if not TYPE_CHECKING:  #429 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #429 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #429 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #429 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #429 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #429 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #429 (line in Coconut source)

class PlaneYellow(_coconut_union_ColorPlane, _coconut.collections.namedtuple("PlaneYellow", ()), _coconut.union_variant):  #430 (line in Coconut source)
    __slots__ = ()  #430 (line in Coconut source)
    _coconut_is_data = True  #430 (line in Coconut source)
    __match_args__ = ()  #430 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #430 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #430 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #430 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #430 (line in Coconut source)
    def __eq__(self, other):  #430 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #430 (line in Coconut source)
    def __hash__(self):  #430 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #430 (line in Coconut source)
    if not TYPE_CHECKING:  #430 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #430 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #430 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #430 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #430 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #430 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #430 (line in Coconut source)

class PlaneBlack(_coconut_union_ColorPlane, _coconut.collections.namedtuple("PlaneBlack", ()), _coconut.union_variant):  #431 (line in Coconut source)
    __slots__ = ()  #431 (line in Coconut source)
    _coconut_is_data = True  #431 (line in Coconut source)
    __match_args__ = ()  #431 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #431 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #431 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #431 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #431 (line in Coconut source)
    def __eq__(self, other):  #431 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #431 (line in Coconut source)
    def __hash__(self):  #431 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #431 (line in Coconut source)
    if not TYPE_CHECKING:  #431 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #431 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #431 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #431 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #431 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #431 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #431 (line in Coconut source)



if TYPE_CHECKING:  #416 (line in Coconut source)
    ColorPlane: _coconut.typing.TypeAlias = PlaneRed | PlaneGreen | PlaneBlue | PlaneAlpha | PlaneLuma | PlaneCb | PlaneCr | PlaneCyan | PlaneMagenta | PlaneYellow | PlaneBlack  #416 (line in Coconut source)
else:  #416 (line in Coconut source)
    _coconut_union_ColorPlane.__union_variants__ = (PlaneRed, PlaneGreen, PlaneBlue, PlaneAlpha, PlaneLuma, PlaneCb, PlaneCr, PlaneCyan, PlaneMagenta, PlaneYellow, PlaneBlack)  #416 (line in Coconut source)
    _coconut_union_ColorPlane.__union__ = _coconut_union_ColorPlane  #416 (line in Coconut source)
    ColorPlane = _coconut_union_ColorPlane  #416 (line in Coconut source)

_PLANES: T.Mapping[str, T.Tuple[T.Any, ...]] = frozendict({  #434 (line in Coconut source)
    "Y": (PlaneLuma,),  #435 (line in Coconut source)
    "YA": (PlaneLuma, PlaneAlpha),  #436 (line in Coconut source)
    "RGB": (PlaneRed, PlaneGreen, PlaneBlue),  #437 (line in Coconut source)
    "RGBA": (PlaneRed, PlaneGreen, PlaneBlue, PlaneAlpha),  #438 (line in Coconut source)
    "YCbCr": (PlaneLuma, PlaneCb, PlaneCr),  #439 (line in Coconut source)
    "YCbCrK": (PlaneLuma, PlaneCb, PlaneCr, PlaneBlack),  #440 (line in Coconut source)
    "CMYK": (PlaneCyan, PlaneMagenta, PlaneYellow, PlaneBlack)})  #441 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #434 (line in Coconut source)


@_coconut_tco  #445 (line in Coconut source)
def extractComponent(plane: ColorPlane, img: Image[T.Any]) -> Image[T.Any]:  #445 (line in Coconut source)
    """
    extractComponent :: (Pixel px, ColorPlane px plane) => plane -> Image px -> Image (PixelBaseComponent px)
    -- a greyscale image of one of the components
    """  #449 (line in Coconut source)
    planes = _PLANES[_KINDS[img.pixelType][0]]  #450 (line in Coconut source)
    if type(plane) not in planes:  #451 (line in Coconut source)
        raise ValueError(  #452 (line in Coconut source)
            f"extractComponent: {img.pixelType.__name__} has no {type(plane).__name__}")  #453 (line in Coconut source)
    return _coconut_tail_call_of(unsafeExtractComponent)(planes.index(type(plane)), img)  #455 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(extractComponent)  #445 (line in Coconut source)


def unsafeExtractComponent(i: int, img: Image[T.Any]) -> Image[T.Any]:  #458 (line in Coconut source)
    """
    unsafeExtractComponent :: Int -> Image a -> Image (PixelBaseComponent a)
    -- the one with that number, from 0
    """  #462 (line in Coconut source)
    return Image(  #463 (line in Coconut source)
        img.imageWidth,  #464 (line in Coconut source)
        img.imageHeight,  #465 (line in Coconut source)
        img.imageData[i::componentCount(img.pixelType)],  #466 (line in Coconut source)
        _TYPES[("Y", _KINDS[img.pixelType][1])])  #467 (line in Coconut source)


# Conversions:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unsafeExtractComponent)  #458 (line in Coconut source)


_coconut_typevar_P_3 = _coconut.typing.TypeVar("_coconut_typevar_P_3", infer_variance=True)  #474 (line in Coconut source)

def convertImage(to: T.Type[_coconut_typevar_P_3], img: Image[T.Any]) -> Image[_coconut_typevar_P_3]:  #474 (line in Coconut source)
    """
    convertImage :: ColorSpaceConvertible a b => Image a -> Image b
    -- to any type of pixel, from any other. Alphas are dropped if there's no
    --  place for them, and a greyscale image is made from the luminances
    """  #479 (line in Coconut source)
    (space, code), (to_space, to_code) = _KINDS[img.pixelType], _KINDS[to]  #480 (line in Coconut source)
    if to_code == code and to_space == space:  #481 (line in Coconut source)
        return img  #482 (line in Coconut source)
    # (whichever there are fewer bits for)
    losing = "BHIf".index(to_code) < "BHIf".index(code)  #484 (line in Coconut source)
    before = _recoded(code, to_code, img.imageData) if losing else img.imageData  #485 (line in Coconut source)
    moved = _respaced(space, to_space, to_code if losing else code, before)  #486 (line in Coconut source)
    return Image(  #487 (line in Coconut source)
        img.imageWidth,  #488 (line in Coconut source)
        img.imageHeight,  #489 (line in Coconut source)
        moved if losing else _recoded(code, to_code, moved),  #490 (line in Coconut source)
        to)  #491 (line in Coconut source)


#: promoteImage :: ColorConvertible a b => Image a -> Image b
if not TYPE_CHECKING: _coconut_lazy_annotate_def(convertImage)  #474 (line in Coconut source)


promoteImage = convertImage  #496 (line in Coconut source)


_coconut_typevar_P_4 = _coconut.typing.TypeVar("_coconut_typevar_P_4", infer_variance=True)  #499 (line in Coconut source)

@_coconut_tco  #502 (line in Coconut source)
def convertPixel(to: T.Type[_coconut_typevar_P_4], px: T.Any) -> _coconut_typevar_P_4:  #499 (line in Coconut source)
    """
    convertPixel :: ColorSpaceConvertible a b => a -> b
    """  #502 (line in Coconut source)
    return _coconut_tail_call_of(pixelAt)(convertImage(to, imageFrom(1, 1, [px,])), 0, 0)  #503 (line in Coconut source)


#: promotePixel :: ColorConvertible a b => a -> b
if not TYPE_CHECKING: _coconut_lazy_annotate_def(convertPixel)  #499 (line in Coconut source)


promotePixel = convertPixel  #507 (line in Coconut source)


@_coconut_tco  #510 (line in Coconut source)
def convertRGB8(img: Image[T.Any]) -> Image[PixelRGB8]:  #510 (line in Coconut source)
    """
    convertRGB8 :: DynamicImage -> Image PixelRGB8
    """  #513 (line in Coconut source)
    return _coconut_tail_call_of(convertImage)(PixelRGB8, img)  #514 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(convertRGB8)  #510 (line in Coconut source)


@_coconut_tco  #517 (line in Coconut source)
def convertRGB16(img: Image[T.Any]) -> Image[PixelRGB16]:  #517 (line in Coconut source)
    """
    convertRGB16 :: DynamicImage -> Image PixelRGB16
    """  #520 (line in Coconut source)
    return _coconut_tail_call_of(convertImage)(PixelRGB16, img)  #521 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(convertRGB16)  #517 (line in Coconut source)


@_coconut_tco  #524 (line in Coconut source)
def convertRGBA8(img: Image[T.Any]) -> Image[PixelRGBA8]:  #524 (line in Coconut source)
    """
    convertRGBA8 :: DynamicImage -> Image PixelRGBA8
    """  #527 (line in Coconut source)
    return _coconut_tail_call_of(convertImage)(PixelRGBA8, img)  #528 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(convertRGBA8)  #524 (line in Coconut source)


@_coconut_tco  #531 (line in Coconut source)
def dropAlphaLayer(img: Image[T.Any]) -> Image[T.Any]:  #531 (line in Coconut source)
    """
    dropAlphaLayer :: TransparentPixel a b => Image a -> Image b
    """  #534 (line in Coconut source)
    return _coconut_tail_call_of(convertImage)(_opaque_type(img.pixelType), img)  #535 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(dropAlphaLayer)  #531 (line in Coconut source)


def _opaque_type(tp: T.Any) -> T.Any:  #538 (line in Coconut source)
    _coconut_where_space_0, _coconut_where_code_0 = _KINDS[tp]  #540 (line in Coconut source)


    return _TYPES[(_coconut_where_space_0.rstrip("A"), _coconut_where_code_0)]  #539 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_opaque_type)  #538 (line in Coconut source)


@_coconut_tco  #543 (line in Coconut source)
def dropTransparency(px: T.Any) -> T.Any:  #543 (line in Coconut source)
    """
    dropTransparency :: TransparentPixel a b => a -> b
    """  #546 (line in Coconut source)
    return _coconut_tail_call_of(convertPixel)(_opaque_type(_type_of_pixel(px, None)), px)  #547 (line in Coconut source)


#: getTransparency :: TransparentPixel a b => a -> PixelBaseComponent a
if not TYPE_CHECKING: _coconut_lazy_annotate_def(dropTransparency)  #543 (line in Coconut source)


getTransparency = pixelOpacity  #551 (line in Coconut source)


@_coconut_tco  #554 (line in Coconut source)
def extractLumaPlane(img: Image[T.Any]) -> Image[T.Any]:  #554 (line in Coconut source)
    """
    extractLumaPlane :: LumaPlaneExtractable a => Image a -> Image (PixelBaseComponent a)
    -- in greyscale, but as many bits
    """  #558 (line in Coconut source)
    return _coconut_tail_call_of(convertImage)(_TYPES[("Y", _KINDS[img.pixelType][1])], img)  #559 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(extractLumaPlane)  #554 (line in Coconut source)


@_coconut_tco  #562 (line in Coconut source)
def computeLuma(px: T.Any) -> T.Any:  #562 (line in Coconut source)
    """
    computeLuma :: LumaPlaneExtractable a => a -> PixelBaseComponent a
    """  #565 (line in Coconut source)
    return _coconut_tail_call_of(convertPixel)(_TYPES[("Y", _KINDS[_type_of_pixel(px, None)][1])], px)  #566 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(computeLuma)  #562 (line in Coconut source)


if TYPE_CHECKING:  #569 (line in Coconut source)
    @_coconut_tco  #569 (line in Coconut source)
    def _recoded(code: str, to: str, data_: T.Any) -> T.Any:  #569 (line in Coconut source)
        """Components with another number of bits."""  #569 (line in Coconut source)

        _coconut_case_data__0 = data_  #572 (line in Coconut source)
        if code == to:  #572 (line in Coconut source)
            return _coconut_case_data__0  #572 (line in Coconut source)
        if code == "f":  #573 (line in Coconut source)
            _coconut_where_top_0 = _TOP[to]  #576 (line in Coconut source)
            return _packed(  #573 (line in Coconut source)
                to, (int(_coconut_where_top_0 * max(0, min(1, x))) for x in data_))  #574 (line in Coconut source)

        if to == "f":  #577 (line in Coconut source)
            _coconut_where_top_1 = _TOP[code]  #578 (line in Coconut source)
            return _packed("f", (x / _coconut_where_top_1 for x in data_))  #577 (line in Coconut source)

        _coconut_case_data__1 = data_  #579 (line in Coconut source)
        if _TOP[code] < _TOP[to]:  #583 (line in Coconut source)
            _coconut_where_scale_0 = _TOP[to] // _TOP[code]  #585 (line in Coconut source)
            return _packed(to, [x * _coconut_where_scale_0 for x in _coconut_case_data__1])  #584 (line in Coconut source)

        _coconut_where_scale_1 = (_TOP[code] + 1) // (_TOP[to] + 1)  #587 (line in Coconut source)


        return _packed(to, [x // _coconut_where_scale_1 for x in data_])  #586 (line in Coconut source)

else:  #569 (line in Coconut source)
    @_coconut_tco  #569 (line in Coconut source)
    @_coconut_match_params('0 code, to, data_', {"code": 'str', "to": 'str', "data_": 'T.Any', "return": 'T.Any'})  #569 (line in Coconut source)
    def _recoded(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #569 (line in Coconut source)
        """Components with another number of bits."""  #569 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #569 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #569 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #569 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #569 (line in Coconut source)
        if not _coconut_match_check_4:  #572 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #572 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("code" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("to" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("data_" in _coconut_match_kwargs)):  #572 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("code")  #572 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("to")  #572 (line in Coconut source)
                _coconut_match_temp_26 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("data_")  #572 (line in Coconut source)
                _coconut_match_set_name_code = _coconut_match_temp_24  #572 (line in Coconut source)
                _coconut_match_set_name_to = _coconut_match_temp_25  #572 (line in Coconut source)
                _coconut_match_set_name_data_ = _coconut_match_temp_26  #572 (line in Coconut source)
                if not _coconut_match_kwargs:  #572 (line in Coconut source)
                    _coconut_match_check_4 = True  #572 (line in Coconut source)
            if _coconut_match_check_4:  #572 (line in Coconut source)
                code = _coconut_match_set_name_code  #572 (line in Coconut source)
                to = _coconut_match_set_name_to  #572 (line in Coconut source)
                data_ = _coconut_match_set_name_data_  #572 (line in Coconut source)
                if code == to:  #572 (line in Coconut source)

                    return data_  #572 (line in Coconut source)
                else:  #572 (line in Coconut source)
                    _coconut_match_check_4 = False  #572 (line in Coconut source)

        if not _coconut_match_check_4:  #573 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #573 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("to" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("data_" in _coconut_match_kwargs)):  #573 (line in Coconut source)
                if _coconut_match_args[0] == "f":  #573 (line in Coconut source)
                    _coconut_match_temp_27 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("to")  #573 (line in Coconut source)
                    _coconut_match_temp_28 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("data_")  #573 (line in Coconut source)
                    _coconut_match_set_name_to = _coconut_match_temp_27  #573 (line in Coconut source)
                    _coconut_match_set_name_data_ = _coconut_match_temp_28  #573 (line in Coconut source)
                    if not _coconut_match_kwargs:  #573 (line in Coconut source)
                        _coconut_match_check_4 = True  #573 (line in Coconut source)
            if _coconut_match_check_4:  #573 (line in Coconut source)
                to = _coconut_match_set_name_to  #573 (line in Coconut source)
                data_ = _coconut_match_set_name_data_  #573 (line in Coconut source)

                _coconut_where_top_0 = _TOP[to]  #576 (line in Coconut source)
                return _coconut_tail_call_of(_packed)(  #573 (line in Coconut source)
                    to, (int(_coconut_where_top_0 * max(0, min(1, x))) for x in data_))  #574 (line in Coconut source)


        if not _coconut_match_check_4:  #577 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #577 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("code" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("data_" in _coconut_match_kwargs)):  #577 (line in Coconut source)
                if _coconut_match_args[1] == "f":  #577 (line in Coconut source)
                    _coconut_match_set_name_code = _coconut_match_args[0]  #577 (line in Coconut source)
                    _coconut_match_temp_29 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("data_")  #577 (line in Coconut source)
                    _coconut_match_set_name_data_ = _coconut_match_temp_29  #577 (line in Coconut source)
                    if not _coconut_match_kwargs:  #577 (line in Coconut source)
                        _coconut_match_check_4 = True  #577 (line in Coconut source)
            if _coconut_match_check_4:  #577 (line in Coconut source)
                code = _coconut_match_set_name_code  #577 (line in Coconut source)
                data_ = _coconut_match_set_name_data_  #577 (line in Coconut source)

                _coconut_where_top_1 = _TOP[code]  #578 (line in Coconut source)
                return _coconut_tail_call_of(_packed)("f", (x / _coconut_where_top_1 for x in data_))  #577 (line in Coconut source)


        if not _coconut_match_check_4:  #579 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #579 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("code" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("to" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("data_" in _coconut_match_kwargs)):  #579 (line in Coconut source)
                _coconut_match_temp_30 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("code")  #579 (line in Coconut source)
                _coconut_match_temp_31 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("to")  #579 (line in Coconut source)
                _coconut_match_temp_32 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("data_")  #579 (line in Coconut source)
                _coconut_match_set_name_code = _coconut_match_temp_30  #579 (line in Coconut source)
                _coconut_match_set_name_to = _coconut_match_temp_31  #579 (line in Coconut source)
                _coconut_match_set_name_data_ = _coconut_match_temp_32  #579 (line in Coconut source)
                if not _coconut_match_kwargs:  #579 (line in Coconut source)
                    _coconut_match_check_4 = True  #579 (line in Coconut source)
            if _coconut_match_check_4:  #579 (line in Coconut source)
                code = _coconut_match_set_name_code  #579 (line in Coconut source)
                to = _coconut_match_set_name_to  #579 (line in Coconut source)
                data_ = _coconut_match_set_name_data_  #579 (line in Coconut source)
                if _TOP[code] < _TOP[to]:  #583 (line in Coconut source)

                    _coconut_where_scale_0 = _TOP[to] // _TOP[code]  #585 (line in Coconut source)
                    return _coconut_tail_call_of(_packed)(to, [x * _coconut_where_scale_0 for x in data_])  #584 (line in Coconut source)

                else:  #583 (line in Coconut source)
                    _coconut_match_check_4 = False  #579 (line in Coconut source)

        if not _coconut_match_check_4:  #586 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #586 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("code" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("to" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("data_" in _coconut_match_kwargs)):  #586 (line in Coconut source)
                _coconut_match_temp_33 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("code")  #586 (line in Coconut source)
                _coconut_match_temp_34 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("to")  #586 (line in Coconut source)
                _coconut_match_temp_35 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("data_")  #586 (line in Coconut source)
                _coconut_match_set_name_code = _coconut_match_temp_33  #586 (line in Coconut source)
                _coconut_match_set_name_to = _coconut_match_temp_34  #586 (line in Coconut source)
                _coconut_match_set_name_data_ = _coconut_match_temp_35  #586 (line in Coconut source)
                if not _coconut_match_kwargs:  #586 (line in Coconut source)
                    _coconut_match_check_4 = True  #586 (line in Coconut source)
            if _coconut_match_check_4:  #586 (line in Coconut source)
                code = _coconut_match_set_name_code  #586 (line in Coconut source)
                to = _coconut_match_set_name_to  #586 (line in Coconut source)
                data_ = _coconut_match_set_name_data_  #586 (line in Coconut source)

                _coconut_where_scale_1 = (_TOP[code] + 1) // (_TOP[to] + 1)  #587 (line in Coconut source)


                return _coconut_tail_call_of(_packed)(to, [x // _coconut_where_scale_1 for x in data_])  #586 (line in Coconut source)


        if _coconut_match_check_4 is False:  #569 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _recoded', _coconut_match_args, _coconut_match_kwargs)  #569 (line in Coconut source)




@_coconut_tco  #590 (line in Coconut source)
def _respaced(space: str, to: str, code: str, data_: T.Any) -> T.Any:  #590 (line in Coconut source)
    """Components in another color space."""  #591 (line in Coconut source)
    if space == to:  #592 (line in Coconut source)
        return data_  #593 (line in Coconut source)
    planes = [data_[i::_COUNTS[space]] for i in range(_COUNTS[space])]  #594 (line in Coconut source)
    moved = _moved(space, to, _TOP[code], planes)  #595 (line in Coconut source)
    if not data_:  #598 (line in Coconut source)
        return data_[:0]  #597 (line in Coconut source)
    return _coconut_tail_call_of(_packed)(code, moved[0] if len(moved) == 1 else (flatten)(zip(*moved)))  #599 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_respaced)  #590 (line in Coconut source)


if TYPE_CHECKING:  #603 (line in Coconut source)
    _Planes = _coconut.TypeAliasType("_Planes", 'T.List[T.Any]')  # type: _coconut.typing.TypeAlias  #603 (line in Coconut source)
else:  #603 (line in Coconut source)
    _Planes = _coconut_type_alias('_Planes', 'T.List[T.Any]', _coconut.globals())  #603 (line in Coconut source)



if TYPE_CHECKING:  #606 (line in Coconut source)
    @_coconut_tco  #606 (line in Coconut source)
    def _moved(space: str, to: str, top: int, planes: _Planes) -> _Planes:  #606 (line in Coconut source)
        """Planes of components in another color space, where top is as bright as they can be."""  #606 (line in Coconut source)

        if space == to:  #609 (line in Coconut source)
            return planes  #609 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((planes,)))  #610 (line in Coconut source)
        _coconut_case_item_1 = planes  #610 (line in Coconut source)
        if space == "Y" and to == "YA" and _coconut.bool():  #610 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_1, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_1, (_coconut.str, _coconut.bytes))  #610 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_1) == 1  #610 (line in Coconut source)
            _coconut_case_y_0 = _coconut_case_item_1[0]  # pyright: ignore[reportGeneralTypeIssues]  #610 (line in Coconut source)
            return [_coconut_case_y_0, [top,] * len(_coconut_case_y_0)]  #610 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((planes,)))  #611 (line in Coconut source)
        _coconut_case_item_2 = planes  #611 (line in Coconut source)
        if space == "Y" and to == "RGB" and _coconut.bool():  #611 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_2, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_2, (_coconut.str, _coconut.bytes))  #611 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_2) == 1  #611 (line in Coconut source)
            _coconut_case_y_1 = _coconut_case_item_2[0]  # pyright: ignore[reportGeneralTypeIssues]  #611 (line in Coconut source)
            return [_coconut_case_y_1, _coconut_case_y_1, _coconut_case_y_1]  #611 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((planes,)))  #612 (line in Coconut source)
        _coconut_case_item_3 = planes  #612 (line in Coconut source)
        if space == "Y" and to == "RGBA" and _coconut.bool():  #612 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_3, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_3, (_coconut.str, _coconut.bytes))  #612 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_3) == 1  #612 (line in Coconut source)
            _coconut_case_y_2 = _coconut_case_item_3[0]  # pyright: ignore[reportGeneralTypeIssues]  #612 (line in Coconut source)
            return [_coconut_case_y_2, _coconut_case_y_2, _coconut_case_y_2, [top,] * len(_coconut_case_y_2)]  #612 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((planes,)))  #613 (line in Coconut source)
        _coconut_case_item_4 = planes  #613 (line in Coconut source)
        if space == "YA" and to == "Y" and _coconut.bool():  #613 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_4, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_4, (_coconut.str, _coconut.bytes))  #613 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_4) == 2  #613 (line in Coconut source)
            _coconut_case_y_3 = _coconut_case_item_4[0]  # pyright: ignore[reportGeneralTypeIssues]  #613 (line in Coconut source)
            return [_coconut_case_y_3,]  #613 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((planes,)))  #614 (line in Coconut source)
        _coconut_case_item_5 = planes  #614 (line in Coconut source)
        if space == "YA" and to == "RGBA" and _coconut.bool():  #614 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_5, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_5, (_coconut.str, _coconut.bytes))  #614 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_5) == 2  #614 (line in Coconut source)
            _coconut_case_y_4 = _coconut_case_item_5[0]  # pyright: ignore[reportGeneralTypeIssues]  #614 (line in Coconut source)
            _coconut_case_a_0 = _coconut_case_item_5[1]  # pyright: ignore[reportGeneralTypeIssues]  #614 (line in Coconut source)
            return [_coconut_case_y_4, _coconut_case_y_4, _coconut_case_y_4, _coconut_case_a_0]  #614 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((planes,)))  #615 (line in Coconut source)
        _coconut_case_item_6 = planes  #615 (line in Coconut source)
        if space == "YA" and _coconut.bool():  #615 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_6, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_6, (_coconut.str, _coconut.bytes))  #615 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_6) == 2  #615 (line in Coconut source)
            _coconut_case_y_5 = _coconut_case_item_6[0]  # pyright: ignore[reportGeneralTypeIssues]  #615 (line in Coconut source)
            return _moved("Y", to, top, [_coconut_case_y_5,])  #615 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((planes,)))  #616 (line in Coconut source)
        _coconut_case_item_7 = planes  #616 (line in Coconut source)
        if space == "RGB" and to == "RGBA" and _coconut.bool():  #616 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_7, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_7, (_coconut.str, _coconut.bytes))  #616 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_7) == 3  #616 (line in Coconut source)
            _coconut_case_r_0 = _coconut_case_item_7[0]  # pyright: ignore[reportGeneralTypeIssues]  #616 (line in Coconut source)
            _coconut_case_g_0 = _coconut_case_item_7[1]  # pyright: ignore[reportGeneralTypeIssues]  #616 (line in Coconut source)
            _coconut_case_b_0 = _coconut_case_item_7[2]  # pyright: ignore[reportGeneralTypeIssues]  #616 (line in Coconut source)
            return [_coconut_case_r_0, _coconut_case_g_0, _coconut_case_b_0, [top,] * len(_coconut_case_r_0)]  #616 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((planes,)))  #617 (line in Coconut source)
        _coconut_case_item_8 = planes  #617 (line in Coconut source)
        if space == "RGB" and to == "Y" and _coconut.bool():  #617 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_8, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_8, (_coconut.str, _coconut.bytes))  #617 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_8) == 3  #617 (line in Coconut source)
            _coconut_case_r_1 = _coconut_case_item_8[0]  # pyright: ignore[reportGeneralTypeIssues]  #617 (line in Coconut source)
            _coconut_case_g_1 = _coconut_case_item_8[1]  # pyright: ignore[reportGeneralTypeIssues]  #617 (line in Coconut source)
            _coconut_case_b_1 = _coconut_case_item_8[2]  # pyright: ignore[reportGeneralTypeIssues]  #617 (line in Coconut source)
            return [[_luma(top, *px) for px in zip(_coconut_case_r_1, _coconut_case_g_1, _coconut_case_b_1)],]  #617 (line in Coconut source)
        if space == "RGB" and to == "YA":  #618 (line in Coconut source)
            return [*_moved("RGB", "Y", top, planes), [top,] * len(planes[0])]  #619 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((planes,)))  #621 (line in Coconut source)
        _coconut_case_item_9 = planes  #621 (line in Coconut source)
        if space == "RGB" and to == "CMYK" and _coconut.bool():  #621 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_9, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_9, (_coconut.str, _coconut.bytes))  #621 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_9) == 3  #621 (line in Coconut source)
            _coconut_case_r_2 = _coconut_case_item_9[0]  # pyright: ignore[reportGeneralTypeIssues]  #621 (line in Coconut source)
            _coconut_case_g_2 = _coconut_case_item_9[1]  # pyright: ignore[reportGeneralTypeIssues]  #621 (line in Coconut source)
            _coconut_case_b_2 = _coconut_case_item_9[2]  # pyright: ignore[reportGeneralTypeIssues]  #621 (line in Coconut source)
            return ((_planes_of)([_rgb_to_cmyk(top, *px) for px in zip(_coconut_case_r_2, _coconut_case_g_2, _coconut_case_b_2)]))  #622 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((planes,)))  #624 (line in Coconut source)
        _coconut_case_item_10 = planes  #624 (line in Coconut source)
        if space == "RGB" and to == "YCbCr" and _coconut.bool():  #624 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_10, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_10, (_coconut.str, _coconut.bytes))  #624 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_10) == 3  #624 (line in Coconut source)
            _coconut_case_r_3 = _coconut_case_item_10[0]  # pyright: ignore[reportGeneralTypeIssues]  #624 (line in Coconut source)
            _coconut_case_g_3 = _coconut_case_item_10[1]  # pyright: ignore[reportGeneralTypeIssues]  #624 (line in Coconut source)
            _coconut_case_b_3 = _coconut_case_item_10[2]  # pyright: ignore[reportGeneralTypeIssues]  #624 (line in Coconut source)
            return ((_planes_of)([_rgb_to_ycbcr(*px) for px in zip(_coconut_case_r_3, _coconut_case_g_3, _coconut_case_b_3)]))  #625 (line in Coconut source)
        if space == "RGB" and to == "YCbCrK":  #627 (line in Coconut source)
            [*_coconut_where_colors_0, _coconut_where_k_0] = _moved("RGB", "CMYK", top, planes)  #630 (line in Coconut source)
            return [*_moved("RGB", "YCbCr", top, [[top - x for x in plane] for plane in _coconut_where_colors_0]), _coconut_where_k_0]  #628 (line in Coconut source)

        _coconut.must_not_be_text(_coconut.matched_text((planes,)))  #631 (line in Coconut source)
        _coconut_case_item_11 = planes  #631 (line in Coconut source)
        if space == "RGBA" and to == "YA" and _coconut.bool():  #631 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_11, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_11, (_coconut.str, _coconut.bytes))  #631 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_11) == 4  #631 (line in Coconut source)
            _coconut_case_r_4 = _coconut_case_item_11[0]  # pyright: ignore[reportGeneralTypeIssues]  #631 (line in Coconut source)
            _coconut_case_g_4 = _coconut_case_item_11[1]  # pyright: ignore[reportGeneralTypeIssues]  #631 (line in Coconut source)
            _coconut_case_b_4 = _coconut_case_item_11[2]  # pyright: ignore[reportGeneralTypeIssues]  #631 (line in Coconut source)
            _coconut_case_a_1 = _coconut_case_item_11[3]  # pyright: ignore[reportGeneralTypeIssues]  #631 (line in Coconut source)
            return [*_moved("RGB", "Y", top, [_coconut_case_r_4, _coconut_case_g_4, _coconut_case_b_4]), _coconut_case_a_1]  #631 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((planes,)))  #632 (line in Coconut source)
        _coconut_case_item_12 = planes  #632 (line in Coconut source)
        if space == "RGBA" and _coconut.bool():  #632 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_12, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_12, (_coconut.str, _coconut.bytes))  #632 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_12) == 4  #632 (line in Coconut source)
            _coconut_case_r_5 = _coconut_case_item_12[0]  # pyright: ignore[reportGeneralTypeIssues]  #632 (line in Coconut source)
            _coconut_case_g_5 = _coconut_case_item_12[1]  # pyright: ignore[reportGeneralTypeIssues]  #632 (line in Coconut source)
            _coconut_case_b_5 = _coconut_case_item_12[2]  # pyright: ignore[reportGeneralTypeIssues]  #632 (line in Coconut source)
            return _moved("RGB", to, top, [_coconut_case_r_5, _coconut_case_g_5, _coconut_case_b_5])  #632 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((planes,)))  #633 (line in Coconut source)
        _coconut_case_item_13 = planes  #633 (line in Coconut source)
        if space == "YCbCr" and to == "Y" and _coconut.bool():  #633 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_13, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_13, (_coconut.str, _coconut.bytes))  #633 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_13) == 3  #633 (line in Coconut source)
            _coconut_case_y_6 = _coconut_case_item_13[0]  # pyright: ignore[reportGeneralTypeIssues]  #633 (line in Coconut source)
            return [_coconut_case_y_6,]  #633 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((planes,)))  #634 (line in Coconut source)
        _coconut_case_item_14 = planes  #634 (line in Coconut source)
        if space == "YCbCr" and to == "RGB" and _coconut.bool():  #634 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_14, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_14, (_coconut.str, _coconut.bytes))  #634 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_14) == 3  #634 (line in Coconut source)
            _coconut_case_y_7 = _coconut_case_item_14[0]  # pyright: ignore[reportGeneralTypeIssues]  #634 (line in Coconut source)
            _coconut_case_cb_0 = _coconut_case_item_14[1]  # pyright: ignore[reportGeneralTypeIssues]  #634 (line in Coconut source)
            _coconut_case_cr_0 = _coconut_case_item_14[2]  # pyright: ignore[reportGeneralTypeIssues]  #634 (line in Coconut source)
            return [[_CLAMPED[l + _CR_TO_R[c]] for l, c in zip(_coconut_case_y_7, _coconut_case_cr_0)], [  #635 (line in Coconut source)
                    _CLAMPED[l + ((_CB_TO_G[c] + _CR_TO_G[d]) >> 16)]  #637 (line in Coconut source)
                    for l, c, d in zip(_coconut_case_y_7, _coconut_case_cb_0, _coconut_case_cr_0)],  #638 (line in Coconut source)
                [_CLAMPED[l + _CB_TO_B[c]] for l, c in zip(_coconut_case_y_7, _coconut_case_cb_0)]]  #640 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((planes,)))  #642 (line in Coconut source)
        _coconut_case_item_15 = planes  #642 (line in Coconut source)
        if space == "YCbCrK" and to == "CMYK" and _coconut.bool():  #642 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_15, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_15, (_coconut.str, _coconut.bytes))  #642 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_15) == 4  #642 (line in Coconut source)
            _coconut_case_y_8 = _coconut_case_item_15[0]  # pyright: ignore[reportGeneralTypeIssues]  #642 (line in Coconut source)
            _coconut_case_cb_1 = _coconut_case_item_15[1]  # pyright: ignore[reportGeneralTypeIssues]  #642 (line in Coconut source)
            _coconut_case_cr_1 = _coconut_case_item_15[2]  # pyright: ignore[reportGeneralTypeIssues]  #642 (line in Coconut source)
            _coconut_case_k_0 = _coconut_case_item_15[3]  # pyright: ignore[reportGeneralTypeIssues]  #642 (line in Coconut source)
            return [*([top - x for x in plane]  #644 (line in Coconut source)
                    for plane in zip(*(_ycbcr_to_rgb_f(*px) for px in zip(_coconut_case_y_8, _coconut_case_cb_1, _coconut_case_cr_1)))), _coconut_case_k_0]  #645 (line in Coconut source)
        if space == "YCbCrK":  #649 (line in Coconut source)
            return _moved(  #649 (line in Coconut source)
                "CMYK", to, top, _moved("YCbCrK", "CMYK", top, planes))  #650 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((planes,)))  #652 (line in Coconut source)
        _coconut_case_item_16 = planes  #652 (line in Coconut source)
        if space == "CMYK" and to == "RGB" and _coconut.bool():  #652 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_16, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_16, (_coconut.str, _coconut.bytes))  #652 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_16) == 4  #652 (line in Coconut source)
            _coconut_case_c_0 = _coconut_case_item_16[0]  # pyright: ignore[reportGeneralTypeIssues]  #652 (line in Coconut source)
            m = _coconut_case_item_16[1]  # pyright: ignore[reportGeneralTypeIssues]  #652 (line in Coconut source)
            _coconut_case_y_9 = _coconut_case_item_16[2]  # pyright: ignore[reportGeneralTypeIssues]  #652 (line in Coconut source)
            _coconut_case_k_1 = _coconut_case_item_16[3]  # pyright: ignore[reportGeneralTypeIssues]  #652 (line in Coconut source)
            return [[(top - x) * (top - dark) // top for x, dark in zip(plane, _coconut_case_k_1)]  #653 (line in Coconut source)
                for plane in (_coconut_case_c_0, m, _coconut_case_y_9)]  #654 (line in Coconut source)
        return _moved(  #656 (line in Coconut source)
            "RGB", to, top, _moved(space, "RGB", top, planes))  #657 (line in Coconut source)


else:  #606 (line in Coconut source)
    @_coconut_tco  #606 (line in Coconut source)
    @_coconut_match_params('0 space, to, top, planes', {"space": 'str', "to": 'str', "top": 'int', "planes": '_Planes', "return": '_Planes'})  #606 (line in Coconut source)
    def _moved(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #606 (line in Coconut source)
        """Planes of components in another color space, where top is as bright as they can be."""  #606 (line in Coconut source)
        def _coconut_mock_0(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #606 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #606 (line in Coconut source)
        while True:  #606 (line in Coconut source)

            _coconut_match_check_5 = False  # type: _coconut.bool  #606 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #606 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #606 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #606 (line in Coconut source)
            if not _coconut_match_check_5:  #609 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #609 (line in Coconut source)
                if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ("space" not in _coconut_match_kwargs) and ("to" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("planes" in _coconut_match_kwargs)):  #609 (line in Coconut source)
                    _coconut_match_set_name_space = _coconut_match_args[0]  #609 (line in Coconut source)
                    _coconut_match_set_name_to = _coconut_match_args[1]  #609 (line in Coconut source)
                    _coconut_match_temp_36 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("planes")  #609 (line in Coconut source)
                    _coconut_match_set_name_planes = _coconut_match_temp_36  #609 (line in Coconut source)
                    if not _coconut_match_kwargs:  #609 (line in Coconut source)
                        _coconut_match_check_5 = True  #609 (line in Coconut source)
                if _coconut_match_check_5:  #609 (line in Coconut source)
                    space = _coconut_match_set_name_space  #609 (line in Coconut source)
                    to = _coconut_match_set_name_to  #609 (line in Coconut source)
                    planes = _coconut_match_set_name_planes  #609 (line in Coconut source)
                    if space == to:  #609 (line in Coconut source)

                        return planes  #609 (line in Coconut source)
                    else:  #609 (line in Coconut source)
                        _coconut_match_check_5 = False  #609 (line in Coconut source)

            if not _coconut_match_check_5:  #610 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #610 (line in Coconut source)
                if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("top" not in _coconut_match_kwargs):  #610 (line in Coconut source)
                    if (_coconut_match_args[0] == "Y") and (_coconut_match_args[1] == "YA"):  #610 (line in Coconut source)
                        _coconut_match_set_name_top = _coconut_match_args[2]  #610 (line in Coconut source)
                        _coconut_match_temp_37 = _coconut_match_args[3]  #610 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_37, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_37, _coconut.list) or _coconut.isinstance(_coconut_match_temp_37, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_37, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_37) == 1):  #610 (line in Coconut source)
                            _coconut_match_set_name_y = _coconut_match_temp_37[0]  #610 (line in Coconut source)
                            if not _coconut_match_kwargs:  #610 (line in Coconut source)
                                _coconut_match_check_5 = True  #610 (line in Coconut source)
                if _coconut_match_check_5:  #610 (line in Coconut source)
                    top = _coconut_match_set_name_top  #610 (line in Coconut source)
                    y = _coconut_match_set_name_y  #610 (line in Coconut source)
                    if _coconut_match_check_5 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_37, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_37, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_37, _coconut.str_like_types)):  #610 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case("Y", "YA", top, [y])\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #610 (line in Coconut source)

                    return [y, [top,] * len(y)]  #610 (line in Coconut source)

            if not _coconut_match_check_5:  #611 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #611 (line in Coconut source)
                if _coconut_match_args_len == 4:  #611 (line in Coconut source)
                    if (_coconut_match_args[0] == "Y") and (_coconut_match_args[1] == "RGB"):  #611 (line in Coconut source)
                        _coconut_match_temp_38 = _coconut_match_args[3]  #611 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_38, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_38, _coconut.list) or _coconut.isinstance(_coconut_match_temp_38, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_38, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_38) == 1):  #611 (line in Coconut source)
                            _coconut_match_set_name_y = _coconut_match_temp_38[0]  #611 (line in Coconut source)
                            if not _coconut_match_kwargs:  #611 (line in Coconut source)
                                _coconut_match_check_5 = True  #611 (line in Coconut source)
                if _coconut_match_check_5:  #611 (line in Coconut source)
                    y = _coconut_match_set_name_y  #611 (line in Coconut source)
                    if _coconut_match_check_5 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_38, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_38, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_38, _coconut.str_like_types)):  #611 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case("Y", "RGB", _, [y])\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #611 (line in Coconut source)

                    return [y, y, y]  #611 (line in Coconut source)

            if not _coconut_match_check_5:  #612 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #612 (line in Coconut source)
                if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("top" not in _coconut_match_kwargs):  #612 (line in Coconut source)
                    if (_coconut_match_args[0] == "Y") and (_coconut_match_args[1] == "RGBA"):  #612 (line in Coconut source)
                        _coconut_match_set_name_top = _coconut_match_args[2]  #612 (line in Coconut source)
                        _coconut_match_temp_39 = _coconut_match_args[3]  #612 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_39, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_39, _coconut.list) or _coconut.isinstance(_coconut_match_temp_39, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_39, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_39) == 1):  #612 (line in Coconut source)
                            _coconut_match_set_name_y = _coconut_match_temp_39[0]  #612 (line in Coconut source)
                            if not _coconut_match_kwargs:  #612 (line in Coconut source)
                                _coconut_match_check_5 = True  #612 (line in Coconut source)
                if _coconut_match_check_5:  #612 (line in Coconut source)
                    top = _coconut_match_set_name_top  #612 (line in Coconut source)
                    y = _coconut_match_set_name_y  #612 (line in Coconut source)
                    if _coconut_match_check_5 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_39, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_39, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_39, _coconut.str_like_types)):  #612 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case("Y", "RGBA", top, [y])\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #612 (line in Coconut source)

                    return [y, y, y, [top,] * len(y)]  #612 (line in Coconut source)

            if not _coconut_match_check_5:  #613 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #613 (line in Coconut source)
                if _coconut_match_args_len == 4:  #613 (line in Coconut source)
                    if (_coconut_match_args[0] == "YA") and (_coconut_match_args[1] == "Y"):  #613 (line in Coconut source)
                        _coconut_match_temp_40 = _coconut_match_args[3]  #613 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_40, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_40, _coconut.list) or _coconut.isinstance(_coconut_match_temp_40, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_40, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_40) == 2):  #613 (line in Coconut source)
                            _coconut_match_set_name_y = _coconut_match_temp_40[0]  #613 (line in Coconut source)
                            if not _coconut_match_kwargs:  #613 (line in Coconut source)
                                _coconut_match_check_5 = True  #613 (line in Coconut source)
                if _coconut_match_check_5:  #613 (line in Coconut source)
                    y = _coconut_match_set_name_y  #613 (line in Coconut source)
                    if _coconut_match_check_5 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_40, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_40, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_40, _coconut.str_like_types)):  #613 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case("YA", "Y", _, [y, _])\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #613 (line in Coconut source)

                    return [y,]  #613 (line in Coconut source)

            if not _coconut_match_check_5:  #614 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #614 (line in Coconut source)
                if _coconut_match_args_len == 4:  #614 (line in Coconut source)
                    if (_coconut_match_args[0] == "YA") and (_coconut_match_args[1] == "RGBA"):  #614 (line in Coconut source)
                        _coconut_match_temp_41 = _coconut_match_args[3]  #614 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_41, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_41, _coconut.list) or _coconut.isinstance(_coconut_match_temp_41, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_41, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_41) == 2):  #614 (line in Coconut source)
                            _coconut_match_set_name_y = _coconut_match_temp_41[0]  #614 (line in Coconut source)
                            _coconut_match_set_name_a = _coconut_match_temp_41[1]  #614 (line in Coconut source)
                            if not _coconut_match_kwargs:  #614 (line in Coconut source)
                                _coconut_match_check_5 = True  #614 (line in Coconut source)
                if _coconut_match_check_5:  #614 (line in Coconut source)
                    y = _coconut_match_set_name_y  #614 (line in Coconut source)
                    a = _coconut_match_set_name_a  #614 (line in Coconut source)
                    if _coconut_match_check_5 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_41, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_41, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_41, _coconut.str_like_types)):  #614 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case("YA", "RGBA", _, [y, a])\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #614 (line in Coconut source)

                    return [y, y, y, a]  #614 (line in Coconut source)

            if not _coconut_match_check_5:  #615 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #615 (line in Coconut source)
                if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("to" not in _coconut_match_kwargs) and ("top" not in _coconut_match_kwargs):  #615 (line in Coconut source)
                    if _coconut_match_args[0] == "YA":  #615 (line in Coconut source)
                        _coconut_match_set_name_to = _coconut_match_args[1]  #615 (line in Coconut source)
                        _coconut_match_set_name_top = _coconut_match_args[2]  #615 (line in Coconut source)
                        _coconut_match_temp_42 = _coconut_match_args[3]  #615 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_42, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_42, _coconut.list) or _coconut.isinstance(_coconut_match_temp_42, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_42, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_42) == 2):  #615 (line in Coconut source)
                            _coconut_match_set_name_y = _coconut_match_temp_42[0]  #615 (line in Coconut source)
                            if not _coconut_match_kwargs:  #615 (line in Coconut source)
                                _coconut_match_check_5 = True  #615 (line in Coconut source)
                if _coconut_match_check_5:  #615 (line in Coconut source)
                    to = _coconut_match_set_name_to  #615 (line in Coconut source)
                    top = _coconut_match_set_name_top  #615 (line in Coconut source)
                    y = _coconut_match_set_name_y  #615 (line in Coconut source)
                    if _coconut_match_check_5 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_42, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_42, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_42, _coconut.str_like_types)):  #615 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case("YA", to, top, [y, _])\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #615 (line in Coconut source)

                    try:  #615 (line in Coconut source)
                        _coconut_tre_check_0 = _moved is _coconut_recursive_func_0  #615 (line in Coconut source)
                    except _coconut.NameError:  #615 (line in Coconut source)
                        _coconut_tre_check_0 = False  #615 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #615 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0("Y", to, top, [y,])  #615 (line in Coconut source)
                        continue  #615 (line in Coconut source)
                    else:  #615 (line in Coconut source)
                        return _coconut_tail_call_of(_moved)("Y", to, top, [y,])  #615 (line in Coconut source)


            if not _coconut_match_check_5:  #616 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #616 (line in Coconut source)
                if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("top" not in _coconut_match_kwargs):  #616 (line in Coconut source)
                    if (_coconut_match_args[0] == "RGB") and (_coconut_match_args[1] == "RGBA"):  #616 (line in Coconut source)
                        _coconut_match_set_name_top = _coconut_match_args[2]  #616 (line in Coconut source)
                        _coconut_match_temp_43 = _coconut_match_args[3]  #616 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_43, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_43, _coconut.list) or _coconut.isinstance(_coconut_match_temp_43, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_43, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_43) == 3):  #616 (line in Coconut source)
                            _coconut_match_set_name_r = _coconut_match_temp_43[0]  #616 (line in Coconut source)
                            _coconut_match_set_name_g = _coconut_match_temp_43[1]  #616 (line in Coconut source)
                            _coconut_match_set_name_b = _coconut_match_temp_43[2]  #616 (line in Coconut source)
                            if not _coconut_match_kwargs:  #616 (line in Coconut source)
                                _coconut_match_check_5 = True  #616 (line in Coconut source)
                if _coconut_match_check_5:  #616 (line in Coconut source)
                    top = _coconut_match_set_name_top  #616 (line in Coconut source)
                    r = _coconut_match_set_name_r  #616 (line in Coconut source)
                    g = _coconut_match_set_name_g  #616 (line in Coconut source)
                    b = _coconut_match_set_name_b  #616 (line in Coconut source)
                    if _coconut_match_check_5 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_43, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_43, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_43, _coconut.str_like_types)):  #616 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case("RGB", "RGBA", top, [r, g, b])\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #616 (line in Coconut source)

                    return [r, g, b, [top,] * len(r)]  #616 (line in Coconut source)

            if not _coconut_match_check_5:  #617 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #617 (line in Coconut source)
                if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("top" not in _coconut_match_kwargs):  #617 (line in Coconut source)
                    if (_coconut_match_args[0] == "RGB") and (_coconut_match_args[1] == "Y"):  #617 (line in Coconut source)
                        _coconut_match_set_name_top = _coconut_match_args[2]  #617 (line in Coconut source)
                        _coconut_match_temp_44 = _coconut_match_args[3]  #617 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_44, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_44, _coconut.list) or _coconut.isinstance(_coconut_match_temp_44, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_44, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_44) == 3):  #617 (line in Coconut source)
                            _coconut_match_set_name_r = _coconut_match_temp_44[0]  #617 (line in Coconut source)
                            _coconut_match_set_name_g = _coconut_match_temp_44[1]  #617 (line in Coconut source)
                            _coconut_match_set_name_b = _coconut_match_temp_44[2]  #617 (line in Coconut source)
                            if not _coconut_match_kwargs:  #617 (line in Coconut source)
                                _coconut_match_check_5 = True  #617 (line in Coconut source)
                if _coconut_match_check_5:  #617 (line in Coconut source)
                    top = _coconut_match_set_name_top  #617 (line in Coconut source)
                    r = _coconut_match_set_name_r  #617 (line in Coconut source)
                    g = _coconut_match_set_name_g  #617 (line in Coconut source)
                    b = _coconut_match_set_name_b  #617 (line in Coconut source)
                    if _coconut_match_check_5 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_44, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_44, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_44, _coconut.str_like_types)):  #617 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case("RGB", "Y", top, [r, g, b])\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #617 (line in Coconut source)

                    return [[_luma(top, *px) for px in zip(r, g, b)],]  #617 (line in Coconut source)

            if not _coconut_match_check_5:  #618 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #618 (line in Coconut source)
                if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 2) != ("top" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("planes" in _coconut_match_kwargs)):  #618 (line in Coconut source)
                    if (_coconut_match_args[0] == "RGB") and (_coconut_match_args[1] == "YA"):  #618 (line in Coconut source)
                        _coconut_match_temp_45 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("top")  #618 (line in Coconut source)
                        _coconut_match_temp_46 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("planes")  #618 (line in Coconut source)
                        _coconut_match_set_name_top = _coconut_match_temp_45  #618 (line in Coconut source)
                        _coconut_match_set_name_planes = _coconut_match_temp_46  #618 (line in Coconut source)
                        if not _coconut_match_kwargs:  #618 (line in Coconut source)
                            _coconut_match_check_5 = True  #618 (line in Coconut source)
                if _coconut_match_check_5:  #618 (line in Coconut source)
                    top = _coconut_match_set_name_top  #618 (line in Coconut source)
                    planes = _coconut_match_set_name_planes  #618 (line in Coconut source)

                    return [*_moved("RGB", "Y", top, planes), [top,] * len(planes[0])]  #619 (line in Coconut source)

            if not _coconut_match_check_5:  #621 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #621 (line in Coconut source)
                if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("top" not in _coconut_match_kwargs):  #621 (line in Coconut source)
                    if (_coconut_match_args[0] == "RGB") and (_coconut_match_args[1] == "CMYK"):  #621 (line in Coconut source)
                        _coconut_match_set_name_top = _coconut_match_args[2]  #621 (line in Coconut source)
                        _coconut_match_temp_47 = _coconut_match_args[3]  #621 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_47, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_47, _coconut.list) or _coconut.isinstance(_coconut_match_temp_47, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_47, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_47) == 3):  #621 (line in Coconut source)
                            _coconut_match_set_name_r = _coconut_match_temp_47[0]  #621 (line in Coconut source)
                            _coconut_match_set_name_g = _coconut_match_temp_47[1]  #621 (line in Coconut source)
                            _coconut_match_set_name_b = _coconut_match_temp_47[2]  #621 (line in Coconut source)
                            if not _coconut_match_kwargs:  #621 (line in Coconut source)
                                _coconut_match_check_5 = True  #621 (line in Coconut source)
                if _coconut_match_check_5:  #621 (line in Coconut source)
                    top = _coconut_match_set_name_top  #621 (line in Coconut source)
                    r = _coconut_match_set_name_r  #621 (line in Coconut source)
                    g = _coconut_match_set_name_g  #621 (line in Coconut source)
                    b = _coconut_match_set_name_b  #621 (line in Coconut source)
                    if _coconut_match_check_5 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_47, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_47, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_47, _coconut.str_like_types)):  #621 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case("RGB", "CMYK", top, [r, g, b])\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #621 (line in Coconut source)

                    return _coconut_tail_call_of((_planes_of))([_rgb_to_cmyk(top, *px) for px in zip(r, g, b)])  #622 (line in Coconut source)

            if not _coconut_match_check_5:  #624 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #624 (line in Coconut source)
                if _coconut_match_args_len == 4:  #624 (line in Coconut source)
                    if (_coconut_match_args[0] == "RGB") and (_coconut_match_args[1] == "YCbCr"):  #624 (line in Coconut source)
                        _coconut_match_temp_48 = _coconut_match_args[3]  #624 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_48, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_48, _coconut.list) or _coconut.isinstance(_coconut_match_temp_48, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_48, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_48) == 3):  #624 (line in Coconut source)
                            _coconut_match_set_name_r = _coconut_match_temp_48[0]  #624 (line in Coconut source)
                            _coconut_match_set_name_g = _coconut_match_temp_48[1]  #624 (line in Coconut source)
                            _coconut_match_set_name_b = _coconut_match_temp_48[2]  #624 (line in Coconut source)
                            if not _coconut_match_kwargs:  #624 (line in Coconut source)
                                _coconut_match_check_5 = True  #624 (line in Coconut source)
                if _coconut_match_check_5:  #624 (line in Coconut source)
                    r = _coconut_match_set_name_r  #624 (line in Coconut source)
                    g = _coconut_match_set_name_g  #624 (line in Coconut source)
                    b = _coconut_match_set_name_b  #624 (line in Coconut source)
                    if _coconut_match_check_5 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_48, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_48, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_48, _coconut.str_like_types)):  #624 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case("RGB", "YCbCr", _, [r, g, b])\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #624 (line in Coconut source)

                    return _coconut_tail_call_of((_planes_of))([_rgb_to_ycbcr(*px) for px in zip(r, g, b)])  #625 (line in Coconut source)

            if not _coconut_match_check_5:  #627 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #627 (line in Coconut source)
                if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 2) != ("top" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("planes" in _coconut_match_kwargs)):  #627 (line in Coconut source)
                    if (_coconut_match_args[0] == "RGB") and (_coconut_match_args[1] == "YCbCrK"):  #627 (line in Coconut source)
                        _coconut_match_temp_49 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("top")  #627 (line in Coconut source)
                        _coconut_match_temp_50 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("planes")  #627 (line in Coconut source)
                        _coconut_match_set_name_top = _coconut_match_temp_49  #627 (line in Coconut source)
                        _coconut_match_set_name_planes = _coconut_match_temp_50  #627 (line in Coconut source)
                        if not _coconut_match_kwargs:  #627 (line in Coconut source)
                            _coconut_match_check_5 = True  #627 (line in Coconut source)
                if _coconut_match_check_5:  #627 (line in Coconut source)
                    top = _coconut_match_set_name_top  #627 (line in Coconut source)
                    planes = _coconut_match_set_name_planes  #627 (line in Coconut source)

                    [*_coconut_where_colors_0, _coconut_where_k_0] = _moved("RGB", "CMYK", top, planes)  #630 (line in Coconut source)
                    return [*_moved("RGB", "YCbCr", top, [[top - x for x in plane] for plane in _coconut_where_colors_0]), _coconut_where_k_0]  #628 (line in Coconut source)


            if not _coconut_match_check_5:  #631 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #631 (line in Coconut source)
                if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("top" not in _coconut_match_kwargs):  #631 (line in Coconut source)
                    if (_coconut_match_args[0] == "RGBA") and (_coconut_match_args[1] == "YA"):  #631 (line in Coconut source)
                        _coconut_match_set_name_top = _coconut_match_args[2]  #631 (line in Coconut source)
                        _coconut_match_temp_51 = _coconut_match_args[3]  #631 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_51, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_51, _coconut.list) or _coconut.isinstance(_coconut_match_temp_51, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_51, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_51) == 4):  #631 (line in Coconut source)
                            _coconut_match_set_name_r = _coconut_match_temp_51[0]  #631 (line in Coconut source)
                            _coconut_match_set_name_g = _coconut_match_temp_51[1]  #631 (line in Coconut source)
                            _coconut_match_set_name_b = _coconut_match_temp_51[2]  #631 (line in Coconut source)
                            _coconut_match_set_name_a = _coconut_match_temp_51[3]  #631 (line in Coconut source)
                            if not _coconut_match_kwargs:  #631 (line in Coconut source)
                                _coconut_match_check_5 = True  #631 (line in Coconut source)
                if _coconut_match_check_5:  #631 (line in Coconut source)
                    top = _coconut_match_set_name_top  #631 (line in Coconut source)
                    r = _coconut_match_set_name_r  #631 (line in Coconut source)
                    g = _coconut_match_set_name_g  #631 (line in Coconut source)
                    b = _coconut_match_set_name_b  #631 (line in Coconut source)
                    a = _coconut_match_set_name_a  #631 (line in Coconut source)
                    if _coconut_match_check_5 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_51, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_51, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_51, _coconut.str_like_types)):  #631 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case("RGBA", "YA", top, [r, g, b, a])\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #631 (line in Coconut source)

                    return [*_moved("RGB", "Y", top, [r, g, b]), a]  #631 (line in Coconut source)

            if not _coconut_match_check_5:  #632 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #632 (line in Coconut source)
                if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("to" not in _coconut_match_kwargs) and ("top" not in _coconut_match_kwargs):  #632 (line in Coconut source)
                    if _coconut_match_args[0] == "RGBA":  #632 (line in Coconut source)
                        _coconut_match_set_name_to = _coconut_match_args[1]  #632 (line in Coconut source)
                        _coconut_match_set_name_top = _coconut_match_args[2]  #632 (line in Coconut source)
                        _coconut_match_temp_52 = _coconut_match_args[3]  #632 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_52, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_52, _coconut.list) or _coconut.isinstance(_coconut_match_temp_52, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_52, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_52) == 4):  #632 (line in Coconut source)
                            _coconut_match_set_name_r = _coconut_match_temp_52[0]  #632 (line in Coconut source)
                            _coconut_match_set_name_g = _coconut_match_temp_52[1]  #632 (line in Coconut source)
                            _coconut_match_set_name_b = _coconut_match_temp_52[2]  #632 (line in Coconut source)
                            if not _coconut_match_kwargs:  #632 (line in Coconut source)
                                _coconut_match_check_5 = True  #632 (line in Coconut source)
                if _coconut_match_check_5:  #632 (line in Coconut source)
                    to = _coconut_match_set_name_to  #632 (line in Coconut source)
                    top = _coconut_match_set_name_top  #632 (line in Coconut source)
                    r = _coconut_match_set_name_r  #632 (line in Coconut source)
                    g = _coconut_match_set_name_g  #632 (line in Coconut source)
                    b = _coconut_match_set_name_b  #632 (line in Coconut source)
                    if _coconut_match_check_5 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_52, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_52, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_52, _coconut.str_like_types)):  #632 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case("RGBA", to, top, [r, g, b, _])\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #632 (line in Coconut source)

                    try:  #632 (line in Coconut source)
                        _coconut_tre_check_0 = _moved is _coconut_recursive_func_0  #632 (line in Coconut source)
                    except _coconut.NameError:  #632 (line in Coconut source)
                        _coconut_tre_check_0 = False  #632 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #632 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0("RGB", to, top, [r, g, b])  #632 (line in Coconut source)
                        continue  #632 (line in Coconut source)
                    else:  #632 (line in Coconut source)
                        return _coconut_tail_call_of(_moved)("RGB", to, top, [r, g, b])  #632 (line in Coconut source)


            if not _coconut_match_check_5:  #633 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #633 (line in Coconut source)
                if _coconut_match_args_len == 4:  #633 (line in Coconut source)
                    if (_coconut_match_args[0] == "YCbCr") and (_coconut_match_args[1] == "Y"):  #633 (line in Coconut source)
                        _coconut_match_temp_53 = _coconut_match_args[3]  #633 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_53, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_53, _coconut.list) or _coconut.isinstance(_coconut_match_temp_53, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_53, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_53) == 3):  #633 (line in Coconut source)
                            _coconut_match_set_name_y = _coconut_match_temp_53[0]  #633 (line in Coconut source)
                            if not _coconut_match_kwargs:  #633 (line in Coconut source)
                                _coconut_match_check_5 = True  #633 (line in Coconut source)
                if _coconut_match_check_5:  #633 (line in Coconut source)
                    y = _coconut_match_set_name_y  #633 (line in Coconut source)
                    if _coconut_match_check_5 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_53, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_53, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_53, _coconut.str_like_types)):  #633 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case("YCbCr", "Y", _, [y, _, _])\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #633 (line in Coconut source)

                    return [y,]  #633 (line in Coconut source)

            if not _coconut_match_check_5:  #634 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #634 (line in Coconut source)
                if _coconut_match_args_len == 4:  #634 (line in Coconut source)
                    if (_coconut_match_args[0] == "YCbCr") and (_coconut_match_args[1] == "RGB"):  #634 (line in Coconut source)
                        _coconut_match_temp_54 = _coconut_match_args[3]  #634 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_54, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_54, _coconut.list) or _coconut.isinstance(_coconut_match_temp_54, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_54, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_54) == 3):  #634 (line in Coconut source)
                            _coconut_match_set_name_y = _coconut_match_temp_54[0]  #634 (line in Coconut source)
                            _coconut_match_set_name_cb = _coconut_match_temp_54[1]  #634 (line in Coconut source)
                            _coconut_match_set_name_cr = _coconut_match_temp_54[2]  #634 (line in Coconut source)
                            if not _coconut_match_kwargs:  #634 (line in Coconut source)
                                _coconut_match_check_5 = True  #634 (line in Coconut source)
                if _coconut_match_check_5:  #634 (line in Coconut source)
                    y = _coconut_match_set_name_y  #634 (line in Coconut source)
                    cb = _coconut_match_set_name_cb  #634 (line in Coconut source)
                    cr = _coconut_match_set_name_cr  #634 (line in Coconut source)
                    if _coconut_match_check_5 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_54, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_54, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_54, _coconut.str_like_types)):  #634 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case("YCbCr", "RGB", _, [y, cb, cr])\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #634 (line in Coconut source)

                    return [[_CLAMPED[l + _CR_TO_R[c]] for l, c in zip(y, cr)], [  #635 (line in Coconut source)
                            _CLAMPED[l + ((_CB_TO_G[c] + _CR_TO_G[d]) >> 16)]  #637 (line in Coconut source)
                            for l, c, d in zip(y, cb, cr)],  #638 (line in Coconut source)
                        [_CLAMPED[l + _CB_TO_B[c]] for l, c in zip(y, cb)]]  #640 (line in Coconut source)

            if not _coconut_match_check_5:  #642 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #642 (line in Coconut source)
                if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("top" not in _coconut_match_kwargs):  #642 (line in Coconut source)
                    if (_coconut_match_args[0] == "YCbCrK") and (_coconut_match_args[1] == "CMYK"):  #642 (line in Coconut source)
                        _coconut_match_set_name_top = _coconut_match_args[2]  #642 (line in Coconut source)
                        _coconut_match_temp_55 = _coconut_match_args[3]  #642 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_55, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_55, _coconut.list) or _coconut.isinstance(_coconut_match_temp_55, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_55, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_55) == 4):  #642 (line in Coconut source)
                            _coconut_match_set_name_y = _coconut_match_temp_55[0]  #642 (line in Coconut source)
                            _coconut_match_set_name_cb = _coconut_match_temp_55[1]  #642 (line in Coconut source)
                            _coconut_match_set_name_cr = _coconut_match_temp_55[2]  #642 (line in Coconut source)
                            _coconut_match_set_name_k = _coconut_match_temp_55[3]  #642 (line in Coconut source)
                            if not _coconut_match_kwargs:  #642 (line in Coconut source)
                                _coconut_match_check_5 = True  #642 (line in Coconut source)
                if _coconut_match_check_5:  #642 (line in Coconut source)
                    top = _coconut_match_set_name_top  #642 (line in Coconut source)
                    y = _coconut_match_set_name_y  #642 (line in Coconut source)
                    cb = _coconut_match_set_name_cb  #642 (line in Coconut source)
                    cr = _coconut_match_set_name_cr  #642 (line in Coconut source)
                    k = _coconut_match_set_name_k  #642 (line in Coconut source)
                    if _coconut_match_check_5 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_55, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_55, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_55, _coconut.str_like_types)):  #642 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case("YCbCrK", "CMYK", top, [y, cb, cr, k])\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #642 (line in Coconut source)

                    return [*([top - x for x in plane]  #644 (line in Coconut source)
                            for plane in zip(*(_ycbcr_to_rgb_f(*px) for px in zip(y, cb, cr)))),  #645 (line in Coconut source)
                        k]  #647 (line in Coconut source)

            if not _coconut_match_check_5:  #649 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #649 (line in Coconut source)
                if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 1) != ("to" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("top" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("planes" in _coconut_match_kwargs)):  #649 (line in Coconut source)
                    if _coconut_match_args[0] == "YCbCrK":  #649 (line in Coconut source)
                        _coconut_match_temp_56 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("to")  #649 (line in Coconut source)
                        _coconut_match_temp_57 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("top")  #649 (line in Coconut source)
                        _coconut_match_temp_58 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("planes")  #649 (line in Coconut source)
                        _coconut_match_set_name_to = _coconut_match_temp_56  #649 (line in Coconut source)
                        _coconut_match_set_name_top = _coconut_match_temp_57  #649 (line in Coconut source)
                        _coconut_match_set_name_planes = _coconut_match_temp_58  #649 (line in Coconut source)
                        if not _coconut_match_kwargs:  #649 (line in Coconut source)
                            _coconut_match_check_5 = True  #649 (line in Coconut source)
                if _coconut_match_check_5:  #649 (line in Coconut source)
                    to = _coconut_match_set_name_to  #649 (line in Coconut source)
                    top = _coconut_match_set_name_top  #649 (line in Coconut source)
                    planes = _coconut_match_set_name_planes  #649 (line in Coconut source)

                    return _coconut_tail_call_of(_moved)(  #649 (line in Coconut source)
                        "CMYK", to, top, _moved("YCbCrK", "CMYK", top, planes))  #650 (line in Coconut source)

            if not _coconut_match_check_5:  #652 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #652 (line in Coconut source)
                if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("top" not in _coconut_match_kwargs):  #652 (line in Coconut source)
                    if (_coconut_match_args[0] == "CMYK") and (_coconut_match_args[1] == "RGB"):  #652 (line in Coconut source)
                        _coconut_match_set_name_top = _coconut_match_args[2]  #652 (line in Coconut source)
                        _coconut_match_temp_59 = _coconut_match_args[3]  #652 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_59, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_59, _coconut.list) or _coconut.isinstance(_coconut_match_temp_59, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_59, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_59) == 4):  #652 (line in Coconut source)
                            _coconut_match_set_name_c = _coconut_match_temp_59[0]  #652 (line in Coconut source)
                            _coconut_match_set_name_m = _coconut_match_temp_59[1]  #652 (line in Coconut source)
                            _coconut_match_set_name_y = _coconut_match_temp_59[2]  #652 (line in Coconut source)
                            _coconut_match_set_name_k = _coconut_match_temp_59[3]  #652 (line in Coconut source)
                            if not _coconut_match_kwargs:  #652 (line in Coconut source)
                                _coconut_match_check_5 = True  #652 (line in Coconut source)
                if _coconut_match_check_5:  #652 (line in Coconut source)
                    top = _coconut_match_set_name_top  #652 (line in Coconut source)
                    c = _coconut_match_set_name_c  #652 (line in Coconut source)
                    m = _coconut_match_set_name_m  #652 (line in Coconut source)
                    y = _coconut_match_set_name_y  #652 (line in Coconut source)
                    k = _coconut_match_set_name_k  #652 (line in Coconut source)
                    if _coconut_match_check_5 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_59, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_59, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_59, _coconut.str_like_types)):  #652 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case("CMYK", "RGB", top, [c, m, y, k])\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #652 (line in Coconut source)

                    return [[(top - x) * (top - dark) // top for x, dark in zip(plane, k)]  #653 (line in Coconut source)
                        for plane in (c, m, y)]  #654 (line in Coconut source)

            if not _coconut_match_check_5:  #656 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #656 (line in Coconut source)
                if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len <= 4) and ((_coconut_match_args_len > 0) != ("space" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("to" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("top" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("planes" in _coconut_match_kwargs)):  #656 (line in Coconut source)
                    _coconut_match_temp_60 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("space")  #656 (line in Coconut source)
                    _coconut_match_temp_61 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("to")  #656 (line in Coconut source)
                    _coconut_match_temp_62 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("top")  #656 (line in Coconut source)
                    _coconut_match_temp_63 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("planes")  #656 (line in Coconut source)
                    _coconut_match_set_name_space = _coconut_match_temp_60  #656 (line in Coconut source)
                    _coconut_match_set_name_to = _coconut_match_temp_61  #656 (line in Coconut source)
                    _coconut_match_set_name_top = _coconut_match_temp_62  #656 (line in Coconut source)
                    _coconut_match_set_name_planes = _coconut_match_temp_63  #656 (line in Coconut source)
                    if not _coconut_match_kwargs:  #656 (line in Coconut source)
                        _coconut_match_check_5 = True  #656 (line in Coconut source)
                if _coconut_match_check_5:  #656 (line in Coconut source)
                    space = _coconut_match_set_name_space  #656 (line in Coconut source)
                    to = _coconut_match_set_name_to  #656 (line in Coconut source)
                    top = _coconut_match_set_name_top  #656 (line in Coconut source)
                    planes = _coconut_match_set_name_planes  #656 (line in Coconut source)

                    return _coconut_tail_call_of(_moved)(  #656 (line in Coconut source)
                        "RGB", to, top, _moved(space, "RGB", top, planes))  #657 (line in Coconut source)



            if _coconut_match_check_5 is False:  #606 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def _moved', _coconut_match_args, _coconut_match_kwargs)  #606 (line in Coconut source)
            return None  #606 (line in Coconut source)

    _coconut_recursive_func_0 = _moved  #606 (line in Coconut source)



def _planes_of(pxs: _coconut.typing.Iterable[T.Any]) -> _Planes:  #661 (line in Coconut source)
    return [*zip(*pxs),]  #661 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_planes_of)  #661 (line in Coconut source)


def _luma(top: int, r: T.Any, g: T.Any, b: T.Any) -> T.Any:  #664 (line in Coconut source)
    return 0.3 * r + 0.59 * g + 0.11 * b if top == 1 else (30 * r + 59 * g + 11 * b) // 100  #665 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_luma)  #664 (line in Coconut source)


def _rgb_to_cmyk(top: int, r: int, g: int, b: int) -> (_coconut.typing.Tuple[int, int, int, int]):  #668 (line in Coconut source)
    brightest = max(r, g, b)  #669 (line in Coconut source)
    if brightest == 0:  #670 (line in Coconut source)
        return (0, 0, 0, top)  #671 (line in Coconut source)
    c, m, y = (top * (brightest - x) // brightest for x in (r, g, b))  #672 (line in Coconut source)
    return (c, m, y, top - brightest)  #673 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_rgb_to_cmyk)  #668 (line in Coconut source)


def _fixed(x: float) -> int:  #676 (line in Coconut source)
    return int(x * 65536 + 0.5)  #676 (line in Coconut source)


# (in 16.16 fixed point, as libjpeg does)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_fixed)  #676 (line in Coconut source)


_HALF = 1 << 15  #680 (line in Coconut source)
_CR_TO_R = [(_fixed(1.402) * x + _HALF) >> 16 for x in range(-128, 128)]  #681 (line in Coconut source)
_CB_TO_B = [(_fixed(1.772) * x + _HALF) >> 16 for x in range(-128, 128)]  #682 (line in Coconut source)
_CR_TO_G = [-_fixed(0.71414) * x for x in range(-128, 128)]  #683 (line in Coconut source)
_CB_TO_G = [-_fixed(0.34414) * x + _HALF for x in range(-128, 128)]  #684 (line in Coconut source)
# (indexed from the end if negative)
_CLAMPED = bytes(range(256)) + bytes([255,] * 256) + bytes(256)  #686 (line in Coconut source)


def _rgb_to_ycbcr(r: int, g: int, b: int) -> (_coconut.typing.Tuple[int, int, int]):  #689 (line in Coconut source)
    return ((_fixed(0.299) * r + _fixed(0.587) * g + _fixed(0.114) * b + _HALF) >> 16,  #690 (line in Coconut source)
        (-_fixed(0.16874) * r - _fixed(0.33126) * g + _fixed(0.5) * b + _MIDDLE) >> 16,  #691 (line in Coconut source)
        (_fixed(0.5) * r - _fixed(0.41869) * g - _fixed(0.08131) * b + _MIDDLE) >> 16)  #692 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_rgb_to_ycbcr)  #689 (line in Coconut source)


_MIDDLE = (128 << 16) + _HALF - 1  #696 (line in Coconut source)


def _ycbcr_to_rgb_f(y: int, cb: int, cr: int) -> (_coconut.typing.Tuple[int, int, int]):  #699 (line in Coconut source)
    return (_clamped(y + 1.402 * cr - 179.456),  #700 (line in Coconut source)
        _clamped(y - 0.3441363 * cb - 0.71413636 * cr + 135.4589),  #701 (line in Coconut source)
        _clamped(y + 1.772 * cb - 226.816))  #702 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_ycbcr_to_rgb_f)  #699 (line in Coconut source)


def _clamped(x: float) -> int:  #706 (line in Coconut source)
    return round(max(0, min(255, x)))  #706 (line in Coconut source)


# High dynamic range:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_clamped)  #706 (line in Coconut source)


@_coconut_tco  #712 (line in Coconut source)
def gammaCorrection(gamma: float, img: Image[T.Any]) -> Image[T.Any]:  #712 (line in Coconut source)
    """
    gammaCorrection :: PixelF -> Image PixelRGBF -> Image PixelRGBF
    -- gamma should be from 0.5 to 3
    """  #716 (line in Coconut source)
    return _coconut_tail_call_of(_with_data)(img, (x**(1 / gamma) for x in img.imageData))  #717 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(gammaCorrection)  #712 (line in Coconut source)


@_coconut_tco  #720 (line in Coconut source)
def toneMapping(exposure: float, img: Image[T.Any]) -> Image[T.Any]:  #720 (line in Coconut source)
    """
    toneMapping :: PixelF -> Image PixelRGBF -> Image PixelRGBF
    -- makes the brightest pixel fit
    """  #724 (line in Coconut source)
    brightest = max(0, 0, *extractLumaPlane(img).imageData)  #725 (line in Coconut source)
    scale = exposure * (exposure / brightest + 1) / (exposure + 1)  #726 (line in Coconut source)
    return _coconut_tail_call_of(_with_data)(img, (x * scale for x in img.imageData))  #727 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toneMapping)  #720 (line in Coconut source)


def _with_data(img: Image[T.Any], components: _coconut.typing.Iterable[T.Any]) -> Image[T.Any]:  #730 (line in Coconut source)
    return Image(  #731 (line in Coconut source)
        img.imageWidth,  #732 (line in Coconut source)
        img.imageHeight,  #733 (line in Coconut source)
        _packed(_KINDS[img.pixelType][1], components),  #734 (line in Coconut source)
        img.pixelType)  #735 (line in Coconut source)


# Any type of image:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_data)  #730 (line in Coconut source)


@_coconut_tco  #742 (line in Coconut source)
def _each_pixel(func: _coconut.typing.Callable[[(_coconut.typing.Tuple[int, int]), T.Any], T.Any], img: Image[T.Any]) -> T.Any:  #742 (line in Coconut source)
    _coconut_where_places_0 = list(zip(_places(img.imageWidth, img.imageHeight), pixels(img)))  #747 (line in Coconut source)
    @_coconut_tco  #748 (line in Coconut source)
    @_coconut_match_params('1 _coconut_match_arg_0')  #748 (line in Coconut source)
    def _coconut_lambda_4(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #748 (line in Coconut source)
        if TYPE_CHECKING:  #748 (line in Coconut source)
            _coconut_match_set_name_place = _coconut_sentinel  #748 (line in Coconut source)
            _coconut_match_set_name_px = _coconut_sentinel  #748 (line in Coconut source)
            place = _coconut_sentinel  #748 (line in Coconut source)
            px = _coconut_sentinel  #748 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #748 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #748 (line in Coconut source)
        if not (_coconut_match_args_len == 1):  #748 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((place, px))', _coconut_match_args, _coconut_match_kwargs)  #748 (line in Coconut source)
        _coconut_match_temp_64 = _coconut_match_args[0]  #748 (line in Coconut source)
        if not (((_coconut.isinstance(_coconut_match_temp_64, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_64, _coconut.list) or _coconut.isinstance(_coconut_match_temp_64, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_64, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_64) == 2)):  #748 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((place, px))', _coconut_match_args, _coconut_match_kwargs)  #748 (line in Coconut source)
        _coconut_match_set_name_place = _coconut_match_temp_64[0]  #748 (line in Coconut source)
        _coconut_match_set_name_px = _coconut_match_temp_64[1]  #748 (line in Coconut source)
        if _coconut_match_kwargs:  #748 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((place, px))', _coconut_match_args, _coconut_match_kwargs)  #748 (line in Coconut source)
        place = _coconut_match_set_name_place  #748 (line in Coconut source)
        px = _coconut_match_set_name_px  #748 (line in Coconut source)
        if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_64, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_64, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_64, _coconut.str_like_types)):  #748 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((place, px))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #748 (line in Coconut source)
        return _coconut_tail_call_of(func)(place, px)  #748 (line in Coconut source)

    _coconut_where_at_place_0 = _coconut_lambda_4  #748 (line in Coconut source)


    #: imagePixels :: (Pixel pxa, Pixel pxb) => Traversal (Image pxa) (Image pxb) pxa pxb
    #: -- for Control.Lens
    return _coconut_tail_call_of(fmap)(_coconut_partial(  #743 (line in Coconut source)
        imageFrom, img.imageWidth, img.imageHeight, like=img.pixelType),  #744 (line in Coconut source)
        traverse(_coconut_where_at_place_0, _coconut_where_places_0))  #745 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_each_pixel)  #742 (line in Coconut source)


imagePixels: Traversal = _coconut_lambda_partial(plain, lambda k, img: _each_pixel(lambda _, px: k(px), img))  #753 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #753 (line in Coconut source)

#: imageIPixels :: (Pixel pxa, Pixel pxb) => IndexedTraversal (Int, Int) (Image pxa) (Image pxb) pxa pxb
#: -- with where each pixel is
imageIPixels: IndexedTraversal = _coconut_partial(withIndices, _each_pixel)  #757 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #757 (line in Coconut source)


_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #760 (line in Coconut source)

@_coconut_tco  #764 (line in Coconut source)
def dynamicMap(func: _coconut.typing.Callable[[Image[T.Any]], _coconut_typevar_B_0], img: Image[T.Any]) -> _coconut_typevar_B_0:  #760 (line in Coconut source)
    """
    dynamicMap :: (forall pixel. Pixel pixel => Image pixel -> a) -> DynamicImage -> a
    -- (which is only a call here)
    """  #764 (line in Coconut source)
    return _coconut_tail_call_of(func)(img)  #765 (line in Coconut source)


#: dynamicPixelMap :: (forall pixel. Pixel pixel => Image pixel -> Image pixel) -> DynamicImage -> DynamicImage
if not TYPE_CHECKING: _coconut_lazy_annotate_def(dynamicMap)  #760 (line in Coconut source)


dynamicPixelMap = dynamicMap  #769 (line in Coconut source)


# Palettes:


#: type Palette = Image PixelRGB8
#: -- whose height is 1
if TYPE_CHECKING:  #777 (line in Coconut source)
    Palette = _coconut.TypeAliasType("Palette", 'Image[PixelRGB8]')  # type: _coconut.typing.TypeAlias  #777 (line in Coconut source)
else:  #777 (line in Coconut source)
    Palette = _coconut_type_alias('Palette', 'Image[PixelRGB8]', _coconut.globals())  #777 (line in Coconut source)



class _coconut_union_PalettedImage(_coconut.union_base):  #780 (line in Coconut source)
    """
    data PalettedImage = TrueColorImage DynamicImage | PalettedRGB8 (Image Pixel8) (Palette' PixelRGB8) | …
    -- an image that may have a palette, which can have any type of pixel
    """  #784 (line in Coconut source)
    __slots__ = ()  #780 (line in Coconut source)
    if TYPE_CHECKING:  #780 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[TrueColorImage], _coconut.typing.Type[IndexedImage]], ...]]'  #780 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_PalettedImage]]'  #780 (line in Coconut source)
    else:  #780 (line in Coconut source)
        _coconut_union_variants = ('TrueColorImage', 'IndexedImage')  #780 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_PalettedImage = _coconut.class_named(_coconut_py_str('PalettedImage'))(_coconut_union_PalettedImage)  #780 (line in Coconut source)
class TrueColorImage(_coconut_union_PalettedImage, _coconut.NamedTuple("TrueColorImage", [("image", 'Image[T.Any]')]), _coconut.union_variant):  #785 (line in Coconut source)
    __slots__ = ()  #785 (line in Coconut source)
    _coconut_is_data = True  #785 (line in Coconut source)
    __match_args__ = ('image',)  #785 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #785 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #785 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #785 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #785 (line in Coconut source)
    def __eq__(self, other):  #785 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #785 (line in Coconut source)
    def __hash__(self):  #785 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #785 (line in Coconut source)
    if not TYPE_CHECKING:  #785 (line in Coconut source)
        image: Image[T.Any]  #785 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #785 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #785 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #785 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #785 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #785 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (image,) = _coconut.data_field_getters(1)  #785 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #785 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('image',))  #785 (line in Coconut source)
class IndexedImage(_coconut_union_PalettedImage, _coconut.NamedTuple("IndexedImage", [("indices", 'Image[T.Any]'), ("palette", 'Image[T.Any]')]), _coconut.union_variant):  #786 (line in Coconut source)
    __slots__ = ()  #786 (line in Coconut source)
    _coconut_is_data = True  #786 (line in Coconut source)
    __match_args__ = ('indices', 'palette')  #786 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #786 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #786 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #786 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #786 (line in Coconut source)
    def __eq__(self, other):  #786 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #786 (line in Coconut source)
    def __hash__(self):  #786 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #786 (line in Coconut source)
    if not TYPE_CHECKING:  #786 (line in Coconut source)
        indices: Image[T.Any]  #786 (line in Coconut source)
        palette: Image[T.Any]  #786 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #786 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #786 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #786 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #786 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #786 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (indices, palette,) = _coconut.data_field_getters(2)  #786 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #786 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('indices', 'palette'))  #786 (line in Coconut source)


if TYPE_CHECKING:  #780 (line in Coconut source)
    PalettedImage: _coconut.typing.TypeAlias = TrueColorImage | IndexedImage  #780 (line in Coconut source)
else:  #780 (line in Coconut source)
    _coconut_union_PalettedImage.__union_variants__ = (TrueColorImage, IndexedImage)  #780 (line in Coconut source)
    _coconut_union_PalettedImage.__union__ = _coconut_union_PalettedImage  #780 (line in Coconut source)
    PalettedImage = _coconut_union_PalettedImage  #780 (line in Coconut source)

if TYPE_CHECKING:  #789 (line in Coconut source)
    @_coconut_tco  #789 (line in Coconut source)
    def palettedToTrueColor(img: PalettedImage) -> DynamicImage:  #789 (line in Coconut source)
        """
    palettedToTrueColor :: PalettedImage -> DynamicImage
    """  #789 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #789 (line in Coconut source)
            if _coconut.isinstance(img, TrueColorImage) or _coconut.isinstance(img, IndexedImage):  #789 (line in Coconut source)
                pass  #789 (line in Coconut source)
            else:  #789 (line in Coconut source)
                _coconut.match_must_be_total(img)  #789 (line in Coconut source)
        if _coconut.isinstance(img, TrueColorImage):  #794 (line in Coconut source)
            _coconut_case_img_0 = img.image  #794 (line in Coconut source)
            return _coconut_case_img_0  #794 (line in Coconut source)
        if _coconut.isinstance(img, IndexedImage):  #795 (line in Coconut source)
            indices = img.indices  #795 (line in Coconut source)
            palette = img.palette  #795 (line in Coconut source)
            each = componentCount(palette.pixelType)  #796 (line in Coconut source)
            if palette.pixelType not in (Pixel8, PixelYA8, PixelRGB8, PixelRGBA8):  #797 (line in Coconut source)
                colors = list(pixels(palette))  #798 (line in Coconut source)
                chosen = [colors[i if i < len(colors) else 0] for i in indices.imageData]  #799 (line in Coconut source)
                return imageFrom(  #800 (line in Coconut source)
                    indices.imageWidth, indices.imageHeight, chosen, like=palette.pixelType)  #801 (line in Coconut source)
            # (indices outside of the palette are its first color)
            tables = [  #804 (line in Coconut source)
                (plane + plane[:1] * 256)[:256]  #805 (line in Coconut source)
                for plane in (palette.imageData[i::each] for i in range(each))]  #806 (line in Coconut source)
            return Image(  #808 (line in Coconut source)
                indices.imageWidth,  #809 (line in Coconut source)
                indices.imageHeight,  #810 (line in Coconut source)
                interleaved((indices.imageData.translate(table) for table in tables)),  #811 (line in Coconut source)
                palette.pixelType)  #812 (line in Coconut source)


        # Mutable images:


        raise _coconut.NotImplementedError  #789 (line in Coconut source)
else:  #789 (line in Coconut source)
    @_coconut_tco  #789 (line in Coconut source)
    @_coconut_match_params('1 img', {"img": 'PalettedImage', "return": 'DynamicImage'})  #789 (line in Coconut source)
    def palettedToTrueColor(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #789 (line in Coconut source)
        """
    palettedToTrueColor :: PalettedImage -> DynamicImage
    """  #789 (line in Coconut source)

        _coconut_match_check_6 = False  # type: _coconut.bool  #789 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #789 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #789 (line in Coconut source)
        if not _coconut_match_check_6:  #794 (line in Coconut source)
            if _coconut_match_args_len == 1:  #794 (line in Coconut source)
                _coconut_match_temp_65 = _coconut_match_args[0]  #794 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_65, TrueColorImage):  #794 (line in Coconut source)
                    _coconut_match_temp_66 = _coconut_match_temp_65 if _coconut_type(_coconut_match_temp_65) is TrueColorImage and _coconut.len(_coconut_match_temp_65) == 1 else _coconut_match_data_fields(_coconut_match_temp_65, TrueColorImage, 'TrueColorImage', 1)  #794 (line in Coconut source)
                    if _coconut_match_temp_66 is not None:  #794 (line in Coconut source)
                        _coconut_match_set_name_img = _coconut_match_temp_66[0]  #794 (line in Coconut source)
                        if not _coconut_match_kwargs:  #794 (line in Coconut source)
                            _coconut_match_check_6 = True  #794 (line in Coconut source)
            if _coconut_match_check_6:  #794 (line in Coconut source)
                img = _coconut_match_set_name_img  #794 (line in Coconut source)

                return img  #794 (line in Coconut source)

        if not _coconut_match_check_6:  #795 (line in Coconut source)
            if _coconut_match_args_len == 1:  #795 (line in Coconut source)
                _coconut_match_temp_67 = _coconut_match_args[0]  #795 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_67, IndexedImage):  #795 (line in Coconut source)
                    _coconut_match_temp_68 = _coconut_match_temp_67 if _coconut_type(_coconut_match_temp_67) is IndexedImage and _coconut.len(_coconut_match_temp_67) == 2 else _coconut_match_data_fields(_coconut_match_temp_67, IndexedImage, 'IndexedImage', 2)  #795 (line in Coconut source)
                    if _coconut_match_temp_68 is not None:  #795 (line in Coconut source)
                        _coconut_match_set_name_indices = _coconut_match_temp_68[0]  #795 (line in Coconut source)
                        _coconut_match_set_name_palette = _coconut_match_temp_68[1]  #795 (line in Coconut source)
                        if not _coconut_match_kwargs:  #795 (line in Coconut source)
                            _coconut_match_check_6 = True  #795 (line in Coconut source)
            if _coconut_match_check_6:  #795 (line in Coconut source)
                indices = _coconut_match_set_name_indices  #795 (line in Coconut source)
                palette = _coconut_match_set_name_palette  #795 (line in Coconut source)

                each = componentCount(palette.pixelType)  #796 (line in Coconut source)
                if palette.pixelType not in (Pixel8, PixelYA8, PixelRGB8, PixelRGBA8):  #797 (line in Coconut source)
                    colors = list(pixels(palette))  #798 (line in Coconut source)
                    chosen = [colors[i if i < len(colors) else 0] for i in indices.imageData]  #799 (line in Coconut source)
                    return _coconut_tail_call_of(imageFrom)(  #800 (line in Coconut source)
                        indices.imageWidth, indices.imageHeight, chosen, like=palette.pixelType)  #801 (line in Coconut source)

                tables = [  #804 (line in Coconut source)
                    (plane + plane[:1] * 256)[:256]  #805 (line in Coconut source)
                    for plane in (palette.imageData[i::each] for i in range(each))]  #806 (line in Coconut source)
                return Image(  #808 (line in Coconut source)
                    indices.imageWidth,  #809 (line in Coconut source)
                    indices.imageHeight,  #810 (line in Coconut source)
                    interleaved((indices.imageData.translate(table) for table in tables)),  #811 (line in Coconut source)
                    palette.pixelType)  #812 (line in Coconut source)






        if _coconut_match_check_6 is False:  #789 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def palettedToTrueColor', _coconut_match_args, _coconut_match_kwargs)  #789 (line in Coconut source)




_coconut_typevar_P_5 = _coconut.typing.TypeVar("_coconut_typevar_P_5", infer_variance=True)  #819 (line in Coconut source)
class MutableImage(_coconut.typing.Generic[_coconut_typevar_P_5]):  #819 (line in Coconut source)
    """
    data MutableImage s a
    -- an image whose pixels can be written, in IO (or ST, which is the same)
    """  #823 (line in Coconut source)

    def __init__(  #825 (line in Coconut source)
        self,  #826 (line in Coconut source)
        mutableImageWidth: int,  #827 (line in Coconut source)
        mutableImageHeight: int,  #828 (line in Coconut source)
        mutableImageData: T.Any,  #829 (line in Coconut source)
        pixelType: T.Any  #830 (line in Coconut source)
        ) -> None:  #831 (line in Coconut source)
        self.mutableImageWidth = mutableImageWidth  # NOQA (mutable by design)  #832 (line in Coconut source)
        self.mutableImageHeight = mutableImageHeight  # NOQA (mutable by design)  #833 (line in Coconut source)
        self.mutableImageData = mutableImageData  # NOQA (mutable by design)  #834 (line in Coconut source)
        self.pixelType = pixelType  # NOQA (mutable by design)  #835 (line in Coconut source)


    def __repr__(self) -> str:  #837 (line in Coconut source)
        return "<MutableImage>"  #837 (line in Coconut source)


    @_coconut_tco  #839 (line in Coconut source)
    def _position(self, x: int, y: int) -> slice:  #839 (line in Coconut source)
        if not (0 <= x < self.mutableImageWidth and 0 <= y < self.mutableImageHeight):  #840 (line in Coconut source)
            raise IndexError(  #841 (line in Coconut source)
                f"{(x, y)} is outside of an image of {self.mutableImageWidth}x{self.mutableImageHeight}")  #842 (line in Coconut source)
        size = componentCount(self.pixelType)  #844 (line in Coconut source)
        start = (y * self.mutableImageWidth + x) * size  #845 (line in Coconut source)
        return _coconut_tail_call_of(slice)(start, start + size)  #846 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #846 (line in Coconut source)

@_coconut_tco  #849 (line in Coconut source)
def createMutableImage(width: int, height: int, px: T.Any) -> IO[MutableImage[T.Any]]:  #849 (line in Coconut source)
    """
    createMutableImage :: (Pixel px, PrimMonad m) => Int -> Int -> px -> m (MutableImage (PrimState m) px)
    -- filled with a pixel
    """  #853 (line in Coconut source)
    return _coconut_tail_call_of(thawImage)(imageFrom(width, height, [px,] * (width * height)))  #854 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(createMutableImage)  #849 (line in Coconut source)


_coconut_typevar_P_6 = _coconut.typing.TypeVar("_coconut_typevar_P_6", infer_variance=True)  #857 (line in Coconut source)

@_coconut_tco  #861 (line in Coconut source)
def newMutableImage(tp: T.Type[_coconut_typevar_P_6], width: int, height: int) -> IO[MutableImage[_coconut_typevar_P_6]]:  #857 (line in Coconut source)
    """
    newMutableImage :: (Pixel px, PrimMonad m) => Int -> Int -> m (MutableImage (PrimState m) px)
    -- of the type of pixel, black (and transparent)
    """  #861 (line in Coconut source)
    return _coconut_tail_call_of(createMutableImage)(width, height, tp(*[0,] * componentCount(tp)))  #862 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(newMutableImage)  #857 (line in Coconut source)


_coconut_typevar_P_7 = _coconut.typing.TypeVar("_coconut_typevar_P_7", infer_variance=True)  #865 (line in Coconut source)

@_coconut_tco  #869 (line in Coconut source)
def thawImage(img: Image[_coconut_typevar_P_7]) -> IO[MutableImage[_coconut_typevar_P_7]]:  #865 (line in Coconut source)
    """
    thawImage :: (Storable (PixelBaseComponent px), PrimMonad m) => Image px -> m (MutableImage (PrimState m) px)
    -- a copy that can be changed
    """  #869 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: MutableImage(  #870 (line in Coconut source)
        img.imageWidth,  #871 (line in Coconut source)
        img.imageHeight,  #872 (line in Coconut source)
        array(_KINDS[img.pixelType][1], img.imageData),  #873 (line in Coconut source)
        img.pixelType))  #874 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(thawImage)  #865 (line in Coconut source)


_coconut_typevar_P_8 = _coconut.typing.TypeVar("_coconut_typevar_P_8", infer_variance=True)  #878 (line in Coconut source)

@_coconut_tco  #882 (line in Coconut source)
def freezeImage(img: MutableImage[_coconut_typevar_P_8]) -> IO[Image[_coconut_typevar_P_8]]:  #878 (line in Coconut source)
    """
    freezeImage :: (Storable (PixelBaseComponent px), PrimMonad m) => MutableImage (PrimState m) px -> m (Image px)
    -- a copy that can't
    """  #882 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: Image(  #883 (line in Coconut source)
        img.mutableImageWidth,  #884 (line in Coconut source)
        img.mutableImageHeight,  #885 (line in Coconut source)
        _packed(_KINDS[img.pixelType][1], img.mutableImageData),  #886 (line in Coconut source)
        img.pixelType))  #887 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(freezeImage)  #878 (line in Coconut source)


unsafeThawImage = thawImage  #891 (line in Coconut source)
unsafeFreezeImage = freezeImage  #892 (line in Coconut source)


_coconut_typevar_P_9 = _coconut.typing.TypeVar("_coconut_typevar_P_9", infer_variance=True)  #895 (line in Coconut source)

@_coconut_tco  #898 (line in Coconut source)
def readPixel(img: MutableImage[_coconut_typevar_P_9], x: int, y: int) -> IO[_coconut_typevar_P_9]:  #895 (line in Coconut source)
    """
    readPixel :: (Pixel a, PrimMonad m) => MutableImage (PrimState m) a -> Int -> Int -> m a
    """  #898 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: img.pixelType(*img.mutableImageData[img._position(x, y)]))  #899 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(readPixel)  #895 (line in Coconut source)


_coconut_typevar_P_10 = _coconut.typing.TypeVar("_coconut_typevar_P_10", infer_variance=True)  #902 (line in Coconut source)

@_coconut_tco  #905 (line in Coconut source)
def writePixel(img: MutableImage[_coconut_typevar_P_10], x: int, y: int, px: _coconut_typevar_P_10) -> IO[Unit]:  #902 (line in Coconut source)
    """
    writePixel :: (Pixel a, PrimMonad m) => MutableImage (PrimState m) a -> Int -> Int -> a -> m ()
    """  #905 (line in Coconut source)

    def write() -> Unit:  #907 (line in Coconut source)
        data_ = img.mutableImageData  #908 (line in Coconut source)
        data_[img._position(x, y)] = array(data_.typecode, _components(px))  # NOQA (mutable by design)  #909 (line in Coconut source)
        return ()  #910 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(write, None, lambda: {"Unit": lambda: Unit})  #907 (line in Coconut source)


    return _coconut_tail_call_of(IO)(write)  #912 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(writePixel)  #902 (line in Coconut source)


def _components(px: T.Any) -> T.Any:  #915 (line in Coconut source)
    return px if (_coconut.isinstance)(px, tuple) else (px,)  #915 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_components)  #915 (line in Coconut source)


_coconut_typevar_P_11 = _coconut.typing.TypeVar("_coconut_typevar_P_11", infer_variance=True)  #918 (line in Coconut source)

@_coconut_tco  #921 (line in Coconut source)
def fillImageWith(img: MutableImage[_coconut_typevar_P_11], px: _coconut_typevar_P_11) -> IO[Unit]:  #918 (line in Coconut source)
    """
    fillImageWith :: (Pixel px, PackeablePixel px, PrimMonad m) => MutableImage (PrimState m) px -> px -> m ()
    """  #921 (line in Coconut source)

    def fill() -> Unit:  #923 (line in Coconut source)
        data_ = img.mutableImageData  #924 (line in Coconut source)
        size = img.mutableImageWidth * img.mutableImageHeight  #925 (line in Coconut source)
        data_[:] = array(data_.typecode, _components(px)) * size  # NOQA (mutable by design)  #926 (line in Coconut source)
        return ()  #927 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(fill, None, lambda: {"Unit": lambda: Unit})  #923 (line in Coconut source)


    return _coconut_tail_call_of(IO)(fill)  #929 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fillImageWith)  #918 (line in Coconut source)


__all__ = [  #932 (line in Coconut source)
    "Pixel8",  #933 (line in Coconut source)
    "Pixel16",  #934 (line in Coconut source)
    "Pixel32",  #935 (line in Coconut source)
    "PixelF",  #936 (line in Coconut source)
    "PixelYA8",  #937 (line in Coconut source)
    "PixelYA16",  #938 (line in Coconut source)
    "PixelRGB8",  #939 (line in Coconut source)
    "PixelRGB16",  #940 (line in Coconut source)
    "PixelRGBF",  #941 (line in Coconut source)
    "PixelRGBA8",  #942 (line in Coconut source)
    "PixelRGBA16",  #943 (line in Coconut source)
    "PixelYCbCr8",  #944 (line in Coconut source)
    "PixelYCbCrK8",  #945 (line in Coconut source)
    "PixelCMYK8",  #946 (line in Coconut source)
    "PixelCMYK16",  #947 (line in Coconut source)
    "componentCount",  #948 (line in Coconut source)
    "Image",  #949 (line in Coconut source)
    "DynamicImage",  #950 (line in Coconut source)
    "pixels",  #951 (line in Coconut source)
    "imageFrom",  #952 (line in Coconut source)
    "pixelAt",  #953 (line in Coconut source)
    "generateImage",  #954 (line in Coconut source)
    "generateFoldImage",  #955 (line in Coconut source)
    "withImage",  #956 (line in Coconut source)
    "pixelMap",  #957 (line in Coconut source)
    "pixelMapXY",  #958 (line in Coconut source)
    "pixelFold",  #959 (line in Coconut source)
    "pixelFoldM",  #960 (line in Coconut source)
    "pixelFoldMap",  #961 (line in Coconut source)
    "zipPixelComponent3",  #962 (line in Coconut source)
    "pixelOpacity",  #963 (line in Coconut source)
    "mixWith",  #964 (line in Coconut source)
    "mixWithAlpha",  #965 (line in Coconut source)
    "colorMap",  #966 (line in Coconut source)
    "ColorPlane",  #967 (line in Coconut source)
    "PlaneRed",  #968 (line in Coconut source)
    "PlaneGreen",  #969 (line in Coconut source)
    "PlaneBlue",  #970 (line in Coconut source)
    "PlaneAlpha",  #971 (line in Coconut source)
    "PlaneLuma",  #972 (line in Coconut source)
    "PlaneCb",  #973 (line in Coconut source)
    "PlaneCr",  #974 (line in Coconut source)
    "PlaneCyan",  #975 (line in Coconut source)
    "PlaneMagenta",  #976 (line in Coconut source)
    "PlaneYellow",  #977 (line in Coconut source)
    "PlaneBlack",  #978 (line in Coconut source)
    "extractComponent",  #979 (line in Coconut source)
    "unsafeExtractComponent",  #980 (line in Coconut source)
    "convertImage",  #981 (line in Coconut source)
    "promoteImage",  #982 (line in Coconut source)
    "convertPixel",  #983 (line in Coconut source)
    "promotePixel",  #984 (line in Coconut source)
    "convertRGB8",  #985 (line in Coconut source)
    "convertRGB16",  #986 (line in Coconut source)
    "convertRGBA8",  #987 (line in Coconut source)
    "dropAlphaLayer",  #988 (line in Coconut source)
    "dropTransparency",  #989 (line in Coconut source)
    "getTransparency",  #990 (line in Coconut source)
    "extractLumaPlane",  #991 (line in Coconut source)
    "computeLuma",  #992 (line in Coconut source)
    "gammaCorrection",  #993 (line in Coconut source)
    "toneMapping",  #994 (line in Coconut source)
    "imagePixels",  #995 (line in Coconut source)
    "imageIPixels",  #996 (line in Coconut source)
    "dynamicMap",  #997 (line in Coconut source)
    "dynamicPixelMap",  #998 (line in Coconut source)
    "Palette",  #999 (line in Coconut source)
    "PalettedImage",  #1000 (line in Coconut source)
    "TrueColorImage",  #1001 (line in Coconut source)
    "IndexedImage",  #1002 (line in Coconut source)
    "palettedToTrueColor",  #1003 (line in Coconut source)
    "MutableImage",  #1004 (line in Coconut source)
    "createMutableImage",  #1005 (line in Coconut source)
    "newMutableImage",  #1006 (line in Coconut source)
    "thawImage",  #1007 (line in Coconut source)
    "freezeImage",  #1008 (line in Coconut source)
    "unsafeThawImage",  #1009 (line in Coconut source)
    "unsafeFreezeImage",  #1010 (line in Coconut source)
    "readPixel",  #1011 (line in Coconut source)
    "writePixel",  #1012 (line in Coconut source)
    "fillImageWith"]  #1013 (line in Coconut source)
