#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x789f7cbd

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../../../prelude-source/Graphics/Gloss/Data/Bitmap.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Graphics.Gloss.Data.Bitmap (the gloss package): images to put into pictures.
loadJuicyPNG and the rest from the gloss-juicy package are in Graphics.Gloss.Juicy.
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



if TYPE_CHECKING:  #6 (line in Coconut source)
    import typing as T  #6 (line in Coconut source)
else:  #6 (line in Coconut source)
    try:  #6 (line in Coconut source)
        T = _coconut.typing  #6 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #6 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #6 (line in Coconut source)

from prelude.base.deriving import Bounded  #8 (line in Coconut source)
from prelude.base.deriving import deriving  #8 (line in Coconut source)
from prelude.base.deriving import Enum  #8 (line in Coconut source)
from prelude.base.deriving import Ord  #8 (line in Coconut source)
from prelude.base.deriving import Read  #8 (line in Coconut source)
from prelude.base.io import IO  #9 (line in Coconut source)
from prelude.base.types import either  #10 (line in Coconut source)
from prelude.base.types import error  #10 (line in Coconut source)
from prelude.Codec.Picture.Bitmap import decodeBitmap  #11 (line in Coconut source)
from prelude.Codec.Picture.Types import convertImage  #12 (line in Coconut source)
from prelude.Codec.Picture.Types import Image  #12 (line in Coconut source)
from prelude.Codec.Picture.Types import PixelRGBA8  #12 (line in Coconut source)
from prelude.Data.ByteString import readFile  #13 (line in Coconut source)


@deriving(Ord, Enum, Bounded)  #16 (line in Coconut source)
@_coconut.class_named(_coconut_py_str('RowOrder'))  #17 (line in Coconut source)
class _coconut_union_RowOrder(_coconut.union_base):  #17 (line in Coconut source)
    """
    data RowOrder = TopToBottom | BottomToTop
    -- whether the first row of a bitmap is the top one
    """  #21 (line in Coconut source)
    __slots__ = ()  #17 (line in Coconut source)
    if TYPE_CHECKING:  #17 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[TopToBottom], _coconut.typing.Type[BottomToTop]], ...]]'  #17 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_RowOrder]]'  #17 (line in Coconut source)
    else:  #17 (line in Coconut source)
        _coconut_union_variants = ('TopToBottom', 'BottomToTop')  #17 (line in Coconut source)
class TopToBottom(_coconut_union_RowOrder, _coconut.collections.namedtuple("TopToBottom", ()), _coconut.union_variant):  #22 (line in Coconut source)
    __slots__ = ()  #22 (line in Coconut source)
    _coconut_is_data = True  #22 (line in Coconut source)
    __match_args__ = ()  #22 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #22 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #22 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #22 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #22 (line in Coconut source)
    def __eq__(self, other):  #22 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #22 (line in Coconut source)
    def __hash__(self):  #22 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #22 (line in Coconut source)
    if not TYPE_CHECKING:  #22 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #22 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #22 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #22 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #22 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #22 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #22 (line in Coconut source)

class BottomToTop(_coconut_union_RowOrder, _coconut.collections.namedtuple("BottomToTop", ()), _coconut.union_variant):  #23 (line in Coconut source)
    __slots__ = ()  #23 (line in Coconut source)
    _coconut_is_data = True  #23 (line in Coconut source)
    __match_args__ = ()  #23 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #23 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #23 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #23 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #23 (line in Coconut source)
    def __eq__(self, other):  #23 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #23 (line in Coconut source)
    def __hash__(self):  #23 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #23 (line in Coconut source)
    if not TYPE_CHECKING:  #23 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #23 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #23 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #23 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #23 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #23 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #23 (line in Coconut source)



if TYPE_CHECKING:  #17 (line in Coconut source)
    RowOrder: _coconut.typing.TypeAlias = TopToBottom | BottomToTop  #17 (line in Coconut source)
else:  #17 (line in Coconut source)
    _coconut_union_RowOrder.__union_variants__ = (TopToBottom, BottomToTop)  #17 (line in Coconut source)
    _coconut_union_RowOrder.__union__ = _coconut_union_RowOrder  #17 (line in Coconut source)
    RowOrder = _coconut_union_RowOrder  #17 (line in Coconut source)

@deriving(Ord, Enum, Bounded)  #26 (line in Coconut source)
@_coconut.class_named(_coconut_py_str('PixelFormat'))  #27 (line in Coconut source)
class _coconut_union_PixelFormat(_coconut.union_base):  #27 (line in Coconut source)
    """
    data PixelFormat = PxRGBA | PxABGR
    -- the order of the bytes of each pixel
    """  #31 (line in Coconut source)
    __slots__ = ()  #27 (line in Coconut source)
    if TYPE_CHECKING:  #27 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[PxRGBA], _coconut.typing.Type[PxABGR]], ...]]'  #27 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_PixelFormat]]'  #27 (line in Coconut source)
    else:  #27 (line in Coconut source)
        _coconut_union_variants = ('PxRGBA', 'PxABGR')  #27 (line in Coconut source)
class PxRGBA(_coconut_union_PixelFormat, _coconut.collections.namedtuple("PxRGBA", ()), _coconut.union_variant):  #32 (line in Coconut source)
    __slots__ = ()  #32 (line in Coconut source)
    _coconut_is_data = True  #32 (line in Coconut source)
    __match_args__ = ()  #32 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #32 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #32 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #32 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #32 (line in Coconut source)
    def __eq__(self, other):  #32 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #32 (line in Coconut source)
    def __hash__(self):  #32 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #32 (line in Coconut source)
    if not TYPE_CHECKING:  #32 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #32 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #32 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #32 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #32 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #32 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #32 (line in Coconut source)

class PxABGR(_coconut_union_PixelFormat, _coconut.collections.namedtuple("PxABGR", ()), _coconut.union_variant):  #33 (line in Coconut source)
    __slots__ = ()  #33 (line in Coconut source)
    _coconut_is_data = True  #33 (line in Coconut source)
    __match_args__ = ()  #33 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #33 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #33 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #33 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #33 (line in Coconut source)
    def __eq__(self, other):  #33 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #33 (line in Coconut source)
    def __hash__(self):  #33 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #33 (line in Coconut source)
    if not TYPE_CHECKING:  #33 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #33 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #33 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #33 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #33 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #33 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #33 (line in Coconut source)



if TYPE_CHECKING:  #27 (line in Coconut source)
    PixelFormat: _coconut.typing.TypeAlias = PxRGBA | PxABGR  #27 (line in Coconut source)
else:  #27 (line in Coconut source)
    _coconut_union_PixelFormat.__union_variants__ = (PxRGBA, PxABGR)  #27 (line in Coconut source)
    _coconut_union_PixelFormat.__union__ = _coconut_union_PixelFormat  #27 (line in Coconut source)
    PixelFormat = _coconut_union_PixelFormat  #27 (line in Coconut source)

@deriving(Ord)  #36 (line in Coconut source)
class BitmapFormat(_coconut.NamedTuple("BitmapFormat", [("rowOrder", 'RowOrder'), ("pixelFormat", 'PixelFormat')])):  #37 (line in Coconut source)
    """
    data BitmapFormat = BitmapFormat {rowOrder :: RowOrder, pixelFormat :: PixelFormat}
    """  #40 (line in Coconut source)
    __slots__ = ()  #37 (line in Coconut source)
    _coconut_is_data = True  #37 (line in Coconut source)
    __match_args__ = ('rowOrder', 'pixelFormat')  #37 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #37 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #37 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #37 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #37 (line in Coconut source)
    def __eq__(self, other):  #37 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #37 (line in Coconut source)
    def __hash__(self):  #37 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #37 (line in Coconut source)
    if not TYPE_CHECKING:  #37 (line in Coconut source)
        rowOrder: RowOrder  #37 (line in Coconut source)
        pixelFormat: PixelFormat  #37 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #37 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #37 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #37 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #37 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #37 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (rowOrder, pixelFormat,) = _coconut.data_field_getters(2)  #37 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #37 (line in Coconut source)
    __record_syntax__ = True  #41 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('rowOrder', 'pixelFormat'))  #41 (line in Coconut source)

@deriving(Ord, Read)  #44 (line in Coconut source)
class Rectangle(_coconut.NamedTuple("Rectangle", [("rectPos", '(_coconut.typing.Tuple[int, int])'), ("rectSize", '(_coconut.typing.Tuple[int, int])')])):  #45 (line in Coconut source)
    """
    data Rectangle = Rectangle {rectPos :: (Int, Int), rectSize :: (Int, Int)}
    -- a part of a bitmap, from the corner where its data starts
    """  #49 (line in Coconut source)
    __slots__ = ()  #45 (line in Coconut source)
    _coconut_is_data = True  #45 (line in Coconut source)
    __match_args__ = ('rectPos', 'rectSize')  #45 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #45 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #45 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #45 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #45 (line in Coconut source)
    def __eq__(self, other):  #45 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #45 (line in Coconut source)
    def __hash__(self):  #45 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #45 (line in Coconut source)
    if not TYPE_CHECKING:  #45 (line in Coconut source)
        rectPos: (_coconut.typing.Tuple[int, int])  #45 (line in Coconut source)
        rectSize: (_coconut.typing.Tuple[int, int])  #45 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #45 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #45 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #45 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #45 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #45 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (rectPos, rectSize,) = _coconut.data_field_getters(2)  #45 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #45 (line in Coconut source)
    __record_syntax__ = True  #50 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('rectPos', 'rectSize'))  #50 (line in Coconut source)

@_coconut_tco  #53 (line in Coconut source)
def rectAtOrigin(width: int, height: int) -> Rectangle:  #53 (line in Coconut source)
    """
    rectAtOrigin :: Int -> Int -> Rectangle
    """  #56 (line in Coconut source)
    return _coconut_tail_call_of(Rectangle)((0, 0), (width, height))  #57 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(rectAtOrigin)  #53 (line in Coconut source)


class BitmapData(_coconut.NamedTuple("BitmapData", [("bitmapFormat", 'BitmapFormat'), ("bitmapSize", '(_coconut.typing.Tuple[int, int])'), ("bitmapCacheMe", 'bool'), ("bitmapBytes", 'bytes')])):  #60 (line in Coconut source)
    """
    data BitmapData
    -- an image, with four bytes for each pixel
    """  #69 (line in Coconut source)

    __slots__ = ()  #60 (line in Coconut source)
    _coconut_is_data = True  #60 (line in Coconut source)
    __match_args__ = ('bitmapFormat', 'bitmapSize', 'bitmapCacheMe', 'bitmapBytes')  #60 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #60 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #60 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #60 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #60 (line in Coconut source)
    def __eq__(self, other):  #60 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #60 (line in Coconut source)
    def __hash__(self):  #60 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #60 (line in Coconut source)
    if not TYPE_CHECKING:  #60 (line in Coconut source)
        bitmapFormat: BitmapFormat  #60 (line in Coconut source)
        bitmapSize: (_coconut.typing.Tuple[int, int])  #60 (line in Coconut source)
        bitmapCacheMe: bool  #60 (line in Coconut source)
        bitmapBytes: bytes  #60 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #60 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #60 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #60 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #60 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #60 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (bitmapFormat, bitmapSize, bitmapCacheMe, bitmapBytes,) = _coconut.data_field_getters(4)  #60 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #60 (line in Coconut source)

    def __show__(self) -> str:  #71 (line in Coconut source)
        return "BitmapData"  #71 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('bitmapFormat', 'bitmapSize', 'bitmapCacheMe', 'bitmapBytes'))  #71 (line in Coconut source)

@_coconut_tco  #74 (line in Coconut source)
def bitmapDataOfByteString(  #74 (line in Coconut source)
    width: int,  #75 (line in Coconut source)
    height: int,  #76 (line in Coconut source)
    form: BitmapFormat,  #77 (line in Coconut source)
    data_: bytes,  #78 (line in Coconut source)
    cache: bool=True  #79 (line in Coconut source)
    ) -> BitmapData:  #80 (line in Coconut source)
    """
    bitmapDataOfByteString :: Int -> Int -> BitmapFormat -> ByteString -> Bool -> BitmapData
    -- (whether to keep what's made from it between frames doesn't matter here:
    --  it's kept for as long as the bitmap is in every frame)
    """  #85 (line in Coconut source)
    if len(data_) == 4 * width * height:  #88 (line in Coconut source)
        return BitmapData(form, (width, height), cache, data_)  #87 (line in Coconut source)
    return _coconut_tail_call_of(error)("bitmapDataOfByteString: there should be four bytes for each pixel")  #89 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bitmapDataOfByteString)  #74 (line in Coconut source)


def bitmapDataOfImage(img: Image[T.Any]) -> BitmapData:  #93 (line in Coconut source)
    """A bitmap from an image of Codec.Picture, whatever its pixels are."""  #94 (line in Coconut source)
    return BitmapData(  #95 (line in Coconut source)
        BitmapFormat(TopToBottom(), PxRGBA()),  #96 (line in Coconut source)
        (img.imageWidth, img.imageHeight),  #97 (line in Coconut source)
        True,  #98 (line in Coconut source)
        bytes(convertImage(PixelRGBA8, img).imageData))  #99 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bitmapDataOfImage)  #93 (line in Coconut source)


def _rows(data_: bytes, width: int) -> _coconut.typing.Iterable[bytes]:  #103 (line in Coconut source)
    return (data_[i:i + 4 * width] for i in range(0, len(data_), 4 * width))  #104 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_rows)  #103 (line in Coconut source)


def _in_order(form: PixelFormat, data_: bytes) -> bytes:  #107 (line in Coconut source)
    """Bytes from red to alpha."""  #108 (line in Coconut source)
    _coconut_case_match_to_0 = form  #109 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #110 (line in Coconut source)
    if TYPE_CHECKING:  #110 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #110 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, PxRGBA):  #110 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_data_fields(_coconut_case_match_to_0, PxRGBA, 'PxRGBA', 0)  #110 (line in Coconut source)
        if _coconut_match_temp_0 is not None:  #110 (line in Coconut source)
            _coconut_case_match_check_0 = True  #110 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #110 (line in Coconut source)
        return data_  #111 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #112 (line in Coconut source)
        if TYPE_CHECKING:  #112 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #112 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, PxABGR):  #112 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_match_data_fields(_coconut_case_match_to_0, PxABGR, 'PxABGR', 0)  #112 (line in Coconut source)
            if _coconut_match_temp_1 is not None:  #112 (line in Coconut source)
                _coconut_case_match_check_0 = True  #112 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #112 (line in Coconut source)
            # (the whole data backwards has the pixels backwards too)
            return b"".join(reversed(list(_rows(data_[::-1], 1))))  #114 (line in Coconut source)


    if _coconut_case_match_check_0 is False:  #109 (line in Coconut source)
        if TYPE_CHECKING:  #109 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #109 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, PxRGBA) or _coconut.isinstance(_coconut_case_match_to_0, PxABGR):  #109 (line in Coconut source)
                _coconut.match_already_handled()  #109 (line in Coconut source)
            else:  #109 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_0)  #109 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #109 (line in Coconut source)
            assert not _coconut.isinstance(form, (PxRGBA, PxABGR))  #109 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_in_order)  #107 (line in Coconut source)


@_coconut_tco  #117 (line in Coconut source)
def imageOfBitmapData(bitmap: BitmapData) -> Image[PixelRGBA8]:  #117 (line in Coconut source)
    """An image of Codec.Picture from a bitmap."""  #118 (line in Coconut source)
    _coconut_where_width_0, _coconut_where_height_0 = bitmap.bitmapSize  #120 (line in Coconut source)
    _coconut_where_pixels_0 = _in_order(bitmap.bitmapFormat.pixelFormat, bitmap.bitmapBytes)  #121 (line in Coconut source)
    _coconut_where_top_first_0 = (  #122 (line in Coconut source)
        _coconut_where_pixels_0 if bitmap.bitmapFormat.rowOrder == TopToBottom() or not  #124 (line in Coconut source)
        _coconut_where_width_0 else b"".join(reversed(list(_rows(_coconut_where_pixels_0, _coconut_where_width_0)))))  #125 (line in Coconut source)


    return _coconut_tail_call_of(Image)(_coconut_where_width_0, _coconut_where_height_0, _coconut_where_top_first_0, PixelRGBA8)  #119 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(imageOfBitmapData)  #117 (line in Coconut source)


@_coconut_tco  #129 (line in Coconut source)
def loadBMPData(path: str) -> IO[BitmapData]:  #129 (line in Coconut source)
    """The bitmap in a BMP file."""  #130 (line in Coconut source)
    return _coconut_tail_call_of(readFile(path).__fmap__)(lambda data_: either(  #131 (line in Coconut source)
        lambda problem: error("loadBMP: " + problem), bitmapDataOfImage, decodeBitmap(data_)))  #132 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(loadBMPData)  #129 (line in Coconut source)


__all__ = [  #136 (line in Coconut source)
    "BitmapData",  #137 (line in Coconut source)
    "BitmapFormat",  #138 (line in Coconut source)
    "RowOrder",  #139 (line in Coconut source)
    "TopToBottom",  #140 (line in Coconut source)
    "BottomToTop",  #141 (line in Coconut source)
    "PixelFormat",  #142 (line in Coconut source)
    "PxRGBA",  #143 (line in Coconut source)
    "PxABGR",  #144 (line in Coconut source)
    "Rectangle",  #145 (line in Coconut source)
    "rectAtOrigin",  #146 (line in Coconut source)
    "bitmapDataOfByteString",  #147 (line in Coconut source)
    "bitmapDataOfImage",  #148 (line in Coconut source)
    "imageOfBitmapData",  #149 (line in Coconut source)
    "loadBMPData"]  #150 (line in Coconut source)
